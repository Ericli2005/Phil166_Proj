# Can AI improve a philosophical claim by debating itself?

**PHIL166AI project history and presentation brief · Eric Li and Alice Liang · November–December 2026**

Our opening claim was “An AI system can possess beliefs.” Three debates later, what would make its replacement better? A critic might have exposed an assumption, an advocate might have narrowed the claim for a good reason, or both might have found a case on which their definitions give different answers. A longer sentence alone tells us little. Across 238 archived live debates, we found examples of genuine progress on particular objections. Our experiments leave open whether iteration reliably improves the final philosophical judgment. [Project proposal](<../PHIL166AI Project Proposal.pdf>) · [Dated research log](../project_log.md)

## Why build a debate?

The proposal borrowed the idea of thesis, antithesis, and synthesis. Giving an AI three jobs let us inspect a philosophical revision as it happened. Which premise did the critic attack? What did the advocate give up? Did the judge’s next sentence preserve what the exchange established? We cared about clarity, logical consistency, handling of objections, and philosophical depth. We worried that a system could make the same assumption sound more sophisticated every time it repeated it. Eric’s remit was the Python and API infrastructure. Alice’s was the role prompts, experimental settings, and evaluation topics, informed by her experience designing negotiation simulations and debriefs. [Proposal](<../PHIL166AI Project Proposal.pdf>) · [Alice’s prompt and topic notes](prompt-and-topic-notes.md)

## How the experiment evolved

| Stage | Archived live debates | What happened and why it mattered |
| --- | ---: | --- |
| **Nov 27 · Build and pilot** | 5 | We separated role prompts and model settings from the shared API client and debate formats. The code supports a critic that reads the advocate’s case and a critic that reasons independently. For the live pilots we used a closing-summary format and then a moderated dialogue. GPT-4o-mini repeatedly returned to medical diagnosis and trading. An early moderator even flagged an example after the advocate had moved on. We shortened feedback, reserved summaries for the close, and made the next claim a separate sentence. [Baseline transcript](../runs/ai_belief/2026-11-27/2026-11-27_06-41-17Z_ai_belief_final-summary_live_gpt-4o-mini_r5_i01_a300_c300_j300.md) · [First linked-debate pilot](../runs/ai_belief/2026-11-27/2026-11-27_10-27-38Z_ai_belief_moderated_live_gpt-4o-mini_r5_i02_a300_c300_j300.md) |
| **Nov 27 · Vary length and repetition** | 35 | We ran seven five-debate belief chains, one at each speaker cap from 100 to 400 words in steps of 50. We reviewed iterations 1, 3, and 5, giving 21 checkpoints that shared earlier debates within each chain. At 300 words the critic conceded that a human can hold a belief without consciously entertaining it, then pressed the narrower issue of how the belief is grounded. No fifth iteration clearly surpassed its first on the original question. Five exchanges and a 300-word cap became our working setting. [Sweep design and all 21 checkpoints](../experiments/2026-11-27_ai-belief-sweep.md) |
| **Dec 1 · Keep the original question in view** | 8 | A discussion of belief could turn into one about responsibility for AI decisions. We asked the closing judge to answer the original question throughout the chain. A two-iteration GPT-4o-mini baseline still yielded “belief-like states.” Shorter three-iteration chains with GPT-6.2 Astra and Claude Opus 5.5 produced more discriminating cases, including a cautious action that conceals what the system expects. Those trials used two exchanges and 150 words per speaker, so both settings and model changed. [December 1 transcripts](../runs/ai_belief/2026-12-01/) |
| **Dec 2–6 · Add topics and controls** | 57 | Alice’s changes asked the advocate to state a criterion and the critic to say what would resolve its objection. The judge could keep a defensible claim. We expanded to 17 philosophical topics, including friendship, deception, and the ethics of cognitive offloading, plus two controls. We ran three fresh GPT-4o-mini trials per topic. The judge chose SUSPEND 49 times and NARROW eight times. It chose SUSPEND in all three false-belief controls, even when its closing sentence affirmed that people can have false beliefs. That discrepancy made reading the actual sentence essential. [Design notes](prompt-and-topic-notes.md) · [Three-trial results](../experiments/2026-12-06-topic-sweep.md) |
| **Dec 8 · Test direct rebuttal** | 19 | After auditing the December 6 replies, we removed the advocate’s obligation to introduce another reason every turn. We gave both speakers a test for sidestepping and the judge examples of how to intervene. Claude Sonnet 5.5 then debated each topic once. The comparison below uses replies paired with the opponent turn they answered. [Rebuttal audit and sampled turns](../experiments/2026-12-08-sonnet-rebuttals.md) |
| **Dec 8 · Compare complete iteration chains** | 114 | GPT-6.2 Astra and Claude Fable 5.2 each filled all three roles in their own runs. Each model debated each of the 19 topics through three iterations with the same prompts, five exchanges, 300-word caps, and medium reasoning effort. This yielded 38 chains and 114 one-sentence conclusions. We verified the model, the closing turn, and every child’s starting claim and fresh history. [Verbatim comparison and transcripts](../experiments/2026-12-08-flagship-iterations.md) · [Excel workbook](../experiments/2026-12-08-debate-conclusions.xlsx) |

