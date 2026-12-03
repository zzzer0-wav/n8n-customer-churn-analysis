# Documentation validation

Checks performed on **3 December 2026** for this documentation package:

| Check | Result and scope |
| --- | --- |
| Preservation | Both Python scripts match the existing local originals byte for byte; the original project was not edited |
| Python syntax | Both preserved scripts compile successfully |
| Cleaning execution | Original `eda.py` ran successfully on a separate copy of the input with Python 3.12.14, Pandas 3.0.1 and NumPy 2.3.5 |
| Output reproducibility | Regenerated clean CSV has the same SHA-256 as the pre-existing clean CSV |
| Source identity | Raw CSV byte length and Git blob SHA-1 match IBM's file at the pinned commit in [data provenance](../data/README.md) |
| Independent CSV checks | Counts, churn/retention, Decimal billing sum, contract and tenure segments, raw-to-clean row integrity and tenure labels reconcile |
| Reference SQL cross-check | All four SELECT statements across the three `.sql` files execute unchanged in an in-memory SQLite database loaded with the verified 21-column customer mapping; counts, rates, segments and data-quality outputs match expected values |
| Original screenshots | Four selected PNGs are readable, match their source copies, and were visually inspected for exposed secrets or private destination identifiers |
| Documentation | Relative links point to included files and fenced code blocks are balanced |
| Publication exclusions | Local CSVs, private environment files, caches and unreviewed private exports are excluded |
| Credential-pattern scan | No matches for common Google/GitHub/Telegram token or private-key patterns in the text publication set; `.env.example` contains placeholders only |

The SQL cross-check verifies query logic on this dataset. It is **not a PostgreSQL integration test**: SQLite numeric storage and type rules differ from PostgreSQL `NUMERIC`. The billing sum was independently checked with Python `Decimal`; the SQLite sum was compared after rounding to two decimal places. PostgreSQL execution should still be verified against the intended Neon database.

No live Neon connection/write, Metabase query refresh, Gemini request, Telegram message, or scheduled n8n run was performed during these checks. The review process had no `DATABASE_URL`, and original service exports and credentials were not supplied. The PostgreSQL importer requires its driver and a private connection before it can be exercised end to end.

Pattern scans and screenshot inspection reduce accidental disclosure risk but are not an exhaustive security audit. They do not establish the safety of any future workflow export. See [the evidence record](evidence.md) for missing implementation artifacts and [setup](setup.md) for reproduction steps.
