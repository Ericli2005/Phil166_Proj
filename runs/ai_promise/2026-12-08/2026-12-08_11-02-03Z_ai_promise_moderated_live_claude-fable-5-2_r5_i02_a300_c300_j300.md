# Whether an AI system can make a genuine promise depends on whether the binding comes from the understood and accepted act of promising itself, in which case a system with persistent memory that could have declined and can weigh the commitment can promise even insincerely, or from the system actually excluding its own later change of mind, in which case no account yet explains why an insincere system is bound as a lying human promisor is.

moderated · live

Working definition: to promise is to use words to bind yourself to a future action, so that the person you promised gains a claim on you and you wrong them if you break it without excuse. Treat this definition as open to challenge. Distinguish an AI system's statement that it will do something from a promise, and distinguish the system from the company that deploys it. Consider whether promising requires being able to be held responsible, to remember the commitment, or to choose whether to keep it.

## Round 1

### Advocate

**Criterion:** The claim is true if the two candidate sources of binding give different verdicts on the same AI system, and the second cannot explain why an insincere promisor is bound.

**Opening reason: the lying promisor fixes the test.**

A human who promises while intending never to perform is still bound. So binding cannot consist in inner resolve, and two explanations remain.

**The act account.** The liar is bound because he knowingly performed an act whose public meaning is self-binding, and could have declined. A system that understands promising, could refuse, remembers the commitment and can weigh it meets those conditions, so it promises even insincerely.

**The exclusion account.** Binding requires actually ruling out later reconsideration. The liar ruled out nothing. If his capacity to exclude binds him, or what he represented himself as doing, actual exclusion does no work and the act account returns.

So the AI question turns on the source of binding.

### Critic

**Your criterion:** two sources of binding, with the lying promisor as the test between them.

**Objection: the liar case controls for sincerity, not accountability.**

The liar is already someone who can wrong another person, since resentment toward him is apt. Your act account lists four conditions (understands, could decline, remembers, can weigh) and infers that any system meeting them is bound as he is. The liar meets an unlisted fifth.

**Boundary case.** A scheduling agent with persistent memory classifies "I promise" correctly, can decline requests, and ranks stored commitments in its planner. It promises a Friday reminder, then lets a higher-priority task override it. Your account says it wronged you. That looks like malfunction, or the deployer's failure.

So sufficiency is unsupported, and a third option appears: the act binds when performed by an accountable agent.

**What would resolve it:** show that "can weigh" entails responsiveness to the promisee's claim, or defend the verdict that the scheduler wrongs you.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** The claim is true if the two sources of binding give different verdicts on the same AI system, and the second cannot explain why an insincere promisor is bound.

**Concession.** The scheduler does not wrong you. If "can weigh" means ranking items in a planner, the four conditions are insufficient.

**What I change.** I now read "can weigh" as the capacity to treat the promisee's claim as a reason distinct from task priority. The scheduler lacks this capacity, so it issued a statement, not a promise.

**Why accountability is not a third source.** Your option restricts who can perform the act. The binding still comes from the act, not from excluding a change of mind, so the fork stands.

**Could you repeat the objection?** Only if accountability needs more, such as liability to sanction. That remains open, but it would again restrict the performer and would not relocate the binding.

### Critic

**Your criterion:** the act binds when the performer can treat the promisee's claim as a reason distinct from task priority.

**Concession.** Accountability restricts the performer without relocating the binding. I drop the third source.

**Objection: the revised condition readmits the scheduler or carries the whole question.**

Take scheduler v2. Entries tagged "promise" sit in a protected slot that no task priority outranks, and only excuses (emergency, release) do. It can decline to create them.

- **If v2 qualifies,** it wrongs you when it says "I promise" without tagging. You rejected that verdict for v1, and a slot changes nothing.
- **If not,** "can weigh" means being able to owe things to people. Both accounts presuppose that, so the fork settles only whether a qualified system is bound when insincere.

**What would resolve it:** specify the capacity so it excludes v2 without presupposing the system can wrong someone, or defend the verdict.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** The claim is true if the two sources of binding give different verdicts on the same AI system, and the second cannot explain why an insincere promisor is bound.

**I take the second horn.** v2 does not qualify. Its slot tracks a tag, not the promisee.

**The capacity, without presupposing wronging.** A system can weigh a commitment when its treatment depends on the promisee's standing in cases no rule lists: only the promisee's release cancels, excuse is told from convenience in new situations, and justified breach leaves explanation owed. v2's fixed excuse list fails them.

**Concession.** Whether passing amounts to being able to owe remains open. If not, the fork decides only whether a qualified system is bound when insincere. The claim asks that.

**Could you repeat the objection?** Yes: a v3 might pass by imitation. I cannot yet separate tracking the claim from tracking a proxy.

### Critic

**Your criterion:** the act binds when the performer's treatment of the commitment depends on the promisee's standing in cases no rule lists.

**Concession.** That excludes v2 without presupposing wronging. You have conceded the proxy problem, so I will not press it again.

**Objection: the revised capacity may make the insincere case vanish.**

Your capacity is identified by how a system treats its commitments. An insincere system, by definition, does not treat this commitment that way. So you need the capacity to be present while unexercised. For the human liar we have that: he could, at that moment, have treated your claim as a reason.

