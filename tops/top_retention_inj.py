#!/usr/bin/env python3
"""top_retention_inj.py -- THE INJECTABLE HALF OF top_retention.

  norm_drops_cross   N = p^2 - q^2, dropping the pq cross term   -> the RATIO moves
  accept_any_norm    call everything hosted                      -> the 4-of-9 count breaks
  host_from_mu       test mu for hosting instead of tau          -> the wrong set is hosted

⛔ norm_drops_cross is the one worth watching: N(p + q.phi) = p^2 + pq - q^2, and the cross
  term is EXACTLY what makes the norm a Q(phi) norm rather than a difference of squares.
  Drop it and the arithmetic still runs, still returns integers, and is silently wrong --
  the failure mode a plant exists to catch.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report                                        # noqa: E402
from tops.top_retention import TopRetention, pow4                   # noqa: E402


def planted(site):
    t = TopRetention()
    t.plant(site)
    return t


def main():
    R = Report("top_retention_inj -- EVERY PLANT MUST BREAK THE TOP")
    clean = TopRetention()
    chis = clean.c.sectors()
    base_h = [bool(clean.read(c)) for c in chis]
    base_r = [clean.ratio(c) for c in chis]

    R.check("the CLEAN top hosts EXACTLY 4 of 9",
            sum(base_h) == 4,
            fault=sum(base_h) == 9,
            detail="baseline, so 'a plant broke it' means something")

    t = planted("accept_any_norm")
    n = sum(1 for c in chis if t.read(c))
    R.check("PLANT accept_any_norm    breaks the 4-of-9 count",
            n != 4, fault=n == 4,
            detail="%d of 9 now 'hosted'" % n)

    t = planted("host_from_mu")
    got = [bool(t.read(c)) for c in chis]
    R.check("PLANT host_from_mu       hosts a DIFFERENT set (tau vs mu is not the same test)",
            got != base_h, fault=got == base_h,
            detail="hosting mu instead of tau = 1/(1-mu) selects %d sectors, not the same 4"
                   % sum(got))

    t = planted("norm_drops_cross")
    moved = sum(1 for c, r in zip(chis, base_r) if t.ratio(c) != r)
    R.check("⛔ PLANT norm_drops_cross MOVES THE RATIO -- the pq cross term is load-bearing",
            moved > 0, fault=moved == 0,
            detail="%d of 9 ratios change. N(p+q.phi) = p^2 + pq - q^2; without the cross "
                   "term it is a difference of squares, which still returns integers and is "
                   "silently wrong." % moved)

    R.say()
    R.say("  ⛔ AND THE BUG THIS TOP COST ME, 151630Z: the dim-1 sector has dim - chi(S) = 0,")
    R.say("    so its ratio is 0, and `while a < 1: a *= 4` NEVER ESCAPES ZERO. A 10-minute")
    R.say("    hang on the conserved singlet. The guard existed inside is_hosted() and I")
    R.say("    DUPLICATED THE LOOP IN A GATE WITHOUT IT. Now one copy, in pow4(), which")
    R.say("    returns None for zero so the caller must handle the singlet explicitly.")
    R.check("pow4 returns None on zero rather than looping forever",
            pow4(0) is None,
            fault=pow4(0) is not None,
            detail="the guard is load-bearing, not defensive")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
