from rdflib import Graph

def validate_rdfxml(path):
    g = Graph()
    try:
        g.parse(path, format="application/rdf+xml")
        print("✔ RDF/XML syntax is valid.")
    except Exception as e:
        print("❌ RDF/XML syntax error:")
        print(e)

if __name__ == "__main__":
    validate_rdfxml("data/mmo_usecase_patient001.rdf")
