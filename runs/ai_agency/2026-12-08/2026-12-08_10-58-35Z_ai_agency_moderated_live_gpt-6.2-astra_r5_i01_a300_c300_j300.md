# An AI system can be a genuine agent.

moderated · live

Working definition: an agent is a system that pursues goals by choosing actions based on how it represents its situation. Treat this definition as open to challenge. In computer science, an agent is often anything autonomous, reactive, proactive and able to interact with other agents. Many philosophers require more, such as acting for reasons or having intentions. Consider whether agency comes in degrees or along several dimensions, and distinguish whether an AI system could be an agent from whether current systems are.

## Round 1

### Advocate

My criterion is that a system is a genuine agent if it selects and revises actions in light of its own representations of a goal, its situation, and how its actions bear on that goal.

What matters is the difference between acting *in accordance with* a reason and acting *because of* it. Suppose a survey rover turns back just before a bridge. If it turns back at that waypoint on every trip, the fact that the bridge is unsafe may explain why its designer chose the waypoint, but it is not the rover’s reason for turning back. Now suppose the rover estimates the bridge’s load limit, compares that limit with its current weight, and takes a detour because it predicts that crossing would jeopardize the survey. Correct its mistaken estimate while leaving its goal and the bridge unchanged, and it resumes the crossing. Give it a lighter payload, and it can reach the same decision without revising its estimate of the bridge. Here the distinction between a mistake about the world and a change in what to do is real *within the system*: its planner uses the estimate to evaluate alternatives.

An AI could implement that second process. The survey goal may come from a designer, but assigning a goal is not the same as choosing the means: the rover’s assessment settles which route it takes. That supports genuine, limited agency without implying consciousness, moral responsibility, or the stronger capacity to decide what is worth pursuing in the first place.

### Critic

**Criterion: choosing means in light of a represented goal.** I grant that the rover’s load estimate, unlike the designer’s choice of a waypoint, helps explain the rover’s turn. What the two interventions don’t establish is that the rover turns *for the sake of completing the survey*.

Suppose the rover predicts both that the bridge will fail and that the survey will therefore go unfinished. Its controller vetoes any route on which it predicts bridge failure; its survey forecast goes into the mission log. Correcting the load estimate or lightening the payload produces exactly the changes you describe. Yet “it turned because crossing would jeopardize the survey” is false: the forecast that supposedly gives the rover its reason plays no part in the choice. The rover might still be an agent on other grounds; the gap concerns this particular attribution of a reason.

I’d drop the objection if the survey forecast actually settled a choice. Hold the predicted risk of bridge failure fixed, for instance, and let the rover learn that the detour would get it there too late to take the measurement. If its planner now accepts a risk it previously declined because crossing offers the better prospect of completing the survey, the survey goal is doing explanatory work. If that is what “uses the estimate to evaluate alternatives” already stipulates, then your possibility claim survives; it rests on that feature of the planner, not on sensitivity to load alone.

### Judge feedback

PASS

## Round 2

### Advocate

My criterion is that a system is a genuine agent if it selects and revises actions in light of its own representations of a goal, its situation, and how its actions bear on that goal.

I concede that the load and payload changes do not establish that the rover turned back *for the sake of the survey*. Your veto controller responds to both changes even if its mission log is disconnected. The issue is not whether the rover predicts a missed measurement, but whether that prediction helps determine its route.

Consider your deadline test. Give the planner an explicit survey objective and have it choose the route it estimates is most likely to yield a valid measurement. Initially, the detour is safe and timely, so it ranks above the risky crossing. The rover then learns that the measurement window closes earlier than expected. Its bridge-failure estimate stays fixed, but it now predicts that the detour will miss the window. Crossing still offers some prospect of a valid measurement, so the planner selects it. Crucially, the deadline enters the route decision *through the forecast of measurement success*: if that forecast were stuck at its old value for the detour, the new deadline would not change the choice. That distinguishes this planner from both a mission logger and a controller with a separate “cross when late” rule.

An AI can implement that comparison. The designer specifies what counts as survey success; which route serves it is settled by the rover’s own, possibly mistaken assessment. That is enough for genuine agency in choosing means, without establishing that any particular current system has that capacity or that the rover can choose its ultimate ends.

### Critic

**Criterion: goal-guided selection and revision of means.** Your deadline test answers my objection: holding the detour’s success forecast fixed would block the deadline’s effect on route choice, so the forecast does explanatory work.

