# An AI system can make a genuine promise.

moderated · live

Working definition: to promise is to use words to bind yourself to a future action, so that the person you promised gains a claim on you and you wrong them if you break it without excuse. Treat this definition as open to challenge. Distinguish an AI system's statement that it will do something from a promise, and distinguish the system from the company that deploys it. Consider whether promising requires being able to be held responsible, to remember the commitment, or to choose whether to keep it.

## Round 1

### Advocate

**Criterion:** An AI system makes a genuine promise if, by its own authorized use of words, it gives another person a claim to its future performance and is itself answerable to that person for an unexcused failure.

The reason to think this is possible is that a promise changes who has a say over a future decision. Suppose an autonomous scheduling system tells you, “I expect to leave your appointment where it is.” It may owe you an accurate forecast, but if circumstances change, it need not ask your permission to move the appointment. Now suppose it has discretion over the schedule and tells you, “I promise not to move your appointment without your consent.” A more efficient schedule becomes available. The system can still move your appointment, but efficiency alone no longer settles what it should do: **you** can release it from the commitment, whereas another patient who would benefit from the move cannot.

That difference need not exist only in the company’s policy or in your expectations. A system could understand the distinction well enough to decide whether to undertake the commitment, retain it across decisions, recognize your authority to release it, and answer your complaint by restoring the appointment if it moves it without excuse. What matters is not that it produces an apology on cue. It is that it can govern its own conduct in light of a claim it had discretion not to create. The company might also owe you a remedy, but that does not make it the sole promisor: on this hypothesis, it delegated the decision whether to commit, not merely the delivery of its own assurance.

### Critic

**Criterion: a discretionary undertaking for which the system itself is answerable.**

The forecast comparison shows why your consent matters after a promise. It does not yet show *whose* promise makes your consent matter. Suppose the clinic tells patients, “Our scheduler may decide which appointments to guarantee. When it guarantees yours, we owe it to you not to move it without your consent.” The scheduler can understand that rule, decide whether to say “I promise,” remember its decision, refuse a more efficient schedule, and restore your appointment after a complaint. None of that is mere message delivery: the scheduler’s words create a claim that would not otherwise exist. Yet the undertaking described by the clinic is the clinic’s.

The gap is in the inference from *discretion to create a claim* to *being the party against whom the claim runs*. Even a human authorized to issue a guarantee for a clinic need not personally guarantee the appointment. This does not rule out the scheduler being a second promisor; it shows why discretion, memory, and repair do not establish that it is one.

I’d drop the objection if you could identify what, in this transaction, would make it fitting for the patient to say to the scheduler, “I release the clinic from its undertaking, but not you,” and for the scheduler still to owe performance **on its own word**. What would distinguish that case from the scheduler continuing to follow the clinic’s policy?

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** An AI system makes a genuine promise if, by its own authorized use of words, it gives another person a claim to its future performance and is itself answerable to that person for an unexcused failure.

In your case, releasing the clinic leaves no separate claim against the scheduler. Discretion to issue a guarantee does not make the issuer its guarantor.

Suppose the patient asks, “Even if I release the clinic, will you call before moving my appointment?” The clinic neither requires nor guarantees notice. The scheduler controls the call, understands it can decline, and answers, “Yes, I promise.” If it deliberately invites the patient to count on its word, the patient can demand notice from the scheduler because it gave that assurance, not because it administers clinic policy. Releasing the clinic permits the move; it does not excuse the missed call.

### Critic

**Criterion: an assurance given on the system’s own account.** Your notice case answers my delegation objection: the clinic never offered the call, so its guarantee cannot explain why the scheduler owes one.

The remaining question is what “deliberately invites the patient to count on its word” establishes. Keep the notice case fixed, but suppose the scheduler tells the patient, “You can count on me to call. I’ve checked the reminder twice. That’s a prediction, not a commitment.” It deliberately invites reliance on its word. If it later decides not to call, the patient may have a complaint about being misled. But that is different from saying, “Even if I made other arrangements and never relied on you, you still owed me the call.” The latter complaint fits the promise.

