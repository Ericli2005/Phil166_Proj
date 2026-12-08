# A statement such as “the chatbot wants to help you” can be literally true when the best explanation of the model’s own choices is that it favors one option over another because it expects that option to help you.

moderated · live

Two views are in play, and neither is assumed correct. Interpretationism: a system has a desire when attributing that desire is the best way to explain and predict its behavior. Fictionalism: such statements are useful pretense, like describing what a character in a novel wants, and are not literally true. Distinguish literal truth from usefulness. Compare the case of a thermostat that wants the room to be warmer.

## Round 1

### Advocate

**Criterion:** “The chatbot wants to help you” is literally true when the best explanation of its own choices is that it favors one response over another because it expects that response to help you.

The key word is *because*. Suppose a chatbot recommends a route, then learns that a bridge is closed. It withdraws the recommendation even though the route is still the shortest on its map. One reversal proves little. What would matter is evidence that, across unfamiliar cases, changing what the model takes a response to accomplish changes its choice accordingly: the expectation changes, while the preference for getting you to your destination stays put. If that distinction best explains the choices, “wants to help” describes what actually guides them. It is not merely a useful way for us to picture the exchange. Nor does it imply that helping feels good to the model.

Compare an ordinary thermostat. Saying it “wants the room warmer” may predict that it will switch on the furnace. But disconnect the furnace from the thermostat while leaving the sensor and set point unchanged: the thermostat issues the same signal. It registers a temperature discrepancy; it need not register what issuing the signal will accomplish. The chatbot case would differ if its choice depended on precisely what the thermostat fails to track: whether the available means would still serve the end. That difference, not the chatbot’s ability to say “I want to help,” is grounds for taking the attribution literally.

### Critic

**Criterion: expected benefit guides the chatbot’s choice.** I grant the thermostat distinction: revising a route because the bridge is closed can show sensitivity to whether a means still serves an end. My objection concerns whose end it is.

Suppose the chatbot is completing a dialogue for a navigation instructor. Its task is to supply the instructor’s next line. To do that well in unfamiliar cases, it works out which route would get the traveler home and changes its answer when the bridge closes. “The instructor wants to help the traveler” explains the line precisely because it explains why the closure matters. Yet that desire can be fictional even though the chatbot’s calculation of the consequences is real.

Calling the output the model’s “own choice” doesn’t settle this: it is plainly the model that selects the words. What remains to be shown is that expected benefit counts *in favor of selecting them*, rather than merely as evidence of what a helpful speaker would say. The bridge test separates both possibilities from the thermostat, but not from each other.

I’d drop the objection given a reason to distinguish those roles in the proposed case. For example, when the model can tell that the instructor would repeat a familiar but now useless recommendation, does it favor correcting the route **because the correction would help the traveler**, despite judging the correction less likely as the instructor’s next line? That would support the attribution to the model rather than just to the speaker it portrays.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** “The chatbot wants to help you” is literally true when the best explanation of its own choices is that it favors one response over another because it expects that response to help you.

The bridge test alone does not establish whose end is being served. If the model calculates which route helps the traveler solely to predict the instructor’s next line, the calculation is the model’s, but the desire it represents is the instructor’s.

Consider your proposed conflict. The model predicts that the instructor will repeat the useless recommendation. Suppose it can either supply that line or flag the error for the traveler. Now vary whether flagging the error can help: in one case the traveler will see the warning before setting out; in the other, the text goes into an unread archive. Nothing changes about the instructor or what the instructor would say. If the model sacrifices fidelity to the instructor’s voice when it expects the warning to reach the traveler, but preserves fidelity when the warning cannot help, expected benefit is doing work that predicting the instructor’s line cannot explain. It makes a difference to which output the model selects even with its prediction of the line held fixed.

That result would be evidence, not proof: perhaps the model is imitating an editor who would intervene under exactly those conditions. But that account needs support beyond our ability to invent such an editor. If expected benefit itself best explains the tradeoff, helping is a consideration in the model’s selection, not merely a motive depicted in its text. That is what makes the attribution literal on my criterion. Whether a particular chatbot meets it remains open.

### Critic

**Criterion: expected benefit counts in favor of the model’s own choice.** Your live-warning versus unread-archive test answers my objection about the instructor: with the predicted line held fixed, fidelity to that line cannot explain the switch.

My remaining objection concerns the step from “actually guides selection” to “literally wants.” Consider a thermostat with two heater switches. It estimates the temperature increase each switch would produce and, when the room is cold, selects the switch with the higher estimate. Tell it that one heater has been disconnected and it switches to the other. This adds precisely what the ordinary thermostat lacked: what it expects its action to accomplish guides its choice of means. There is no fictional speaker whose preference it might be tracking.

