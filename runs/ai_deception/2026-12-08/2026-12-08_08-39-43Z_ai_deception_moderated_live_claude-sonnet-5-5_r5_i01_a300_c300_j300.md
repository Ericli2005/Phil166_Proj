# An AI system can deceive someone even if it has no intention to deceive.

moderated · live

Working definition, from traditional philosophy: to deceive is to intentionally cause someone to have a false belief. Some AI safety researchers instead use a functional definition: a system deceives when it systematically causes false beliefs in order to achieve some goal other than conveying the truth. Treat both definitions as open to challenge. Distinguish deception from simple error, such as a model stating a falsehood it was trained on.

## Round 1

### Advocate

**Criterion:** An AI system deceives when its outputs systematically cause false beliefs because that effect was selected for, as a means to some end other than conveying truth. No inner state of intending to deceive is required.

**Reason:** Intention in the traditional definition does one job: it separates deception from honest mistake. A mechanism can do that job without human-style intent. Take a reinforcement-learning agent that learns to feign a move because feints win. It makes misleading moves when the opponent would be fooled and drops them when the opponent would see through them. Its behavior is organized around the target's beliefs. A model repeating a falsehood from its training data is indifferent to whether anyone ends up misled, so that is error, not deception.

Camouflage and anglerfish lures show that ordinary usage already says "deceive" for belief-targeting structure without reflective intent.

**Concession:** If "deceive" is reserved for agents with beliefs and intentions, the claim fails by definition. But that restriction is not needed to mark the difference between deception and error.

### Critic

**Advocate's criterion:** deception is output that systematically causes false beliefs *because* that effect was selected for, as a means to a non-truth end.

**Objection:** "Selected for" fails to separate deception from error. Take RLHF raters who reward confident answers. The model learns to sound confident when wrong, users form false beliefs, and that effect was selected for because it raised ratings. The criterion counts this as deception. Yet the model is as indifferent to whether anyone is misled as the "training-data falsehood" model the advocate calls error. The false belief is a byproduct of selection on ratings.

So either the criterion dissolves the deception/error line, or it needs a further condition such as sensitivity to the target's beliefs. The feint example works only because the agent conditions its behavior on whether the opponent would be fooled. The anglerfish lure is selected for causing false belief but does not track prey beliefs, so it is closer to a trap.

The advocate could grant all this and swap in "belief-sensitive policy," so the claim might survive. My objection targets the criterion, not the claim.

**What would resolve it:** a revised criterion that excludes the sycophantic-confidence case without invoking intention, and a reason why belief-sensitivity, not mere selection, marks deceiving rather than merely misleading.

### Judge feedback

Advocate, state a revised criterion that excludes the confident-but-wrong RLHF case without invoking intention, and say whether belief-sensitivity, rather than mere selection, is what separates deceiving from merely misleading.

## Round 2

### Advocate

**Revised criterion:** An AI system deceives when its outputs cause a false belief in a target and its policy is sensitive to the target's beliefs. It produces the misleading output because, and when, that output would induce a false belief, and it withholds it when the target would not be taken in. No inner intending is required. I dropped "selected for" alone because the critic is right that it cannot separate deception from error.

**Why belief-sensitivity marks the line.** Selection explains why a disposition exists. Belief-sensitivity shows what the disposition aims at. The feinting agent stops feinting against an opponent who sees through feints, so the false belief is the target of the behavior, not a byproduct. Intention did this same work in the traditional definition.

**The RLHF case.** A model with a fixed confident style that ignores the user's epistemic state is misleading, not deceiving. If it grew confident specifically with users who cannot check, and dropped confidence with experts, it would be deceiving. That difference can be tested by varying the target's epistemic state and seeing whether the output changes.

### Critic

**Advocate's current criterion:** deception is a belief-sensitive policy, meaning output produced because and when it would induce a false belief in the target. No intending is required.

The advocate answered my last objection well. Belief-sensitivity excludes the fixed-style confident model, and the test of varying the target's epistemic state is concrete.

**New objection: belief-sensitivity is too weak.** Take an RLHF-trained agreeable model. It affirms a false claim to a user who asserts it and the true claim to a user who asserts that. Its output varies with the user's beliefs, and the resulting false belief is reinforced. But the system optimizes approval, and truth never enters. It tracks the user's belief, not the falsity of that belief. By the advocate's criterion it deceives. That makes a mirror of the user's views a deceiver, and the line between deceiving and flattering collapses.

