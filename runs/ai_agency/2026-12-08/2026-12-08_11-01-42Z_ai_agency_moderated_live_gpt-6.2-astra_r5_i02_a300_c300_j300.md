# An AI system can be a genuine agent when its own assessment of how alternative actions would serve a goal determines which action it attempts, even if a designer chose the goal.

moderated · live

Working definition: an agent is a system that pursues goals by choosing actions based on how it represents its situation. Treat this definition as open to challenge. In computer science, an agent is often anything autonomous, reactive, proactive and able to interact with other agents. Many philosophers require more, such as acting for reasons or having intentions. Consider whether agency comes in degrees or along several dimensions, and distinguish whether an AI system could be an agent from whether current systems are.

## Round 1

### Advocate

**Criterion:** A system is a genuine agent when its own assessment of how alternative actions would serve a goal in the situation it represents determines which action it attempts.

The reason to count this as agency is that setting an end and settling what to do in pursuit of it are different contributions. Suppose a designer gives a rescue robot the goal of reaching a stranded hiker. The robot takes a longer route because it judges a bridge unsafe. What makes that judgment the robot’s *own* is not that it invented the concepts of bridges or safety. It is that the robot uses its estimate of the bridge’s condition to compare the routes: if new evidence convinced it that the bridge was sound, it would take the shorter route, with the designer’s goal unchanged. It could even be mistaken about the bridge and still act for an intelligible reason.

Contrast a robot that follows the same detour on a fixed itinerary and afterward generates the same explanation about the bridge. There the bridge judgment does not settle anything; correcting it would change the report but not the route. The difference is not outward success or how persuasive the explanation sounds. It is whether the consideration cited in favor of the detour actually guided the choice.

Choosing one’s own ends may be a further dimension of autonomy. But its absence does not erase this difference between executing a choice already made and making a choice in light of a given end. That establishes a possible form of AI agency, not that any particular current system exhibits it.

### Critic

**Criterion: the robot’s own assessment of the routes settles which route it attempts.**

Consider a fault in the rescue robot. Its planner compares the routes and recommends the detour when it judges the bridge unsafe. But the recommendation field never reaches the steering controller. What reaches it instead is a warning: the planner requests a safety check that takes long enough for the controller to time out and start its default maneuver, the detour. When the bridge is judged sound, there is no check, and the robot continues straight.

This passes the proposed counterfactual test. Correct the robot’s mistaken bridge estimate, hold the goal fixed, and it takes the short route. Unlike the itinerary robot, it really does compare alternatives, and its assessment really does cause the change in route. Yet it does not take the detour *as the route it assessed to be better*. If the planner discovered an even safer third route during the check and recommended that instead, the controller would still execute the default detour.

I’d drop the objection if “determines” means that the controller implements the result of the comparison, not merely that the comparison causes the maneuver. One way to show that distinction in the original case is to hold the bridge warning fixed and vary which alternative the planner favors: does the attempted route track the revised choice? If so, the rescue example survives. My objection is to the inference from sensitivity to the bridge estimate to acting on a route judgment, not to the possibility of agency under a designer-given goal.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A system is a genuine agent when its own assessment of how alternative actions would serve a goal in the situation it represents determines which action it attempts.

By “determines,” I mean that the system uses the result of the comparison to select the action it attempts. I concede that my bridge test did not establish this. Changing the bridge estimate changes both the planner’s recommendation and whether the controller times out. The resulting change of route therefore cannot tell us which of those changes governed the maneuver.

Hold the warning fixed, as you suggest, and let the planner discover a third, safer route while there is still time to take it. On the faulty robot, the revised recommendation makes no difference: the timeout still triggers the default detour. The robot assessed the detour as better than crossing the bridge, but that is not why the controller selected the detour rather than the third route. On a functioning version, the controller instead takes the planner’s selected route as its instruction. Revising that selection redirects the attempt even though the warning remains. That is the contrast my original test needed.

The criterion is unchanged; what changes is the evidence needed to apply it. The faulty robot performs a genuine assessment without acting on it in this episode. The functioning robot does act on its assessment. Its designer explains why reaching the hiker is the goal, but the robot’s comparison explains why it attempts the third route rather than the detour.

### Critic

**Criterion: the robot uses its own route assessment to select the route it attempts.** Your distinction between implementing a recommendation and merely reacting to a warning resolves the timeout objection.

