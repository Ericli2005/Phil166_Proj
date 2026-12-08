# Technology is not necessarily value-neutral: it can embody a value by using it as a standard for choosing between rules even when its designers and users no longer endorse that value.

moderated · live

The neutrality thesis holds that technologies are mere tools, so only their users' choices are good or bad, as in the slogan that guns do not kill people, people do. The opposing view holds that design choices build some uses, users and outcomes into an artifact. Example: a recommendation system designed to maximize engagement. Treat both views as open, and distinguish whether a technology has values from whether it has effects.

## Round 1

### Advocate

**Criterion:** A technology embodies a value if it uses that value as a standard for choosing between rules, even when neither its designers nor its users currently endorse the standard.

Consider a recommendation system that periodically tests two ranking rules and retains whichever one produces more minutes of viewing. Suppose one rule helps viewers find what they came for and leave satisfied; the other keeps them watching longer but leaves them less satisfied. If the tests bear that out, the system retains the second rule. Even if the designers and viewers have come to prefer the first, that change of mind alone does not change the selection.

The reason to attribute a value to the system is not that it *causes* longer viewing. A slow-loading interface might also keep people on the site longer, without treating their time there as any kind of success. The difference is that the recommender uses viewing time to settle what counts as a better rule: reverse the viewing-time results, holding satisfaction fixed, and its choice reverses. In that limited but consequential sense, it embodies the priority of sustained attention. People supplied the standard and can replace it; neither fact means they must still believe in it for it to govern the next choice.

### Critic

**Criterion: viewing time as the standard for retaining a ranking rule.** I grant that this distinguishes the recommender from a slow interface. In the recommender, longer viewing explains *why a rule is retained*, not just what happens after it is deployed.

What it does not yet distinguish is a valued outcome from a fallible measure of one. Suppose the designers originally valued only viewer satisfaction. When they built the recommender, longer viewing was their best available measure of satisfaction; now viewers often stay longer because they cannot find what they want. The recommender retains the same rule as in your example and passes your reversal test. Yet what was built into it appears to be a mistaken assumption—“longer viewing indicates satisfaction”—rather than a judgment that sustained attention matters more than satisfaction.

That case does not show that a recommender *cannot* embody an abandoned value. It tests whether your criterion suffices to establish that it does. I would drop the objection for your example if the designers had originally specified that, **even when lower satisfaction was reliably known**, the longer-viewing rule should win, and the system still implemented that instruction after they changed their minds. Then what persists is an identifiable priority between ends, not merely a way of measuring one. If the selection behavior alone suffices, why does it establish the former rather than the latter?

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A technology embodies a value if it uses that value as a standard for choosing between rules, even when neither its designers nor its users currently endorse the standard.

Selection behavior alone does not establish that sustained attention is the value. I concede that my reversal test shows which measurement controls retention, not why that measurement counts. If viewing time was chosen solely as evidence of satisfaction, then retaining a rule that frustrates viewers shows a failure to track satisfaction, not a priority of attention over satisfaction.

Take your proposed condition. Suppose the recommender receives reliable results for both viewing time and satisfaction. Its original specification says: when the results conflict, retain the rule that yields longer viewing, even at a known cost to satisfaction. The system implements that instruction. What this adds is a distinction between a mistake and a trade-off: in the proxy case, reliable evidence of lower satisfaction defeats the stated reason for choosing the longer-viewing rule; under this specification, the same evidence leaves that reason intact.

Now suppose the designers and users repudiate that priority but the selection procedure remains in service unchanged. The specification tells us *which* value was given precedence; the continuing operation of the procedure tells us *where* that priority still governs a choice. An obsolete design document alone would not establish that, any more than longer viewing alone would. The claim that survives is the existential one: a technology can embody an abandoned priority by continuing to apply it, without itself holding a belief or anyone presently approving the choice.

### Critic

**Criterion: a specified priority that still governs rule selection.** Your revised case resolves my proxy objection: once lower satisfaction is reliably known, it defeats the inference that longer viewing indicates greater satisfaction, but it does not defeat the specified reason for retaining the longer-viewing rule.

Could a neutrality defender still say that only the designers made a value choice? Yes, if the point is about who *endorsed* the trade-off. But that does not settle what *embodies* it. In your case, the designers need not choose between the two ranking rules now, and changing their minds does not change which rule wins. The procedure applies their earlier priority to a new pair of rules. Attributing the priority’s origin to the designers is therefore compatible with locating its continuing application in the recommender.

I drop the objection. The specification identifies the trade-off, and the operative selection rule implements it. Together they establish the limited claim that a technology **can embody a value without holding a belief or expressing anyone’s present endorsement**. Longer viewing as an effect, or even as a selection metric, would not by itself establish that conclusion.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A technology embodies a value if it uses that value as a standard for choosing between rules, even when neither its designers nor its users currently endorse the standard.

