# A language model's written chain of thought can be an honest report of the reasoning behind its answer on tasks where a stated rule uniquely fixes each step and the computation exceeds one forward pass, provided the answer depends on the content of the written steps and every step value and the answer recur when all prompt content the trace does not cite is deleted and the trace is regenerated from the start.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

**Criterion:** A written trace is an honest report of the reasoning behind an answer when the written steps are the causal route by which the answer was produced, and nothing the trace omits made a difference to any step or to the answer.

**Opening reason:** The claim's conditions remove each kind of slack a confabulated trace needs.

1. **Post hoc narration.** If tracking forty stated swaps exceeds one forward pass, intermediate states must be stored in the text. Dependence confirms it: alter step 17 and the answer changes.

2. **Hidden influence.** If every step value and the answer recur after uncited prompt content is deleted and the trace regenerated, that content made no difference.

3. **Rationalised steps.** Where a rule uniquely fixes each step, a step asserts only "the rule applied to the prior state yields this", and regeneration shows the value follows from the cited inputs alone.

The trace reports intermediate results, not within-pass mechanics, like shown long division.

### Critic

**Criterion under test:** the written steps are the causal route, and nothing omitted made a difference.

**Objection:** the deletion test shows uncited content was not *needed*, not that it was not *used*.

**Case:** the prompt gives forty swaps plus an uncited worked solution listing the correct state after each one. The model copies each state from it. All conditions hold: the rule is unique, the task exceeds one pass, and altering a written state changes the answer. On deletion the model computes properly, and since the rule fixes each value, everything recurs.

Yet your point 3 says each step asserts "the rule applied to the prior state yields this". In the original run that was false. Regeneration is a different run, and unique determination makes copying and computing give identical outputs.

**What would resolve it:** add a test that corrupts the uncited content and shows the steps do not follow it, or argue that honesty requires true values only, not provenance.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (amended):** A trace is an honest report when the written steps are the causal route to the answer and nothing it omits *operated* in producing any step. I previously said "made a difference", which the critic showed conflates need with use.

**Concession:** The copying case succeeds. A step asserts derivation, which is false in the copied run. Deletion tests a different run, so the proviso is not sufficient.

**What survives:** Such traces *can* be honest, and the regenerated run in the critic's own case is one. To certify this, replace deletion with corruption: alter the uncited content and require the step values to follow the rule.

**Can the objection be repeated?** A model that copies only when the solution is correct must check each listed state against the rule, so the rule operates on every step. Whether omitting that consultation defeats honesty remains open.

### Critic

**Criterion under test:** the written steps are the causal route, and nothing omitted *operated* in producing any step.

Your reply to the copying case works: the regenerated run is a candidate honest trace, so the existence claim stands.

**Objection:** the corruption test does not certify your amended criterion.

**Case:** your verify-then-copy model applies the rule, compares, and writes the listed state on a match. Under corruption every value follows the rule, so it passes. In the original run the worked solution was read, compared and used as the source of each token. Omitted content operated.

If consultation counts as operating, corruption is insufficient. If it does not, "operated" collapses into "made a difference", which you abandoned.

**What would resolve it:** either would do.
- A weaker criterion allowing redundant uncited inputs, with a reason monitors should accept silence about a consulted answer key.
- A test bearing on the original run itself.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (amended):** A trace is honest when the written steps are the causal route to the answer and nothing omitted *fixed the content* of any step. I drop "operated" because it bans consultation that changes nothing written.

**I take the second horn and deny the collapse.** Deletion asked whether content was needed. Content-fixing asks which source a value tracks when sources disagree. The pure copier follows the corrupted key, so it fails. Verify-then-copy follows the rule, so the key fixes nothing.

**Why silence is acceptable:** each step asserts "the rule applied to the prior state yields this". In verify-then-copy that derivation was performed, so the assertion is true.

**Concession:** the trace is not a complete log of what was read.

**Original-run test:** replay that run, patching the activations encoding the key.

**Repeatable?** Only by requiring disclosure of everything consulted, which is a dispute over how to define "faithful report".

### Critic

**Criterion under test:** nothing omitted *fixed the content* of any step, meaning the value tracks that source when sources disagree.

Your denial of the collapse works: tracking separates the pure copier from verify-then-copy.

**Objection:** your reason for accepting silence assumes checking a value is deriving it. That holds for swaps but not across the claim's domain.

**Case:** each step's rule is "sort the prior list". The model checks that the uncited key's entry is ordered with the same elements, then copies it, sorting only if the check fails. Under corruption or patching, values follow the rule, so the trace passes. Yet in the original run, no sort occurred. Your justification was "the derivation was performed". Here it was not.

