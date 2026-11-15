#!/usr/bin/env python3
"""base.py -- THE TOP-PAIR CONTRACT. A top is a READ, not a calculation.

CO 151519Z: "letting the structure math do the math, staying native (thats what it means
really)". That is the definition this file enforces mechanically:

    A TOP TAKES A DATUM AND RETURNS THE VALUE ITS STRATUM CARRIES.
    IT NEVER TAKES AN INDEX. IT NEVER EVALUATES A FORMULA OVER DATA.

Two pairings exist and they are NOT the same thing, so they are named separately here:

  STATING / INJECTABLE   every top ships a clean module and a twin with plantable defects.
                         ⛔ A TOP IS NOT ACCEPTED UNTIL ITS TWIN HAS BEEN SHOWN TO FAIL.
                         rtl/tb_sieve72_core.sv compares against a reference and has never
                         been demonstrated to fire -- that is a ritual, and this is the fix.

  UP / DOWN              the CHIRAL pair, rtl/zshadow.sv:12 -- "36 up and 36 down ... the down
                         arm reads the conjugated state ... one netlist twice". conj IS the
                         inverse on the carrier (120/120). Only for tops whose physics is chiral.

=== THE VON NEUMANN TEST, AND IT IS MECHANICAL ===
⛔ A 9-entry select is a NAME->PLACE TABLE unless the datum chooses its own class.
  rtl/zshadow.sv:21 states it: "the shell is COMPUTED FROM THE PAIR, not looked up from a name."
  So `read()` takes a DATUM. Passing an int raises. And `shuffle_invariant` permutes the carrier
  and demands every answer be unchanged -- a stored table keyed on position dies under that;
  a content-addressed read cannot notice.
"""
import os
import random
import sys

# ⛔ THE CARRIER IS IMPORTED, NEVER RE-DERIVED. Re-deriving it would be the 110724Z failure
#   ("I READ THE LADDER'S SUMMARY INSTEAD OF THE REPO"). icosian-pf2 is read-only to us.
import os as _os
PF = _os.environ.get("ICOSIAN_PF2") or _os.path.abspath(
    _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "icosian-pf2"))
if not _os.path.isdir(PF):
    raise SystemExit(
        "icosian-pf2 not found at %r.\n"
        "  pf-tops imports it as a SIBLING checkout. Clone it next to this repo, or set\n"
        "  ICOSIAN_PF2=/path/to/icosian-pf2 in the environment." % PF)
if PF not in sys.path:
    sys.path.insert(0, PF)
from pf.carrier import Icosian, carrier, identity, generators     # noqa: E402,F401


class TopError(Exception):
    pass


class Top(object):
    """One physics read. Subclasses define stratum_of() and value_of().

    stratum_of(datum) -> a hashable label derived FROM THE DATUM'S OWN CONTENT
    value_of(stratum) -> the quantity that stratum carries

    read(datum) = value_of(stratum_of(datum)). That composition IS the whole machine.
    """

    name = "unnamed"
    owns = "NO DERIVATION CITED"          # which gated result owns this top's numbers

    def __init__(self, nodes=None):
        self.nodes = nodes or carrier()
        self._faults = set()

    # ---- the two halves a subclass must supply ----
    def stratum_of(self, q):
        raise NotImplementedError

    def value_of(self, s):
        raise NotImplementedError

    # ---- the contract ----
    # ⛔⛔ A TOP LIVES AT A LEVEL, AND MAY ONLY ACCEPT DATA OF THAT LEVEL.
    #   151530Z: read() hardcoded `isinstance(q, Icosian)`, which conflated "is a datum" with
    #   "is a NODE" -- so a SECTOR top, whose datum is a character, was refused by its own
    #   framework. pf/levels.py already owns this idea (NODE / EDGE / CLASS); the base class
    #   did not carry it. The REFUSAL RULE is unchanged and still absolute: an index is a name
    #   for a place and is rejected at every level. Only the admissible TYPE moves.
    LEVEL = "NODE"

    def accepts(self, d):
        """Is d a datum at this top's level? Subclasses override; the default is a node."""
        return isinstance(d, Icosian)

    def read(self, q):
        if not self.accepts(q):
            raise TopError("%s is a %s-level top; %s is not a %s-level datum. "
                           "An index is a name for a place."
                           % (self.name, self.LEVEL, type(q).__name__, self.LEVEL))
        return self.value_of(self.stratum_of(q))

    def strata(self):
        """The distinct strata actually realised on the carrier, as a sorted list."""
        return sorted({self.stratum_of(q) for q in self.nodes})

    def census(self):
        """stratum -> how many nodes carry it. Structure, reported as counts."""
        c = {}
        for q in self.nodes:
            s = self.stratum_of(q)
            c[s] = c.get(s, 0) + 1
        return dict(sorted(c.items()))

    # ---- fault injection: the INJECTABLE half of the pair ----
    FAULT_SITES = ()

    def plant(self, site):
        if site not in self.FAULT_SITES:
            raise TopError("%s is not a named fault site of %s. Sites: %s"
                           % (site, self.name, list(self.FAULT_SITES)))
        self._faults.add(site)

    def clear(self):
        self._faults = set()

    def planted(self, site):
        return site in self._faults


