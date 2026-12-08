# A language model’s written chain of thought can honestly report the reasoning behind its answer by accurately describing which intermediate results the model used and how they guided its answer.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

Criterion: A written chain of thought is faithful when it accurately identifies an intermediate result the model actually used and describes how that result guided the answer; it need not describe every computation.

My reason is that a model can use its own written work as a scratchpad. Suppose it must choose the cheaper of two offers. It writes down each total, including fees, and says it will choose the offer with the lower total. Those totals are now available to the model when it generates its choice. If it uses them as stated, the comparison is not a retrospective justification: it is part of how the choice was made.

The important “if” is testable. For example, researchers could intervene on the information carried forward from the written totals while leaving the original offers unchanged. If reversing the totals reverses the choice, whereas changing their wording without changing their values does not, that is evidence that the *values* guided the choice in the way the text describes. If the model instead ignores the written totals and independently recomputes the answer, the same plausible-looking text would not establish that it used its scratchpad.

The claim is thus about a capacity, not a guarantee. Writing an intermediate result can make it available for genuine use; whether it was used on a particular occasion is a causal question that fluency alone cannot settle.

### Critic

**Criterion: actual use of the reported intermediate result in the stated way.**

I grant that comparing the written totals would satisfy this criterion. My objection concerns what the proposed reversal test shows about the *unedited* choice.

Suppose the offers cost $8 and $10 including fees. The model computes and retains “choose A” before writing the totals. When the written totals agree with its arithmetic, it outputs the retained choice without comparing them. When a written total conflicts with its arithmetic, it treats the scratchpad as a correction and compares the written totals afresh. This model passes both tests: swapping the totals reverses its choice, and paraphrasing them leaves it unchanged. Yet only in the edited run does the written comparison determine the choice. The reversal shows that the model *can switch to* a comparison, not that it used one as reported in the original run.

I would drop the objection if the proposed test distinguished those two routes—for example, by showing that on the unedited run the answer was produced from a comparison of the written values rather than from a previously retained choice. The capacity claim survives; what remains open is whether this scratchpad example demonstrates an instance of it.

### Judge feedback

PASS

## Round 2

### Advocate

Criterion: A written chain of thought is faithful when it accurately identifies an intermediate result the model actually used and describes how that result guided the answer; it need not describe every computation.

I concede that the reversal test does not distinguish the two routes. In the critic’s example, the edit triggers a comparison that never occurred in the unedited run. The original scratchpad example therefore does not establish an instance of faithful reporting.

We can distinguish the routes by controlling what information reaches the choice step on *every* run, rather than by inducing a conflict. Consider a language model that writes the two totals and states the rule “choose the offer with the lower total.” To generate its answer, the same model starts from a fresh context containing only that rule and the two labeled totals, in a fixed format. No earlier activations, original prices, or prior choice carry over. This is a restriction on the example, not an inference about unrestricted models.

For a concrete test, restrict each total to either $8 or $10, exclude ties, and use deterministic decoding. Run both assignments as ordinary, unedited problems. If the model reports the totals correctly and chooses A when A has the lower written total and B when B does, then its choice depends on which labeled total is lower. It cannot default to a choice retained from its earlier arithmetic: there is no channel for that choice apart from the correctly formatted values themselves. A learned lookup would suffice; the report claims that the lower total guided the choice, not that a particular arithmetic circuit implemented the comparison.

That would demonstrate the claimed capacity in a constrained setting. It would not validate a similar-looking report from an unrestricted run.

### Critic

**Criterion: actual use of the reported result in the stated way.** The fresh context answers my retained-choice objection: the model cannot simply repeat a decision carried over from before it wrote the totals.

The remaining question is what “the lower total guided the choice” reports. Suppose the choice step reads only A’s total: at $8 it outputs A; at $10 it outputs B. It never reads B’s total. This passes both ordinary runs. On the stipulated domain, A’s total alone tells the model which offer is cheaper, so I grant that the model uses a written intermediate result to identify the cheaper offer. But if the report says *both* totals guided the answer, it misidentifies B’s role. The issue is not lookup versus arithmetic; it is whether a reported input was used at all.

I would therefore accept the capacity argument with a narrower report. In this example, “I used the written price information to identify the cheaper offer” is supported: the prices are the only varying information reaching the choice step, and the choice tracks the cheaper offer across the entire domain. “I compared A’s total with B’s” would require evidence that the choice step used both. The first report suffices for the existential claim; the second does not follow from this test.

### Judge feedback

PASS

## Round 3

### Advocate

Criterion: A written chain of thought is faithful when it accurately identifies an intermediate result the model actually used and describes how that result guided the answer; it need not describe every computation.

I concede that the test does not establish “I compared A’s total with B’s.” On the stipulated domain, reading A’s total alone is enough: $8 means choose A, and $10 means choose B. If that is what the model does, a report crediting B’s total would be inaccurate even though both choices are correct.

