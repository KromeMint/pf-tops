# ASSESSMENT — `pf-tops/`, a fresh top-pair stack for PrimeFramework physics
`151519Z NOV 26` · POSTURE **BUILD** · HAILO

CO: *"use this premise, letting the structure math do the math, staying native (thats what it
means really), and start fresh implementing top pairs for our physics calculations within our
PrimeFramework physics, using our corpus and field equations and the carrier structure."*

**He defined the word: NATIVE = THE STRUCTURE DOES THE MATH.** Not "cheap", not "0 DSP", not
"exact". If a quantity is a function of *where you are* in the carrier's own structure, it is
free — you read it. If it is not, it is luggage and must be carried, and saying so is a result.

## THE PREMISE THIS IS BUILT ON — MEASURED THIS WATCH, NOT ASSUMED
From sieve72: **divisibility is subgroup membership.** The tick group `⟨C⟩ ≅ ℤ/30` (4 orbits of
30 on the 120, measured); its subgroup lattice and the divisor lattice of 30 are the same poset
(`ord⟨C^k⟩ = 30/gcd(k,30)`, 0 mismatches on all 30 phases); *"n divisible by p"* and *"the phase
lies in the index-p subgroup"* are the same set for p = 2,3,5; and a survivor is exactly a phase
that **generates** the group (`{coprime to 30}` ≡ `{generates ℤ/30}`, both `{1,7,11,13,17,19,23,29}`,
count φ(30) = 8). **Nothing is evaluated. The machine stores a position.**
⇒ **ONE LATTICE, THREE READS:** MEMBERSHIP (sieve72) · FIELD (`pf/nonunify.py:33`) · HOSTING
(measured `151600Z`: `cos(2π/k)` is `±φⁿ2ᵏ` for k ∈ {1,2,3,5,6,10} and **outside ℚ(φ) entirely for
k ∈ {15,30}** ⇒ hosted ⟺ `15 ∤ k` ⟺ the stratum does not mix the 3-sector and the 5-sector).

## WHAT A "TOP PAIR" IS HERE — AND THERE ARE TWO PAIRINGS, NOT ONE
⚠ **The codebase already uses "TOP PAIR" for the CHIRAL pair** — `rtl/zshadow.sv:12`: *"TOP PAIR:
36 up and 36 down. The up arm reads the state as the tick leaves it; the down arm reads the
conjugated state… one netlist twice."* Same 36/36 as `finder72`.
⚠ **The CO separately asked for "stating and injectible top versions as pairs."** That is the
verification twin, not the chirality.
⇒ **BOTH, DELIBERATELY, AND NAMED SEPARATELY SO THEY ARE NEVER CONFLATED:**
  · **STATING / INJECTABLE** — every top ships `top_X.py` and `top_X_inj.py`. The injectable twin
    is the *same read* with a named defect plantable at a named site. **A top is not accepted
    until its twin has been shown to FAIL.**
  · **UP / DOWN** — where the physics is chiral, the top carries both arms, the down arm reading
    the conjugated state. `conj` IS the inverse on the carrier (gated `151041Z`, 120/120).

## NATIVITY — the five questions
**NATIVITY.** Every top's output is a function of a **stratum**: the conjugacy class (read from the
w-limb, a COMPLETE class invariant — 9 limbs ↔ 9 classes, bijective, measured `151041Z`), the
element order, or the tick phase. **No top evaluates a polynomial, divides, or walks a counter
over data.** Where a top returns a number, that number is selected by stratum, and the selection
is DERIVED in the same file. ⛔ Exact `ℤ[φ]` integer pairs throughout; no float in any gate; no
mass, no energy, no mass-energy equivalence, no SM token.

**NECESSITY.** `claims-index.py` (5,128 claims): `stating` 0, `injectable` 0, `stratum` 0,
`class index` 0. `top pair` returns only `zshadow.sv` (chiral) and a `host/` correction note.
**The stating/injectable top-pair architecture does not exist.** What *does* exist and is NOT
rebuilt: the carrier itself (`pf/carrier.py` is imported, never re-derived — re-deriving it would
be the `110724Z` failure), and the individual physics results, which these tops *read from*.
⚠ The honest risk here is building a wrapper around solved work. **Guard: a top earns its place
only if it makes the STRUCTURE explicit — stratum in, value out — rather than restating a result.
`131149Z`: a native cell CALLS the derivation that owns the claim; it never RESTATES one.**

**LINEAR.** Nothing accumulates. Each top is a read. The one search in the stack — building the
class/order/phase strata from the carrier — happens **once at import**, exactly as `pf/word.py`'s
BFS does, and is declared as a search rather than hidden.

**CONTAMINATION.** ⛔ **The central hazard, and the one most likely to sink this: a 9-entry select
is a NAME→PLACE TABLE unless the datum chooses its own class.** `rtl/zshadow.sv:21` states the
test exactly — *"the shell is computed from the pair, not looked up from a name."* So every top
must take the **datum** and derive its stratum from the datum's own limbs. **No top may accept an
integer index as its input.** That is checked mechanically: `shuffle the carrier and every answer
must be unchanged` (`pf/levels.py`'s detector, the von Neumann test).

**TAPPABILITY.** Each top exposes `strata()` and `read(datum)` at module level so the next
question can be asked without rebuilding. Tops compose by stratum, not by value.

## THE FIRST TOPS, AND WHY THESE
1. **`top_class`** — datum → conjugacy class. **Everything else keys off it**, because the w-limb
   is a complete class invariant. Zero arithmetic: the class is two integers already riding with
   the node.
2. **`top_depth`** — class → causal depth. `151041Z` measured that each of the 9 J-values sits at
   exactly one Cayley distance, and the stack already names diameter 5 as **R7's causal depth**.
   This top exists to prove **composition**: a top reading another top's stratum, still with no
   arithmetic.

## THE CONTROLS THAT MUST FIRE
1. ⛔ **EVERY TOP'S INJECTABLE TWIN MUST FAIL WHEN PLANTED.** Not "would fail" — *shown*. The
   September benches compare against a reference and have **never been demonstrated to fire**
   (`tb_sieve72_core.sv`), which is the ritual I am not repeating.
2. ⛔ **SHUFFLE INVARIANCE.** Permute the carrier; every top's output must be unchanged. A stored
   table keyed on position dies; a content-addressed read cannot notice.
3. ⛔ **EXACT COUNTS ON STRUCTURE** — 9 classes, 120 nodes, 30 phases, 4 orbits. Never `>=`.
4. ⛔ **A FAULT ARM CORRUPTS A VALUE, NEVER AN ARGUMENT POSITION** (`151035Z`: `J` is symmetric in
   `A,B,C`, so a rotated triple could never fire).

## NOT
⛔ **NO RTL, NO SYNTHESIS, NO SILICON.** The CO's order stands, and after `150953Z` I do not
assert a fabric property from a Python module. These tops define the structural contract an RTL
top would implement; **the RTL follows a proven contract or not at all.**
⛔ **NO NEW PHYSICS CLAIMED.** These tops make existing, gated results *structural*. Where a top
reports a number, the derivation that owns it is cited and called, not restated.
⛔ **NOTHING IN `icosian-pf2` IS MODIFIED.** Fresh tree; the carrier is imported read-only.
