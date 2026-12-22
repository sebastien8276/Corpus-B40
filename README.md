# Corpus B40 — RDF/SHACL Demonstrator

A slice of a personal physics knowledge base, modelled as an RDF graph.
The corpus is a versioned, falsifiable cosmology knowledge base: a chain of
identities linking the cosmological constant to a predicted 2.24787 meV boson,
with pre-registered spectral predictions, named "judges" (the future
measurements that can confirm or break them), and dated verification passes.

This demonstrator was produced with AI assistance, on purpose, as a first
hands-on approach to Semantic Web technologies: a concrete starting point
built on real, verifiable data.

## Files

| File | Content |
| --- | --- |
| `corpus-b40.ttl` | The data graph: a DCAT catalog with four Zenodo distributions, PROV-O provenance for every lemma (dated activities, named observational datasets), a SKOS controlled vocabulary for verdicts, four pre-registered addresses, two registered rivals, four judges, and example SPARQL queries in the comments. |
| `corpus-b40-shacl.ttl` | The shape graph: eight families of SHACL constraints (quantified addresses, verdict uniqueness and vocabulary, one judge per prediction, no dangling cross-references, dated activities, FAIR datasets, SKOS hygiene, literal datatypes). |

## Load and query (rdflib)

```bash
pip install rdflib
```

```python
from rdflib import Graph

g = Graph()
g.parse("corpus-b40.ttl")
print(len(g), "triples")

# All pre-registered addresses
q = """
PREFIX ex: <https://constantecosmologique.fr/corpus/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?label ?freq ?tol WHERE {
  ?a a ex:Address ;
     rdfs:label ?label ;
     ex:frequencyGHz ?freq ;
     ex:toleranceMHz ?tol .
}
"""
for row in g.query(q):
    print(row)
```

Three more ready-to-run queries are included as comments at the bottom of
`corpus-b40.ttl`: predictions with their judges, lemmas produced from a given
observational dataset, and the verdict distribution of the corpus.

## Validate (pySHACL)

```bash
pip install pyshacl
```

```bash
pyshacl -s corpus-b40-shacl.ttl corpus-b40.ttl
```

Or from Python:

```python
from pyshacl import validate
from rdflib import Graph

conforms, results_graph, results_text = validate(
    data_graph=Graph().parse("corpus-b40.ttl"),
    shapes_graph=Graph().parse("corpus-b40-shacl.ttl"),
)
print("Conforms:", conforms)
print(results_text)
```

## Provenance

The underlying research records are versioned and citable on Zenodo:

- Main article — *Planck's theorem, a falsifiable cosmology*: [10.5281/zenodo.23949407](https://doi.org/10.5281/zenodo.23949407)
- Global synthesis article: [10.5281/zenodo.25191308](https://doi.org/10.5281/zenodo.25191308)
- Measurements record: [10.5281/zenodo.24057270](https://doi.org/10.5281/zenodo.24057270)
- Working note: [10.5281/zenodo.24607128](https://doi.org/10.5281/zenodo.24607128)

The observational datasets used as evidence (ALMA 2013.1.00857.S, SMA
2023B-S052) are referenced inside the graph with their principal investigators
and original titles; the original tables are authoritative.

## Author

Sébastien Bouillet — [constantecosmologique.fr](https://constantecosmologique.fr)