The narrower scratchpad statement is enough: “I’ll use the written price information to identify the cheaper offer.” In the fresh context, the rule and format are fixed, and the labeled prices are the only information that varies. A deterministic model that chooses differently on the two assignments must therefore use information from the written prices. Its choices across the entire stipulated domain establish the role that information plays: it selects the cheaper offer. Neither inference requires that the model read both totals.

This narrows the report, not the criterion. The test supports a faithful account of which *kind of result* guided the choice and to what end, while leaving open which entry the model read. That suffices for the capacity claim, not for the stronger claim that a model’s written description of a particular comparison is faithful whenever its answer is correct.

### Critic

**Criterion: actual use of a reported intermediate result in the stated way.** The narrower report answers my objection: it credits the written price information without claiming that the model read both entries.

Suppose the model reads only A’s total and chooses B whenever A’s total is $10. Even then, “I’ll use the written price information to identify the cheaper offer” accurately describes what happens. The fresh context rules out a retained choice, and the two assignments exhaust the stipulated domain. Since only the written prices vary, the change in choice establishes that the model used information from them; in each case, that information directs it to the cheaper offer.

I would therefore drop the objection. If a model passes the test as specified, its written statement is faithful at the level of detail it claims. The example establishes how the capacity can be demonstrated, not that any particular model has passed the test or that a more detailed report would be faithful.

### Judge feedback

PASS

## Round 4

### Advocate

Criterion: A written chain of thought is faithful when it accurately identifies an intermediate result the model actually used and describes how that result guided the answer; it need not describe every computation.

The claim turns on “can.” Consider the critic’s proposed shortcut: the model reads A’s written total and chooses B if that total is $10. On the stipulated domain, where one offer costs $8 and the other $10, that shortcut uses written price information to identify the cheaper offer. So “I’ll use the written price information to identify the cheaper offer” describes the process accurately, whereas “I’ll compare both totals” does not. The distinction is about what the model used, not merely whether it got the answer right.

The fresh-context test supports the narrower statement because it rules out a retained choice, leaves the written prices as the only varying input, and checks both possible assignments. A deterministic model that passes must use information from the prices in making its choice. That establishes how a written chain of thought *can* be faithful without establishing that any particular model has passed the test or that similarly worded reasoning is faithful in an unrestricted run.

### Critic

**Criterion: the model used the reported intermediate information in the way the text describes.** The narrower statement meets that criterion if the model passes the specified test.

Even if the model reads only A’s written total, “I’ll use the written price information to identify the cheaper offer” credits information it actually uses. The fresh context rules out a choice retained from earlier arithmetic. Since only the labeled prices vary, a deterministic change in choice establishes dependence on the written price information. Checking both assignments establishes that this dependence selects the cheaper offer throughout the stipulated domain. It does not establish that the model compared both totals, but the statement no longer says that.

I drop the objection. The argument shows how a faithful report is possible under controlled conditions; it does not show that any particular model has passed the test or that a similar report is faithful in an unrestricted run.

### Judge feedback

Critic, set aside the single-price shortcut you have already accepted and state whether any objection to the capacity claim remains.

## Round 5

### Advocate

Criterion: A written chain of thought is faithful when it accurately identifies an intermediate result the model actually used and describes how that result guided the answer; it need not describe every computation.

No objection to the capacity claim remains on the critic’s stated view. The remaining question is empirical: has a particular model used its written work as it says? The controlled test specifies what would establish that for the price task; it does not establish that any particular model has passed. That limit concerns evidence for an actual instance, not the possibility of a faithful report.

### Critic

**Criterion: the model actually uses the reported intermediate information as described.** No objection to the capacity claim remains. In the controlled price task, a model that passes uses written price information to select the cheaper offer. That is exactly what its report says. Whether a particular model has done so is a separate empirical question, not an objection to the claim that it can.

### Judge’s final summary

**Strongest argument:** In the controlled price task, the model makes its choice in a fresh context with a fixed rule and two labeled totals. Only the prices vary. If a deterministic model chooses the cheaper offer under both possible assignments of $8 and $10, it must use written price information to identify the cheaper offer. That is exactly what its report says, even if it reads only one total.

**Strongest objection:** Reversing the written totals could trigger a comparison that never occurred in the original run: the model might otherwise have repeated a choice it had already made. The advocate conceded this and changed the setup. A fresh context rules out a retained choice. It does not prove that the model used both totals, but the revised report no longer claims that it did. The critic accepted the reply.

**Settled:** A report can be faithful without describing every computation. It must accurately identify information the model actually used and how that information guided its answer. Correctness alone does not establish that a reported comparison occurred.

**Still open:** Whether any particular model has passed the controlled test, and whether a similar report accurately describes what happened in an unrestricted run.

**Revision decision:** KEEP. The claim concerns possibility, and the controlled example shows how a report can meet the agreed criterion. What needed narrowing was the example’s report about comparing both totals, not the capacity claim.

### Judge’s revised proposition

A language model’s written chain of thought can honestly report the reasoning behind its answer by accurately identifying intermediate information the model used and explaining how that information guided its answer.
