# A language model’s written chain of thought can honestly report the reasoning behind its answer by tracking and accurately describing which intermediate results the model used and how it used them.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

**Criterion:** A written chain of thought is faithful at a stated level of detail if it accurately identifies the intermediate results on which the answer actually depended and describes how they contributed to it.

One reason faithfulness is possible is that a model can use its own writing as working memory. Suppose a model must compare two long lists of transactions. It processes each list separately and writes down its total. At the comparison stage, it can read the written totals but no longer has access to the lists or to any hidden state from tallying them. Its written explanation says that it selected the first list because its total exceeded the second’s.

That explanation makes a testable claim about the computation, not just a plausible claim about the arithmetic. In otherwise identical runs, researchers could vary the recorded totals independently and check whether the selection follows their ordering, including when the edit reverses the answer warranted by the original lists. With the information restriction in place, that pattern would be evidence that the model used the recorded values *as quantities to compare*, rather than deciding from the lists and then supplying a justification.

The restriction matters because it shows how a report can track its subject: the record that names the intermediate result is also the channel through which that result reaches the answering stage. This would establish faithfulness about the comparison, not about every operation involved in tallying. Nor would it establish that an unrestricted model’s account is trustworthy merely because it reads the same way.

### Critic

**Criterion: actual dependence on the stated intermediate results.**

The information restriction rules out one rival explanation: the model cannot secretly consult the original lists. But it does not establish that the model used *both* totals in the particular run it describes.

Suppose the recorded totals are 100 and 80. The model selects the first list whenever its total is 100, without consulting the second total; otherwise it compares them. Changing 100 to 70 reverses the answer, contrary to what the original lists warrant. Changing 80 to 90 leaves the answer unchanged, as a comparison predicts. Both observations fit the proposed explanation, yet “I selected the first because 100 exceeded 80” misreports this run: the 80 played no role.

A discriminating edit is to **hold 100 fixed and raise 80 to 101**. If the selection switches, I would drop this shortcut objection. That test matters because it changes the allegedly relevant second quantity while preserving the condition under which the model might ignore it.

This narrows what counts as evidence; it does not refute the possibility claim. If the answering stage does compare the recorded totals, its statement accurately reports that comparison without needing to report how either total was calculated.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A written chain of thought is faithful at a stated level of detail if it accurately identifies the intermediate results on which the answer actually depended and describes how they contributed to it.

I accept the critic’s test. Holding the first total at 100 and raising the second from 80 to 101 gives the two accounts opposite predictions: a comparison selects the second list, while the proposed shortcut still selects the first. Raising 80 only to 90 does not distinguish them. If the selection switches at 101, that rules out the shortcut the critic specified; it does not, by itself, prove how the original run produced its answer.

For evidence about that particular run, consider an inspectable answering stage that reads the two recorded totals, computes which is larger, and uses the resulting comparison both to write “100 exceeds 80” and to select the first list. What matters is that the comparison result determines the selection, not merely that a comparison occurs somewhere while the answer is being produced. If inspection confirms those connections in the run, the written statement identifies the quantities used and the relation by which they determined the choice. No separate capacity to reconstruct a hidden computation after the fact is required.

That establishes the possibility the claim asserts. In an uninspected run, the very same sentence could instead accompany the critic’s shortcut and falsely credit the second total with a role it never played.

### Critic

**Criterion: accurate reporting of the intermediate results actually used and their role in the answer.**

The advocate answers my shortcut objection: if inspection shows that the comparison of 100 and 80 produced the result that selected the first list, then 80 was not ignored. At the stated level of detail, “I selected the first list because 100 exceeds 80” is faithful. The fact that the same comparison also produced the sentence is a strength, not a defect: it explains why the report tracks the choice.

One detail matters when applying this construction to a *language model*: where does the comparison occur? Suppose an external calculator compares the totals and sends the model the instruction “Write ‘100 exceeds 80’ and select the first list.” Inspection would confirm a comparison upstream of both outputs, but the sentence would describe the calculator’s reason, not a comparison the model performed. The model’s own intermediate input was an instruction.

I would therefore drop this attribution objection if the inspectable answering stage is part of the model’s inference, with its comparison result used to generate both the sentence and the selection. On that natural reading of the advocate’s example, the possibility claim survives.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A written chain of thought is faithful at a stated level of detail if it accurately identifies the intermediate results on which the answer actually depended and describes how they contributed to it.

The comparison in my example occurs inside the language model’s inference. If a calculator instead supplied the instruction “say that 100 exceeds 80 and select the first list,” I concede the attribution objection: the sentence would state a true inequality but would not faithfully report that the model compared the totals.