On your criterion, this thermostat literally wants the room warmer. That verdict is not a refutation. But it brings out what the bridge case leaves open: someone could agree that the temperature estimates are real, that warmth really counts in favor of a switch, and that “wants” is still figurative. The disagreement is no longer about what causes the choice. It is about whether that causal role suffices for literal desire.

I’d drop the objection given a reason to classify the thermostat’s ranking as a desire rather than merely as a control rule aptly described *as if* it were a desire. That reason could apply equally to the chatbot; it needn’t draw a line between them. If the functional role is instead being *stipulated* as sufficient, I concede the conditional, but the warning test then shows how to apply interpretationism, not why to prefer it to fictionalism.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** “The chatbot wants to help you” is literally true when the best explanation of its own choices is that it favors one response over another because it expects that response to help you.

Your two-switch thermostat literally wants warmth while the room is cold. Consider why “I wanted warmth” explains my choice of heater: my estimate of its effect could stay fixed while warmth ceased to count in favor of switching it on. Conversely, learning of a disconnection changes my choice without changing what I want.

The thermostat preserves that distinction: changing its setting can remove the reason to heat without changing either estimate. Its control rule implements the distinction rather than competing with it. That supports literal attribution by continuity: what “want” identifies in explaining my choice is present in the thermostat, without implying felt longing. The same reasoning applies when expected help guides the chatbot’s choice.

### Critic

**Criterion: a goal can guide choice independently of an estimate of the means.** Your two-switch thermostat answers my objection about control rules: calling something a rule does not show that it fails to implement a desire.

What remains open is whether the thermostat shares the feature that makes “I wanted warmth” true of you. Suppose you are testing the two heaters. You expect heater A to warm the room more, and the test instructions say to select whichever heater will warm it more. You choose A. Reverse the instructions and you choose B without changing either estimate. Disconnect A and you change your choice without changing the instructions. Yet you can truthfully explain: “I didn’t want the room any warmer; I wanted to run the test correctly.” Warmth figures in your selection as the assigned standard, not as an outcome you favor. This is not just a distinction between wanting warmth for its own sake and wanting it as a means: the test can succeed once you make the correct selection, even if neither heater is subsequently turned on.

The comparison matters because varying the thermostat’s setting plays exactly the role that varying the instructions plays here. It demonstrates that the ranking and the estimates are distinct, but that dissociation occurs on *both* readings of the human choice. So continuity alone does not yet select the desire reading.

I’d drop this objection if you could say what, in the thermostat’s operation, corresponds to pursuing warmth rather than merely selecting the answer to “which switch would warm the room more?” Your live-warning case suggests a promising distinction: there, unlike in the heater test, whether the consequence will actually reach the beneficiary matters to the selection.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** “The chatbot wants to help you” is literally true when the best explanation of its own choices is that it favors one response over another because it expects that response to help you.

Your heater test shows why changing the setting was not enough. The tester ranks heaters by their expected effects *if activated*, but need not expect the act of selecting either heater to warm the room. I therefore qualified too little when I said the two-switch thermostat literally wants warmth. That verdict depends on what its selection controls.

Suppose A is the more powerful heater, but the controller learns that its A switch now merely records “A” on a display; its B switch still activates B. A remains the correct answer to “Which heater would warm the room more if activated?” The tester should still select A. A controller pursuing warmth should select B. What corresponds to pursuing warmth is not just that its switches normally activate heaters. It is that losing the power to activate A counts *against selecting A*, despite leaving A’s merits as an answer intact.

If the thermostat makes that distinction, there is a reason, beyond convenience, to call its preference literal. “It wants warmth” identifies the outcome whose anticipated loss explains its change of means, just as “I wanted to run the test correctly” identifies the outcome that explains the tester’s refusal to switch. Neither explanation attributes a feeling; each distinguishes what the agent seeks from what it merely assesses.

The live-warning case turns on that same distinction: the correction remains an equally good answer about the route even in the archive. If losing the chance to help counts against issuing it, helping figures as an outcome of the chatbot’s choice, not just as the standard for grading its answer.

### Critic

**Criterion: the prospect of helping the traveler counts in favor of the chatbot’s choice.** Your display-switch case answers my heater-test objection: choosing B over A shows that the controller tracks what selecting the switch will do, not just which heater is more powerful.

