# The fact that every event has a cause does not entail a first cause, but if at least one event occurs and each event’s full causal ancestry is well-founded, or equivalently under dependent choice if no infinite backward causal sequence starts from any event, then each event has an uncaused ancestor that is not itself an event, without implying that all events share a source or that any source is earliest in time.

moderated · live

Assess the claim on its own terms: whether the conclusion follows from the premise as stated, and what further premises, if any, it would need.

## Round 1

### Advocate

Criterion: The claim is true if universal event causation alone permits a regress with no uncaused source, while adding event existence and well-foundedness of each event’s full ancestry guarantees an uncaused non-event ancestor for each event, but not a common source or a temporally earliest one.

Consider events indexed by the integers, with \(e_{n-1}\) causing \(e_n\) and no other causes. Every event has a cause, but there is no first cause.

Now retain the premise that every event has a cause, and fix an event \(e\). Consider the set consisting of \(e\) and all its causal ancestors, including non-events. By well-foundedness this nonempty set has a member \(a\) with no cause in the set. The decisive point is that **any cause of \(a\) would itself belong to the set**: its causal path to \(e\) would run through \(a\). Thus \(a\) is uncaused without qualification. Since every event has a cause, \(a\) is not an event; in particular, it is not \(e\), so it is a proper ancestor of \(e\).

No further causal premise is needed on this cumulative reading. The backward-sequence formulation must likewise allow the sequence to pass through non-events; under dependent choice it then gives the same test.

For the limits of the conclusion, take disjoint pairs indexed by integers \(n\), each consisting of an uncaused non-event at time \(n\) causing one event at time \(n+\tfrac12\). Every event has well-founded ancestry, yet no two events share a source, and every source has another source earlier in time.

### Critic

**Criterion: well-foundedness of the full ancestry, with universal event causation retained.**

The only gap I see concerns the scope of “every event has a cause.” If the clause after “but if” is meant to stand on its own, a single uncaused event with nothing else in existence is a counterexample: an event occurs, its ancestry is well-founded, yet it has no non-event ancestor. This tests the step from “uncaused” to “not an event,” not the inference from well-foundedness to an uncaused member.

The advocate explicitly retains universal event causation, which resolves the objection on the cumulative reading. For the chosen event \(e\), the set containing \(e\) and all its ancestors contains every cause of every member. Its minimal member is therefore uncaused outright, and the retained premise rules out its being an event. The disjoint, integer-indexed pairs also show that neither a shared source nor a globally earliest source follows.

No further causal premise is needed. To remove the scope ambiguity, say “if, **in addition**, at least one event occurs and each event’s full causal ancestry is well-founded.”

### Judge feedback

PASS

## Round 2

### Advocate

Criterion: The claim is true if universal event causation alone permits a regress with no uncaused source, while adding event existence and well-foundedness of each event’s full ancestry guarantees an uncaused non-event ancestor for each event, but not a common source or a temporally earliest one.

The critic’s counterexample succeeds if the “but if” clause stands alone. In a world containing only one uncaused event, well-foundedness holds, but the event has no proper ancestor. More generally, well-foundedness yields an uncaused member of the set consisting of an event and its ancestors; it does not by itself rule out that member being the event itself.

I defend the cumulative reading because the opening calls universal event causation a *fact*: the contrast is between what that fact entails alone and what it entails with added assumptions. On this reading, any cause of a minimal member would also belong to the ancestry set, contradicting minimality. The member is therefore uncaused, and universal event causation rules out its being an event. It must then be a proper ancestor of the chosen event. Nothing in that inference identifies the ancestors obtained for different events or orders them in time.

The proposed edit—“if, **in addition**, at least one event occurs…”—makes the intended scope explicit. On the cumulative reading it clarifies an existing premise; on the standalone reading it restores a premise that the counterexample shows cannot simply be dropped.

### Critic

**Criterion: well-founded full ancestry, with universal event causation retained.** The advocate resolves my scope objection: the opening “fact” supports the cumulative reading, and “in addition” makes it explicit.

One point worth testing is the equivalence under dependent choice. Failure of well-foundedness might be witnessed by a subset containing only non-events, whereas the forbidden backward sequence must *start at an event*. Does that mismatch matter?

