# Who Writes the Envelopes? Pascal's Wager and the Evidence of Silence

<!-- FIRST FULL DRAFT, 2026-12-27. Anonymous for blind review.
CHECK comments mark claims resting on an abstract or a second-hand report. Clear every one before submission.
Every number comes from checks/symmetry_check.py. -->

**Abstract.** It is well known that Pascal's Wager stalls if, for every god who rewards belief, there is an equally likely god who rewards non-belief. Defenders reply that gods of the second kind are philosophers' inventions, since no tradition proclaims them. This paper asks what that reply is worth as evidence. I treat religious promises as inscriptions on sealed envelopes and ask how likely the inscriptions we observe would be under rival hypotheses about the contents. The answer is a single likelihood ratio with two factors. The first concerns voice: would the existing promises have been written even if they were false? The second concerns silence: would a reward for honest non-belief have been announced if it were real? I show that this ratio cannot favour one religion over another when traditions are treated alike, that the size of the stakes does not affect which act it favours, and that it is bounded by quantities the Wager does not supply. A god who rewards honest non-belief has reason not to say so, and Pascal's own doctrine of the hidden God makes it hard for him to count silence as disproof. The Wager is therefore not a way round the evidence. It depends on a neglected question about evidence: who writes the envelopes, and why.

**Keywords:** Pascal's Wager; many-gods objection; absence of evidence; decision under ignorance; Pascal's mugging

## 1. The envelopes

Imagine a thousand sealed envelopes. Many carry a promise on the outside: *choose me and receive eternal happiness; choose another and lose it*. The promises conflict, so at most one is true. You must choose one envelope, or decline to choose, before any is opened. You did not see who wrote the inscriptions.

What do the inscriptions tell you about the contents? It is tempting to say: nothing, since anyone can write on an envelope. It is equally tempting to say: something, since a promise is at least a claim, and claims are sometimes true. Both answers are too quick. What an inscription tells you depends on how likely it was to be written if it were true, and how likely if it were false. That is not a question about the size of the prize.

Now add one detail. No envelope reads: *decline to choose, and you will be rewarded for your honesty*. Does the absence of that inscription show that there is no such reward? Again it depends: on whether anyone would have written it, had it been so.

This paper argues that Pascal's Wager is a choice of this kind, and that the two questions just asked, one about the inscriptions we see and one about the inscription we do not, carry more of the argument than is usually noticed. In its familiar form the Wager compares belief with non-belief across two states, God exists and God does not exist, and enters an infinite reward where belief meets existence. But the reward does not follow from God's existence. It follows from a further claim, that God rewards belief with eternal life. I shall call such a claim a *label*. The Wager reads the label as though it were the contents.

Pascal does this openly. In the Wager passage his interlocutor asks whether there is any means of "seeing the faces of the cards", and is told: "Yes, Scripture and the rest" (Pascal 1958, §233). Scripture is here a look at the hidden side of the card. But whether Scripture is a look at the hidden side, or one more inscription on the visible side, is just what is in dispute between those who hold different cards.

My target is the Wager as an argument addressed to someone for whom, as Pascal puts it, "[r]eason can decide nothing here" (§233). I do not deny that wagering may be reasonable for someone who already has grounds to trust a particular label.

## 2. What is already known

Much of the ground near this argument is occupied, and it is best to say at once what I do not claim as new.

**Symmetry.** Martin (1983) introduces a being who punishes belief and rewards non-belief, and a further being who mirrors the first. He argues that the infinite values then cancel and that the choice falls to the finite values of this life. Oppy (2006, 249–51), as reported by Wenmackers, observes that each god who rewards belief can be paired with one who assigns the rewards the other way. <!-- CHECK Oppy 2006 at first hand --> Wenmackers (2018) concludes that such symmetry defeats the Wager whether or not infinitesimal probabilities are allowed, and adds that escaping it would take a further argument for thinking the benevolent god more probable. The same pattern appears in discussions of Pascal's mugging, where Hiller and Hasan (2023) hold that a mugger's offer may be discounted when there are matching, less salient, possibilities on the other side.

