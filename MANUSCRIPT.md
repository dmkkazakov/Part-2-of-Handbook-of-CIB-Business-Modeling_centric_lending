# Execution Centric Corporate Lending

Reconstruction and consistency analysis of economic execution chains

Dmitry Kazakov · Independent Researcher · Corrected repository version 24 October 2026

## Abstract

This paper develops a conceptual framework for analysing corporate lending through economic execution chains. The proposed representation links payments, goods, documents and ownership over time. It defines a reconstruction objective and a consistency score that could combine these sources of evidence. The accompanying public release contains a synthetic transaction table with 15,000 records and 1,200 entity identifiers. It supports schema exploration and preliminary graph exercises; it does not implement the proposed reconstruction method or reproduce a comparison of predictive models. Earlier numerical claims about model performance and detection lead time are withdrawn from this repository version because the released materials do not substantiate them. The contribution is a research specification, a documented example dataset and an evaluation plan. Empirical validation remains future work.

## 1 Introduction

A corporate loan finances obligations within an operating process. A supplier may depend on a buyer's payment, a shipment may precede invoice acceptance, and an intermediary may separate the payment counterparty from the party performing the underlying contract. These relationships motivate analysis of the execution chain alongside borrower financial statements.

The research question is whether a bank can reconstruct a sufficiently reliable view of that chain from fragmented evidence and whether the resulting information improves a specified credit or monitoring decision. The current release specifies this question. It does not establish an improvement in credit losses, anomaly detection or production performance.

## 2 Related work and scope

Graph representations provide a way to describe relational structure [1]. GraphSAGE [2], temporal graph attention networks, or TGAT [3], and temporal graph networks, or TGN [4], offer candidate representation learning methods. Research on financial networks studies how exposures can transmit stress [5]. The FATF and Egmont Group report on trade-based money laundering describes typologies that can inform the design of future evaluation scenarios [6].

This paper proposes a banking application that connects these ideas. It does not claim that graph learning, optimal transport, temporal inference or network contagion is new. No exhaustive literature review or evidence of methodological priority is supplied. TGAT and TGN are distinct methods and are cited separately.

## 3 Execution chain representation

Represent a candidate execution chain as a typed temporal multigraph:

`G_exec = (V, E_money, E_goods, E_docs, E_control, tau, phi, psi)`

Here V contains entities; the four edge sets represent monetary transfers, goods movements, documentary links and ownership or control. The function tau maps observations to time; phi describes commodity transformations; psi links documentary evidence to events. Each implemented edge type would require an explicit schema, provenance and rules for missing or conflicting observations.

This is the proposed target representation. The released CSV contains sender and receiver identifiers, transaction attributes and dates. It has no separate goods, document or ownership edge tables and no ground-truth chain identifier. It therefore cannot by itself validate reconstruction of the complete representation.

## 4 Reconstruction objective

Let X denote observed evidence and pi a candidate chain. A possible probabilistic objective is:

`P(pi | X) proportional to P(X | pi) P(pi)`

An implementation must define the candidate space, likelihood, prior, temporal constraints and inference algorithm. The expression specifies an objective; it is not a fitted model or a reconstruction algorithm. Identifiability must be assessed when multiple chains explain the same evidence. A result should retain competing hypotheses and uncertainty rather than turn missing evidence into a confirmed relationship.

## 5 Consistency score

A proposed screening score is:

`C(pi) = alpha C_flow + beta C_time + gamma C_doc + delta C_topo - lambda R`

The first four terms measure flow alignment, timing, documentary agreement and structural plausibility; R is a defined risk penalty. Before combining them, an implementation must specify their units, scales and missing-data treatment. The weights must be fixed through an explicit calibration procedure using development data only. The resulting weighted score is not automatically a probability. No weights or calibrated components are estimated in this release.

## 6 Commodity and monetary alignment

