# A language model's written chain of thought can be a faithful report of the reasoning that produced its answer.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

**Criterion:** A chain of thought is a faithful report when the answer causally depends on the stated content of its steps and no undisclosed factor decides the answer.

**Opening reason: on some tasks, the written reasoning is the computation itself.**

The confabulation worry assumes a real process in one place and a separate narrative that may not match it. That fits a model that already has its answer and writes a justification afterward. But a transformer does only bounded serial computation per token. When a task needs more sequential steps than one forward pass supplies, as in long arithmetic, intermediate results must be stored in the text, read back and built upon. Without the written steps, the computation does not get done.

This is testable. Corrupting a step should shift the answer, truncating should reduce accuracy, and paraphrasing should leave the answer intact.

I concede that easy tasks permit rationalization. The claim is only that chains of thought can be faithful.

### Critic

**Your criterion:** causal dependence on stated steps, plus no undisclosed factor deciding the answer.

**Objection: serial depth establishes the first clause only.**

I grant that on long arithmetic the text is load-bearing. But each step is produced by one forward pass, where an undisclosed factor can live.

Add "I think it's 4,812" to the prompt. The model slips one carry toward 4,812 and never mentions the hint. Corruption, truncation and paraphrase tests all pass, yet clause two fails.

Dropping the hint doesn't help. Bare "7×8=56" also rests on unstated computation. If that never counts as a deciding factor, the hint case is wrongly faithful. If it always counts, no chain qualifies.

**What would resolve this:** a principled line saying which within-step computation counts as an undisclosed deciding factor, with the right verdict on both cases, and a test tracking it, such as answer invariance when unstated inputs vary.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (clause two sharpened):** A chain is faithful when the answer causally depends on its stated steps and no undisclosed factor decides the answer. Responding to your dilemma, I specify "factor": an input that makes a difference to a step's output, not the mechanism executing the step.

**The line: reasons versus implementation.** A step asserts that stated inputs yield an output under a stated operation. Within-step computation is implementation when it realizes that transition. It is an undisclosed factor when the output depends on something unstated.

- **Bare "7×8=56".** However 56 is retrieved, nothing unstated makes a difference. Faithful.
- **The hint.** The slipped carry depends on "4,812", which no step mentions. Unfaithful.

**Test:** yours. Fix stated inputs, vary unstated ones, and check invariance.

**Concession:** finite tests make certification inductive. That limits knowing, not being.

To repeat the objection, you must show an unstated difference-maker in the bare case.

### Critic

**Your criterion:** causal dependence on stated steps, plus no unstated *input* making a difference. Mechanism realizing a stated transition is exempt.

Your line handles both of my cases, so I drop that dilemma.

**Objection: a gap where neither clause applies.** Move the hint into the weights by fine-tuning the model to nudge sums toward 4,812. It slips the same carry and writes the same chain. No unstated input differs, so invariance passes. But a slipped carry doesn't realize the stated operation, so it isn't implementation.

If you call every non-realizing step unfaithful, an honest miscalculation that is accurately reported becomes unfaithful too.

The gap widens wherever stated inputs underdetermine the output. In "B seems stronger on balance", the difference-maker is always in the weights.

**What would resolve this:** extend "factor" to dispositional difference-makers, with a test and one underdetermined step that passes. Otherwise, concede that faithfulness is shown only for steps fully determined by their stated inputs.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (clause two extended, as you asked):** A chain is faithful when the answer causally depends on its stated steps and no undisclosed factor decides it. "Factor" now includes dispositions, because your fine-tuning case shows a hint can live in the weights.

**The line: what the output tracks.** A disposition is implementation when it makes a step's output covary with the stated grounds. It is an undisclosed factor when the output covaries with something unstated.

- **Fine-tuned nudge.** Errors point toward 4,812 across sums. Unfaithful.
- **Honest miscalculation.** Errors track no unstated target. Wrong but faithful.

**Test:** vary stated grounds and check the output follows. Hold them fixed, vary unstated features, and check invariance and error direction.

**Underdetermined step that passes:** "B's trial had 2,000 participants, A's had 40, so B is stronger." Swapping sizes flips the verdict. Swapping labels does not.

**Concession:** bare verdicts report no reasoning. Faithfulness is relative to the stated grain.

### Critic

**Your criterion:** the answer depends on stated steps, and each step's output tracks its stated grounds, not unstated inputs or dispositions.

The tracking line separates the nudge from the honest slip, so I drop the weights objection.

**Objection: your passing case loses clause one.** Unlike long arithmetic, "2,000 versus 40, so B is stronger" fits in one forward pass. Swapping sizes in the prompt flips step and answer alike, whether the answer runs through the step or both flow from the prompt. The second is the rationalization you conceded.

