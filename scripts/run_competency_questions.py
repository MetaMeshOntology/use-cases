#!/usr/bin/env python3
"""Run the MMO synthetic-use-case competency-question test suite."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

import rdflib
from owlrl import DeductiveClosure, OWLRL_Semantics
from rdflib import Graph


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = REPO_ROOT / "validation" / "competency_questions" / "manifest.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Execute versioned competency questions and negative controls."
    )
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--report-dir",
        type=Path,
        default=REPO_ROOT / "validation" / "competency_questions" / "reports",
    )
    parser.add_argument(
        "--no-write", action="store_true", help="Run checks without writing reports."
    )
    return parser.parse_args()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def find_repo(path: Path) -> Path | None:
    current = path.resolve() if path.is_dir() else path.resolve().parent
    for candidate in (current, *current.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def git_metadata(path: Path) -> dict[str, Any]:
    repo = find_repo(path)
    if repo is None:
        return {"repository": None, "commit": None, "input_dirty": None}

    def git(*args: str) -> str:
        completed = subprocess.run(
            ["git", "-C", str(repo), *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return completed.stdout.strip()

    try:
        relative_path = path.resolve().relative_to(repo.resolve())
        return {
            "repository": repo.name,
            "commit": git("rev-parse", "HEAD"),
            "input_dirty": bool(git("status", "--porcelain", "--", str(relative_path))),
        }
    except (OSError, subprocess.CalledProcessError):
        return {"repository": repo.name, "commit": None, "input_dirty": None}


def load_manifest(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        manifest = json.load(handle)
    if manifest.get("schema_version") != 1:
        raise ValueError("Unsupported manifest schema_version")
    return manifest


def resolve_input(path_text: str) -> Path:
    return (REPO_ROOT / path_text).resolve()


def load_graph(manifest: dict[str, Any]) -> tuple[Graph, list[dict[str, Any]]]:
    graph = Graph()
    provenance: list[dict[str, Any]] = []
    for item in manifest["inputs"]:
        path = resolve_input(item["path"])
        if not path.is_file():
            raise FileNotFoundError(f"Missing input {item['id']}: {path}")
        graph.parse(path, format=item["format"])
        provenance.append(
            {
                "id": item["id"],
                "version": item["version"],
                "path": str(path.relative_to(REPO_ROOT.parent)),
                "sha256": sha256(path),
                **git_metadata(path),
            }
        )
    return graph, provenance


def clone_graph(graph: Graph) -> Graph:
    cloned = Graph()
    for prefix, namespace in graph.namespaces():
        cloned.bind(prefix, namespace)
    for triple in graph:
        cloned.add(triple)
    return cloned


def scalar_to_json(value: Any) -> Any:
    if value is None:
        return None
    return str(value)


def normalize_rows(result: Any, variables: list[str]) -> list[dict[str, str | None]]:
    rows = []
    for row in result:
        row_dict = row.asdict()
        rows.append({name: scalar_to_json(row_dict.get(name)) for name in variables})
    return sorted(rows, key=lambda item: tuple(item.get(name) or "" for name in variables))


def evaluate_query(
    graph: Graph,
    suite_dir: Path,
    definition: dict[str, Any],
) -> tuple[Any, Any, float]:
    query_path = suite_dir / definition["query"]
    query_text = query_path.read_text(encoding="utf-8")
    evaluation_graph = graph
    if definition.get("reasoning") == "owlrl":
        evaluation_graph = clone_graph(graph)
        DeductiveClosure(OWLRL_Semantics).expand(evaluation_graph)

    started = time.perf_counter()
    query_result = evaluation_graph.query(query_text)
    duration_ms = (time.perf_counter() - started) * 1000
    result_type = definition["result_type"]

    if result_type == "boolean":
        observed = bool(query_result.askAnswer)
        expected = bool(definition["expected"])
    elif result_type == "integer":
        first_row = next(iter(query_result), None)
        if first_row is None:
            raise ValueError(f"{definition['id']} returned no scalar result")
        value = first_row.asdict().get(definition["variable"])
        observed = int(value)
        expected = int(definition["expected"])
    elif result_type == "rows":
        variables = definition["variables"]
        observed = normalize_rows(query_result, variables)
        expected_path = suite_dir / definition["expected_file"]
        expected = json.loads(expected_path.read_text(encoding="utf-8"))
        expected = sorted(
            expected,
            key=lambda item: tuple(item.get(name) or "" for name in variables),
        )
    else:
        raise ValueError(f"Unsupported result_type: {result_type}")

    return observed, expected, duration_ms


def execute_case(
    base_graph: Graph,
    suite_dir: Path,
    definition: dict[str, Any],
    fixture: Path | None = None,
) -> dict[str, Any]:
    graph = base_graph
    if fixture is not None:
        graph = clone_graph(base_graph)
        graph.parse(fixture, format="turtle")

    try:
        observed, expected, duration_ms = evaluate_query(graph, suite_dir, definition)
        passed = observed == expected
        return {
            "id": definition["id"],
            "title": definition["title"],
            "capability": definition.get("capability"),
            "query": definition["query"],
            "reasoning": definition.get("reasoning", "none"),
            "expected": expected,
            "observed": observed,
            "passed": passed,
            "duration_ms": round(duration_ms, 3),
            "error": None,
        }
    except Exception as exc:  # keep the complete suite observable
        return {
            "id": definition["id"],
            "title": definition["title"],
            "capability": definition.get("capability"),
            "query": definition["query"],
            "reasoning": definition.get("reasoning", "none"),
            "expected": definition.get("expected"),
            "observed": None,
            "passed": False,
            "duration_ms": None,
            "error": f"{type(exc).__name__}: {exc}",
        }


def run_suite(manifest_path: Path) -> dict[str, Any]:
    manifest = load_manifest(manifest_path)
    suite_dir = manifest_path.parent
    graph, inputs = load_graph(manifest)

    questions = [execute_case(graph, suite_dir, item) for item in manifest["questions"]]
    controls = []
    for item in manifest["negative_controls"]:
        fixture = suite_dir / item["fixture"]
        controls.append(execute_case(graph, suite_dir, item, fixture=fixture))

    passed_questions = sum(item["passed"] for item in questions)
    passed_controls = sum(item["passed"] for item in controls)
    return {
        "schema_version": 1,
        "suite_id": manifest["suite_id"],
        "suite_version": manifest["suite_version"],
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "python": platform.python_version(),
            "rdflib": rdflib.__version__,
            "owlrl": __import__("owlrl").__version__,
        },
        "graph": {"asserted_triples": len(graph)},
        "inputs": inputs,
        "summary": {
            "questions_total": len(questions),
            "questions_passed": passed_questions,
            "negative_controls_total": len(controls),
            "negative_controls_passed": passed_controls,
            "passed": passed_questions == len(questions)
            and passed_controls == len(controls),
        },
        "questions": questions,
        "negative_controls": controls,
    }


def markdown_report(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# MMO Competency-Question Validation Report",
        "",
        f"- Suite: `{report['suite_id']}` version `{report['suite_version']}`",
        f"- Generated: `{report['generated_at']}`",
        f"- Asserted triples: `{report['graph']['asserted_triples']}`",
        f"- Competency questions: `{summary['questions_passed']}/{summary['questions_total']}` passed",
        f"- Negative controls: `{summary['negative_controls_passed']}/{summary['negative_controls_total']}` passed",
        f"- Overall result: `{'PASS' if summary['passed'] else 'FAIL'}`",
        "",
        "## Competency Questions",
        "",
        "| ID | Question | Expected | Observed | Result |",
        "|---|---|---:|---:|---|",
    ]
    for item in report["questions"]:
        lines.append(
            f"| {item['id']} | {item['title']} | `{json.dumps(item['expected'], ensure_ascii=False)}` "
            f"| `{json.dumps(item['observed'], ensure_ascii=False)}` | {'PASS' if item['passed'] else 'FAIL'} |"
        )
    lines.extend(
        [
            "",
            "## Negative Controls",
            "",
            "| ID | Control | Expected | Observed | Result |",
            "|---|---|---:|---:|---|",
        ]
    )
    for item in report["negative_controls"]:
        lines.append(
            f"| {item['id']} | {item['title']} | `{json.dumps(item['expected'])}` "
            f"| `{json.dumps(item['observed'])}` | {'PASS' if item['passed'] else 'FAIL'} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation Boundary",
            "",
            "Passing results establish the specified retrieval, traceability, integrity, and selected entailment behavior for the recorded input versions. They do not establish clinical validity, production interoperability, query scalability, or correctness of all possible inferences.",
            "",
        ]
    )
    return "\n".join(lines)


def junit_report(report: dict[str, Any]) -> str:
    cases = report["questions"] + report["negative_controls"]
    failures = sum(not item["passed"] for item in cases)
    suite = ET.Element(
        "testsuite",
        name=report["suite_id"],
        tests=str(len(cases)),
        failures=str(failures),
    )
    for item in cases:
        case = ET.SubElement(
            suite,
            "testcase",
            classname="mmo.competency_questions",
            name=f"{item['id']} {item['title']}",
            time=str((item["duration_ms"] or 0) / 1000),
        )
        if not item["passed"]:
            failure = ET.SubElement(case, "failure", message=item["error"] or "Result mismatch")
            failure.text = json.dumps(
                {"expected": item["expected"], "observed": item["observed"]},
                ensure_ascii=False,
            )
    ET.indent(suite)
    return ET.tostring(suite, encoding="unicode", xml_declaration=True) + "\n"


def write_reports(report: dict[str, Any], report_dir: Path) -> None:
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "competency-question-report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (report_dir / "competency-question-report.md").write_text(
        markdown_report(report), encoding="utf-8"
    )
    (report_dir / "competency-question-report.junit.xml").write_text(
        junit_report(report), encoding="utf-8"
    )


def main() -> int:
    args = parse_args()
    manifest_path = args.manifest.resolve()
    report = run_suite(manifest_path)
    if not args.no_write:
        write_reports(report, args.report_dir.resolve())

    summary = report["summary"]
    for item in report["questions"] + report["negative_controls"]:
        status = "PASS" if item["passed"] else "FAIL"
        print(f"{status} {item['id']}: {item['title']}")
        if item["error"]:
            print(f"  {item['error']}")
    print(
        f"Questions {summary['questions_passed']}/{summary['questions_total']}; "
        f"negative controls {summary['negative_controls_passed']}/{summary['negative_controls_total']}"
    )
    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
