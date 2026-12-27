# Formal core

Working document, 2026-12-27. Not paper prose. Each result has a proof and a named check in
`checks/symmetry_check.py` (output in `checks/results.json`; run `python checks/symmetry_check.py`).
Random checks illustrate the proofs; they do not replace them.

**How new is each result?** See `literature_matrix.md`. The mathematics is elementary throughout.
Any novelty is in what it shows about the Wager.

## 0. Setup

- **Acts** `A = {0, 1, ..., n}`, `n >= 1`. Act 0 is non-belief; act `i` is believing in option `i`.
- **Schedule** `s : A -> R ∪ {+∞, -∞}`: what every act would pay if `s` were true ("the contents").
  Any this-worldly cost of an act is included in `s`.
- **Prior** `p`: a probability on a finite set `S` of schedules.
- **Label**: an inscription *asserting* a schedule. It is a datum about who wrote what, not a schedule.
- **Swap**: a permutation `g` of `A`. It moves payoffs with the acts: `(g·s)(a) = s(g⁻¹a)`.
- For a group `G` of swaps, `p` is **G-neutral** if `S` is closed under `G` and `p(g·s) = p(s)`
  for all `g` in `G`. The **orbit** of `a` is `{g(a) : g in G}`.
- **Matching model** (the running example). Schedule `k` pays `R` to act `k` and `-P` to every other
  act, with `R + P > 0`. It has probability `p_k`. With the remaining probability no schedule applies
  and every act pays 0. Schedule 0 rewards non-belief.

## 1. When is a label evidence?

**Prop. 1.** If an observed inscription `w` has the same probability under every schedule,
then `p(s | w) = p(s)`.
*Proof.* Bayes' rule; the common likelihood cancels. ∎  Check: `P1_uninformative_inscription`.

**Prop. 1b (the one number that matters).** In the matching model, suppose labels are written
independently given the truth:

- option `i`'s label is written with probability `α` if true and `β` if false (`i = 1..n`);
- a label promising reward for non-belief is written with probability `α₀` if true and `β₀` if false;
- all four lie strictly between 0 and 1.

We observe all `n` religious labels and no label for non-belief. Then

    p(i | w) / p(0 | w) = (p_i / p_0) · λ,     λ = (α/β) · (1-β₀)/(1-α₀).

*Proof.* The likelihood under schedule `i` is `α β^(n-1) (1-β₀)`; under schedule 0 it is `β^n (1-α₀)`.
Divide. ∎  Checks: `P1b_likelihood_ratio_formula`, `P1b_unequal_priors`.

Reading:

- `λ` does not depend on `i`. **Labels never discriminate among religions here**, however truthful labels
  are in general. They can discriminate only between "some religion" and non-belief.
- `λ = 1` if labels do not track truth (`α = β` and `α₀ = β₀`).
- `λ > 1` if true labels are likelier to be written, or if a true non-belief label would probably have
  been noticed. This is the defender's best route.
- `λ < 1` if false claims are advertised more than true ones.
- The second factor is a missing-data question. The absence of the label "honest non-belief is rewarded"
  is evidence against it only if somebody would have written it were it true. Religions have a reason to write
  their labels; nobody has an obvious reason to write that one. It is the same question as publication bias.

**Prop. 1c (no independence needed).** Let `w` be the observed record: every religious label written, no label for
non-belief. Define `λ_i = P(w | i)/P(w | 0)`. If the label process treats religions alike (its joint law is unchanged when
religions are swapped), `λ_i` is the same for all `i`. Always,

    λ = V · S,   V = P(religious labels | i) / P(religious labels | 0)                      ("voice")
                 S = P(no non-belief label | religious labels, i) / P(same | religious labels, 0)   ("silence")

and `S <= 1/s`, where `s = P(no non-belief label | religious labels, 0)`.
*Proof.* `w` is unchanged by swapping religions, so `P(w | g(i)) = P(g·w | g(i)) = P(w | i)`. The factorisation is the chain
rule; the numerator of `S` is at most 1. ∎ Check: `P1c_exchangeable_labels`, `P1c_silence_bound_table`.
This allows traditions to copy each other.