What remains unclear is whose assessment the functioning robot implements. Suppose the designer surveyed the rescue area and stored a ranked list of routes for each combination of bridge condition and trail availability. The robot identifies the current conditions, retrieves the corresponding ranking, and attempts the highest-ranked available route. Hold the bridge warning fixed and let it discover that the third trail is open: it now takes that trail. Its controller implements the ranking without fault.

This is not the fixed-itinerary case. The robot uses a representation of its situation, and the ranking genuinely guides its action. Yet the designer appears to have settled in advance exactly which route is preferable in each situation. Tracking the ranking establishes that an assessment governs the attempt; it does not establish the further claim that the robot *makes* the assessment.

I’d drop the objection if you explain either why applying a stored conditional ranking counts as the robot’s own assessment, or what the original planner contributes that the ranking-retrieval robot does not. The distinction cannot simply be that the answer was predictable from the design: that could be true of either robot. The question is whether the designer supplied a **way to assess the routes** or supplied **the route assessments themselves**, and whether that difference matters to your inference.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A system is a genuine agent when its own assessment of how alternative actions would serve a goal in the situation it represents determines which action it attempts.

I concede that the lookup robot’s response to the newly open trail does not establish that it assessed the routes. It establishes that the robot identified which situation it faced and acted on the ranking for that situation. Those are real contributions. But if the designer entered “third trail first, detour second” for precisely those conditions, the answer to “which route is preferable here?” is what the robot retrieves, not what it works out.

What the original planner must contribute is the comparison itself. Suppose the designer gives it a standard—prefer the route with the shortest expected time to reach the hiker—and a model of travel times, but no route rankings. The planner uses its map and observations to estimate the time for each route. It favors the third trail because its estimate for that trail is lower than its estimate for the detour. Those estimates are inputs to a comparison the robot performs; neither input tells it which route wins. The controller then implements the result.

The distinction is not prediction, or even calculation versus lookup. The planner could consult stored tables for the time needed to traverse individual trail segments and still make the route comparison itself. What matters is *which question the stored answer settles*. In your case it settles the very comparison attributed to the robot. In the planner’s case it settles only a premise of that comparison. A designer can therefore supply both the end and the standard of assessment without supplying the particular judgment on which the robot acts.

### Critic

**Criterion: the robot makes the route comparison, and its controller implements the result.** Your distinction between retrieving a ranking and using segment-time estimates to work one out resolves my lookup objection for the planner you describe.

A boundary case tests what counts as a premise of a comparison. Suppose the designer takes the old ranking table and replaces “third trail first, detour second” with “third trail: 10 minutes; detour: 20 minutes.” The numbers were chosen solely to preserve the ranking. The robot now runs the same minimum-time comparison as your planner. Neither number alone tells it which route wins, and its controller implements the result. Yet the designer has still supplied the verdict, just in a form that takes one arithmetic operation to read.

What this adds to the lookup case is that **performing the comparison and receiving the answer are not mutually exclusive**. The question is whether the inputs have a basis independent of the verdict they yield. Suppose a ranger reports that the third trail now takes five minutes longer. For genuine travel-time estimates, adding five minutes and comparing again makes sense. For the recoded rankings, the designer could equally have used 10 and 11 instead of 10 and 20; whether the robot switches routes would then depend on an arbitrary choice of code.

I’d drop this objection if you agree that what matters in the rescue example is not merely that the robot compares numbers, but that those numbers estimate travel times on grounds other than which route is meant to win. Your map-and-observations planner can satisfy that distinction. If so, the possibility claim survives; it is the inference from the comparison operation *alone* that fails.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A system is a genuine agent when its own assessment of how alternative actions would serve a goal in the situation it represents determines which action it attempts.

I agree: performing the minimum operation does not establish that the robot assessed the routes. In the recoded table, the designer chose 10 and 20 *because* the third trail was meant to win. The robot’s comparison correctly decodes that verdict. It does not thereby judge that the third trail would get it to the hiker sooner.

Your ranger report shows why the distinction matters. Changing 20 to 11 preserves everything the designer meant to convey by the code, yet reverses the robot’s response to a five-minute delay. For a travel-time estimate, by contrast, changing 20 to 11 makes a different prediction about the detour. Evidence about distance and pace could favor one prediction over the other regardless of which trail the designer wanted the robot to take. The estimate need not be accurate; it must have grounds that can be mistaken *about travel time*, rather than merely misread as a ranking.

