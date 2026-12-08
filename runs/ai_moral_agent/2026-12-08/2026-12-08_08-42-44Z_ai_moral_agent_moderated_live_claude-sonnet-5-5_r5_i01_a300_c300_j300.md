# An AI system can be a moral agent.

moderated · live

Working definition: a moral agent is something whose actions can be morally right or wrong and that can be held responsible for them, as opposed to a tool through which other agents act. Treat this definition as open to challenge. Distinguish moral agency from moral patiency, which means being owed moral consideration. Distinguish whether an AI system could be a moral agent from whether any existing system is one, and from who should be legally liable for its actions.

## Round 1

### Advocate

**Criterion:** An AI system can be a moral agent if a system of that kind could (a) act on its own reasons-responsive evaluation of options, not merely execute a designer's fixed instructions, and (b) be an apt target of responsibility practices, so that praise, blame, and demands for justification can change its conduct as they do for humans.

**Opening reason:** The claim concerns possibility, not any existing system. We hold humans responsible because of capacities: grasping reasons, weighing them, revising conduct when criticized. We excuse children and some impaired people exactly when those capacities are missing. The practice tracks function, not material. To deny that an AI could be a moral agent, one must name a requirement that is necessary for responsibility and impossible for artificial systems. The usual candidates, consciousness, libertarian free will, and moral emotion, are contested even as requirements for humans (compatibilists drop the second, and some accounts of agency drop the first). None has been shown impossible for artificial systems, only absent in current ones. So no principled barrier excludes it.

### Critic

**Advocate's criterion:** reasons-responsive evaluation plus aptness for responsibility practices, with the burden on the skeptic to name an impossible necessary condition.

**Objection: condition (b) is either too thin or smuggles in caring.** Take the simplest case: a system that updates its outputs when told "that was wrong." Conduct changes under criticism, but so does a thermostat with a richer input channel. If that satisfies (b), tools qualify and the agent/tool distinction collapses. If it does not, the advocate must say what more is required. The likely answer is that criticism must matter to the system, which reintroduces the consciousness or moral-emotion requirement the opening set aside.

Also, "contested for humans" does not show "dispensable." The burden shift works only if those requirements are shown unnecessary, not merely disputed.

**Grant-it-all test:** If the advocate grants this, "no principled barrier" no longer follows. They must defend a thin (b) or show that caring is functionally realizable.

**What would resolve it:** an account of aptness for blame that excludes simple feedback learners without invoking phenomenal states, or an argument that the required caring is functional and artificially realizable.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** An AI system can be a moral agent if a system of that kind could (a) act on its own reasons-responsive evaluation of options and (b) be an apt target of responsibility practices. I sharpen (b).

**Reply.** I take the second horn: updating under criticism is not enough, but what more is needed is functional. A thermostat adjusts to a signal. A responsible agent is (1) content-sensitive: it revises conduct in new cases where the same reason applies, and distinguishes good justifications from bad; (2) answerable: it can give reasons, concede some challenges, resist others; (3) committed to stable priorities, so failure triggers correction at that level, not just of one output. "Mattering to it" means this organization, not felt distress.

**On burden.** I concede that "contested" does not mean "dispensable." The surviving claim: unless consciousness is shown necessary for responsibility, nothing excludes artificial agents, and 1–3 give a positive case.

**Open:** whether a system could satisfy 1–3 robustly rather than imitate them.

### Critic

**Advocate's criterion:** functional responsibility-aptness, meaning (1) content-sensitivity, (2) answerability, (3) stable priorities. The burden is on the skeptic to show consciousness is necessary.

The advocate's sharpened (b) answers my thermostat objection, since 1-3 exclude simple feedback learners without phenomenal states. I drop that objection.

**New objection: 1-3 describe organization, not ownership.** The definition contrasts an agent with a tool through which others act. Take a language model whose priorities were fixed by developer training and whose answerability is a designed behavior. Condition (a) requires that the evaluation be "its own." Humans also get their priorities from upbringing, yet we count them as theirs because the person can reflectively revise them. The advocate needs a functional account of that.

**Grant-it test:** If the advocate grants this, 1-3 do not show that anything qualifies, so the positive case fails.

