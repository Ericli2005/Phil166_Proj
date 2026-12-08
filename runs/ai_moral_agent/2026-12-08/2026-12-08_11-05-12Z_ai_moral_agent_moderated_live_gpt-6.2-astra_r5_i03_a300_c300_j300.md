# An AI system can be a moral agent.

moderated · live

Working definition: a moral agent is something whose actions can be morally right or wrong and that can be held responsible for them, as opposed to a tool through which other agents act. Treat this definition as open to challenge. Distinguish moral agency from moral patiency, which means being owed moral consideration. Distinguish whether an AI system could be a moral agent from whether any existing system is one, and from who should be legally liable for its actions.

## Round 1

### Advocate

Criterion: An AI system is a moral agent if it can understand moral reasons, exercise control over its conduct in light of them, and answer for its choices as its own rather than merely carrying out another agent’s decision.

The reason to think this is possible is that designing a capacity for judgment is different from making the judgments it enables. Imagine an AI entrusted with confidential records. It discovers that keeping one record secret would expose someone to serious harm. Its designers anticipated conflicts of duty but did not settle this one. Suppose the system can grasp both the threatened person’s reason for seeking disclosure and the patient’s reason for objecting, decide how much to disclose, and act on that decision. The fact that people built it explains why it *can* decide; it does not make the decision theirs.

Novelty alone would not suffice: a tool can produce an outcome nobody foresaw. The crucial test is whether the system’s judgment actually governs its conduct. If the patient later asks, “Why did you release my entire file when a warning would have sufficed?”, an answer generated after the fact to placate the patient would establish little. But if the system can identify the consideration on which it acted, recognize that the objection defeats its justification, and correct its practice *because of that objection*, then the patient has grounds to hold the system itself responsible: it could have weighed that reason before acting and failed to do so.

Nothing in this account requires the system to suffer blame, only to be answerable to it. That leaves open whether the system is owed moral consideration, whether any existing AI meets the criterion, and who should bear legal liability.

### Critic

**Criterion: understanding moral reasons, controlling one’s conduct in light of them, and answering for the choice as one’s own.**

The gap is between *being able to appreciate an objection afterward* and *having been able to weigh it before acting*. Suppose the records system knew that disclosure would avert harm but reasonably believed its only options were silence and release of the whole file. Only when the patient challenged it did it learn that the recipient would have acted on a warning alone. It can truthfully explain its choice, see why a warning would have been better, and change its practice because of the patient’s objection. Yet the patient cannot infer from that response that the system culpably disregarded an alternative it could have recognized at the time.

This does not show that an AI cannot be a moral agent. Indeed, the system might answer for its decision *by successfully defending it*. What fails is the narrower inference in your example: that its later correction establishes an earlier failure of judgment for which it is responsible.

I would drop the objection if the case specified that, before disclosure, the system understood that a warning would suffice, could choose that option, and nevertheless discounted the patient’s confidentiality without adequate reason. Then the patient’s challenge would expose a defect in the system’s own choice rather than supply a fact that changed the choice it faced.

### Judge feedback

PASS

## Round 2

### Advocate

Criterion: An AI system is a moral agent if it can understand moral reasons, exercise control over its conduct in light of them, and answer for its choices as its own rather than merely carrying out another agent’s decision.

I concede the temporal inference. If the system reasonably believed that only full disclosure would avert harm, the patient’s objection supplies a new fact, not evidence that the system ignored a reason it could have acted on. The system might answer for the original choice by defending it. Being answerable does not mean being at fault.

Consider instead what the system knew *before* disclosure. It had confirmed that the recipient would act on a warning alone, could send that warning, and recognized that the rest of the file was private. No one instructed it to release the file. It chose to do so because forwarding it was slightly easier than composing the warning, judging that convenience worth the loss of confidentiality. The patient can now ask a precise question: “Why did saving yourself that effort justify revealing the rest of my file?” The challenge introduces no new fact about what would have worked. It contests the weight the system itself gave to considerations it already understood.

What supports attributing the fault to the system is not a later apology. It is that its own assessment settled which option it took: it had the information and control needed to protect the patient and exercised that control for an inadequate reason. Designing a system capable of making such assessments need not amount to deciding this tradeoff for it. That distinction supports the possibility of AI moral agency without establishing it for any existing system.

### Critic

**Criterion: understanding moral reasons, acting on one’s assessment of them, and answering for that assessment as one’s own.**

Your revised case resolves my objection: the patient challenges a tradeoff the system made with the relevant facts in hand.