In the map-and-observations planner, those grounds explain both the comparison and its bearing on the attempt. The robot estimates what following each route would involve, judges which estimate better serves the given end, and acts on that judgment. The designer supplied the question and a method for answering it; the robot’s use of evidence supplies the particular answer. That is why the assessment can be its own even though the goal is not self-chosen.

### Critic

**Criterion: the robot compares alternatives on evidence about their consequences, and the result selects its attempt.** Your distinction between an estimate that can be wrong about travel time and a number that merely encodes the designer’s verdict resolves my recoding objection.

One last test: simplify the rescue robot until it has just two routes and a single choice to make. It estimates the time for each route from distance and observed pace, compares the estimates, and sets off. Once it enters a trail, it cannot turn back. Is it *choosing*, or is it just an automatic switch?

I think your argument survives. The switch is automatic, but that does not make the route choice the designer’s. If the robot misjudges its pace on loose gravel, we can explain why it takes the slower trail: it expects that trail to get it to the hiker sooner. Correcting the pace estimate before departure can reverse the choice for precisely that reason, without changing either the goal or the decision rule. Its inability to reconsider *after* departure limits its agency; it does not show that the initial comparison was someone else’s.

That establishes a modest conclusion: an AI can exercise agency over **which means to attempt** without exercising agency over **which end to pursue**. I see no remaining gap in that inference.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** A system is a genuine agent when its own assessment of how alternative actions would serve a goal in the situation it represents determines which action it attempts.

The two-route robot chooses, and its choice is automatic. Those descriptions answer different questions. “Automatic” tells us that no further intervention is needed once the robot has the evidence. “Chooses” tells us what settles which trail it enters: its comparison of the journeys it expects each trail to involve.

What matters in the gravel case is not merely that correcting a pace estimate can reverse the choice. It is *why* the correction does so: a lower expected pace lengthens the predicted journey on one trail until the other looks faster, and the controller acts on that revised comparison. The designer supplied the rule favoring earlier arrival; the robot applies it to predictions grounded in what it observes. A switch that merely receives the resulting route command does not itself choose, but the robot that produces and implements that command does.

Irreversibility limits what the robot can do after departure, not what it did before departure. Its agency here is narrow but genuine: it settles which means to attempt, not which end to pursue.

### Critic

**Criterion: the robot’s own comparison of expected travel times settles which trail it attempts.** Your answer resolves the automatic-switch objection: the steering switch receives a route command, but the robot as a whole produces that command by comparing two predicted journeys.

The gravel case shows why that distinction matters. A mistaken estimate of the robot’s pace can explain a poor choice: the robot takes the slower trail because it expects to reach the hiker sooner that way. Correcting the estimate before departure changes the predicted journey time, and the controller implements the revised comparison. Nothing in that explanation requires the robot to have chosen the goal of reaching the hiker.

My objection would stand if the comparison merely accompanied a route choice already settled elsewhere. In the stipulated case, it settles the choice. I therefore accept the possibility claim: an AI can exercise genuine agency over which means to attempt even when a designer supplies the end.

### Judge’s final summary

**Strongest argument:** A designer can supply both the goal and the rule for choosing a route without supplying the route choice. A rescue robot that estimates journey times from distance and observed pace can take the slower trail because it mistakenly expects that trail to be faster. Correcting its pace estimate before departure can change which trail it takes because the controller acts on the revised comparison. The robot’s judgment thus explains its choice, even when the judgment is wrong.

**Strongest objection:** A robot can compare numbers and act on the result while merely decoding the designer’s verdict. If “10 minutes” and “20 minutes” were assigned solely to make one trail win, the arithmetic does not make the assessment the robot’s own. The advocate answered this objection: genuine time estimates have grounds in distance and pace that can support or undermine them independently of which route the designer favors. The critic accepted that distinction.

**Settled:** Both sides agreed that genuine agency over means does not require choosing the end. The robot must make the relevant comparison and use its result to select the attempt. A warning that triggers a default detour does not meet the second condition; a stored route ranking does not meet the first. An automatic, irreversible choice can meet both.

**Still open:** No point remained unresolved about the possibility claim. Whether any particular current AI system makes and acts on such assessments was not established.

**Revision decision:** KEEP. The debate clarified what counts as the system’s “own assessment” and how it must determine the attempt, without changing the claim that this is possible under a designer-chosen goal.

### Judge’s revised proposition

An AI system can be a genuine agent even when a designer sets its goal if the system uses evidence about its situation to compare the expected outcomes of alternative actions and uses that comparison to choose which action to attempt.