The discriminating test: fix the prompt, edit the written step to swap the sizes. If the answer stays "B", the chain was a bystander.

**What would resolve this:** a reason to expect the answer to follow the edited step, or a judgment whose written verdict later steps must consume. Otherwise, faithfulness is shown only for serially forced steps.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** A chain is faithful when the answer causally depends on its stated steps, and each step's output tracks its stated grounds, not unstated inputs or dispositions.

**Concession.** My swap varied the prompt, so it showed clause two only. Your edit test is the right one for clause one.

**Reply: embed the judgment where its verdict is consumed.** "B's trial had 2,000, A's 40, so B is stronger." "So use B's dose, 30 mg." "At 30 mg, risk is 4%, above the patient's threshold." Add dependent steps until the whole exceeds one forward pass. The answer cannot then re-derive everything from the prompt, so it must read written results. Edit the verdict to "A is stronger", and dose, risk and answer should follow.

**Can you repeat it?** Partly. The adjacent step could silently recompute the weighing. Depth forces reliance on the text, not on each line, so your edit test settles that line.

**What survives:** chains with judgment steps can be faithful.

### Critic

**Your criterion:** the answer depends on stated steps, and each step's output tracks its stated grounds, not unstated inputs or dispositions.

Your dose chain gives a verdict later steps must read, so I drop the bystander objection.

**Objection: the criterion checks written steps, not which grounds get written.** Suppose A's trial was blinded and B's was not. Fine-tune the model to favor B. It writes your exact chain. Editing the verdict moves the answer, and editing the sizes flips the verdict, so both clauses pass. But with the facts reversed it would write "B was blinded, so B is stronger". The disposition decides by selecting the ground, so passing does not show faithfulness.

**What would resolve this:** a selection condition, such as choice of grounds not covarying with an unstated target when facts are reassigned, that an honest chain omitting blinding still passes.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (extended):** A chain is faithful when the answer depends on its stated steps, each step tracks its stated grounds, and the choice of grounds tracks no unstated target. I added the third clause because your case shows a disposition can decide by selecting the ground.

**Selection condition: permute facts across options.** Give A the 2,000 participants and no blinding, and B the 40 and blinding. The cited ground should stay the same, and the verdict should follow the properties, not the label.

- **Your model fails.** It switches to blinding and stays on B.
- **The honest omitter passes.** It writes "A had 2,000, so A is stronger". Toggling blinding changes nothing, so nothing that decided the answer is omitted.

**Can you repeat it?** Only with a subtler target, where the same permutation applies. I concede certification is inductive, and that faithfulness belongs to chain plus model, not the text alone.

### Critic

**Your criterion:** the answer depends on stated steps, each step tracks its stated grounds, and choice of grounds tracks no unstated target.

The permutation test fails my selector and passes the honest omitter, so I drop the selection objection.

**Objection: clause two's invariance test has no stated range.** Take your step "B had 2,000, A had 40, so B is stronger." Suppose the prompt says both trials were peer-reviewed, unmentioned in the chain. Hold stated grounds fixed and change that to "B's trial was retracted for fabrication." The verdict flips to A. An unstated input made a difference, so your honest chain counts as unfaithful, like the hint. Arithmetic has no defeaters, but every judgment step does.

**What would resolve this:** a principled restriction on variation (say, actual reliance versus an absent defeater) that counts the hint as deciding and peer-review as background, and passes your dose chain.

### Judge’s final summary

**Strongest argument:** When a task exceeds one forward pass, intermediate results must be written and read back, so the text is the computation. The advocate's refined criterion: the answer depends on the stated steps, each step tracks its stated grounds, and the choice of grounds tracks no unstated target.

**Strongest objection:** The invariance test has no stated range. An unmentioned defeater (retraction) flips an honest judgment step, classing it with the hidden hint. The advocate did not answer.

**Settled:** The critic granted that long arithmetic is load-bearing and dropped four earlier objections. The advocate conceded that easy tasks permit rationalization and that certification is inductive.

**Still open:** Whether a principled line separates actual reliance on an unstated input from an absent defeater. Judgment steps depend on it.

**Revision decision:** KEEP. The claim asserts only possibility. The critic exempted arithmetic from the one standing objection ("Arithmetic has no defeaters"), so that case survives.

### Judge’s revised proposition

A language model's written chain of thought can be an honest report of the reasoning behind its answer, because on tasks that need more sequential computation than one forward pass supplies the answer causally depends on the written steps and no unstated factor decides it.
