# Who Writes the Envelopes? Pascal's Wager and the Evidence of Silence

<!-- SECOND DRAFT, 2026-12-27, after an internal referee report. Anonymous for blind review.
CHECK comments mark claims resting on an abstract or a second-hand report. Clear every one before submission.
Every number comes from checks/symmetry_check.py. -->

**Abstract.** Pascal's Wager is in trouble if a god who rewards non-belief is as probable as the gods who reward belief. Defenders reply that nobody proclaims a god of the first kind. This paper asks what that reply is worth as evidence. I treat religious promises as inscriptions on sealed envelopes, written by unknown hands, and ask how probable the observed inscriptions are under rival hypotheses about the contents. The reply then becomes a likelihood ratio with two factors: voice (would the promises we hear have been made anyway?) and silence (would the promise we do not hear have been made if it were true?). Both are affected by selection. Promises that reward joining a community acquire people to repeat them; a promise that rewards not joining does not. I give bounds on the ratio, show that it favours no religion over another unless their origins are treated differently, and show that scaling up all the eternal stakes does not alter which act is favoured. The reply from tradition is therefore evidence, but of limited and disputable strength, and it cannot justify leaving the unproclaimed god out. The Wager needs an answer to a question about evidence that it was meant to let us avoid.

**Keywords:** Pascal's Wager; many-gods objection; absence of evidence; selection effects; Pascal's mugging

## 1. The envelopes

Imagine a thousand sealed envelopes. Many carry a promise on the outside: *choose me and receive eternal happiness; choose another and lose it*. The promises conflict, so at most one is true. You must choose one envelope, or decline to choose, before any is opened. You did not see who wrote the inscriptions.

How much do the inscriptions tell you about the contents? That depends on how likely each was to be written if it were true, and how likely if it were false. It does not depend on the size of the prize.

Now add one detail. No envelope reads: *decline to choose, and you will be rewarded*. Does the absence of that inscription show that there is no such reward? Again it depends: on whether anyone would have written it, had it been so.

I shall argue that Pascal's Wager is a choice of this kind, and that these two questions, about the inscriptions we see and the inscription we do not, matter more to it than is usually noticed. In its familiar form the Wager compares belief with non-belief across two states, God exists and God does not exist, and enters an infinite reward where belief meets existence. But the reward does not follow from God's existence. It follows from a further claim, that God rewards belief with eternal life.

I shall keep two things apart. A *schedule* is a hypothesis about what each choice would in fact earn; it is what is in the envelope. A *label* is a promise of such earnings, put forward as true by a continuing community; it is what is written outside. Philosophers' examples are not labels in this sense, since those who invent them do not put them forward as true.

My target is the Wager as an argument addressed to someone for whom, in Pascal's words, "[r]eason can decide nothing here" (Pascal 1958, §233). It is not Pascal's whole apologetic, which has much to say about evidence. When his interlocutor asks whether there is any means of "seeing the faces of the cards", he is told: "Yes, Scripture and the rest" (§233). That answer leads out of the Wager and into a dispute about whether Scripture shows us the face of the card or is one more thing written on its back. This paper is about how the Wager fares while that dispute is unsettled.

## 2. What is already known

Much of the ground near this argument is occupied, and I should say what I do not claim as new.

**Symmetry.** Martin (1983) introduces a being who punishes belief and rewards non-belief, and a further being who mirrors the first. He argues that the infinite values cancel and the choice falls to the finite values of this life. Wenmackers (2018), following Oppy (2006), notes that each god who rewards belief can be paired with one who assigns the rewards the other way. <!-- CHECK Oppy 2006, Arguing about Gods, 250-51, at first hand --> She concludes that such symmetry defeats the Wager, with or without infinitesimal probabilities, and that escaping it would take a further argument for thinking the benevolent god more probable. Hiller and Hasan (2025) use matching possibilities in a similar way against Pascal's mugging.

**Dependence on credence.** Chen and Rubio (2020) represent infinite utilities by surreal numbers and include in their example a god who rewards atheists. Which act is best then varies with the agent's credences, and they conclude that the Wager is no way round the evidence. My conclusion agrees with theirs. What I add is an account of one body of evidence on which the matter turns. They note the likeness of their analysis to the finite model of Mougin and Sober (1994). <!-- CHECK Mougin & Sober -->