Optimal transport is one candidate approach to matching distributions [7]. Applying it to trade requires a common economic basis: quantities cannot be compared directly with currency amounts. The implementation must define valuation, currency conversion, time windows, mass normalisation and the transport cost before interpreting a distance.

The earlier expression `C_flow = 1 - W_epsilon(mu_goods, mu_money)` is withdrawn as an operational definition because the distance scale and bounds were unspecified. A possible bounded mapping is `C_flow = exp(-D_flow / s)`, where D_flow is an explicitly nonnegative discrepancy and s is a strictly positive scale fixed on development data. This is a proposed mapping, not a validated choice. A regularised transport objective must not be assumed nonnegative without checking its definition. The released `flow_consistency` field is a synthetic input whose generating formula is not included; it is not presented as an implemented optimal transport score.

## 7 Temporal consistency

One possible timing penalty for an observation with expected time t_hat and positive scale sigma is `(t - t_hat)^2 / (2 sigma^2)`. For a chain, taking the exponential of the negative mean penalty produces a length-normalised compatibility score in (0, 1]. A product of unnormalised factors is not a calibrated probability and can penalise longer chains merely because they contain more events.

Expected event times, permissible ordering and uncertainty would need to be estimated or specified by process. The public CSV has one date per transaction; it lacks separate shipment, invoice, acceptance and settlement times. Temporal execution consistency and early detection lead time cannot be validated from those fields alone.

## 8 Documentary evidence and scenario labels

Contracts, invoices, shipment records and payment confirmations could contribute evidence with text, metadata, signatures and event links. Their agreement would require a specified extraction and validation method. The public table contains only synthetic `invoice_match` and `shipment_match` flags. It contains no underlying documents, signatures or extraction results.

Phantom shipments, circular trading, intermediary insertion and invoice manipulation remain candidate scenarios for a future generator. The existing `tbml_flag` and `sanctions_flag` are synthetic row labels. Their mechanism and chain-level ground truth are not supplied, so the labels do not establish that a particular trade typology has been simulated or detected. They are not determinations about actual persons or transactions.

## 9 Released dataset

The following counts are computed directly from the unchanged `execution_chain_dataset.csv`. The audit script and the complete machine-readable report are included in the repository.

| Property | Verified value |
| --- | --- |
| Transaction records and unique transaction identifiers | 15,000 |
| Distinct entity identifiers across sender and receiver | 1,200 |
| Commodity categories | 5 |
| Rows with tbml_flag equal to 1 | 1,019 of 15,000, or 6.7933% |
| Rows with sanctions_flag equal to 1 | 409 of 15,000, or 2.7267% |
| Rows with both flags equal to 1 | 28 |
| Observed date range | 1 January 2025 to 1 January 2026, inclusive |

The categories are Chemicals, Electronics, Machinery, Oil and Steel. They are values of a commodity field, not an industry classification. No count of execution chains can be inferred because the release has no chain identifiers or chain ground truth. The earlier figures of 12,000 entities, 95,000 transactions, 3,200 chains and 14 industries are not supported by the public release. The generation code, random seed and calibration source for this CSV are not supplied. The audit reproduces the description of the existing file; it does not reproduce its generation.

## 10 Evaluation plan

A future experiment should first define a single target and observation time. Transaction classification, chain reconstruction, credit risk prediction and detection lead time are different tasks and require different ground truth. A fair comparison should give each method the same information available at the decision time.

For transaction classification, candidate baselines include explicit rules, a tabular classifier, GraphSAGE and TGAT. These are proposed comparisons; they have not been run as part of this correction. The experiment must publish split dates, treatment of shared entities across splits, feature construction, model configurations, tuning budget, seeds and predictions. Synthetic flags must never be included as predictors of themselves. Any field generated from a target would also need to be excluded from predictive inputs.

