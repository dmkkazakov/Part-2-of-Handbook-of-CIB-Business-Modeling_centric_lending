# Execution Centric Corporate Lending

Research specification and a synthetic transaction dataset for studying economic execution chains in corporate lending.

**Status:** conceptual framework and example data. This repository does not currently implement chain reconstruction or provide a reproducible comparison of predictive models. The numerical benchmark claims in the earlier manuscript have been withdrawn from the corrected repository version. See [CORRECTIONS.md](CORRECTIONS.md).

## Verified data

The unchanged [`execution_chain_dataset.csv`](execution_chain_dataset.csv) contains:

| Property | Value |
| --- | --- |
| Transaction rows and unique transaction IDs | 15,000 |
| Distinct entities across sender and receiver | 1,200 |
| Commodity categories | 5 |
| Rows with `tbml_flag = 1` | 1,019 / 15,000 = 6.7933% |
| Rows with `sanctions_flag = 1` | 409 / 15,000 = 2.7267% |
| Rows with both flags | 28 |
| Date range, inclusive | 2025-01-01 to 2026-01-01 |

The five commodity values are Chemicals, Electronics, Machinery, Oil and Steel. They are not industry classifications. The CSV has no `chain_id`, chain ground truth, industry field, separate goods movements, document records or ownership links. Consequently, the flagged percentages describe **transaction rows**, not execution chains. The release does not include the original data generator, seed or calibration source.

## Contents

- [MANUSCRIPT.md](MANUSCRIPT.md) and [corrected Word manuscript](Execution_Centric_Lending_SSRN_Full.docx): matching descriptions of the conceptual framework, data and evaluation plan.
- [Repository documentation](GitHub_Documentation_Execution_Chain.docx): dataset fields and current release scope.
- [Repository maintenance instructions](GitHub_Upload_Instructions.docx): paths and verification steps for this existing repository.
- [scripts/audit_dataset.py](scripts/audit_dataset.py): standard-library audit of the released CSV and the arithmetic in the correction note.
- [docs/DATA_AUDIT.json](docs/DATA_AUDIT.json): recorded file hash, counts and integrity checks.
- [CORRECTIONS.md](CORRECTIONS.md): the correction history and treatment of unsupported claims.
- [archive/original_figures](archive/original_figures/README.md): unchanged figures extracted from the previous manuscript, retained as unvalidated historical material.

`README_GITHUB.md` remains as a pointer for existing links. No source data have been removed or regenerated.

## Reproduce the audit

Python 3.9 or newer is sufficient; no third-party packages are required.

```bash
python scripts/audit_dataset.py --check-report docs/DATA_AUDIT.json
```

The command checks the CSV schema, unique IDs, dates, numeric ranges, binary flags and observed counts against the recorded audit. It does not train a model, reconstruct a chain or reproduce the original generation process. To inspect a fresh report without changing any files:

```bash
python scripts/audit_dataset.py
```

## Dataset fields

| Field | Meaning and limitation |
| --- | --- |
| `transaction_id` | Unique row identifier |
| `sender`, `receiver` | Synthetic entity identifiers |
| `amount` | Synthetic positive amount; currency and unit are not documented |
| `commodity` | Commodity category |
| `invoice_match`, `shipment_match` | Synthetic binary indicators; no underlying documents supplied |
| `tbml_flag`, `sanctions_flag` | Synthetic row labels; not real-world compliance determinations |
| `flow_consistency`, `chain_stress` | Synthetic scores in [0, 1]; generating formulas are not supplied |
| `timestamp` | One transaction date; not a complete sequence of execution events |

## Research direction

The proposed framework combines monetary, goods, documentary and ownership evidence in a typed temporal graph. Its consistency components and reconstruction objective require implementation and calibration. GraphSAGE, TGAT and tabular methods are candidates for a future comparison; no ranking of these methods is established by the current release.

Before making an empirical claim, publish the generator or data provenance, target definition, observation cutoff, leakage controls, data splits, configurations, seeds and prediction files. Chain reconstruction and lead-time claims also require chain ground truth and event onset times. The detailed manuscript explains these requirements.

## Publication versions

The correction dated 24 October 2026 applies to the files in this repository. It does not update a manuscript hosted on SSRN or any other external platform. The retained Word filename contains `SSRN` for link compatibility; it is not confirmation of publication or peer review.