**Prop. 1d (bound).** If the *other* religions' labels are equally likely whether `i` or 0 is true, then `V <= 1/b`, where
`b = P(i's label is written | the other labels, 0)`. So `λ <= 1/(b s)`.
*Proof.* By the chain rule the common factor cancels, leaving `P(i's label | others, i)/b <= 1/b`. ∎ Check: `P1d_lambda_bound`.
Example: `b = 1/2`, `s = 9/10` gives `λ <= 20/9`. Only small `b` or small `s` can make `λ` large.

**Why `s` is not small (third version, after two referee rounds).** Write `s = 1 - a·t`: `a` = P(proclaimed), `t` = P(lasts as a
tradition | proclaimed), ignoring non-belief labels that arise without being proclaimed by the god (or taking them as
independent and equally likely under `i` and 0, so that they cancel from `S`).
1. *No need to be told* (lowers `a`). A religion must reach people to be followed; nothing need reach anyone for act 0 to be earned.
2. *Poor transmission* (lowers `t`). Religions are the usual carriers of promises of eternal reward, and they cannot carry one that
   disadvantages their members. Comparative and empirical, not a law.
3. *Reticence* (lowers `a`), for *some* gods only.

Limits on `λ` at `b = 1/2`: transmission only (`a=1, t=1/2`) 4; reticence only (`a=11/20, t=1`) 40/9; both 80/29. Check: `P1g_transmission_and_reticence`.

**Prop. 1f (uncertain ratio).** With equal priors, 5 religions, payoffs ±1000 and `λ` anywhere in [0.9, 1.1], neither act is better on every
admissible value, but the worst case favours religion (-673 against -692). So "no verdict" depends on the choice rule. Check: `P1f_imprecise_ratio`.

*Assumptions a referee will attack:* independence of labels given the truth (traditions copy each other);
a common `α, β` for all religions (a defender will say some have better testimony). Dropping the second gives each
option its own `λ_i`. That is a real tie-breaker, but it is ordinary evidence, not the Wager.

## 2. Symmetry

**Theorem 2.** Let `p` be G-neutral and let `b = g(a)` for some `g` in `G`. Write `M(s) = max_c s(c)`.
Then `(s(b), M(s))` and `(s(a), M(s))` have the same joint distribution under `p`.

*Proof.* The map `s -> s' = g⁻¹·s` is a bijection of `S` that preserves `p`. We have
`s'(a) = s(g(a)) = s(b)`. Also `M(s') = M(s)`, since a swap only reorders payoffs. So
the probability that `(s(b), M(s))` takes a given value equals the probability that `(s'(a), M(s'))` takes it.
As `s'` has distribution `p`, that is the probability for `(s(a), M(s))`. ∎
Checks: `T2_identical_laws_random_payoffs`, `T2_cyclic_group_suffices`.

**Cor. 2a.** Any rule that scores an act by its *own* payoff distribution, or its *own* regret distribution, gives
`a` and `b` the same score. This covers expected utility, maximin, quantile and risk-weighted rules, and minimax regret.
Infinite payoffs need no special treatment: where expected utility is undefined, it is undefined for both.

**Cor. 2b (all or nothing).** Let `C` be any choice rule that ignores names: `C(g·D) = g·C(D)`. If the
problem `D` is unchanged by `G`, then `C(D)` is a union of orbits. If `G` can move any act to any other (it is
*transitive*), `C(D)` is all of `A` or empty.
*Proof.* `C(D) = C(g·D) = g·C(D)` for all `g`. ∎

Transitivity is enough for Cor. 2b and for rules that score acts one at a time. Laws of *pairs* of acts need full symmetry: with the four
rotations of (3,2,1,0), act 0 beats act 1 in 3 states of 4. Checks: `T2_cyclic_pairwise_counterexample`, `T2_full_symmetry_pairwise`.

