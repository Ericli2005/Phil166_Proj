# An AI system can make a genuine promise, even an insincere one, only in a deployed configuration where its own assessment controls performance and where across its commitments it treats the promisee's standing as a reason distinct from task priority, and whether that suffices depends on the source of binding, because if the understood and accepted act of promising binds then such a configuration is bound, whereas if excluding one's own later change of mind binds then it is bound only if it also settles its other commitments against reconsideration.

moderated · live

Working definition: to promise is to use words to bind yourself to a future action, so that the person you promised gains a claim on you and you wrong them if you break it without excuse. Treat this definition as open to challenge. Distinguish an AI system's statement that it will do something from a promise, and distinguish the system from the company that deploys it. Consider whether promising requires being able to be held responsible, to remember the commitment, or to choose whether to keep it.

## Round 1

### Advocate

**Criterion:** The claim is true if the two stated conditions are what it takes for a broken commitment to wrong the promisee by the system's own doing, with any further requirement depending on which account of binding is correct.

**Opening reason:** A promise gives the promisee a claim on *you*, and each condition secures part of that.

*Control.* If a scheduler or operator decides whether "I'll flag your file Friday" gets done, the system's assessment plays no part in any failure. Its words were a forecast, and any claim lies against the deployer.

*Standing.* If the system treats "I told her I would" as one more task weight, her "never mind" does nothing that a higher-priority job could not do. The power to release marks a promise, so she holds a queue entry and no claim.

Both conditions concern configuration, not present intention, so an insincere promise by a qualifying system still binds.

### Critic

**Your criterion:** control plus release-sensitive standing makes a broken commitment a wrong done by the system itself.

**Objection: you show necessity, not sufficiency.** Each paragraph shows that without the condition the claim lies elsewhere or nowhere. Neither shows that with both there is anyone to wrong her.

Take a delegation assistant with no operator override. Its own check ("file ready? Friday?") decides performance. Entries made by "I'll do X for you" are locked so that only the addressee's "never mind" clears them, across all commitments. The user understands and accepts. Both conditions are met on your tests.

Yet if a bug skips Friday, she has a faulty product, not a wrongdoer. Removing the deployer's control created no one answerable.

**What would resolve this:** show which condition this assistant fails as stated, or say what "assessment" and "treating as a reason" require beyond it, and why that is not a third condition (responsibility) under another name.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** the two conditions are what it takes for a broken commitment to wrong the promisee by the system's own doing, any further requirement depending on the account of binding.

**Your assistant fails both conditions.** I concede my opening tests were too thin: a lock passes them. But "File ready? Friday?" is a trigger, not a weighing of considerations for and against performing. An addressee-only lock is a rule: her standing never enters any weighing, so no emergency can outweigh it.

**So the bug does not test sufficiency.** It is like a promisor's seizure: excuse, no wrong. Take a system that weighs her claim, ranks a convenience above it, and skips Friday. "You put that ahead of your word" now has an addressee.

**Responsibility renamed?** Only as attributability to the system's weighing, which both conditions already contain. Sanction and guilt stay excluded.

**Open:** whether functional weighing counts.

### Critic

**Your criterion now:** control is weighing reasons for and against; standing is her claim entering that weighing as a distinct, outweighable reason.

That answers my lock case; I drop it.

**Objection: the simplest weigher wrongs no one.** Replace the lock with a score. Each promise carries a "promisee term," separate from task priority, zeroed by her "never mind," outvotable by emergencies. On Friday a deployer-set "save compute" term of 0.6 beats her 0.5; the file is skipped. No bug, no override.

Dilemma: if the scorer qualifies, her complaint still points at whoever set 0.6, the system/company distinction that disqualified your scheduler. If it doesn't, "weighing" needs more than comparing distinct defeasible terms, and that is a third condition.

**What would resolve this:** say what makes the 0.6-over-0.5 ranking the system's own, and show the claim's "own assessment" contains it; or defend the verdict that the scorer wrongs her.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** the two conditions are what it takes for a broken commitment to wrong the promisee by the system's own doing, any further requirement depending on the account of binding.

**I take your second horn: the scorer fails control as stated.** The deployer fixed in advance that compute-saving at 0.6 beats her 0.5. That is my scheduler moved inside, deciding by parameter instead of override, so her complaint rightly points at the deployer.

**What makes a ranking the system's own:** it must be an output of the system's assessment of the case, not a fixed input. How much convenience counts against her must respond to what the system registers, such as her reliance and the stakes. This narrows last turn's "weighing" but only reads "own assessment", adding no third condition.

**Repeat with a deployer-set meta-weight?** It fails the same test.

**Open:** training also shapes assessment. Shaping an assessor differs from setting its answer, but I have no sharp line.

### Critic

**Your criterion now:** a ranking is the system's own when it is an output of its assessment of the case, responsive to registered reliance and stakes, not a fixed input.

That consistently excludes the 0.6 scorer; I drop that dilemma.

