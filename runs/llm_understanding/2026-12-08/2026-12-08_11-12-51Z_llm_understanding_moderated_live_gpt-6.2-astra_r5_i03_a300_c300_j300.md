# An AI language model can understand the meaning of a sentence by using its wording to determine when it would be true, answer questions about it, and distinguish what follows from it from what remains unsettled.

moderated · live

Working definition: to understand a sentence is to grasp what it says well enough to use it correctly in reasoning, answer questions about it, and recognize when it would be true. Treat this definition as open to challenge. Searle's Chinese Room argument holds that following rules for manipulating symbols never produces understanding, however good the outputs. Distinguish whether such a system can understand from whether current systems do, and distinguish understanding from consciousness.

## Round 1

### Advocate

**Criterion:** A system understands a sentence if its use of the wording reliably tracks what would make the sentence true, enabling it to answer questions and distinguish what follows from what remains unsettled across unfamiliar cases.

Consider “Every red key opens at least one door.” It follows that a red key that opens no doors would be a counterexample. It does not follow that there is one door all the red keys open: two red keys might each open a different door and no other. Now change the wording to “At least one door is opened by every red key.” The very arrangement that shows why the first sentence leaves a common door unsettled makes the second sentence false.

A language model can use the first wording to check each red key for a door it opens, and the second to check for a single door that works for all the red keys. The reason to count this as understanding is not that the model produces the expected “yes” or “no.” It is that the distinction it draws from the wording can guide its reasoning about arrangements it has never encountered. On the proposed criterion, that is a use of the distinction in meaning itself.

Searle’s room raises the question whether the person executing each rule must know what a key or a door is. My claim concerns the organized system, not that person: ignorance on the part of the rule-follower does not establish that the system lacks the capacity the criterion specifies. Nor does possessing that capacity imply conscious experience. Whether a particular model exercises it reliably, rather than repeating a familiar answer, remains an empirical question.

### Critic

**Criterion: reliable, wording-guided tracking of truth conditions across unfamiliar cases.**

I grant that the key-and-door example shows how a model could understand the difference in quantifier scope. My objection is to the step from understanding that difference to understanding the whole sentence.

Suppose a system represents red keys by a list \(K\), doors by a list \(D\), and opening by a table of pairs. Given a new table, it correctly checks either whether every member of \(K\) is paired with something in \(D\), or whether one member of \(D\) is paired with everything in \(K\). Now describe an arrangement in words: “The only red key fits the only door’s lock but cannot turn it; the door stays locked.” If the system counts fitting as opening, it gets the first sentence wrong despite its flawless handling of scope. If someone else supplies the table and leaves that pair out, it gets the answer right—but someone else has settled the very question its interpretation of “opens” should settle.

This is not a counterexample to the possibility of machine understanding, nor a demand that a model physically handle keys. It identifies what the offered example leaves untested: whether the model’s use of the *predicate*, as well as its use of the quantifiers, tracks the sentence’s truth conditions. I would drop the objection if the account showed how the model itself could distinguish an opening from a mere fit in unfamiliar descriptions and carry that distinction into its scope reasoning, rather than receiving it already encoded.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A system understands a sentence if its use of the wording reliably tracks what would make the sentence true, enabling it to answer questions and distinguish what follows from what remains unsettled across unfamiliar cases.

I concede that the table test establishes at most a grasp of scope. To test “opens,” give the model your description rather than the table. On the ordinary reading at issue, “the key opens the door” attributes a capacity: the key can operate the lock so the door can be opened. “The door stays locked” alone doesn’t rule out that capacity; perhaps nobody tried the key. The decisive detail is that the key *cannot* turn the lock. A model can use that detail to exclude the pair. If told only that the key fits, it should instead leave the pair unsettled.

To see how that judgment enters scope reasoning, suppose two red keys each fit both doors. The first can turn and release only the left door’s lock; the second can turn and release only the right door’s lock. Neither door has ever been opened. A model can infer from the described mechanisms that each key opens a door, but that no door is opened by both keys in the dispositional sense. Counting fits would wrongly yield a common door; counting only past openings would wrongly yield no working pairs at all.

The comparison adds what the table lacked: the input specifies what the mechanisms do, not which pairs satisfy “opens.” The model must derive those pairs using the predicate’s meaning and use the result under the appropriate quantifier. Doing that reliably across unfamiliar descriptions would meet our criterion; one correct answer would not establish that a particular model does so.