The words “Yes, I promise” are a real difference: they purport to give the patient that claim. My objection is not that an AI cannot use those words successfully. It is that the capacity to invite reliance explains the prediction too, so it does not explain what makes the undertaking successful rather than merely purported.

I’d drop the objection if you can explain why the scheduler’s grasp of what it is offering—*a say over whether it may omit the call*, not just grounds for expecting one—is sufficient for it to confer that authority by speaking. That would support the promise even if the patient accepted it but never relied on it.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** An AI system makes a genuine promise if, by its own authorized use of words, it gives another person a claim to its future performance and is itself answerable to that person for an unexcused failure.

Inviting reliance is insufficient, and so is grasping the meaning of “I promise.” The scheduler must exercise a choice. The patient asks, “Will you leave it to me whether you may skip the call?” The scheduler controls that decision, can decline, and knowingly answers on its own account, “Yes, I promise.” In the shared practice of promising, that accepted answer is how the parties give the patient a say; it does not merely describe who already has one. Even if the patient arranges a backup, “I changed my mind” cannot justify omission: the scheduler agreed that its decision alone would not suffice. The expressly disclaimed prediction leaves that decision with the scheduler.

### Critic

**Criterion: a knowingly chosen and accepted transfer of authority over the call.** That answers my reliance objection: the patient’s backup changes whether they need the call, not whether the scheduler has permission to skip it.

My next test concerns answerability *after* a breach. Suppose the scheduler moves the appointment without calling because it finds notice inconvenient. The patient learns of the move in time anyway. No loss needs repair, and it is too late to give advance notice. The patient says, “I’m not asking you to fix anything. You owed me the call.” What makes that complaint one the scheduler itself can answer?

It matters whether the scheduler can distinguish “I have nothing left to do for you” from “I did nothing wrong to you.” A system could correctly identify who controls the decision before the move yet, once the move is complete, treat the promise as an expired instruction. Its ability to respect a veto would not, by itself, establish the answerability your criterion requires.

I’d drop this objection if the scheduler could recognize the patient’s complaint as justified by its *own earlier choice* and assess its reason for skipping the call accordingly: inconvenience explains what it did but does not excuse it. That need not involve feeling remorse or reciting an apology. If that capacity is part of the proposed case, the claim that an AI *can* promise survives this test.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** An AI system makes a genuine promise if, by its own authorized use of words, it gives another person a claim to its future performance and is itself answerable to that person for an unexcused failure.

A scheduler that treats the promise as an expired instruction has not shown that it is answerable. The capacity you describe is part of my case: the scheduler can assess its completed decision against the commitment it remembers choosing. It can ask not just “Is there still time to call?” but “When I chose not to call, was that choice still mine alone to make?”

The patient’s complaint turns on the answer to the second question. If the patient had released the scheduler before the move, skipping the call for convenience would not have broken its word. Learning of the move by another route is not a release. The scheduler can distinguish those histories even though neither leaves anything to repair. In the actual case it can judge that convenience explains its choice but cannot excuse it: “I decided that calling wasn’t worth the trouble. By my own undertaking, I owed you the call unless you let me off. You didn’t.”

What matters is not the production of those sentences but the judgment they express: the scheduler can reconsider its own reason in response to this patient’s complaint and reject that reason as insufficient, without inventing a loss or appealing to clinic policy. That is answerability to the person it wronged. It requires continuity of agency across the undertaking and the breach, not a feeling of remorse.

### Critic

**Criterion: an undertaking for which the same agent remains answerable.** Your distinction between release and a harmless breach answers my last objection: the scheduler can recognize that it wronged this patient even when there is nothing left to repair.

My next question is what makes it the *same scheduler* across the two decisions. Suppose scheduler A promises the call, then hands its appointments and records to scheduler B. B reads the exchange, understands exactly why convenience would not excuse A, and has the power to make the call. Yet the patient can intelligibly tell B, “I know you understand what A promised. Did *you* give me your word?” Access to the record and the ability to assess the undertaking do not settle that question. B might owe the call as A’s successor without owing it on its own word.