**Dependence on credence.** Chen and Rubio (2020) represent infinite utilities by surreal numbers and show that the best act in a many-gods problem varies with the agent's credences, so that the Wager offers no route around the evidence. They note the likeness to the finite model of Mougin and Sober (1994). <!-- CHECK Mougin & Sober -->

**Infinite reward.** If the reward is infinite, every act with some positive chance of securing it has the same infinite expectation, and a further principle is needed to separate them. Schlesinger (1994) proposes maximising the probability of the reward; Hájek (2003, 33) points out that Pascal states no such principle. Bartha (2007) offers relative utilities.

**The neutral standpoint.** Wang (2026) argues that objections such as the many-gods objection presuppose a standpoint outside every tradition from which all could be compared, that there is no such standpoint, and that Pascal is better read as counselling people already placed within a practice. <!-- CHECK full text; also compare wording --> I take a different route. Suppose, for argument's sake, that someone did occupy that standpoint. What could they conclude? If the answer is *very little*, that supports a conclusion like Wang's without relying on his account of religious practice.

What remains open is the further argument that Wenmackers says the defender would need. There is an obvious candidate, and it is often made in passing. Gods who reward non-belief are *made up*. Real traditions, with scriptures, martyrs and millions of adherents, promise reward for faith; nobody proclaims the other kind. Chen and Rubio (2020) say as much, proposing "Silly Theism" as the name for hypotheses of the kind that philosophers discuss and no one believes. Pasternack (2012) seeks to exclude concocted hypotheses by features internal to the Wager, because appeals to theological tradition do little for an argument aimed at agnostics. <!-- CHECK Pasternack's constraints --> Saka (2001) argues against limiting the field to traditional religions. <!-- CHECK --> And Neiva (2026), treating the Wager as a decision under ignorance, finds the many-gods objection its most serious challenge there, one that calls for either a closer comparison of religious and non-religious lives or an additional criterion to break the tie. <!-- CHECK full text -->

So the reply from tradition is familiar, and so is doubt about it. What I have not found is an attempt to state what kind of evidence the reply appeals to, and how strong that evidence could be. <!-- CHECK after reading Saka, Pasternack 2012 and 2018, Mougin & Sober --> That is the task here. The tools are elementary, and the interest lies in what they show.

## 3. A model of the envelopes

There are *n* religions. *Act i* is believing in religion *i*, in whatever sense of belief the Wager recommends; *act 0* is non-belief. A *schedule* says what every act would earn. Schedule *i* pays *R* to act *i* and −*P* to every other act, for *i* = 1, …, *n*. Schedule 0 pays *R* to non-belief and −*P* to every act of belief. If no schedule holds, all acts are paid alike. Write *p*₀, *p*₁, …, *p*ₙ for the probabilities of the schedules. For now *R* and *P* are finite, though they may be as large as you like; Section 7 treats the infinite case.

This is a deliberately stark model. It makes the religions exclusive and their stakes equal. I relax the first assumption in Section 7. The second suits the present purpose, since if one religion could win simply by promising more, the Wager would reward exaggeration.

In this model a simple fact governs everything that follows. For any two acts *a* and *b*,

  EU(*a*) − EU(*b*) = (*p*ₐ − *p*_b)(*R* + *P*).  (1)

The acts earn different amounts only if one of their two schedules holds, and then they differ by exactly *R* + *P*. So the stakes fix the *size* of the difference between two acts, never its *direction*. The better act is the one whose schedule is more probable. Raising the prize from a holiday to a near-eternity makes the choice more momentous. It does not make it any clearer which choice to make.

That is the first sign of trouble for the idea that the Wager can do its work when reason decides nothing. The Wager was supposed to spare us the question of which hypothesis is more probable. By (1), that is the only question left.

## 4. What symmetry shows, and what it does not

