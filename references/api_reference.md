# Public source endpoints
Use official pages to verify current access and terms. The download helper does not perform scientific validation.

| Resource | Entry / service |
|---|---|
| UniProt | https://www.uniprot.org/uniprotkb/P37840/entry ; REST `https://rest.uniprot.org/uniprotkb/{accession}.json` and `.fasta` |
| RCSB PDB | `https://www.rcsb.org/structure/{id}` ; `https://data.rcsb.org/rest/v1/core/entry/{id}` ; search https://search.rcsb.org/ |
| Coordinates | `https://files.rcsb.org/download/{id}.cif` (preferred), `.pdb` (if supported); consult entry downloads for assembly-specific files |
| wwPDB | https://www.wwpdb.org/validation/validation-reports ; validation link on each PDB entry; classic ID XML: `https://files.rcsb.org/pub/pdb/validation_reports/{id[1:3]}/{lower_id}/{lower_id}_validation.xml.gz` |
| PDBe | https://www.ebi.ac.uk/pdbe/ ; https://www.ebi.ac.uk/pdbe/docs/sifts/ |
| EMDB | `https://www.ebi.ac.uk/emdb/EMD-{number}` ; choose map/half-map downloads from entry |
| BMRB | https://bmrb.io/ |
| PED | https://proteinensemble.org/ ; search by accession, inspect entry and ensemble before downloading |
| AlphaFold DB | https://alphafold.ebi.ac.uk/ ; `https://alphafold.ebi.ac.uk/api/prediction/{accession}` returns version-specific links where available |
| PubMed / Europe PMC / Crossref | https://pubmed.ncbi.nlm.nih.gov/ ; https://europepmc.org/ ; https://api.crossref.org/ |
| Integrity | https://pubpeer.com/ ; https://retractionwatch.com/ ; publisher notices; publicly accessible WeChat articles as leads |

Respect access controls, use backoff and record unavailable resources. Never store credentials in repository. Validate downloaded file types and hashes; inspect scientific validation separately.