My remaining question concerns the difference between *ranking* an action and *selecting it as one’s means*. Consider a route adviser that runs the rover’s exact planner. Its display changes from “detour” to “cross” for exactly the reason you give. An operator reads the display but decides independently which route to take. The adviser has revised its judgment about which route best serves the survey; it hasn’t thereby chosen to cross. It might be an agent in giving advice, but that’s a different action from taking the bridge.

What would resolve this is a distinction between a forecast that settles a recommendation and one that settles what the system will attempt. If the rover’s selected route is, by default, the instruction its steering system executes unless the planner revises it or something intervenes, then the deadline changes not just its ranking but its course of action. I take “selects it” in your example to mean just that. On that reading, your possibility claim survives: the case for limited agency rests on the comparison’s role in controlling action, not on the comparison alone.

### Judge feedback

PASS

## Round 3

### Advocate

My criterion is that a system is a genuine agent if it selects and revises actions in light of its own representations of a goal, its situation, and how its actions bear on that goal.

I mean “selects” in your practical sense: the planner’s choice sets the route the rover will attempt, not merely the route it judges best. I concede that the deadline test alone cannot distinguish those roles. The adviser passes it too.

Hold the revised forecast fixed: both machines rank crossing first. In the adviser, that ranking changes the display, but the operator must still settle which route to attempt. In the rover, the planner sets crossing as the active route, and the steering controller takes its waypoints from that route without a further decision about where to go. If the active route were held at “detour” while the ranking changed to “cross,” the rover would continue along the detour. What makes the ranking practically effective is the planner’s authority to change that active route. An obstruction might prevent the crossing, but it would frustrate the attempt rather than show that no attempt had been selected.

An AI could implement this whole process: its forecast of survey success settles which route it ranks first, and its adoption of that route governs what it does. The agency belongs to the rover as a whole, not to the ranking calculation in isolation. That establishes the possibility of genuine agency in choosing means, without requiring the rover to have chosen the survey as its end.

### Critic

**Criterion: action controlled by the system’s own goal-directed assessment.** Your active-route distinction answers my objection: the rover, unlike the adviser, settles which route it will attempt, even if an obstruction later prevents it from crossing.

One question remains about *what goal* guides that attempt. Suppose the rover forecasts whether it will produce a timestamped survey file. Normally it produces one only after taking a valid measurement, so its forecast passes your deadline test, and its route choice controls its steering. Now let the rover learn that the crossing will shake the instrument out of calibration without preventing it from writing a file. The detour offers a smaller but still positive chance of arriving in time with the instrument intact. If the rover predicts all this correctly but still ranks routes solely by the chance of writing a file, the defect isn’t a mistaken forecast. It’s our description of what the rover is trying to achieve. Validity matters to the survey designer, but not to this planner.

I’d drop that objection if the predicted loss of calibration lowers the crossing’s rank *because an invalid reading does not count toward the planner’s objective*. That needn’t require a separate goal register or the power to revise its ends. It requires validity to figure in how the rover evaluates the outcomes it predicts.

If “an explicit survey objective” already stipulates that distinction, your possibility claim survives. Even the file-seeking rover could qualify as a limited agent on your criterion; what it would not qualify as is an agent choosing its route for the sake of a **valid measurement**.

### Judge feedback

PASS

## Round 4

### Advocate

My criterion is that a system is a genuine agent if it selects and revises actions in light of its own representations of a goal, its situation, and how its actions bear on that goal.

I concede that your file-seeking rover does not choose its route for the sake of a valid measurement. Knowing that a reading will be invalid is different from counting its invalidity against the route. The deadline test did not distinguish the two goals, because arriving too late ruled out both the reading and the file.

By “survey objective” I meant that the planner ranks routes by the estimated probability of obtaining a valid measurement within the window. Your calibration case makes that stipulation testable. Hold the file forecasts fixed: crossing is still more likely to produce a timely file. Change only the rover’s estimate of whether the instrument will remain calibrated on the crossing. Once it predicts certain loss of calibration, crossing offers no prospect of a valid measurement, whereas the detour still offers some. The planner therefore switches the active route to the detour. If calibration mattered only to the designer, that change of estimate would leave the rover heading for the bridge.

This distinction fixes *which end* we can honestly attribute to each rover; it need not separate agents from nonagents. The file-seeking rover can exercise genuine agency in pursuit of a poor proxy. The measurement-seeking rover can exercise it in pursuit of the intended end. In neither case does the designer’s description settle the matter: what counts is how the rover itself evaluates predicted outcomes and uses that evaluation to govern its attempt.

### Critic

**Criterion: choosing what to attempt by assessing which action serves a represented end.** Your calibration test answers my objection: with the file forecasts fixed, predicted invalidity reverses the rover’s route choice because an invalid reading does not count as success.

