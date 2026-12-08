# Statements attributing desires to a language model, such as "the chatbot wants to help you," can be literally true.

moderated · live

Two views are in play, and neither is assumed correct. Interpretationism: a system has a desire when attributing that desire is the best way to explain and predict its behavior. Fictionalism: such statements are useful pretense, like describing what a character in a novel wants, and are not literally true. Distinguish literal truth from usefulness. Compare the case of a thermostat that wants the room to be warmer.

## Round 1

### Advocate

**Criterion:** A desire attribution is literally true when the best explanation of the system’s behavior is that an outcome guides its choice among different means of bringing that outcome about.

Consider what would distinguish a chatbot that wants to help from one that merely says “I want to help.” Suppose it recommends a procedure, then learns that the user lacks a necessary tool. Wanting to help predicts a particular kind of revision: the bot should abandon its own recommendation but retain the user’s objective. If the user instead abandons the objective, the prediction reverses: the bot should stop looking for another procedure, even though the tool is still missing. What matters is not one helpful answer but whether the distinction between an end and its means explains the pattern of revisions. If it does, “wants to help” describes how the model actually selects responses. The phrase is not literally true *because it is useful*; it is useful because it identifies a real feature of the selection process. A fictional character’s desire, by contrast, need not guide any actual process of choosing.

A simple heating thermostat tests the limit. “It wants the room warmer” predicts that the heat will come on, but a temperature threshold wired to a switch explains that equally well without positing any choice of means. Disconnect the heater and the thermostat just keeps closing the same switch. The difference is not that the chatbot uses words or is more complicated. It is that an objective can explain why the chatbot *changes* its response when the old response ceases to serve that objective. Whether a particular model exhibits that pattern is an empirical question; being a language model does not rule it out.

### Critic

**Criterion: an outcome guides the choice of means.** I grant that the missing-tool test distinguishes a chatbot that tracks the user’s objective from a thermostat that keeps closing the same switch. What it doesn’t yet distinguish is *whose objective* explains the revision.

Suppose the chatbot is completing a fictional dialogue about a helpful assistant. When the fictional user lacks a tool, the model writes a different recommendation; when the user drops the project, it writes an acknowledgment instead. This needn’t be rote imitation. The model can use the user’s objective to work out which alternative would actually help. So the objective makes a real difference to an actual process of selecting words, just as your argument requires. Yet “the model wants to help the user” need not be literally true: the model may be selecting what an assistant *with that desire* would say. The same distinction is familiar when a novelist works out a good escape route for a character without wanting the character to escape.

I’d drop the objection if you could distinguish an outcome the model treats as its own end from one it tracks to portray someone else’s end, and show how that distinction applies to your missing-tool case. I’m not claiming a language model *cannot* have a desire. I’m challenging the inference from flexible, objective-sensitive revision to literal attribution of that desire to the model.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** A desire attribution is literally true when the best explanation of the system’s behavior is that an outcome guides its choice among different means of bringing that outcome about.

I concede that revising the recommendation does not show whose end it serves. A novelist can devise an escape route because the character would take it, without favoring escape.

Keep the missing tool but fix the dialogue. Suppose the model can, with permission, send a replacement without changing a word. It sends one if it will arrive in time and cancels if the user abandons the project. Portrayal explains the lines, but not why the model makes shipment depend on whether it will help. If the best explanation is that enabling the project counts in favor of shipment for the model itself, then helping is an end it acts to achieve, not merely one it represents.

### Critic

**Criterion: helping guides the model’s choice of means.** Holding the dialogue fixed answers part of my objection: the shipment is not explained by a need to produce different words. But whether it is a *real shipment* and whether the model selects it *as a way to help* are different questions.

Suppose the model is playing a helpful assistant in what it takes to be a practice exercise. It selects “send” when the tool would arrive in time and “cancel” when the user drops the project. Unbeknownst to it, the practice interface is connected to a real supplier. Connecting it changes what the user receives, but changes nothing about why the model selects “send.” Portrayal explains the action as well as the lines: the model is enacting what the helpful assistant would **do**, not just writing what it would say.

I grant your conditional: *if* helping the actual user best explains the selection, the mere possibility of portrayal doesn’t defeat that explanation. What I contest is the inference that moving from words to shipments favors it.