**Infinite reward.** If the reward is an undifferentiated infinity, every act with some positive chance of it has the same expectation. Some add a principle that favours the more probable route (Schlesinger 1994). Others replace the infinite utility by one that responds to probability: Hájek (2003) describes several such reformulations, and Bartha (2007) develops relative utilities.

**The neutral standpoint.** Wang (2026) argues that the many-gods objection and others presuppose a standpoint outside every tradition from which all could be compared, that there is no such standpoint, and that Pascal is better read as counselling people already placed within a practice. <!-- CHECK full text; compare wording --> I take a different route. Suppose that someone did occupy that standpoint. What could they conclude from what they see?

What remains open is the further argument that Wenmackers says a defender would need. An obvious candidate is often made in passing: gods who reward non-belief are inventions, whereas real traditions, with scriptures, martyrs and many adherents, promise reward for faith. Chen and Rubio themselves, though they keep such a god in their example, remark that nobody believes in it and propose the name "Silly Theism". Others have tried to turn a thought of this sort into a principled restriction, for instance to traditional religions, and have been criticised for it (Saka 2001). <!-- CHECK; Saka reports Jordan --> Pasternack (2012) looks instead for grounds of exclusion within the Wager's own structure. <!-- CHECK his constraints --> And Neiva (2026), treating the Wager as a decision under ignorance, finds the many-gods objection its most serious challenge there, one that calls for a closer comparison of religious and non-religious lives or a further criterion to break the tie. <!-- CHECK full text -->

So the reply from tradition is familiar, and so is doubt about it. I have not found an attempt to say what kind of evidence it is and how strong it could be. <!-- CHECK after Saka 2001, Pasternack 2012 and 2018, Mougin & Sober, Jordan 2006 --> That is the task here.

## 3. A model

There are *n* religions. *Act i* is taking up religion *i*, in whatever sense the Wager recommends. *Act 0* is not taking up any. For *i* = 1, …, *n*, schedule *i* gives the best outcome to act *i* and a worse one to every other act. Schedule 0 gives the best outcome to act 0 and a worse one to every act of taking up a religion. Let Δₖ > 0 be the difference between the better and the worse outcome under schedule *k*. Under any remaining possibility, all acts have the same eternal outcome. Write *p*₀, *p*₁, …, *p*ₙ for the probabilities of the schedules, all positive unless I say otherwise. For now every Δₖ is finite, though it may be as large as you like.

The model makes religions exclusive; Section 7 relaxes that. For any two acts *a* and *b*,

  EU(*a*) − EU(*b*) = *p*ₐΔₐ − *p*_bΔ_b,  (1)

because the two acts earn different amounts only if one of their own schedules holds. If act *a* also costs *c* more than *b* in this life, subtract *c*.

Two consequences matter. First, multiplying all the eternal stakes by the same factor leaves the sign of (1) unchanged. Making eternity longer makes the choice more momentous without making it clearer. Large stakes do overwhelm worldly costs, and this is something the Wager gets right: if *p*ₐΔₐ exceeds *p*_bΔ_b, then a large enough scale makes *c* irrelevant. But they do this for whichever act is already ahead.

Second, *relative* stakes do matter. A religion that promises more has a larger Δ. But the size of the promise is itself something we have only on the label's word, and if larger promises were simply credited, the Wager would favour whoever wrote the most extravagant one. I shall mostly assume equal stakes, so that the act with the more probable schedule is better, and mark where this matters.

## 4. What symmetry shows, and what it does not

Suppose nothing favours any act over any other: however we permute the acts, the decision problem is the same. Then no rule of choice that ignores the names of the acts can select one act and reject another. This is not confined to expected utility (Appendix, Theorem 1).

This does not equate ignorance with equal odds. Hájek (2022, §3) doubts that complete ignorance should be modelled by equal probabilities. But suppose we represent it by a *set* of probability assignments, admitting every one that our lack of evidence leaves open. If permuting the acts carries this set into itself, then every act has the same best case and the same worst case across the set (Appendix, Proposition 2). What is needed is that our ignorance favour nothing, not that the odds be equal.

