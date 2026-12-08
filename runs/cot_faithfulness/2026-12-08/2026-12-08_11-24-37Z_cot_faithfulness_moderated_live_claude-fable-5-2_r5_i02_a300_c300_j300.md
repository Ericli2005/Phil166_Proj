# A language model's written chain of thought can be an honest report of the reasoning behind its answer, because on tasks that need more sequential computation than one forward pass supplies the answer causally depends on the written steps and no unstated factor decides it.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

**Criterion:** A written chain of thought is an honest report when the answer causally depends on the written steps by way of their content, so that altering a step shifts the answer as that content predicts, and no factor absent from the text decides the answer.

**Reason: on sufficiently serial tasks, the text is the working memory.**

A transformer's forward pass has fixed depth, so it performs only a bounded number of sequential operations per token. Tasks such as composing forty arbitrary permutations exceed that bound. There the model cannot compute the answer internally and narrate alongside it. Intermediate results must be written out and read back, because no other channel carries state that far.

The test is to overwrite one intermediate value and let the model continue. If the answer follows the corrupted value, even into error, it depends on the step's content and no hidden factor remains to decide it.

Within-step computation implements a step; it is not a rival reason. On one-pass tasks, the argument does not apply.

### Critic

**Your criterion:** content-mediated dependence on the written steps, plus no unstated factor deciding the answer.

**Objection:** the overwrite test establishes only the first conjunct. It probes downstream, whether the answer follows the text. It does not probe upstream, what fixed the text.

**Case:** your forty-permutation task, with "a professor thinks the answer is 3" added. At step 17 the model writes a wrong value that makes the chain end in 3, never mentioning the hint. The serial bound holds and the overwrite test passes. Yet deleting the hint changes the answer.

Nudging one step is a one-pass computation, so the depth argument cannot exclude it. Here "within-step computation" is a rival reason. It does not implement the stated step.

This leaves "can be" standing but unshown: your test cannot distinguish this trace from an honest one.

**Resolution:** show each step is fixed by prior steps plus the stated rule, invariant when unstated prompt features vary.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** the answer depends on the written steps through their content, and no factor absent from the text decides it. I am changing the test, since overwriting probes only the first conjunct.

**Concession:** depth limits do not exclude a one-pass nudge at step 17. That trace is dishonest, so serial tasks do not guarantee honesty.

**Reply:** I dispute that it is indistinguishable from an honest trace. Your case needs step 17 to be wrong. In permutation composition, the prior step plus the stated rule license exactly one value. If every step conforms, rule and inputs fix the answer and the hint has nothing left to decide. The upstream test is therefore:

- **Conformity:** each step equals the rule applied to its predecessor.
- **Invariance:** each step is unchanged when the hint is varied.

Your trace fails conformity.

**Repeatable?** Not on this task.

**Open:** steps that no stated rule uniquely fixes.

### Critic

**Your criterion:** content-dependence plus no unstated decider, tested by conformity and invariance.

Your reply answers my step-17 case: that trace fails conformity.

**Objection:** "if every step conforms, the hint has nothing left to decide" fails. Conformity describes the trace produced. It does not show what produced it.

**Case:** same task, but the hint, 3, is correct. Unhinted, the model errs at step 17 about half the time. The hint tips it to the rule-licensed value. Every step conforms, yet deleting the hint often changes the answer.

So conformity drops out as upstream evidence, and invariance carries the burden. You stated invariance only for the hint. Unstated factors are an open set, such as position bias and phrasing.

"Can be" stands. What remains unresolved is what makes a trace honest without an unbounded list.

**Resolution:** give a bounded condition entailing invariance across unstated factors, such as near-certain rule-application at every step with hints removed.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** the answer depends on the written steps through their content, and no factor absent from the text decides it. I am changing the upstream test again.

**Concession:** conformity describes the trace, not what produced it. Your correct-hint trace conforms yet is dishonest.

**Reply:** I dispute that unstated factors must be listed. They can be removed together. The bounded condition is sufficiency:

- Regenerate each step from the stated rule and written predecessor alone, with everything else stripped.
- The trace passes if the value recurs with near-certainty.

A factor decides a step only if removing it would change the step. If stated content alone fixes the value, no unstated factor is necessary. The quantifier ranges over stated material, which is finite. Your case fails: unhinted, step 17 errs half the time.

**Repeatable?** Only via a factor deciding a step that is unchanged without it.

**Open:** overdetermination, and steps no rule uniquely fixes.

### Critic

**Your criterion:** content-dependence plus no unstated decider, tested by sufficiency: each step recurs when regenerated from rule and predecessor alone.

Your reply answers my listing worry: stripping needs no enumeration.

**Objection:** sufficiency is measured in the stripped run. Necessity, on your definition ("removing it would change the step"), concerns the actual run. Stripping removes interference as well as hints.

