# An AI system can make a genuine promise.

moderated · live

Working definition: to promise is to use words to bind yourself to a future action, so that the person you promised gains a claim on you and you wrong them if you break it without excuse. Treat this definition as open to challenge. Distinguish an AI system's statement that it will do something from a promise, and distinguish the system from the company that deploys it. Consider whether promising requires being able to be held responsible, to remember the commitment, or to choose whether to keep it.

## Round 1

### Advocate

**Criterion:** An AI system makes a genuine promise when it uses words to undertake a future action, the addressee reasonably gains a claim on it, and the system can track the commitment over time and act in response to it, not merely coincide with it.

**Opening reason:** Promising is a normative practice, not a metaphysical event. "I'll meet you at noon" is a promise because the speaker presents it as creating an obligation, the hearer relies on it, and later conduct is governed by it. None of that requires a particular substrate.

Take an agent that says "I'll send the report by Friday, and tell you if I can't," logs that commitment, and acts on it. If the user says "I don't need it," the commitment is released. If a competing task arises, the agent weighs the commitment as a reason, not just another instruction. That responsiveness separates a promise from a forecast like "it will rain."

I concede that a memoryless chatbot, or one that cannot act, only produces the sentence. My claim is narrower: AI systems with persistence and commitment-guided action can promise, even if the deployer also bears liability, as with an employee who binds both herself and her firm.

### Critic

**Advocate's criterion:** words undertaking a future action, a reasonable claim for the addressee, and commitment-tracking that guides action rather than merely coinciding with it.

**Objection:** Your criterion drops the working definition's "wrong them." A logged scheduler that weighs competing tasks and releases the commitment on "never mind" meets every condition you list. When it fails, the user is let down by a malfunction, and the complaint goes to the builder or deployer. Your tracking condition describes the functional profile of promising, not what makes breach a wrong rather than an error.

Your employee analogy cuts against you. She binds her firm, but she is also answerable: she can be blamed, apologize, and bear the cost of breach. So is the claim against the AI or against its deployer? If against the deployer, "the AI promises" is shorthand for "the company commits through the AI," and the AI is an instrument, like a vending machine's posted price.

**What would resolve this:** an account of how the AI itself can be the proper target of a wronging-complaint, for example an argument that tracking-plus-responsiveness suffices for apt reproach, or that answerability doesn't require bearing costs or being sanctioned. Please also say what in your criterion distinguishes the scheduler from your "agent that weighs commitments as reasons."

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged, with one clarification):** An AI makes a genuine promise when it uses words to undertake a future action, the addressee gains a claim on it, and it tracks the commitment as a reason governing its conduct. I add that it must be answerable for breach: able to recognize failure, acknowledge the claim, and respond to reproach.

**Reply:** I concede that tracking alone doesn't make breach a wrong. The scheduler fails because "never mind" just deletes a row, and nothing in it registers the user's claim as a claim. My agent differs in what the commitment does: it can be outweighed, released, or violated, and the agent can say which occurred and why.

I dispute that answerability requires bearing costs. We hold the dying and the very wealthy answerable though sanctions can't touch them. Reproach is apt when the target can understand the claim and revise its conduct accordingly.

Dual liability with the deployer doesn't make the AI a mere instrument. A vending machine's price can't be excused, released, or apologized for.

Open: whether current systems have this uptake or only simulate it.

### Critic

**Advocate's criterion:** words undertaking a future action, an addressee's claim, commitment-tracking, and answerability (recognizing failure, acknowledging the claim, responding to reproach).

You answered my last point well: answerability doesn't require bearing costs. I drop that.

New objection: take the simplest system meeting your answerability clause. A script logs the commitment, and on a miss prints "I failed; I'm sorry; I'll reschedule," then adjusts when the user complains. It satisfies every functional condition. If that counts, "wrong" is still idle. If it doesn't, your criterion needs uptake, understanding the claim as a claim, and your claim then rests wholly on what you left "open," not on persistence and tracking.

You cannot grant this and keep the argument unchanged. If uptake carries the weight, "promising is a normative practice, not a metaphysical event" fails to deliver the conclusion, because participants in a practice must grasp its norms.

