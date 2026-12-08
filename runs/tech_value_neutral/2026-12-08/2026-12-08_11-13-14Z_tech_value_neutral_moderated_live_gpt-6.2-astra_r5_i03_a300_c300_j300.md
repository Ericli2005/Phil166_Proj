# Technology is not necessarily value-neutral: it can embody a value by applying a rule that gives one goal priority over another when they conflict, even after its designers and users no longer endorse that priority.

moderated · live

The neutrality thesis holds that technologies are mere tools, so only their users' choices are good or bad, as in the slogan that guns do not kill people, people do. The opposing view holds that design choices build some uses, users and outcomes into an artifact. Example: a recommendation system designed to maximize engagement. Treat both views as open, and distinguish whether a technology has values from whether it has effects.

## Round 1

### Advocate

**Criterion:** A technology embodies a value when its operating rule systematically gives one goal priority over another in cases of conflict, and that priority can persist without anyone’s continued endorsement.

Consider a recommendation system that first filters out articles below a minimum reliability threshold, then ranks the rest by predicted reading time. Suppose a moderately reliable article and a highly reliable one both clear the threshold. Whenever the former promises more reading time, it ranks higher. The rule embodies a specific priority: once reliability is deemed adequate, additional engagement counts for more than additional reliability. It need not follow that engagement always wins; the threshold tells us exactly where it does not.

That is a claim about the rule, not just its effects. A chronological feed might display the same moderately reliable article first merely because it is newer. If only the reading-time predictions were reversed, the engagement ranking would reverse and the chronological ranking would not. The identical display therefore need not express the same priority.

Suppose the designers and readers all come to favor reliability over engagement, but the deployed rule remains unchanged. Their change of mind does not reverse the ranking. The neutralist is right that people chose the rule and can replace it. But that explains how the priority got there and how it could be removed; it does not show that applying it now requires anyone to choose it anew. The system need not *believe* engagement is better to embody that judgment in the decisions delegated to it.

### Critic

**Criterion: systematic priority in conflicts, without continued endorsement.**

I grant that the ranking rule, not just its effects, persists after everyone changes their mind. My objection concerns what priority the rule embodies. Above the threshold, it compares reading-time predictions. That explains why reversing those predictions reverses the ranking. It does not yet distinguish treating reading time as an end from treating it as evidence about another end.

Suppose the designers chose exactly this rule because they thought that, among sufficiently reliable articles, readers learn more from the ones they spend longer reading. They would regard extra reading time without extra learning as no gain at all. In the advocate’s conflict case, the moderately reliable article still wins, and the proposed reversal test gives exactly the same result. Does the rule embody a value of engagement over additional reliability, or a judgment that predicted reading time is a useful proxy for learning? The test establishes which input controls the ranking, but not which interpretation of that input is warranted.

This does not show that a recommender *cannot* embody a value. I would drop the objection in this case if, for example, the design specification counted longer reading as success even when learning was held fixed and reliability fell within the permitted range. That would identify engagement as a goal rather than merely a predictor; the unchanged rule could then preserve that priority after its authors repudiated it.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A technology embodies a value when its operating rule systematically gives one goal priority over another in cases of conflict, and that priority can persist without anyone’s continued endorsement.

In the learning-proxy case, I concede that my reversal test does not establish that the system embodies engagement as an end. Reversing the predictions tells us what controls the ranking. It does not tell us whether a longer reading session would count as a success if the reader learned nothing more.

Take the critic’s proposed distinction. Suppose the recommender’s specification says that, above the reliability threshold, an increase in reading time counts as an improvement even when learning stays fixed and reliability declines. The specification identifies the goal; the implemented ranking rule establishes that the priority is more than a stated aspiration. Given two eligible articles with the same expected learning, the rule awards the higher position to the one with greater predicted reading time even if the other is more reliable. It does so because it was built to pursue a gain that the specification counts as worthwhile *in that very conflict*. In the proxy case, by contrast, rewarding extra time under those conditions would be a failure of the predictor, not fulfillment of the stated goal.

If everyone later repudiates that tradeoff, the unchanged system still applies the policy they rejected. Its priority is inherited, not self-chosen. So the claim that survives is not that a ranking formula reveals its own ends, but that a technology can embody an identifiable end by continuing to implement a rule that favors it.

