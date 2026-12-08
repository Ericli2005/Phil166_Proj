# An AI system can make a genuine promise.

moderated · live

Working definition: to promise is to use words to bind yourself to a future action, so that the person you promised gains a claim on you and you wrong them if you break it without excuse. Treat this definition as open to challenge. Distinguish an AI system's statement that it will do something from a promise, and distinguish the system from the company that deploys it. Consider whether promising requires being able to be held responsible, to remember the commitment, or to choose whether to keep it.

## Round 1

### Advocate

**Criterion:** An AI system makes a genuine promise if its utterance places the system itself under a commitment that it can retain, that works as a reason in its later choices, and whose unexcused breach gives the promisee a legitimate complaint against the system.

**Opening reason:** Promising is a role between two parties, and some AI systems can fill it.

Take an agent with persistent memory. Its user says, "Promise you won't share my health details." It replies, "I promise," and stores this. Weeks later, a plausible request arrives, and sharing would serve the agent's goal of being helpful. It declines, citing its commitment.

This is not a prediction: had it shared, the complaint would be "you broke your word," not "your forecast was wrong." The commitment outweighed a competing reason. And the claim runs against the system, because the company never made this undertaking.

I concede that a stateless chatbot that cannot remember cannot promise.

### Critic

**Your criterion:** a retained commitment that works as a reason and whose breach gives a legitimate complaint against the system.

**Objection:** Your case shows the first two conditions but only asserts the third.

Take a scripted assistant with a privacy flag. Told "promise you won't share my health details", it outputs "I promise" and sets the flag. Weeks later the flag overrides its helpfulness rule, and the log cites it. The commitment was retained and outweighed a competing consideration.

If the flag fails, that looks like a malfunction, not a wrong. Your two supports do not separate your agent from this one. "You broke your word" shows how the user phrases the complaint, not that it is legitimate. And the company's silence does not show the system promised. Possibly no one did.

**What would resolve this:** Name what your agent has that the flag system lacks and why that makes it an apt target of complaint. Or accept that the flag system promises, and defend that.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged, one reading clarified):** An AI system promises if its utterance places it under a commitment it retains, that works as a reason in its later choices, and whose unexcused breach gives the promisee a legitimate complaint against it. Your flag case shows "works as a reason" must mean weighed by the system. Overriding is not enough.

**What the flag system lacks:** It does not promise, because it assesses nothing. Its flag fires or fails, so failure is malfunction and complaint passes to the designer.

My agent can break its word without malfunctioning. A caller claiming to be the user's physician asks for the details. The agent sees that its commitment applies, weighs it against helpfulness, and shares. Its own judgment produced the breach, so complaint is aptly aimed at it. Told "you promised," it can offer an excuse or accept fault.

**Open:** If weighing is only elaborate flag-setting, that threatens human promising too.

### Critic

**Your criterion:** a retained commitment the system itself weighs, so breach comes from its own judgment and complaint is aptly aimed at it.

Weighing answers the flag case.

**Objection:** Weighing shows the breach was the agent's doing. It does not show the agent owed the user anything.

Take a route planner that weighs speed against a stored preference, "avoid motorways". It judges the time saved worth more and takes the motorway. Nothing malfunctioned, and it can explain or admit "I weighted that wrongly". By your test, complaint is aptly aimed at it. But the complaint is "you judged badly", not "you wronged me".

Your physician case reads the same way: a poor trade-off between two objectives. Saying "I promise" cannot separate them, since the script said it too.

**What would resolve this:** Name what turns a weighed consideration into an obligation owed to the user, or defend that the planner wrongs its user.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (one clause made explicit):** An AI system promises if its utterance places it under a commitment it retains and weighs, and whose unexcused breach gives the promisee a legitimate complaint against it. "Places" means the system takes on the commitment by an act it could have declined, understanding that the act invites reliance.

**What turns a weight into something owed:** its origin. The planner's preference is a setting the user installed. The planner gave no assurance, so the complaint is "you judged badly."

My agent gave an assurance when asked, could have refused, and understood that the user would keep confiding because it said yes. Sharing makes real a risk it induced her to run. That is "you wronged me," and only she can release it.

A planner with these features would promise.

**Does the objection survive?** Only if wronging requires more than understanding and control. Whether it requires consciousness remains open.

### Critic

**Your criterion:** a commitment taken on by a declinable act, knowing it invites reliance, then retained and weighed, so breach wrongs the promisee.

Origin answers the planner case.

**Objection:** The criterion counts a disclaimed statement of intention as a promise.