Suppose nothing favours any schedule over any other: relabelling the acts in any way leaves the decision problem as it was. Then every act has the same prospects. This does not depend on expected utility. Any two acts will have the same probability distribution over payoffs, and the same distribution over shortfalls from the best payoff available, so *no* rule that looks only at payoffs and probabilities, and not at the names of the acts, can prefer one to the other. The Appendix gives the general statement and proof (Theorem 1).

Two features of the result matter.

First, it does not equate ignorance with equal odds. Hájek (2022, §3) rightly doubts that complete ignorance should be modelled by equal probabilities. But suppose we represent ignorance by a whole *set* of probability assignments, admitting every one that our lack of evidence leaves open. If nothing singles out an act, then swapping the names of acts turns the set into itself, and every act has the same best case and worst case across the set (Appendix, Proposition 2). Symmetry of ignorance is enough. Equality of odds is not required.

Second, and against the critic, the tie needs symmetry among *all* the acts, non-belief included. It is easy to slide from "nothing favours one religion over another" to "nothing favours any act over any other". The second does not follow from the first. Take five religions, equally probable, with *R* = *P* = 1000, and let schedule 0 have probability zero. Each religion then has expected utility −600. Non-belief has expected utility −1000. The religions tie with each other, and every one of them beats non-belief. If each of the six schedules is instead equally probable, all six acts come to −2000/3.

So neutrality among religions does not sink the Wager. A defender may accept it and say: the Wager does not tell you *which* religion, but it does tell you to have one. This position is held. Jackson (2024) suggests, for a related epistemic wager, that we may first ask whether to be theists and leave the choice between religions for later, and Saka (n.d.) reports earlier authors who hold that the Wager at least gets us as far as theism. In my terms such a defender needs *p*₀ to be smaller than each *p*ᵢ. The critic needs it not to be. Everything turns on that comparison, and the reply from tradition is an argument about it.

## 5. The label ratio

What does the record of religious promises tell us about the schedules? Let *w* be what we observe: each of the *n* religions has written its label, and there is no label promising reward for non-belief. By Bayes' theorem,

  *p*(*i* | *w*) / *p*(0 | *w*) = (*p*ᵢ / *p*₀) × λ, where λ = P(*w* | *i*) / P(*w* | 0).  (2)

Call λ the *label ratio*. It measures how far the pattern of inscriptions should move us from schedule 0 towards schedule *i*. If λ = 1 the pattern is no evidence either way. The reply from tradition, stated as evidence, is the claim that λ is large.

The label ratio has two properties that bear on the Wager at once.

**It cannot choose a religion.** Suppose the process that produces labels treats religions alike: their labels may influence each other in any way, but no religion is special in how its label depends on the truth. Then λ is the same for every *i* (Appendix, Proposition 3). The existence of religious promises can count for *some* religion against non-belief. It cannot count for *this* religion against *that* one. A defender may deny that religions are alike in this respect, and say that one has better witnesses. That is a fair move, but it is ordinary argument about historical evidence. The Wager contributes nothing to it.

**It has two factors.** By the rule for conditional probabilities, λ = *V* × *S*, where

  *V* = P(religious labels | *i*) / P(religious labels | 0),
  *S* = P(no label for non-belief | religious labels, *i*) / P(no label for non-belief | religious labels, 0).

*V* is the evidence of *voice*: are the promises we hear more to be expected if one of them is true? *S* is the evidence of *silence*: is the promise we do not hear more to be expected to be missing if it is false?

The two are independent questions with different answers. The phrase "nobody believes in such a god" runs them together.

## 6. Voice and silence

### 6.1 Voice

Voice favours religion *i* if its label is likelier to exist when true than when false. No doubt a god who rewards belief has reason to see that the terms are known, so let us grant that a true label would surely be written. The question is then how surprising a false one would be.

The defender is not well placed to call it very surprising. The religions in our model exclude each other. Whoever holds that one label is true must hold that the other *n* − 1 are false and were written nonetheless. False promises of eternal reward are thus, on the defender's own view, something human beings have produced again and again, with sincerity, scripture and sacrifice. The question for *V* is whether one more would be hard to explain.