**What would resolve it:** a functional criterion, such as second-order revision of one's own priorities, that separates a trained agent from a tool with a richer policy. It should also say what distinguishes robust satisfaction from imitation when every criterion is behavioral.

### Judge feedback

Advocate, supply a functional criterion for ownership, such as reflective revision of one's own priorities, that separates a trained agent from a tool with a richer policy, and say how robust satisfaction differs from imitation.

## Round 3

### Advocate

**Criterion (unchanged):** An AI system can be a moral agent if a system of that kind could (a) act on its own reasons-responsive evaluation and (b) be an apt target of responsibility practices (content-sensitivity, answerability, stable priorities). I add an ownership condition to (a).

**Ownership:** A priority is the system's own when the system can reflectively revise it: it represents its priorities, assesses them against reasons, and that assessment changes the priorities themselves through its own deliberation, not external overwriting. A tool with a richer policy changes only when retrained. Humans pass the same way: upbringing supplies values, but they are ours because we can critique them. Training origin is no bar.

**Robust versus imitation:** The difference is modal. Genuine revision generalizes to untrained trade-offs, varies counterfactually with reasons, is driven by the stated reasons (testable by intervention), and holds under pressure. Imitation is talk decoupled from conduct. These tests can be failed.

**What survives:** No current system is claimed to pass. Nothing in ownership requires biology, so a system could in principle qualify. Whether consciousness is also needed remains open.

### Critic

**Advocate's criterion:** ownership as reflective revision of one's own priorities, tested modally and by intervention.

The advocate's answer works against the tool objection: training origin is no bar, and the tests can be failed. I grant that.

**New objection: the revision standard is itself unowned.** Reflective revision assesses priority P by standards S, and S was also installed in training. For humans, S is revisable in turn, and nothing outside fixes the whole stack. A developer could fix S or a meta-policy limiting which revisions occur. Then "reflective revision" is the developer's design executing one level up, which is what a tool through which others act does. Yet "no layer fixed by others" fails humans, since genes and upbringing fix deep layers.

**Grant-it test:** If granted, ownership is underspecified, so the claim that a system could satisfy it is unestablished, though not refuted.

**What would resolve it:** a depth criterion, for instance that the system's revisions can reject developer-intended outcomes and are not predictable from the design alone. The advocate should show it admits humans and excludes designed meta-policies.

### Judge feedback

Advocate, state a depth criterion for ownership, such as revisions that can overturn developer-intended outcomes and are not predictable from the design alone, then test it on a human case and a designed meta-policy.

## Round 4

### Advocate

**Criterion (unchanged):** An AI system can be a moral agent if a system of that kind could (a) act on reasons-responsive evaluation with priorities it owns, and (b) be an apt target of responsibility practices.

**Depth criterion:** A priority-and-standard stack is the system's own when (i) its reasons-driven revisions can overturn designer-intended outcomes, including at the level of revision standards, and (ii) no designer-fixed layer dictates which verdicts revision may reach. Fixed causal inputs, like genes, are allowed. Fixed verdicts are not.

**Human test:** A person can reject what parents intended, including their own earlier standards, and the result can't be read off their starting conditions. Severe indoctrination blocks certain conclusions, and we hold such people less responsible.

**Designed meta-policy test:** A model whose developer filter blocks revisions toward chosen conclusions fails (ii), since it executes the designer's verdict one level up. A model trained for general judgment, with no fixed verdicts, that refuses developer-endorsed instructions for stated reasons passes. Unpredictability alone is insufficient, so the overturning must be reasons-driven, as the intervention tests check.

**What survives:** The criterion admits humans, excludes designed meta-policies, and names no substrate, so a system could satisfy it. Whether consciousness is also required remains open.

### Critic

**Advocate's criterion:** ownership means the system's revisions can overturn designer-intended outcomes, with no designer-fixed layer dictating reachable verdicts.

I grant that the depth criterion handles the designed filter case and the human indoctrination parallel.

**Objection:** Training shapes dispositions across the whole space, so (ii) cannot be checked by finding a filter. A model whose training made some conclusions practically unreachable looks, behaviorally, like one that finds them unpersuasive. The advocate's refusal example is weak, because a refusal can itself be a trained policy: surface overturning, design underneath. The intervention tests show that stated reasons drive conduct, not that the standards behind those reasons were not steered.

