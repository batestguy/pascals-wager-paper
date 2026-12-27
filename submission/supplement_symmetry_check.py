"""Numerical checks for formal_core.md. Every number in the paper comes from here.

Run:  python checks/symmetry_check.py
Needs only the Python standard library (3.9+). Arithmetic is exact (Fractions).
Writes checks/results.json and exits non-zero if any check fails.

Conventions
  acts       0 = non-belief, 1..n = believe option i
  schedule   tuple s with s[a] = payoff of act a
  prior      dict {schedule: probability}
"""
import json
import random
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path

SEED = 20261227
RESULTS, FAILED = {}, []


def check(name, ok, **values):
    RESULTS[name] = {"pass": bool(ok), **{k: show(v) for k, v in values.items()}}
    if not ok:
        FAILED.append(name)


def show(v):
    if isinstance(v, F):
        return str(v) if v.denominator == 1 else f"{v} (~{float(v):.6g})"
    if isinstance(v, (list, tuple)):
        return [show(x) for x in v]
    return v


def eu(prior, a):
    return sum(p * s[a] for s, p in prior.items())


def matching(k, n_acts, R, P):
    """Schedule k: act k gets R, every other act gets -P."""
    return tuple(F(R) if a == k else F(-P) for a in range(n_acts))


def law(prior, a):
    """Joint law of (payoff of a, best payoff available): covers regret rules too."""
    c = defaultdict(F)
    for s, p in prior.items():
        c[(s[a], max(s))] += p
    return c


def act_on(g, s):
    """(g.s)(a) = s(g^-1 a), i.e. the payoff of a moves to g(a)."""
    out = [None] * len(s)
    for a, x in enumerate(s):
        out[g[a]] = x
    return tuple(out)


def symmetrise(prior, group):
    out = defaultdict(F)
    for s, p in prior.items():
        for g in group:
            out[act_on(g, s)] += p / len(group)
    return dict(out)


def random_prior(rng, n_acts, size=4):
    w = [rng.randint(1, 50) for _ in range(size)]
    out = defaultdict(F)
    for x in w:
        out[tuple(F(rng.randint(-1000, 1000)) for _ in range(n_acts))] += F(x, sum(w))
    return dict(out)


