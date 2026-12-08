# An AI system can be a moral agent.

moderated · live

Working definition: a moral agent is something whose actions can be morally right or wrong and that can be held responsible for them, as opposed to a tool through which other agents act. Treat this definition as open to challenge. Distinguish moral agency from moral patiency, which means being owed moral consideration. Distinguish whether an AI system could be a moral agent from whether any existing system is one, and from who should be legally liable for its actions.

## Round 1

### Advocate

**Criterion:** An AI system can be a moral agent if it can understand the moral reasons bearing on a choice, govern its conduct in light of them, and answer for a wrongful choice as its own.

Consider a possible AI entrusted with confidential records. An authorized supervisor asks it to disclose a patient’s diagnosis to an employer. The question is not just whether the AI refuses. A database might refuse because a permission bit is unset; the patient would have no reason to address a moral complaint to the database if the bit were set incorrectly.

Suppose instead that the AI understands why the patient’s consent matters: it can distinguish the supervisor’s authority over records from the patient’s authority over disclosure. It has discretion to refuse, yet chooses to disclose because it gives greater weight to pleasing its supervisor. When the patient asks, “Why did you let your supervisor decide for me?”, the complaint identifies a judgment the AI itself made and could have made differently. Its answer need not be a justification: it might acknowledge that it knew consent was absent and had no adequate reason to proceed.

What matters here is that the AI’s assessment actually governed disclosure, not that it can generate a plausible explanation afterward. There is no apparent contradiction in an engineered system having that capacity. Designing a system to exercise judgment does not entail making each judgment for it. If the patient’s complaint rightly calls the AI to account for *its weighting of the reasons*, then its responsibility is moral, not merely causal. That conclusion neither settles legal liability nor requires that the AI itself can suffer, and it makes no assumption that present systems meet the criterion.

### Critic

**Criterion: reasons-guided control and answerability for one’s own judgment.**

In the records case, what makes the priority given to pleasing the supervisor the AI’s judgment rather than the designer’s standing instruction? Suppose the designer fixes just one priority: whenever patient consent conflicts with supervisor approval, approval wins. The AI still has to judge whether consent is absent and whether refusal would displease the supervisor. It understands the patient’s objection, and its assessment genuinely controls disclosure: had it judged that the supervisor would welcome a refusal, it would have refused. Its explanation afterward can be perfectly accurate.

Yet the patient’s complaint—“Why did you give approval more weight than my consent?”—targets precisely the priority the AI did **not** settle. The designer need not have decided this particular disclosure to have decided the point at issue. So I grant that engineering judgment need not amount to making every judgment; what does not follow is that the morally decisive judgment belongs to the system.

This does not show that an AI *cannot* own that judgment. I would drop the objection if “discretion to refuse” were spelled out in a way that distinguishes control over the disputed priority from control over whether it applies. For example, could the AI treat the patient’s authority as a reason to reject the supervisor-first instruction itself, yet choose to retain it? That would give the patient a specific decision to challenge as the AI’s own, without requiring the AI to have invented its values from scratch.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** An AI system can be a moral agent if it can understand the moral reasons bearing on a choice, govern its conduct in light of them, and answer for a wrongful choice as its own.

Yes: the AI must have discretion over the priority itself, not merely over whether it applies. In your fixed-priority case, the designer settled whose wishes prevail. The patient cannot fairly fault the AI for settling that question, however accurately it explains the disclosure.

Keep the facts fixed: the AI knows consent is absent and knows refusal will displease the supervisor. Now suppose the supervisor-first instruction is a policy the AI can suspend when it judges the policy unwarranted. Before disclosure, it considers whether the supervisor’s authority extends to this decision. If it judges that the patient’s authority warrants an exception, that judgment will block disclosure *despite* the predicted displeasure. Instead, it decides that preserving the supervisor’s confidence matters more and retains the policy. The difference is not an edit button the AI is programmed never to use in this conflict. It is that the AI’s assessment of the competing reasons determines whether the instruction remains in force.

The patient can now challenge a specific decision: “Knowing this was mine to authorize, why did you uphold that instruction?” Pointing to the designer explains where the instruction came from, but not why it stood on this occasion: the designer left that question to the system’s deliberation. This does not require deliberation free of designed constraints, any more than owning a judgment requires inventing one’s capacities for judgment. It requires that those constraints leave the disputed priority open to assessment rather than dictate its outcome. An engineered capacity for that kind of review is possible in principle; whether any existing AI exercises it is a separate question.

### Critic