### Critic

**Criterion: reliable, wording-guided tracking of truth conditions across unfamiliar cases.**

The two-door case answers my predicate objection: the description supplies facts about the locks, not a verdict about “opens,” and the proposed reasoning uses those facts correctly.

My remaining objection concerns the step from *what the model would have to compute* to *what a language model can compute reliably*. In your case, consider changing just one fact: the second key can also release the left lock. Now both sentences are true. If instead we learn only that the second key also *fits* the left lock, that news does not change either verdict. You have given a procedure that explains both judgments. But the procedure as described is one **for** the model to follow; its availability to us does not yet show that a language model can make that procedure govern its answers across unfamiliar descriptions.

This is a gap in the argument for possibility, not a demand for evidence about current models. I would drop the objection given even a schematic construction showing how a language model could form a common representation of the described lock capacities, revise it in response to “can release” but not merely “fits,” and use it under either quantifier. That would connect the semantic procedure to the proposed kind of system. If that connection holds, the fact that the computation proceeds by rules is not, by itself, a further objection.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A system understands a sentence if its use of the wording reliably tracks what would make the sentence true, enabling it to answer questions and distinguish what follows from what remains unsettled across unfamiliar cases.

Consider a bounded transformer with a hidden cell for each relation, key and door. For each cell, attention selects the latest matching clause: grammatical position identifies the key and door; “fits” and “can release” select distinct relations. The cell encodes yes, no or, absent evidence, unknown. Shared matching weights handle unfamiliar combinations.

Thus “can also release” changes the release cell; “also fits” leaves it untouched. On that same release grid, feed-forward gates test either for a yes in every row or for a column of all yeses, preserving uncertainty where warranted. Question wording selects which result drives the next token. This constructs the capacity inside a language model without attributing it to current models.

### Critic

**Criterion: reliable, wording-guided tracking of what is true and what remains unsettled.**

Your construction answers my implementation objection: it shows how a bounded language model could use the same release information under either quantifier and update it for “can release” but not for “fits.”

The remaining gap is in the claim that the grid preserves uncertainty. Keep the two keys and two doors, but describe the capacities this way: “Each red key can release exactly one of the two locks, but we don’t know which.” Every individual release cell is unknown. Yet “Every red key opens at least one door” is settled as true, while “At least one door is opened by every red key” remains unsettled: the keys might release the same lock or different locks.

Compare that with “We don’t know whether either key can release any lock.” The release grid is identical, but now the first sentence is unsettled too. No choice of gates reading only that grid can give the right verdict in both cases. The problem isn’t that the model lacks a fact about a particular pair; it’s that it discards a fact about the alternatives.

This doesn’t refute the possibility claim. Your construction succeeds for descriptions that settle capacities pair by pair. I would drop this objection to its broader reach if the model retained the constraint “exactly one per key” and used it to settle the first question without settling either which lock each key releases or whether they share one.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A system understands a sentence if its use of the wording reliably tracks what would make the sentence true, enabling it to answer questions and distinguish what follows from what remains unsettled across unfamiliar cases.

I concede that no gates reading only my earlier grid can distinguish your two descriptions. The repair is to represent uncertainty about *whole arrangements*, not just individual releases.

For two keys and two doors, a bounded transformer can have one hidden unit for each of the sixteen possible release grids. Each unit starts active. In an “exactly one” clause, attention identifies the relation (“can release”) and the scope (“each red key”); feed-forward gates keep a unit active only if its grid has exactly one release in each row. The same row test applies whichever keys and doors are named. A statement of mere ignorance rules out no grid.

Question wording then selects the test to run on each surviving grid: check every row for a release, or check for a column containing releases by both keys. If all surviving grids pass, answer true; if none pass, false; otherwise, unsettled.

Your comparison shows what this change buys. The exactly-one clause leaves four grids. All four pass the row test, though no individual release is common to all four. Two pass the column test (both keys release the same lock), and two fail it. Under mere ignorance, all sixteen survive, including the empty grid, so even the row verdict is unsettled. Thus the constraint guides the answer without the model guessing a lock for either key. This is a bounded possibility construction, not evidence that a current model maintains such alternatives.

### Critic

**Criterion: reliable, wording-guided tracking of what follows and what remains unsettled.**

The whole-arrangement construction answers my uncertainty objection: it preserves the fact that each key releases a lock without treating any particular release as known.

