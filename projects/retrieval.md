# Can a search tell when it has no evidence?

[Portfolio](../README.md) · Independent experiment · December 2026

Before relying on an assistant to act on a record, I wanted to see which records a search would return. This offline study used invented business records and 32 development prompts. Twenty-six had supporting evidence. Six did not.

| Search method | All required records in the first five results | Returned something on unsupported prompts |
|---|---:|---:|
| Text matching | 17 of 26 | 6 of 6 |
| Restrict to the allowed scope | 18 of 26 | 6 of 6 |
| Also restrict to current records | 22 of 26 | 6 of 6 |
| Bilingual candidate | 26 of 26 | 6 of 6 |

The bilingual candidate covered every answerable case in this development set. It still returned results on every unsupported case. The experiment scored record selection only. It did not test the quality of an answer generated from those records.

## The question for Couras

A quote can mention shipping without stating a freight charge. The agent should point out the missing charge and ask the supplier about it before a buyer relies on a margin estimate. I would test that behavior separately from finding the quote.

This was a standalone study. The [Couras conversation test](../couras/engineering.md) inspected an actual local application request.

[Inspect the aggregate results](../evidence/retrieval.csv)