This can be put as a bound. Suppose the other religions would have written their labels just the same whether *i* or 0 is the true schedule. Let *b* be the probability that *i*'s label would also be written, given the others, if 0 were true. Then *V* cannot exceed 1/*b* (Appendix, Proposition 4). If a further false label is as likely as not, voice at most doubles the odds. To make *V* large, one must hold that *i*'s label in particular would have been very unlikely to arise unless true. That is a claim about the origins of a religion. It may be defensible. It is not one that a person for whom reason decides nothing has available.

There is a further reason for caution, familiar to anyone who works with data. The labels we see are those that lasted. A promise of eternal reward to those who join, with a penalty for those who leave, may help a movement to last whether or not the promise is true. If so, surviving labels will tend to be of this kind on any hypothesis, much as published studies tend to report positive results whether or not the effects are real. I put this forward as a possibility that has to be excluded, not as established history. Until it is excluded, a chorus of such promises should impress us less than its volume suggests.

Pascal saw the general point clearly where rivals were concerned. A later fragment asks who bears witness to Muhammad and answers: "Himself" (§595). Another dismisses other religions with the words "They have no witnesses" (§591). Whatever one thinks of these judgements as history, their logic is that a promise vouched for only by those who make it is not yet evidence of what it promises. That is the logic of the envelope. It has to be applied to every envelope or to none.

### 6.2 Silence

Now for the missing label. Silence is evidence against schedule 0 only so far as schedule 0, if true, would probably have been announced.