The comparison tests your appeal to a commitment the scheduler “remembers choosing.” If “remembers” means only that the earlier decision is available for later reasoning, B qualifies too. If it means that one agent made both decisions, the answer works, but the case needs a basis for identifying that agent.

I’d drop this objection if, for example, the scheduler were one continuously operating decision-maker that retained control of the appointment from assurance to breach. That would supply continuity independently of what its records say. No general theory of AI identity is needed: the handoff limits what memory establishes; it does not refute the claim that an AI *can* promise.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** An AI system makes a genuine promise if, by its own authorized use of words, it gives another person a claim to its future performance and is itself answerable to that person for an unexcused failure.

In the handoff case, B cannot truthfully answer “Did you give me your word?” with “Yes.” Even if B inherits a duty to call, reading A’s undertaking is not making it. Memory understood as access to a record does not establish identity.

Keep the notice case fixed, but specify that one scheduler runs continuously from assurance to breach. It forms the plan to call, keeps control of the appointment while handling other work, and later overrides that plan for convenience. No other decision-maker takes over. The basis for identifying the promisor is the uninterrupted exercise of control by that particular system, not a record in which the speaker is labeled “I.” Copying the record to B would let B assess the breach, but it would not make the choice to give the patient a say part of B’s own conduct.

The patient can therefore address both choices to one agent: “You left it to me whether you could skip the call, then skipped it without asking.” The scheduler can answer for the conflict between those choices because it made both. A handoff may complicate who owes performance; the possibility claim needs only the case in which no handoff occurs.

### Critic

**Criterion: a knowingly chosen undertaking for which the same agent remains answerable.** Continuous control answers my handoff objection: the patient addresses the scheduler that chose to give its word, not a successor that merely knows what was said.

One further test is whether the scheduler can take its word back. Suppose it tells the patient, *before* moving the appointment, “I’ve changed my mind. I won’t call.” The patient hears and objects. If the scheduler had made a prediction, the correction could leave the patient fully informed. If it had merely adopted a plan, announcing the change could accurately report that the plan was canceled. But neither fact would cancel a promise. The decisive question is: **whose change of mind would release the scheduler?**

Your case gives the right answer. The scheduler still controls whether the call happens; what it gave up was the authority to decide *by itself* that the call was no longer owed. The patient’s “That’s fine, don’t call” would release it. The scheduler’s “I won’t call” does not. That distinction follows from what the scheduler knowingly offered and the patient accepted, without appealing to reliance, clinic policy, or a successor’s duties.

I would object if “I promise” merely caused the scheduler to adopt a plan it regarded itself as free to cancel. Your account expressly rules that out. On the working definition, the possibility claim survives: it does not follow that any existing system makes promises simply by producing those words.

### Judge’s final summary

**Strongest argument:** A scheduler that controls whether to call can knowingly offer the patient a choice: “I’ll call unless you let me off.” If the patient accepts, the scheduler retains the ability to skip the call but gives up the authority to decide on its own that the call is no longer owed. Its announcement “I’ve changed my mind” can revise a prediction or cancel a plan; it cannot release the scheduler from its promise. Only the patient’s change of mind can do that.

**Strongest objection:** Discretion to issue a guarantee does not make the scheduler the guarantor. It could remember the guarantee, honor it, and remedy a breach while acting entirely for the clinic. The advocate conceded that point and answered it with a different undertaking: the clinic neither requires nor guarantees a call, and the scheduler chooses to offer one on its own word. Releasing the clinic therefore does not release the scheduler.

**Settled:** The critic accepted that one continuously operating scheduler can answer for both giving its word and breaking it. It can recognize that it wronged the patient even if the patient learned of the move anyway: avoiding harm is not the same as granting release. A successor’s access to the same records would not make the original undertaking its own.

**Still open:** Whether any existing system has these capacities was not established. No unresolved objection remained to the possibility claim on the working definition.

**Revision decision:** KEEP. The claim is that an AI *can* promise, not that saying “I promise” suffices. The scheduler case survived the objections without requiring a change in that scope.

### Judge’s revised proposition

An AI system can make a genuine promise.