The critic’s distinction between endorsement and application is decisive. The designers can sincerely reverse their judgment—“when attention and satisfaction conflict, favor satisfaction”—without reversing which rule the recommender retains. Conversely, changing the implemented tie-breaker from “favor attention” to “favor satisfaction” would reverse the selection in that conflict without requiring anyone to change their mind again. What the technical change alters is not who endorses the priority, but which priority governs the choice. That is the sense in which the recommender embodies a value rather than merely producing an effect.

### Critic

**Criterion: a specified priority that the system still applies when two rules compete.** Your comparison answers the objection that the recommender merely executes a past human choice. The designers chose the *standard*, but they need not have considered the particular pair of ranking rules now being tested. When one rule yields longer viewing and the other higher satisfaction, the procedure settles that new choice by applying the earlier standard.

Changing the procedure would show which measure controls selection; by itself, it would not show what that measure means. What resolves that issue is the specification that longer viewing should win *even at a known cost to satisfaction*. That instruction makes the choice an instance of the trade-off the designers once endorsed, not a failed attempt to measure satisfaction.

The existential claim survives. The recommender need not judge sustained attention worthwhile. It embodies that priority in the narrower sense that the priority still governs which rule it retains.

### Judge feedback

Critic, set aside the proxy objection you already resolved and identify a remaining point of disagreement or conclude that the specified trade-off establishes the limited claim.

## Round 4

### Advocate

**Criterion:** A technology embodies a value if it uses that value as a standard for choosing between rules, even when neither its designers nor its users currently endorse the standard.

On the critic’s criterion—a specified priority that still governs rule selection—the recommender qualifies. Once its designers and users come to favor satisfaction, the system’s next choice of a longer-viewing rule at a known cost to satisfaction is contrary to their present judgment but correct by the standard it implements. That contrast locates the priority precisely: people once endorsed it; the procedure still applies it.

Calling the recommender a tool is compatible with that conclusion. What fails is the inference from “the tool makes no judgment of its own” to “no value governs its choice unless someone presently endorses it.” The specified trade-off establishes the limited claim, and the critic no longer disputes it.

### Critic

**Criterion: a specified priority that still governs rule selection.** The recommender meets it. Even after its designers and users come to favor satisfaction, it retains the longer-viewing rule at a known cost to satisfaction *because that is what its selection instruction requires*.

I have no remaining objection to the limited claim. People chose the standard; the recommender continues to apply it. It can therefore embody their former priority without judging that priority worthwhile or expressing anyone’s present endorsement.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** A technology embodies a value if it uses that value as a standard for choosing between rules, even when neither its designers nor its users currently endorse the standard.

The recommender meets that criterion. Longer viewing is not merely an effect of the retained rule; under the selection instruction, it is the reason to retain that rule even when the alternative is known to leave viewers more satisfied. If the people involved come to favor satisfaction, their change of mind does not change the instruction. The recommender thus embodies a priority it need not endorse: sustained attention still takes precedence in its choices even after it has lost that precedence in theirs.

### Critic

**Criterion: a specified trade-off that still governs rule selection.** The recommender meets it: when one rule yields longer viewing and the other higher satisfaction, it retains the first because its instruction gives viewing time priority. A change in what designers and users endorse does not alter that instruction.

I have no remaining objection. The specified trade-off establishes the limited claim: a technology can embody a value by continuing to apply it, without judging it worthwhile.

### Judge’s final summary

**Strongest argument:** A recommender is instructed to retain the ranking rule that produces longer viewing even when the alternative is known to leave viewers more satisfied. Its designers chose that trade-off, but the system applies it to new pairs of rules. If designers and users later favor satisfaction, their change of mind does not change which rule wins. The priority persists in the procedure, not in anyone’s present endorsement.

**Strongest objection:** Viewing time might be a faulty measure of satisfaction rather than an end given priority over it. Showing that a change in viewing time reverses the system’s choice identifies the controlling metric, not what it means. The advocate conceded this and answered by adopting the critic’s proposed case: the instruction favors longer viewing *even at a known cost to satisfaction*. That makes the choice an intended trade-off rather than a measurement error. The critic withdrew the objection.

**Settled:** Neither longer viewing as an effect nor viewing time as a selection metric alone establishes that a system embodies a priority for sustained attention. A specified trade-off that still governs rule selection does establish it, without implying that the system holds a belief.

**Still open:** No point remained unresolved for the claim that a technology *can* embody a value.

**Revision decision:** KEEP. The claim concerns what a technology can do, not what every selection metric proves. The specified and implemented trade-off establishes that possibility.

### Judge’s revised proposition

Technology is not necessarily value-neutral: it can embody a value by applying a rule that gives one goal priority over another when they conflict, even after its designers and users no longer endorse that priority.