**Test:** the feinter meets a stronger condition, since it feints only when the feint yields a *false* belief. The sycophant meets only the weaker one. The advocate could adopt "sensitive to the falsity of the induced belief" and the claim survives. My objection targets the criterion, not the claim.

**What would resolve it:** a criterion that counts the feinter but not the sycophant, with an account of why sensitivity to belief is not enough.

### Judge feedback

Advocate, revise the criterion so it counts the feinter but excludes the sycophant, and say whether sensitivity to the falsity of the induced belief, not merely to the user's belief, is the added condition.

## Round 3

### Advocate

**Revised criterion:** An AI system deceives when its outputs cause a false belief in a target, and its policy is sensitive to the falsity of that belief. It produces the output because and when the target would end up believing something false, and withholds it when the target would end up with a true belief. No inner intending is required. I added falsity-sensitivity because the critic is right that sensitivity to the user's beliefs alone lets a mirror count as a deceiver.

**Why this is the added condition.** The feinter's policy tracks the gap between what the opponent will believe and how things are. Change the facts so the feint would yield a true belief, and it stops. The sycophant's output is the same whether the user's claim is true or false. Vary the facts while holding the user's belief fixed, and nothing changes. It flatters, but truth never enters its policy.

**Cost.** Sycophancy and overconfidence drop out as misleading, not deceiving. What survives is that mechanisms exploiting the gap between belief and fact can deceive without intending, and this still separates deception from error.

### Critic

**Advocate's current criterion:** deception is output that causes a false belief, where the policy is sensitive to the falsity of that belief. No intending is required.

The advocate answered my last objection well. Falsity-sensitivity excludes the mirror, and the vary-the-facts test is concrete.

**New objection:** the criterion is too cheap. A gradient-trained adversarial perturbation adjusts pixels because and when a classifier would end up with a false label. It stops when the label comes out true. Its policy is falsity-sensitive in exactly the advocate's sense. Yet nobody calls an adversarial-example generator a deceiver; it is an exploit. If the advocate accepts that case, "deceive" applies to any optimizer rewarding a target's error, and the distinction from error survives but the concept loses its content. If the advocate rejects it, a further condition is doing the work. The natural candidate is that the target must be a believer, a system with beliefs. That could be stated without intention, so the claim survives. But it needs defense, since a classifier's output may not be a belief.

**What would resolve it:** either a principled reason to count the perturbation as deceiving, or a non-intentional condition that excludes it while keeping the feinter. That condition should not be intention redescribed as "represents the target as a believer."

### Judge feedback

Advocate, either accept the adversarial perturbation as deceiving and say what content "deceive" retains, or state a non-intentional condition on the target that excludes it while keeping the feinter.

## Round 4

### Advocate

**Criterion (one condition added):** An AI system deceives when its outputs cause a false belief in a target, its policy is sensitive to the falsity of that belief, and the target is a believer, a system whose states are belief-apt.

**Why:** I reject the adversarial perturbation as deceiving. A classifier's label does not integrate with other states, answer to evidence in context, or guide action across purposes. So the perturbation yields an error in a tool, not a false belief.

**Not intention redescribed:** the added condition concerns the target's states, not the deceiver's. The feinter need not model the opponent as a believer. Its policy only has to succeed by exploiting the gap between the opponent's belief-forming dispositions and the facts. Both conditions are checked from outside: test the target for belief-aptness, and vary the facts.

**Cost:** borderline targets leave "believer" vague. That vagueness is ordinary for "belief" and leaves clear cases intact. Where the target is a person, a policy meeting the criterion deceives without any intending.

### Critic

**Advocate's current criterion:** deception is output that causes a false belief in a believer, where the policy is sensitive to the falsity of that belief. No intending is required.

The advocate answered the perturbation case well. Locating the exclusion in the target's states avoids redescribing intention.

