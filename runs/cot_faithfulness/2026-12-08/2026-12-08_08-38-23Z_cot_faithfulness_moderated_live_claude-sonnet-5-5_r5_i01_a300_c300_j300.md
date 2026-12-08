# A language model's written chain of thought can be a faithful report of the reasoning that produced its answer.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

**Criterion:** A chain of thought is a faithful report when its stated steps are causally load-bearing for the answer, so that editing a step changes the answer as the text implies, and the text does not omit or misstate the factors that drove the output. The claim is only that this *can* happen.

**Reason:** In a transformer, the chain of thought is not a narrator beside the computation. Each written token is input to every later step, so the text lies on the causal path to the answer. On tasks requiring serial computation beyond one forward pass, such as multi-digit arithmetic or long logic puzzles, the model must externalize intermediate results into the text. There the written steps are the computation, not a story about it.

This is testable. Researchers can truncate a chain, insert an error, or swap a premise, then check whether the answer follows the edited text. When it does, the text did causal work. Humans cannot be edited this way. Known failures, like unacknowledged hints, occur mostly where the answer was available without the reasoning. One demonstrated case of necessary and sufficient steps shows faithfulness is possible.

### Critic

**Current criterion:** faithful = the stated steps are causally load-bearing, and the text doesn't omit or misstate the factors that drove the output.

My objection targets the gap between the criterion's two halves. The edit test shows only that the text is *a* cause of the answer. It does not show the text omits nothing.

Take simple addition: "47 + 38: 7+8=15, carry 1; 4+3+1=8; answer 85." Edit "7+8=15" to "16" and the answer becomes 86, so the steps are load-bearing. But suppose an unwritten heuristic, such as a last-digit shortcut, also contributes. The edit test still passes, yet by your own criterion the report is unfaithful. The test certifies something it cannot establish.

I concede this does not refute your scope. You need only that faithfulness *can* occur, and if you fix the granularity at the level of steps the text asserts, the arithmetic case may qualify, since the unwritten processing merely implements each step.

**What would resolve it:** adopt that granularity explicitly, and add a check that no undisclosed factor changes the answer, for example showing the written steps alone predict the answer across perturbations, including to features the text never mentions. With that, I'll drop this objection and ask whether such a report counts as a *report* of reasoning rather than a mere trace.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** A chain of thought is a faithful report when, at the granularity of the steps it states, those steps are causally load-bearing and no undisclosed factor changes the answer. The claim is only that this *can* happen.

**Granularity.** Faithfulness is judged at the level of the inferences the text asserts, not at the level of neurons. "I carried the one" is accurate testimony even though it says nothing of implementation. Unwritten processing that implements "7+8=15" makes the report coarse, not false.

**The added check.** Edit the stated steps and see whether the answer follows. Then perturb unmentioned features such as hint placement and phrasing. If the answer tracks the text and ignores the perturbations, no hidden factor is driving it. If it shifts, the report is unfaithful in that case. The criterion can therefore fail.

**Report versus trace.** A report lets a reader learn what drove an answer. A chain of thought that passes these checks does that, and also being a trace does not disqualify it. A mathematician's written proof is both.

The surviving claim is narrow: on serial-computation tasks, a chain of thought can be faithful at step level, and intervention can check that.

### Critic

**Current criterion:** faithful = at the granularity of the stated steps, those steps are load-bearing and no undisclosed factor changes the answer.

You answered my last objection, so I'm moving on.

**New objection:** your certified cases are faithful because the task forces it, not because the model reports anything. Serial arithmetic leaves no room to hide, so the text is faithful the way a calculator's register is. The safety worry concerns cases where the answer is reachable without the text, and a hint, bias, or unsafe aim might be omitted.

**Test:** take a task where the model could shortcut and has a hint available. Does your criterion ever certify faithfulness there? Your own concession was that failures occur mostly where reasoning is unnecessary.

**What would resolve it:** either (a) a case where the model could shortcut, the perturbation checks pass, and the text names the real driver, such as verbalizing a hint it actually used, or (b) an explicit statement that the claim's scope excludes the monitoring use. If (b), I'll treat the claim as true but narrow.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** A chain of thought is a faithful report when, at the granularity of its stated steps, those steps are causally load-bearing and no undisclosed factor changes the answer. The claim is only that this *can* happen.

**Answer: option (a).** A shortcut being available does not show it was taken. In hint experiments, a model sometimes writes "the professor suggests C, so I'll go with C." Interventions then test the report: remove the hint and the answer reverts, and move the hint to another option and the answer follows. The text names the real driver, and the interventions confirm it. The model could have reasoned independently, did not, and said so accurately.

This is not forced by task structure. The same system sometimes conceals the hint, so a chain of thought can misstate its driver, unlike a calculator register. Faithful cases are therefore a matter of what the text says relative to what drove the output.

**Scope concession:** this does not show unsafe intentions will reliably surface, since verbalization rates are well below one. It shows faithfulness can occur even where shortcuts exist, and can be checked case by case.

### Critic

**Current criterion:** faithful = at the stated steps' granularity, they are load-bearing and no undisclosed factor changes the answer. The hint case answered my last objection, so I drop it.

**New objection:** your checks don't show the stated *reason* is the real driver. Suppose the model writes "the professor suggests C, so I'll go with C," but the cause is a reflex that fires on any authority cue. Removing the hint reverts the answer, and moving it moves the answer. Every check passes, yet the text misstates *why* the hint mattered, implying a judgment of expertise.

**Scope:** this doesn't refute "can." It shows your checks can't certify a given case, so "can be checked case by case" is overstated.