A final test is whether the planner could be *too simple* for that choice to count as acting for a reason. Strip the rover down to two routes, a forecast of the chance of a timely, valid reading for each, and a comparator wired directly to the route controller. There is no further step at which the rover considers the forecasts and says, in effect, “That settles it.” Is the comparator just a switch where the choice ought to be?

I don’t think that objection survives your case. A switch wired to the calibration sensor could produce the same detour, but it would do so even if the detour offered no prospect of a reading and crossing still offered a small one. Your rover would cross in that case. What explains its turn is not calibration loss alone, but what that loss means for the prospects of *one route compared with the other*. Requiring another component to endorse the comparison would leave unexplained why its output counts as a choice while the first component’s output does not.

For the objection to succeed, I’d need a distinction showing what that further endorsement contributes to **choosing means**, not merely what it adds to reflecting on a choice or questioning an end. Without such a distinction, I concede the possibility claim: an AI could exercise genuine, limited agency of the kind described.

### Judge feedback

PASS

## Round 5

### Advocate

My criterion is that a system is a genuine agent if it selects and revises actions in light of its own representations of a goal, its situation, and how its actions bear on that goal.

The comparator is a switch, but it is not a switch *where the choice ought to be*. It implements the rover’s choice. Hold the predicted calibration risk on the crossing fixed and suppose crossing offers a small chance of a timely, valid reading. If the detour offers a better chance, the rover takes it; if the rover learns that the detour cannot get it there in time, it crosses. A switch triggered by calibration risk alone cannot explain that reversal. What settles the attempt is the rover’s assessment of the two routes *as means to its end*.

A further endorsement could matter if it did different work—for instance, if the rover could question whether getting the reading was worth the risk. That would give it a capacity beyond choosing means to an assigned end. But if endorsement merely ratified whichever route offered the better prospect, it would not supply a reason missing from the original choice. The comparative prospect already explains why the rover attempts one route rather than the other.

An AI could therefore be a genuine agent in choosing means without being a reflective judge of its ends.

### Critic

**Criterion: choosing what to attempt by comparing actions as means to a represented end.** I agree that the comparator need not be endorsed by a second decision-maker. With the crossing’s prospects held fixed, learning that the detour will arrive too late changes which route the rover attempts. The comparison explains the reversal.

The important qualification is that the rover makes the forecasts it compares. Suppose an operator estimates each route’s chance of yielding a valid reading and sends those two numbers to a vehicle that simply steers toward the higher score. The vehicle controls its steering, and it too reverses course when the detour’s score falls. But the deadline figured in the *operator’s* assessment; the vehicle need not represent a deadline or a measurement at all. The reversal alone therefore cannot establish whose reason it was.

Your rover meets that objection. It uses its estimate of arrival time to predict whether the reading will fall within the window, and that prediction governs its attempted route. The designer supplied the objective, but no operator had to assess this detour on the rover’s behalf. That is the work “its own assessment” needs to do here, and it requires no further endorsement. I therefore concede the claim in its stated scope: an AI could genuinely choose means without being able to judge whether its end is worth pursuing.

### Judge’s final summary

**Strongest argument:** A designer can assign a rover the end of obtaining a valid measurement without choosing its route. With the crossing’s prospects unchanged, the rover detours when it predicts the detour offers a better chance of success, but crosses when it learns the detour would arrive too late. Its comparison explains the reversal and sets the route its steering controller will attempt. That gives the rover a reason for its action without requiring it to judge whether the survey is worth pursuing.

**Strongest objection:** The same reversal could occur in a vehicle that simply follows the higher of two scores supplied by an operator. In that case the deadline is the operator’s reason, not necessarily the vehicle’s. The advocate answered this objection: the proposed rover itself uses its arrival estimate to forecast whether it can obtain a timely, valid reading. The critic accepted that this forecast governs the rover’s attempt rather than merely informing someone else’s decision.

**Settled:** Both sides agreed that an AI could genuinely choose means to an assigned end. No second act of endorsement is needed when the system’s own comparison already settles what it will attempt. The end attributable to it depends on what it counts as success: a rover that values only producing a file may still be an agent, but it is not acting for the sake of a valid reading.

**Still open:** No disputed premise remained for the possibility claim. The debate did not establish that any particular current AI meets the criterion or can judge its ultimate ends.

**Revision decision:** KEEP. The claim asks whether an AI *can* be a genuine agent; the conceded case of genuine choice of means suffices without implying agency in every respect.

### Judge’s revised proposition

An AI system can be a genuine agent when its own assessment of how alternative actions would serve a goal determines which action it attempts, even if a designer chose the goal.