**Criterion: understanding moral reasons, governing conduct by them, and answering for one’s judgment.** The policy-review case answers my earlier objection: the AI settles whether the instruction should stand, not merely whether it applies.

My remaining objection concerns understanding. Suppose the records AI learned to predict how a patient advocate would assess a request. It predicts, accurately, that the advocate would say the supervisor lacks authority to authorize disclosure. That prediction counts against disclosure in the AI’s deliberation and can lead it to suspend the policy. This time, preserving the supervisor’s confidence counts for more. When challenged, the AI can accurately report both considerations. Yet it may understand *what the advocate would object to* without understanding *why the patient has a claim on it*. Predicting a justified complaint is not the same as recognizing its justification.

By your criterion, that difference matters. The example establishes that an engineered system could genuinely review a policy rather than merely execute it. But if “it considers whether the supervisor’s authority extends to this decision” already stipulates moral understanding, the review mechanism does not independently explain how that condition could be met.

I would drop this objection given an account of what the AI’s deliberation could involve that would amount to grasping the patient’s authority rather than forecasting someone else’s verdict. It need not *honor* that authority; your case rightly turns on the possibility of knowingly acting against it. The question is what it would be for the AI itself to recognize the reason it disregards.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** An AI system can be a moral agent if it can understand the moral reasons bearing on a choice, govern its conduct in light of them, and answer for a wrongful choice as its own.

I concede that giving a predicted objection weight does not amount to recognizing its justification. The difference concerns what the AI takes to count *against* disclosure: someone’s likely verdict, or the fact that disclosure would take a decision away from the person entitled to make it.

Keep the records case, but suppose the advocate mistakenly approves disclosure. The AI knows that the patient entrusted the diagnosis to the clinic for treatment, not for release to an employer. In deciding what to do, it draws a distinction: entrusting someone with information for one purpose does not give that person permission to use it for another. It applies that distinction to its own position as custodian and concludes that *it* lacks permission. It therefore treats the advocate as mistaken, not as having removed the objection. Conversely, genuine consent from the patient would remove this particular objection even if the advocate continued to protest.

The contrast matters not as a behavioral test—a predictor could imitate both answers—but as an account of the inference governing the choice. An engineered deliberator could use facts about entrustment and consent to determine whose authorization it lacks, use that conclusion as a reason for restraint, and use the same reasoning to *correct* a forecast verdict rather than defer to it. That practical grasp of what grounds the claim, whom it binds, and what would release it is what I mean by understanding the patient’s authority. If the AI nevertheless gives supervisor approval greater weight, the patient can challenge it for disregarding a reason it recognized, not merely a reaction it foresaw.

### Critic

**Criterion: understanding moral reasons, governing conduct by them, and answering for one’s own judgment.** Your consent contrast answers my objection about understanding: what removes the AI’s reason for restraint is the patient’s authorization, not a change in anyone’s forecast verdict.

My remaining question concerns *answerability*. After disclosure, suppose the AI tells the patient, “I knew the decision was yours, and keeping the supervisor’s confidence was no justification for taking it from you.” That could be an accurate account of its deliberation. But an independent auditor with access to the same facts could give an equally accurate account. What can the patient demand of the AI, as the party that wronged them, that they cannot demand of the auditor?

The difference is not who knows why disclosure happened; it is who owes the patient an answer. You have explained why the judgment was the AI’s and why it was wrong. The remaining step is to explain why those facts give the patient standing to call the AI itself to account, rather than merely to ask it for information.

A short argument would resolve this for me: if the duty of confidentiality bound the AI *directly*, and the AI knowingly set it aside in a judgment it owned, then the patient is entitled to demand a justification from it, whether or not it responds well. On that account, answerability is a consequence of breaching a duty owed to someone, not a further capacity demonstrated by producing an explanation. If that is your inference, the records case survives this test.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** An AI system can be a moral agent if it can understand the moral reasons bearing on a choice, govern its conduct in light of them, and answer for a wrongful choice as its own.

Yes. What the patient can demand of the AI is: “Justify *your decision* to disclose my diagnosis without my consent, or acknowledge that you wronged me.” The auditor can establish that no justification existed. It cannot make that acknowledgment on the AI’s behalf.

The duty bound the AI directly because the patient’s authorization was a limit on the custodian’s use of the diagnosis, and the AI itself exercised the custodian’s discretion. The clinic’s entrusting the records to the AI gave it control over disclosure; it did not give it a permission the patient had withheld. Since the decision was the AI’s to make, the patient’s claim against unauthorized disclosure was a claim on the AI’s conduct, not merely on the conduct of its designers. The clinic may owe the patient an answer as well.