**Objection: the test cannot separate a formula from a trained system.** Scorer v2: compute term = 0.9 − 0.5 × (reliance the system estimates). It registers low reliance and skips Friday. The ranking is now a responsive output.

If v2 qualifies, her complaint still points at whoever chose 0.9 and 0.5. If it fails as a deployer-set meta-weight, trained parameters are also coefficients fixed before the case, so no deployed system passes and "can promise" has no instances.

Shaping alone cannot disqualify: upbringing shapes humans, yet complaints stop at them.

**What would resolve this:** name what stops pass-through in the human case, show some deployed configuration has it and v2 lacks it, and that "own assessment" already contains it.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** the two conditions are what it takes for a broken commitment to wrong the promisee by the system's own doing, any further requirement depending on the account of binding.

**What stops pass-through in humans:** their weights, though shaped, are within reach of the person's own assessment. "You counted convenience too heavily" can be taken up as a reason and change the rate.

**v2 lacks this.** Nothing it registers counts for or against 0.9 and 0.5, so her complaint passes to their author.

**A deployed configuration can have it:** one whose assessment covers whether the trade-off is right and can revise the rate, the revision controlling performance. Training fixes parameters causally, like neurons; that is not the test.

**Changed:** "own assessment" now requires a responsive standard, not only output. A v3 adjusting coefficients from a closed list fails; the line is one of degree.

### Critic

**Your criterion now:** a ranking is the system's own when its trade-off rate is within reach of its own assessment and revisable by it.

That answers v2; I drop it.

**Objection: revisability collides with the claim's exclusion branch.** System R passes your test. On Tuesday it promises Friday's file. On Thursday its own assessment concludes that it overweights promisees, lowers the rate, and skips Friday. That is the change of mind exclusion must rule out.

- **Open rate:** R owns the ranking but is not bound.
- **Rate closed to reappraisal:** R is bound, but this is the lock you rejected, and like v2 nothing R registers counts against it, so the complaint passes through.

Either way that branch has no instance.

**What would resolve this:** describe a settling that R itself imposes, closed to its reappraisal of convenience yet open to her release and to emergencies, and show why it is R's own and not a deployer rule.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** the two conditions are what it takes for a broken commitment to wrong the promisee by the system's own doing, any further requirement depending on the account of binding.

**Disputed premise:** that "within reach of assessment" means reopened on each occasion. R can revise its rate for future promises without revising its application to promises already made.

**The settling:** in promising, R adopts a scoped exclusion. Convenience and later reappraisals of promisees' weight are not grounds for dropping outstanding commitments. Her release and emergencies fall outside it, since neither is R changing its mind.

**Why it is R's own, not a lock:** reasons bear on it, such as her planning around Friday, and R can assess them. It can also be violated. So your R is bound and breaks its promise: "you reopened what you had settled" has an addressee.

**Concession:** a system that routinely reopens lacks the settling.

**Open:** whether R may revise the exclusion itself.

### Critic

**Your criterion now:** on the exclusion branch, R is bound because in promising it adopts a scoped exclusion that is its own and violable.

Violability answers my dilemma; I drop it.

**Objection: the insincere promise has no settling to violate.** R-insincere has settled all its other commitments. On Tuesday it says "I'll flag your file Friday," intending to skip it if inconvenient. It adopts no exclusion and skips.

- **Bound anyway:** then the understood and accepted utterance binds, not any excluding by R. That is the first branch's source, so the fork collapses.
- **Not bound:** then insincere promises are not genuine on this branch, against the claim, and R escapes by privately declining to settle.

**What would resolve this:** name what extends R's settling of other commitments to one it never settled, without redescribing the accepted act. Alternatively, concede that only sincere promises bind on this branch.

### Judge’s final summary

**Strongest argument:** A promise gives the promisee a claim on the system itself. So performance must turn on the system's own weighing, under a trade-off rate its assessment can revise, and her standing must enter as a distinct, releasable reason. Otherwise complaints pass to the deployer.

**Strongest objection:** An insincere system adopts no exclusion for the promise at hand. If bound anyway, the accepted utterance binds and the fork collapses; if not, insincere promises fail on that branch. Unanswered; the debate ended there.

**Settled:** Locks, fixed weights and deployer-set formulas fail control; training alone does not disqualify; routine reopeners lack settling.

**Still open:** What extends settling of other commitments to a promise never settled.

**Revision decision:** NARROW. Affirm insincere promises only on the accepted-act branch; on the exclusion branch the debate supported binding only where the system adopts the exclusion for that very promise.

### Judge’s revised proposition

An AI system can make a genuine promise only in a deployed configuration where its own assessment controls performance under a trade-off rate that assessment can revise and where it treats the promisee's standing as a releasable reason distinct from task priority, and such a system is bound even when insincere if the understood and accepted act of promising is what binds, whereas if excluding one's own later change of mind is what binds then it is bound only when it adopts that exclusion for the very promise at hand, so its insincere promises are not genuine.
