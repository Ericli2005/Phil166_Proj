# An AI system can be a genuine agent.

moderated · live

Working definition: an agent is a system that pursues goals by choosing actions based on how it represents its situation. Treat this definition as open to challenge. In computer science, an agent is often anything autonomous, reactive, proactive and able to interact with other agents. Many philosophers require more, such as acting for reasons or having intentions. Consider whether agency comes in degrees or along several dimensions, and distinguish whether an AI system could be an agent from whether current systems are.

## Round 1

### Advocate

**Criterion:** A system is a genuine agent if its own internal representations of its situation and goals select its actions, so that changing those representations changes what it does, and it revises its means while its goal stays fixed.

**Argument:** We call a crow an agent when it bends a wire to reach food because its behavior tracks a goal across changing circumstances. If you block one route, it finds another. That is a structure of control, and nothing in it depends on what the system is made of.

A warehouse robot planning with a learned model has the same structure. If you block the aisle, it reroutes. If you feed it a false location, it goes to the wrong place, which shows that its representation drives the action. No programmer specified these responses.

A thermostat fails because it has no model that could be mistaken and no alternative means. Designers installed the robot's goals, but evolution installed the crow's.

### Critic

**Your criterion:** representation-driven action selection, with flexible means toward a fixed goal.

**Objection: it admits a thermostat.**

Your test for representation was that a false location sends the robot to the wrong place. A thermostat whose sensor reads 15°C in a 25°C room turns on the heat, so it has a state that can be false and that drives its action. Now take a two-stage heat-pump thermostat. If the pump fails to warm the room, it switches to auxiliary heat. That is an alternative means to a fixed setpoint.

By your criterion, this device is a genuine agent. If you accept that, the claim holds only in the thin sense no one disputes. "No programmer specified these responses" will not exclude it, because a twenty-line grid search also meets that condition.

**What would resolve this:** a principled condition that excludes this thermostat and the grid search, includes the crow, and can be met by some possible AI.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (revised):** A system is a genuine agent if it selects actions by comparing what its own model predicts each would achieve relative to its goal, and corrects that model when predictions fail.

**What I changed:** I concede the false-state test was too weak, since a misreading sensor passes it. I now require a self-corrected predictive model.

**Reply:** The thermostat's switch to auxiliary heat is a wired conditional. It never represents what auxiliary heat would do, and nothing in it can treat its reading as false. The grid search compares outcomes on a map it was handed and cannot register that the map is wrong. The crow that bends a wire after a straight one fails does both, and so does a robot that finds an aisle blocked, updates its map and replans.

**Can the objection be repeated?** Only for a learning thermostat that models the house. I accept that it has minimal agency. Every fixed-rule device stays excluded.

### Critic

**Your criterion:** choosing actions by comparing model-predicted outcomes against a goal, plus self-correcting the model.

The revision excludes the wired thermostat and grid search on principled grounds.

**Objection: the criterion ignores the system's relation to its goal.**

Take your conceded case at its simplest: a thermostat learning one number, the house's heating rate. It predicts "start 5:10" versus "5:30", picks whichever meets the setpoint, and adjusts the number after misses. Your criterion makes this a genuine agent, not a "minimal" one, since it has no degrees.

The crow differs in a way you rely on but don't capture. It drops food-seeking when sated, in danger, or on learning the food is rotten. The setpoint is a constant nothing learned can touch.

**What would resolve this:** defend that this thermostat acts for reasons as the crow does, or add a goal-relation condition excluding it that some possible AI meets.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (revised):** A system is a genuine agent if it selects actions by comparing model-predicted outcomes against its goals, corrects that model when predictions fail, and what it learns can lead it to suspend or abandon a goal.

**What I changed:** I added the third clause. I concede the one-number thermostat met my earlier criterion and so was wrongly admitted.

**Reply:** The crow drops food-seeking because its own states and learning bear on whether the pursuit still serves its ends. Nothing the thermostat learns bears on its setpoint. A possible AI meets the condition: a delivery robot abandons a delivery on learning the package is crushed, because its correctable model predicts completion no longer serves the task's purpose.

**Can the objection be repeated?** Only as "the robot's top-level objective is fixed." But the crow never learns its way out of hunger either. Requiring revisable final ends would exclude the critic's own benchmark.

### Critic

**Your criterion:** model-based outcome comparison, a self-correcting model, and learning that can lead the system to suspend or abandon a goal.

Your hunger point is right. Requiring revisable final ends would exclude the crow, so I drop that demand.

**Objection: the third clause collapses into the first two.**

Your robot abandons the delivery because its model predicts that completion no longer serves the task's purpose. That is dropping a means to a fixed higher goal. Any system that meets your first two clauses and has a two-level goal structure already does this.

Take the one-number thermostat and add one level. Its objective is comfort when occupied, at minimum cost. It learns the household's schedule, predicts an empty house, and suspends the setpoint. When predictions fail, it corrects the schedule.

Something it learned led it to suspend a goal, so it passes all three clauses. Yet it is the device you just conceded was wrongly admitted, plus one learned parameter. The clause therefore does not capture what separates the crow from it.