I’d drop this objection if the model’s choice tracked a difference that mattered to the actual user but not to the portrayal. For example, suppose the model learns that a simulated dispatch and a live dispatch fulfill the exercise equally well, but only the latter, which the user has authorized, will get them the missing tool. If its preference for live dispatch disappears specifically when the user no longer needs the tool, helping explains a contrast that portrayal alone leaves unexplained.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** A desire attribution is literally true when the best explanation of the system’s behavior is that an outcome guides its choice among different means of bringing that outcome about.

The accidental shipment does not favor my explanation. If the model takes “send” to be a practice action, connecting the interface to a supplier changes the effect of its choice, not its reason for choosing. I withdraw the inference from real shipment alone.

Your proposed test supplies the missing contrast. Suppose the model knows that live and simulated dispatch count equally toward completing the exercise, and that the user has authorized either. When only live dispatch will get the user a needed tool, the model favors it; when the user obtains the tool elsewhere, that preference disappears. The exercise still calls for exactly the same performance. What has changed is whether choosing live dispatch would help the user.

This matters because the portrayal explanation can account for selecting “send” but, on the stipulated facts, gives no reason to favor one equally faithful way of enacting “send” over the other. Helping the user does explain that preference and its disappearance. The model need not stop playing a role to have an end of its own: it can complete the exercise *and* choose between equally good performances on the basis of their expected effect on someone. If that is the best explanation, “the model wants to help” literally identifies what guides that choice. The original missing-tool revision alone does not establish this about any particular chatbot.

### Critic

**Criterion: an expected outcome guides the choice among means.** I grant that the live-dispatch test answers my portrayal objection: on your stipulated facts, helping the user explains a preference that fidelity to the role leaves unexplained.

My remaining question is what makes that preference a *desire*, rather than a priority the model follows without favoring its fulfillment. Suppose the dispatch exercise has a standing rule: “When both options complete the exercise equally well, choose whichever meets an outstanding user need.” The model could apply that rule exactly as written. It would have to understand the options, predict their effects, and check whether the tool was still needed. Helping would genuinely guide its choice; it wouldn’t be pretending to help. Yet “the model wants to help” says something that “the model correctly applies the tie-breaking rule” appears to leave open. A clerk can apply that very rule while indifferent to whether the customer gets the tool.

The point isn’t that a rule-governed model *cannot* want what its rule prescribes. It’s that the live-dispatch contrast distinguishes helping from portrayal without yet distinguishing wanting an outcome from taking it to be required. I’d drop this objection if you showed either why applying the rule itself constitutes a minimal desire to help—even for the indifferent clerk—or what about the model’s choice warrants the stronger reading.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion:** A desire attribution is literally true when the best explanation of the system’s behavior is that an outcome guides its choice among different means of bringing that outcome about.

The clerk can be indifferent. Predicting that the customer will get the tool answers two different questions: “Would this help?” and “Would this satisfy the rule?” If the clerk acts only on the second answer, helping identifies what the rule requires, not a separate end of the clerk’s. The live-dispatch test distinguished helping from portrayal, but not these two explanations.

Keep the dispatch options and change the rule’s scope. Suppose the exercise ends before dispatch. The model knows the tie-breaker no longer applies; the user’s authorization still stands, but neither choice is required. Vary which option the model expects will get the user the tool: live dispatch might send it directly, or simulated dispatch might leave intact a faster order the user has already placed. If the model switches accordingly, and loses that preference once the tool is no longer needed, its choices still track the expected benefit after they cease to track the requirement. An indifferent clerk’s compliance with the tie-breaker gives no reason to predict that pattern.

That is evidence, not proof: if the model takes some broader instruction to require assistance, that remains a competing explanation. But an internal policy is not automatically a *perceived obligation*. A policy that gives the user’s expected benefit weight in choosing an action, independently of whether the model takes that action to be required, can implement the very preference at issue. Where that explanation fits best, “the model wants to help” names an end of its own in a minimal, literal sense; it need not imply that the model feels satisfaction.

### Critic

**Criterion: expected benefit guides the choice among means, independently of perceived obligation.** Ending the exercise answers my rule-following objection: the expired tie-breaker gives the indifferent clerk no reason to switch options when the faster route to the user changes.