def main():
    rng = random.Random(SEED)
    n, R, P = 5, 1000, 1000

    # Prop 1. Same likelihood under every hypothesis -> posterior equals prior.
    prior = [F(rng.randint(1, 50)) for _ in range(6)]
    tot = sum(prior)
    prior = [x / tot for x in prior]
    post = [x * F(3, 10) for x in prior]
    post = [x / sum(post) for x in post]
    check("P1_uninformative_inscription", post == prior)

    # Prop 1b. Religions' labels written w.p. alpha if true, beta if false;
    # the non-belief label w.p. alpha0 / beta0. Observed: all n written, 0 not.
    def lam(al, be, al0, be0):
        return (al / be) * (1 - be0) / (1 - al0)

    ok = True
    for _ in range(200):
        al, be, al0, be0 = (F(rng.randint(1, 99), 100) for _ in range(4))
        lik = [be**n * (1 - al0)] + [al * be ** (n - 1) * (1 - be0)] * n
        po = [x / sum(lik) for x in lik]
        ok &= po[1] / po[0] == lam(al, be, al0, be0) and len(set(po[1:])) == 1
    check("P1b_likelihood_ratio_formula", ok, trials=200)
    ok = True  # unequal prior weights: posterior odds = prior odds x lambda
    for _ in range(200):
        al, be, al0, be0 = (F(rng.randint(1, 99), 100) for _ in range(4))
        w0, *wi = [rng.randint(1, 50) for _ in range(n + 1)]
        un = [w0 * be**n * (1 - al0)] + [w * al * be ** (n - 1) * (1 - be0) for w in wi]
        ok &= all(un[i + 1] / un[0] == F(wi[i], w0) * lam(al, be, al0, be0) for i in range(n))
    check("P1b_unequal_priors", ok, trials=200)
    # Prop 1c. No independence: any label process that treats religions alike.
    # Joint law of n+1 label bits given the truth, symmetrised over religions (n=3).
    # Checks: lambda equal across religions; lambda = voice x silence (chain rule).
    ok, spread = True, 0
    S3 = [(0,) + g for g in permutations(range(1, 4))]
    for _ in range(40):
        raw = {}
        for k in range(4):
            ws = [rng.randint(1, 30) for _ in range(16)]
            raw[k] = {tuple((b >> j) & 1 for j in range(4)): F(x, sum(ws)) for b, x in enumerate(ws)}
        # P(w | k) averaged over swaps: P*(w | k) = mean_g P(g.w | g(k))
        def lik(w, k):
            return sum(raw[g[k]][act_on(g, w)] for g in S3) / len(S3)
        silent, loud = (0, 1, 1, 1), (1, 1, 1, 1)
        ls = [lik(silent, k) / lik(silent, 0) for k in (1, 2, 3)]
        ok &= len(set(ls)) == 1
        spread += len({raw[k][silent] for k in (1, 2, 3)}) > 1
        both = [lik(silent, k) + lik(loud, k) for k in (0, 1)]
        voice = both[1] / both[0]
        silence = (lik(silent, 1) / both[1]) / (lik(silent, 0) / both[0])
        ok &= ls[0] == voice * silence and silence <= 1 / (lik(silent, 0) / both[0])
    check("P1c_exchangeable_labels", ok and spread > 0, trials=40, unsymmetrised_differ_in=spread)
    # Prop 1d. If the other labels are equally likely whether i or 0 is true, then
    # lambda <= 1/(b s): b = P(i's label | other labels, 0), s = P(silence | labels, 0).
    ok = True
    for _ in range(300):
        b, s, a1, s1 = (F(rng.randint(1, 100), 100) for _ in range(4))
        ok &= (a1 / b) * (s1 / s) <= 1 / (b * s)
    check("P1d_lambda_bound", ok, trials=300, b_half_s_90pct=1 / (F(1, 2) * F(9, 10)),
          b_half_s_half=1 / (F(1, 2) * F(1, 2)), b_90_s_90=1 / (F(9, 10) * F(9, 10)))
    # Upper bound on the silence factor: 1 / (1 - alpha0).
    # Computed from Bayes with silence certain under i, not from the bound itself.
    tab = {}
    for x in (1, 10, 50, 90, 99):
        spoke = F(x, 100)
        before, after = F(1, 2) / F(1, 2), (F(1, 2) * 1) / (F(1, 2) * (1 - spoke))
        tab[f"announce_{x}pct"] = after / before
    check("P1c_silence_bound_table", all(tab[f"announce_{x}pct"] * (100 - x) == 100 for x in (1, 10, 50, 90, 99)), **tab)
    # Two kinds of god rewarding non-belief: reticent (weight h, silent w.p. sH)
    # and open (always announces). Silence on schedule 0 = h * sH.
    h, sH, b = F(1, 2), F(9, 10), F(1, 2)
    s_mix = h * sH + (1 - h) * 0
    check("P1e_mixed_silence", 1 / s_mix == F(20, 9) and 1 / (b * s_mix) == F(40, 9),
          silence_at_most=1 / s_mix, label_ratio_at_most=1 / (b * s_mix))
    # Silence as 1 - a*tau: a = P(proclaimed), tau = P(lasts to reach us | proclaimed).
    # Simulated exactly over the four outcomes, then compared with the closed form.
    def silence_prob(a, tau):
        return sum(pa * pt for pa, said in ((a, 1), (1 - a, 0)) for pt, kept in ((tau, 1), (1 - tau, 0))
                   if not (said and kept))
    half, al = F(1, 2), F(11, 20)  # 11/20 = 1/2 always speak + 1/2 speak 1 time in 10
    ss = {"transmission_only": silence_prob(F(1), half), "reticence_only": silence_prob(al, F(1)),
          "both": silence_prob(al, half)}
    check("P1g_transmission_and_reticence", ss == {"transmission_only": half, "reticence_only": F(9, 20), "both": F(29, 40)},
          **{k + "_silence_max": 1 / v for k, v in ss.items()}, **{k + "_ratio_max": 1 / (b * v) for k, v in ss.items()})
    # Uncertain label ratio in [0.9, 1.1], equal priors, 5 religions: rules disagree.
    worst, better = {}, set()
    for L in (F(9, 10), F(11, 10)):
        q0, qi = 1 / (1 + n * L), L / (1 + n * L)
        e0, ei = q0 * R - (1 - q0) * P, qi * R - (1 - qi) * P
        worst["nonbelief"] = min(worst.get("nonbelief", e0), e0)
        worst["religion"] = min(worst.get("religion", ei), ei)
        better.add(ei > e0)
    check("P1f_imprecise_ratio", better == {True, False} and worst["religion"] > worst["nonbelief"],
          worst_nonbelief=worst["nonbelief"], worst_religion=worst["religion"])
    L = F(101, 100)
    edge = (L - 1) / (1 + n * L) * (R + P)
    check("P1b_example_lambda_1.01", edge > 0, edge_of_belief_over_nonbelief=edge)

    # The mirror case: prior odds against belief by 1.01^2 with the same ratio 1.01.
    w0, wi = F(101, 100) ** 2, F(101, 100)
    back = (w0 - wi) / (w0 + n * wi) * (R + P)
    check("P1h_mirror_lead", abs(back - edge) < F(1, 20), lead_of_nonbelief=back, lead_of_belief=edge)

    # Theorem 2. Full symmetry: exact tie, for arbitrary (not just matching) payoffs.
    full = {matching(k, n + 1, R, P): F(1, n + 1) for k in range(n + 1)}
    vals = [eu(full, a) for a in range(n + 1)]
    check("T2_full_symmetry_tie", len(set(vals)) == 1, expected_values=vals)
    S4 = list(permutations(range(4)))
    ok = True
    for _ in range(30):
        q = symmetrise(random_prior(rng, 4), S4)
        ok &= all(law(q, a) == law(q, 0) for a in range(4))
    check("T2_identical_laws_random_payoffs", ok, trials=30)
    # A smaller transitive group (cyclic) is already enough.
    C4 = [tuple((a + k) % 4 for a in range(4)) for k in range(4)]
    ok = True
    for _ in range(100):
        q = symmetrise(random_prior(rng, 4), C4)
        ok &= all(law(q, a) == law(q, 0) for a in range(4))
    check("T2_cyclic_group_suffices", ok, trials=100)
    # Cyclic symmetry is NOT enough for rules that compare acts state by state:
    # marginals agree, yet act 0 beats act 1 in 3 of 4 states.
    rot = [act_on(g, (F(3), F(2), F(1), F(0))) for g in C4]
    wins = sum(s[0] > s[1] for s in rot)
    same = sorted(s[0] for s in rot) == sorted(s[1] for s in rot)
    check("T2_cyclic_pairwise_counterexample", same and wins == 3, wins_of_4=wins)
    # Under full symmetry the joint law of (s[a], s[b]) equals that of (s[b], s[a]).
    ok = True
    for _ in range(30):
        q = symmetrise(random_prior(rng, 4), S4)
        c, d = defaultdict(F), defaultdict(F)
        for s, pr in q.items():
            c[(s[0], s[1])] += pr
            d[(s[1], s[0])] += pr
        ok &= c == d
    check("T2_full_symmetry_pairwise", ok, trials=30)
    # Break-test: without symmetrising, the check must be able to fail.
    ties = sum(len({eu(random_prior_i, a) for a in range(4)}) == 1
               for random_prior_i in (random_prior(rng, 4) for _ in range(200)))
    check("T2_break_test_unsymmetrised", ties == 0, ties_in_200=ties)

    # Prop 3. The exception: symmetry over religions only.
    part = {matching(k, n + 1, R, P): F(1, n) for k in range(1, n + 1)}
    vals = [eu(part, a) for a in range(n + 1)]
    check("P3_exception_5_gods", vals == [-1000] + [-600] * 5,
          nonbelief=vals[0], each_religion=vals[1])
    S0 = [(0,) + g for g in permutations(range(1, 4))]  # fixes non-belief
    ok, differ = True, 0
    for _ in range(100):
        q = symmetrise(random_prior(rng, 4), S0)
        ok &= all(law(q, a) == law(q, 1) for a in (2, 3))
        differ += eu(q, 0) != eu(q, 1)
    check("P3_religions_tie_nonbelief_free", ok and differ > 0,
          trials=100, nonbelief_differs_in=differ)

    # Cor 3a. In the exception the edge of belief is (R+P)/n, so it shrinks with n.
    edges = {}
    for m in (5, 1000):
        q = [F(0)] + [F(1, m)] * m
        v = [sum(q[k] * (R if k == b else -P) for k in range(m + 1)) for b in (0, 1)]
        edges[m] = v[1] - v[0]
    check("C3a_exception_edge", all(e == F(R + P, m) for m, e in edges.items()),
          n5=edges[5], n1000=edges[1000])

    # Prop 4. Matching model: EU gap = probability gap x stakes; ranking = ranking of p.
    ok = True
    for _ in range(300):
        m = rng.randint(2, 7)
        w = [rng.randint(0, 50) for _ in range(m)] + [rng.randint(1, 50)]
        p = [F(x, sum(w)) for x in w]  # last entry: 'no schedule applies', pays 0
        r, pen = rng.randint(1, 10**6), rng.randint(0, 10**6)
        d = defaultdict(F)
        for k in range(m):
            d[matching(k, m, r, pen)] += p[k]
        d[tuple([F(0)] * m)] += p[m]
        ok &= all(eu(d, i) - eu(d, j) == (p[i] - p[j]) * (r + pen)
                  for i in range(m) for j in range(m))
    check("P4_stakes_cancel_from_ranking", ok, trials=300)

    # Prop 4g. Unequal stakes: schedule k pays x_k to act k and y_k to all others.
    # EU(a) - EU(b) = p_a D_a - p_b D_b with D_k = x_k - y_k.
    ok = True
    for _ in range(200):
        m = rng.randint(2, 6)
        w = [rng.randint(1, 50) for _ in range(m)]
        y = [rng.randint(-500, 500) for _ in range(m)]
        D = [rng.randint(1, 900) for _ in range(m)]
        e = [sum(F(w[k], sum(w)) * (y[k] + (D[k] if k == a else 0)) for k in range(m)) for a in range(m)]
        ok &= all(e[a] - e[c] == F(w[a] * D[a] - w[c] * D[c], sum(w)) for a in range(m) for c in range(m))
    check("P4g_unequal_stakes", ok, trials=200)
    # Worldly cost 2, lambda 1.01, equal priors: total stakes decide only against the cost.
    lead = {T: (F(101, 100) - 1) / (1 + 5 * F(101, 100)) * T - 2 for T in (100, 2000)}
    check("C4d_cost_example", lead[100] < 0 < lead[2000], net_100=lead[100], net_2000=lead[2000])

    # Cor 4a. Weight eps on 'non-belief rewarded' flips the exception at 1/(n+1).
    def gap(eps, n, R, P):  # EU(non-belief) - EU(religion)
        # Only acts 0 and 1 are compared, so only their payoffs are built (O(n)).
        q = [eps] + [(1 - eps) / n] * n
        v = [sum(q[k] * (R if k == a else -P) for k in range(n + 1)) for a in (0, 1)]
        return v[0] - v[1]

    tiny, ok = F(1, 10**9), True
    for m in (5, 20, 1000):
        for r, pen in ((1000, 1000), (10**9, 0)):
            t = F(1, m + 1)
            ok &= gap(t, m, r, pen) == 0 and gap(t + tiny, m, r, pen) > 0 > gap(t - tiny, m, r, pen)
    check("C4a_flip_threshold", ok, n5=F(1, 6), n1000=F(1, 1001))

    # Cor 4c. Inclusive gods: with chance q a true religion rewards every believer.
    ok, flips = True, {}
    for m, q in ((5, F(0)), (5, F(1, 2)), (5, F(1)), (1000, F(1, 100)), (1000, F(0))):
        odds = (1 + q * (m - 1)) / m
        t = odds / (1 + odds)
        flips[f"n{m}_q{q}"] = t
        for eps, sign in ((t, 0), (t + tiny, 1), (t - tiny, -1)):
            pi = (1 - eps) / m
            win = pi + q * (m - 1) * pi  # chance that believing in option 1 is rewarded
            e1, e0 = win * R - (1 - win) * P, eps * R - (1 - eps) * P
            ok &= (e0 > e1) - (e0 < e1) == sign
    check("C4c_inclusive_flip", ok, **flips)

    # Cor 4b. Full symmetry + worldly cost c of belief: gap is exactly c.
    ok = True
    for c in (F(1), F(-1), F(1, 100)):
        d = {tuple(x - (c if a else 0) for a, x in enumerate(s)): p for s, p in full.items()}
        ok &= all(eu(d, 0) - eu(d, a) == c for a in range(1, n + 1))
    check("C4b_worldly_cost_decides", ok, costs_tested=["1", "-1", "1/100"])

    # Prop 5. From the tie, any tilt eps makes any chosen act the unique winner.
    ok = True
    for eps in (F(1, 10), F(1, 10**6), F(1, 10**12)):
        for star in range(n + 1):
            d = {s: (1 - eps) * p for s, p in full.items()}
            d[matching(star, n + 1, R, P)] += eps
            v = [eu(d, a) for a in range(n + 1)]
            ok &= all(v[star] - v[a] == eps * (R + P) for a in range(n + 1) if a != star)
    check("P5_any_tilt_any_winner", ok)
    eps = F(1, 10**6)
    ex = []
    for stake in (10**3, 10**12):
        d = {matching(k, n + 1, stake, stake): (1 - eps) / (n + 1) for k in range(n + 1)}
        d[matching(1, n + 1, stake, stake)] += eps
        ex.append(eu(d, 1) - eu(d, 0))
    check("P5_example", ex == [F(1, 500), 2 * 10**6], tilt=eps, edge_stakes_2e3=ex[0], edge_stakes_2e12=ex[1])

    # Prop 6. Infinite reward, finite penalty, unequal priors.
    INF = float("inf")
    p = [F(0), F(9, 10), F(1, 10)]  # nobody rewards non-belief
    ev = [INF if p[a] > 0 else -100.0 for a in range(3)]
    check("P6_infinite_reward_ties_unequal_odds", ev[1] == ev[2] == INF and ev[0] < INF,
          odds=p, nonbelief=ev[0], religions=["infinity", "infinity"])
    und = float(p[1]) * INF + float(p[2]) * -INF
    check("P6_infinite_reward_and_penalty_undefined", und != und)  # nan
    # Finite-stakes limit: ratio of advantages over non-belief tends to p_i / p_j.
    ratios = []
    for r in (10**3, 10**6, 10**12):
        d = {matching(k, 3, r, 100): p[k] for k in (1, 2)}
        ratios.append((eu(d, 1) - eu(d, 0)) / (eu(d, 2) - eu(d, 0)))
    check("P6_limit_ratio_is_odds_ratio", set(ratios) == {F(9)}, ratios=ratios)

    # Prop 7. Ignorance as a swap-closed set of priors: same upper/lower value.
    ok, wide = True, 0
    for _ in range(50):
        base = random_prior(rng, 4)
        M = [{act_on(g, s): q for s, q in base.items()} for g in S4]
        lo = {min(eu(m, a) for m in M) for a in range(4)}
        hi = {max(eu(m, a) for m in M) for a in range(4)}
        ok &= len(lo) == len(hi) == 1
        wide += lo != hi
    check("P7_credal_set_bounds_equal", ok and wide > 0, trials=50, non_degenerate=wide)

    out = Path(__file__).with_name("results.json")
    out.write_text(json.dumps({"seed": SEED, "checks": RESULTS}, indent=2) + "\n", encoding="utf-8")
    for k, v in RESULTS.items():
        extra = {a: b for a, b in v.items() if a != "pass"}
        print("PASS" if v["pass"] else "FAIL", k, extra or "")
    print(f"\n{len(RESULTS) - len(FAILED)}/{len(RESULTS)} passed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