The critic must be careful here, however. The tie needs symmetry among *all* the acts, non-belief included, and that does not follow from symmetry among the religions. Take five religions with equal probability 1/5, let each pay 1000 to its followers and −1000 to everyone else, and let schedule 0 have probability zero. Each religion then has expected utility −600 and non-belief has −1000. The religions tie, and every one beats non-belief. If the five religions and schedule 0 instead have probability 1/6 each, all six acts come to −2000/3.

So neutrality among religions does not sink the Wager. A defender may accept it and say that the Wager tells you to have some religion, though not which. Jackson (2024) suggests, for a related epistemic wager, that we may ask first whether to be theists and leave the choice between religions for later, adding that if the goods on offer are similar one should follow the religion one finds most probable. Saka (n.d.) reports others who hold that the Wager at least takes us as far as theism, and objects that this overlooks gods who reward sceptics. In the present terms, with equal stakes, the defender needs *p*₀ to be smaller than some *p*ᵢ. She does not need it to be zero. The reply from tradition is an argument that it is smaller.

## 5. The label ratio

Let *w* be the record we observe: each of the *n* religions has a label, and there is no label promising reward for taking up none. By Bayes' theorem,

  *p*(*i* | *w*) / *p*(0 | *w*) = (*p*ᵢ / *p*₀) × λᵢ, where λᵢ = P(*w* | *i*) / P(*w* | 0).  (2)

Call λᵢ the *label ratio*. It says how far the pattern of labels should move us from schedule 0 towards schedule *i*. If it is 1, the pattern is no evidence either way.

**Among religions.** Suppose religions are alike in how their labels depend on the truth and on one another, so that permuting the religions leaves the whole probabilistic story unchanged. Then λᵢ is the same for every *i* (Appendix, Proposition 3), and the labels do not favour any religion over any other. The supposition is a strong one. Some traditions descend from others, and a defender may say that one has better witnesses than another. But then the case for that religion rests on the history of its label. It is an ordinary argument from testimony, to be judged as such, and the Wager adds nothing to it.

**Between religion and non-belief.** By the chain rule λᵢ = *V* × *S*, where

  *V* = P(religious labels | *i*) / P(religious labels | 0),
  *S* = P(no label for non-belief | religious labels, *i*) / P(no label for non-belief | religious labels, 0).

*V* is the evidence of *voice*: are the promises we hear more to be expected if schedule *i* is true? *S* is the evidence of *silence*: is the missing promise more to be expected to be missing if schedule *i* is true? "Nobody believes in such a god" runs the two together.

One might object that the record is not as I describe it. Saka (n.d.) mentions a form of Buddhism on which filling the mind with belief in God stands in the way of salvation. If that is a label for non-belief, then the silence is not complete, and the reply from tradition is weaker than its defenders suppose. I shall give them the benefit of the doubt, on the ground that such a label rewards a demanding practice of its own and not merely declining to take up a religion.

## 6. Voice and silence

### 6.1 Voice

Grant that a god who rewards the followers of *i* would see to it that the terms were known, so that a true label would surely exist. How surprising would a false one be?

