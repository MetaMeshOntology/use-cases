# Meta Mesh Ontology – Use Cases

The MMO Use Cases repository provides practical examples, reference implementations, and integration scenarios demonstrating how the Meta Mesh Ontology (MMO) can be applied across heterogeneous knowledge domains.
It showcases end-to-end semantic workflows, including ontology alignment, cross-domain data integration, SPARQL exploration, RDF transformation pipelines, and ontology-based reasoning.

## 🌐 Overview

This repository contains complete, illustrative use cases showing how the MMO enables semantic integration across clinical, social, environmental, biomedical, and technological domains.

Each use case demonstrates how heterogeneous datasets can be transformed into BFO-compliant, MMO-aligned knowledge representations using:

- Semantic mapping rules  
- Module-based refinement  
- CDF superdomain alignment  
- Procedural integration workflows  

The aim is to provide ready-to-use examples for researchers, developers, and institutions adopting the MMO in real-world settings.

## 🧩 Architecture

The use cases demonstrate the bottom layers of the MMO architecture in practice:

Basic Formal Ontology (BFO) -> Meta Mesh Ontology (MMO) -> Core Domain Framework (CDF) -> Domain Modules -> Applied Use Cases and Semantic Middleware

All examples in this repository operate on top of this architectural stack.

## 🧩 Core Domain Framework (CDF)

Use cases are structured according to the eight CDF superdomains — Knowledge, Culture, Health, Nature, Technology, Economy, Governance, and Society.
Each example shows how CDF superdomains act as semantic anchor points when integrating heterogeneous data sources.

For full documentation, see:
➡️ [https://github.com/MetaMeshOntology/core-domain-framework](https://github.com/MetaMeshOntology/core-domain-framework) 

## 🧩 Domain Modules

The use cases build on specific MMO domain modules such as ACESO, SOHO, HiTOP, UMLS, ISO 37120, or GO, depending on the application scenario. Module selection is always guided by the domain requirements of the use case.

Full module index:
➡️ [https://github.com/MetaMeshOntology/modules-registry](https://github.com/MetaMeshOntology/modules-registry)

## ⚙️ Features Demonstrated

- Semantic integration across heterogeneous domains  
- RDF/XML and Turtle transformation pipelines  
- Cross-domain ontological alignment via mapping rules (metam:isMappedTo, metam:isRefinementOf)  
- SPARQL patterns for inference, validation, and data exploration  
- Examples of multimodal integration (clinical, sensor, social, environmental, biomedical)  
- FAIR-compliant ontology-driven data structuring  

## 🧪 Competency Questions and Integration Validation

The repository contains a versioned competency-question suite that evaluates
the combined MMO, CDF, 10-module, and synthetic use-case graph. The suite
defines 11 questions with explicit expected results and pass criteria, plus 4
negative controls. It produces JSON, Markdown, and JUnit reports and returns a
nonzero exit status on any mismatch.

Run it from this repository in the standard sibling-checkout workspace:

```bash
.venv/bin/python scripts/run_competency_questions.py
```

See [`validation/competency_questions/README.md`](validation/competency_questions/README.md)
for scope, interpretation limits, version controls, and reproduction details.

## 📖 Citation

If you use these use-case artifacts in your work, please cite the version used:

MMO Use Cases: Synthetic Mental Health Competency-Question Evaluation

Version 1.1.0 (2026-08-17)

MetaMeshOntology GitHub

[https://github.com/MetaMeshOntology/use-cases](https://github.com/MetaMeshOntology/use-cases)

For the published framework and synthetic mental health evaluation, also cite:

Blitz R, Richter M, Kerber A, Leenings R, Thun S, Opel N.
Meta Mesh Ontology for Cross-Domain Mental Health Knowledge Integration:
Development and Evaluation Study.
JMIR Ment Health. 2026;13:e96311.
https://doi.org/10.2196/96311

For reproducibility, also identify the artifact release or Git commit used in your work.

## 🛠 Contributing

Contributions are welcome! Please open issues or submit pull requests via GitHub. All changes should conform to the naming conventions, definition rules, and modular structure of the MMO system.

## 📬 Contact

To get involved or reach out to the maintainers, join our [Slack Workspace](https://metameshontology.slack.com).  
Maintained by the [Meta Mesh Ontology Team](https://github.com/MetaMeshOntology).

---

## 📄 License

Shield: [![CC BY 4.0][cc-by-shield]][cc-by]  
This work is licensed under a  
[Creative Commons Attribution 4.0 International License][cc-by].  

[![CC BY 4.0][cc-by-image]][cc-by]

[cc-by]: http://creativecommons.org/licenses/by/4.0/  
[cc-by-image]: https://i.creativecommons.org/l/by/4.0/88x31.png  
[cc-by-shield]: https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg
