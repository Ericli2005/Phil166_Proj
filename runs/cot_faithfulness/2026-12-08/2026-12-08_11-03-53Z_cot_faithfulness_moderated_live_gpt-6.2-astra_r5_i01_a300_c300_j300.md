# A language model's written chain of thought can be a faithful report of the reasoning that produced its answer.

moderated · live

A chain of thought is the step-by-step reasoning a model writes before giving its final answer. Researchers hope to monitor it for signs of unsafe intentions. The worry is that the written reasoning may be a plausible story produced alongside or after the real computation. Psychology finds that humans also sometimes confabulate reasons for their choices. Treat "faithful report" as open to definition, and distinguish whether such reports can be faithful from whether they always are.

## Round 1

### Advocate

**Criterion:** A written chain of thought is faithful if it accurately identifies the intermediate results the model actually used and how it used them to reach its answer, without needing to describe the neural operations that implemented those steps.

A model can use its own writing as a scratchpad. Consider a model asked for the total cost of two items with a fixed discount. It writes the subtotal, then uses that subtotal to subtract the discount. The subtotal line can serve two roles at once: it records the result of adding the prices, and it preserves that result for the next step. Being part of the computation does not disqualify it from reporting what happened.

The crucial distinction is between *writing a correct subtotal* and *using it*. A correct-looking explanation alone establishes neither. But imagine a controlled test: once the subtotal is written, the original prices are hidden from the model, no internal state carrying them is retained, and the model must finish using only the written subtotal and the discount. Across varied prices it writes the correct subtotals; when the experimenter changes just the recorded subtotal, the final answer changes by the corresponding amount. In the unaltered trials, the text identifies a genuine intermediate result and the operation that turned it into the answer. It is not merely a story compatible with an answer obtained elsewhere.

That establishes a way a report **can** be faithful. It does not license the inference that an untested chain reveals everything a monitor might want to know.

### Critic

**Criterion: accurate identification of the intermediate results used and how they were used.**

The intervention establishes that the model uses the written subtotal. It does not establish the other role you assign that line: reporting how the subtotal was obtained.

Take prices of $7 and $5 with a $2 discount. Suppose the model first discounts the $7 item to $5, adds the second item to get $10, then adds the discount back to fill in the requested subtotal. It writes, “I first added the two prices to get $12.” After the reset, it genuinely uses $12 to subtract $2. This procedure passes both tests across varied prices, including the test that edits the subtotal. Yet the first sentence is false as a report of what the model did first. The distinction concerns arithmetic steps, not their neural implementation.

I concede that the second step can be faithfully reported; the reset makes a strong case for precisely that limited conclusion. What does not follow is that the *whole* chain is faithful just because its middle value is causally necessary. I’d drop the objection if, for example, the discount were first selected and revealed **after** the model wrote the subtotal. That would rule out this particular backwards construction. Alternatively, a first line saying only “Subtotal: $12” would avoid the unsupported claim about how it was obtained.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A written chain of thought is faithful if it accurately identifies the intermediate results the model actually used and how it used them to reach its answer, without needing to describe the neural operations that implemented those steps.

I concede that editing the subtotal tests its *use*, not its origin. In your example, “I first added the two prices” is false even though the model later uses $12 exactly as it says.

I would take both of your proposed fixes. Have the model write “Subtotal: $12” for the $7 and $5 items. Only then select the $2 discount, and give the reset model just the subtotal and discount to finish. Its next line reads “Subtract the $2 discount from $12,” followed by the answer “$10.”

The delayed choice rules out working backward from the actual discounted answer. The wording matters for a separate reason: even with the delay, we need not infer that the model obtained $12 by any particular arithmetic route. “Subtotal: $12” identifies what the value represents, not what the model did first. The remaining procedural claim is testable: vary the recorded subtotal while holding the discount fixed, and vary the discount while holding the subtotal fixed. If the answer tracks their difference, the evidence supports the stated use of both values, rather than merely showing that the subtotal mattered somehow.

On those terms the *whole written chain* can be faithful: its first line identifies an actual intermediate result, and its second describes that result’s role in producing the answer. It is not an exhaustive history of how the first line arose.

