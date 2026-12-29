# Evaluation Rubric (v0.1)
Sub-scores:
- **Keyword_F1 (0–1)**: presence of required concepts.
- **Numeric (0–1)**: numeric targets within tolerance.
- **Units (0–1)**: required units appear.
- **SMILES_Validity (0–1)**: expected SMILES present & parseable by RDKit.
- **Reasoning (0–1)**: connective markers, step structure, few hedges.
- **Overall (0–100)**: 0.35*K + 0.35*N + 0.1*S + 0.2*R (units multiply numeric).
Limitations: rule-based proxy, not a replacement for expert review.