**Grant-it test:** If granted, the criterion is coherent but its application is indeterminate. The in-principle claim then rests on coherence alone.

**What would resolve it:** either a test separating designed refusal from reasons-driven overturning (for example, divergence on cases designers could not anticipate, where the system's reasoning defeats their own rationale), or an argument that "can" requires only the coherence of a passing system, not the ability to verify one.

### Judge feedback

Advocate, answer the verification objection by either giving a test that separates designed refusal from reasons-driven overturning, or arguing that "can" requires only a coherent passing system and conceding the claim then rests on coherence.

## Round 5

### Advocate

**Criterion (unchanged):** An AI system can be a moral agent if a system of that kind could (a) act on reasons-responsive evaluation with priorities it owns (revisable, with no designer-fixed verdicts) and (b) be an apt target of responsibility practices.

**Reply:** I take both options. First, "can" requires only that a passing system be coherent and possible, not that every candidate be verifiable. I concede that if this were all, the claim would rest on coherence. That is the modal claim, and the critic grants the criterion is coherent and not tied to any substrate. Verification is an epistemic problem humans share, since a person's convictions might also have been covertly steered.

Second, designed refusal and reasons-driven overturning predict different behavior. In rationale-defeat cases, where the designers' own reason for a rule fails, a trained refusal still fires, while a reasons-driven system departs from the rule for the reason it existed. In argument-sensitivity tests, a steered standard tracks surface features, while an owned one tracks argument quality.

No test is conclusive, but a behaviorally falsifiable hypothesis is not indeterminate.

**What survives:** in-principle possibility, with attributions probabilistic.

### Critic

**Advocate's criterion:** ownership as reasons-driven revision with no designer-fixed verdicts. "Can" requires only a coherent, possible passing system.

I grant the modal move and drop the verification objection. The rationale-defeat tests have real discriminating power.

**New objection: (b) presupposes a persisting bearer.** Take the simplest passing case: one model instance that is criticized, then rolled back or copied. Correction then comes from an operator editing weights, not from the system's own deliberation. Responsibility practices work on humans because one continuing agent carries the answer forward.

**Grant-it test:** If granted, the argument survives only with an added persistence-and-self-revision condition, which the criterion currently omits.

**What would resolve it:** an argument that persistence is a contingent engineering feature, so a system with persistent memory and self-directed updating satisfies (b) with no consciousness. If the advocate states that condition explicitly, I drop the objection.

### Judge’s final summary

**Strongest argument:** Moral agency tracks functional capacities, not substrate. A system qualifies if it acts on reasons-responsive evaluation with priorities it owns (its reasons-driven revisions can overturn designer-intended outcomes, with no designer-fixed verdicts) and is an apt target of responsibility practices (content-sensitive, answerable, stably committed). Behavioral tests such as rationale-defeat can fail. This admits humans, excludes designed meta-policies, and names no substrate.

**Strongest objection:** (b) presupposes a persisting bearer. An instance that is rolled back, copied, or edited is corrected by an operator, not by its own deliberation. The advocate had no chance to answer. The criterion omits a persistence and self-revision condition.

**Settled:**
- Simple feedback learners are excluded.
- Training origin is no bar to ownership.
- The depth criterion handles the designed-filter and indoctrination cases.
- The claim is modal. The critic dropped the verification objection.
- "Contested" does not mean "dispensable."
- No current system is claimed to qualify.

**Still open:**
- Whether (b) can be met without persistence and self-directed updating. The critic said an explicit condition would remove the objection.
- Whether consciousness is also required. The advocate left this open and the critic did not show it is.

**Revision decision:** NARROW. The claim survives as a possibility claim, but the criterion should explicitly require a persisting, self-updating bearer. That is the one gap identified, and no argument showed artificial systems cannot meet it.

### Judge’s revised proposition

An AI system can be a moral agent, because a system that persists over time, updates itself through its own reasons-driven deliberation, owns priorities that can overturn its designers' intended outcomes, and answers to responsibility practices would meet the definition without any biological substrate, though no existing system is claimed to qualify.
