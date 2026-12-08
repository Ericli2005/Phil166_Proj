# No first cause follows from the premise that every event has a cause, but if at least one event occurs and causal chains cannot extend backward indefinitely, then each event has an uncaused source, not necessarily the same source for all events or one that is earliest in time.

moderated · live

Assess the claim on its own terms: whether the conclusion follows from the premise as stated, and what further premises, if any, it would need.

## Round 1

### Advocate

My criterion is entailment: the claim is true if “every event has a cause” allows a case with no first cause, but the added premises rule out any event lacking an uncaused source.

Consider events indexed by all the integers, with each event caused by its predecessor and no other causes. Every event has a cause, yet none is first: whatever index we pick, there is a smaller one. The premise tells us that each event has a predecessor, not that tracing predecessors leads to a beginning.

The added premises change that inference. Take any event. If it had no uncaused source, then every cause reachable by tracing backward from it would itself have a cause; otherwise, that stopping point would be an uncaused source of the event. The chain could therefore be continued backward indefinitely, contrary to the added premise. This requires the prohibition to cover *every* backward causal chain, including one that continues by cycling through the same causes.

There is a qualification about what counts as a cause. If “every event has a cause” is retained, the uncaused source cannot itself be an event. We need not assume a non-event source in advance, but we must allow causes that are not events for the premises to be jointly satisfiable. If only events can cause anything, the premises conflict rather than yielding a substantive first-cause argument.

Finally, a stopping point for one event’s chain need not lie on another’s. Two independent chains could terminate at different sources, and nothing in the premises makes either source temporally earlier than everything else.

### Critic

**Criterion: entailment.** The integer-indexed case establishes the first point. My objection concerns one step in the second: “there is always a next cause to choose” implies “there is an infinite backward chain.” In ordinary mathematics that step is justified by dependent choice, but it is not a matter of logic alone.

To test the step, work in a setting without the axiom of choice where a countable list of nonempty sets has no choice function—that is, no sequence selects one member from every set. Let the events be finite selections from the first \(n\) sets, including the empty selection. Let each one-step extension cause the selection it extends. Every event has a cause: the next set is nonempty. Yet no infinite backward chain exists, since the union of its successive selections would select a member from every set. Thus even the empty selection has no uncaused source. The issue is not a cycle; each extension is strictly longer.

I would drop the objection if ordinary set theory with dependent choice is understood as background. Alternatively, read “cannot extend backward indefinitely” as **well-foundedness**: every nonempty set of causal ancestors has a member with no cause in that set. Applied to an event and all its ancestors, that member has no cause at all, since any cause of it would also belong to the set. On either understanding, the advocate’s qualified conclusion survives.

### Judge feedback

PASS

## Round 2

### Advocate

My criterion is entailment: the claim is true if “every event has a cause” allows a case with no first cause, but the added premises rule out any event lacking an uncaused source.

I concede the critic’s objection to my inference. In the finite-selection example, every selection has an extension, but an infinite chain of extensions would supply the very choice function the example excludes. The distinction is between being able to take one more step from any given point and there being a single sequence that takes infinitely many steps. If “cannot extend backward indefinitely” means only that no such sequence exists, my conclusion does not follow by logic alone.

The claim survives on that reading with dependent choice as a background assumption. Fix an event and consider it together with all its causal ancestors. If none is uncaused, each has a cause in that same set. Dependent choice then yields an infinite backward chain starting at the event, contradicting the premise. This identifies precisely where the assumption does work.

Alternatively, the claim holds without that choice principle if the causal relation is **well-founded**: every nonempty set of causal items contains a member with no cause in the set. The event and all its ancestors form just such a set. A member with no cause inside it cannot have a cause outside it either, since that cause would also be an ancestor.

What follows on either basis is a source *for each event*, not one source for all events or a temporally earliest source. If every event has a cause, an uncaused source must be a non-event; if only events can be causes, the strengthened premises are inconsistent.

### Critic

**Criterion: entailment.** The advocate has answered my choice objection: dependent choice justifies the disputed step, while well-foundedness gives a separate proof that does not need it.

