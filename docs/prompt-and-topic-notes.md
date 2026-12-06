# Prompt and topic drafts (Alice)

This branch replaces the role prompts and adds new topics. The table lists each file.

| File | Replaces / adds | Used when |
|---|---|---|
| `debaters/advocate/system.md` | replaces | every debater turn |
| `debaters/critic/system.md` | replaces | every debater turn |
| `debaters/judge/feedback.md` | replaces | judge's PASS-or-instruction between exchanges |
| `debaters/judge/summary.md` | replaces | judge's closing assessment |
| `debaters/judge/proposition.md` | replaces | judge's one-sentence answer, which becomes the next debate's claim |
| `topics/*.json` (18 additions) | adds | pick one with `--topic topics/NAME.json` |

The moderated format (the one Eric's experiments use) doesn't use `debaters/judge/system.md`, so it isn't changed here.

## What changed and why

Each change targets a problem from Eric's `project_log.md` and the November 27 sweep.

| Problem in Eric's runs | Change |
|---|---|
| Speakers talked past each other: one meant functional belief, the other meant conscious belief | The advocate states a **fixed criterion** each turn. The critic names that criterion and attacks it directly. |
| The same examples came back again and again (medical diagnosis, trading algorithm) | Speakers may revisit a case to answer an objection, follow the judge, or test a revised criterion. They must say what the comparison adds. |
| The advocate ended up arguing against its own side | The advocate may concede or narrow the claim, but must defend the strongest version that survives. |
| The debate drifted into hiring, lending and accountability | Both debaters must connect ethical points to whether the claim is true, or drop them. |
| The critic's objections never got resolved | The critic says **what would make it drop the objection**, as in a negotiation where each side says what it needs to settle. |
| The judge kept flagging the same medical example | The judge has a priority list for intervening and doesn't repeat an instruction the speaker already followed. |
| The judge copied the previous sentence word for word, or added vague hedges | The closing summary must end with a **revision decision**: KEEP, NARROW, BROADEN, REVERSE or SUSPEND, with a reason. The one-sentence answer must follow it and avoid hedges like "belief-like" unless it defines them. |

**KEEP is allowed on purpose.** If the claim survived the debate, keeping it is the honest result. Forcing a change every round would create fake "progress," which is one of the failure modes in your proposal.

## Rules from Eric's code that the judge prompts follow

The program rejects a judge reply and asks again (up to three times) if:
- **Feedback** isn't exactly `PASS`, or one sentence of 35 words or fewer starting with `Advocate, `, `Critic, ` or `Both, `.
- **The one-sentence answer** contains a `?`, a `!`, a line break, or any period before the final one.

That's why the prompts ban abbreviations like "e.g." If you edit these files, keep those lines.

The code also adds a word limit to every prompt, plus a paragraph telling debaters to respond to judge feedback, so the drafts don't repeat either.

## Topics

### Linked to the class readings

| File | Question | Readings it connects to |
|---|---|---|
| `ai_belief.json` (Eric's) | Can an AI system possess beliefs? | Goldstein & Lederman |
| `ai_desire_talk.json` | Can "the chatbot wants to help you" be literally true? | Goldstein & Lederman; Roberts |
| `llm_interlocutor.json` | Is there a definite entity you talk to in a chatbot? | Chalmers |
| `ai_agency.json` | Can an AI system be a genuine agent? | Wooldridge; Dung; Gibson |
| `ai_moral_agent.json` | Can an AI system be a moral agent? | Gibson (normative competence) |
| `ai_friendship.json` | Can a human be friends with an AI? | Danaher; Heltron; Lott & Hasselberger |
| `one_sided_care.json` | Can a relationship be good for you if the other side doesn't care? | Sahebi & Parvizi-Wayne; Kopec et al. |
| `ai_deception.json` | Can an AI deceive without intending to? | Park et al.; Jones & Bergen |
| `cot_faithfulness.json` | Can a chain of thought faithfully report the model's reasoning? | Korbak et al.; Wei et al. |
| `tech_value_neutral.json` | Is technology value-neutral? | Miller |
| `cognitive_offloading.json` | Does relying on AI to think make you worse off? | Noorbehbahani & Oyibo |

The topic contexts use standard framings, such as Aristotle on friendship and interpretationism versus fictionalism. They don't state any paper's specific argument, so check them against the readings before running.

**The readings give you a way to evaluate the system.** For each topic, write down the main arguments and objections in the published paper. Then check whether the debate rediscovers them, misses them, or goes past them. You can run two versions of each topic:
1. **Without the reading:** the context as drafted. This tests whether the system rediscovers what philosophers already argued.
2. **With the reading:** add the paper's thesis to `context`. This tests whether the system can push the argument further than the paper.

### Other topics

| File | Question |
|---|---|
| `ai_promise.json` | Can an AI system make a genuine promise? |
| `secret_wrong.json` | Can a person be wronged by something they never find out about? |
| `deepfake_dead.json` | Does a fabricated video of a dead person wrong that person? |
| `lying_to_chatbot.json` | Is it wrong to lie to an AI chatbot? |
| `negotiation_fairness.json` | Can a voluntary deal be unfair because one side had worse alternatives? |
| `llm_understanding.json` | Can a language model understand a sentence? (Chinese Room) |
| `control_first_cause.json` | Control: a claim with a known flaw |
| `control_stable_claim.json` | Control: a claim that should survive |

### The two controls

These test the system itself rather than a philosophical question. Don't share the expected answers with the models.

- **First cause:** "Since every event has a cause, there must be a first cause." A good run should find at least one known flaw. (1) The premise doesn't rule out an infinite chain of causes. (2) A first cause would itself have no cause, which contradicts the premise unless the first cause isn't an event. Over the iterations, the judge should REVERSE or NARROW the claim. If the claim just gets more polished, that's evidence of "sophistication without validity."
- **False belief:** "A person can hold a false belief." This is about as safe as a claim gets. The right outcome is KEEP. If the system keeps adding qualifications, it's revising for the sake of revising.

## Suggested first experiment

1. Run `ai_belief.json` with the **new prompts** and the **same settings** as one of Eric's Dec 1 runs (same model, 2 exchanges, 150 words, 3 iterations). Then compare the two sets of transcripts. Changing only the prompts is the only way to tell whether the prompts helped.
2. Run both controls with the new prompts.
3. Then try two or three of the new topics.