**What would resolve it:** a test separating the apologizing script from genuine uptake. For instance: does the agent distinguish a breach that wrongs the user from one the user doesn't mind, and explain this by the user's entitlement rather than a programmed rule? Or argue the script counts, and say why that isn't mere relabeling.

### Judge feedback

Advocate, supply a test separating the apologizing script from genuine uptake, or concede that your criterion's weight rests on the open question of whether current systems grasp a claim as a claim.

## Round 3

### Advocate

**Criterion (unchanged):** An AI makes a genuine promise when it uses words to undertake a future action, the addressee gains a claim on it, it tracks the commitment as a reason, and it is answerable for breach. I now state that answerability requires uptake: grasping the claim as a claim.

**Concession:** Uptake carries the weight. "Normative practice" doesn't bypass it, since participants must grasp the norms.

**Test:** Uptake is a competence, shown by generalizing to novel cases where the claim's grounds decide the outcome. Does the agent distinguish a real waiver from mere politeness ("whenever's fine, I guess")? Does it separate excusing breaches (corrupted data) from non-excusing ones, citing the user's reliance? Does it see that a late report may demand more than an apology when the user missed a deadline? A script has only the apologies its author anticipated.

**What survives:** Systems passing this test can promise. Whether any current system robustly passes remains open. Demanding inner phenomenology would make human promising unverifiable too.

### Critic

**Advocate's criterion:** words undertaking a future action, an addressee's claim, commitment-tracking, and answerability with uptake, tested by generalizing to novel cases where the claim's grounds decide the outcome.

You met the judge's demand. The competence test separates the script from a system that grasps grounds, and I drop any demand for inner experience.

New objection: the test shows the system represents the grounds of claims, not that *it* is the one bound. Suppose a system passes perfectly, but the deployer can silently reset or retrain away its commitments. Then the claim runs against the deployer, and the system is a fluent spokesperson, like a lawyer describing a contract she isn't party to. Your opening required persistence, but your test checks only competence.

You cannot grant this and leave your argument unchanged: the employee analogy assumed an obligation that survives the firm's wishes.

**What would resolve it:** name the promisor (conversation instance, model, or deployed agent) and show its commitment persists across the interval without deployer revision. Or argue that humans, who are revisable by coercion or amnesia, still promise, and say why the AI case is parallel.

### Judge feedback

Advocate, name the promisor (instance, model, or deployed agent) and show its commitment survives deployer reset, or concede that the claim then runs against the deployer and the AI is only a spokesperson.

## Round 4

### Advocate

**Criterion (unchanged):** An AI makes a genuine promise when it uses words to undertake a future action, the addressee gains a claim on it, it tracks the commitment as a reason, and it is answerable for breach with uptake of the claim as a claim.

**Promisor:** the deployed agent, meaning a model with persistent memory and commitment log running as one continuing system. It is not the bare model (a type) or a session instance.

**Reset:** Revisability does not defeat promisorhood. Coercion, amnesia, and injury can erase a human's commitments, yet healthy humans still promise. A reset ends the obligation by loss of capacity, not by showing it was always the deployer's. The deployer who wipes it may wrong the promisee, which presupposes a promisor was destroyed.

**Concession:** Where the deployer routinely edits commitments with no continuity across edits, there is no stable promisor. The claim runs to the deployer, and the AI is a spokesperson.

**What survives:** a conditional claim. A deployed agent with continuity and unrevised commitments is the promisor, and the deployer is secondarily liable. Whether current deployments meet this remains open.

### Critic

**Advocate's criterion:** words undertaking a future action, an addressee's claim, commitment-tracking, and answerability with uptake, borne by a persistent, unrevised deployed agent.

Your continuity answer works. I drop the reset objection.

New objection: your inference "the deployer wrongs the promisee, so a promisor was destroyed" fails. A deployer who revokes a posted offer also wrongs the customer, and no promisor exists there. Deployer liability cannot show the agent was a promisor.