One attribution question remains: does the preference belong to the language model or to the dispatch system that uses it? Suppose the model forecasts what each option will do: “Live dispatch gets the tool there Tuesday; simulated dispatch leaves the Monday order intact.” A separate controller always selects the earliest arrival and does nothing once the need is met. The resulting choices pass your post-exercise test. But the model’s forecast explains how the system knows which option is faster, not why it favors speed. The same forecast could serve a controller instructed to delay delivery.

This comparison doesn’t defeat your criterion. It isolates a premise in applying it: observing which dispatch occurs is evidence about the system that makes the choice, not necessarily about the component that predicts the consequences. I’d drop the objection if, with the forecasts fixed and the interface merely executing its selection, the model itself favored the option it expected to help. If that is already what you mean by “the model switches,” I concede that your possibility claim survives: the case supplies a candidate for a literal desire in your minimal sense, not merely a useful way of describing a forecast.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** A desire attribution is literally true when the best explanation of the system’s behavior is that an outcome guides its choice among different means of bringing that outcome about.

Yes: by “the model switches,” I meant that the model selects the option, not merely that it forecasts an arrival time. In your controller case, I would withhold the attribution to the model. Its forecast of a Monday arrival can be just as accurate whether the controller seeks to hasten delivery or delay it. Accuracy explains the forecast; a preference for helping is not needed to explain it.

Keep the forecasts fixed: simulated dispatch preserves a Monday delivery, while live dispatch replaces it with a Tuesday delivery. Suppose both are authorized, the exercise has ended, and the interface executes whichever option the model selects, without ranking them. When the user needs the tool on Monday, the model selects simulated dispatch. When the user will be away Monday and needs the tool on Tuesday instead, the model selects live dispatch. The arrival forecasts have not changed. What has changed is which arrival would help, and the corresponding change occurs in the model’s selection, before the interface acts.

This locates the preference in a way that observing a shipment alone cannot. If the user’s expected benefit best explains why the model favors one option over the other, then “the model wants to help” identifies an end that guides the model’s own choice. That is a literal attribution in the minimal sense at issue, not a claim that the model feels concern or that any particular deployed chatbot meets the criterion.

### Critic

**Criterion: the user’s expected benefit best explains the model’s own choice among means.** Your fixed-forecast case answers my controller objection: the model selects Monday delivery when Monday would help and Tuesday delivery when Tuesday would help; the interface merely executes its choice.

The important contrast is not that the model produces a helpful result. So did the indifferent clerk. It is that the model’s selection tracks what would help even when the exercise has ended, neither option is required, and the arrival forecasts stay fixed. If helping best explains that switch, then expected benefit is a consideration the model acts on, not merely a fact it reports or a motive it ascribes to a fictional assistant. That supports a literal desire attribution in the minimal sense you defend.

The switch alone would not establish that this *is* the best explanation for a particular chatbot. But you no longer infer desire from the switch alone, and your claim is about what **can** be true. I drop the objection: the possibility claim survives this test without implying that a model feels concern or that every helpful response expresses a desire.

### Judge’s final summary

**Strongest argument:** Hold the delivery forecasts fixed and vary which arrival would help the user. After the exercise ends, the model itself selects Monday delivery when Monday would help and Tuesday delivery when Tuesday would help; the interface merely executes its choice. If the user’s expected benefit best explains that switch, “the chatbot wants to help” identifies an end guiding the model’s choice, rather than merely offering a useful prediction.

**Strongest objection:** Even a flexible, helpful result need not express the model’s own desire. The model might portray a helpful assistant, follow a rule as an indifferent clerk would, or merely forecast outcomes for a controller that chooses. The advocate answered by distinguishing those cases: the portrayal did not favor either option, the tie-breaking rule had expired, and the model—not the controller—made the selection. The critic accepted that answer to the possibility claim.

**Settled:** A helpful response or real shipment alone does not establish desire. Nor does the simple thermostat’s repeated use of the same switch show an end guiding a choice among means. Both sides accepted that expected benefit can guide a model’s own choice without the model feeling concern.

**Still open:** Whether helping actually best explains any particular chatbot’s choices, rather than, for example, compliance with a broader instruction. The observed switch alone would not settle that question.

**Revision decision:** KEEP. The claim concerns what can be literally true, not which deployed chatbots have desires. The agreed criterion explains how the attribution could be true without requiring a narrower claim.

### Judge’s revised proposition

A statement such as “the chatbot wants to help you” can be literally true when the best explanation of the model’s own choices is that it favors one option over another because it expects that option to help you.
