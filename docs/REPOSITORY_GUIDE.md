# Execution Chain Repository Documentation

Corrected repository version 24 October 2026

## Purpose and current scope

This repository contains a conceptual specification for execution-centric lending and a static synthetic transaction table. It supports inspection of a candidate schema and simple graph exercises. It does not supply a chain reconstruction algorithm, an adversarial generator, model training runs or a validated benchmark. The current manuscript and CORRECTIONS.md explain the limits of the earlier claims.

## Current files

| File or directory | Purpose |
| --- | --- |
| README.md | Main repository description and verified data counts |
| README_GITHUB.md | Compatibility pointer to the current README |
| MANUSCRIPT.md | Corrected manuscript in reviewable text form |
| Execution_Centric_Lending_SSRN_Full.docx | Matching Word manuscript; filename retained for existing links |
| execution_chain_dataset.csv | Unchanged synthetic transaction data |
| scripts/audit_dataset.py | Standard-library data and arithmetic audit |
| docs/DATA_AUDIT.json | Recorded audit, including the CSV hash |
| CORRECTIONS.md | Withdrawn claims, corrected arithmetic and provenance |
| archive/original_figures | Unvalidated figures retained from the previous manuscript |

There are no data, notebooks or model source directories in the released layout. Those directories were proposed by an earlier packaging guide and are not evidence of existing implementations. The scripts directory now contains only the data audit.

## Dataset description

The file has 15,000 unique transaction rows, 1,200 distinct entity identifiers and five commodity categories. TBML labels occur in 1,019 rows (6.7933%) and sanctions labels in 409 rows (2.7267%); 28 rows have both labels. The date range is 1 January 2025 to 1 January 2026, inclusive. All of these figures describe the released synthetic table, not a bank portfolio.

The table contains transaction_id, sender, receiver, amount, commodity, invoice_match, shipment_match, tbml_flag, sanctions_flag, flow_consistency, chain_stress and timestamp. Currency and amount units are undocumented. The score-generating formulas and original generation code are not supplied. The flags are synthetic row labels; no real-world compliance determination should be inferred from them.

There are no chain identifiers, industry classifications, separate goods or ownership edges, or underlying documents. Invoice and shipment indicators do not establish the presence of the corresponding documents. Proposed scenarios such as phantom shipments, circular trade and intermediary insertion require a future generator with explicit ground truth.

## Verification

Run the following command from the repository root using Python 3.9 or newer:

```text
python scripts/audit_dataset.py --check-report docs/DATA_AUDIT.json
```

The audit validates the released schema, values, counts and file identity. It does not train a model or substantiate the withdrawn performance claims. Any external SSRN version must be updated separately; changing this repository does not replace an externally hosted manuscript.