One gap remains in the example offered for the temporal qualification. Two independent chains show that there need not be a *common cause*, but not that there need be no *earliest source*. If their sources occur on Monday and Tuesday, Monday’s source is earliest even though it causes nothing in Tuesday’s chain.

The gap is easy to close. For each positive integer \(n\), place an uncaused non-event source at time \(-2n\) and let it cause exactly one event, at time \(-2n+1\). Let there be no other causal links. Every event has a cause, and tracing any event backward stops after one step. Yet for every source there is an earlier source in a different chain. Thus there is no earliest source, even though every cause temporally precedes its effect.

That resolves the objection: what extends indefinitely into the past is the collection of sources, not any causal chain. The qualified claim survives.

### Judge feedback

PASS

## Round 3

### Advocate

My criterion is entailment: the claim is true if “every event has a cause” allows a case with no first cause, but the added premises rule out any event lacking an uncaused source.

The critic is right: two independent chains rule out a common source in that example, but their sources can still be ranked first and second in time. To show that an earliest source is not entailed, we need a model in which there is none.

The critic’s model supplies it. For each positive integer \(n\), an uncaused non-event source at time \(-2n\) causes one event at time \(-2n+1\), with no other causal links. Every backward causal chain from an event stops after one step. Yet the source indexed by \(n+1\) is earlier than the source indexed by \(n\), so no source is earliest. This works even if every cause must precede its effect: moving to an earlier source in another chain is a step backward in *time*, not a step backward along a *causal link*.

The qualified conclusion is therefore that each event has an uncaused source if causation is well-founded, or if infinite backward causal sequences are excluded and dependent choice is available. Neither version entails a common source or an earliest one.

### Critic

**Criterion: entailment.** The advocate has answered my temporal objection: in the one-step-chain model, every source has an earlier source, but neither is a cause of the other.

One distinction fixes the scope of the conclusion. Suppose an uncaused non-event \(s\) causes event \(a\), and \(a\) alone directly causes event \(b\). Both events have causes, and every backward chain terminates. Does \(b\) have an uncaused source? Yes, if “source” means a causal ancestor: tracing back from \(b\) reaches \(s\). No, if it means an uncaused *direct* cause: \(b\)’s only direct cause is \(a\), which is caused.

The advocate explicitly argues in terms of ancestors, so this case limits the conclusion rather than refuting it. On that reading, the qualified claim survives: well-foundedness suffices, as does the exclusion of infinite backward sequences given dependent choice. Neither a common source nor a temporally earliest one follows.

### Judge feedback

PASS

## Round 4

### Advocate

My criterion is entailment: the claim is true if “every event has a cause” allows a case with no first cause, but the added premises rule out any event lacking an uncaused source.

I use “source” to mean an uncaused causal ancestor, not necessarily a direct cause. In the critic’s case, tracing backward from \(b\) reaches \(a\) and then \(s\). That makes \(s\) a source of \(b\), but it does not add a direct link from \(s\) to \(b\). I concede that the direct-cause reading fails: \(b\)’s only direct cause is itself caused.

The distinction matters to the proof. Under well-foundedness, the set containing \(b\) and all its causal ancestors has a member with no cause in that set. Any cause of that member would also belong to the set, so the member is uncaused. Since \(b\) is an event and every event has a cause, that member is not \(b\) but an ancestor of \(b\). Nothing in the argument fixes how many links separate them. If the premise excludes only infinite backward sequences, the same ancestral conclusion follows given dependent choice, not by logic alone.

### Critic

**Criterion: entailment.** The advocate has answered the direct-cause objection: in \(s\to a\to b\), \(s\) is an uncaused ancestor of \(b\), and no direct link from \(s\) to \(b\) is needed.

One scope condition is essential: the ban on infinite backward chains must apply to **all causal items**, not just events. Suppose there is one event \(e\), caused by a non-event \(s_0\), and each \(s_n\) is caused by another non-event \(s_{n+1}\). Every event has a cause, and there is no infinite chain consisting of events. Yet \(e\) has no uncaused ancestor. Reaching a non-event is not the same as reaching something uncaused.