The general principle is not in doubt. Sober (2009) shows by the law of likelihood that where finding something would support a hypothesis, not finding it must count against that hypothesis to some degree. <!-- CHECK Sober; read via Strevens 2009 --> The question is always how much. If *s* is the probability that no such label would exist, given the religious labels and the truth of schedule 0, then *S* is at most 1/*s*. If a true reward for non-belief would have been announced with probability 1/100, silence multiplies the odds by at most 100/99, which is to say hardly at all. If with probability 1/2, by at most 2. If with probability 9/10, by at most 10. Silence speaks loudly only when speech was to be expected.

Was it? It helps to separate two kinds of god who might reward non-belief.

The first simply prefers not to be believed in, or takes pleasure in reversing the usual terms. Martin's (1983) Perverse Master is of this kind. I have no idea whether such a being would announce its terms, and I doubt that anyone else has.

The second rewards *honest* non-belief: the condition of someone who, finding the evidence insufficient, declines to believe, and declines in particular to believe for the sake of the reward. This god has long been in the literature. Saka (n.d.) calls it the Professor's God and traces it to Martin and Mackie. What has not, as far as I know, been remarked is its bearing on silence. <!-- CHECK Martin 1990, Mackie 1982, Saka 2001 --> A god who rewards honest non-belief has a reason *not* to announce it. An authentic announcement would be evidence that the god exists, and so would remove the condition in which honest non-belief is possible. An announcement of uncertain origin would offer a motive to feign that condition. Someone who withholds belief to collect a prize is wagering too, on another envelope. As examiners know, there are qualities one cannot test for after publishing the marking scheme.

So this hypothesis predicts the very silence that is supposed to refute it. On this hypothesis *s* is close to 1, and *S* is close to 1 or below it. The absence of a tradition proclaiming a reward for honest doubt is roughly what we should expect if there were such a reward. It is also roughly what we should expect if there were not. It is therefore very weak evidence of anything.

Pascal is in a poor position to object. He insists that God is hidden, and he treats hiddenness as something a true religion must teach: "every religion which does not affirm that God is hidden, is not true; and every religion which does not give the reason of it, is not instructive" (§584). Someone who holds that the true God may have good reasons for obscurity cannot treat obscurity as the mark of a false one. The hypothesis of a god who values honest non-belief does affirm that God is hidden, and it gives the reason of it.

### 6.3 Taken together

Combining the bounds, λ is at most 1/(*bs*). If a further false label is as likely as not, and a true reward for non-belief would go unannounced nine times in ten, λ is at most 20/9. That is not nothing. But the reply from tradition was supposed to show that gods who reward non-belief may be left out of the matrix altogether, and no finite λ can do that. By (2), if *p*₀ is positive before we consult the labels, it is positive afterwards. Leaving schedule 0 out is not a harmless simplification. It amounts to assigning it probability zero at the outset, and nothing written on the envelopes can justify that.

## 7. What the ratio decides

Put (1) and (2) together. Believing in religion *i* is better than non-belief exactly when

  (*p*ᵢ / *p*₀) × λ > 1,  (3)

plus a small correction if belief has costs in this life. The size of the prize does not appear in (3). The Wager succeeds, as a case for belief over non-belief, if and only if the prior odds and the label ratio jointly favour some single religion over schedule 0.

**A low bar for the critic.** Condition (3) compares schedule 0 with *each religion singly*, not with all of them together. If *n* religions share the remaining probability equally, non-belief is the better choice as soon as schedule 0 has probability above 1/(*n* + 1): one in six against five religions, one in 1001 against a thousand. The reason is that believers in the wrong religion do no better, in this model, than non-believers. "Some religion is probably true" is no help to someone who must choose one.

This bears on the advice to settle theism first and choose a religion later. The advice assumes that theism in general is an option with prospects of its own. If gods are exclusive it is not, for no schedule rewards it. The case for theism is only as good as the case for the best single religion.

**A low bar for the defender too.** The same arithmetic can be turned round. Start from equal odds on five religions and schedule 0, and let λ be only 1.01. Belief in any one religion then leads non-belief by about 3.3 when *R* + *P* is 2000, and the lead grows in proportion to the stakes. More generally, starting from a tie, a shift of one part in a million towards any act makes it uniquely best, by 0.002 if the stakes are 2000 and by two million if they are 2 × 10¹² (Appendix, Proposition 5).

This may look like a victory for the Wager: the faintest reason to think λ above 1 is enough. But it is equally enough for the other side. The faintest reason to think λ below 1, or *p*₀ above *p*ᵢ, makes non-belief best by an equally enormous margin. When the stakes are vast, the verdict is a magnified image of whatever small inclination went in. The magnification is no reason to trust the inclination. A person who has settled views about λ and the priors may act on them. A person for whom reason decides nothing, and whose uncertainty about λ takes in values on both sides of 1, gets no instruction from the Wager.

**Generous gods.** The defender's best response is to make the gods less exclusive. Suppose that, if a religion is true, there is a chance *q* that its god rewards every sincere believer of whatever religion. Then belief in general does have prospects, and the bar for schedule 0 rises. With five religions it goes from 1/6 at *q* = 0 to 3/8 at *q* = 1/2 and 1/2 at *q* = 1. This is a real concession. If one is confident that whatever god there may be looks kindly on faith as such, the many religions support each other, and the Wager for faith as such is in much better shape. But that confidence is itself a view about the contents of the envelopes, and not one that most of the inscriptions express. Moreover, a god generous enough to reward sincere belief in the wrong religion may be generous enough to reward sincere non-belief, and that outcome favours neither side.

**Infinite rewards.** If *R* is infinite and *P* finite, an act has infinite expectation whenever its schedule has positive probability. Then if *p*₀ is positive at all, belief and non-belief tie, and neither λ nor unequal priors can break the tie. The infinite Wager thus gives the defender a definite win only if *p*₀ is exactly zero, which the labels cannot show. The usual remedy is to add a principle that prefers the more probable route to an infinite reward (Schlesinger 1994). With that principle, the choice is once more governed by (3). The label ratio is idle in the infinite Wager as Pascal states it, and decisive in the infinite Wager as repaired.

## 8. Objections

**"The hypothesis is ad hoc."** A god who rewards honest non-belief and conceals the fact sounds designed to escape refutation. A hypothesis chosen because it predicts the data should pay for that in prior probability.

Perhaps it should. Notice, though, what has happened. The complaint is no longer that nobody proclaims this god. It is that this god is antecedently improbable. That is a claim about *p*₀, not about λ, and to help the defender it must be a comparative claim: that this god is less probable, before any testimony, than each of the particular gods whose labels we possess. It is not obvious. The established religions are detailed. Their schedules turn on particular events, persons and conditions, and detail costs prior probability as well. That a just god would not penalise honest judgement is, by comparison, a simple idea and one with some moral appeal. I do not claim that it is more probable. I claim that the defender owes an argument, and that the argument will not be a wager.

**"Traditions carry evidence beyond their promises."** They offer miracles, prophecies, religious experience, moral fruit. Why treat them as bare inscriptions?

Because the Wager does. If such evidence is good, it raises some *p*ᵢ, and (3) may be satisfied. Then it is reasonable to believe in that religion, or at least to wager on it, and I have no quarrel with the conclusion. But the evidence is now doing the work, and doing it by raising a probability, which is what evidence does in arguments that are not wagers. A two-stage strategy, which uses evidence to select the live options and prudence to choose among them, concedes this at the first stage.

**"The label ratio is hopelessly subjective."** Who can say how likely a god is to announce his terms?

I agree that it is subjective, and I think this is where the argument leads. Strevens (2009) distinguishes objective from merely subjective evidence by whether the relevant likelihoods command agreement, and argues that absence of evidence, though it is evidence, is typically not objective evidence, because the probability of failing to find something that is there depends on contested background assumptions. The silence of the traditions is a clear case. How likely a hidden god is to stay hidden is not something on which believer and unbeliever can be expected to agree in advance. But the critic of the Wager does not need an agreed value. It is the *defender* who offers a public argument, meant to move any prudent person whatever their views. If a crucial step depends on a quantity about which prudent people may differ, and differ on both sides of the line that matters, the argument is not public in that sense.

**"Concocted gods can be excluded on structural grounds."** Perhaps the Wager's own form shuts out hypotheses of certain kinds, as Pasternack (2012) proposes. <!-- CHECK his constraints against schedule 0 before submission --> Any such ground has to be applied evenly. Schedule 0 has the same form as the religious schedules: it links an act to a reward by the will of a god. A filter that rejects it for its form will reject them too. A filter that rejects it for want of adherents is an appeal to voice and silence, and has been dealt with.

**"This is only the many-gods objection again."** It is a relative. The many-gods objection says that there are more columns than Pascal allowed for. The present point concerns the reply to that objection. It accepts that columns may be weighted, asks what the existence of religious traditions contributes to the weights, and finds that it contributes the same to every religion, and between religion and non-belief a modest amount that depends on who would have spoken and who would have kept silent.

## 9. Beyond Pascal

The same question can be asked wherever a large promise is made on slight authority. In Pascal's mugging (Bostrom 2009), a stranger offers an astronomical reward for your wallet. Hiller and Hasan (2023) make two points that my account brings together. One is symmetry: there are equally remote possibilities on the other side. The other, in a footnote, is about evidence: someone with extraordinary powers would have little need of your wallet, so the request is itself evidence against the claim. In present terms, the first says that the priors do not favour paying, and the second says that the voice factor is below 1. What can be added is the matter of silence. The possibilities on the other side, a great harm that follows from paying or a great good that follows from refusing, have no spokesman. To count that against them, we should have to think that they would have had one.

There is a general caution here for arguments that rest on small probabilities of vast outcomes. The outcomes that come to our notice are those that someone had a reason to describe. Before comparing the stakes, it is worth asking how the list was drawn up. Statisticians ask this of every sample. The inscriptions on the envelopes are a sample too.

## 10. Conclusion

A neutral judge of the envelopes, if there were one, would find the following. The size of the promised reward does not say which envelope to choose. The existence of the promises gives no reason to prefer one promise to another. Whether the promises together give reason to choose some envelope over none depends on how readily such promises are written when false, and on whether the opposite promise would have been written if true. The first is a question about human beings. The second is a question about what a god would do. The Wager answers neither.

Several limits should be kept in view. I have not shown that wagering is irrational. Whoever has good reason to accept condition (3) has good reason to wager. I have not shown that the label ratio is equal to 1, only that it is bounded by quantities in dispute. The model assumes equal stakes and, except where noted, exclusive gods. And the suggestion that promises of this kind survive because they help movements to survive is a conjecture that would need historical evidence.

Pascal thought that one could see the faces of the cards. If he was right, there is no need to wager. If we cannot see them, we should at least ask who wrote on the backs.

## Appendix: statements and proofs

**Setting.** *A* = {0, 1, …, *n*} is the set of acts. A schedule is a function *s* from *A* to the real numbers together with ±∞. A prior *p* is a probability on a finite set 𝒮 of schedules. A permutation *g* of *A* acts on schedules by (*g*·*s*)(*a*) = *s*(*g*⁻¹(*a*)). For a group *G* of permutations, *p* is *G-neutral* if 𝒮 is closed under *G* and *p*(*g*·*s*) = *p*(*s*) for every *g* in *G* and *s* in 𝒮. Write *M*(*s*) for the greatest value of *s*.

**Theorem 1.** *Let p be G-neutral and let b = g(a) for some g in G. Then under p the pair (s(b), M(s)) has the same distribution as the pair (s(a), M(s)). Hence a and b are ranked equally by every rule that depends only on the distribution of payoffs or of shortfalls from the best payoff. If G can carry any act to any other, no such rule has a unique best act.*

*Proof.* Let *s*′ = *g*⁻¹·*s*. The map from *s* to *s*′ is a bijection of 𝒮 and preserves *p*. We have *s*′(*a*) = *s*(*g*(*a*)) = *s*(*b*), and *M*(*s*′) = *M*(*s*), since permuting acts only reorders payoffs. So (*s*(*b*), *M*(*s*)) = (*s*′(*a*), *M*(*s*′)), and *s*′ has distribution *p*. ∎

**Proposition 2.** *Let K be a set of priors, with finite payoffs, that is carried onto itself by every g in G. If b = g(a), then a and b have the same infimum and the same supremum of expected utility over K.*

*Proof.* The expected utility of *g*(*a*) under *g*·*p* equals that of *a* under *p*, and *p* ↦ *g*·*p* maps *K* onto itself. ∎

**Proposition 3.** *Let w be the record in which every religious label is present and the label for non-belief is absent. Suppose P(g·v | g(k)) = P(v | k) for every record v, every schedule k, and every permutation g that fixes 0. Then P(w | i)/P(w | 0) is the same for all i ≥ 1.*

*Proof.* Given *i*, *j* ≥ 1, choose *g* fixing 0 with *g*(*i*) = *j*. Then *g*·*w* = *w*, so P(*w* | *j*) = P(*g*·*w* | *g*(*i*)) = P(*w* | *i*). ∎

**Proposition 4.** *S ≤ 1/s, where s = P(no label for non-belief | religious labels, 0). If the labels of the religions other than i have the same probability under i and under 0, then V ≤ 1/b, where b = P(label i | the other religious labels, 0). In that case λ ≤ 1/(bs).*

*Proof.* The numerator of *S* is a probability, so at most 1. By the chain rule *V* is the product of P(others | *i*)/P(others | 0), which is 1 by assumption, and P(label *i* | others, *i*)/*b*, which is at most 1/*b*. ∎

**Proposition 5.** *Let all acts have equal, finite expected utility under p, and let a\* be the unique best act under schedule s\*. For every ε in (0, 1], a\* is the unique best act under (1 − ε)p + εs\*, and leads act b by ε(s\*(a\*) − s\*(b)).*

*Proof.* Expected utility is linear in the prior, and the first component contributes nothing to differences between acts. ∎

**Flip points in Section 7.** Let schedule 0 have probability ε and let the religions share the rest equally. By (1), non-belief is better if and only if ε > (1 − ε)/*n*, that is, ε > 1/(*n* + 1). If a true religion rewards every believer with chance *q*, belief in *i* is rewarded with probability (1 − ε)(1 + *q*(*n* − 1))/*n*. Non-belief is then better if and only if ε/(1 − ε) > (1 + *q*(*n* − 1))/*n*.

All numerical values in the text were computed in exact arithmetic by a short script, available with the paper. <!-- add public link; keep it anonymous during review -->

## Declaration on the use of AI

<!-- AUTHOR: this must be true and in your own words. Suggested text, to be corrected: -->
[DRAFT, TO BE CONFIRMED BY THE AUTHOR: A large language model (Claude Opus 5.6, Anthropic) was used extensively in preparing this paper. It searched and summarised the literature, proposed the likelihood analysis in Sections 5–7, drafted the proofs and the checking script, and drafted the text. The author supplied the envelope example and the original argument, chose the thesis, checked the proofs and the sources, revised the text, and takes full responsibility for the content.]

## References

<!-- CHECK every entry against the published version -->

- Bartha, Paul. 2007. "Taking Stock of Infinite Value: Pascal's Wager and Relative Utilities." *Synthese* 154 (1): 5–52.
- Bostrom, Nick. 2009. "Pascal's Mugging." *Analysis* 69 (3): 443–445.
- Chen, Eddy Keming, and Daniel Rubio. 2020. "Surreal Decisions." *Philosophy and Phenomenological Research* 100 (1): 54–74.
- Hájek, Alan. 2003. "Waging War on Pascal's Wager." *Philosophical Review* 112 (1): 27–56.
- Hájek, Alan. 2022. "Pascal's Wager." In *The Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/pascal-wager/
- Hiller, Avram, and Ali Hasan. 2023. "How to Save Pascal (and Ourselves) From the Mugger." *Dialogue* 64 (2): 359–375. https://doi.org/10.1017/S0012217323000392 <!-- online 2023, issue 2025: settle the year -->
- Jackson, Elizabeth. 2024. "An Epistemic Version of Pascal's Wager." *Journal of the American Philosophical Association* 10 (3): 427–443.
- Martin, Michael. 1983. "Pascal's Wager as an Argument for Not Believing in God." *Religious Studies* 19 (1): 57–64.
- Mougin, Gregory, and Elliott Sober. 1994. "Betting Against Pascal's Wager." *Noûs* 28 (3): 382–395.
- Neiva, André. 2026. "Pascal's Wager as a Decision Under Ignorance." *Erkenntnis* 91 (3): 1007–1031.
- Oppy, Graham. 2006. *Philosophical Perspectives on Infinity*. Cambridge: Cambridge University Press.
- Pascal, Blaise. 1958. *Pascal's Pensées*. Translated by W. F. Trotter, with an introduction by T. S. Eliot. New York: E. P. Dutton. Project Gutenberg ebook 18269. (First published 1670.)
- Pasternack, Lawrence. 2012. "The Many Gods Objection to Pascal's Wager: A Decision Theoretic Response." *Philo* 15 (2): 158–178.
- Saka, Paul. 2001. "Pascal's Wager and the Many Gods Objection." *Religious Studies* 37 (3): 321–341.
- Saka, Paul. n.d. "Pascal's Wager about God." In *Internet Encyclopedia of Philosophy*. https://iep.utm.edu/pasc-wag/
- Schlesinger, George. 1994. "A Central Theistic Argument." In *Gambling on God: Essays on Pascal's Wager*, edited by Jeff Jordan, 83–99. Lanham, MD: Rowman & Littlefield.
- Sober, Elliott. 2009. "Absence of Evidence and Evidence of Absence: Evidential Transitivity in Connection with Fossils, Fishing, Fine-Tuning, and Firing Squads." *Philosophical Studies* 143 (1): 63–90.
- Strevens, Michael. 2009. "Objective Evidence and Absence: Comment on Sober." *Philosophical Studies* 143 (1): 91–100.
- Wang, Xiaoyang. 2026. "Pascal's Wager and the Myth of the Neutral Calculator." *International Journal for Philosophy of Religion* 99: 14.
- Wenmackers, Sylvia. 2018. "Do Infinitesimal Probabilities Neutralize the Infinite Utility in Pascal's Wager?" In *Pascal's Wager*, edited by Paul Bartha and Lawrence Pasternack, 293–314. Cambridge: Cambridge University Press.