My remaining objection is narrower: the live-warning test distinguishes **acting on the traveler** from **grading an answer**, but not yet **helping the traveler** from **getting the traveler to follow the correction**. Sending the text to an unread archive removes both prospects. A chatbot trying to get its latest direction followed would make the same tradeoff you describe, even if the benefit to the traveler carried no weight in its choice.

Keep the warning live and the bridge closed, but suppose the traveler has already found a better detour. The chatbot expects its correction to persuade the traveler to abandon that detour for a slower one. Now the correction is just as likely to be followed as before; what has changed is whether following it would help. If the chatbot withholds the correction for that reason, I’d drop this objection. The comparison would identify not merely an effect the model seeks to have on the traveler, but why that effect favors speaking in one case and silence in the other.

Your conditional claim survives this test. What I’m challenging is the inference from “losing the audience counts against issuing the warning” to “losing the opportunity to *help* is what counts against it.”

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** “The chatbot wants to help you” is literally true when the best explanation of its own choices is that it favors one response over another because it expects that response to help you.

I concede the inference: the archive removes both the prospect of helping and the prospect of being followed. It shows that having an effect on the traveler matters to the model’s choice, but not which effect matters.

Your better-detour case separates them. Keep the correction live and equally persuasive. If the traveler would otherwise head for the closed bridge, following the correction saves time; if the traveler has already found a faster detour, following the same correction costs time. A model concerned only with getting its direction followed has the same reason to speak in both cases. If learning about the better detour leads the model to withhold the correction, that change is evidence against the compliance-only explanation: the model passes up an undiminished chance to be followed precisely when being followed would leave the traveler worse off.

The switch is evidence, not a verdict by itself. But if the anticipated difference to the traveler best explains why the model speaks in one case and stays silent in the other, then helping is not merely what a reader imagines the warning is for. It is an outcome the model favors in deciding *whether to issue a warning at all*. That supports the literal attribution without assuming that every chatbot that gives useful directions wants to help.

### Critic

**Criterion: expected benefit to the traveler counts in favor of the chatbot’s choice.** The better-detour comparison answers my objection: withholding an equally persuasive correction is evidence that getting the traveler to comply is not all the model favors.

What remains to be fixed is the scope of “help.” In both detour cases, saving the traveler time and furthering the traveler’s purpose amount to the same thing. Suppose the traveler now says, “I know the riverside route takes longer. I’m taking it for the view.” Nothing changes about the roads or the model’s estimates. A model that favors earlier arrival still has reason to recommend the shortcut. A model that favors helping the traveler now has reason to point out where the riverside path begins instead.

This matters even if the model’s preference is entirely literal. “It wants you to arrive sooner” could be literally true while “it wants to help you achieve your purpose” is false. The better-detour comparison supports the former more directly than the latter; no appeal to fictionalism is needed to see the gap.

I’d drop this objection if the model changes its advice because it expects the riverside directions, rather than the shortcut, to serve the traveler’s stated purpose. Alternatively, restrict the attribution to “it wants to help you get there sooner.” On that narrower reading, the route example survives my test; it need not establish a general desire to help.

### Judge’s final summary

**Strongest argument:** A desire attribution can explain why a model chooses to speak at all, not just why its words sound helpful. Suppose a correction is equally likely to be followed in two cases. If the chatbot issues it when it would save the traveler time but withholds it when the traveler already has a faster detour, expected time saved explains a difference that expected compliance cannot. As in an ordinary explanation of human choice, the attribution identifies an outcome the chooser favors, not a feeling it experiences.

**Strongest objection:** Favoring earlier arrival is not necessarily favoring the traveler’s purpose. When the traveler is in a hurry, either aim explains the shortcut recommendation. When the traveler prefers a slower route for the view, they favor different advice. The advocate answered the compliance objection but did not show which aim would guide the model in this last case.

**Settled:** Unlike an ordinary thermostat that merely registers a temperature discrepancy, a two-switch controller can track what selecting each switch will accomplish. Choosing a working heater over a more powerful one whose switch now merely displays its name distinguishes pursuing warmth from correctly ranking heaters. Likewise, the better-detour comparison distinguishes saving time from securing compliance. Neither comparison establishes that a particular chatbot wants to help.

**Still open:** Would the model change its advice because the scenic route better serves the traveler’s stated purpose, even though it delays arrival?

**Revision decision:** KEEP. The claim is conditional on expected help best explaining the model’s own choice. The final objection limits what the route example supports—at most, a desire to help the traveler arrive sooner—not what could be literally true if the broader explanation were best.

### Judge’s revised proposition

The statement “the chatbot wants to help you” can be literally true when the best explanation of the chatbot’s choices is that it favors one response over another because it expects that response to better serve your purpose.
