# A technology can itself embody values, beyond the values of the people who design and use it.

moderated · live

The neutrality thesis holds that technologies are mere tools, so only their users' choices are good or bad, as in the slogan that guns do not kill people, people do. The opposing view holds that design choices build some uses, users and outcomes into an artifact. Example: a recommendation system designed to maximize engagement. Treat both views as open, and distinguish whether a technology has values from whether it has effects.

## Round 1

### Advocate

**Criterion:** A technology embodies a value when its organization implements a standing rule that gives one consideration priority over a competing one, and that priority can be identified independently of anyone’s current preferences or any particular outcome.

Consider a recommendation system that ranks eligible articles by predicted reading time. A reader wants a concise answer. Two articles give the same answer, but one puts it in the first sentence and the other on the last page. If the system predicts a longer reading time for the second, it ranks that article first. The point isn't that the reader necessarily spends longer reading; she might close the app. Nor would observing that people spend longer on the app establish that it embodies this priority. The evidence is in *what decides the ranking*: reverse the two predictions, holding everything else fixed, and the ranking reverses.

A defender of neutrality can rightly say that people chose the rule and can replace it. But that identifies the source of the priority, not its only bearer. Suppose the designers come to favor saving readers time. Their change of mind does not change which article ranks first; they must change the system for their new priority to govern its selections. In that precise sense, the technology embodies a value beyond the values of its designers and users: it need not hold a belief, or invent a value of its own, to make sustained attention count in a decision even when nobody involved now thinks it should.

### Critic

**Criterion: a standing rule that gives one consideration priority over another.** I grant that changing the designers’ minds does not change the ranking. That establishes that the rule resides in the system, not just in someone’s present intentions. The question is whether your reversal test identifies a *value* rather than just a sorting key.

Suppose the same recommender breaks ties in predicted reading time by putting the smaller of two randomly assigned article IDs first. A reader wants the more concise article, but it has the larger ID. Swap the IDs and the ranking reverses. By your test, smaller ID now takes priority over concision just as longer predicted reading time did. Yet the system needs only a reproducible order for ties; putting the larger ID first would serve that purpose equally well. There is a case that the tie-breaker embodies a concern for reproducibility, but not that it embodies a concern for smaller numbers. The reversal test picks out the numbers, not reproducibility.

I’d drop the objection if you distinguished a feature that *decides a selection* from one that *counts as a reason the selection is better by the system’s operative standard*. For example, does the predicted advantage in reading time count as an improvement in the system’s objective, while an advantage in ID merely settles a choice between articles the objective rates equally? That would explain why the engagement example succeeds without treating every sorting convention as a value.

### Judge feedback

PASS

## Round 2

### Advocate

**Reriterion (revised):** A technology embodies a value when its organization implements a standing standard of better and worse that gives one consideration priority over a competing one, independently of anyone’s current preferences or any particular outcome.

I’ve narrowed “standing rule” to “standing standard of better and worse” because your tie-breaker shows that deciding a selection is not enough. Swapping the IDs can change which article gets the top slot without making that assignment any better by the recommender’s objective. My reversal test established causal influence, not value.

The distinction turns on what counts as a successful ranking. In the system specified to maximize predicted reading time, putting the shorter-predicted article first when the predictions differ sacrifices something the system is organized to achieve. When the predictions are equal, putting the larger ID first sacrifices no predicted reading time. It violates the tie-breaking convention, but consistently using the opposite convention would serve reproducibility just as well. By contrast, consistently preferring shorter predicted reading time would defeat, not merely reimplement, the engagement objective.

This is a claim about the role of a feature in the system, not about what its designers privately admire. If all we knew were the output order, we couldn’t tell which feature played which role. What warrants the attribution here is that predicted reading time supplies the measure the ranking is constructed to improve; the ID rule operates only where that measure registers no improvement either way. The recommender thus embodies an instrumental value: when sustained attention conflicts with giving the reader a quick answer, sustained attention counts in favor of a ranking. That remains true even if the reader leaves immediately and the designers regret their choice.

### Critic

**Criterion: a standing standard of better and worse.** Your revision answers the tie-breaker objection: reversing the ID convention preserves the stated objective, whereas reversing the reading-time order defeats it.

What I still question is how we identify that objective as the system’s own operative standard. Suppose this recommender consists of one instruction: sort by predicted reading time, descending, then by ID, ascending. Put the shorter-predicted article first and the instruction is violated. Put the larger ID first in a tie and the instruction is *also* violated. The first key has precedence, but precedence alone doesn’t explain why one key measures success while the other merely settles ties. “Specified to maximize engagement” tells us what the designers wanted the instruction to accomplish. Their later regret doesn’t establish that the distinction between objective and convention is now embodied in the artifact rather than supplied by its design history.

I’d drop the objection if, for example, the recommender used predicted reading time to evaluate competing ranking rules: it would retain a change that improved that score, but register no improvement from reversing the ID convention. Then the metric would do something in the technology that the convention does not: it would govern *which rule gets used*, not merely which article comes first. That would support the claim that a technology **can** embody a value. Do you think the bare sorter already does so? If so, what makes its design purpose evidence of an embodied standard rather than just evidence of its maker’s purpose?

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A technology embodies a value when its organization implements a standing standard of better and worse that gives one consideration priority over a competing one, independently of anyone’s current preferences or any particular outcome.

No—not on the evidence the bare sorter provides. Its instruction establishes which key takes precedence, but not that one key measures success while the other is merely a convention. Design purpose explains why the maker chose that instruction. My earlier answer treated that explanation as sufficient evidence that the sorter itself makes the distinction; it isn’t.

