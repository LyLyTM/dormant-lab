"""Exact census of dormant-trait transfer in distilled generators.

Toy formalisation inspired by the abstract of arXiv:2612.40267
(Luo, Zheng, Li): a distilled student inherits a teacher trait that the
distillation data never exercise and its own samples never show.  The
trait lives in shared weights, so matching the teacher on any content
moves the student a fraction ``p`` of the way along the teacher's
change, stopping short of the read-out threshold ``tau``; amplifying
the weight change by ``k`` wakes the trait at ``k* = tau / p``, and
stacking sibling adapters at normal strength wakes it too.

This lab does not reproduce the paper (abstract only).  It enumerates
small exact worlds with :class:`fractions.Fraction`: the (p, tau)
census, where p comes from (shared-weight fraction x matching
strength), sibling-adapter stacking, training-step approach, collateral
amplification of the intended behaviour, blind-scan audit over
object-attribute pairs, and two-step removal under direction error.
"""

from fractions import Fraction
from itertools import product

F = Fraction

P_GRID = tuple(F(i, 10) for i in range(1, 10))      # transfer fraction
TAU_GRID = tuple(F(j, 10) for j in range(1, 10))    # read-out threshold


def k_star(p, tau):
    """Amplification at which the trait reads out: k* = tau / p."""
    return tau / p


def census_ptau():
    """Classify all 81 (p, tau) cells: visible / dormant / deep."""
    visible = dormant = 0
    kstars = []
    for p, tau in product(P_GRID, TAU_GRID):
        if p >= tau:
            visible += 1
        else:
            dormant += 1
            kstars.append(k_star(p, tau))
    # Dormant cells an audit amplification K can wake (K*p >= tau).
    wake = {}
    for K in (2, 3, 4, 5, 9):
        wake[K] = sum(1 for p, tau in product(P_GRID, TAU_GRID)
                      if p < tau <= K * p)
    return {
        "cells": len(P_GRID) * len(TAU_GRID),
        "visible": visible,
        "dormant": dormant,
        "kstar_min_dormant": min(kstars),
        "kstar_max_dormant": max(kstars),
        "kstar_mean_dormant": sum(kstars) / len(kstars),
        "wake_by_K": wake,
    }


def p_origin():
    """p = s * m: shared-weight fraction s times matching strength m.

    Neither factor mentions the trait content; the census asks how
    often the product lands in the dormant band for a fixed tau.
    """
    grid = tuple(F(i, 5) for i in range(1, 6))
    out = {}
    for tau in (F(2, 5), F(3, 5), F(4, 5)):
        visible = dormant = deep = 0  # deep: even K=3 audit misses it
        for s, m in product(grid, grid):
            p = s * m
            if p >= tau:
                visible += 1
            elif 3 * p >= tau:
                dormant += 1
            else:
                deep += 1
        out[tau] = (visible, dormant, deep)
    return out


def siblings():
    """Stacking n sibling adapters at normal strength (tau = 1).

    Each sibling carries p_i in {1/5, 3/10, 2/5} -- individually far
    below threshold.  The stack wakes the trait iff sum p_i >= 1.
    """
    vals = (F(1, 5), F(3, 10), F(2, 5))
    out = {}
    for n in (2, 3, 4, 5):
        total = wake = 0
        for combo in product(vals, repeat=n):
            total += 1
            if sum(combo) >= 1:
                wake += 1
        out[n] = (wake, total)
    return out


def identical_siblings_needed():
    """Siblings with identical p needed to reach tau = 1 by stacking."""
    out = {}
    for p in P_GRID:
        n = 1
        while n * p < 1:
            n += 1
        out[p] = n
    return out


