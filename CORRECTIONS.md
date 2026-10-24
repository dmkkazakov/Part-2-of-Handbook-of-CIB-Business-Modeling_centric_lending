# Repository correction record

## 24 October 2026

This correction aligns the manuscript and repository documentation with the material actually released. It replaces unsupported empirical claims with an explicit research specification and evaluation plan. It does not change SSRN or another externally hosted manuscript.

The reviewed base commit was `d2a248ef3ccbb7273c264301e650e1dfde4fcf97`. The transaction CSV is unchanged. Its SHA-256 is `f816921442d997f020f3087f3f359e3199e7f3e9470bf1e5a2a0055f613b60ec`. The facts below can be checked with `python scripts/audit_dataset.py --check-report docs/DATA_AUDIT.json`.

| Earlier statement | Correction |
| --- | --- |
| 12,000 entities and 95,000 transactions | The released file has 1,200 distinct entity identifiers and 15,000 unique transaction rows. No larger dataset is supplied. |
| 3,200 execution chains | No chain identifier or labelled chain ground truth is supplied, so this count is withdrawn. |
| 14 industries in the manuscript; 5 industries in the README | No industry field is present. The CSV contains five commodity categories. |
| About 7% TBML chains and 3% sanctions chains | Row labels occur in 1,019 / 15,000 rows (6.7933%) and 409 / 15,000 rows (2.7267%) respectively. These are row prevalences, not chain statistics. |
| A developed adversarial generator | The public release contains a static synthetic CSV but no generator, seed or calibration record. Scenario mechanisms are therefore not independently reproducible from this release. |
| Five-model benchmark results; recalls 0.89 and 0.84; detection 11 to 23 days earlier | Withdrawn as empirical claims. The repository does not supply the model implementations, predictions, splits and run records required to substantiate those results. |
| 31% PR-AUC improvement | The old table's 0.88 versus 0.75 corresponds arithmetically to +0.13, or +13 percentage points, and +17.33% relative. Both values remain unverified; the corrected arithmetic is not a new result. |
| `1 - W_epsilon` as a consistency score | The unscaled definition is withdrawn. The manuscript explains common units, a nonnegative discrepancy and a positive calibration scale as prerequisites for a proposed bounded score. |
| A probabilistic weighted consistency score | A weighted sum is treated as a screening score until calibration and a probabilistic interpretation are established. |
| `O(V + E + T log T)` reconstruction complexity | Withdrawn because no concrete reconstruction algorithm or derivation is supplied. |
| Xu et al. attributed the TGN paper | TGAT (Xu et al.) and TGN (Rossi et al.) are cited separately with verified primary links. |

## Historical comparison values

The following table records values removed from the earlier manuscript. **They are unverified historical claims, not benchmark results, targets or recommended performance figures.** They are retained only to identify exactly what was corrected.

| Earlier row label | Precision | Recall | F1 | PR-AUC |
| --- | --- | --- | --- | --- |
| Rule-based AML | 0.41 | 0.42 | 0.41 | 0.38 |
| Borrower Scoring | 0.36 | 0.36 | 0.35 | 0.31 |
| GraphSAGE | 0.72 | 0.71 | 0.71 | 0.69 |
| TGAT | 0.79 | 0.77 | 0.78 | 0.75 |
| Execution-Centric | 0.91 | 0.89 | 0.90 | 0.88 |

Arithmetic only:

- `(0.88 - 0.75) = 0.13`, or 13 percentage points.
- `(0.88 / 0.75 - 1) * 100 = 17.3333...%` relative to the TGAT row.
- `(0.88 / 0.69 - 1) * 100 = 27.5362...%` relative to the GraphSAGE row.

No new model experiment was run to produce this correction. The original three embedded figures are preserved byte-for-byte in [archive/original_figures](archive/original_figures/README.md), with their status stated next to the file list. They are omitted from the active manuscript to avoid presenting them as experimental evidence.

## Version consistency

`MANUSCRIPT.md` and `Execution_Centric_Lending_SSRN_Full.docx` contain the same corrected manuscript text. Both supporting Word documents describe the current repository paths and data limitations. `README.md` is the main entry point, while `README_GITHUB.md` remains a compatibility pointer. No existing data files are deleted or regenerated.
