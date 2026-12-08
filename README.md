# PHIL166AI dialectical debate

Can repeated debate improve a philosophical proposition? The [project proposal](<PHIL166AI Project Proposal.pdf>) sets out the research question. This scaffold runs an advocate, critic, and synthesizing judge over a topic for a configurable number of rounds.

## Run an offline debate

[Diagram of the moderated debate and iteration loop](docs/debate-structure.md)

`python -m debate` runs the AI-belief baseline offline: one moderated debate, five exchanges, and a 300-word cap per speaker. This setting produced the clearest direct reply in the November 27 sweep. Use `python -m debate --live --iterations 2` to compare two successive answers to the same original question.

From the repository root, with Python 3.10 or later, run either command. The runner uses the Python standard library.

```powershell
python -m debate --format sequential --rounds 2
python -m debate --format independent --rounds 2
```

Both commands print the path of a JSON transcript under `runs/<topic>/<YYYY-MM-DD>/` (UTC date). Offline replies are deterministic placeholders for checking the experiment wiring. In both formats the judge sees both arguments, and its complete revision and reasoning become the next round's input alongside the original topic context. In the sequential format the critic sees the advocate's case. In the independent format each receives only the same starting material.

## Web demo

`python -m debate.web` starts a local page at http://127.0.0.1:8000. Type a claim or choose a preset topic, then pick a model and a debate structure. Turns appear as each speaker finishes. GPT-4o mini is the default model. Every run makes live API calls, so a model needs its provider's key in `.env`, and the page asks for confirmation before running. For a free check of the wiring, use the command line without `--live`. The page allows up to five rounds and five iterations. Iterations work with the moderated and premise-conclusion structures, as on the command line. Each iteration starts a fresh debate from the previous judge's proposition, and the page ends by showing how the proposition changed. Each iteration is saved under `runs/web-<claim>/` like a command-line run. The server listens only on this machine.

## Run with an API key

Open the repository-root `.env` and paste keys after `OPENAI_API_KEY=` and `ANTHROPIC_API_KEY=` for the providers you use. On a fresh clone, copy `.env.example` to `.env` first. Git ignores `.env`. Live runs load it automatically, and existing process environment variables take precedence.

All three profiles default to OpenAI. To use Claude for a role, set `"provider": "anthropic"` in its `debaters/<role>/config.json` and set `"model"` to a Claude model ID available to your account.

For a single experiment, `--model provider/model-id` selects one model for all roles. With compatible reasoning models, use `--effort low` and `--max-output-tokens 1024` to limit generation. The token ceiling applies to each request, including reasoning tokens. Live transcripts include provider-reported usage for each attempt at a completed turn.

```powershell
python -m debate --live --format sequential --topic topics/ai_belief.json --rounds 2
```

The sequential and independent formats make three requests per round. Live requests may incur charges. Each completed run records its mode, topic, model IDs, system prompts, exact turn inputs, replies, and final revision or summary. The default cap is 300 words per turn. The runner checks whitespace-delimited word counts before passing replies to the next speaker.

## Five exchanges and a closing summary

The final-summary format keeps the original claim fixed. Each advocate and critic sees the preceding dialogue, and the judge summarizes the complete exchange once. Five rounds use eleven calls.

```powershell
$transcript = python -m debate --format final-summary --rounds 5 --live
python -m debate.render $transcript
```

The renderer accepts a saved JSON transcript from any format and writes a Markdown dialogue alongside it. Rendering is offline.

## Judge feedback after each exchange

Run `python -m debate --format moderated --rounds 5 --live` for the same dialogue with a moderation check between exchanges. The judge may pass or give one targeted instruction of up to 35 words, addressed to the advocate, critic, or both. Both debaters see the instruction in their next turns. Passes stay in the run log. After the final critic, the judge gives closing comments and a separate one-sentence proposition. Five rounds ordinarily use sixteen calls. The runner retries malformed judge outputs or overlong turns up to three times per turn. The prompts live in `debaters/judge/`.

The run JSON stores the judge's exact statement in `revised_proposition`. To iterate, use `python -m debate --format moderated --rounds 5 --from-run PATH_TO_RUN.json --live`. The new run starts with that proposition and the original topic context, records its source run, and begins a fresh dialogue.

## Premise-conclusion debates

`--format premise-conclusion` uses the moderated exchange order. Each advocate and critic turn and the judge's final summary must contain consecutively numbered premises followed by a single `C.` conclusion. Between exchanges the judge may pass or give the usual short prose instruction. The runner retries malformed turns before another speaker sees them. It checks the labels and layout. The speakers evaluate whether the premises support the conclusion.

```powershell
python -m debate --format premise-conclusion --topic topics/ai_belief.json --rounds 2 --iterations 2
```

The last judge turn supplies both the full argument and the revised proposition. The next iteration starts from the exact text after `C.` with fresh dialogue history. The shared [argument guide](debaters/argument-form.md) summarizes Sober chapters 2–3 and the four homework samples. Each role has its own `debaters/<role>/premise-conclusion.md` prompt. The format uses the same model configurations as the moderated debate.

Select **Premise Conclusion** in the web demo to run this structure. Two scripted, two-round examples show how it handles a judge intervention in [AI belief](experiments/premise-conclusion-ai_belief.md) and a judge pass in [the first-cause argument](experiments/premise-conclusion-control_first_cause.md).

## Iterations and word limits

`--rounds` counts exchanges inside one debate. `--iterations` counts complete debates, including the first. With the moderated format, each new debate starts from the preceding judge's exact proposition, retains the original topic context, and begins with an empty dialogue history. Each completed iteration is saved separately. To continue an interrupted chain, pass its latest JSON with `--from-run` and specify the number of additional iterations.

```powershell
python -m debate --format moderated --rounds 5 --iterations 3 --advocate-words 150 --critic-words 150 --judge-words 300 --live
```

Use `--max-words` to change the default for all roles, then override individual roles as needed. Judge feedback retains its additional 35-word limit. Each iteration writes a JSON record and a readable Markdown transcript. Filenames sort by UTC start time and include the topic, format, mode, model, exchanges (`r`), iteration (`i`), and advocate, critic, and judge caps (`a`, `c`, `j`). Historical runs use their file creation time because they did not record a start time.

The [AI-belief sweep](experiments/2026-11-27_ai-belief-sweep.md) compares seven debater word caps at iterations 1, 3, and 5.

## Experiment files

| Location | Purpose |
| --- | --- |
| `project_log.md` | Dated experimental findings, decisions, and handoffs. |
| `debaters/<role>/` | Edit `system.md` and the model in `config.json` independently for each role. |
| `topics/` | Copy the example JSON and supply a claim plus optional context, definitions, or assumptions. |
| `debate/api.py` | Shared live request and response handling. |
| `debate/web.py`, `debate/web.html` | Local web demo server and page. |
| `debate/formats/` | One Python module per debate structure. |
| `debate/__main__.py` | CLI, format registry, prompt assembly, and transcript recording. |
| `AGENTS.md` | Orientation and verification steps for contributors. |

For a first comparison, run both formats on the same topic with the same profiles and round count. Compare each final revision with the original claim on clarity, logical consistency, handling of objections, and philosophical depth. Note any objection lost between rounds or compromise the reasoning fails to justify.