Your rule-evaluating recommender supplies the missing evidence. Suppose it scores candidate rankings by predicted reading time in the top slot and replaces its current ranking rule only for a higher score. In a tie, reversing the ID convention changes which article appears first, but the evaluator registers no improvement. Now suppose a candidate rule puts a concise answer first in place of an article predicted to occupy the reader longer. The evaluator registers a loss and rejects the change. The contrast matters because we can identify what counts as an improvement by inspecting how the system revises its own rule, without consulting the maker’s account of what the system was meant to do.

That is the sense in which the standard is the technology’s own: not that the recommender invented it or believes in it, but that the recommender *uses* it to distinguish a better rule from a worse one. The claim that a technology **can** embody a value therefore survives, without the stronger inference that every fixed sorting instruction reveals one.

### Critic

**Criterion: an implemented standard of better and worse.** Your evaluator answers my objection: predicted reading time governs whether the recommender adopts a new ranking rule, while article ID settles a tie without registering an improvement.

One limit concerns *which* value the example establishes. Suppose the concise article takes one minute to read but is predicted to take ten; the longer article takes eight minutes but is predicted to take five. The evaluator favors the rule that puts the concise article first. That verdict is consistent with your distinction between a value and its effects. But it also shows why “a higher predicted reading time counts in favor” is better supported than “sustained attention counts in favor.” The evaluator compares estimates of duration; it need not distinguish attentive reading from time spent puzzling over a confusing sentence.

I’d drop this objection if the attribution stays at the level your test identifies: **the recommender embodies an instrumental preference for higher predicted reading time**, not necessarily for attentive reading. On that reading, the claim survives. The designers supplied the standard, but the evaluator now applies it—even when both the designers and the reader would prefer a different rule.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A technology embodies a value when its organization implements a standing standard of better and worse that gives one consideration priority over a competing one, independently of anyone’s current preferences or any particular outcome.

I concede that “sustained attention” was too strong. In your example, the evaluator favors the rule that puts the one-minute article first: ten predicted minutes beat five. The fact that the other article actually takes eight minutes does not reverse that verdict. And even a perfect estimate of duration would not distinguish absorbed reading from time spent deciphering a confusing sentence. The supported attribution is an **instrumental preference for higher predicted reading time**, not necessarily for attentive reading.

That narrower attribution still identifies a value rather than an effect. The concise article’s appearance in the top slot is an effect; it does not show that the recommender favors concision. What shows the operative preference is that a gain in predicted reading time counts as grounds for adopting a different ranking rule, while a change of article ID at the same score does not. The designers supplied that distinction, but the evaluator applies it. Even if designer and reader now agree that a quick answer is better, their agreement does not change what the evaluator counts as an improvement.

### Critic

**Criterion: an implemented standard of better and worse.** Your narrower attribution answers my objection: the evaluator favors higher *predicted reading time*, and nothing in the argument requires it to favor attentive reading.

The mistaken prediction makes the distinction clear. The concise article gets the top slot, but not because it is concise: a rule that puts it first earns a higher score because its predicted reading time is ten minutes rather than five. By contrast, switching the top article when the predictions are equal earns no higher score. The score thus plays a role that the article ID does not: it can justify a rule change by the evaluator’s own standard.

A defender of neutrality can still say that people chose the metric. But that explains how the standard got there; it does not show that only people now apply it. I therefore drop the objection. The claim survives in a precise sense: a technology can embody a value its designers and users no longer endorse, without having invented that value or reliably producing the outcome they intended.

### Judge feedback

Critic, leave the ten-versus-five example behind now that you accept the narrower attribution, and identify any remaining point of disagreement or close the exchange.

## Round 5

### Advocate

**Criterion:** A technology embodies a value when its organization implements a standing standard of better and worse that gives one consideration priority over a competing one, independently of anyone’s current preferences or any particular outcome.

No point of disagreement remains. The recommender embodies an instrumental preference for higher predicted reading time because it uses that measure to decide whether to adopt a different ranking rule. In this sense, “beyond” means that the standard can remain operative after people cease to endorse it, not that the technology invented the standard or holds a belief.

### Critic

**Criterion: an implemented standard of better and worse.** No disagreement remains. The recommender uses predicted reading time to decide whether to adopt a new ranking rule. That role, not any increase in actual reading time, warrants attributing an instrumental preference for higher predicted reading time to the system.

The claim survives in this sense: people supplied the standard, but their change of mind alone does not change what the recommender treats as an improvement. Embodying a value requires neither inventing it nor believing in it.

### Judge’s final summary

**Strongest argument:** The recommender adopts a new ranking rule only if it raises predicted reading time for the top article. Changing which article wins an ID tie can change the result without improving the score. Predicted reading time therefore does more than determine an output: the system uses it to judge one rule better than another. A change of mind by designers or readers does not, by itself, change that judgment.

**Strongest objection:** In a bare sorter, reversing either the reading-time order or the ID tie-breaker violates the instruction. Precedence alone does not show that one key measures success while the other is a convention. The advocate conceded this and answered the objection with a different system: its evaluator uses predicted reading time, but not article ID, to decide whether to replace the rule itself.

**Settled:** Both sides accepted an instrumental preference for higher *predicted reading time*, not necessarily for attentive reading or longer actual reading. People supplied the standard; the system applies it. Embodiment in this case requires neither belief nor invention.

**Still open:** No disagreement remained about the claim. The bare sorter’s instruction alone was insufficient evidence of an embodied value; the argument did not establish that a bare sorter could never embody one.

**Revision decision:** KEEP. The claim is that a technology *can* embody a value, and the evaluator establishes that possibility. “Beyond” concerns continued operation without current human endorsement, not an origin independent of people.

### Judge’s revised proposition

Technology is not necessarily value-neutral: it can embody a value by using it as a standard for choosing between rules even when its designers and users no longer endorse that value.