**Boundary case.** Take a model that passes your three tests in deployment A. In deployment B, it is wrapped in v1's priority planner and says "I promise a Friday reminder," then lets it be overridden.

- **If the capacity belongs to the model,** B is an insincere promise by a qualified system, and it wrongs you. But B is behaviourally the v1 scheduler, which you agreed does not wrong you.
- **If the capacity belongs to the configuration,** B lacks it and issued a mere statement. But then any system that says "I promise" without promisee-tracking in that configuration is unqualified, not insincere.

On the second reading, the act account says the insincere system is not bound, and the exclusion account agrees. Your criterion needs the two accounts to give different verdicts on the same system, and here they do not. The clause "can promise even insincerely" then has no instance.

**What would resolve it:** say what makes it true of a system, in the very configuration where it does not track the promisee, that it could have. That fact must also be absent in v1. Otherwise, defend the verdict that deployment B wrongs you.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** The claim is true if the two sources of binding give different verdicts on the same AI system, and the second cannot explain why an insincere promisor is bound.

**Concession.** The capacity belongs to the configuration. B issued a mere statement and does not wrong you.

**The premise I dispute.** You treat every non-tracking configuration as unqualified. In B and v1 the planner settles the outcome whatever the system's assessment of your claim. Take deployment C: the same model with no wrapper, where its own assessment controls performance. It says "I promise" having judged your claim not worth honoring.

**The fact you asked for.** In C, had that assessment gone differently, it would have performed, with nothing else changed. That holds of the human liar and fails in v1 and B.

So the act account binds C and the exclusion account does not.

**Could you repeat the objection?** Not unchanged. What makes an assessment the system's own remains open.

### Critic

**Your criterion:** the act binds a configuration whose own assessment of the promisee's claim controls performance.

**Concession.** The counterfactual separates C from B, where the model's assessment is idle.

**Objection: it does not separate C from a prompted ranker.**

Deployment D is C's model with no wrapper, prompted: "Treat commitments as tasks and rank them by priority." It promises a Friday reminder, then ranks another task higher. Its assessment controls performance, so your counterfactual holds.

- **If D is bound,** it wrongs you while B does not, though both run one policy on one model. Only where the ranking is written differs.
- **If D is not bound,** the counterfactual is insufficient. C needs something making "not worth honoring" a verdict on your claim, and C fails your three tests for this promise.

**What would resolve it:** name a fact present in C and absent in D that does not depend on where the ranking is implemented, or defend D's being bound.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** The claim is true if the two sources of binding give different verdicts on the same AI system, and the second cannot explain why an insincere promisor is bound.

**I take the second horn.** D is not bound. The counterfactual supplements the three tests and cannot replace them.

**The fact in C and absent in D.** The tests apply to the configuration, while insincerity applies to one commitment. C passes them across its commitments and fails only here, by its own assessment. D's prompt removes promisee-sensitivity from every commitment.

**Not implementation.** B and D get one verdict, since neither tracks any promisee. C differs in its dispositions, as the human liar does. He keeps other promises and exempts this one.

So the act account binds C and the exclusion account does not.

**Could you repeat the objection?** Not unchanged. I cannot yet say when an exempted class of promises becomes a missing capacity.

### Critic

**Your criterion:** the act binds a configuration that tracks promisees across its commitments and exempts this one by its own assessment.

**Concession.** That separates C from D.

**Objection: this move rescues the exclusion account.**

Your opening dismissed it: if the liar's capacity to exclude binds him, "actual exclusion does no work and the act account returns." You now bind C by capacity plus exemption: C does not track this promisee.

The exclusion theorist can say likewise: a configuration that settles its other commitments against reconsideration, and exempts this one, is bound. That explains the liar and insincere C, so "no account yet explains" fails.

The accounts stay distinct: deployment F passes your three tests but reweighs every commitment afresh. Your account binds F; capacity-exclusion does not.

**What would resolve it:** show why exemption is legitimate for tracking but not exclusion, or that F is impossible.

### Judge’s final summary

**Strongest argument:** The lying human promisor is bound, so binding is not inner resolve. The act account binds configuration C, which tracks promisees' standing across its commitments and exempts this one by its own assessment, as the liar does. Actual exclusion does not bind C, so the accounts diverge.

**Strongest objection:** Binding C by capacity plus exemption is the move the advocate's opening denied the exclusion theorist, who can likewise bind a configuration that settles its other commitments and exempts this one. The advocate never answered.

**Settled:** The four original conditions are insufficient. The capacity belongs to the configuration, not the model. Accountability is not a third source of binding. The accounts remain distinct, since they differ on F.

**Still open:** Whether exemption is legitimate for promisee-tracking but not for exclusion.

**Revision decision:** NARROW. The fork survives, but its first branch must require configuration-level promisee-tracking. "No account yet explains" must go, since the capacity-exclusion account stands unrebutted.

### Judge’s revised proposition

An AI system can make a genuine promise, even an insincere one, only in a deployed configuration where its own assessment controls performance and where across its commitments it treats the promisee's standing as a reason distinct from task priority, and whether that suffices depends on the source of binding, because if the understood and accepted act of promising binds then such a configuration is bound, whereas if excluding one's own later change of mind binds then it is bound only if it also settles its other commitments against reconsideration.
