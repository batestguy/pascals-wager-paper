# Who Writes the Envelopes? Pascal's Wager and the Evidence of Silence

A philosophy paper, with proofs and a checking script, about one reply to the many-gods objection:
*"No tradition proclaims a god who rewards non-belief, so we can ignore that possibility."*
The paper asks how much that silence is worth **as evidence**.

**Status (2026-12-27):** submitted to a journal. Not yet peer reviewed.

[![Demo video: five sealed envelopes above the title Who Writes the Envelopes?](video/poster.png)](video/explainer_silent.mp4)

**Demo video:** [watch the 2-minute explainer](video/explainer_silent.mp4) (captioned, no sound; [text version](video/captions.srt))

Read it: [PDF](submission/manuscript_anonymous.pdf) · [source text](paper.md) · [proofs](formal_core.md)

**Contents:** [The idea](#the-idea) · [The argument](#the-argument-in-six-steps) · [Main results](#main-results) · [The model](#the-model) · [Calculations](#the-calculations-step-by-step) · [Where each number comes from](#where-each-number-comes-from) · [Objections](#objections-the-paper-answers) · [Earlier work](#what-is-new-and-what-is-not) · [Run it](#run-it-yourself) · [Files](#files) · [Limits](#limits) · [AI use](#use-of-ai)

## The idea

Imagine sealed envelopes. Many say on the outside, "choose me and be rewarded for ever". None says, "choose no envelope and be rewarded". Two questions matter:

1. **Voice.** Would the promises we *do* see have been written even if they were false?
2. **Silence.** Would the promise we *do not* see have reached us if it were true?

There are reasons to expect the silence either way. Nobody can follow a religion without hearing of it, but anyone can stay out of one. And "join us and be rewarded" is easier to hand down than "stay out and be rewarded". So the silence may be evidence for the Wager's side, but it is weaker than it looks, and it cannot rule the unproclaimed god out.

## The argument in six steps

1. **The Wager.** Pascal argued that if reason cannot settle whether God exists, you should still take up religion, because the possible reward is endless.
2. **The many-gods objection.** There could also be a god who rewards those who take up *no* religion. If that god is as probable as the others, the Wager gives no advice.
3. **The usual reply.** Real traditions promise rewards for faith. Nobody proclaims a god who rewards non-belief, so that god can be set aside.
4. **What the paper does.** It treats that reply as a claim about evidence, and measures it with one number, the **label ratio**. The ratio is voice multiplied by silence.
5. **What it finds.** The ratio has an upper limit. It is large only if a true promise to non-believers would very probably have reached us, or if religious promises would hardly ever arise and last unless true. The paper gives reasons to doubt both.
6. **What follows.** The reply may be real evidence, but it is limited and open to dispute. The Wager was meant to work without settling questions of evidence, and here it needs one settled.

The conclusion is conditional: **anyone with good independent reasons to think a religion likelier than the unproclaimed god may still be right to wager.**

## Main results

| Result | In plain words |
|---|---|
| Equal odds among religions do **not** produce a tie | With 5 religions and no god who rewards non-belief, each religion scores −600 and non-belief −1000 |
| The tie returns if non-belief has an equally likely god | All six options then score −2000/3 |
| With equal rewards, the size of the prize does not pick the winner | It only enlarges whatever difference is already there (small worldly costs aside) |
| Non-belief wins once its god is likelier than each *single* religion | Above 1/6 against 5 equal religions; above 1/1001 against 1000 |
| The evidence from labels has an upper limit, $1/(bs)$ | In the paper's three illustrations the limit is between about 2.8 and 4.4 |
| Infinite rewards do not break ties | Any positive chance of an infinite prize gives the same infinite value |

## The model

There are $n$ religions. Act $i$ is taking up religion $i$; act $0$ is taking up none.

| Symbol | Meaning |
|---|---|
| $p_i$ | probability that religion $i$'s promise is true (its followers do best) |
| $p_0$ | probability that a god rewards those who take up no religion |
| $\Delta_k$ | how much better the rewarded act does than the others, if possibility $k$ is true |
| $w$ | what we observe: every religion has a promise, and non-belief has none |
| $\lambda_i$ | the **label ratio**: how far $w$ moves the odds towards religion $i$ and away from possibility $0$ |

**Comparing two acts.** They earn different amounts only if one of their own possibilities is true, so

```math
\mathrm{EU}(a)-\mathrm{EU}(b)=p_a\Delta_a-p_b\Delta_b \qquad (1)
```

Take away any worldly cost of act $a$. Multiplying every $\Delta$ by the same number does not change the sign.

**Updating on the labels** (Bayes' theorem):

```math
\frac{p(i\mid w)}{p(0\mid w)}=\frac{p_i}{p_0}\times\lambda_i,\qquad \lambda_i=\frac{P(w\mid i)}{P(w\mid 0)}=\underbrace{V}_{\text{voice}}\times\underbrace{S}_{\text{silence}} \qquad (2)
```

**The decision.** Worldly costs aside, religion $i$ beats non-belief exactly when

```math
\frac{p_i}{p_0}\times\lambda_i\times\frac{\Delta_i}{\Delta_0}>1 \qquad (3)
```

## The calculations, step by step

Unless stated otherwise: 5 religions, a reward of 1000 for the right choice and −1000 for any other, so $\Delta=2000$.

### 1. Neutrality among religions is not a tie

Each religion has probability 1/5, and possibility 0 has probability zero.

```math
\mathrm{EU}(\text{a religion})=\tfrac15(1000)+\tfrac45(-1000)=-600,\qquad \mathrm{EU}(\text{non-belief})=-1000
```

Religion leads by $\Delta/n$ = 400. With 1000 religions the lead is 2.

Now give possibility 0 the same chance as each religion, 1/6. Every act has one chance in six of being right:

```math
\mathrm{EU}(\text{any act})=\tfrac16(1000)+\tfrac56(-1000)=-\tfrac{2000}{3}\approx-666.7
```

### 2. When non-belief moves ahead

Give possibility 0 probability $\varepsilon$ and let the religions share the rest equally. By (1), with equal stakes:

```math
\varepsilon>\frac{1-\varepsilon}{n}\iff\varepsilon>\frac{1}{n+1}
```

That is 1/6 for 5 religions and 1/1001 for 1000.

**Generous gods help the defender.** If a true religion rewards the followers of *every* religion with chance $q$, the condition becomes

```math
\frac{\varepsilon}{1-\varepsilon}>\frac{1+q(n-1)}{n}
```

| $q$ (5 religions) | Right-hand side | Non-belief moves ahead above |
|:-:|:-:|:-:|
| 0 | 1/5 | 1/6 |
| 1/2 | 3/5 | 3/8 |
| 1 | 1 | 1/2 |

### 3. How strong can the silence be?

A true promise reaches us only if it is proclaimed (chance $a$) **and** then lasts as a tradition (chance $t$). So the chance of silence, if the promise is true, is

```math
s=1-at,\qquad S\le\frac1s
```

| $at$: chance a true promise would have reached us | $s$ | Silence multiplies the odds by at most |
|:-:|:-:|:-:|
| 1/100 | 99/100 | 100/99 ≈ 1.01 |
| 1/2 | 1/2 | 2 |
| 9/10 | 1/10 | 10 |

This sets aside promises to non-believers that arise without the god's proclaiming them.

### 4. The limit on the whole label ratio

Let $b$ be the chance that religion $i$'s promise would exist, given the others, even if possibility 0 were true. If the other religions' promises are equally likely either way, then $V\le 1/b$, and

```math
\lambda_i\le\frac{1}{b\,s}
```

The table uses $b=1/2$. "Reticence" supposes that half the probability of possibility 0 belongs to gods who speak one time in ten, while the rest always speak: $a=\tfrac12(1)+\tfrac12\left(\tfrac1{10}\right)=\tfrac{11}{20}$.

| Obstacle | $a$ | $t$ | $s=1-at$ | Limit on $S$ | Limit on $\lambda_i$ |
|---|:-:|:-:|:-:|:-:|:-:|
| Poor transmission only | 1 | 1/2 | 1/2 | 2 | 4 |
| Reticence only | 11/20 | 1 | 9/20 | 20/9 ≈ 2.2 | 40/9 ≈ 4.4 |
| Both | 11/20 | 1/2 | 29/40 | 40/29 ≈ 1.4 | 80/29 ≈ 2.8 |

**These inputs are illustrations, not estimates.** The results are upper limits: the true ratio could be lower, even below 1.

### 5. Small differences decide, in either direction

Start with equal odds on 5 religions and possibility 0, and let $\lambda=1.01$. After updating, the weights are 1 for possibility 0 and 1.01 for each religion, which add up to 6.05:

```math
\text{lead of religion}=\frac{1.01-1}{6.05}\times2000=\frac{400}{121}\approx3.31
```

If the starting odds are instead against religion by $1.01^2=1.0201$, the weights are 1.0201 and 1.01, which add up to 6.0701:

```math
\text{lead of non-belief}=\frac{1.0201-1.01}{6.0701}\times2000=\frac{2000}{601}\approx3.33
```

**Worldly costs.** Large stakes do beat a small cost. With $\lambda=1.01$ and a cost of 2, religion loses by 1.83 when $\Delta=100$ and wins by 1.31 when $\Delta=2000$.

### 6. If the label ratio is uncertain

Let $\lambda$ lie anywhere from 0.9 to 1.1, with equal starting odds. Neither act does better at every value. Comparing worst cases:

```math
\begin{aligned}
\text{non-belief, worst at }\lambda=1.1:&\quad 1000\left(\frac{2}{6.5}-1\right)=-\frac{9000}{13}\approx-692.3\\
\text{religion, worst at }\lambda=0.9:&\quad 1000\left(\frac{1.8}{5.5}-1\right)=-\frac{7400}{11}\approx-672.7
\end{aligned}
```

So the worst-case rule favours religion, while a rule that asks an act to win at *every* value gives no answer. The verdict depends on the rule.

### 7. Infinite rewards

If the prize is infinite and the bad outcome finite, then every act with $p_a>0$ has $\mathrm{EU}(a)=\infty$, whatever the odds. Unequal odds do not break the tie. The Wager then favours religion over non-belief only if $p_0$ is exactly zero. By (2), no finite $\lambda$ can turn a positive $p_0$ into zero, so the labels cannot justify that.

## Where each number comes from

Every number is computed in exact fractions by [`checks/symmetry_check.py`](checks/symmetry_check.py), and the output is saved in [`checks/results.json`](checks/results.json).

| Calculation | Check | Proof in the paper |
|---|---|---|
| −600 against −1000 | `P3_exception_5_gods` | Section 4 |
| Leads of 400 and 2 | `C3a_exception_edge` | Equation (1) |
| Six-way tie at −2000/3 | `T2_full_symmetry_tie` | Theorem 1 |
| Equation (1) | `P4g_unequal_stakes` | Section 3 |
| Moving ahead at 1/6 and 1/1001 | `C4a_flip_threshold` | Appendix, critical values |
| Generous gods: 1/6, 3/8, 1/2 | `C4c_inclusive_flip` | Appendix, critical values |
| Same label ratio for every religion | `P1c_exchangeable_labels` | Proposition 3 |
| Limits on silence | `P1c_silence_bound_table` | Proposition 4 |
| Limits 4, 40/9 and 80/29 | `P1g_transmission_and_reticence` | Proposition 4 |
| Lead of 3.31 | `P1b_example_lambda_1.01` | Equation (1) |
| Lead of 3.33 the other way | `P1h_mirror_lead` | Equation (1) |
| Cost example, −1.83 and +1.31 | `C4d_cost_example` | Equation (1); not in the paper |
| Worst cases, −692.3 and −672.7 | `P1f_imprecise_ratio` | Section 7 |
| Infinite-reward tie | `P6_infinite_reward_ties_unequal_odds` | Section 7 |

`formal_core.md` numbers its results differently from the paper; the check names follow `formal_core.md`. Checks with random examples illustrate the proofs and do not replace them.

## Objections the paper answers

| Objection | Short answer (Sections 6.3 and 8 of the paper) |
|---|---|
| A god who hides its rewards is made up to fit the facts | Agreed, that lowers its probability. But two of the three reasons for silence do not need a hiding god: nobody has to be told, and the promise would be hard to hand down |
| Religions offer more than promises: miracles, prophecies, experience | If that evidence is good, it counts. The case then rests on the evidence and not on the Wager |
| Nobody can say how likely a god is to announce its terms | Agreed. But then the reply to the many-gods objection rests on a disputed premise too |
| Invented gods can be ruled out by the form of the Wager | Not shown to be impossible. But on its face, a god who rewards non-belief has the same form as the others |
| This is only the many-gods objection again | It is about a *reply* to that objection, and what that reply is worth |
| Pascal says honest doubt is really passion, not lack of evidence | That is a further claim about the doubter. The Wager does not establish it |

## What is new, and what is not

**Not new, and credited in the paper:**

- Pairing each god with an opposite one, so that the Wager gives no advice: Martin (1983), Oppy (2006), Wenmackers (2018).
- The best choice depends on how probable you think each god is: Mougin and Sober (1994), Chen and Rubio (2020).
- Infinite rewards make very different bets look equal: discussed by Hájek (2003), among others.
- Using unmentioned possibilities against Pascal's mugging: Hiller and Hasan (2025).

**Offered as the paper's contribution:** treating "no tradition teaches it" as evidence with two separate parts, voice and silence, and setting upper limits on its strength. This was not found in the sources consulted, but several were not read in full, so this is **not** a firm claim to be first. Full references are in [`paper.md`](paper.md#references).

## Run it yourself

The checks need Python 3.9 or later and nothing else. They take a few seconds, use a fixed seed, and exit with an error if any check fails.

```
git clone https://github.com/batestguy/pascals-wager-paper.git
cd pascals-wager-paper
python checks/symmetry_check.py
```

Last run, 2026-12-27: **32/32 passed**.

To rebuild the Word and PDF files you also need pandoc, python-docx and LibreOffice:

```
python submission/build.py
```

## Files

| File | What it is |
|---|---|
| [`paper.md`](paper.md) | The paper. Edit this, not the Word file |
| [`submission/`](submission/) | Word and PDF copies, title page, cover letter, supplement, and the script that builds them |
| [`formal_core.md`](formal_core.md) | Definitions, results and proofs, including some not used in the paper |
| [`checks/`](checks/) | The checking script and its saved output |
| [`video/`](video/) | A captioned 2-minute explainer in simple words, its captions, and the script that draws it. Its numbers are checked against `checks/results.json` |
| [`literature_matrix.md`](literature_matrix.md) | What each source was used for, and how far it was read |
| [`sources/README.md`](sources/README.md) | Reading list. The papers themselves are copyrighted and not included |
| [`ai_use_log.md`](ai_use_log.md) | What the AI did and what the author did |
| [`journals.md`](journals.md) | Notes on candidate journals |
| [`HANDOFF.md`](HANDOFF.md), [`CLAUDE.md`](CLAUDE.md) | Current state and working rules |
| [`Pascal.txt`](Pascal.txt) | The original draft, kept unchanged. Two of its formal claims are false: that neutrality among religions gives a tie, and that unequal odds break an infinite tie |

## Limits

- **It does not show that wagering is irrational.** Anyone with good reason to accept (3) has good reason to wager.
- **It does not show that $\lambda=1$**, or that the silence is worthless. It gives upper limits under stated assumptions.
- **How teachings get handed down is argued, not measured.** That claim needs historical work.
- **The model is simple.** It treats gods as exclusive except in the generous-gods case, and mostly assumes equal rewards.
- **Novelty is not established.** Several recent papers were available only as abstracts, and one only by title. See `literature_matrix.md`.
- The symmetry argument, the dependence on credences and the infinite-reward problem are **not** new. The paper credits earlier work for them.

## Use of AI

A large language model (Claude Opus 5.6, Anthropic) was used extensively, under the author's direction and from the author's earlier draft ([`Pascal.txt`](Pascal.txt)). It improved and extended the argument, wrote the script and corrected the English. It also proposed the central analysis (Sections 5–7 of the paper), drafted the proofs and much of the text, searched and summarised the literature, and wrote critical reports on successive drafts. The paper contains a declaration, and `ai_use_log.md` has the details. No independent expert has yet checked the proofs.

## Licence

No licence has been chosen yet, so all rights are reserved.