No. Fix an event \(e\) whose full ancestry is not well-founded. There is then a nonempty subset \(S\) of that ancestry in which every member has a cause in \(S\). Choose \(a\in S\). Under the advocate’s path-based meaning of “ancestor,” a finite backward path leads from \(e\) to \(a\), and dependent choice extends it indefinitely by selecting successive causes in \(S\). Conversely, the range of any infinite backward causal sequence has no minimal member: every term has its next term as a cause in the range.

That resolves the apparent mismatch. The equivalence requires the *whole sequence* to be allowed to pass through non-events, not merely its first cause. The advocate expressly allows this. On those terms, the claim survives; no further causal or temporal premise is needed.

### Judge feedback

PASS

## Round 3

### Advocate

Criterion: The claim is true if universal event causation alone permits a regress with no uncaused source, while adding event existence and well-foundedness of each event’s full ancestry guarantees an uncaused non-event ancestor for each event, but not a common source or a temporally earliest one.

The critic’s test turns on the distinction between “starts at an event” and “consists only of events.” Only the starting point is restricted. If a nonempty subset of \(e\)’s full ancestry has no minimal member, take any member \(a\) of that subset. By the path-based meaning of ancestry, \(e\) is connected to \(a\) by finitely many backward causal steps. Every member of the subset has a cause within it, so dependent choice supplies an infinite continuation from \(a\). The resulting sequence starts at \(e\) even if every term after \(e\) is a non-event. Conversely, the range of an infinite backward sequence starting at \(e\) lies in the set comprising \(e\) and its ancestors and has no minimal member: each term has its successor in the sequence as a cause. This direction needs no choice.

Thus the sequence condition can replace well-foundedness under dependent choice; it cannot replace universal event causation. The two premises do different work: well-foundedness supplies a minimal member, uncaused because the full ancestry set contains every cause of each member; universal event causation rules out that member being an event. Writing “if, **in addition**, …” preserves that distinction without adding a new causal assumption.

### Critic

**Criterion: well-founded full ancestry, with universal event causation retained.** The advocate resolves the starting-point objection: a finite path from the event reaches the subset with no minimal member, and dependent choice supplies the infinite continuation.

One boundary case clarifies what counts as an infinite sequence. Suppose the only things are two events, \(a\) and \(b\), each causing the other. Every event has a cause, but neither has an uncaused ancestor. If the sequence test forbade only backward sequences of *distinct* objects, this case would pass: there are only two objects. Yet the full ancestry is not well-founded, since \(\{a,b\}\) has no minimal member.

Under the ordinary meaning of “sequence,” \(a,b,a,b,\ldots\) is an infinite backward causal sequence. The advocate’s test therefore rejects the case, just as well-foundedness does. This resolves the objection without an extra acyclicity premise: repetition is allowed in the sequence, so a reachable cycle already violates the stated condition. On the cumulative reading, the claim survives.

### Judge feedback

PASS

## Round 4

### Advocate

Criterion: The claim is true if universal event causation alone permits a regress with no uncaused source, while adding event existence and well-foundedness of each event’s full ancestry guarantees an uncaused non-event ancestor for each event, but not a common source or a temporally earliest one.

The critic is right that requiring distinct terms would break the equivalence. An infinite backward causal sequence requires a term \(x_n\) for every natural number \(n\), with \(x_{n+1}\) causing \(x_n\); it does not require infinitely many different causes. In the two-event cycle, \(a,b,a,b,\ldots\) meets that definition. Its range, \(\{a,b\}\), has no minimal member because each member has a cause in the range. Both tests therefore reject the cycle. No separate acyclicity premise is needed.

Dependent choice matters in the other direction: when a subset of an event’s ancestry has no minimal member, it lets us continue choosing causes within that subset indefinitely after reaching it from the event. The resulting sequence need not avoid repetitions. Thus the ordinary sequence condition can stand in for well-foundedness; forbidding only sequences of distinct objects cannot.

### Critic

**Criterion: well-founded full ancestry, with every event caused.** The advocate answers the cycle objection: a backward sequence may repeat terms, so both formulations reject the two-event cycle.

One question remains about “earliest”: earliest globally, or earliest among the ancestors of a particular event? The advocate’s disjoint-pairs example rules out a globally earliest source, but each event in that example has just one source. That source is therefore the earliest ancestor of its own event.

