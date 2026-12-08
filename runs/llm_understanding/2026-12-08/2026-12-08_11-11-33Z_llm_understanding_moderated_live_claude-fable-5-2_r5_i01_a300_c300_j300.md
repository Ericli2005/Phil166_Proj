# An AI language model can understand the meaning of a sentence.

moderated · live

Working definition: to understand a sentence is to grasp what it says well enough to use it correctly in reasoning, answer questions about it, and recognize when it would be true. Treat this definition as open to challenge. Searle's Chinese Room argument holds that following rules for manipulating symbols never produces understanding, however good the outputs. Distinguish whether such a system can understand from whether current systems do, and distinguish understanding from consciousness.

## Round 1

### Advocate

**Criterion:** A system understands a sentence if it grasps the content well enough to draw the right inferences, answer novel questions about it, and tell which circumstances would make it true, through systematic competence and not lookup of stored responses.

**Opening reason:** We credit a person with understanding "The bridge collapsed before the ambulance crossed" because they infer the ambulance did not cross by that bridge, see what would falsify the sentence, and do the same for sentences they have never met. Handling unboundedly many new sentences rules out stored answers. It requires internal states that track how word meanings compose and what follows from them. A language model can in principle have such states, so it can meet the criterion.

Searle infers from "the man following the rulebook does not understand" that no understanding is present. The inference fails because the man is a component, and the candidate understander is the whole system.

I make no claim about consciousness.

### Critic

**Your criterion:** systematic inference plus truth-condition discrimination, not lookup.

**Objection: it cannot distinguish tracking meaning from tracking form.**

Take a small rule-based logic engine. Given "Every blicket is a dax. This is a blicket," it infers "This is a dax," answers novel questions, and states what would falsify the sentence ("a blicket that is not a dax"), for unboundedly many sentences. That is not lookup.

Your criterion says it understands. But "blicket" has no content to grasp. So systematicity rules out lookup without showing that the states track *meanings*. The systems reply does not help, because the whole engine has only form.

The weak point is "tell which circumstances would make it true." The engine does this only by producing more sentences.

**What would resolve this:** either

- a reading of that clause that excludes the engine but that a text-trained model can meet; or
- a defense of inferential role alone as meaning, with a reason the blicket verdict is not a reductio.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** unchanged, with one clause made explicit: "the right inferences" include those that depend on what particular words mean, not only on logical form.

**Blicket engine:** I concede it does not understand "blicket". Neither does a human, since the word has no content. The engine grasps only the logical words, so its verdict is no reductio.

On contentful sentences, the engine fails my criterion. It cannot tell whether "the span fell at noon; the ambulance arrived at one" makes the bridge sentence true. That requires sorting independently described situations that share no vocabulary with the sentence, which takes states that distinguish bridges from blickets.

**Can you repeat the objection?** Only by saying text-to-text is always form. I dispute that. A human examined in conversation also produces only sentences. What matters is what the internal states are sensitive to, and sorting unboundedly many novel situations requires encoding how things stand in the world.

**Open:** whether testimony without perception suffices.

### Critic

**Your criterion:** meaning-dependent inference, shown by sorting independently described situations that share no vocabulary with the sentence.

The blicket reply works: the thin engine fails the lexical clause. My new objection targets the step you added.

**Objection:** Enrich the engine with thousands of consistent invented rules: "a fep that zogs is a blicket," "zogging only follows wugging." It correctly rules that "the fep wugged, then zogged" makes "there was a blicket" true, for unboundedly many vocabulary-disjoint descriptions. The inferences depend on the particular words, so your test is passed. Yet you conceded "blicket" has no content, and only word-to-word relations were added. So sorting described situations does not show "encoding how things stand in the world."

**What would resolve this:** a principled difference between the invented network and a model's "bridge" network, such as inheritance from world-directed human usage, with an argument that inheritance suffices for aboutness. That closes your testimony question.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** I am changing it. Sorting vocabulary-disjoint descriptions is necessary but not sufficient, as your enriched engine shows. I add that the states doing the sorting must be shaped by, and answerable to, world-directed usage.

**The principled difference:** The invented network answers to nothing. If a rule said "zogging precedes wugging" instead, nothing would be wrong, so the engine cannot misrepresent blickets. A model's "bridge" network can be mistaken. If it encodes that bridges float unsupported, it is wrong about bridges, because its states were formed by the usage of speakers whose words were regulated by actual bridges. A state that can be correct or incorrect about how things stand has content, and the engine's states do not.

**Why inheritance suffices for aboutness:** It already does for humans. You understand "Caesar crossed the Rubicon" and "the Higgs boson decays" with no perceptual contact with either. Your terms refer because you acquired them from a chain of usage anchored in the things themselves, and your competence is answerable to that chain. If inheritance could not transmit aboutness, most human understanding of history and science would fail too. The model stands in the same chain, and unlike the engine, its structure was derived from the usage and was not stipulated.

**Can you repeat the objection?** Not in its present form, because the invented network has no anchor and no possibility of error. You could reply that a human's deference works only because some of their own words are perceptually grounded. I do not think the Caesar case needs that, since perceiving rivers does not fix who Caesar was, but I have not shown that an entirely testimonial web suffices.

**Surviving claim:** A model whose systematic competence is inherited from world-anchored usage can understand sentences in the way humans understand testimony-learned ones.