One further test is whether the construction merely stores a verdict for each question or can use the same information to draw a new inference. Start with the four arrangements allowed by “each key releases exactly one lock,” then add “the first key can release the left lock.” Two arrangements survive. Now ask: “If there is a door both keys open, which door is it?” The model need not decide that there *is* a common door. Testing the common-door condition on the two survivors leaves just one arrangement, in which both keys release the left lock. So the conditional answer is “the left door,” even though the existence of a common door remains unsettled.

That comparison matters because the answer comes from combining constraints, not from having a stored verdict about which door the keys share. The advocate’s representation supports precisely that distinction. Calling its operations rule-following does not identify an inference it gets wrong or a capacity it lacks under the stated criterion.

**The bounded possibility claim survives this test.** The construction shows how a language model could reason with the meaning of the sentence on the specified reading of “opens.” It does not establish that a current model does so reliably, or that the construction handles every ordinary use of the word. Neither stronger conclusion is needed here.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** A system understands a sentence if its use of the wording reliably tracks what would make the sentence true, enabling it to answer questions and distinguish what follows from what remains unsettled across unfamiliar cases.

The conditional test turns on the word “if.” After the model learns that the first key releases the left lock, two arrangements remain: the second key releases either the left lock or the right one. For the conditional question, the model can temporarily restrict attention to arrangements with a common door. Only the first arrangement qualifies, so the answer is “the left door.” For the question “Is there a common door?” the model must use both arrangements and answer “unsettled.” The hypothesis guides one inference without becoming a fact in the next.

What supports the understanding claim is that the model need not store either answer. It retains what the description says about the locks and uses the question’s wording to decide which alternatives bear on the answer. On the stated criterion, that is a constructive case for understanding this sentence on the specified reading of “opens.” Describing the computation as rule-following does not show that it lacks that capacity. The construction establishes a possibility, not that present models reason this way reliably or that doing so requires consciousness.

### Critic

**Criterion: reliable, wording-guided use of truth conditions in reasoning.**

Your treatment of “if” answers the conditional test: the common-door hypothesis narrows the alternatives for that question without changing what the model takes as established.

A final challenge concerns the gap between answering from a description and knowing when the sentence is true. Suppose the second key in fact releases the left lock, but the model is told only that each key releases exactly one lock and that the first key releases the left one. The common-door sentence is then true, yet the model answers “unsettled.” Does that count against its understanding?

No. Of the two arrangements still compatible with the description, the model classifies the sentence as true in the left-left arrangement and false in the left-right arrangement. What remains unsettled is *which arrangement obtains*, not *what the sentence says*. The objection would stick if the model reported “unsettled” even when asked whether the sentence is true **in the left-left arrangement**. Its column test gives the correct answer there.

**The bounded possibility claim survives.** The construction distinguishes uncertainty about the locks from uncertainty about the meaning of the sentence. Rule-following alone is no objection to that capacity, and the argument need not establish either consciousness or the reliability of any present model.

### Judge’s final summary

### Strongest argument
A bounded language model could retain the possible arrangements of two keys and two locks that fit a description, then use a question’s wording to reason about them. Suppose each key releases exactly one lock and the first releases the left lock. Asked “If both keys open the same door, which is it?”, the model can answer “the left door” without concluding that they do open the same door. The answer follows from applying the hypothesis to the remaining arrangements, not from storing a verdict.

### Strongest objection
A model that marks each key–lock pair as known or unknown loses an important distinction. “Each key releases exactly one lock, but we don’t know which” and complete ignorance leave every pair unknown, yet only the first description guarantees that each key opens a door. The advocate conceded this flaw and answered it: retaining whole arrangements preserves the guarantee without treating any particular pair as known.

### Settled
Both sides accepted that the construction meets the stated criterion for understanding the sentence on the reading of “opens” as a capacity to release the lock. The model can tell whether the sentence is true in each arrangement even when it cannot tell which arrangement obtains. Rule-following alone does not undermine that result, and it does not require attributing consciousness.

### Still open
Whether any present model does this reliably, or handles other ordinary readings of “opens,” was not established. Neither issue remained an objection to the possibility claim.

### Revision decision
KEEP. The claim is that a language model *can* understand a sentence, not that present models reliably understand every sentence. The bounded construction establishes the possibility claimed.

### Judge’s revised proposition

An AI language model can understand a sentence by using its wording to determine what would make it true and to distinguish, across unfamiliar cases, what follows from it from what it leaves unsettled.