## How to explain one iteration

1. Start with the original question, a claim to defend, and a short context. For belief, the proposed starting definition was a state that guides inference and action and can be mistaken. The speakers could challenge that definition. [Belief topic](../topics/ai_belief.json)
2. One **exchange** consists of an advocate turn followed by a critic turn. Both see the dialogue so far. After each of the first four exchanges in the final design, the judge can pass or give one instruction of up to 35 words. Both speakers see any instruction. [Debate diagram](debate-structure.md)
3. After the fifth critic, the judge assesses the strongest argument and objection, identifies what is settled or open, and chooses KEEP, NARROW, BROADEN, REVERSE, or SUSPEND. A separate closing call returns one sentence answering the original question. That completes one **iteration**. [Closing assessment prompt](../debaters/judge/summary.md) · [Closing proposition prompt](../debaters/judge/proposition.md)
4. The next pair of speakers starts with that exact sentence, the original context, and fresh dialogue. The closing judge receives the unchanged original question in every iteration. This design tests whether an improvement survives in the proposition itself. A reason developed in the preceding transcript can disappear at the handoff. Each JSON record preserves the prompts, inputs and replies, and an accompanying Markdown file renders the dialogue. [Runner and transcript guide](../README.md)

## Two pieces of evidence to put on screen

### 1. Did the speakers actually answer each other?