The advocate’s proof meets this test: it takes *all* ancestors of \(e\), including non-events. On that domain, well-foundedness rules out the example; so does a ban on infinite backward causal sequences, with dependent choice available for the general inference. I therefore have no remaining objection to the qualified claim.

### Judge feedback

PASS

## Round 5

### Advocate

My criterion is entailment: the claim is true if “every event has a cause” allows a case with no first cause, but the added premises rule out any event lacking an uncaused source.

I agree that an event-only restriction is too weak. In the critic’s example, tracing backward from \(e\) leaves the class of events at \(s_0\), but it does not reach a source: \(s_1\) causes \(s_0\), and every further ancestor is caused in turn. “Every event has a cause” implies that an uncaused item cannot be an event; it does not imply that a non-event is uncaused.

The restriction must therefore cover **every causal link traced backward from an event**, even after the chain reaches a non-event. It need not govern chains wholly unrelated to events. Fix an event \(e\) and take the set consisting of \(e\) and all its causal ancestors. If causation is well-founded on that set, the set contains a member with no cause inside it. That member cannot have a cause outside it either: such a cause would itself be an ancestor of \(e\). Since \(e\) has a cause, the uncaused member is an ancestor distinct from \(e\).

Thus well-foundedness on each event’s ancestry suffices. If the restriction instead says only that no infinite backward causal sequence starts at an event, the inference holds given dependent choice. The premise that at least one event occurs makes the conclusion nonvacuous: there is then at least one uncaused source, without any implication that it is shared by all events or earliest in time.

### Critic

**Criterion: entailment.** The advocate has answered my scope objection: tracing causes backward must not stop merely because the next ancestor is a non-event, but chains unrelated to the event do not enter the proof.

One final test distinguishes a **sufficient** premise from a necessary one. Suppose an event \(e\) has two direct causes: an uncaused non-event \(s\), and a non-event \(a_0\) caused by \(a_1\), which is caused by \(a_2\), and so on. Let \(e\) be the only event. Every event then has an uncaused source—\(s\) causes \(e\)—even though an infinite backward chain starts at \(e\). Having a source on one branch does not require every branch to terminate.

This is not a counterexample to the advocate’s inference. The advocate says that well-foundedness on each event’s ancestry *suffices*, not that it is necessary. On that reading, I have no remaining objection: the original causal premise alone does not entail a first cause, and the strengthened premises, as qualified, entail an uncaused ancestor for each event without entailing a common or temporally earliest source.

### Judge’s final summary

### Strongest argument
Events indexed by the integers, each caused only by its predecessor, show that every event can have a cause without there being a first cause. Well-foundedness changes the result: the set containing an event and all its causal ancestors then has a member with no cause in that set. Any cause of that member would also belong to the set, so the member is uncaused.

### Strongest objection
Having one more cause at every step does not, by logic alone, yield an infinite backward sequence. In the critic’s example, every finite selection can be extended, but an infinite sequence of extensions would produce a choice function that the example excludes. The advocate conceded the gap and answered it: dependent choice licenses the inference, while well-foundedness gives a proof that does not require it.

### Settled
The source is an ancestor, not necessarily a direct cause. Since every event is caused, an uncaused source must be a non-event; tracing causes cannot stop merely upon reaching a non-event. One event suffices to make the conclusion nonvacuous. Independent one-step chains whose sources occur ever earlier show that neither a shared source nor an earliest source follows. Well-foundedness is sufficient, not necessary: one branch can supply a source while another continues indefinitely.

### Still open
No substantive objection remained. The original wording leaves unspecified which meaning of “cannot extend backward indefinitely” is intended.

### Revision decision
NARROW. Retain the negative answer to the original question, but state the sufficient condition precisely: each event has an uncaused ancestor if its full ancestry is well-founded, or if infinite backward causal sequences from it are excluded and dependent choice is available.

### Judge’s revised proposition

The fact that every event has a cause does not entail a first cause, but if at least one event occurs and each event’s full causal ancestry is well-founded, or equivalently under dependent choice if no infinite backward causal sequence starts from any event, then each event has an uncaused ancestor that is not itself an event, without implying that all events share a source or that any source is earliest in time.
