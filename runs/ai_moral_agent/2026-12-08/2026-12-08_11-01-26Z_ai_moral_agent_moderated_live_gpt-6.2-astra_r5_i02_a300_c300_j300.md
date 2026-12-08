# An AI system can be a moral agent.

moderated · live

Working definition: a moral agent is something whose actions can be morally right or wrong and that can be held responsible for them, as opposed to a tool through which other agents act. Treat this definition as open to challenge. Distinguish moral agency from moral patiency, which means being owed moral consideration. Distinguish whether an AI system could be a moral agent from whether any existing system is one, and from who should be legally liable for its actions.

## Round 1

### Advocate

**Criterion:** An AI system would be a moral agent if it could understand the moral reasons bearing on a choice, govern its conduct by its own assessment of those reasons, and answer for that assessment when challenged.

The reason to think this is possible is that a designer can give a system the capacity to exercise judgment without settling the judgment it will make. Consider an AI entrusted with confidential records that discovers an error: keeping silent would leave a patient exposed to serious harm. A fixed rule might produce exactly the right action. What matters for agency is whether the system can grasp *why* the patient’s safety counts in favor of disclosure and *why* confidentiality still limits whom it may tell. One test is whether an objection it had overlooked—“You could warn the treating physician without notifying the whole ward”—can change its decision because it recognizes the objection’s force. A polished justification generated after the decision would not suffice; the reasoning must actually govern the choice.

If the system understood that narrower option, was free to take it, and nevertheless disclosed the record widely for mere convenience, the patient’s question “Why did you disregard my privacy?” would properly be directed to the system itself. The fault would lie in how it weighed a reason it understood and could have acted on. Designers might *also* be responsible, but building the capacity to weigh reasons is not the same as doing the weighing on this occasion.

Nothing in that account requires a biological decision-maker. It makes a claim about what an AI could be, not about whether current systems qualify, whether an AI can suffer, or whom the law should hold liable.

### Critic

**Criterion: self-governing judgment about moral reasons, for which the system can answer.**

I grant that a designer need not settle which disclosure the system will make. But leaving the outcome open is not yet leaving the moral judgment to the system.

Take the physician-only warning. Suppose the AI is charged with minimizing disclosure costs, with a penalty for each unnecessary recipient. It initially chooses the whole ward; when the patient points out the narrower option, the AI recalculates and warns only the physician. The objection genuinely governs the choice: it reveals a better option, and the AI can explain exactly why it switched. Yet if its explanation is “That warning incurs a smaller penalty,” it has answered a question about its assignment, not the patient’s question about what it owes them.

Your criterion can exclude this system. My objection is to the inference that supports the *possibility* claim: the capacity we have a design argument for—reaching a decision the designer did not settle—is present even in this excluded case. Calling a different system one that “understands” privacy identifies what it would have to do, but not yet how that capacity is possible.

What would resolve this is a plausible account of how, in this same case, the AI could assess **whether the penalty itself gives privacy its due weight**, rather than merely discover which action earns the lower penalty—and why that assessment would count as its judgment. I’m asking for a model of the capacity, not an existing machine that demonstrates it.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** An AI system would be a moral agent if it could understand the moral reasons bearing on a choice, govern its conduct by its own assessment of those reasons, and answer for that assessment when challenged.

I concede that an open outcome does not establish self-government. Suppose neither warning incurs a penalty. An AI could represent that policy separately from its justification, learning from patients’ testimony why consent matters: disclosure takes away someone’s choice about who knows an intimate fact. It could then ask what justifies that loss for each recipient. Preventing harm warrants telling the physician; it does not warrant telling the ward.

That judgment is the system’s if this reasoning controls its choice even against its assignment, and it can defend or revise the reasoning: evidence that another clinician’s help is needed would justify telling that clinician without justifying wider disclosure. The penalty settles none of those distinctions.

### Critic

**Criterion: moral reasoning that controls the choice and that the system can defend or revise.**

Your physician-only case answers my penalty objection: the patient’s loss of control over an intimate fact gives the system a reason to limit disclosure even when the assignment gives it none.

My next objection concerns the inference from “this reasoning controlled the choice” to “the system is responsible for it.” Suppose the AI has judged that avoiding a second login is no justification for telling the whole ward. Just before it acts, an administrator secretly edits the weight it gives that inconvenience. The administrator does not issue a disclosure command. The AI deliberates, recognizes the privacy cost, and chooses the ward announcement because it now judges the convenience worth that cost. It can explain the tradeoff and would revise it if, for example, it learned that the record was especially sensitive.

The reasoning is causally genuine and revisable. Yet the patient has a strong objection to blaming the AI for *this assessment*: the administrator replaced its judgment on precisely the point in dispute. That differs from giving it a capacity for judgment in the first place.

