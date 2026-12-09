# PHIL166AI project log

For the research motivation, experiment chronology, transcript examples, and a six-slide presentation outline, see the [project history and presentation brief](docs/project-history.md).

## 2026-11-27 — Session 1: AI belief debates and iteration sweep — Ericli2005

**Research question.** Can repeated debate improve the proposition “An AI system can possess beliefs”? We looked for a direct answer to an objection, a case that separates competing definitions of belief, and a judge’s revision that preserves what the exchange established.

| Experiment | What we learned |
| --- | --- |
| Five advocate–critic exchanges, one closing judge summary | The speakers identified a real disagreement about whether belief requires conscious understanding. Later rounds reused medical diagnosis and trading examples without settling it. [Baseline transcript](runs/ai_belief/2026-11-27/2026-11-27_06-41-17Z_ai_belief_final-summary_live_gpt-4o-mini_r5_i01_a300_c300_j300.md) |
| Moderated pilots | Giving the judge a turn after each exchange introduced another source of repetition. It repeatedly flagged a medical example even when the advocate had switched examples. We limited interim interventions to a pass or a targeted instruction of up to 35 words, reserved the summary for the close, and required a separate one-sentence proposition. |
| First two-debate chain | The second debate began with the first judge’s exact revision and a fresh transcript. The revision already conceded that AI lacks human emotional experience. The judge repeatedly asked for examples of that concession, and the advocate eventually argued against its own side. A valid handoff can still produce a weaker discussion. [Second debate](runs/ai_belief/2026-11-27/2026-11-27_10-27-38Z_ai_belief_moderated_live_gpt-4o-mini_r5_i02_a300_c300_j300.md) |
| Word-limit and iteration sweep | Ran seven live five-debate chains with speaker caps of 100, 150, 200, 250, 300, 350, and 400 words. Each debate used five exchanges and the same model, `gpt-4o-mini`. The judge cap stayed at 300 words. We evaluated iterations 1, 3, and 5 within each chain, giving 21 checkpoints from 35 debates. All 28 handoffs matched the parent proposition and all 350 debater turns met their caps. [Sweep report and transcripts](experiments/2026-11-27_ai-belief-sweep.md) |

**Working baseline.** At 300 words in iteration 1, the critic conceded that a human belief can guide action without being consciously entertained, then narrowed its objection to how the belief was grounded in experience. At 150 words, learning from feedback gave the speakers a compact criterion to challenge. The 150-word judge nevertheless repeated iteration 2’s proposition verbatim in iteration 3. Evaluate dialogue quality and proposition quality separately.

**Limits.** No fifth iteration clearly improved on its first on the original question. At 400 words, discussion of hiring, lending, and accountability became more concrete while the criterion for belief remained open. These judgments cover one chain per cap on one topic. A useful follow-up would ask both speakers to apply their criteria to the same disputed case, then check whether the judge retains any distinction they establish.

**Repository handoff.** The Python runner supports per-role word caps and successive debates through `--iterations`. Each iteration saves a readable transcript and a JSON record with the exact prompts, turns, revised proposition, and parent filename. Filenames sort by UTC time and identify the topic, format, model, exchanges, iteration, and caps. [Run instructions](README.md)

## 2026-12-01 — AI-belief comparison with the original question carried through each iteration

The closing judge now receives the original question alongside the latest claim. In a two-iteration baseline with GPT-4o-mini, both answers described “belief-like states,” leaving open whether those states qualified as beliefs. The baseline used five exchanges and a 300-word cap.

GPT-6.2 Astra and Claude Opus 5.5 each completed three linked debates with two exchanges, a 150-word cap, low reasoning effort, and a 1,024-token ceiling per call. GPT distinguished a world estimate from a premise used in a drill and showed why a cautious action can conceal what the system expects. Claude initially required independently grounded content, then accepted the objection that even humans borrow concepts from experts. Its final debate identified a self-calibrating thermostat as a challenge to the revised criterion. These cases show sharper reasoning in these transcripts; model choice, exchange count, and word cap varied from the baseline. [Transcripts and run records](runs/ai_belief/2026-12-01/) · [Debate diagram](docs/debate-structure.md)

## 2026-12-06 — Alice's prompts and the 19-topic sweep

Merged Alice's role prompts and 18 new topics. Speakers can revisit a case when the judge requests it or a revised criterion changes the analysis. The independent critic can challenge the claim without seeing an advocate turn. The deception question now asks explicitly whether deception requires intent.

Three independent live trials per topic use the same moderated format and gpt-4o-mini. The false-belief control received SUSPEND in all three closing assessments, even though its third final sentence directly affirms that a person can hold a false belief. Read the actual proposition alongside the revision label when evaluating the controls. [Decisions, transcripts, and control answers](experiments/2026-12-06-topic-sweep.md)

## 2026-12-08 — Session 1: Direct rebuttals in the Sonnet topic sweep — Ericli2005

Revised the advocate, critic and judge prompts to distinguish answering an opposing inference from building a compatible case of one's own. Ran one five-exchange moderated debate on each of the 19 topics using Claude Sonnet 5.5 and 300-word caps. All 57 sampled replies engaged the opposing argument, compared with 45 of 57 in the December 6 audit. One Sonnet critic still asked how common a possible harm was. Model and prompts changed together. All 46 moderator instructions addressed the advocate, including eight before the advocate's first opportunity to reply. [Scoring notes and transcripts](experiments/2026-12-08-sonnet-rebuttals.md)

Ran separate three-iteration chains with GPT-6.2 Astra and Claude Fable 5.2 in every role, using identical prompts, five exchanges and 300-word caps. Both models completed 57 debates. Fable's final debate on faithful reasoning reports resumed from its iteration-two checkpoint. All 114 conclusions were verified against the closing turns, topic, model and parent chain. Both models kept the false-belief control intact. On AI belief, Astra retained a functional account while Fable moved from conditional to affirmative and back to conditional. [Verbatim conclusions and transcripts](experiments/2026-12-08-flagship-iterations.md) · [Excel table](experiments/2026-12-08-debate-conclusions.xlsx)


## 2026-12-09 — Session 1: Premise–conclusion versus prose — Ericli2005

Completed 38 comparisons of fresh five-exchange premise–conclusion debates with the first prose iteration for the same topic and model. Nine Claude Fable 5.2 debates resumed from saved responses after API credit was restored. Across 19 questions, one reviewer favored Claude’s prose arguments in 11 cases and numbered arguments in 3, with 5 ties. GPT-6.2 Astra had 7 numbered wins, 5 prose wins and 7 ties for arguments. Its numbered final verdict was preferred in 13 of 19 pairs, although seven used two sentences. [Paired conclusions and judgments](experiments/2026-12-09-format-comparison.md) · [Side-by-side CSV](experiments/2026-12-09-format-comparison.csv)
