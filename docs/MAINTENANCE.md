# Repository Maintenance Instructions

Execution Centric Corporate Lending

Corrected repository version 24 October 2026

## Existing repository

Maintain the existing repository Part-2-of-Handbook-of-CIB-Business-Modeling_centric_lending under the dmkkazakov account. A new repository and a new directory layout are not required for this correction. Keep the existing data and document paths so that current links remain valid.

## Before updating a version

1. Read README.md and CORRECTIONS.md to confirm the current empirical status.
2. Run `python scripts/audit_dataset.py --check-report docs/DATA_AUDIT.json` from the repository root. Investigate any mismatch before changing the recorded report.
3. Keep MANUSCRIPT.md and Execution_Centric_Lending_SSRN_Full.docx consistent. Update both if the scope, formulas, evidence or results change.
4. Keep the repository guide and this maintenance document aligned with the corresponding Markdown files in docs.
5. Render changed Word files and inspect every page for clipping, broken tables, missing symbols and unintended page breaks.
6. Preserve the unchanged original figures as labelled historical material. Do not reuse them as verified benchmark results.
7. Review the complete diff before committing. This correction does not require deletion or regeneration of execution_chain_dataset.csv.

## Adding empirical results

Publish the source data or generator, the target definition, observation cutoff, leakage controls, splits, configurations, seeds, predictions and scoring procedure with the result. Explain whether a precision-recall summary is average precision or an area computed with a specified integration convention. Chain reconstruction and lead-time comparisons require chain ground truth and event onset times. Add results only when the released evidence supports the claim.

## External manuscripts

Updating GitHub does not update SSRN or another publication platform. If a manuscript is revised externally, record its actual URL, version and date after the external update is confirmed. The existing Word filename contains SSRN for compatibility and does not itself establish publication or peer review.
