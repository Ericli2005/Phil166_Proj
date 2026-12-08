# An AI system can be a genuine agent even when a designer sets its goal if the system uses evidence about its situation to compare the expected outcomes of alternative actions and uses that comparison to choose which action to attempt.

moderated · live

Working definition: an agent is a system that pursues goals by choosing actions based on how it represents its situation. Treat this definition as open to challenge. In computer science, an agent is often anything autonomous, reactive, proactive and able to interact with other agents. Many philosophers require more, such as acting for reasons or having intentions. Consider whether agency comes in degrees or along several dimensions, and distinguish whether an AI system could be an agent from whether current systems are.

## Round 1

### Advocate

Criterion: An AI is a genuine agent if it uses evidence about its situation to compare the expected outcomes of alternative actions in light of a goal, and that comparison guides which action it attempts.

Setting a goal settles what counts as success; it need not settle what to do. Suppose a designer gives a robot the goal of delivering a parcel. The robot is about to take the shorter route when it receives evidence that a bridge is closed. It revises its estimate of whether that route will get the parcel there and chooses the longer route instead. The closure counts against the first route *because* the robot expects it to prevent delivery. If the robot instead had good evidence that the bridge would reopen before it arrived, the same report of a closure need not change its choice.

What matters is not the detour alone. A machine wired to turn left whenever a closure light flashes might make the same turn without comparing routes at all. In the stipulated robot, the prospect of failed delivery both counts against crossing and figures in the process that selects the detour. That is a minimal sense of acting for a reason, rather than merely behaving in a way for which an observer can supply one.

The designer explains why delivery is the standard; the robot’s assessment explains why it attempts this route rather than that one. Those explanations do not compete. The ability to question whether the parcel should be delivered would add autonomy over ends, but its absence does not erase the robot’s exercise of agency over means.

### Critic

**Criterion: evidence-guided comparison that controls an attempted action.**

The bridge case explains why the robot takes the detour. What it leaves open is whose choice the comparison constitutes. Suppose the robot has a steering controller that receives a target heading, uses evidence about wheel slip to predict the effects of two steering angles, and sends the motor command for the angle expected to bring it closer to that heading. By your test, the controller stands to the robot just as the robot stands to the designer: the end is supplied from outside, but the means are selected inside.

The pressure point is that the very same steering comparison seems to admit two readings: the controller chooses how to turn, or the robot chooses how to turn *by means of* the controller. Its sensitivity to evidence is identical on both readings. If the controller is merely a mechanism through which the robot acts, then doing the comparison and issuing the command do not suffice to identify an agent. That would leave a gap in the inference about the parcel robot, not show that the robot cannot be an agent.

I’d drop the objection if you defend the straightforward verdict that **both** are agents over their respective means, with no requirement that a choice belong exclusively to one level. If instead you count only the robot, what feature of the bridge case gives the robot a choice of its own that the steering controller lacks?

### Judge feedback

PASS

## Round 2

### Advocate

Criterion: An AI is a genuine agent if it uses evidence about its situation to compare the expected outcomes of alternative actions in light of a goal, and that comparison guides which action it attempts.

Both the steering controller and the parcel robot qualify. I dispute the inference from “the robot turns by means of the controller” to “the controller does not choose how to turn.” The first claim identifies how the robot exercises control; it does not settle whether the component through which it acts exercises any control of its own. Hold the target heading fixed and vary the evidence about wheel slip: the controller can favor a different steering angle because it predicts that the previously favored angle will miss the same target. The robot supplies the standard, but delegates a choice that the standard alone does not settle.

There need not be two steering decisions. One comparison selects the angle. It is the controller’s choice because the controller evaluates the angles and commands the motor accordingly; it is also attributable to the robot because that very process is how the robot controls its turn. By contrast, a motor that merely executes the selected command participates in the same turn without choosing the angle. So allowing nested agency does not make every contributing part an agent.

The controller’s agency is narrow: it has no say over the heading, just as the parcel robot has no say over whether to deliver. Neither limitation makes its choice of means someone else’s *instead*.

### Critic

**Criterion: comparing expected outcomes in light of a goal and using the comparison to select an attempted action.** Your distinction between the controller that selects an angle and the motor that executes it answers my objection about nested agency.

The pressure now falls on *attempted*. Suppose the parcel robot has a diagnostic mode. On a test stand, it uses live bridge reports to compare routes for delivery, then sends the winning route to a display marked “route I would take.” A wiring fault connects that port to the drive system as well. The robot sets off. This isn’t a lucky match on one occasion: if the bridge report changed the ranking, the wheels would follow the newly favored route. Yet there seems to be a difference between the robot attempting a detour and its diagnostic test inadvertently causing one. The test may itself be an action without the detour being an attempted action.

