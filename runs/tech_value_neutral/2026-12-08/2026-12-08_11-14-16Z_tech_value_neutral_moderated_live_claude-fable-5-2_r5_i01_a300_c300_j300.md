# A technology can itself embody values, beyond the values of the people who design and use it.

moderated · live

The neutrality thesis holds that technologies are mere tools, so only their users' choices are good or bad, as in the slogan that guns do not kill people, people do. The opposing view holds that design choices build some uses, users and outcomes into an artifact. Example: a recommendation system designed to maximize engagement. Treat both views as open, and distinguish whether a technology has values from whether it has effects.

## Round 1

### Advocate

**Criterion:** A technology embodies a value if its design gives it a standing orientation toward some outcomes over others, meaning a standard by which its own operations count as succeeding or failing, and if that orientation persists and explains what it does even when no designer or user currently holds that value.

**Reason:** The engagement-maximizing recommender meets this criterion, and it does so in a way that separates values from effects.

Its objective function is a ranking, not an effect. It orders possible outputs as better or worse according to expected engagement, and the system selects and corrects itself by that ranking. Effects and orientation can come apart. If a rival app draws users away, the recommender's effects on engagement may be nil, yet it is still aiming at engagement, and each failed recommendation counts as a failure by its own standard. A rock that happens to hold a door open has an effect but no standard it could fall short of. That difference is what "embodying a value" adds to "having effects."

To see that the value lies beyond those of the people involved, vary the people while holding the artifact fixed. Suppose the original designers leave, the company is bought by owners who are indifferent to engagement, and every user opens the app wanting only to be informed. No one in the picture now values engagement. The system still ranks content by it and still adapts to capture attention. The only thing that explains this behavior is the priority built into the artifact.

The designers did put that priority there, but where a value came from is a different question from where it now resides. A value that was only in their heads would have left with them, and this one did not.

### Critic

**Your criterion:** a built-in success standard that persists without any current valuer.

I grant that the ranking disposition resides in the artifact. I contest the step from "disposition" to "standard it can fail by," which is what separates your recommender from your rock.

**Test case:** The objective is computed from a click counter. Bots flood the logs, and the system adapts to bot-attracting content while human attention collapses. Is it failing? By "human engagement" it is failing, but by "raise the counter" it is succeeding. A physically identical system built as a load-testing rig would be working perfectly. The two share an artifact and get opposite verdicts, and only the builders' intentions differ.

So the standard is still borrowed from people. If you retreat to counter-maximization, a ball rolling downhill "ranks" states too.

**What would resolve this:** a way to fix the artifact's own standard from its properties alone, or an argument that a bare optimizing tendency is already a value.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** a design-given standard by which the artifact's own operations succeed or fail, persisting and explaining its behavior when no person holds that value.

**Concession:** Nothing in the artifact fixes "human engagement" over "raise the counter." That richer reading was borrowed. What survives is the thinner value: registered clicks ranked above everything else.

**Why it is the artifact's own:** Recommender and load-testing rig are physically identical, so they embody the same standard. The opposite verdicts come from builders' further purposes laid over it. In your bot case the system pursues counter-raising against its owners' wishes, and a value located only in their intentions could not diverge from them.

**Why the ball differs:** Stopped halfway, nothing in the ball marks an error. The recommender computes a loss and revises itself to shrink it, so failure is registered by its own structure.

**Open:** whether a self-registered, trade-off-settling standard is a value or merely a goal.

### Critic

**Your criterion now:** a thin, self-registered standard, meaning a computed loss the system revises itself to shrink.

Your concession answers my bot case, since the thin standard diverges from the owners' wishes. I drop that objection.

**New objection:** self-registration does not turn a disposition into a standard. The loss is one more physical state causing parameter changes. Calling it "error" is the unsupported step.

**Boundary case:** a bimetallic thermostat. It carries a setpoint, registers deviation as the bending of the strip, and acts to shrink it. On your criterion it embodies the value "68°F."

If it counts, "embodies a value" collapses into "is a negative-feedback mechanism," which the neutralist happily grants. If it does not, something unnamed is doing the work in the recommender.

**What would resolve this:** a feature the recommender has and the thermostat lacks that makes its loss normative, or an argument that the thermostat's "value" is something neutrality must deny.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (same, with "design-given" made explicit, since self-registration alone proved insufficient):** a design-given standard by which the artifact's operations succeed or fail, persisting when no person holds that value.

**Concession:** As bare physics, the loss is another cause. Feedback alone does not make it error.

**What does:** The mechanism exists because it was selected to shrink that quantity, which gives it a malfunction condition. A corroded thermostat is broken, even if everyone forgot its purpose. A stopped ball is not.

**Thermostat:** I take your first horn, but split it. With a dial, the user supplies the setpoint, so neutrality holds. Weld it at 68°F among occupants wanting 74°F, and the artifact fixes the ranking against everyone present. The recommender is welded, since users never set its objective. Neutrality says every ranking enters through users' choices, so it cannot grant this.

**Open:** whether a design-fixed malfunction norm is a value or only a function.

### Critic