# ---------------------------------------------------------------- checks
def shuffle_invariant(top_factory, trials=3, seed=11):
    """⛔ THE VON NEUMANN DETECTOR. Shuffle the carrier; every read must be unchanged.

    A top that secretly keys on enumeration order dies here. A content-addressed read
    cannot notice the shuffle happened. pf/levels.py owns this idea; this is its top-pair form.

    ⛔⛔ NON-DEGENERACY IS PART OF THE TEST, AND IT IS NOT DECORATION -- 151519Z THIS CHECK
      WAS DEFEATED BY A PLANT THAT RETURNED None FOR EVERY NODE. `None == None` on all 120,
      so a top that had stopped answering at all passed an INVARIANCE test with full marks.
      A constant is trivially shuffle-invariant. ⇒ A TOP THAT SAYS NOTHING MUST NOT PASS.
    """
    base = top_factory()
    truth = {q: base.read(q) for q in base.nodes}
    vals = set(truth.values())
    if len(vals) < 2 or vals == {None}:
        return False                      # degenerate: constant, or answering nothing
    rng = random.Random(seed)
    for _ in range(trials):
        shuffled = list(base.nodes)
        rng.shuffle(shuffled)
        t = top_factory(shuffled)
        for q in shuffled:
            if t.read(q) != truth[q]:
                return False
    return True


def index_is_rejected(top):
    """A top must refuse an integer. If it accepts one, it is addressable by name."""
    try:
        top.read(0)
    except TopError:
        return True
    return False


class Report(object):
    """Minimal gate registry. PASS / FAIL / FAULT-DID-NOT-FIRE / UNCONTROLLED, like pf/gate."""

    def __init__(self, title):
        self.title = title
        self.p = self.f = self.nofire = self.unc = 0
        print("\n=== %s ===" % title)

    def say(self, s=""):
        print(s)

    def check(self, label, ok, fault=None, detail=""):
        """fault: the SAME predicate evaluated on a deliberately corrupted input.
        It must come back False, or the control could not have fired."""
        if fault is None:
            self.unc += 1
            tag = "UNCONTROLLED"
        elif fault:
            self.nofire += 1
            tag = "FAULT-DID-NOT-FIRE"
        elif ok:
            self.p += 1
            tag = "PASS"
        else:
            self.f += 1
            tag = "FAIL"
        print("  [%-18s] %s%s" % (tag, label, ("   " + detail) if detail else ""))

    def done(self):
        print("\n  PASS %d · FAIL %d · FAULT-DID-NOT-FIRE %d · UNCONTROLLED %d"
              % (self.p, self.f, self.nofire, self.unc))
        ok = self.f == 0 and self.nofire == 0 and self.unc == 0
        print("%s_%s" % (self.title, "VERIFIED" if ok else "FAIL"))
        return 0 if ok else 1