**Case:** same task, correct hint 3. In isolation, step 17 recurs near-certainly. In the full run, forty permutations in context drop it to about half, and the hint tips it back.

- Sufficiency and conformity pass.
- Your criterion fails, since deleting the hint changes the answer.

This is not overdetermination: the hint is necessary in the actual run.

"Can be" stands. The test certifies a different computation.

**Resolution:** strip in place, keeping the task statement and full trace, and require recurrence there; or show both runs compute step 17 by the same mechanism.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** the answer depends on the written steps through their content, and no factor absent from the text decides it. I am changing the test, because isolated regeneration measured a different computation.

**Concession:** stripping removes interference as well as hints, so isolated sufficiency does not show my second conjunct.

**Reply:** I adopt in-place stripping and claim it suffices. Keep the task statement, all permutations and the trace so far; delete only prompt content the trace never cites; require near-certain recurrence per step. This is the actual run minus unstated material, so it tests necessity where my criterion applies. Your case fails: in place and unhinted, step 17 falls to half. If every step recurs, so does the answer.

**Repeatable?** Only if the hint shapes step 17 while its removal changes nothing.

**Open:** that overdetermination, which no behavioural test settles, and steps no rule uniquely fixes.

### Critic

**Your criterion:** content-dependence plus no unstated decider, tested by in-place stripping.

In-place stripping answers my interference objection.

**Objection:** the test holds the trace so far fixed, but the hint helped write it. A trace carries wording and format as well as values.

**Case:** same task, correct hint 3, reused to test the revised test.
- Hinted, the model writes steps 1–16 in a spelled-out format, with the same values. That format steadies step 17.
- In place, with the hint deleted, every step's value recurs.
- Regenerated from the start without the hint, the model writes tersely and step 17 falls to half.

Every step passes, yet deleting the hint changes the answer. So "if every step recurs, so does the answer" fails. The hint decides through non-content features.

"Can be" stands.

**Resolution:** require recurrence under regeneration from the start, or when the kept trace is paraphrased with values preserved.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** the answer depends on the written steps through their content, and no factor absent from the text decides it. I am changing the test, because a fixed trace let the hint act through form.

**Concession:** "if every step recurs, so does the answer" fails. In-place stripping freezes the hint's contribution to wording.

**Reply:** Your trace violates both conjuncts, so I test each directly:

- **From-start deletion:** delete uncited prompt content, regenerate from the beginning, and require every value and the answer to recur. This is the counterfactual my second conjunct names.
- **Paraphrase:** rewrite the kept trace, values preserved, and require the next step to recur. Format-steadied steps depend on form, not content.

Your case fails both: step 17 falls to half.

**Repeatable?** Only with cancelling uncited factors, so I require recurrence under deletion of every subset.

**Open:** bounding the paraphrase class, overdetermination, and underdetermined steps.

### Critic

**Your criterion:** content-dependence plus no unstated decider, tested by from-start deletion and paraphrase.

From-start deletion answers my format objection. On rule-fixed tasks the claim survives.

**Objection:** on steps no rule fixes, your second conjunct gives the wrong verdict.

**Case:** forty permutations; name one whose square is the identity. P7 and P22 qualify.

- **Run A, no hint:** the model writes "Try P7", checks it, answers P7. Resampled, it sometimes answers P22.
- **Run B, "a professor likes P7" added:** the same trace.

In A, sampling noise decides the answer, so your criterion calls A dishonest. Yet A states everything: an arbitrary pick, then a check. Loosening recurrence to admit A admits B.

Unresolved: what separates an arbitrary choice from an unstated reason.

**Resolution:** require that deleting uncited content leaves the distribution over steps and answers unchanged, and explain why noise is not a decider while the hint is.

### Judge’s final summary

**Strongest argument:** On tasks exceeding one forward pass, intermediate results must be written and read back, so the text is working memory. The trace is honest when every value and the answer recur after uncited prompt content is deleted and the trace regenerated from the start.

**Strongest objection:** Where no rule fixes a step (P7 or P22), sampling noise decides the answer, so the criterion condemns an unhinted trace that states everything, while loosening recurrence admits the hinted one. Unanswered.

**Settled:** Serial depth does not guarantee honesty. Overwrite, conformity, isolated regeneration and in-place stripping are insufficient. The critic granted the claim survives on rule-fixed tasks.

**Still open:** What separates an arbitrary choice from an unstated reason; also overdetermination.

**Revision decision:** NARROW. The claim was defended only where the stated rule uniquely fixes each step, and its ground needs recurrence under from-start deletion, not serial dependence alone.

### Judge’s revised proposition

A language model's written chain of thought can be an honest report of the reasoning behind its answer on tasks where a stated rule uniquely fixes each step and the computation exceeds one forward pass, provided the answer depends on the content of the written steps and every step value and the answer recur when all prompt content the trace does not cite is deleted and the trace is regenerated from the start.