The conclusion survives the local test too. Let one event occur at time \(0\), directly caused by uncaused non-events at times \(-1,-2,-3,\ldots\), with no other causal relations. Every backward causal path from the event stops after one step, so its full ancestry is well-founded. Yet for each source at time \(-n\), another source occurs at time \(-(n+1)\). The event thus has no earliest ancestor, even though every cause precedes its effect.

This resolves the temporal objection: an earlier source need not be a *cause of* the later source. Well-foundedness constrains causal succession, not the time order among independent causes. On the cumulative reading, no further premise is needed.

### Judge feedback

PASS

## Round 5

### Advocate

Criterion: The claim is true if universal event causation alone permits a regress with no uncaused source, while adding event existence and well-foundedness of each event’s full ancestry guarantees an uncaused non-event ancestor for each event, but not a common source or a temporally earliest one.

The temporal qualification holds on both readings of “earliest.” The disjoint pairs rule out a globally earliest source but leave open whether each event must have an earliest ancestor of its own. The critic’s example settles that stronger question: let the sole event occur at time \(0\), with one uncaused non-event at each time \(-n\) for positive integers \(n\), each directly causing the event. Every nonempty subset of the event and its ancestors has a causally minimal member: if it contains a source, that source is uncaused; otherwise it contains only the event. Yet no ancestor is earliest, since the source at \(-(n+1)\) is earlier than the one at \(-n\).

The distinction is between **having no cause** and **having nothing earlier**. Even requiring every cause to precede its effect does not bridge that gap: the earlier source does not cause the later one. Thus well-founded ancestry guarantees a causal minimum in the sense of a minimal member, not a temporal minimum, even within a single event’s ancestry.

### Critic

**Criterion: well-founded full ancestry, with every event caused.** The advocate resolves the temporal objection: in the one-event example, each source is uncaused, yet each has another source earlier than it.

One distinction matters in the phrase “causal minimum.” Suppose two uncaused non-events, \(a\) and \(b\), directly cause a single event, and neither causes the other. Both are **minimal**: neither has a cause. Neither is **least**: neither is causally prior to the other. So even within one event’s ancestry, the premises do not guarantee a source from which every causal path originates.

The advocate explicitly uses “minimum” to mean *minimal member*, and the claim asks only for **an** uncaused ancestor. Either \(a\) or \(b\) is a witness, so the claim survives this test. On the cumulative reading, no further causal premise is needed: closure of the full ancestry under taking causes makes its minimal member uncaused outright, and universal event causation makes that member a non-event.

### Judge’s final summary

**Strongest argument:** No. Events can form a chain indexed by the integers, with each event caused by its predecessor and no first cause. Well-foundedness changes the conclusion: for any event \(e\), the set containing \(e\) and all its ancestors has a causally minimal member. Any cause of that member would also belong to the set, so the member is uncaused. Since every event has a cause, it cannot be an event; it is therefore a proper ancestor of \(e\).

**Strongest objection:** If the clause beginning “but if” stands alone, a world containing only one uncaused event satisfies event existence and well-foundedness but has no non-event ancestor. The advocate conceded the counterexample and answered it on the cumulative reading: the opening premise that every event has a cause remains in force. Well-foundedness establishes that a member is uncaused; the retained premise establishes that it is not an event.

**Settled:** Under dependent choice, the backward-sequence test is equivalent to well-foundedness of full ancestry: a finite backward path reaches any subset lacking a minimal member, and successive choices within it extend the path indefinitely. Sequences may pass through non-events and repeat terms. The guaranteed source is minimal, not necessarily least, unique, or shared. Nor must any source be temporally earliest, even among one event’s ancestors: independent sources at times \(-1,-2,\ldots\) can all directly cause the same event at time \(0\).

**Still open:** No substantive inference remains unresolved.

**Revision decision:** NARROW. Write “if, **in addition**, at least one event occurs …” to exclude the standalone reading refuted by the counterexample. This makes the intended scope explicit without adding a new causal premise.

### Judge’s revised proposition

The fact that every event has a cause does not by itself imply a first cause, since a causal chain can extend backward without end, but if, in addition, at least one event occurs and each event’s full causal ancestry is well-founded, then each event has an uncaused ancestor that is not an event, without implying that all events share a source or that any source is earliest in time.