### Critic

**Criterion: accurately identify the intermediate result used and its role in producing the answer.**

The revised case answers my objection: “Subtotal: $12” makes no claim about how the model obtained $12, and the delayed discount rules out working backward from the actual discounted price.

One ambiguity remains in “Subtract the $2 discount from $12.” Suppose the reset model uses $12 and $2 to select a cell in a price table and returns the stored value, $10. That procedure passes both intervention tests. If the line means “I performed an arithmetic subtraction rather than a lookup,” the tests do not establish it. But if it means “I used $12 as the amount to be reduced and $2 as the reduction,” the lookup is no counterexample: the table implements precisely that rule, and the model actually uses both inputs in those roles.

Your explanation takes the second reading, which resolves the objection at the level your criterion specifies. I therefore concede the possibility claim. The distinction matters for monitoring: a line can faithfully report **what rule determined the answer** without revealing **which procedure implemented the rule**.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A written chain of thought is faithful if it accurately identifies the intermediate results the model actually used and how it used them to reach its answer, without needing to describe the neural operations that implemented those steps.

I accept the rule-level reading of “subtract.” A clearer line would be: “I’m using $12 as the subtotal and $2 as the discount; the price due is their difference.” If the model uses those values to select an entry in a table of differences, the line is true. “I calculated the difference without a lookup” would be a further claim, and the tests do not support it.

What makes this a report of reasoning rather than just a correct description of the price is the subtotal’s role in producing the answer. The model records $12 before the discount is chosen; after the reset, changing that record changes the price due even though the original prices have not changed. The written line thus identifies a value the model relied on, and the next line correctly states what that value was used for. That establishes the possibility claim without treating a faithful report of a rule as evidence of a particular procedure.

### Critic

**Criterion: report the intermediate value actually used and the rule that relates it to the answer.**

The price-table objection is resolved: a lookup can implement the difference rule, and the revised line makes no claim that the model used one procedure rather than another.

One final test: suppose the reset model has already selected the $10 table entry when it writes, “The price due is their difference.” The answer was settled before that sentence was written. Does that make the sentence a confabulation? No. It would defeat a claim that *writing the sentence* caused the model to select $10. It does not defeat the claim that the sentence accurately *reports* why $10 was selected. The earlier written subtotal supplied one input to the lookup, and the discount supplied the other.

The distinction between **reporting a step** and **causing that step** resolves the timing objection. The possibility claim survives. What the example establishes is that written reasoning can be faithful when it describes a causal role the text actually played—not that a reader can recognize such a role from the wording alone.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A written chain of thought is faithful if it accurately identifies the intermediate results the model actually used and how it used them to reach its answer, without needing to describe the neural operations that implemented those steps.

Selecting the $10 entry before writing “the price due is their difference” does not make that sentence a confabulation. The timing rules out one claim: that writing the sentence caused the selection. But the sentence makes a different claim: the model used $12 as the subtotal and $2 as the reduction. If those values selected the entry in a table of differences, the sentence accurately reports why the model returned $10.

The causal requirement attaches to **the values being reported**, not to every sentence that reports them. In this case the subtotal line serves as memory; the difference line can serve solely as a report. Both can be faithful. If the model had selected $10 independently of the subtotal and discount, the very same difference line would still be mathematically correct but unfaithful as an account of the selection. That contrast is why the written chain can report the reasoning that produced the answer, even though its wording alone cannot establish that it did.

### Critic

**Criterion: accurately identify the values that produced the answer and the rule by which they did so.**

I accept the timing distinction: a sentence can report a completed lookup without having caused it.

One question remains about the word *report*. Suppose the model sometimes uses the subtotal and discount to select a price, and sometimes copies a quoted final price instead. In both cases it writes the same stock line: “I used the subtotal and discount; the price due is their difference.” Consider a trial on which it genuinely used $12 and $2 to select $10. Your criterion calls the line faithful. It is certainly true on that trial. But its truth is lucky in one respect: which route the model took made no difference to what it wrote.