### Critic

**Your criterion:** vocabulary-disjoint sorting by states derived from and answerable to world-anchored usage.

The Caesar point works. I target the step from "derived from usage" to "answerable to the world."

**Objection:** Train the same model only on consistent fiction where bridges float. You say it is wrong about bridges. But it has captured its source perfectly. A human reader is not mistaken, because she treats stories as stories and sources as fallible; that stance lies in her. Ancestry alone gives error relative to the text, and the engine has that too: a bug can deviate from its rules. So "can misrepresent bridges," your principled difference, is not delivered.

**What would resolve this:** a feature of the system, not its history, separating "the sources say p" from "p," such as judging described testimony false given other described evidence.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (changed):** I add a clause your case forces: the system must itself treat sources as fallible evidence, distinguishing "the sources say p" from "p". Vocabulary-disjoint sorting by usage-derived states stands.

**Concession:** Ancestry alone gives only fidelity to text. A model merely mirroring the floating-bridge corpus is not wrong about bridges.

**The feature:** Answerability lies in handling conflict. The system can reject a report that the bridge stood given described wreckage, weigh witnesses by reliability, and separate what a story says from what is so. Its errors are then errors by its own lights.

The engine cannot do this. Its rules constitute its vocabulary, so no evidence outweighs them. A text-trained model can, since modeling lies, corrections and disputes requires tracking that gap.

**Can you repeat the objection?** Only by noting all its evidence is described. Whether that suffices without perception remains open.

**Surviving claim:** A model with this stance can understand sentences.

### Critic

**Your criterion:** vocabulary-disjoint sorting by usage-derived states that treat sources as fallible.

The stance is a system feature, as I asked. I dispute that the engine cannot have it.

**Objection:** Give the invented engine defeasible, weighted rules: "zog-residue outweighs testimony." It rejects reports, ranks witnesses, revises rules, errs by its own lights. Yet "blicket" stays contentless. So the stance supplies no object, and content rests on ancestry again.

Test the conjunction. Train a model on the human corpus with every word enciphered. Hand-build an engine state-for-state identical. Your criterion says only the first understands, so history alone decides, against your appeal to what states are sensitive to.

**What would resolve this:** commit and defend one:

- **Externalism:** understanding depends on history; say why the twin verdict is acceptable.
- **Structuralism:** the twin understands too; say why the smaller invented network fell short.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged, one commitment explicit):** Usage-derived states sort vocabulary-disjoint situations and treat sources as fallible. The history clause is essential, so I take externalism.

**Concession:** The defeasible engine shows the stance supplies no object. Ancestry supplies it, and the stance makes the system answerable to it. Each of your last two cases removes one half, so neither suffices alone.

**Twin verdict:** The hand-built twin, if truly invented and not copied, does not understand "bridge" sentences. Understanding includes recognizing when a sentence would be true. Truth conditions depend on reference, and reference is relational, so nothing makes the twin's tokens about bridges. Putnam's Twin Earth speaker gets the same verdict: identical states, different truth conditions.

I withdraw the intrinsic reading of "sensitive to."

**Can you repeat the objection?** Not the dilemma. Whether a chain without perception transmits reference remains open.

**Surviving claim:** A model trained on anchored usage, with both features, can understand sentences.

### Critic

**Your criterion:** vocabulary-disjoint sorting plus fallibility stance, with content supplied by a history of anchored usage (externalism).

Externalism answers my dilemma. It also puts the claim on the step you flag as open: that training is a reference-transmitting link.

**Objection:** A photocopier is causally derived from bridge-regulated usage and inherits no reference, so ancestry needs something in the receiver. In your Caesar case that is the learner's intention to use the name as her source did, a contentful state she already has. Caesar shows a referrer extending reference, not a system acquiring its first contents. Putnam's twin likewise: history selects which content, not whether any. Your two features cannot fill the gap, since you conceded the defeasible engine has both without an object. Each half being necessary does not make the conjunction sufficient.

**What would resolve this:** an account of the first link needing no prior intentional states, for example training selecting states for covarying with worldly structure, that excludes the photocopier.

### Judge’s final summary

**Strongest argument:** A text-trained model can sort novel, vocabulary-disjoint situations by truth, treat sources as fallible, and inherit content from world-anchored usage, as humans do with "Caesar crossed the Rubicon."

**Strongest objection:** Ancestry needs something in the receiver. A photocopier inherits no reference, and the Caesar learner already has contentful states. The advocate conceded that a contentless engine can have both system features, and the objection went unanswered.

**Settled:** The advocate conceded that sorting, ancestry and the fallibility stance are each insufficient alone. The advocate adopted externalism, so a hand-built, state-identical twin does not understand. The critic accepted that testimony transmits reference for humans.

**Still open:** Whether training is a reference-transmitting first link for a system with no prior intentional states, on an account that excludes the photocopier.

**Revision decision:** SUSPEND. The claim rests on that link, which the advocate flagged as unshown. Narrowing would only restate the contested step.

### Judge’s revised proposition

Whether an AI language model can understand the meaning of a sentence depends on whether training on world-anchored human usage can give a system with no prior contentful states its first referring states, on an account that excludes a photocopier, because if it can, then a model that sorts novel situations by truth and treats its sources as fallible can understand, and if it cannot, then no text-trained model can.