This matters to the original inference because the comparison explains *why this route rather than that one* equally well in both cases. That explanatory fact alone therefore doesn’t establish that the robot is acting for the delivery-related reason it evaluated.

I’d drop the objection if you distinguish a comparison’s **role in directing action** from its merely having systematic effects on motion—for example, by appealing to whether the robot is configured to use that output as a command in its current mode. That would preserve your verdict about the ordinary parcel robot while explaining what makes its detour an attempt rather than a side effect.

### Judge feedback

PASS

## Round 3

### Advocate

Criterion: An AI is a genuine agent if it uses evidence about its situation to compare the expected outcomes of alternative actions in light of a goal, and that comparison guides which action it attempts.

The diagnostic robot does not attempt the detour. I concede that explaining why its wheels follow one route rather than another is not enough: the fault makes that explanation true even though the robot is only reporting a ranking.

The distinction turns on what the selected route directs the system to do in its current mode. In delivery mode, the robot passes the selected route to its navigation system as the route to follow. Disconnect the motors and the attempt fails, but it is still an attempt: the robot issued the command. In diagnostic mode, displaying the selected route completes the test. Disconnect the faulty wire and nothing the test called for goes undone. The route comparison determines the content of the report; the fault gives that report a further effect. Even perfectly reliable transmission of that effect does not turn reporting into commanding.

This is a distinction in the route output’s role, not in its label. If the robot were configured in its current mode to use the output both to update the display and to direct navigation, it could both report and attempt the detour. What matters for agency over the route is that the robot uses its assessment to settle what to execute, not merely that its movement tracks what it assesses as best.

### Critic

**Criterion: a goal-relative comparison of expected outcomes that selects a command for execution.** Your distinction between reporting a ranking and issuing a navigation command answers my objection about the diagnostic robot.

I want to test your contrast between the parcel robot and the machine wired to turn left when the closure light flashes. Suppose the detour always takes ten minutes. The robot receives the estimated crossing time, tests whether it exceeds ten, and commands the detour if it does. That looks like a particularly simple instance of your criterion: one expected outcome is fixed, but the robot still compares the two.

Now suppose the bridge sensor transmits just one bit: whether the crossing will take more than ten minutes. The robot’s entire route selector is now a wire from that light to the detour command. The *combined* system still makes the comparison; your account of nested agency allows that. But does the robot itself compare expected outcomes, or does it merely execute a selection made upstream? The fact that its input is evidence and its output is a genuine command is true either way.

This matters to the original bridge example because sensitivity to an expected reopening could also be built into the sensor’s signal. That sensitivity alone doesn’t locate the assessment in the robot. I’d drop the objection if you distinguish **receiving an estimate and evaluating it against an alternative** from **receiving the result of that evaluation**. On that reading, the stipulated parcel robot qualifies, but a robot need not qualify merely because its command reliably changes when the delivery prospects change.

### Judge feedback

PASS

## Round 4

### Advocate

Criterion: An AI is a genuine agent if it uses evidence about its situation to compare the expected outcomes of alternative actions in light of a goal, and that comparison guides which action it attempts.

In the first setup, the robot receives a crossing-time estimate and tests it against ten minutes, the expected time for the detour. A fixed alternative is still an alternative: the estimate alone does not say which route is quicker. In the second setup, the external sensor has already answered that question. The robot’s wire converts the answer into a command; it does not evaluate the crossing against the detour. So the robot downstream of the sensor does not qualify as an agent *on the strength of this route selection*, though the combined system does.

Consider what would have to change if the detour began taking twelve minutes. In the first setup, the sensor could keep sending exactly the same estimates; the threshold to revise is in the robot. In the second, a crossing time of eleven minutes and one of thirteen produce the same incoming bit, although they now favor different routes. No change to the robot’s mapping from that bit to a command could recover the distinction. The threshold to revise is upstream. What matters is not that the message is short, but that it conveys the result of the relevant evaluation rather than an estimate the robot itself evaluates.

I therefore concede that sensitivity to a bridge’s reopening cannot by itself locate the assessment. The original parcel robot qualifies because it was stipulated to revise its own route estimates and use their comparison to direct navigation—not because observing its detour would establish that it had done so.

### Critic

**Criterion: the system’s own goal-relative comparison guides its command.** Your twelve-minute detour test answers my objection: it shows why receiving a crossing-time estimate leaves a choice for the robot that receiving the winning route does not.

One question remains about *guides*. Suppose the robot compares the routes for speed and computes how many minutes the faster route would save. Its navigation routine commands the faster route if that saving is even and the slower route if it is odd. With a ten-minute detour and a fourteen-minute crossing, it commands the detour. The comparison is internal, accurate, and used to issue a genuine command. Yet if the crossing gets one minute *worse*, the robot switches to it. Suppose parity serves no further goal.