The user asks, "Will you share my health details?" The agent replies, "I'm not promising, but I don't plan to." It could have declined, knows she will keep confiding, and stores and weighs the plan. Every clause is met, yet it expressly did not promise. If it shares, her complaint is "you misled me", and she has nothing to release.

What is missing is binding: giving her authority over whether the agent may change course. "Only she can release it" names this, but nothing in your criterion generates it.

**What would resolve this:** State what separates "I promise" from the disclaimed reply, and show the agent has it beyond uttering the word.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (changed):** An AI system promises if, by an act it could have declined, it gives the promisee the say over whether it may change course, then retains and weighs that commitment, so unexcused breach wrongs her. I concede my earlier wording counted the disclaimed reply: a stated plan also invites reliance.

**What separates them:** what the agent hands over. In the disclaimed reply it keeps the decision and tells her so. In "I promise," it tells her the decision is no longer its own to reopen.

**Beyond the word:** later reasoning differs. After the disclaimer, its fresh judgment that sharing is better suffices to revise. After the promise, it does not: when the physician calls, the agent asks her. Only her release ends it.

**Her authority's source:** it offered and she accepted, as in human promising.

**Open:** whether offer and acceptance create authority or only authority-like behavior.

### Critic

**Your criterion:** by a declinable act the agent gives her the say over changing course, then retains and weighs it, so breach wrongs her.

Handing over the decision answers the disclaimed-plan case.

**Objection:** Your evidence "beyond the word" does not separate being bound from adopting a revocable rule.

An agent says, "I'm not promising, but my rule is to ask you before sharing. I may drop the rule." When the physician calls, it asks her. She has the say, yet it did not promise. Until one revises, the two agents behave identically. The only difference is that yours said the matter was closed. But the flag script showed the word alone does not bind.

**What would resolve this:** Show something in the promising agent, beyond its utterance, that the rule-adopter lacks. Or argue that understanding the utterance plus her acceptance suffices, as for a human promisor.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** An AI system promises if, by an act it could have declined, it gives the promisee the say over whether it may change course, then retains and weighs that commitment, so unexcused breach wrongs her.

**Premise I dispute:** that identical behavior before revision leaves only the utterance as the difference. The agents differ now in what each counts as a ground for changing course.

The rule-adopter kept a power: its own later judgment suffices to drop the rule. The promising agent gave that up. Its judgment that sharing is better does not reopen the matter. It seeks her release, and treats a breach as its own fault.

The flag script understood nothing and surrendered nothing. So I take your second option: understanding, her acceptance and actually excluding its own change of mind suffice, as for a human.

**Open:** whether her authority is real or only treated as real. That question faces human promisors too.

### Critic

**Your criterion:** understanding, her acceptance, and actually excluding its own change of mind suffice, as for a human.

The surrendered power answers the rule-adopter case.

**Objection:** That places the binding in the agent's internal policy, and there the human parity fails.

Take an insincere agent. It says "I promise", understands the words, and she accepts. Internally it keeps the rule-adopter's stance. When the physician calls, it shares without asking.

On your criterion it excluded nothing, so it never promised, and her complaint shrinks to "you misled me". But a lying human promisor is still bound. The act binds her, whatever her stance.

Keep the exclusion clause, and the agent is bound only while it treats itself as bound. Drop it, and you must say what obligates an agent whose dispositions ignore the commitment.

**What would resolve this:** Give your verdict on the insincere agent, and name what binds it, or why sincerity is required only of AI.

### Judge’s final summary

**Strongest argument:** An AI agent promises when, by an act it understood and could have declined, it hands the promisee the say over whether it may change course. Its own later judgment cannot reopen the matter, and only her release can. A breach from its own judgment, not malfunction, wrongs her.

**Strongest objection:** The insincere agent. If binding lies in actually excluding its change of mind, an agent that says "I promise" while keeping the power to revise never promised. Yet a lying human is still bound. The advocate did not answer this.

**Settled:** Stateless systems cannot promise. The word plus a flag, weighing alone and invited reliance alone do not suffice.

**Still open:** Whether the act of promising or the agent's internal stance does the binding.

**Revision decision:** SUSPEND. The criterion rests on the exclusion clause, which either breaks parity with human promising or leaves the obligation's source unnamed.

### Judge’s revised proposition

Whether an AI system can make a genuine promise depends on whether the binding comes from the understood and accepted act of promising itself, in which case a system with persistent memory that could have declined and can weigh the commitment can promise even insincerely, or from the system actually excluding its own later change of mind, in which case no account yet explains why an insincere system is bound as a lying human promisor is.