**Your criterion now:** a design-fixed malfunction norm, where the loss counts as error because the mechanism was selected to shrink it.

Your welded/dial split answers the collapse worry. I drop that objection.

**New objection:** selection history is a relation to designers' past purposes, so origin now constitutes the standard instead of merely causing it. That undermines your round-one step separating where a value came from and where it resides.

**Test case:** a strip fused at 68°F by factory accident is physically identical to your welded thermostat and overrides the same occupants. Nothing selected it, so corrosion does not break it and it embodies no value. The only difference is what designers once wanted.

Revisiting the rig adds this: recommender and rig have different selection histories, yet you said they share one standard.

**What would resolve this:** an argument that a history-constituted norm belongs to the artifact, with verdicts on the duplicate and the rig.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** a design-given standard by which the artifact's operations succeed or fail, persisting when no person holds that value.

**Concession:** Selection history constitutes the norm and does not merely cause it. My round-one line between origin and residence was too clean.

**Why it is still the artifact's:** History-constituted properties can belong to their bearer. A heart's function depends on evolutionary history, yet it is the heart's. And what was selected can differ from what the selectors wanted. Designers wanted human attention but selected a counter-shrinking mechanism, as your bot case showed.

**Verdicts:**
- **Accidental strip:** it has effects but no value. Physical duplicates can differ, as a banknote differs from a perfect forgery.
- **Rig and recommender:** they share one standard, since both were selected for counter-raising. Only the builders' further purposes differ.

**Open:** If "itself" requires duplicate-invariance, my claim fails. What survives is a norm that diverges from every person's values.

### Critic

**Your criterion now:** a history-constituted malfunction norm, the artifact's own as a heart's function is the heart's.

The heart analogy shows history-constituted norms can belong to their bearer. I drop that objection.

**New objection:** hearts had no selector with aims. In design, what a mechanism was selected *for* is fixed by the designers' proximate aim. Your divergence case separates the norm only from their ultimate aim (human attention); it matches their proximate aim (raise the counter).

**Test case:** a third team keeps the same code only because it warms the server room. On your criterion its norm is heat; falling clicks are no failure. Three identical artifacts; the norm varies only with builders' aims. So it is beyond current people's values, not beyond designers'.

**What would resolve this:** a norm diverging from designers' proximate aim, or an argument that an aim-constituted norm counts as "beyond" their values.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (one change):** a selection-given standard by which the artifact's operations succeed or fail, persisting when no person holds that value. "Design-given" becomes "selection-given" because your objection turns on who selects.

**Concession:** For hand-built mechanisms, the norm matches designers' proximate aim, so it is beyond current people only.

**Where the inference fails:** Not every selector in design has aims. Designers choose the loss, but the optimizer chooses the weights, and it is aimless, like evolution. It selects specific rankings, say outrage over calm, which no designer aimed at.

**Divergence:** If audiences shift so outrage lowers clicks, the frozen model still ranks outrage first, against the proximate aim, without malfunctioning.

**Heater:** The third team's aim explains why the code runs, not why the weights are what they are. All three share the learned norms.

**Open:** whether selection was for outrage or for clicks-in-training may be indeterminate.

### Critic

**Your criterion now:** a selection-given standard, where an aimless optimizer fixes the weights.

I grant the optimizer is aimless and the heater team's aim does not explain the weights. I drop that objection.

**New objection:** your divergence case needs the frozen model's norm to be "outrage first," but the optimizer retained those weights because they lowered the loss. Outrage-ranking was selected; click-raising is what it was selected for.

**Test case:** train on logs where calm draws clicks, and the same optimizer yields calm-first weights.

So after audiences shift:
- **Norm is clicks:** outrage-first is a failure, yet you deny malfunction, and clicks match the designers' proximate aim.
- **Norm is outrage:** divergence, but no selection backs it, so it is a disposition like the ball's.

**What would resolve this:** a case where outrage-ranking itself explains retention, or an argument that traits selected but not selected-for carry a standard, naming what would count as failing it.

### Judge’s final summary

**Strongest argument:** Hold the artifact fixed and vary the people. A recommender whose objective no user sets was selected to shrink a quantity, so it has a malfunction condition a rock lacks. That standard persists when no current person holds it.

**Strongest objection:** What a mechanism was selected for is fixed by the designers' proximate aim. The advocate replied that an aimless optimizer selects the weights, such as outrage-first. The critic's dilemma went unanswered: a clicks norm matches the designers' aim, and an outrage norm has no selection behind it.

**Settled:** A selection-constituted standard belongs to the artifact and can override all current owners and users. For hand-built mechanisms, it matches the designers' proximate aim.

**Still open:** Whether a learned trait that was selected, but not selected for, carries its own standard.

**Revision decision:** NARROW. Independence from current owners and users survived. Independence from designers was conceded for hand-built artifacts and unresolved for learned ones.

### Judge’s revised proposition

Technology is not value-neutral, because an artifact whose objective was fixed by design and cannot be set by its users embodies a standard of success and failure that persists and can override the values of all its current owners and users, although that standard is not independent of its designers' proximate aims.
