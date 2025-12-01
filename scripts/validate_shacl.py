from pyshacl import validate
from rdflib import Graph

def validate_shacl(data_file, shacl_file, module):
    data_graph = Graph().parse(data_file, format="application/rdf+xml")
    shacl_graph = Graph().parse(shacl_file, format="turtle")

    conforms, results_graph, results_text = validate(
        data_graph,
        shacl_graph=shacl_graph,
        inference='rdfs',
        serialize_report_graph=True
    )

    if conforms:
        print(f"✔ SHACL validation passed — the RDF data conforms to the {module} model.")
    else:
        print("❌ SHACL validation failed:")
        print(results_text)

if __name__ == "__main__":
    data = "data/mmo_usecase_patient001.rdf"
    validate_shacl(data, "../meta-mesh-ontology/ontology/mmo.ttl", "MMO")
    validate_shacl(data, "../core-domain-framework/ontology/cdf-mmo.ttl", "CDF")
    validate_shacl(data, "../aceso-module/ontology/aceso-mmo-module.ttl", "ACESO")
    validate_shacl(data, "../aware-module/ontology/aware-mmo-module.ttl", "AWARE")
    validate_shacl(data, "../go-module/ontology/go-mmo-module.ttl", "GO")
    validate_shacl(data, "../hitop-module/ontology/hitop-mmo-module.ttl", "HiTOP")
    validate_shacl(data, "../icd10-module/ontology/icd10-mmo-module.ttl", "ICD10")
    validate_shacl(data, "../iso37120-module/ontology/iso37120-mmo-module.ttl", "Iso37120")
    validate_shacl(data, "../loinc-module/ontology/loinc-mmo-module.ttl", "LOINC")
    validate_shacl(data, "../snomed-module/ontology/snomed-mmo-module.ttl", "SNOMED")
    validate_shacl(data, "../soho-module/ontology/soho-mmo-module.ttl", "SOHO")
    validate_shacl(data, "../umls-module/ontology/umls-mmo-module.ttl", "UMLS")