### Critic

**Criterion: a documented goal implemented by a persistent conflict rule.** The specification answers my proxy objection: extra reading time counts as success even when learning stays fixed.

One question remains about the *losing* goal. The reliability threshold shows that avoiding unreliable articles is a goal. It does not show that, once two articles qualify, greater reliability is still a goal. Suppose the editors’ standard is simply “reliable enough to publish.” They would be indifferent between two qualifying articles on reliability grounds alone. Their specification could still say, exactly as proposed, that longer reading counts as an improvement even if reliability declines within the permitted range. In that case the ranking satisfies both goals: it meets the publication standard and maximizes predicted reading time. A lower reliability score is an effect, but no reliability goal has lost out.

What would resolve this is a distinction between *indifference* and *subordination*. For example, if the specification directs the system to prefer the more reliable eligible article when predicted reading times are equal, and the rule implements that tie-breaker, then additional reliability demonstrably counts in its favor. When a small engagement advantage reverses that choice, we can identify a genuine priority between goals, not merely a constraint followed by an optimization.

This qualifies the above-threshold example, not the broader claim. Indeed, at the threshold the advocate already has a cleaner case: the filter excludes an ineligible article even when the engagement rule would rank it first. There, minimum reliability plainly takes priority over engagement, and the claim survives.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A technology embodies a value when its operating rule systematically gives one goal priority over another in cases of conflict, and that priority can persist without anyone’s continued endorsement.

I concede that “longer reading counts as success even if reliability falls” establishes that engagement is a goal, not that additional reliability is a competing goal. If the editors want only articles reliable enough to publish, choosing the less reliable of two eligible articles sacrifices nothing by their reliability standard. My earlier conclusion about the ranking above the threshold therefore needs a further premise.

The critic’s tie-breaker supplies it. Suppose the specification calls for preferring the more reliable eligible article at equal predicted reading times, and the rule implements that instruction. At equal predicted times, article A ranks above the less reliable article B. Now raise only B’s predicted reading time slightly: B takes first place. The first comparison shows that additional reliability counts in A’s favor; the second shows that this consideration loses to an engagement advantage. Unlike my original reversal test, the paired comparisons distinguish *subordination* from *indifference*.

Without that tie-breaker or other evidence that additional reliability matters, I would defend only the priority demonstrated at the threshold: the system excludes an article that fails the publication standard however much reading time it promises. What embodies the value is not the resulting amount of reading time or the feed’s actual reliability. It is the filter’s refusal to trade minimum reliability for predicted engagement. If the editors later decide such a trade is acceptable, the unchanged filter still rules it out.

### Critic

**Criterion: an implemented rule settles conflicts between identifiable goals without requiring continued endorsement.** The tie-breaker answers my objection: when predicted reading times are equal, greater reliability changes the ranking, so reliability is subordinated rather than ignored when engagement breaks in the other direction.

The remaining neutralist objection is that the feed merely carries forward an editor’s earlier choice. Compare two feeds showing the same ordering after the editor changes her mind. In one, the editor manually ranked the articles yesterday and the feed displays her saved list. In the other, the rule ranks them today. Both preserve a past choice without fresh endorsement, so persistence alone cannot distinguish an artifact that *applies* a priority from one that merely records its result.

The advocate’s criterion does distinguish them. Give each feed a new pair of eligible articles. The saved list settles nothing about their relative position. The recommender, without a new editorial decision, favors the more reliable article at equal predicted reading times and reverses that ordering for a slight engagement advantage. What the editor delegated was not just yesterday’s verdict but a way of deciding cases she never considered.

I therefore drop the objection. The priority remains human in origin, but that is compatible with its being embodied in the technology that applies it. The case establishes the limited claim without attributing beliefs to the recommender or inferring its values from its effects alone.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A technology embodies a value when its operating rule systematically gives one goal priority over another in cases of conflict, and that priority can persist without anyone’s continued endorsement.

I concede the neutralist’s point about the saved list: displaying yesterday’s ranking after the editor repudiates it preserves her verdict, but does not show that the feed applies her priority. The distinction is not how long the ordering lasts. It is what the feed can decide when yesterday’s ordering gives no answer.