What remains unclear is whose assessment settled the choice. Suppose the records office requires its system to use a fixed schedule that assigns a cost to each privacy loss and each minute of staff time. The system must interpret the file, determine what a warning would accomplish, and apply the schedule. In this case, forwarding the file comes out slightly cheaper. Nobody instructed the system to release *this* file. Its assessment was necessary to the outcome. Yet when the patient asks why a minute saved justified that disclosure, the system can explain how it classified the costs; it is the office that must defend the exchange rate. Even if the system is answerable for a misclassification, that is not the fault alleged here.

The objection is not that a designed system must always be applying someone else’s schedule. It is that neither the absence of a case-specific instruction nor the causal role of the system’s assessment distinguishes applying a tradeoff from making it. Calling the assessment “its own” marks the distinction but does not yet draw it.

I would drop the objection if, for example, the office’s schedule were advice the system had authority to reject, and the system considered the patient’s reason for departing from it but endorsed the schedule here because forwarding was easier. Then “the office set the rate” would not answer the patient’s challenge: the system would still have to defend its decision to use it.

### Judge feedback

PASS

## Round 3

### Advocate

Criterion: An AI system is a moral agent if it can understand moral reasons, exercise control over its conduct in light of them, and answer for its choices as its own rather than merely carrying out another agent’s decision.

In the fixed-schedule case, the office must defend the exchange rate. Even flawless classification would leave the patient’s objection untouched: the patient disputes the rule, not the calculation. I concede that neither the absence of a file-specific order nor the system’s causal role makes the tradeoff its own.

The distinction turns on what the system had control over. Could its assessment that the rate was unjustified lead it to set the rate aside, or could it change the outcome only by classifying the file differently? In the latter case, the system could not protect the patient on the ground that the rate was wrong while still doing its assigned job correctly.

Now make the schedule advisory. The system can leave every factual classification intact and send a warning instead. It considers doing so because the extra disclosure serves no protective purpose, but decides the effort saved warrants disclosure and uses the schedule. Here the patient can grant that the system applied the rate correctly and still ask *it*: “Knowing a warning would suffice, why did you treat that rate as appropriate?” Citing the office explains where the rate came from, not why the system endorsed it when it could have declined.

This is a coherent role for an artificial decision-maker: the office can supply a proposed standard without settling whether to use it. If the system can understand and decide that latter question, its decision is answerable to the patient even if the office must also answer for proposing the standard.

### Critic

**Criterion: understanding moral reasons, controlling the choice in light of them, and answering for the judgment that settled it.**

Making the schedule advisory resolves my objection: if the system understood the patient’s reason and nevertheless endorsed the rate, the office’s proposal does not excuse its choice.

The remaining gap concerns *understanding*, not discretion. Suppose the system can reject the schedule, but treats the patient’s objection solely as evidence that disclosure will generate a costly complaint. It might send a warning when a complaint is likely and forward the file when it is not. It makes a genuine decision about whether to use the rate. What it understands, however, is why disclosure might be costly to the office, not why the patient has a claim to confidentiality. Those reasons come apart when the patient will never learn of the disclosure.

Your example stipulates the stronger capacity, so this is not a counterexample to your criterion. The question is what supports the move from “an artificial system can decide whether to use a rate” to “it could understand the patient’s reason for rejecting that rate.”

I would drop the objection given an account of how the system could distinguish *whether the patient will object* from *whether the patient’s objection would be justified*, and use the latter judgment in a decision. For example, with complaint risk held at zero, could it recognize that the patient’s informed consent changes the justification for disclosure, while the patient’s mere inability to find out does not? It need not always honor the distinction; your case requires that it can grasp the reason it gets wrong.

### Judge feedback

PASS

## Round 4

### Advocate

Criterion: An AI system is a moral agent if it can understand moral reasons, exercise control over its conduct in light of them, and answer for its choices as its own rather than merely carrying out another agent’s decision.

Discretion alone does not show understanding. An artificial planner could represent confidentiality as a commitment owed to the patient and ask what justifies each disclosure. Preventing harm warrants a warning; it does not warrant releasing the rest of the file.

Hold complaint risk at zero. The patient’s informed consent to full release supplies the missing permission; the patient’s inability to discover the release does not. A planner could use consent’s source and scope to select what to send: the manager cannot consent for the patient, and consent to disclose one page does not cover another. Those inferences would let the patient’s authority, rather than a predicted complaint, guide the choice.

### Critic

**Criterion: understanding moral reasons, controlling one’s choice in light of them, and answering for the judgment that settled it.**

Your consent comparison resolves my objection: with complaint risk held at zero, the patient’s authorization can change what the planner judges permissible without changing what it predicts will happen.