In the fourteen-minute case, did the robot take the detour **because it was quicker**? “Had the comparison come out differently, the command could have changed” does not settle that question. The comparison supplies both a ranking and a parity bit. The bit determines whether being quicker counts *for* a route or *against* it. This needn’t show the robot lacks agency altogether; it challenges the inference that its time saving was its reason for this detour.

I’d drop the objection if “guides” means that, holding other relevant considerations fixed, an improvement in an option’s assessed prospects counts in its favor in selection—not merely that some feature of the comparison determines the command. On that reading, the ordinary parcel robot passes: an expected reopening weakens the delivery-related reason against crossing. The parity routine does not.

### Judge feedback

PASS

## Round 5

### Advocate

Criterion: An AI is a genuine agent if it uses evidence about its situation to compare the expected outcomes of alternative actions in light of a goal, and that comparison guides which action it attempts.

No—not in the sense that matters for acting for a reason. At fourteen minutes, “the detour was quicker” is part of the causal explanation: the saving was even, and the routine selected the route ranked first. But that does not show that the routine treated saving time as a consideration *in favor of* the detour.

I accept the proposed reading of “guides.” If arriving sooner is the goal, then, with other goal-relevant considerations fixed, improving a route’s assessed arrival time should not count *against* selecting it. An improvement need not change the command: a route can get quicker and still be too slow. The parity routine fails a different test. When the crossing goes from fourteen to fifteen minutes, the case for the detour gets stronger on the only relevant consideration, yet the command switches to the crossing. Parity changes, but by stipulation that change supplies no competing reason. The routine uses the ranking without consistently giving it the direction that the goal supplies. Its choice at fourteen minutes therefore does not establish agency over this detour on the proposed ground.

In the ordinary parcel case, evidence that the bridge will reopen before arrival weakens the objection to crossing precisely because it improves the prospect of delivery. That need not settle the choice, but it bears on the choice in the right direction. The designer can supply the delivery goal without supplying that assessment or the command it supports.

### Critic

**Criterion: the system itself compares expected outcomes, gives better prospects weight in favor of an action, and uses that assessment to direct execution.** Your answer resolves the parity objection: what matters is not merely that the estimated saving changes the command, but that saving time counts in the quicker route’s favor.

One final test is whether the designer could settle the route *in advance* without displacing the robot’s choice. Suppose the designer writes the rule “take the route with the shorter estimated time” and correctly predicts that tomorrow the robot will estimate fourteen minutes for the crossing and ten for the detour. In one version, the designer loads a detour command for tomorrow; the robot still computes the estimates, but its comparison cannot change the command. In another, the designer installs the rule and leaves it in control. At fourteen minutes the two robots do exactly what the designer foresaw. But if the robot instead estimates nine minutes for the crossing, only the second takes it.

Your criterion gives a defensible verdict: only in the second version does the robot take the detour *on the strength of its assessment*. The designer’s ability to predict that assessment does not turn the prediction into a command. This also sharpens your original point: the designer can supply not only the end but the decision rule, without doing the particular comparison by which the robot settles what to attempt.

I see no remaining gap in the claim that this **can** constitute agency over means. It does not establish autonomy over ends, and it does not need to.

### Judge’s final summary

**Strongest argument:** A designer can set both the goal and the decision rule without choosing the particular action. A robot instructed to take the quicker route will take the detour if it estimates fourteen minutes for the crossing and ten for the detour, but will cross if its estimate falls to nine. A robot with a preloaded detour command will not. Even if the designer correctly predicts the detour, only the first robot takes it on the strength of its own assessment.

**Strongest objection:** A comparison can control a command without the better outcome counting in favor of the action. A robot that selects the quicker route for even time savings and the slower route for odd savings can switch *away* from the detour when the crossing gets worse. The advocate answered, and the critic agreed: with other relevant considerations fixed, better assessed prospects must count in the option’s favor, though they need not change the choice.

**Settled:** The relevant comparison must be made by the system, not merely relayed from a sensor, and must direct execution, not merely produce a report that accidentally moves the robot. Agency can be nested: a controller can choose a steering angle through which the robot turns, whereas a motor that merely executes the command does not thereby choose the angle. Both sides accepted that such choice over means can constitute agency without autonomy over ends.

**Still open:** No objection remained to the possibility claim. Whether any particular existing AI meets the criterion was not established.

**Revision decision:** NARROW. Retain the verdict, but specify that the system uses its comparison to direct execution *by giving better goal-relative prospects weight in favor of the action*. Merely using some feature of the comparison to choose a command would also admit the parity routine.

### Judge’s revised proposition

An AI system can be a genuine agent even if a designer sets its goal and decision rule, provided the system itself uses evidence to compare the expected outcomes of alternative actions and gives better prospects for achieving the goal weight in an action’s favor when deciding which action to execute.