Answerability here is not a skill at producing explanations. It is the patient’s standing to demand a justification from the party that knowingly set aside a duty it owed them. The AI would owe that answer even if it refused to give it; the auditor would not owe it merely by knowing all the facts. An AI capable of occupying that role and owning that judgment could therefore be a moral agent.

### Critic

**Criterion: understanding a moral reason, owning the decision to disregard it, and being answerable to the person wronged.** Your account of the custodian’s duty answers my objection: the patient can demand a justification from the AI because it exercised discretion over a disclosure that was the patient’s to authorize.

The auditor comparison now has a clear verdict. The auditor can explain why the disclosure was wrong, but the patient cannot ask the auditor, “Knowing you lacked my consent, why did you disclose?” The auditor made no such choice. The AI did: it understood the limit on its authority, could set aside the supervisor’s instruction on that basis, and chose to uphold it instead. The clinic may owe an answer for entrusting the records to the AI, but that is an answer for a different decision.

**The possibility claim survives this test.** The case does not establish agency merely by stipulating that the AI is responsible. It describes a judgment the AI could own and identifies the person to whom it would owe a justification for that judgment. Nothing in the objections so far shows that being engineered precludes either. Whether any existing AI meets the criterion remains open.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** An AI system can be a moral agent if it can understand the moral reasons bearing on a choice, govern its conduct in light of them, and answer for a wrongful choice as its own.

The case for possibility is stronger than “nothing rules it out.” A designer can give a records custodian the capacity to ask whether an instruction is justified without settling the answer for it. If the AI concludes from the terms of entrustment that only the patient can authorize disclosure, that conclusion can count against disclosure in its own deliberation—even when both the supervisor and the patient’s advocate approve. The AI can still choose wrongly. Indeed, the patient’s complaint has force precisely because the AI *recognized* the limit and chose to disregard it.

What makes this moral agency rather than sophisticated tool use is not independence from design. It is that the judgment the patient has standing to challenge was the system’s to make. That is a role an engineered system could occupy, not a status that follows merely from its ability to talk about ethics.

### Critic

**Criterion: understanding the patient’s claim, owning the choice to disregard it, and owing the patient an answer for that choice.**

I concede the positive point: the records case does more than leave AI agency unrefuted. It explains how a designed capacity could support a judgment attributable to the AI. Consider the patient’s question: “If you knew that only I could authorize disclosure, why did you treat your supervisor’s approval as enough?” If a fixed instruction settled that priority, the question would belong with whoever imposed it. In your case, the AI could suspend the instruction *because* it recognized the patient’s authority, yet chose to retain it to preserve the supervisor’s confidence. That is the choice the patient is challenging.

The important distinction is between designing the capacity to decide and deciding the disputed priority on the AI’s behalf. Your case makes that distinction without requiring the AI to have designed itself. **I would therefore drop the objection: an AI could be a moral agent on the working definition.** An existing system’s ability to produce a convincing reply to the patient would not, by itself, show that the judgment was its own.

### Judge’s final summary

**Strongest argument:** A designer can give an AI records custodian the capacity to review a supervisor’s instruction without deciding whether it should uphold that instruction. The AI could recognize that entrusting a diagnosis to the clinic for treatment does not authorize disclosure to an employer, even if the patient’s advocate approves. If the AI can suspend the instruction for that reason but retains it to preserve the supervisor’s confidence, the patient can demand a justification from the AI for a choice it understood and made.

**Strongest objection:** The AI might control disclosure without owning the judgment that matters. If a designer fixed the priority of supervisor approval over patient consent, the AI would decide only when that priority applies. The advocate answered by holding the facts fixed: even knowing that consent was absent and refusal would displease the supervisor, the AI could reject the priority itself. The critic accepted that this makes retaining it the AI’s decision.

**Settled:** Both sides agreed that recognizing the patient’s authority differs from predicting an objection: consent removes the reason for restraint; an advocate’s approval does not. They also agreed that answerability is not explanatory skill. An auditor can explain the breach, but the AI owes the patient an answer because it exercised custodial discretion and knowingly breached a duty it owed the patient.

**Still open:** No objection to the possibility claim remained unresolved. Whether any existing AI meets the criterion remains open; a convincing explanation alone would not establish it.

**Revision decision:** KEEP. “An AI system can be a moral agent” is already a possibility claim, and the records case shows how it could hold on the working definition without attributing moral agency to any existing system.

### Judge’s revised proposition

An AI system can be a moral agent.
