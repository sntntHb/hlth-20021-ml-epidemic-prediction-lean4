# HLTH-20021: Lean 4 Mathematical Model Formalization for HLTH-20021: hlth-20021-ml-epidemic-prediction-lean4

[![Verify Lean 4](https://github.com/sntntHb/hlth-20021-ml-epidemic-prediction-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20021-ml-epidemic-prediction-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25467705.svg)](https://doi.org/10.5281/zenodo.25467705)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) resolution of the core methodological and statistical open problems in **HLTH-20021** (Faruk Obansa Muhammed, Austin Olom Ogar, Muhammad A. Suleiman, and Saleh El-Yakub Abdullahi, *"Machine Learning for Epidemic Outbreak Prediction: Recent Advances and Open Problems"*, *NIPES Journal of Science and Technology Research* **7**(4), si75, 2025, `doi:10.37933/nipes/7.4.2025.si75`).

## Main Formalized Theorems (`MLEpidemicPredictionResolution.lean`)

All theorems are proved over an arbitrary linearly ordered field `K`, with zero `sorry`, zero `admit`, zero custom `axiom`, and zero `native_decide`.

| # | Lean 4 Theorem | Mathematical Statement & Epidemic-ML Meaning |
|---|---|---|
| **1** | `brier_exact_decomposition`, `brier_strictly_proper`, `murphy_two_stratum_identity` | Proves exact expected Brier decomposition $p(1-q)^2 + (1-p)q^2 = p(1-p) + (q-p)^2 \ge p(1-p)$ (strict propriety at $q = p$) and the exact two-stratum Murphy Reliability $-$ Resolution $+$ Uncertainty identity. |
| **2** | `regime_shift_twostep_superlinear`, `interpolation_leakage_bias_strict` | Proves super-linear 2-step compounding drift $(g_2^2 - g_1^2)y > 2 g_1 (g_2 - g_1)y$ under variant growth-rate shift $g_2 > g_1 > 0$, and proves that non-causal interpolation strictly understates causal 1-step forecast error (explaining random k-fold CV optimism bias in epidemic time series). |
| **3** | `inverse_variance_ensemble_sos`, `ensemble_strictly_beats_both_models` | Proves via exact SOS identity $w^2 v_1 + (1-w)^2 v_2 - \frac{v_1 v_2}{v_1 + v_2} = (v_1 + v_2)\left(w - \frac{v_2}{v_1 + v_2}\right)^2 \ge 0$ that a hybrid mechanistic + ML inverse-variance ensemble strictly beats BOTH constituent models ($\frac{v_1 v_2}{v_1 + v_2} < \min(v_1, v_2)$). |
| **4** | `early_warning_ppv_below_half`, `cost_optimal_alarm_threshold_iff` | Proves the exact low-prevalence early-warning PPV ceiling ($\mathrm{PPV} < 1/2 \iff (1-\pi)\mathrm{FPR} > \pi\,\mathrm{Se}$) and the exact decision-theoretic alarm threshold $q > \frac{c_{\mathrm{FP}}}{c_{\mathrm{FP}} + c_{\mathrm{FN}}}$. |

## Verification

```bash
lean --version   # leanprover/lean4:v4.36.0
lean MLEpidemicPredictionResolution.lean
python3 verify_all.py
```

## Files
- `MLEpidemicPredictionResolution.lean`: Standalone zero-import Lean 4.36.0 formalization (`HLTH20021` namespace).
- `verify_all.py`: Independent randomized and exact-rational verification suite.

## Citation

- **Version DOI (v1.0.1):** [10.5281/zenodo.25467705](https://doi.org/10.5281/zenodo.25467705)
- **Concept DOI (all versions):** [10.5281/zenodo.25467704](https://doi.org/10.5281/zenodo.25467704)
- **Zenodo Record:** https://zenodo.org/records/25467705

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
