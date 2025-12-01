from rdflib import Graph

g = Graph()
g.parse("data/mmo_usecase_patient001.rdf", format="application/rdf+xml")

def run_check(name, query):
    print(f"\n▶ Checking: {name}")
    res = g.query(query)
    if len(res) == 0:
        print("✔ OK")
    else:
        print("❌ Issues found:")
        for row in res:
            print(row)

# 1. Check: each DataPoint must link to Patient
run_check(
    "Missing IAO_0000136 links",
    """
    SELECT ?dp WHERE {
        FILTER(STRSTARTS(STR(?dp), "http://purl.org/mit/mmo/usecase#"))

        ?dp a ?type .

        FILTER (
            ?type NOT IN (
                <http://hl7.org/fhir/Quantity>,
                <http://www.w3.org/2006/time#DurationDescription>,
                <http://www.w3.org/2006/time#TemporalEntity>,
                <http://xmlns.com/foaf/0.1/Person>,
                <http://purl.obolibrary.org/obo/OGMS_0000097>
            )
        )

        FILTER NOT EXISTS { 
            ?dp <http://purl.obolibrary.org/obo/IAO_0000136> ?p 
        }
    }
    """
)


# 2. Check: FHIR Quantity must have unit + code + system
run_check(
    "Malformed FHIR Quantities",
    """
    SELECT ?q WHERE {
        ?q a <http://hl7.org/fhir/Quantity> .
        FILTER NOT EXISTS { ?q <http://hl7.org/fhir/code> ?code }
        FILTER NOT EXISTS { ?q <http://hl7.org/fhir/system> ?system }
        FILTER NOT EXISTS { ?q <http://hl7.org/fhir/unit> ?unit }
    }
    """
)

# 3. Check: ICD10 entries must not use FHIR Quantity
run_check(
    "ICD-10 items incorrectly using FHIR Quantity",
    """
    SELECT ?dp WHERE {
        ?dp a <http://purl.org/mit/mmo/modules/icd10#F40.1> .
        ?dp <http://hl7.org/fhir/Quantity> ?q .
    }
    """
)