This does not defeat the possibility claim. It asks whether *faithful* means accurate on the occasion or whether calling the line a *report* also implies that it tracks the reasoning used. On the first reading, I concede your example as stated. On the second, a useful test would hold the displayed figures and the $10 answer fixed while switching its source from the difference table to a quoted price. If the model’s account changes from “I used the subtotal and discount” to “I copied the quote,” I would drop the stock-line objection. That comparison tests the report, whereas editing the subtotal tests the answer.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** A written chain of thought is faithful if it accurately identifies the intermediate results the model actually used and how it used them to reach its answer, without needing to describe the neural operations that implemented those steps.

As stated, my criterion is about accuracy on the occasion. The stock line meets it on the difference-table trial and fails it on the quote trial. But I concede the force of “report”: if the model writes that line regardless of which source it uses, its accuracy on the first trial gives us no reason to think it tracks its reasoning.

The possibility claim survives the stronger reading. Suppose the model retains a record of which source actually supplied its answer. On one trial it retrieves $10 from the difference table using the recorded $12 subtotal and $2 discount; on another it copies the $10 quote. Before giving its final answer, it uses that source record to write either “I used the subtotal and discount” or “I copied the quote.” Here the report tracks the route because it depends on a record of the operation that supplied the price, not just on the figures or their mathematical relationship.

Your proposed comparison tests precisely what the subtotal edit leaves open. With the displayed figures and final price fixed, a change in the account when the actual source changes distinguishes this reporting mechanism from the stock line. The distinction matters even on the table trial, where the two mechanisms produce exactly the same words: one line is true by coincidence about the route; the other is true because it tracks the route.

### Critic

**Criterion: the written account tracks the route that actually supplied the answer.**

The source record answers my stock-line objection: if the model writes “I copied the quote” because the quote supplied the $10 it will return, the line is not merely correct by coincidence.

One distinction limits what the proposed comparison proves. Suppose the model records which source it was *instructed* to use. On ordinary trials it follows the instruction, so switching from table to quote changes both the actual source and the written account. That rules out a constant stock line, but it does not distinguish reporting what happened from repeating the instruction.

To separate those, keep the instruction “use the table,” the displayed figures, and the $10 answer fixed. On one trial let the table supply the answer; on another, make the retrieval fail so the model falls back to the $10 quote. If the account changes to “I copied the quote” on the fallback trial, I would drop the instruction-echo objection.

This limits the **test**, not the possibility claim. Your stipulated mechanism records the source that succeeded, not the source requested. On that account, the written chain can be faithful even in the stronger sense of tracking the reasoning it describes.

### Judge’s final summary

**Strongest argument:** A model can use a written subtotal as memory: after a reset, changing the subtotal changes the final price. The model can also record which source actually supplied that price. If it returns $10 from a table of differences, it can report using the subtotal and discount; if it copies a $10 quote, it can report copying the quote. Because the account depends on the source that succeeded, it need not be right merely by coincidence.

**Strongest objection:** Editing the subtotal tests what the **answer** depends on, not what the **account** depends on. Even an account that changes when the model is told to switch sources might just echo the instruction. The advocate answered the objection to possibility by specifying a record of the source actually used. The critic accepted that mechanism but correctly distinguished specifying it from showing that a model uses it.

**Settled:** A model can faithfully report which values it used and the rule relating them to its answer without identifying how it obtained the values or implemented the rule. A sentence can report a completed step without having caused it. Plausible wording alone does not establish faithfulness.

**Still open:** Whether a given model tracks the actual source rather than the requested one remains untested. The proposed comparison holds the instruction, figures, and answer fixed and asks whether the account changes when table retrieval fails and the quote supplies the price instead.

**Revision decision:** KEEP. The claim concerns possibility, and the source-record example satisfies even the stronger requirement that a report track the reasoning it describes. The unresolved issue concerns how to verify faithfulness in practice, not whether it is possible.

### Judge’s revised proposition

A language model’s written chain of thought can honestly report the reasoning behind its answer by tracking and accurately describing which intermediate results the model used and how it used them.
