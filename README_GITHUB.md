
# Execution-Centric Corporate Lending Dataset

Synthetic benchmark dataset for:
- Execution Chain Reconstruction
- TBML Detection
- Sanctions Rerouting Detection
- Commodity-Money Divergence Analysis
- Graph-Based Corporate Lending

## Dataset Parameters

- Entities: 1,200
- Transactions: 15,000
- Industries: 5
- TBML Chains: ~7%
- Sanctions Chains: ~3%

## Key Columns

- sender / receiver
- amount
- commodity
- invoice_match
- shipment_match
- tbml_flag
- sanctions_flag
- flow_consistency
- chain_stress

## Core Formula

C(π)=αC_flow+βC_time+γC_doc+δC_topo−λR

## Recommended Baselines

- XGBoost
- GraphSAGE
- TGAT
- Graph Attention Networks

## Research Tasks

1. Execution chain reconstruction
2. Dynamic graph anomaly detection
3. TBML classification
4. Sanctions rerouting detection
5. Execution stress propagation