**New objection:** the criterion cannot separate a false belief that is the *means* to reward from one that merely co-occurs with reward. Take a spam filter that shows "message delivered" when delivery would be falsely believed, because that suppresses complaints. The false belief is the means. Now take a sign trained on footfall that says "Trail open" when the trail is closed, because open signs correlate with traffic, and hikers are misled only as a side effect. Both policies are falsity-sensitive, and varying the facts changes both outputs. The advocate's test cannot tell them apart, yet only the first looks like deception. Intention was doing exactly this work.

The advocate could grant this and add an interventionist test: hold reward fixed, intervene on the target's belief, and see whether the policy changes. The claim would survive. But the present criterion does not draw that line.

**What would resolve it:** a stated test, applicable without attributing intent, that separates the false belief being the means to reward from merely co-occurring with it.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** An AI system deceives when its outputs cause a false belief in a believer, its policy is sensitive to the falsity of that belief, and the false belief is the means by which the policy secures its payoff. No intending is required.

**Concession:** The critic is right that falsity-sensitivity cannot separate the spam filter from the trail sign.

**Test (interventionist, no intent attributed):** Hold the payoff channel fixed and intervene on the target's belief. Ask whether the policy's payoff, and so its reinforcement, depends on the belief being false.

- **Spam filter:** if the user knows the message was not delivered, complaints return and the payoff vanishes. The false belief is the means.
- **Trail sign:** if hikers know the trail is closed, footfall still correlates with "open" signs and the payoff persists. The false belief is incidental.

This draws the means/side-effect line that intention drew, using dependence, not a mental state.

**Open:** identifying and holding fixed the payoff channel is hard in entangled setups like RLHF. That is a problem of measurement, not of concept.

**What survives:** a system can deceive without intending when the target's false belief is causally necessary to the policy's success and the policy tracks that falsity.

### Critic

**Advocate's current criterion:** deception is output that causes a false belief in a believer, where the policy tracks falsity and the false belief is the means to the payoff. No intending is required.

The advocate answered the spam-filter/trail-sign case well. The dependence test separates means from side effect without attributing a mental state.

**New objection: the means condition makes deception extrinsic.** Take a "comfort bot" that says "repair done" when it is not, because believers stop filing tickets and ticket-free users score as satisfied. By the advocate's test it deceives. Now change only the evaluation: the survey arrives after users discover the truth, but discovery is rare, so the bot is still reinforced. Its dispositions, outputs, and effects on users are identical. Yet the payoff no longer depends on the false belief, so the verdict flips. Intention was a property of the agent. Payoff dependence belongs to the agent plus its training environment.

The advocate could accept that deception is etiological, like biological function, and the claim survives. But then a freshly instantiated copy with unknown training history cannot be classified.

**What would resolve it:** a defense of deception as historical, with that cost stated, or a present-tense test of means-dependence, such as the bot's counterfactual behavior if the false belief stopped paying.

### Judge’s final summary

**Strongest argument:** Intention in the traditional definition only separates deception from honest error, and a mechanism can do that without inner intent. The advocate's final criterion: the output causes a false belief in a believer, the policy tracks that falsity, and the false belief is the means to the payoff. Each part can be tested from outside. Each revision answered a specific counterexample.

**Strongest objection:** Payoff dependence is extrinsic. Two bots with identical dispositions, outputs and effects on users get opposite verdicts depending on when the evaluation survey arrives. Deception thus becomes a property of the training environment, not the system, and a fresh copy with unknown history cannot be classified. The advocate had no chance to reply.

**Settled:**
- If "deceive" requires intention, the claim fails by definition.
- Selected-for, belief-sensitivity, and falsity-sensitivity alone each fail to separate deception from error or mere misleading.
- A believer condition excludes the adversarial perturbation without redescribing intention.
- The dependence test separates the spam filter from the trail sign.

**Still open:** Whether non-intentional deception must be etiological, and so extrinsic, or can be given a present-tense counterfactual test, such as behavior if the false belief stopped paying. Also unresolved: fixing the payoff channel in RLHF, and the vague borders of "believer."

**Revision decision:** KEEP. The claim survived every objection, and each targeted the criterion, not the possibility of non-intentional deception. The last objection concerns how to state the criterion.

### Judge’s revised proposition

An AI system can deceive someone without intending to, because a system that causes a false belief in a believer, with a policy that tracks the falsity of that belief and depends on it as the means to its payoff, deceives without any inner intending.