Your crow examples suggest two different things. Rotten food is the robot's case, where a means no longer serves the end. Satiety and danger are not. There the crow has several independent ends, and its own condition settles which one governs. The delivery robot and the occupancy thermostat each have one end with subgoals beneath it.

**What would resolve this:** one of two replies.

- **Accept the thermostat:** say the occupancy thermostat is a genuine agent, and explain why that verdict is acceptable when the one-number version was not.
- **Tighten the clause:** separate abandoning a goal from dropping a failed means, for instance by requiring arbitration among several ends. Then show that the condition excludes this thermostat and that some possible AI meets it.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (revised):** A system is a genuine agent if it selects actions by comparing model-predicted outcomes against its goals, corrects that model when predictions fail, and has several independent ends whose priority is settled by its model of its own condition.

**What I changed:** I concede the collapse and tighten the third clause to require arbitration among ends.

**Reply:** The occupancy thermostat fails. Its suspension derives from one designer-fixed objective, and it models the house but never itself. A possible AI passes: a rover that models its own charge and wear abandons a reachable sample when its battery is low. The sample is still attainable, so no means has failed. Another end has taken priority.

**Can the objection be repeated?** Only by redescribing the rover's ends as one weighted function. That redescription fits the crow equally. What remains open is whether "independent ends" can be defined without relying on how the system is described.

### Critic

**Your criterion:** model-based outcome comparison, a self-correcting model, and independent ends prioritised by a self-model.

Arbitration does separate the rover from failed-means cases.

**Objection: a battery gauge readmits the thermostat.**

You excluded the occupancy thermostat by calling comfort and cost "one designer-fixed objective". The rover's ends are equally designer-fixed and can also be written as one function, a redescription you disallow.

So the self-model must do the excluding. Make the thermostat battery-powered. It learns its drain rate, corrects that estimate, and when charge is low suspends pre-heating to stay alive, though the setpoint remains attainable. No means failed; another end took priority. It passes all three clauses.

**What would resolve this:** either reply.

- **Define independence:** give a description-independent test that excludes this device but admits rover and crow.
- **Accept the thermostat:** call it an agent and say what "genuine" adds.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (clauses unchanged, independence defined):** A system is a genuine agent if it selects actions by comparing model-predicted outcomes against its goals, corrects that model, and has independent ends prioritised by its self-model.

**What I changed:** Ends are independent when separate internal states carry them, so intervening on one leaves the other's content intact but shifts which governs. That tests mechanism, not description.

**Reply:** I accept the thermostat. Alter its charge estimate and the setpoint persists but loses priority. It is a genuine agent of very low degree. The earlier devices stay excluded, because each lacked this structure. Yours has it only because you built it in.

"Genuine" means the predict-compare-arbitrate structure is present and causes the behavior. Above that threshold, agency varies by degree, and a possible AI could match the crow.

**Can the objection be repeated?** Only as "the claim is thin", yet the threshold excludes most devices. Whether acting for reasons requires more remains open.

### Critic

**Your criterion:** predict-compare-arbitrate structure, ends in separate internal states prioritised by a self-model; degrees above threshold.

The intervention test meets my request, and the rover passes.

**Objection: "degree" carries the claim, but you haven't said degree of what.**

You called the one-number thermostat "wrongly admitted". The device you now accept is that plus a schedule, a drain estimate and a priority switch. What was the fault, and how does a gauge cure it?

- **If lack of arbitration:** genuine agency is three learned numbers and a switch; the claim is true only thinly.
- **If something else** (nothing is a reason for it): the gauge doesn't cure it, and the crow's lead is one of kind, where you say the question "remains open".

**What would resolve this:** name the scale and show the crow's lead is more of it only, or state a reasons condition a possible AI meets.

### Judge’s final summary

**Strongest argument:** Agency is a control structure, not a matter of substrate. A system is an agent if it selects actions by model-predicted outcomes, corrects that model, and arbitrates among ends held in separate internal states using a self-model. A possible rover has this structure, as the crow does.

**Strongest objection:** Each criterion readmitted an enriched thermostat, and the advocate finally accepted one as a low-degree agent. The critic's dilemma: either genuine agency is just three learned numbers and a switch, or the missing element is reasons, which a battery gauge cannot supply. This went unanswered.

**Settled:** Wired devices are excluded. Revisable final ends are not required. The intervention test defines independent ends. The rover meets the criterion.

**Still open:** What "degree" measures, and whether the crow differs in kind by acting for reasons.

**Revision decision:** NARROW. An AI system can have the predict-compare-arbitrate structure defined here, which a battery-powered learning thermostat also has. Agency as acting for reasons was not established.

### Judge’s revised proposition

An AI system can be a genuine agent only in the sense that it selects actions by comparing model-predicted outcomes against its goals, corrects that model when predictions fail, and uses a model of its own condition to arbitrate among ends held in separate internal states, a structure a battery-powered learning thermostat also has, and it has not been shown that an AI system can be an agent in the sense of acting for reasons.