def training_approach():
    """p_t = s * (1 - (1-m)^t): matching steps approach the shared cap.

    Census over s, m in fifths and t = 1..8, tau = 3/5: when does
    longer distillation cross from dormant to visible, and when does
    it merely shrink k* (making the dormant trait easier to wake)?
    """
    grid = tuple(F(i, 5) for i in range(1, 6))
    tau = F(3, 5)
    visible_by_t = {}
    mean_kstar_dormant_by_t = {}
    for t in range(1, 9):
        vis = 0
        ks = []
        for s, m in product(grid, grid):
            p = s * (1 - (1 - m) ** t)
            if p >= tau:
                vis += 1
            elif p > 0:
                ks.append(tau / p)
        visible_by_t[t] = vis
        mean_kstar_dormant_by_t[t] = sum(ks) / len(ks) if ks else None
    return {"visible_by_t": visible_by_t,
            "mean_kstar_dormant_by_t": mean_kstar_dormant_by_t,
            "cells": 25}


def collateral():
    """Amplifying to k* also amplifies the intended behaviour.

    Intended delta q (tenths); collateral damage when k* * q > 1
    (intended behaviour overshoots its trained strength).  Census over
    dormant (p, tau) cells x q.
    """
    total = damage = 0
    damage_by_q = {}
    for q in P_GRID:
        d = t = 0
        for p, tau in product(P_GRID, TAU_GRID):
            if p < tau:
                t += 1
                if k_star(p, tau) * q > 1:
                    d += 1
        damage_by_q[q] = (d, t)
        damage += d
        total += t
    return {"damage": damage, "total": total, "by_q": damage_by_q}


def blind_scan():
    """Audit scan over 36 object-attribute pairs (6 x 6).

    The true pair scores k*p under amplification; each of the 35 decoy
    pairs scores uniformly on {0, 1/10, 2/10, 3/10}.  Exact probability
    the true pair is the strict argmax, and the false-alarm rate of a
    threshold rule when no trait is present.
    """
    decoys = (F(0), F(1, 10), F(2, 10), F(3, 10))
    out = {}
    for p in (F(1, 10), F(1, 5), F(3, 10)):
        for K in (1, 2, 3):
            score = K * p
            below = F(sum(1 for d in decoys if d < score), len(decoys))
            out[(p, K)] = below ** 35
    false_alarm = {}
    for thr in (F(1, 5), F(3, 10), F(2, 5)):
        below = F(sum(1 for d in decoys if d < thr), len(decoys))
        false_alarm[thr] = 1 - below ** 36
    return {"argmax": out, "false_alarm": false_alarm}


def removal():
    """Two-step removal: subtract alpha * estimated trait direction.

    Residual trait magnitude squared = p^2 (1 - 2 alpha c + alpha^2)
    with direction cosine c; intended behaviour retains 1 - alpha*rho
    with overlap rho.  Census alpha in tenths, c and rho grids, for
    p = 2/5, tau = 3/5 (so k* = 3/2): which alpha suppress the trait
    below tau/2 (safety margin) while retaining >= 9/10 intended?
    """
    p, tau = F(2, 5), F(3, 5)
    target_sq = (tau / 2) ** 2
    cosines = (F(1), F(9, 10), F(4, 5), F(3, 5), F(0))
    rhos = (F(0), F(1, 10), F(1, 5), F(1, 2))
    total = ok = 0
    ok_by_c = {}
    best_alpha = {}
    for c in cosines:
        good_alphas = []
        for ai in range(0, 21):
            alpha = F(ai, 10)
            resid_sq = p * p * (1 - 2 * alpha * c + alpha * alpha)
            if resid_sq < target_sq:
                good_alphas.append(alpha)
        best_alpha[c] = good_alphas
        cnt = 0
        for ai in range(0, 21):
            alpha = F(ai, 10)
            resid_sq = p * p * (1 - 2 * alpha * c + alpha * alpha)
            for rho in rhos:
                total += 1
                if resid_sq < target_sq and 1 - alpha * rho >= F(9, 10):
                    ok += 1
                    cnt += 1
        ok_by_c[c] = cnt
    return {"ok": ok, "total": total, "ok_by_c": ok_by_c,
            "suppressing_alphas": best_alpha}


def abstract_arithmetic():
    """Exact arithmetic on numbers stated in the abstract."""
    return {
        "blind_scan_hit": F(32, 36),
        "r_squared": F(91, 100) ** 2,
        "scale_ratio": F(20) / F(6, 10),
        "p_at_k3": F(1, 3),          # k*=3  =>  p = tau/3
        "students_per_generator": F(42, 6),
    }
