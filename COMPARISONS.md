# COMPARISONS — the framework against knowns

Run live `151800Z NOV 26` from `icosian-pf2`. **Nothing here is restated from memory** —
`131149Z` cost a fabricated formula for exactly that, and the rule it produced stands:
**a native cell CALLS the derivation that owns the claim; it never RESTATES one.**

    host/native_vs_sm.py      PASS 7   — derived-vs-assigned, two independent columns
    host/predictive_bench.py  11/11    — framework against measured

## GATED: PREDICTIONS vs MEASURED
| quantity | native | measured | agreement | grade |
|---|---|---|---|---|
| Koide Q | **2/3 exactly** | 0.666660511 | +0.0009% | THEOREM (R24) |
| m_μ/m_e | **206.770316** | 206.768283 | +0.0010% | THEOREM+ident |
| m_τ/m_e | **3477.47284** | 3477.22828 | +0.0070% | THEOREM+ident |
| √A_s = (φ/2)·ς | 4.59988491e−05 | 4.583e−05 | **0.51σ** | CROSS-LOCK |
| n_s | 0.9652201 | 0.9649 | **0.08σ** | closed form |
| Ω(native) = 1/3 | 0.333333333 | 0.3153 | 2.47σ | native field, **NOT CDM** |

The lepton ratios consume **no mass input**, and the SM makes no prediction there at all —
its Yukawas are free.

## ⛔ WHERE IT FAILS, AND WHY THE FAILURE IS CLEAN
`sin²θ_W = 1/φ³ = 0.236068` vs measured `0.23122` ⇒ **121.20σ**.
The gate's own words: **a CATEGORY ERROR, not a bad fit — THE FRAMEWORK HAS NO ENERGY SCALE,
so every observable that depends on RUNNING is outside it.** The SM computes it from `M_W/M_Z`
plus running; the framework has no such axis.
⚑ And that row carries a leak detector: *"if this ever reads <10σ the fence has broken and an
SM value has leaked into a native cell."*

## ⛔ PRINTED, NEVER SCORED — inversion-then-match (F17's own words)
`sin²θ_W = 1/φ³` and `Q_down = (13+2√6)/24`. **Agreement on these is GUARANTEED BY
CONSTRUCTION** — an inverted quantity cannot fail its own match.

## ⚑⚑ THE FENCES, WHICH ARE WHAT MAKE THE TABLE MEAN ANYTHING
1. **`native_vs_sm`'s decisive gate: every SM input was set to NONSENSE and every NATIVE cell
   stayed BIT-IDENTICAL.** Without it, "the framework predicts X" could be the SM's own number
   laundered through my code.
2. **`predictive_bench` plants faults that FIRE:** corrupting φ and ε breaks the √A_s
   cross-lock (0.51σ → 4.8σ).
3. **n_s discriminates on THE COUNT, not on φ** — and the file says so rather than hiding it:
   `120/118 → 8.27σ · 120/119 → 0.08σ · 120/120 → 8.36σ · 120/121 → 16.57σ`.
   **119 = 120 − 1.** A 1% error in φ costs 0.04σ; ±1 in the count costs >5σ.

## THE DERIVED-vs-ASSIGNED LEDGER (7 rows)
| | |
|---|---|
| NATIVE-DERIVES / SM-ASSIGNS | **2** — `N_c = 3` from the ramified prime of ℚ(√−3); charge quantisation from `order \| 30` |
| NATIVE-PREDICTS / SM-SILENT | **2** — Koide; the monopole (absent structurally, identity on 7200/7200) |
| NATIVE-ONLY | **1** — `Σ dim² = 120` |
| NATIVE-PREDICTS / SM-PARAMETERISES | **1** — m_μ/m_e |
| SM-COMPUTES / NATIVE-FAILS | **1** — `sin²θ_W` |

⇒ **The framework DERIVES what the SM ASSIGNS, PREDICTS what the SM leaves FREE, and FAILS
exactly where the SM COMPUTES** — and that failure has a single cause: no energy scale.

## ⚠ SCOPE, NOT BLURRED
- **Agreement does not validate.** Where the SM is silent, "we predict and it does not" is a
  statement about SCOPE, not correctness.
- **Ω = 1/3 is a STRUCTURAL FRACTION** (`cos 2ξ = 1/3` at the arbiter tilt, three curvature
  fields), reported as a DIFFERENT TEST from F17's frozen row, not as agreement with it.
- **NO ELECTRIC CHARGE IS COMPUTED.** F14: *"Q = T₃ + Y is MASS-FOUNDED and NOT used."* F9's Q
  is the Koide quadrature ratio — same letter, different object.
- This is the **F9/F16/F17 sector**. It is not evidence about the orbit work, and the orbit
  work is not evidence about this.

## ENGINE STATE AT THIS POINT
`pf-tops` 6 pairs · 87 gates · `PF_TOPS_VERIFIED` · adversarial 8/8 · pushed to
`github.com/KromeMint/pf-tops`.
Tops: `class` · `depth` · `coupling` · `retention` · `chiral` · `mass`.
⇒ NEXT, on the CO's order: **finish the CHARGE sector and the rest of the MASS**, using this
engine.
