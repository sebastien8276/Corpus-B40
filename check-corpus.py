# Corpus B40 — vérification locale du démonstrateur
# Prérequis : rdflib et pyshacl installés dans l'environnement courant.
# Lancement : python3 check-corpus.py
# Les deux fichiers corpus-b40.ttl et corpus-b40-shacl.ttl doivent être
# dans le même dossier que ce script.

from rdflib import Graph
from pyshacl import validate

# 1. Chargement du graphe de données
g = Graph()
g.parse("corpus-b40.ttl")
print(f"1. Graphe chargé : {len(g)} triplets.")

# 2. Première requête SPARQL : toutes les adresses préenregistrées
q = """
PREFIX ex:   <https://constantecosmologique.fr/corpus/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?label ?freq ?tol WHERE {
  ?a a ex:Address ;
     rdfs:label ?label ;
     ex:frequencyGHz ?freq ;
     ex:toleranceMHz ?tol .
}
"""
print("2. Adresses préenregistrées (label, GHz, tolérance MHz) :")
for row in g.query(q):
    print("   ", row)

# 3. Validation SHACL : le graphe de données contre le graphe de shapes
data = Graph().parse("corpus-b40.ttl")
shapes = Graph().parse("corpus-b40-shacl.ttl")
conforms, _, text = validate(data_graph=data, shapes_graph=shapes)
print(f"3. Validation SHACL — conforme : {conforms}")
if not conforms:
    print(text)
print("Terminé.")