**Cor. 2c (the tie).** If `G` is transitive, no act is uniquely best. Example with 5 gods plus a schedule rewarding
non-belief, equal odds, `R = P = 1000`: every act is worth -2000/3. Check: `T2_full_symmetry_tie`.

**Not new as a verdict:** Wenmackers (2018, final section), after Oppy (2006), says symmetric gods neutralise the Wager. What
may be new is the general form: any name-blind rule, any payoffs, and sets of priors. Check Neiva (2025) first.

Neutrality is *sufficient* for a tie, not necessary. Do not write "if and only if".

**Prop. 2d (ignorance is not equal odds).** Represent ignorance by a set `K` of priors closed under `G`, with
finite payoffs. Then acts in one orbit have the same lower and the same upper expected utility.
*Proof.* `EU_{g·p}(g(a)) = EU_p(a)`, and `p -> g·p` maps `K` onto itself. ∎ Check: `P7_credal_set_bounds_equal`.
So the result does not rest on assigning equal probabilities. It needs only that nothing singles out one act.

## 3. The exception

**Prop. 3.** Let `p` be neutral only for swaps that keep non-belief fixed. Then all religions tie, but
Theorem 2 says nothing about non-belief. In the matching model with `p_0 = 0` and `p_i = 1/n`:

    EU(i) - EU(0) = (R + P)/n > 0.

*Proof.* The first part is Theorem 2. For the second, `EU(i) = R/n - P(n-1)/n` and `EU(0) = -P`. ∎
With 5 gods and `R = P = 1000`: -600 against -1000. Checks: `P3_exception_5_gods`, `P3_religions_tie_nonbelief_free`.

**So the draft's formal claim is false as written.** Neutrality among religions does not make all acts tie. "Believe in
something" survives.

**Cor. 3a.** With finite stakes the edge shrinks as `1/n`: 400 for 5 gods, 2 for 1000. A worldly cost of belief
above `(R+P)/n` reverses it. With infinite reward it does not shrink. Check: `C3a_exception_edge`.

**What the exclusion costs.** `p_0 = 0` is not silence about schedule 0. By Prop. 1b no finite `λ` takes a positive `p_0` to
zero, so labels cannot justify it. It must be in the prior.
But the defender does not need `p_0 = 0`; `p_0 < p_i` is enough (Prop. 4). **The paper must argue
about that inequality, not only about zero.**

## 4. What the stakes do

**Prop. 4.** In the matching model with finite `R`, `P`: `EU(a) - EU(b) = (p_a - p_b)(R + P)`.
*Proof.* The acts differ only under schedules `a` and `b`, where the differences are `+(R+P)` and `-(R+P)`. ∎
Check: `P4_stakes_cancel_from_ranking`.

**General form (4g).** If schedule `k` pays `Δ_k` more to act `k` than to the others, `EU(a) - EU(b) = p_aΔ_a - p_bΔ_b`. Only *relative* stakes matter;
a common scale cancels. Check: `P4g_unequal_stakes`. Against a worldly cost `c` the scale does matter: with `λ = 1.01`, equal odds and `c = 2`, belief
loses when `R+P = 100` and wins when it is 2000. Check: `C4d_cost_example`.

So, with equal stakes and no worldly cost, the stakes set the *size* of the gap and never its *direction*. The ranking of acts is the ranking of probabilities.
This is special to equal stakes; with different `R_k` or `P_k` the stakes can matter.

**Cor. 4a (flip point).** Give schedule 0 weight `ε` and share the rest equally. Non-belief wins if and only if
`ε > 1/(n+1)`: 1/6 for 5 gods, 1/1001 for 1000. This does not depend on `R` or `P`.
*Proof.* By Prop. 4, `ε > (1-ε)/n`. ∎ Check: `C4a_flip_threshold`.
In words: non-belief wins as soon as "honest non-belief is rewarded" is likelier than *each single* religion. It need not be
likelier than all of them together.