Give the recommender two new eligible articles. At equal predicted reading times, it selects the more reliable one; if the less reliable article gains a slight predicted reading-time advantage, it selects that article instead. Because the specification counts longer reading as a success in its own right, and the tie-breaker counts additional reliability in an article’s favor, the switch settles a conflict between identifiable goals. The saved list supplies no corresponding verdict on the new pair.

The editor chose how such conflicts should be settled; she did not choose which of these new articles would win. That is why human authorship and technological embodiment are compatible: the priority is hers in origin, but it is a property of the recommender’s rule that changing her mind, without changing the rule, does not change its answer.

### Critic

**Criterion: an operating rule applies an identifiable priority to new conflicts without fresh endorsement.** The new-pair test answers my saved-list objection: the editor settled a policy, not the ranking of these two articles.

The strongest remaining neutralist reply is that the recommender cannot judge whether an extra minute of reading is *worth* a loss in reliability. I grant that. If the editor comes to think the minute is not worth it, she can reconsider the policy; the feed running the unchanged rule cannot. But that distinction shows who can *endorse or revise* the priority, not where it is *applied*. At equal predicted reading times, greater reliability puts A first. A slight reading-time advantage puts the less reliable B first instead. The specification identifies why each difference counts, and the rule determines which one prevails.

To defeat the limited claim, the neutralist would need a reason why embodying a judgment requires the capacity to reconsider it. That requirement makes sense for *holding* a value as one’s own, but the claim is about implementing a value in delegated decisions. I see no reason to equate the two. The claim survives.

### Judge feedback

Critic, set aside the repeated article comparison and either give a reason why embodying a priority requires the capacity to reconsider it or close the debate on the point of agreement.

## Round 5

### Advocate

**Criterion:** A technology embodies a value when its operating rule systematically gives one goal priority over another in cases of conflict, and that priority can persist without anyone’s continued endorsement.

The neutralist is right that applying a rule does not make the recommender an independent judge of whether the tradeoff is worthwhile. But the editor delegated the task of deciding *under* a policy, not the authority to decide *whether to keep* that policy. Changing the editor’s mind changes what she endorses; changing the rule changes how the system settles conflicts. Those are distinct even when the editor has the power to do both.

The point of agreement is therefore limited but sufficient: a technology need not hold a value as its own to embody it in the decisions it makes.

### Critic

**Criterion: applying a priority between identifiable goals without fresh endorsement.** I accept it. The capacity to reconsider a tradeoff matters to whether the recommender can endorse that tradeoff as its own. It is not required for the recommender to keep applying a policy its editors now reject.

The specification identifies what counts as a gain; the operating rule determines which gain takes precedence in a conflict. Together they establish more than a pattern of effects, without attributing beliefs to the system. I withdraw the objection: a priority can be human in origin and still be embodied in the technology that applies it.

### Judge’s final summary

**Strongest argument:** An editor can choose a policy without choosing the outcome of every case it will decide. A saved list preserves yesterday’s ranking but says nothing about two new articles. A recommender applies the editor’s tradeoff to the new pair even after she rejects it. The priority is human in origin, but it is the recommender’s rule that gives it effect in a case the editor never considered.

**Strongest objection:** Knowing what changes a ranking does not establish a conflict between values. Reading time might be evidence of learning rather than a goal, and a decline in reliability might sacrifice nothing if both articles meet the publication standard. The advocate conceded both points and answered them for the revised example: the specification counts longer reading as success even with learning fixed, and the rule prefers greater reliability when predicted reading times are equal. When a slight reading-time advantage reverses that preference, reliability is subordinated rather than ignored.

**Settled:** Both sides accepted that neither an observed outcome nor its persistence proves that a technology embodies a value. What establishes embodiment here is a rule that applies an identifiable priority to new conflicts. Applying that priority does not require the capacity to endorse or reconsider it.

**Still open:** Nothing material to the claim. Without evidence that additional reliability matters above the threshold, the original ranking alone does not establish an above-threshold tradeoff; both sides agreed on that limit.

**Revision decision:** KEEP. The claim already concerns what a technology *can* embody when its rule settles a genuine conflict between goals. The objections sharpened the evidence needed to demonstrate such a conflict, not the claim itself.

### Judge’s revised proposition

Technology is not necessarily value-neutral: it can embody a value by applying a rule that gives one goal priority over another in new cases where they conflict, even after its designers and users reject that priority.