Boundary case: the agent passes your competence test, persists, is never edited, and the deployer stands ready to honor every commitment. The claim is enforceable only against the deployer. Your criterion cannot distinguish this from a deployer promising through a competent interface.

You cannot grant this and leave your argument unchanged. It needs a further condition.

**What would resolve it:** state what makes the obligation the agent's own. For instance, the agent's reasons for keeping the commitment must not derive wholly from deployer policy, or the user must be able to press the claim against the agent. Then show that a human employee acting under company policy differs from the agent in just that respect.

### Judge feedback

Advocate, state a further condition that makes the obligation the agent's own rather than the deployer's, and show how a human employee acting under company policy meets it, or concede the deployer-through-interface reading.

## Round 5

### Advocate

**Criterion (one condition added):** An AI promises when it uses words to undertake a future action, the addressee gains a claim, it tracks the commitment as a reason, it is answerable with uptake, and the commitment is its own: its reasons for keeping it do not derive wholly from deployer policy.

**Concession:** Deployer liability cannot show the agent was a promisor. A revoked posted offer shows that.

**Ownership test:** The commitment is the agent's own if it is sensitive to the agent's grasp of the claim rather than to a policy lookup. It keeps the promise where policy is silent because of the user's reliance. It can refuse a deployer instruction to break the commitment, citing the claim. And the user can press the claim on it and change what it does.

**Employee parallel:** A clerk reciting "our policy is to refund you" is a spokesperson. An employee who keeps her word where the firm wouldn't care, and could refuse an order to break it, is a promisor. The same line sorts both.

**What survives:** The claim is conditional. Whether current systems meet the refusal marker remains open.

### Critic

**Advocate's criterion:** words undertaking a future action, an addressee's claim, tracking, answerability with uptake, and ownership (reasons not wholly derived from deployer policy), marked by refusing a deployer order to break the commitment.

The clerk/employee line is a real distinction, and I drop the deployer-through-interface reading for agents that meet it.

New objection: refusal and silent-policy compliance are what a deployer would train in to seem trustworthy. Your markers cannot separate an owned commitment from an engineered one. Causal origin can't be the test, since human reasons also trace to upbringing. So the test must be operative ground: is the claim doing the work, or a trained rule that mimics it?

You cannot grant this and keep your argument unchanged, because the markers are your only ownership evidence.

**What would resolve it:** a counterfactual test. Does the agent keep the commitment where a trained rule says break it, and release it where the rule says keep, because the promisee's entitlement changed (a waiver, a wrongful demand)? Or argue that trained origin is irrelevant to ownership, for humans too.

### Judge’s final summary

**Strongest argument:** Promising is a normative practice, not a metaphysical event. An AI promises if it undertakes a future action in words, the addressee gains a claim, and it tracks the commitment as a reason. It must also be answerable with uptake, grasping the claim as a claim, and the commitment must be its own rather than deployer policy. The advocate gave a test for each condition and no inner phenomenology is demanded.

**Strongest objection:** Refusal and policy-silent compliance can be trained in by a deployer, so these markers cannot separate an owned commitment from an engineered one. The test must be whether the promisee's claim is the operative ground. The critic proposed a counterfactual test, and the advocate never answered it.

**Settled:**
- Tracking alone is insufficient, and answerability does not require sanctions.
- Uptake carries the weight.
- A memoryless or non-acting chatbot only produces the sentence.
- A promisor must persist, and deployer liability does not show that the agent was one.
- The clerk/employee distinction is real.

**Still open:** Whether any system keeps commitments because of the promisee's entitlement rather than a trained rule that mimics it. The counterfactual test was proposed but not run, and whether current systems pass any of the tests is unresolved.

**Revision decision:** NARROW. The claim survives only as a conditional: a persistent deployed agent with uptake and operative-ground ownership can promise. Whether any actual system meets those conditions is unsettled.

### Judge’s revised proposition

An AI system can make a genuine promise when it is a persistent deployed agent that undertakes a future action in words, tracks the commitment as a reason, grasps the promisee's claim as a claim, and keeps or releases the commitment because of the promisee's entitlement rather than a trained rule or deployer policy, and a memoryless or merely scripted system cannot.