Precision, recall, F1 and an explicitly defined precision-recall summary can then be reported with uncertainty over independent runs or resamples. The method for calculating the precision-recall summary must state whether it is average precision or a particular numerical integral. Chain reconstruction requires labelled edges or chains; lead-time evaluation requires onset times and an alert rule. Neither is provided by this release.

## 11 Empirical status and correction

This version reports no validated comparison of the five models listed in the earlier draft. The previous benchmark table, the claimed TBML recall of 0.89, sanctions recall of 0.84, 31% PR-AUC improvement and detection 11 to 23 days earlier are withdrawn as empirical claims. Training code, predictions, split definitions and run records sufficient to reproduce them are not present in the public repository.

The earlier table's numbers 0.88 and 0.75 differ by 0.13, or 13 percentage points, and their relative difference is `(0.88 / 0.75 - 1) x 100 = 17.33%`. This corrects the arithmetic only; it does not validate either value or establish an improvement. The original comparison values and figures are retained solely as labelled historical material in the correction record and figure archive.

## 12 Stress propagation model

A candidate linear state model is:

`S(t + 1) = (alpha I + W) S(t) + e(t)`

Here S is a vector of execution stress, W contains propagation coefficients and e contains external disturbances. The direction and units of W must match the edge definitions. This equation is an illustrative model specification; its parameters, stability and fit have not been estimated here. A credit intervention model would also need to define how funding changes cash flows, obligations and subsequent network states. No causal benefit of funding follows from this equation alone.

## 13 Computational requirements

No end-to-end complexity bound is established. Reading an edge list and sorting events have familiar costs, but they do not bound probabilistic reconstruction, optimal transport or graph model training. A defensible complexity claim requires a concrete algorithm, parameters controlling candidate chains and solver accuracy, and measured scaling. The earlier `O(|V| + |E| + T log T)` claim is withdrawn.

## 14 Banking implementation scope

A research implementation could ingest approved ERP, invoice and payment records, reconcile identifiers, retain source provenance and construct typed events. Candidate chain scores would need analyst review and a record of the evidence supporting each decision. Data access, model validation and the relevant institution's controls must be defined before operational use. The current repository supplies no production integration, underwriting engine or sanctions screening system.

## 15 Contribution and next steps

The contribution is the proposed unit of analysis and an explicit specification of the evidence needed to evaluate it. The next step is to publish a reproducible generator with chain ground truth, implement the reconstruction procedure and run comparisons on a common information set. Only then can predictive performance, execution lead time or economic effect be assessed. Validation on appropriately governed real data would be a separate stage.

## References

[1] Battaglia, P. W., et al. (2018). Relational inductive biases, deep learning, and graph networks. arXiv:1806.01261. https://arxiv.org/abs/1806.01261

[2] Hamilton, W. L., Ying, R., and Leskovec, J. (2017). Inductive Representation Learning on Large Graphs. NeurIPS. https://arxiv.org/abs/1706.02216

[3] Xu, D., Ruan, C., Korpeoglu, E., Kumar, S., and Achan, K. (2020). Inductive Representation Learning on Temporal Graphs. https://arxiv.org/abs/2002.07962

[4] Rossi, E., Chamberlain, B., Frasca, F., Eynard, D., Monti, F., and Bronstein, M. (2020). Temporal Graph Networks for Deep Learning on Dynamic Graphs. https://arxiv.org/abs/2006.10637

[5] Acemoglu, D., Ozdaglar, A., and Tahbaz-Salehi, A. (2015). Systemic Risk and Stability in Financial Networks. American Economic Review, 105(2), 564-608. https://doi.org/10.1257/aer.20130456

[6] FATF and Egmont Group (2020). Trade-based Money Laundering: Trends and Developments. https://www.fatf-gafi.org/en/publications/Methodsandtrends/Trade-based-money-laundering-trends-and-developments.html

[7] Cuturi, M. (2013). Sinkhorn Distances: Lightspeed Computation of Optimal Transportation Distances. https://arxiv.org/abs/1306.0895
