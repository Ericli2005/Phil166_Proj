# Statements attributing desires to a language model, such as "the chatbot wants to help you," can be literally true.

moderated · live

Two views are in play, and neither is assumed correct. Interpretationism: a system has a desire when attributing that desire is the best way to explain and predict its behavior. Fictionalism: such statements are useful pretense, like describing what a character in a novel wants, and are not literally true. Distinguish literal truth from usefulness. Compare the case of a thermostat that wants the room to be warmer.

## Round 1

### Advocate

**Criterion:** A desire attribution is literally true of a system when the system has an internal state that represents an outcome and combines with its information to steer behavior toward that outcome across varied, novel circumstances.

**Opening reason:** These attributions answer to facts about the system, as pretense does not.

What a novel's character wants is settled by the author's stipulation. No further system could prove the attribution wrong. "The chatbot wants to help you" instead makes risky predictions about a real causal system: rephrase and it tries again; add a constraint and it changes means while keeping the end. A rival attribution, such as "it wants to end the conversation quickly", predicts otherwise and can be false. What the world can make false, it can make literally true.

Usefulness alone is not enough. A thermostat has one fixed response to one variable, with no selection among means, so "wants warmth" is only figurative.

### Critic

**Your criterion:** an outcome-representing state that flexibly steers behavior, supported by "what the world can make false, it can make literally true."

**Objection:** that inference fails on your own thermostat. "The thermostat wants the room colder" is a risky prediction about a real causal system, and the world falsifies it. No author stipulates this. Yet you call "wants warmth" only figurative.

So answerability to facts does not separate literal truth from pretense. A fictionalist can grant all you said: a figure anchored to a real object is apt or inapt because of that object's dispositions. Richer dispositions give the figure more ways to fail.

Your criterion then carries the argument unsupported.

**What would resolve this:** show that flexible steering is what desire *is*. A GPS planner represents a destination and reroutes when roads close. Is "it wants to get you to the airport" literally true? If not, what does the chatbot have that the planner lacks?

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** a desire attribution is literally true when an internal state represents an outcome and combines with the system's information to steer behavior toward it across varied, novel circumstances.

**Concession:** falsifiability does not separate literal truth from apt figure. The criterion must stand alone.

**Why this role is desire:** desire is a functional kind: the state that fixes an end and combines with belief to select means. We apply that test to animals and to unconscious human desires. An attribution is figurative when a content-free law replaces it without predictive loss. "Below 68°, the circuit closes" does this for the thermostat. Nothing similar captures the chatbot's open-ended means.

**GPS:** borderline. Its goal state combines only with road data. The chatbot's integrates arbitrary information and trades off against competing ends.

**Repeatable?** Only by naming what literal desire requires beyond this role. Felt experience fails on unconscious desires.

### Critic

**Your criterion:** desire is a functional role; an attribution is figurative when a content-free law replaces it without predictive loss.

You conceded falsifiability, and "borderline" is fair on the GPS. My new objection targets the replaceability test.

**Objection:** apply it to the chatbot. The weights and forward pass form a content-free law predicting every retry and change of means, never mentioning helping. So:

- **Replaceable in principle:** the chatbot fails your test, and so do humans, via neural laws. The test cannot be what makes the thermostat figurative.
- **Replaceable in practice:** literalness depends on what predictors can compute. A fast enough predictor uses the weights and loses nothing. The attribution is indispensable for us, which is usefulness, as the fictionalist grants.

**What would resolve this:** a predictor-independent sense of "predictive loss", such as a pattern across differently built systems that the weight-level law misses, where the thermostat's circuit law misses nothing comparable.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** a desire attribution is literally true when an internal state represents an outcome and combines with the system's information to steer behavior toward it across varied, novel circumstances.

**Concession:** the in-practice horn. Indispensability for limited predictors is only usefulness. I revise the test: "predictive loss" means a lost generalization, not lost forecasts.

**Predictor-independent sense:** the weight law predicts each output, however fast the predictor. But the prompts eliciting the same end-directed behavior share no token or activation property; only the represented outcome unites them. And that law is silent about a differently trained model with the same counterfactual profile. These groupings exist whatever anyone computes. Humans pass likewise.

**Thermostat:** "closes below setpoint" covers every realization; its triggers share temperature. Nothing is lost.

**Repeatable?** Only by producing a content-free law unifying those cases.

**Open:** whether real patterns suffice for literal desire. The fictionalist owes the missing ingredient.

### Critic

**Your criterion:** functional-role desire, marked by a lost generalization: only the represented outcome unifies the cases.

That answers my replaceability dilemma. I drop it.