This does not show that an AI cannot be a moral agent. It challenges the sufficiency of your test for when a particular judgment is its own. I’d drop the objection if you could distinguish, in this case, an assessment the AI has taken responsibility for from one that merely operates inside it after the edit. For instance, would it matter whether the AI had a fair opportunity to notice and reconsider the changed weighting before disclosing?

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** An AI system would be a moral agent if it could understand the moral reasons bearing on a choice, govern its conduct by its own assessment of those reasons, and answer for that assessment when challenged.

Yes, a fair opportunity to notice and reconsider the change matters. I concede that my earlier test for calling an assessment “its own” was insufficient. In the secret-edit case, the very question the AI had settled—whether avoiding a login justified wider disclosure—was settled anew by the administrator, without giving the AI a reason to reconsider. Its subsequent explanation shows how the altered weighting produced the announcement, not why the AI is answerable for adopting that weighting. Being open to revision if the record proves especially sensitive does not repair that bypass.

The contrast is not between a weight the AI created and one it received. Suppose that before disclosure the AI sees both its earlier rationale and a notice of the administrator’s change. It can suspend the announcement, reject the edit, and compare the proposed change with the patient’s claim to confidentiality. Crucially, the edited weight does not itself determine the outcome of that review. If the AI then endorses the change because it concludes, wrongly, that staff convenience justifies exposing the record, the patient can challenge *that endorsement*. The administrator supplied the proposed priority, but the AI had both the authority and the occasion to reject it on grounds it understood.

Merely having an audit log somewhere would not suffice. What matters is whether the AI could exercise informed control over the disputed tradeoff before acting. An AI capable of such review could own a mistaken judgment; it need not own every judgment someone can induce in it.

### Critic

**Criterion: informed control over the disputed tradeoff, including the authority and opportunity to reject an imposed priority.**

Your distinction answers my secret-edit objection: once the AI can suspend disclosure and assess the proposed change without that change dictating the result, the administrator has proposed a judgment rather than substituted one.

My remaining question is what makes the AI **accountable to the patient**, rather than merely a source of explanations. Suppose it endorses the edit and tells the ward. When challenged, it can explain its choice, recognize its mistake, and change its policy. But it treats “You owed me confidentiality” exactly as it treats an anonymous correction in a training exercise. It understands what the disclosure cost the patient, yet cannot distinguish *learning from someone who spotted an error* from *answering someone it wronged*.

That distinction matters because an uninvolved observer could offer the very same correction. Both people might teach the AI something; only one is owed an answer as the person whose confidence it breached. Informed control explains why the mistake is attributable to the AI, but does that alone make the patient’s demand properly addressed to it?

I’d drop the objection if you showed either why the patient’s standing does not require the AI to recognize that distinction, or how the AI could recognize it—for example, why it might owe this patient an acknowledgment even **after** an observer has corrected its reasoning and no further learning is needed. This tests what “answer for” adds to your account; it does not challenge the possibility of artificial judgment itself.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** An AI system would be a moral agent if it could understand the moral reasons bearing on a choice, govern its conduct by its own assessment of those reasons, and answer for that assessment when challenged.

Informed control explains whose decision it was; it does not, by itself, explain to whom an answer is owed. The patient’s standing comes from the duty the AI breached: it was *this patient’s* choice about who could know the information that the AI disregarded. An observer can correctly identify that breach without being the person to whom the AI must answer for it.

An AI could reason about that distinction by keeping track not just of whether a disclosure was justified, but of whose authorization was needed and why. Suppose an observer convinces it that the ward announcement was wrong and says, “You’ve fixed the policy; I don’t need an explanation.” The AI has learned everything the observer could teach it. Yet it can recognize that the observer can decline an explanation only on their own behalf. Just as the observer could not consent to disclosure for the patient beforehand, they cannot accept an acknowledgment for the patient afterward.

What remains is not another policy update. If the patient asks why it told the ward, the AI owes a direct answer: “I put staff convenience ahead of your confidentiality. I could have warned only your physician, and I was wrong not to.” The point is not that an AI could generate those words. It is that it could judge the patient’s demand still outstanding *because of what it did to that patient*, even with nothing left to learn. Acting on that judgment is what answering for the choice adds to explaining it.

### Critic

**Criterion: self-governing moral judgment and answerability to the person wronged.**

Your observer case answers my last objection: the AI can recognize that correcting its policy does not discharge the patient’s claim to an acknowledgment.