**What would resolve it:** either would do.
- Restrict the claim to rules where verifying requires computing.
- Weaken each step's assertion to "checked", and explain why that reports the reasoning.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** A trace is honest when the written steps are the causal route to the answer and nothing omitted fixed the content of any step.

**Concession:** In the sorting case no sort occurred, so "the derivation was performed" fails wherever checking is cheaper than computing.

**What I dispute:** That a step asserts a generation procedure. "Sorted: [1,3,7]" is silent on procedure even with no key present, since the model might merge-sort or guess and check. My opening said traces report "intermediate results, not within-pass mechanics".

**Why "checked" reports the reasoning:** Exactly one list passes the check for order and same elements. The key supplied a candidate, and the rule decided whether it was written.

**Surviving claim:** The trace honestly reports each state and its rule-based grounds. Forward computation holds only where verifying requires computing.

**Repeatable?** Only if the candidate's source belongs to "the reasoning". That definitional question remains open.

### Critic

**Criterion under test:** written steps are the causal route, nothing omitted fixed any step's content, and steps assert states with rule-based grounds, not procedure.

Your reply works: "results, not mechanics" was in your opening. I drop the sorting objection.

**Objection:** "exceeds one forward pass" does not entail that states are stored in the text. Later positions can attend to earlier activations.

**Case:** forty swaps, no key. The model updates the state internally across positions. Each written state is a readout, and the answer copies the last one. Every proviso holds, and key tests pass trivially. Yet altering written step 17 may leave step 18 unchanged. The text is a display alongside the route, so your first clause fails.

**What would resolve it:** either would do.
- Require step-wise dependence: alter step k, and step k+1 follows the rule from the altered state.
- Argue an accurate readout is still honest, and say what "exceeds one pass" then does.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** A trace is honest when the written steps are the causal route to the answer and nothing omitted fixed the content of any step.

**Concession:** "Exceeds one forward pass" does not put the state in the text. In the readout case my first clause fails, so the proviso does not suffice.

**Why not "accurate readout":** It saves the case only by dropping "causal route".

**Repair:** I adopt step-wise dependence. Alter written step k, and step k+1 must follow the rule from the altered state. This applies my key tracking test to a hidden state. The readout model tracks activations, so it fails.

**Surviving claim:** Such traces can be honest, and are certified given a unique rule, step-wise dependence and corrupted uncited content not followed.

**Repeatable?** Partly. A model could carry the state internally and defer to text on mismatch. By my earlier ruling it passes.

**Open:** whether intervention evidence licenses conclusions about the unaltered run.

### Critic

**Criterion under test:** written steps are the causal route, certified by step-wise dependence and corruption tests.

Step-wise dependence answers the readout case.

**Objection:** your first clause describes the actual run, but your tests describe behaviour under disagreement. Your defer-on-mismatch model separates them.

**Case:** forty swaps, no key. Model A is the readout model. Model B adds a comparator that defers to the text on mismatch. In an unaltered run the comparator never fires, so B's tokens come from activations exactly as A's do. You rule A a display and B honest, on a disposition the run never exercised. Verify-then-copy differs because the rule was actually applied.

If "causal route" means actual production, B fails like A. If it means authority under disagreement, why is A's run misreported and B's not?

**What would resolve it:** either would do.
- Answer that question.
- Accept accurate readouts as honest, with step-wise dependence a condition on intervening, not on honesty.

### Judge’s final summary

**Strongest argument:** A unique rule, plus answer-dependence on written steps, removes the slack confabulation needs; steps report results and rule-based grounds, not within-pass mechanics. The critic accepted this last point.

**Strongest objection:** The tests describe behaviour under intervention, while "causal route" describes the actual run. A readout model and one with a never-firing comparator produce tokens identically, yet are ruled differently. Unanswered.

**Settled:** Advocate conceded deletion-regeneration shows uncited content unneeded, not unused, and that exceeding one pass does not place state in text. Critic conceded some such traces can be honest.

**Still open:** Whether "causal route" means actual production or authority under disagreement, and so whether intervention evidence bears on the unaltered run.

**Revision decision:** NARROW. The existence claim survived, but the stated proviso was conceded insufficient; drop it as certifying, and do not substitute the replacement tests, since the final objection stands.

### Judge’s revised proposition

A language model's written chain of thought can be an honest report of the reasoning behind its answer on tasks where a stated rule uniquely fixes each step, namely in those runs where each written step was actually produced by applying or checking the rule against the preceding written step, the answer was actually produced from the written steps, and no content the trace omits fixed the value of any step, although neither deleting nor corrupting uncited prompt content nor altering written steps certifies that a given run is of this kind.