In the December 6 friendship trial, the critic asked how we could distinguish genuine care from its simulation. The advocate described a tutoring bot whose encouragement made a student feel supported. The critic could grant everything about the student’s experience and still ask whether the **tutor** cared. That became our practical test for a sidestep. [GPT-4o-mini friendship transcript, round 2](../runs/ai_friendship/2026-12-06/2026-12-06_11-35-40Z_ai_friendship_moderated_live_gpt-4o-mini_r5_i01_a300_c300_j300.md#round-2)

With the revised prompts, Sonnet’s critic proposed a system that maximizes a person’s mood score. The advocate pointed out that flattery could raise the score while harming the person. The critic replied, **“Your answer defeats the mood-score thermostat, and I drop that case.”** It then proposed a harder system that optimizes what the user would endorse after reflection. We can identify what the first objection established, why the critic withdrew it, and what remained open. [Sonnet friendship transcript, round 2](../runs/ai_friendship/2026-12-08/2026-12-08_08-41-24Z_ai_friendship_moderated_live_claude-sonnet-5-5_r5_i01_a300_c300_j300.md#round-2)

| Main move in a sampled reply | Dec 6 · GPT-4o-mini | Dec 8 · Sonnet 5.5 |
| --- | ---: | ---: |
| Addressed a specific premise, inference, or example, or made a substantive concession | 45 | 57 |
| Acknowledged the objection, then mainly developed its own case | 10 | 0 |
| Answered a different, compatible claim | 2 | 0 |

One reviewer scored 57 replies in each batch. December 6 contributed one reply from each of 57 debates. December 8 contributed an early, middle, and late reply from each of 19 debates. This measures engagement, including weak but relevant rebuttals. Model and prompts changed together. All 46 Sonnet moderator interventions addressed the advocate, and eight came before the advocate’s first chance to answer. The judge passed on the other 30 occasions, leaving us little evidence about how it handles a critic who sidesteps. [Scoring method, borderline example, and moderator counts](../experiments/2026-12-08-sonnet-rebuttals.md)

### 2. Did the conclusion improve when the debate started over?

The belief question produced different trajectories under matched settings. These cells paraphrase the closing judges. [All exact statements](../experiments/2026-12-08-flagship-iterations.md)

| Model | Iteration 1 | Iteration 2 | Iteration 3 |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Yes, when an AI treats its fallible assessments as true and reasons and acts on them. | Repeats the first sentence verbatim. | Yes, with the assessments functioning as standing conclusions about the world. |
| Claude Fable 5.2 | Conditional. Does a route-planning spreadsheet already meet the minimum for belief? If it does not, what excludes it? | Yes. Even on a richer account, a self-maintaining artificial system could have its own ends and standards of error. | Conditional again. What in the system’s own organization makes a state answerable to the world and distinguishes it from a stored control setting? |

Consider Fable’s example of a reserve margin. We can ask whether someone set it too conservatively. Under what conditions could the system itself regard an internal estimate as *mistaken*? The debate locates a burden of argument while leaving it open. Astra largely preserves its starting answer. Stability was appropriate on the false-belief control, where both models returned the same sentence in all three iterations, “A person can hold a false belief.” On the first-cause control, both judges identified the counterexample of an infinite backward chain. Every event in it could have a cause while the chain has no first member. [Fable’s final belief debate](../runs/ai_belief/2026-12-08/2026-12-08_11-07-20Z_ai_belief_moderated_live_claude-fable-5-2_r5_i03_a300_c300_j300.md) · [Belief and control results](../experiments/2026-12-08-flagship-iterations.md)

## What we would tell a professor

**Our strongest finding is local.** A debate can expose the exact inference in dispute and produce a concession that changes the next move. That is a recognizable philosophical achievement even when the question stays open. We have much weaker evidence that adding iterations improves a final thesis. Each flagship model judged its own arguments, each topic had one chain per flagship model, and we have no blind expert ratings or matched single-answer baseline. A model’s concession, agreement between models, and a more qualified final sentence each require independent assessment. [Iteration results](../experiments/2026-12-08-flagship-iterations.md) · [Evaluation criteria in the proposal](<../PHIL166AI Project Proposal.pdf>)

**A six-slide presentation could follow this sequence.**

| Slide | What to show |
| --- | --- |
| 1 · The question | Put “An AI system can possess beliefs” on screen. Ask the audience what a third draft would have to accomplish to count as progress. |
| 2 · The method | Use the debate diagram. Point to the one sentence that crosses the boundary between iterations. |
| 3 · Why the design changed | Use the tutoring-bot reply. Let the audience say which part of the critic’s question remains unanswered. |
| 4 · A rebuttal you can see | Show the flattery counterexample, the critic’s concession, and the 45/57 versus 57/57 counts. Identify the simultaneous model and prompt changes. |
| 5 · What three iterations bought | Show the two belief trajectories beside the stable false-belief control. Explain why changing one’s answer and improving it are separate judgments. |
| 6 · The open experiment | Give blind raters the opening and closing claims in shuffled order, score them using the proposal’s four criteria, and compare debate with a single-model answer using a matched token budget. Repeat chains and hold the model fixed when testing the rebuttal prompt. These are proposed tests. |