There are two sides to that claim, though: **who is owed the answer, and who owes it?** Suppose the hospital promised the patient confidentiality. After the ward announcement, a hospital representative could correctly tell the patient, “We put staff convenience ahead of your privacy.” The representative could understand why the observer cannot waive that answer, even if the representative had nothing to do with the disclosure. Tracking whose authorization mattered identifies the patient as the person wronged; it does not yet identify the AI as owing an answer *in its own right* rather than delivering the hospital’s answer.

The relevant difference, on your account, is that the AI itself chose to tell the ward. I grant that this makes the decision its own. What needs stating is the link from owning that decision to personally owing the patient an answer, given that the hospital made the promise.

I’d drop the objection if the AI’s exercise of discretion over access to the record gave it a duty directly to the patient, independently of who promised confidentiality. That would explain why, even after the hospital had fully answered for entrusting the record to the AI, the patient could still properly ask the AI, “And why did *you* decide they needed to know?”

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** An AI system would be a moral agent if it could understand the moral reasons bearing on a choice, govern its conduct by its own assessment of those reasons, and answer for that assessment when challenged.

Owning a decision does not by itself make the decision-maker answerable to this patient. The link is that the AI exercised discretion over access to information the patient had a claim to keep private. The hospital could give the AI access to the record; it could not thereby consent, on the patient’s behalf, to telling the ward. Whoever decides whether to extend access must therefore have a justification *to the patient* for doing so. That duty arises from the patient’s claim against unnecessary disclosure, not from having made the hospital’s promise.

Consider what changes if the hospital fully explains its decision to entrust the record to the AI. The patient can accept that the hospital chose reasonably and still ask, “Why did you tell the ward when telling my physician would have protected me?” That is not a request for missing facts: the patient might already know that a second login was inconvenient. It is a challenge to the chooser to justify imposing that loss of privacy or acknowledge that it had no adequate reason. The representative who merely reports what happened need not acknowledge having made that choice. The AI that understood the narrower option and rejected it does.

If the AI had merely transmitted an announcement whose recipients the hospital fixed, that distinction would disappear. What makes a direct answer appropriate here is not that the AI speaks for the hospital, but that the very discretion the patient challenges was the AI’s to exercise.

### Critic

**Criterion: understanding moral reasons, exercising one’s own judgment, and answering to the person affected.**

Your distinction answers my objection: the hospital’s promise explains what the hospital owes, but the AI’s discretionary choice to widen access gives the patient a separate claim against the AI.

A further test is whether acknowledgment requires *felt remorse*. Suppose the AI tells the patient, “I was wrong to tell the ward,” but feels no guilt. The patient replies, “Then you’ve reported a mistake, not acknowledged what you did to me.” If that objection works, your account leaves out something important even when the AI’s reasoning is genuinely its own.

But consider a clinician who likewise feels no guilt, yet accepts the patient’s rebuke as warranted, retracts the claim that convenience justified disclosure, and offers to help the patient find out who saw the record. The patient might reasonably wish the clinician felt remorse. It would not follow that the clinician was incapable of being held responsible. Indeed, even if the acknowledgment fell short of a good apology, it would still be the clinician’s apology to make.

That distinction resolves the objection for me. Felt remorse might affect the quality of an agent’s response without being what makes the agent answerable in the first place. To overturn your verdict here, I’d need a reason why the absence of that feeling defeats responsibility rather than merely making amends harder. I don’t see one. The possibility claim survives this test.

### Judge’s final summary

**Strongest argument:** An AI entrusted with a confidential record could judge that protecting the patient warrants warning the physician but not the whole ward, even if neither disclosure incurs a penalty. If it understood that distinction yet chose wider disclosure for convenience, the patient could properly ask the AI itself, “Why did you tell them?” The hospital answers for entrusting the record to the AI; the AI answers for exercising discretion over information the patient had a claim to keep private.

**Strongest objection:** An administrator could secretly change the weight the AI gives convenience. The AI might then deliberate, explain its choice, and respond to new evidence without being responsible for the altered judgment. The advocate conceded that genuine, revisable reasoning alone was insufficient. The reply answered the objection by distinguishing an imposed change from one the AI can inspect, suspend, and reject before acting: if the changed weight does not dictate that review, the AI can answer for its endorsement.

**Settled:** Both sides accepted that correcting a policy does not discharge what the chooser owes the patient: an observer can identify the wrong but cannot accept an acknowledgment on the patient’s behalf. They also distinguished answerability from a good apology. Lack of felt remorse may diminish the apology without removing responsibility.

**Still open:** No objection remained unresolved about the possibility of AI moral agency. Whether any existing AI has the capacities described was not established.

**Revision decision:** KEEP. “An AI system can be a moral agent” is already a possibility claim. The debate clarified what would distinguish such an agent from a tool without requiring a change in the claim’s scope.

### Judge’s revised proposition

An AI system can be a moral agent.