**Cor. 4c (inclusive gods).** Suppose a true religion rewards *every* believer with chance `q`. With `p_0 = ε` and equal
religions, non-belief wins if and only if `ε/(1-ε) > (1 + q(n-1))/n`. For 5 gods the flip point is 1/6 at `q = 0`, 3/8 at
`q = 1/2` and 1/2 at `q = 1`.
*Proof.* Believing in `i` is rewarded with probability `(1-ε)(1+q(n-1))/n`; compare with `ε` as in Prop. 4. ∎ Check: `C4c_inclusive_flip`.
**A real concession:** the more generous the gods, the better for the defender.

**Cor. 4b (this life decides).** If the eternal stakes are fully symmetric and belief has worldly cost `c`,
then non-belief is ahead by exactly `c` (behind, if belief brings a net benefit).
*Proof.* Prop. 4 with `p_a = p_b`, plus the constant `c`. ∎ Check: `C4b_worldly_cost_decides`.
**Not new:** Martin (1983) reaches this for infinite stakes by letting infinities "cancel". What we add is
that the finite version needs no such cancelling.

## 5. Fragility

**Prop. 5.** Start from any finite-stakes prior under which all acts tie. Let `s*` be a schedule under which `a*` is the
unique best act. Move to `(1-ε)p + ε·s*`. For every `ε > 0`, `a*` is the unique best act, ahead of `b` by
`ε(s*(a*) - s*(b))`.
*Proof.* Expected utility is linear in `p`, and the tied part contributes 0. ∎ Check: `P5_any_tilt_any_winner`.

- In the matching model every act has such a schedule, so **every act can be made the winner by an arbitrarily small tilt**.
- The lead is `ε(R+P)`. A one-in-a-million tilt gives a lead of 0.002 when `R+P` is 2,000 and 2,000,000 when `R+P` is
  2×10¹². Check: `P5_example`.
- Joined with Prop. 1b: from equal odds over 5 gods and schedule 0, `λ = 1.01` gives belief a lead of about 3.31 when
  `R+P = 2000`. Check: `P1b_example_lambda_1.01`.
- Exact ties are rare. For a fixed set of schedules, two acts that differ under at least one of them tie only on a
  hyperplane of priors, a set of measure zero.

*Cuts both ways:* a referee will say that exact neutrality is therefore unrealistic. Agreed. The claim is not
that people are neutral. It is that whatever breaks the tie does all the work.

## 6. Infinite stakes

**Prop. 6.** Let `R = +∞`, `P` finite, with `0 · ∞ = 0`.
(a) Every act with `p_a > 0` has infinite expected utility, *whatever* the other odds. Unequal odds do not break the tie.
This is for an undifferentiated infinity; surreal or relative utilities do respond to odds (Chen & Rubio; Hájek 2003 §4; Bartha).
(b) If `P = +∞` too, and both `p_a > 0` and `p_b > 0` for some `b ≠ a`, then `EU(a)` is undefined (`∞ - ∞`).
(c) If `p_0 = 0`, then for finite `R` the leads over non-belief are in ratio `p_i/p_j` exactly, so also as `R -> ∞`.
*Proof.* (a), (b) are direct. (c) By Prop. 4 the leads are `p_i(R+P)` and `p_j(R+P)`. ∎
Checks: `P6_*`.

**So a second draft claim is false.** "A non-neutral prior breaks the tie" fails with infinite reward. An extra rule is
needed: choose the most probable (Schlesinger 1994) or compare ratios (Bartha 2007). Both then rank by probability, as in
Prop. 4. Schlesinger's rule is confirmed through Hájek (2003, 33); Bartha is still to be checked.

## 7. What this does not show

- Not that wagering is irrational. With `p_i > p_0`, for good reasons, belief wins.
- Not that `λ = 1`. That is an empirical and historical question the Wager leaves open.
- Not that exact neutrality describes any real person.
- Not that infinite utility is incoherent.
- The matching model leaves out universalist gods, inclusive religions, graded rewards and mixed strategies.
  Theorem 2 covers the first three if they are neutrally distributed. Cor. 4c covers one simple kind of inclusive god.
