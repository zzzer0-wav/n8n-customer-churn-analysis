# Dataset source and reproducibility

The inspected input is an exact byte match for `data/Telco-Customer-Churn.csv` in the official [IBM Telco Customer Churn repository](https://github.com/IBM/telco-customer-churn-on-icp4d). The original local download history was not recorded; content identity was verified during documentation by matching the local Git blob hash and byte length to IBM's published file.

| Provenance field | Value |
| --- | --- |
| Upstream repository | `IBM/telco-customer-churn-on-icp4d` |
| Pinned commit | `d5371f5d83a446ad5673cbcca3b814b926491f8a` |
| Source path | `data/Telco-Customer-Churn.csv` |
| Git blob SHA-1 | `3de7a612d1609f25f21a455bda77948729369002` |
| File size | 970,457 bytes |
| Raw shape | 7,043 rows × 21 columns |
| Raw SHA-256 | `16320C9C1EC72448DB59AA0A26A0B95401046BEF5D02FD3AEB906448E3055E91` |

## Obtain the file

Download the [pinned original CSV](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/d5371f5d83a446ad5673cbcca3b814b926491f8a/data/Telco-Customer-Churn.csv) and save it as `data/Telco-Customer-Churn.csv`. Review the upstream source and terms before use. From the project root, PowerShell can download and check it:

```powershell
Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/d5371f5d83a446ad5673cbcca3b814b926491f8a/data/Telco-Customer-Churn.csv' -OutFile 'data/Telco-Customer-Churn.csv'
Get-FileHash -LiteralPath 'data/Telco-Customer-Churn.csv' -Algorithm SHA256
```

The download command overwrites that local filename; preserve a different existing dataset first. If the hash does not match, inspect the downloaded content and line endings before treating it as the documented input.

Run the preserved `python/eda.py` from its own directory, as described in [setup](../docs/setup.md), to produce `data/Telco-Customer-Churn-Clean.csv`. Expected clean shape is 7,032 × 22, including `TenureGroup`. The clean output reproduced during review has SHA-256:

```text
A213AEC3B4989CCEB80D4F2370CF16F8DD79F0F7C4C72D6E987EDF2133C36FE0
```

Both CSVs are excluded from Git. The repository provides acquisition instructions, fingerprints, original transformation code, and verified expected outputs instead of redistributing the data.

## Attribution and licensing boundary

IBM publishes this dataset as part of its Telco churn code pattern. Its [README license statement](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/d5371f5d83a446ad5673cbcca3b814b926491f8a/README.md#license) describes the code pattern as Apache-2.0 and notes separate third-party terms. That statement is not treated here as a separately verified dataset license. No new dataset license or project-wide license is inferred or assigned by this documentation.

The upstream code pattern includes machine-learning examples; this project uses the CSV for descriptive analytics and reporting. It does not claim to implement IBM's predictive models. The inspected CSV has no currency column or dated customer-event sequence; do not infer currency or daily observations from it.

See [data and KPI definitions](../docs/data-and-kpis.md) for cleaning, the removed-record population effect, formulas, and sample limitations.