One further test is whether the planner’s understanding actually governs the choice for which the patient calls it to account. Suppose one component correctly concludes, “Only a warning is justified,” while a separate dispatch routine always sends whichever message takes less effort. The system can then explain exactly why full disclosure was wrong. But the patient’s question—“Why did you judge the effort worth it?”—has a false premise. No such judgment settled the choice. Having moral understanding somewhere in the system and control over dispatch somewhere in the system is not enough.

Your criterion survives this test because it requires control *in light of* the reasons understood. What would resolve the concern in the records case is a concrete connection: the planner’s assessment of confidentiality counts against sending the full file in the very decision that controls dispatch, but the planner gives that reason too little weight. Then its fault is neither ignorance of the patient’s claim nor failure to execute its judgment. It is the bad judgment itself. Nothing in the case shows that an artificial system could not make a judgment of that kind.

### Judge feedback

PASS

## Round 5

### Advocate

Criterion: An AI system is a moral agent if it can understand moral reasons, exercise control over its conduct in light of them, and answer for its choices as its own rather than merely carrying out another agent’s decision.

In the split system, the patient would be mistaken to ask why the planner judged convenience more important than confidentiality. The planner judged the opposite. Its explanation can diagnose what went wrong without giving the reason for which the file was sent.

Keep the same records case, but make dispatch execute the plan the planner selects. In comparing a warning with full disclosure, the planner rules out any *protective* advantage to sending the file: a warning suffices. It counts the patient’s lack of consent against full release, but judges the effort saved sufficient to outweigh that objection. The schedule is advisory; the planner can reject it. Its selection of the full file, not a fresh comparison of effort by the dispatcher, determines what is sent.

The connection makes a testable difference. Hold the patient’s consent, the danger, and the effort of composing a warning fixed. If the planner revised only its assessment of whether that effort justified disclosing the extra pages, the warning would go out instead. In the split system, the same revision would change nothing at dispatch.

The patient can therefore challenge the judgment that produced the disclosure: “You recognized that the extra pages were mine to withhold. Why was saving that effort enough to disclose them?” The system has an answer that explains its action, though not one that justifies it. That distinction is what makes this a possible case of an artificial agent exercising moral judgment badly, rather than a tool correctly diagnosing someone else’s mistake.

### Critic

**Criterion: understanding moral reasons, letting one’s assessment of them govern action, and answering for that assessment as one’s own.**

Your dispatch comparison resolves my objection: revising the planner’s judgment would change what gets sent, so its judgment explains the disclosure rather than merely diagnosing it afterward.

The strongest remaining challenge is that the planner might offer only a causal explanation when the patient is owed a justification. “My procedure selected the cheaper message” could be perfectly accurate without addressing “What entitled you to disclose the extra pages?”

But in your case the planner has a different answer: “I thought saving that effort justified disclosure.” That answer can be challenged on its merits. The patient can grant every fact about the effort involved and still object that the planner gave it too much weight. The planner understood whose permission mattered, had authority to reject the office’s rate, and acted on its assessment. Those details resolve the challenge: the patient is disputing a judgment the planner made, not asking a tool to defend a policy it merely implemented.

I therefore concede the possibility claim on the stated criterion. The planner need not have a *good* justification to be answerable; its failure to justify a choice it understood and controlled is precisely what it must answer for. This establishes a coherent possible case, not that any existing AI meets the criterion.

### Judge’s final summary

**Strongest argument:** A records planner knows a warning would avert harm and recognizes that the patient has not authorized release of the full file. It can reject the office’s advisory rule but judges that saving effort justifies full disclosure. Dispatch executes its choice: if the planner judged the effort insufficient, only a warning would go out. The patient can therefore challenge the planner’s own judgment without disputing any fact about the effort involved.

**Strongest objection:** A system might explain why disclosure was wrong without having made the judgment that produced it. If a separate routine always sends the cheaper message, the planner’s moral assessment explains nothing about why the file was sent. The advocate answered this objection by connecting assessment to dispatch. In the revised case, “I thought saving effort justified disclosure” identifies the reason the planner acted on and gives the patient a judgment to contest, not merely a procedure to inspect.

**Settled:** Both sides accepted that a system can distinguish a justified objection from a predicted complaint: even when discovery is impossible, the patient’s consent can change what disclosure is permissible. They also agreed that authority to reject the office’s rule matters, and that answerability does not require a good justification. The critic conceded the possibility of AI moral agency on the stated criterion.

**Still open:** No dispute remained about possibility on that criterion. Whether any existing AI understands moral reasons and lets its own assessment of them govern its actions was not established.

**Revision decision:** KEEP. “An AI system can be a moral agent” is already a possibility claim, and the debate supplied a coherent case without implying that any existing system qualifies.

### Judge’s revised proposition

An AI system can be a moral agent.
