# pf-tops — PrimeFramework physics as top pairs

`151519Z NOV 26`. CO: *"letting the structure math do the math, staying native (thats what it
means really), and start fresh implementing top pairs for our physics calculations."*

**`run_all.py` → `PF_TOPS_VERIFIED`. 2 pairs, 22 gates, 0 FAIL · 0 FAULT-DID-NOT-FIRE · 0 UNCONTROLLED.**

## THE PREMISE
**NATIVE = THE STRUCTURE DOES THE MATH.** Not "cheap", not "0 DSP", not "exact".

From sieve72, measured this watch: divisibility is **subgroup membership**. The tick group
`⟨C⟩ ≅ ℤ/30` (4 orbits of 30 on the 120); its subgroup lattice *is* the divisor lattice of 30;
*"n divisible by p"* and *"the phase is in the index-p subgroup"* are the same set; a survivor is
exactly a phase that **generates** the group. **Nothing is evaluated — the machine stores a
position.** One lattice, three reads: **membership** (sieve72) · **field** (`pf/nonunify.py:33`) ·
**hosting** (`cos(2π/k)` is `±φⁿ2ᵏ` for k ∈ {1,2,3,5,6,10}, outside ℚ(φ) for {15,30} ⇒ hosted ⟺
the stratum doesn't mix the 3- and 5-sectors).

So a top is: **datum in → its stratum → the value that stratum carries.** No formula over data.

## TWO PAIRINGS, NAMED SEPARATELY SO THEY ARE NEVER CONFLATED
⚠ The codebase already uses **"TOP PAIR"** for the **chiral** pair — `rtl/zshadow.sv:12`:
*"36 up and 36 down… the down arm reads the conjugated state… one netlist twice."* Same 36/36 as
`finder72`. The CO separately asked for **"stating and injectible top versions as pairs."**
Those are different pairings and this stack carries both:

- **STATING / INJECTABLE** — `top_X.py` + `top_X_inj.py`. **A top is not accepted until its twin
  has been shown to FAIL.** `run_all.py` enforces it.
- **UP / DOWN** — the chiral arms, for tops whose physics is chiral. `conj` IS the inverse on
  the carrier (120/120). *Not yet exercised — no top here is chiral.*

## THE TOPS
| top | stratum | value | owns the derivation |
|---|---|---|---|
| `top_class` | the **w-limb pair** (2 integers already riding with the node) | element order; `order\|30` charge predicate | `pf/holotop.py` 151041Z (w-limb a COMPLETE class invariant, 9↔9) · `pf/selftest.py:142` |
| `top_depth` | **the same stratum** — adds none | causal depth (Cayley distance from e) | `pf/scale_bridge.py:104` + `pf/shadow.py:149` (both PRIOR) · R7 via `host/tg_relaxation_twobody.py:14` |

**The composition law: TOPS COMPOSE BY STRATUM, NOT BY VALUE.** `top_depth` consumes
`top_class`'s stratum and returns a different quantity. Gated: both expose the identical 9 strata,
so the second physics read costs no new structure.

⚑ `order | 30` selects 90 of 120 — everything **except** the 30 order-4 nodes, because `4 ∤ 30`.
The same 4 that makes quark charge relative, falling out of the stratum rather than being imposed.

## THE LOAD-BEARING CHECKS
1. **A top REFUSES an integer.** `read(0)` raises. An index is a name for a place.
2. **SHUFFLE INVARIANCE** — permute the carrier, every read unchanged. A stored table keyed on
   position dies; a content-addressed read cannot notice.
3. **EVERY PLANT MUST FIRE** — `stratum_from_vector` 100/120 wrong, `stratum_drop_phi` 48/120 and
   9→5 strata, `value_shift` 96/120, `off_by_one` breaks the census, `break_class_function` breaks
   class-constancy, and **`index_addressable` dies under shuffle**.
4. **EXACT COUNTS ON STRUCTURE** — 9 strata, sizes `[1,1,12,12,12,12,20,20,30]`; depth census
   `{0:1,1:12,2:32,3:42,4:32,5:1}`.

## ⛔ TWO DEFECTS THE HARNESS CAUGHT IN MY OWN GATES, KEPT BECAUSE THEY GENERALISE
**1. THE SHUFFLE DETECTOR WAS DEFEATABLE BY A TOP THAT STOPPED ANSWERING.** My first
`index_addressable` plant returned a stratum key that did not exist, so `value_of` returned `None`
for every node — and `None == None` on all 120 **passed the invariance test with full marks**.
⇒ **A CONSTANT IS TRIVIALLY SHUFFLE-INVARIANT; INVARIANCE ALONE IS NOT A TEST.**
`shuffle_invariant` now rejects a degenerate output, and the plant returns real values chosen by
position. The `collapse` plant in `top_depth` exists to keep that rule honest.

**2. A VALUE COUNT IS NOT A CLASS INVARIANT.** My fault arm for "the w-limb is the right stratum"
compared **counts** — and the vector limb *also* takes 9 values, so it could never fire. The arm
now asks whether the limb is **constant on conjugacy classes**, which is the actual property.

## NOT
⛔ **NO RTL, NO SYNTHESIS, NO SILICON.** These tops define the structural contract an RTL top
would implement. **The RTL follows a proven contract or not at all** — `150953Z` cost 1251 CARRY8
for skipping that.
⛔ **NO NEW PHYSICS.** Every number is owned by a cited, gated derivation that the top **calls**;
no top restates one (`131149Z`: restating is where fabrication hides). Where a result is prior
work it is labelled PRIOR in the file, including in gate text.
⛔ **`icosian-pf2` IS NOT MODIFIED.** The carrier is imported read-only; re-deriving it would be
the `110724Z` failure.
⛔ **NO DYNAMICAL CLAIM** for the depth. R7 names it a causal depth; nothing here says a system
evolves along it.

## NEXT, IN ORDER
1. `top_phase` — the tick position in ℤ/30, which makes the sieve's membership read a *physics*
   top and closes the loop back to sieve72.
2. `top_retention` — the nine `τ_d`. MEMORY records 4 of 9 hosted with `odd(12600) = 3·5·7`
   censusing the other five, and **the 7 there has no subgroup in the tick group** — the same
   unhostable prime sieve72 had to carry. **The open question: do the nine retentions stratify by
   the tick's subgroup lattice the way the eight cosines did?** If they do, `zresolv9`'s 2,523
   CARRY8 stops being an optimisation problem and becomes a structural read.
3. A chiral top, to exercise the up/down arm pairing that is defined but unused.