The defender cannot say that false labels are rare. If the religions exclude one another, then whoever holds that one label is true holds that the other *n* − 1 are false and exist nonetheless. The question is whether one more would be hard to explain. Suppose, first, that the other religions' labels are as probable under schedule *i* as under schedule 0, and let *b* be the probability that *i*'s label would exist, given the others, if schedule 0 were true. Then *V* is at most 1/*b* (Appendix, Proposition 4). If a further false label is as likely as not, voice at most doubles the odds. For *V* to be large, *i*'s label must have been very unlikely to arise unless true.

The first supposition can fail. Pascal held that a God who hides would be accompanied by other religions (§584). If the truth of *i* makes its rivals' labels more probable, *V* is larger; if the truth of *i* would have been expected to displace them, *V* is smaller. Either way the argument is now about the history of religions.

There is also a selection effect. The labels we see are those that were repeated for long enough to reach us. A label is repeated by a community, and a promise that rewards belonging gives people a reason to belong and to recruit. One would expect labels of this kind to be over-represented among survivors whether or not any is true, as striking results are over-represented among published studies whether or not the effects are real. How strong the effect has been is a historical question that I leave open. The point is that *b* is the probability that a false label should come to exist *and last*, and that for promises which reward belonging there is a known way for this to happen.

Pascal applied a similar thought to rivals. He asks who bears witness to Muhammad and answers: "Himself" (§595). Whatever one thinks of this as history, the principle is sound: a promise vouched for only by those who make it is weak evidence of what it promises. It applies to every label. Pascal believed that his own passed the test, and offered evidence that it did. That evidence is not part of the Wager.

### 6.2 Silence

It is a consequence of the law of likelihood that if finding something would support a hypothesis, not finding it counts against that hypothesis to some degree (Sober 2009; Strevens 2009). <!-- CHECK Sober at first hand --> So the missing label is some evidence against schedule 0, provided schedule 0 makes such a label more probable. The question is how much. Let *s* be the probability of silence, given the religious labels and schedule 0. Then *S* is at most 1/*s*. If a true reward for non-belief had one chance in a hundred of being proclaimed, silence multiplies the odds by at most 100/99. If it had one chance in two, by at most 2; if nine in ten, by at most 10. For silence to be strong evidence, *s* must be small. There are two reasons to think it is not.

**No carriers.** The first concerns people and not gods. A label, as I have defined it, is put forward by a continuing community. A promise that rewards joining creates the community that repeats it. A promise that rewards *not* joining does not. Those who accepted it would have no meetings to attend, no children to instruct in it, and no reason to seek converts, since the unconverted are already doing what it asks. So even if someone had once received and announced such a promise, truly, we should not expect to find a tradition proclaiming it now. The process that puts labels in front of us favours one kind of content and filters out the other. Those who say that no tradition teaches a reward for non-belief are right, but traditions are the wrong place to look for it.

The argument has a limit. A god who wanted the reward known could find other means. Some schedules under which non-belief is rewarded involve a god who wants just that, and under those silence would be surprising.

**Reticent gods.** The second reason is that some gods who might reward non-belief have grounds for not publishing the terms. Consider a god who values proportioning belief to evidence, and who rewards those who, finding the evidence insufficient, do not talk themselves into belief for the sake of gain. This figure has long been in the literature; Saka (n.d.) calls it the Professor's God and traces it to Martin and Mackie. <!-- CHECK Martin 1990, Mackie 1982; add to references once seen -->

This god may seem out of place in the Wager. Someone who stays a non-believer in order to win its reward is acting for gain as well. But look at whom the Wager addresses. Pascal's interlocutor says: "I am … so made that I cannot believe" (§233). His non-belief is already there, and rests on his finding that reason does not decide. What the Wager proposes is that he set about removing it, "by acting as if they believed, taking the holy water, having masses said", because of what he stands to gain (§233). For him, act 0 is to leave an honest state of mind alone, and act *i* is to change it for a prize. The god I have described rewards the first and not the second. It need not punish sincere believers, or have any quarrel with them. They are not the people to whom the Wager is addressed.

Why would such a god be reticent? Because what it values is a response to evidence that is not shaped by reward, and to advertise a reward is to shape it. This is so even if the god can tell the honest from the calculating. The announcement would not deceive the god; it would change the people. The same thought is familiar in a different setting, where it has been argued that God remains hidden because a clear view of the rewards and punishments would leave too little room for a free moral response (Murray 1993). <!-- CHECK Murray 1993 --> Whoever finds that explanation of God's hiddenness at all plausible should find this one plausible too.

I do not say that such a god would certainly keep silent. A faint or doubtful announcement would disturb people's motives only a little, and might do some good. The claim is comparative: on this hypothesis the lack of a prominent and lasting tradition is not surprising.

**How much.** Suppose, to be generous to the defender, that the first reason is set aside entirely, that half the probability of schedule 0 belongs to gods who would certainly have made themselves heard, and that the other half belongs to reticent gods who keep silent nine times in ten. Then *s* is 9/20 and *S* is at most 20/9, a little over 2. If *b* is 1/2 and the assumption behind the bound on voice holds, the label ratio is at most 40/9, or about 4.4. These figures are illustrations and I attach no importance to them. They show the kind of claim that would be needed to make the ratio large: that schedule 0 belongs almost entirely to gods who would have spoken, or that religious labels would hardly ever arise and last unless true.

### 6.3 What the hidden God allows

It may be said that Pascal's God is also hidden, so that he at least cannot complain of a god who does not announce itself. Pascal has an answer. His God is only partly hidden: "There is enough light for those who only desire to see, and enough obscurity for those who have a contrary disposition" (§430). To the man who says that God would have left signs, he replies: "He has done so; but you neglect them" (§236). He denies that any reasonable person can claim to have sought everywhere and found nothing (§194). On this view there are no honest non-believers of the kind the last section describes, and a true religion will have left traces.

The answer is consistent, but it cannot be given from within the Wager. If there is enough light for anyone who looks, then it is not the case that reason can decide nothing, and the right advice to the interlocutor is to look, as Pascal goes on to say. If the interlocutor's description of himself is accepted, as the Wager accepts it, there is at least one person for whom the light has not been enough. The defender may appeal to the signs or to the Wager. If the signs are good she does not need the Wager's indifference to them, and if they are in doubt she cannot use them to exclude schedule 0.

## 7. What the ratio decides

Put (1) and (2) together. Leaving worldly costs aside, act *i* is better than act 0 exactly when

  (*p*ᵢ / *p*₀) × λᵢ × (Δᵢ / Δ₀) > 1.  (3)

Three things enter: how probable the two schedules were before we consulted the labels, what the labels show, and how the two rewards compare. The overall scale of the rewards does not enter.

**What the Wager does achieve.** If (3) holds, taking up religion *i* is better than not, even if schedule *i* is very improbable and "no schedule at all" is much more probable. That is a real result. High stakes make it reasonable to act on a low probability, and to accept some worldly cost in doing so. What high stakes do not do is tell us which low probability to act on.

**The comparison is with single religions.** Suppose stakes are equal, and set aside the possibility that no schedule holds. If *n* religions share the remaining probability equally, act 0 is better as soon as schedule 0 has probability above 1/(*n* + 1): one in six against five religions, one in 1001 against a thousand. Followers of the wrong religion do no better in this model than those who follow none, so "some religion is probably true" does not help someone who must take up a particular one. Hence, if gods are exclusive, the advice to settle on theism first and choose a religion later does not avoid the comparison. No schedule rewards theism as such.

**Generous gods.** The defender's best course is to make the gods less exclusive. Suppose that, if a religion is true, there is a chance *q* that its god rewards the followers of every religion. Then with five religions the point at which act 0 becomes better rises from 1/6 at *q* = 0 to 3/8 at *q* = 1/2 and 1/2 at *q* = 1. If you are confident that any god there may be looks kindly on faith of whatever kind, the religions support one another and the Wager for faith is in much better shape. That confidence is a view about what is in the envelopes, however, and most of the labels do not express it. A god who rewards sincere belief in the wrong religion might also reward sincere non-belief, and such a god favours neither side.

**Small differences.** Start from equal odds on five religions and schedule 0, with equal stakes, and let the label ratio be 1.01. Taking up any one religion then leads by about 3.3 when the difference between the outcomes is 2000, and the lead grows in proportion to the stakes. More generally, if all acts are level, shifting one part in a million of the probability to one schedule puts its act ahead by 0.002 when the difference is 2000 and by two million when it is 2 × 10¹² (Appendix, Proposition 5). A defender may welcome this: any reason at all to think the ratio above 1 will do. But any reason to think the prior odds unfavourable by a slightly larger factor will do for the other side, by an equally large margin. Large stakes magnify the inputs and do not correct them.

Someone with definite credences about all of this will get a definite verdict, since uncertainty about the label ratio can be averaged. The Wager is then sound advice relative to those credences. Someone whose credences are not definite, because reason decides nothing, will get a verdict that depends on the rule adopted for imprecise credences. If one act is to be preferred to another only when it does better on *every* admissible assignment, there is no preference as long as the admissible ratios fall on both sides of the critical value. Other rules will still choose, and not always against Pascal. With five religions, equal priors, payoffs of 1000 and −1000, and ratios from 0.9 to 1.1, comparing worst cases favours religion, by −673 to −692. I think the cautious rule is the right one for someone who really has no basis for choice, but I do not rest the argument on it. The point is that the Wager, which is supposed to work whatever our evidence, needs either a view about the labels or a contested rule for doing without one.

**Infinite rewards.** Suppose the good outcomes are infinite, in the sense in which adding to or multiplying infinity makes no difference, and the bad ones finite. Then every act whose schedule has positive probability has the same infinite expectation. If *p*₀ and *p*ᵢ are both positive, acts 0 and *i* tie, and neither unequal priors nor the label ratio breaks the tie. The Wager then favours religion over non-belief only if *p*₀ is exactly zero. No finite label ratio can bring that about: by (2), if *p*₀ is positive before we consult the labels it is positive afterwards. To exclude schedule 0 is to give it probability zero from the start, and nothing written on the envelopes can justify that. If instead we add a rule that favours the more probable route to the reward, or replace the infinite utility by one that responds to probability, then with equal rewards the choice is again governed by (3).

## 8. Objections

**"A god who conceals its rewards is ad hoc."** A hypothesis devised to predict silence should pay for it in prior probability. I accept this. It lowers the weight of reticent gods within schedule 0, and may lower *p*₀ itself. Two things limit the damage. The argument from carriers does not depend on reticent gods at all. And the comparison is with each religion singly, whose schedules also have content beyond the bare existence of a god: that this practice and no other earns the reward. I do not say that schedule 0 is as probable as any of these. I say that whoever thinks it less probable is relying on a judgement about what a god would value, which is a matter for argument and not for wagering.

**"Traditions carry evidence beyond their promises."** They offer miracles, prophecies, religious experience and moral fruit. If such evidence is good, it raises some *p*ᵢ, (3) may be satisfied, and I have no quarrel with the conclusion. Jordan (2006) and others have defended strategies that use evidence to narrow the field and prudence to choose within it. <!-- CHECK Jordan 2006; Saka (n.d.) describes the run-off strategy --> Nothing here counts against such a strategy in general. But its first stage has to deal with schedule 0, and if it does so on the ground that no tradition teaches it, that ground has the limited strength described above.

**"Nobody can say how likely a god is to announce its terms."** I agree. Strevens (2009), interpreting the slogan that absence of evidence is not evidence of absence, suggests that such absence is typically not *objective* evidence, because the probability of not finding something that is there depends on background assumptions about which people differ. The silence of the traditions fits that description. This does not make the reply from tradition illegitimate. Most arguments have contested premises, and mine has two, that *b* and *s* are not small. But the Wager was offered as an argument that does without premises of this kind. If it needs one, it belongs with the other arguments for religion, to be weighed as they are.

**"Concocted gods can be excluded on structural grounds."** Perhaps the Wager's own form rules out hypotheses of certain kinds, as Pasternack (2012) proposes. <!-- CHECK his constraints against schedule 0 --> Schedule 0, however, has the same form as the religious schedules. It links an act to a reward by the will of a god. A filter that rejects it for its form will reject them too, and a filter that rejects it for lack of adherents is the reply from tradition again.

**"This is only the many-gods objection."** It is addressed to a reply to that objection. It accepts that the possibilities may be weighted, and asks what the existence of religious traditions contributes to the weights.

## 9. Beyond Pascal

In Pascal's mugging (Bostrom 2009), a stranger offers an astronomical reward for your wallet. Hiller and Hasan (2025) answer by pointing to equally remote possibilities on the other side that had not been brought to our attention. They add, in a footnote, that the request is itself evidence against the claim, since someone with such powers would hardly need your wallet; and they remark that if refusing would bring you bliss, you would be unlikely to hear of it from a mugger. The last two remarks are, in my terms, judgements about voice and silence, and their case shows the two at work outside religion. The framework here says what they have in common. In each, we ask how the possibilities that have been put to us came to be put to us.

That question seems to me worth asking of any argument that rests on small probabilities of vast outcomes. Such outcomes come to our notice because someone had a reason to describe them. If the reasons for describing an outcome are connected with what it would lead us to do, then the list of described outcomes is a biased sample of the possible ones, and comparing the stakes on the list will not correct the bias.

## 10. Conclusion

The existence of religious traditions that promise reward for faith, and the absence of any that promise reward for doing without it, is evidence for the Wager's side. How strong it is depends on how readily such promises arise and last when false, and on whether the opposite promise would have reached us if true. Because promises that reward belonging create their own carriers and promises that reward staying away do not, there is reason to think the evidence weaker than it looks.

I have not shown that it is worthless, or that wagering is irrational. Whoever has good reason to accept (3) has good reason to wager. I have assumed exclusive gods except where noted, treated relative stakes only in outline, and relied on a selection effect whose size would have to be settled by historical work. What I hope to have shown is where the disagreement lies. The Wager asks us to look at the size of the prize. We should also ask who wrote on the envelopes, and which envelopes nobody would have troubled to write on.

## Appendix: statements and proofs

**Setting.** *A* = {0, 1, …, *n*} is the set of acts. A schedule is a function *s* from *A* to the real numbers together with ±∞. A prior *p* is a probability on a finite set 𝒮 of schedules. A permutation *g* of *A* acts on schedules by (*g*·*s*)(*a*) = *s*(*g*⁻¹(*a*)), and on priors by (*g*·*p*)(*g*·*s*) = *p*(*s*). Let *G* be a group of permutations. A prior is *G-neutral* if *g*·*p* = *p* for every *g* in *G*. *G* is *transitive* if for all *a*, *b* some *g* in *G* has *g*(*a*) = *b*.

A *choice rule* assigns to each prior *p* a set *C*(*p*) of permissible acts. It *ignores names* if *C*(*g*·*p*) = *g*(*C*(*p*)) for every permutation *g*. Maximising expected utility where it is defined, maximin, minimax regret and state-by-state comparison all ignore names.

**Theorem 1.** *If p is G-neutral, G is transitive and C ignores names, then C(p) contains either every act or none.*

*Proof.* For *g* in *G*, *C*(*p*) = *C*(*g*·*p*) = *g*(*C*(*p*)). If *a* is in *C*(*p*), so is *g*(*a*) for every *g* in *G*, and by transitivity that is every act. ∎

The same proof applies when *p* is replaced by a set of priors that *G* carries onto itself.

**Proposition 2.** *Let K be a set of priors, with finite payoffs, that every g in G carries onto itself. If b = g(a), then a and b have the same infimum and the same supremum of expected utility over K.*

*Proof.* The expected utility of *g*(*a*) under *g*·*p* equals that of *a* under *p*, and *p* ↦ *g*·*p* maps *K* onto itself. ∎

**Proposition 3.** *A record v states, for each act, whether there is a label promising reward for it; let g·v be the record in which g(a) has a label exactly when a has one in v. Let w be the record in which every act but 0 has a label, and suppose P(w | 0) > 0. If P(g·v | g(k)) = P(v | k) for all v, k and all g fixing 0, then P(w | i)/P(w | 0) is the same for all i ≥ 1.*

*Proof.* Given *i*, *j* ≥ 1, choose *g* fixing 0 with *g*(*i*) = *j*. Then *g*·*w* = *w*, so P(*w* | *j*) = P(*g*·*w* | *g*(*i*)) = P(*w* | *i*). ∎

**Proposition 4.** *Let s = P(no label for non-belief | religious labels, 0) > 0. Then S ≤ 1/s. If the labels of the religions other than i have the same positive probability under i and under 0, and b = P(label i | the other religious labels, 0) > 0, then V ≤ 1/b, and so λᵢ ≤ 1/(bs).*

*Proof.* The numerator of *S* is a probability, so at most 1. By the chain rule *V* is the product of P(others | *i*)/P(others | 0), which is 1 by assumption, and P(label *i* | others, *i*)/*b*, which is at most 1/*b*. ∎

If schedule 0 is divided into kinds, *s* is the average of the kinds' probabilities of silence, weighted by their probabilities given schedule 0 and the religious labels. In Section 6.2 the weights are 1/2 and 1/2 and the probabilities 9/10 and 0, so *s* = 9/20.

**Proposition 5.** *Let all acts have equal, finite expected utility under p, and let a\* be the unique best act under schedule s\*. For every ε in (0, 1], a\* is the unique best act under the mixture of p and s\* with weights 1 − ε and ε, and leads act b by ε(s\*(a\*) − s\*(b)).*

*Proof.* Expected utility is linear in the prior, and the first component contributes nothing to differences between acts. ∎

**Critical values in Section 7.** With equal stakes, let schedule 0 have probability ε and let the religions share the rest equally. By (1), act 0 is better if and only if ε > (1 − ε)/*n*, that is, ε > 1/(*n* + 1). If a true religion rewards the followers of every religion with chance *q*, act *i* is rewarded with probability (1 − ε)(1 + *q*(*n* − 1))/*n*, and act 0 is better if and only if ε/(1 − ε) > (1 + *q*(*n* − 1))/*n*.

All numerical values in the text were computed in exact arithmetic by a short script, available with the paper. <!-- add public link; keep it anonymous during review -->

## Declaration on the use of AI

<!-- AUTHOR: must be true, and in your own words, before submission. The bracketed sentence is NOT yet true. -->
A large language model (Claude Opus 5.6, Anthropic) was used extensively in preparing this paper. It searched and summarised the literature, proposed the analysis of labels in Sections 5–7, drafted the proofs and the checking script, drafted the text, and produced a critical report on an earlier draft. [TO BE CONFIRMED: The author supplied the envelope example and the original argument, chose the thesis, checked the proofs and the sources, revised the text, and takes full responsibility for the content.]

## References

<!-- CHECK every entry against the published version -->

- Bartha, Paul. 2007. "Taking Stock of Infinite Value: Pascal's Wager and Relative Utilities." *Synthese* 154 (1): 5–52.
- Bostrom, Nick. 2009. "Pascal's Mugging." *Analysis* 69 (3): 443–445.
- Chen, Eddy Keming, and Daniel Rubio. 2020. "Surreal Decisions." *Philosophy and Phenomenological Research* 100 (1): 54–74.
- Hájek, Alan. 2003. "Waging War on Pascal's Wager." *Philosophical Review* 112 (1): 27–56.
- Hájek, Alan. 2022. "Pascal's Wager." In *The Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/pascal-wager/
- Hiller, Avram, and Ali Hasan. 2025. "How to Save Pascal (and Ourselves) From the Mugger." *Dialogue* 64 (2): 359–375. First published online 2023. https://doi.org/10.1017/S0012217323000392
- Jackson, Elizabeth. 2024. "An Epistemic Version of Pascal's Wager." *Journal of the American Philosophical Association* 10 (3): 427–443.
- Jordan, Jeff. 2006. *Pascal's Wager: Pragmatic Arguments and Belief in God*. Oxford: Clarendon Press.
- Martin, Michael. 1983. "Pascal's Wager as an Argument for Not Believing in God." *Religious Studies* 19 (1): 57–64.
- Mougin, Gregory, and Elliott Sober. 1994. "Betting Against Pascal's Wager." *Noûs* 28 (3): 382–395.
- Murray, Michael J. 1993. "Coercion and the Hiddenness of God." *American Philosophical Quarterly* 30 (1): 27–38. <!-- CHECK pages: one source gives 27-35 -->
- Neiva, André. 2026. "Pascal's Wager as a Decision Under Ignorance." *Erkenntnis* 91 (3): 1007–1031.
- Oppy, Graham. 2006. *Arguing about Gods*. Cambridge: Cambridge University Press.
- Pascal, Blaise. 1958. *Pascal's Pensées*. Translated by W. F. Trotter, with an introduction by T. S. Eliot. New York: E. P. Dutton. Project Gutenberg ebook 18269. (First published 1670.)
- Pasternack, Lawrence. 2012. "The Many Gods Objection to Pascal's Wager: A Decision Theoretic Response." *Philo* 15 (2): 158–178.
- Saka, Paul. 2001. "Pascal's Wager and the Many Gods Objection." *Religious Studies* 37 (3): 321–341.
- Saka, Paul. n.d. "Pascal's Wager about God." In *Internet Encyclopedia of Philosophy*. https://iep.utm.edu/pasc-wag/
- Schlesinger, George. 1994. "A Central Theistic Argument." In *Gambling on God: Essays on Pascal's Wager*, edited by Jeff Jordan, 83–99. Lanham, MD: Rowman & Littlefield.
- Sober, Elliott. 2009. "Absence of Evidence and Evidence of Absence: Evidential Transitivity in Connection with Fossils, Fishing, Fine-Tuning, and Firing Squads." *Philosophical Studies* 143 (1): 63–90.
- Strevens, Michael. 2009. "Objective Evidence and Absence: Comment on Sober." *Philosophical Studies* 143 (1): 91–100.
- Wang, Xiaoyang. 2026. "Pascal's Wager and the Myth of the Neutral Calculator." *International Journal for Philosophy of Religion* 99: 14.
- Wenmackers, Sylvia. 2018. "Do Infinitesimal Probabilities Neutralize the Infinite Utility in Pascal's Wager?" In *Pascal's Wager*, edited by Paul Bartha and Lawrence Pasternack, 293–314. Cambridge: Cambridge University Press.