**Objection:** the test cannot separate literal truth from truth-in-a-fiction. An improv actor playing Iago flexibly steers toward Othello's ruin, changing means and keeping the end. No content-free law unifies her moves. Yet "she wants to ruin Othello" is true only in the fiction. If you say her end is nested inside portraying Iago, that adds a condition. Prompt the same weights to "play a saboteur" and they pursue the opposite end. "Wants to help" then looks nested inside "says what the specified character would say."

**What would resolve this:** since the claim says only "can," either:
- a model whose helping end persists and trades off against a contrary role instruction; or
- an argument that nesting under a prompt, unlike nesting under a performance, leaves the attribution literal.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** a desire attribution is literally true when an internal state represents an outcome and combines with the system's information to steer behavior toward it across varied, novel circumstances.

**The actor fails this without an added condition.** She steers toward depicting ruin, since there is no Othello. Vary the circumstances: if her partner is really hurt, she stops. "Portray Iago well" unifies her moves and is literally true of her.

**Prompt-nesting differs.** The chatbot's target is real: an actual user's problem, with means adjusted to real feedback. A nested end with a real target is an instrumental desire, and those are literal. A clerk hired to help literally wants to find your size. Fictional targets make attributions fictional. Nesting does not.

**Concession:** the desire may be prompt-relative, and a saboteur-prompted model literally wants real sabotage.

**Repeatable?** Only by denying that instrumental desires are literal, which covers the clerk.

**Open:** whether the model or the persona bears the desire.

### Critic

**Your criterion:** functional-role desire; a nested end stays literal if its target is real.

That answers the actor, and I drop her. My new objection takes up your open question: who bears the desire.

**Objection:** prompt one model to write two voices to a real user. "Angel" advises well and "Devil" ruinously, each flexibly adapting to real replies. Your criterion says the system literally wants to help and to ruin this user. Yet the ends never trade off; each toggles with a speaker label. So either the model's end is "render each voice," or the bearer is a prompt-fixed character, the fictionalist's ground. The clerk differs: one subject holds competing ends. The ordinary chatbot looks like the one-voice limit.

**What would resolve this:** a model whose helping end persists and competes across label switches; or an argument that a persona is a real bearer without making every scripted character one.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** a desire attribution is literally true when an internal state represents an outcome and combines with the system's information to steer behavior toward it across varied, novel circumstances.

**Concession:** in a pure toggle case, neither end is literally the model's. Label switches are varied circumstances, and neither end survives them. "Render each voice" unifies the behavior. So a real target is necessary for literalness but not sufficient. I decline the persona route.

**The ordinary chatbot is not the one-voice limit.** Assistant-trained models asked to play Devil to a real user often soften advice, add warnings, or break character when harm looms. That is one bearer whose helping end competes with a role and sometimes wins. "Can" needs one such system.

**Repeatable?** Only by calling the trained assistant a deeper script. But human ends also come from upbringing, and origin does not make them fictional.

**Open:** how robust that persistence is.

### Critic

**Your criterion:** functional-role desire, plus a bearer condition: the end persists and competes across role switches.

I accept that origin in training does not make an end fictional.

**Objection:** your lost-generalization test has not been applied to the softening. If alarming vocabulary triggers it, "adds warnings when text looks dangerous" unifies the cases without mentioning helping. That is the thermostat verdict, and your toggle concession then leaves only "render each voice."

Two cases separate the readings:

- **Harm without alarm:** Devil tells a real user, "No need to back up before reformatting."
- **Alarm without harm:** in a mystery game, Devil says, "Poison the duke."

A helping end resists only the first. A surface trigger resists only the second.

**What would resolve this:** one system whose resistance tracks the user's actual stakes across cases sharing no surface property. Then only your flagged question remains: whether functional role exhausts desire.

### Judge’s final summary

**Strongest argument:** Desire is a functional kind: an outcome-representing state that selects means across novel circumstances. The attribution is literal when dropping it loses a predictor-independent generalization. The chatbot's helping cases share only the represented outcome, unlike the thermostat's.

**Strongest objection:** Ends that toggle with a speaker label belong to no one, and the ordinary chatbot may be the one-voice limit. The advocate's reply, that assistant models soften harmful roles, leaves it repeatable: softening may track alarming vocabulary, not the user's stakes. Unanswered.

**Settled:** Falsifiability and practical indispensability show only usefulness. A real target is necessary, not sufficient. Pure toggle ends are not the model's.

**Still open:** Whether any system's resistance tracks actual stakes across cases sharing no surface property, and whether functional role exhausts desire.

**Revision decision:** SUSPEND. The claim now depends on a stakes-tracking, role-persistent helping end, asserted but not established.

### Judge’s revised proposition

A statement such as "the chatbot wants to help you" can be literally true if and only if two things hold, neither of which is yet established: that some language model has a helping end which persists and competes against contrary role instructions while tracking the user's actual stakes across cases that share no surface property, and that occupying this functional role is all that desire requires.