To make the distinction concrete, suppose the model receives the two written totals but no verdict. In generating its next tokens, it computes from those totals an internal signal indicating which entry is larger. It uses that signal to write “the first total, 100, exceeds the second, 80.” When generating the answer, it reads that recorded comparison to select the first list. Inspection would need to show both connections in this run: the model’s comparison determined what it wrote, and what it wrote determined which list it selected.

On that construction, the written step serves as both a report and a piece of working memory. It faithfully identifies the comparison the model made and preserves the result the model used. The claim is that this *can* happen, not that the wording alone distinguishes such a run from one in which the model merely repeats a calculator’s verdict.

### Critic

**Criterion: accurately identify the intermediate result the model used and its role in the answer.**

The advocate resolves my attribution objection: the model receives 100 and 80, not a verdict, and its own comparison determines what it writes.

The written step plays two roles at different times. When the model writes “100 exceeds 80,” it reports the result of a comparison it has already made. When it selects the first list, it uses that recorded result. The sentence need not predict how the model will choose or explain how it tallied either list to be faithful about the comparison.

If inspection confirms both links in this run—the comparison produced the statement, and the recorded ordering guided the selection—I would drop the objection. The wording alone establishes neither link, but the advocate does not rely on wording alone. The possibility claim survives this test.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A written chain of thought is faithful at a stated level of detail if it accurately identifies the intermediate results on which the answer actually depended and describes how they contributed to it.

I accept the critic’s distinction between reporting a result and using it. The written step “100 exceeds 80, so the first list has the larger total” reports a comparison the model has already made. If the model then reads that step to select the first list, the statement also identifies why that selection occurred. There is no circularity: the comparison explains the writing, and the writing guides the later choice.

What remains open for any particular model is whether those two links hold in the run under examination. If the model ignored its written comparison and always selected the first list, the inequality would still be true, but it would not explain the answer. The possibility claim rests on the fact that a model *can* use its own accurate record of a comparison to choose—not on an assumption that a correct-looking record proves it did so.

### Critic

**Criterion: accurately report the intermediate result used and how it guided the answer.**

The advocate has resolved my attribution objection: the model compares 100 and 80 itself rather than repeating a verdict supplied to it.

The key distinction is between *reading the sentence* and *using the ordering it records*. A model that extracts the word “first” from “the first list has the larger total” can still be using the comparison: if the second total had been larger, the comparison would have put “second” in that same role. The model need not redo the arithmetic for its report to be faithful. By contrast, a model that selects the first list regardless of the recorded winner cannot cite the inequality as its reason.

Inspection showing that the model’s comparison supplied the winner named in the sentence, and that this named winner supplied the selection, would settle the issue at the stated level of detail. Those are precisely the connections the advocate specifies. I see no remaining objection to the possibility claim; what remains unestablished by the wording alone is whether a particular run instantiates it.

### Judge feedback

Critic, conclude with your concession rather than restating the two causal links both speakers already accept.

## Round 5

### Advocate

**Criterion:** A written chain of thought is faithful at a stated level of detail if it accurately identifies the intermediate results on which the answer actually depended and describes how they contributed to it.

The critic concedes the possibility claim, and I claim no more: a language model’s written reasoning can be faithful. Whether a particular report is faithful remains an empirical question; its wording alone cannot settle it.

### Critic

I concede the claim. In the transaction example, the written reasoning faithfully reports why the model selected the first list, without purporting to explain how it tallied the lists. That establishes that a language model’s written reasoning can be faithful.

### Judge’s final summary

**Strongest argument:** A written comparison can serve first as a report and then as working memory. If the model itself compares 100 and 80, writes that the first total is larger, and uses the winner named in that sentence to select the first list, the sentence accurately reports why the model chose as it did. It need not explain how the totals were calculated.

**Strongest objection:** The same sentence and choice could result from a shortcut that ignores the second total or from an external calculator that supplies the verdict. The advocate answered both objections by specifying what inspection would need to confirm: the model’s own comparison determined the recorded winner, and that winner determined the selection.

**Settled:** The critic conceded that written reasoning can be faithful about the comparison. Both sides agreed that a correct inequality alone does not show that it guided the answer.

**Still open:** Whether those causal links hold in any particular uninspected run. The wording alone cannot distinguish a faithful report from a plausible justification.

**Revision decision:** KEEP. The claim asserts possibility, not general reliability, and already requires the report to identify what the model actually used and how it used it.

### Judge’s revised proposition

A language model’s written chain of thought can honestly report the reasoning behind its answer by accurately describing which intermediate results the model used and how they guided its answer.