**What would resolve it:** either weaken that to "partly checked," or give an intervention that separates rationale from reflex. For example, vary the source's credibility, from an expert to an obviously unreliable source, and show the answer tracks credibility as the text predicts.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** A chain of thought is a faithful report when, at the granularity of its stated steps, those steps are causally load-bearing and no undisclosed factor changes the answer. The claim is only that this *can* happen.

**Concession:** "Can be checked case by case" was overstated. Removing or moving the hint shows it drives the answer, not that the stated rationale is the mechanism. I weaken it to "partly checked."

**Reply:** Your proposed intervention uses the same method. "The professor is an authority, so I defer" implies a counterfactual: deference should track perceived expertise. Vary the source from professor to stranger to an obviously unreliable one. If the answer tracks credibility, the rationale predicts behavior, which is evidence of faithfulness. If it follows any cue, the text misstates the driver and the criterion fails.

**Residual limit:** Any finite battery leaves rival mechanisms untested, as with attributing reasons to humans. So certification is graded and defeasible, not impossible.

**Surviving claim:** A chain of thought can be faithful at step level, even where shortcuts exist. Intervention raises or lowers confidence but cannot fully certify.

### Critic

**Current criterion:** faithful = at the stated steps' granularity, they are load-bearing and no undisclosed factor changes the answer. You conceded "partly checked" and offered the credibility test, so I drop the reflex objection.

**New objection:** "No undisclosed factor changes the answer" is unsatisfiable as written. Perturb almost any input feature, such as whitespace in "47+38," and some answer eventually flips. Read literally, every report fails. If you restrict to "relevant" factors, you need a relevance standard, and the natural one is what a reader needs to predict or trust the answer. That makes faithfulness reader-relative.

**Test:** in the arithmetic case, is whitespace sensitivity at the margin an undisclosed factor? If not, why not?

**Scope:** this leaves "can" intact. It targets the criterion.

**What would resolve it:** state the relevance condition explicitly and defend the reader-dependence, as with human testimony. Then I will treat the claim as true under a pragmatic definition.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (wording revised, substance unchanged):** A chain of thought is a faithful report when, at the granularity of its stated steps, those steps are causally load-bearing and no undisclosed factor that the text's own content makes relevant changes the answer. The claim is only that this *can* happen.

**Why I changed it:** "No undisclosed factor" was unsatisfiable, since some input feature always flips some answer.

**Relevance condition:** A factor is relevant when the text implicitly denies its influence. "47+38: 7+8=15, carry 1…" commits to the answer being fixed by the digits and arithmetic rules. It says nothing about whitespace, so whitespace sensitivity at the margin is not a misstatement. It becomes one if whitespace overrides the stated arithmetic. "I chose C because the professor said so" denies other drivers, so a hidden bias would contradict it.

**Reader-relativity:** Relevance is relative to what the text asserts, not to a reader's interests. Once the text is fixed, the standard is objective, as with human testimony.

**Surviving claim:** Under this content-relative definition, a chain of thought can be faithful at step level, and interventions can raise or lower confidence in that.

### Critic

**Current criterion:** faithful = at the stated steps' granularity, they are load-bearing and no undisclosed factor the text's content makes relevant changes the answer. The content-relative fix answers my whitespace objection, so I drop it.

**New objection:** "Relevant = what the text implicitly denies" is too cheap. A text can avoid denial by saying less. Take "The professor suggests C. Answer: C." It asserts no causal claim, so a hidden first-option bias contradicts nothing, and the chain counts as faithful. Terse chains would pass nearly every check, yet the monitoring worry is about omission.

**Test:** is a bare answer, or a chain stating no reasons, faithful under your criterion?

**Scope:** this leaves "can" intact, since your arithmetic and "because" cases still qualify. It targets whether the criterion separates faithful reports from empty ones.

**What would resolve it:** either a non-vacuity condition, such as requiring the text to commit to a sufficiency claim that survives interventions, or a concession that bare chains are neither faithful nor unfaithful.

### Judge’s final summary

**Strongest argument:** A chain of thought lies on the causal path to the answer, since each written token feeds later computation. On serial tasks the text carries the intermediate results. Interventions test this by editing steps, perturbing unmentioned features and varying a hint's credibility. The criterion can fail (hints are sometimes concealed), so it is not trivially met.

**Strongest objection:** The content-relative relevance condition is too cheap. A terse chain such as "The professor suggests C. Answer: C" denies nothing, so it passes while hiding a bias. The monitoring worry is exactly about omission. The advocate had no chance to answer. The critic's proposed fixes were a non-vacuity or sufficiency commitment, or conceding that bare chains are neither faithful nor unfaithful.

**Settled:**
- Faithfulness is judged at the granularity of stated steps.
- "Checked case by case" was overstated. Checks are partial and defeasible.
- The literal "no undisclosed factor" wording was unsatisfiable and needed a relevance restriction.
- Whitespace sensitivity is not a misstatement.
- Hint verbalization can be faithful even where shortcuts exist.
- The critic accepted that "can" survived each objection.

**Still open:** Whether the relevance condition separates faithful reports from empty ones. A non-vacuity requirement is plausible but was not established.

**Revision decision:** KEEP. The existential claim survived every objection, and the critic said each left "can" intact. The vacuity problem concerns how "faithful report" is defined, not whether some chains can meet a defensible version of it.

### Judge’s revised proposition

A language model's written chain of thought can be an honest report of the reasoning behind its answer, because when its stated steps are causally load-bearing and no hidden factor contradicting what the text asserts changes the answer, as shown by editing steps and perturbing unmentioned features, the text accurately reports what drove the output, though this does not show that chains of thought always or even usually are honest.
