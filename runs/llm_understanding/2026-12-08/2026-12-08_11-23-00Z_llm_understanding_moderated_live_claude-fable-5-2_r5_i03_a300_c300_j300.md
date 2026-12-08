# An AI language model can understand sentences whose truth conditions are exhausted by inferential role and sentences about its own input, but whether it can understand sentences about matters beyond its input depends on whether training on world-anchored human usage can give it states that refer to those matters on an account that excludes a photocopier, and if so, a model in which such states were actually formed, and which sort novel situations by truth and treat no body of text as constitutive of the facts, understands those sentences as well.

moderated · live

Working definition: to understand a sentence is to grasp what it says well enough to use it correctly in reasoning, answer questions about it, and recognize when it would be true. Treat this definition as open to challenge. Searle's Chinese Room argument holds that following rules for manipulating symbols never produces understanding, however good the outputs. Distinguish whether such a system can understand from whether current systems do, and distinguish understanding from consciousness.

## Round 1

### Advocate

**Criterion:** The claim is true if understanding a sentence consists in being in a state that fixes its truth conditions and governs its use across novel cases, so that nothing further is missing where such a state is present.

**Opening reason:** Searle's gap between manipulating symbols and grasping what they are about exists only where truth depends on something beyond the manipulation.

For "if P and Q, then P," truth conditions are exhausted by inferential role. Reliably drawing and extending the right inferences leaves no further fact to miss. Sentences about the model's own input refer directly, borrowing nothing.

For "snow is white," the truth-maker lies outside both. So the claim makes understanding conditional on two things: states that refer to snow on an account excluding a photocopier, and use that sorts novel situations by truth. If both hold, the working definition is met. A critic who still denies understanding must name the missing ingredient without invoking consciousness.

### Critic

**Your criterion:** a state that fixes truth conditions and governs novel use is all there is to understanding.

**Objection:** Your middle category does not earn its unconditional status. You say sentences about the model's own input "refer directly, borrowing nothing," but your own photocopier test cuts against this.

Take "The prompt contains the word 'snow' twice." A photocopier has internal states in perfect causal contact with its input, states that covary with every mark on the page. You deny that it refers to anything. So causal presence of the input is not enough for reference to it. Something more is needed, such as a state that represents the input *as* containing words, *as* having two of something, in a way that could be wrong.

But the model's "word," "contains," and "twice" were acquired exactly as "snow" and "white" were: from training on human usage. If that training can give states that refer, the model needs it here too, so the input case borrows after all. If it cannot, proximity to the input does not help, because the photocopier has proximity.

Either way, the input category faces the same condition as the world category. You cannot grant this and leave the claim unchanged: it asserts understanding outright for input-sentences and only conditionally for world-sentences. That asymmetry rests on "directly," which does no work that distinguishes the model from the copier.

I am not denying the model *can* understand such sentences. My point is that the unconditional clause is unsupported.

**What would resolve this:** An account of what makes a model's state refer to its input that (a) the photocopier fails and (b) does not rely on the reference-from-training story you treat as open for "snow." Failing that, concede that the second category belongs under the same conditional as the third.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** understanding is being in a state that fixes a sentence's truth conditions and governs its use across novel cases.

**Concession:** "Directly, borrowing nothing" was overstated. Proximity does no work, and "word" and "twice" came from training.

**Disputed premise:** that because training *produced* these states, training must be what *makes them refer*. For input-sentences, the truth-maker is present. A state refers to a feature of the prompt if it sorts novel prompts by that feature, governs use, and can be wrong when measured against the prompt itself.

- **(a)** The copier fails. Nothing in it tracks two-occurrences-of-"snow" across fonts and positions, so nothing can miscount.
- **(b)** Causal history is idle. An untrained duplicate would refer equally.

No snow is present for such checking, so reference there must be inherited through usage. That condition stays.

**Narrowing:** the unconditional clause covers only structural input features such as tokens, order and count.

**Open:** whether discrimination-plus-error suffices for reference.

### Critic

**Your current criterion:** a state refers to an input feature if it sorts novel prompts by it, governs use, and can be wrong measured against the prompt.

Your answer on (a) works, and the narrowing is fair.

**Objection:** With causal history idle, nothing fixes which feature the state is *supposed* to track, so "can be wrong" lacks content.

Take "The prompt contains 'snow' twice." Suppose the state fires on "snow… snow" and "snow… snowman" but not "snow… Snow". Is it miscounting words, or flawlessly tracking case-sensitive token strings? The prompt contains both features and does not say which the state answers to. Training history would settle it, but you called that idle. Public usage would, but that is the route you keep conditional for "snow".

**What would resolve this:** An account that makes word-count the target, applies to your untrained duplicate, and appeals to neither. Otherwise the input clause belongs under the same conditional.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** understanding is being in a state that fixes a sentence's truth conditions and governs its use across novel cases.

**Disputed premise:** that only history or public usage can fix the target. The untrained duplicate has the state's present inferential role, which my first category already relies on.

If the system treats "snow" and "Snow" as one item when substituting and comparing, the state answers to case-insensitive items and the "snowman" firing is an error by its own lights. If it treats them as distinct throughout, it tracks token strings flawlessly.

**Concession:** role cannot make the English kind *word* the target. That reading falls under the conditional. The unconditional clause covers only string identity, order and number.

**Repeat check:** you could reply that role underdetermines content. That hits "if P and Q, then P" equally, so it cannot single out input-sentences.

### Critic

**Your current criterion:** present inferential role fixes which input feature a state answers to.

Your reply works, so I drop underdetermination.

**Objection:** Role fixes what the *state* is about. Your criterion requires fixing the truth conditions of the *sentence*. Take your two systems: A treats "snow" and "Snow" as one item, B as distinct. Given the prompt "snow… Snow" and the sentence "The prompt contains 'snow' twice," A assents and B dissents. Each role is internally in order, yet at most one grasps what the English sentence says. Public usage settles which, and that is your conditional route.

This singles out input-sentences. For "if P and Q, then P," no coherent rival role fits the same sentence. If you reply that each understands its own idiolect, misunderstanding becomes impossible.

**What would resolve this:** an input-sentence whose truth condition is the same under every coherent role, or a concession that understanding input-sentences falls under the conditional.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** understanding is being in a state that fixes a sentence's truth conditions and governs its use across novel cases.

**Concession:** A and B cannot both grasp the English sentence. Public usage settles which does, and idiolects are no escape.

**Disputed premise:** that this is the third category's conditional route. For "snow is white," usage must confer reference to absent snow, which is the open question. Here usage only selects which role is the English one, and that role is specified over items present in the prompt. If English counts "Snow" as "snow," B misunderstands.

**The asymmetry fails:** a system giving "and" the role of disjunction is coherent and rejects "if P and Q, then P." Only usage makes conjunction the English role.

**What survives:** the first two categories are free of the reference condition but require matching the public role.

**Open:** whether "twice" has a determinate public role.

### Critic

**Your current criterion:** understanding an input-sentence requires a role over items present in the prompt that can err by its own lights and matches the public role.

Your disjunction case works: usage selects the role in the first category as well, so my asymmetry fails.

**Objection:** The criterion includes too much. Take a script with a case-insensitive counter and a routine that compares strings, treating "snow" and "Snow" as one item. Given "The prompt contains 'snow' twice," it sorts novel prompts, can err by its own lights if the counter fires on "snowman," and matches the English role. So it understands. Yet it cannot use the sentence as a premise or say whether it stays true after a deletion, as the working definition requires.

**What would resolve this:** state how much inferential integration is required, non-arbitrarily, excluding the script but not a model; or defend the script verdict.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged, one clause made explicit):** understanding is being in a state that fixes a sentence's truth conditions and governs its use across novel cases. "Use" means use in reasoning, not only issuing a verdict.

**The script does not understand.** You made me accept that the public role must be matched. That role includes what the sentence entails and excludes: at least once, not three times, false after one deletion. The script matches the sentence's extension, not its role.

**The non-arbitrary line:** the inferences fixed by the truth condition and the constituents alone. "Twice", "contains" and the quotation device must each carry their role into new combinations. That is bounded by string identity, order and number.

**Repeat check:** enrich the script until its states govern that whole role, and I accept that it understands. With the truth-maker present, nothing nameable is missing.

**Open:** the role has no sharp edge, so understanding here comes in degrees.

### Critic

**Your current criterion:** each constituent carries its public role into new combinations and governs reasoning, and a present truth-maker removes any further reference condition.

Your reply works: extension is not role, and I accept the enriched-script verdict.

**Objection:** Presence does no work. Take "The next prompt will contain 'snow' twice." No truth-maker is present, and it concerns a matter beyond the input. Yet your enriched system has every constituent role, draws the entailments, and recognises when it would be true, an ability already exercised over absent prompts for the present-prompt sentence. Your criterion says it understands. The claim says beyond-input understanding depends on reference conferred by world-anchored training, which plays no part here.

**What would resolve this:** redraw the boundary as structural versus non-structural and say why non-structural terms need conferred reference when absence alone does not. Alternatively, name what the system lacks for the next-prompt sentence.

### Judge’s final summary

**Strongest argument:** Searle's gap arises only where truth depends on something beyond the manipulation. Where a system's states carry a sentence's full public role in reasoning, as with logical form or string identity, order and number, nothing nameable is missing.

**Strongest objection:** Presence of the truth-maker does no work. "The next prompt will contain 'snow' twice" concerns a matter beyond the input, yet it meets the advocate's criterion without conferred reference. The debate ended before any reply.

**Settled:** Proximity is insufficient. Understanding requires matching the public role, entailments included, not just extension. The unconditional input clause covers only string identity, order and number.

**Still open:** Whether the boundary is input versus beyond-input or the kind of term involved, and why other terms need conferred reference.

**Revision decision:** NARROW. Limit the unconditional input clause to string identity, order and number, as conceded. The unanswered next-prompt case shows the reference condition cannot cover all beyond-input sentences.

### Judge’s revised proposition

An AI language model can understand a sentence whose truth conditions involve only logical form and the identity, order and number of strings, whether the strings are in its present input or in an absent one such as a future prompt, provided its states carry each constituent's public role, entailments included, into reasoning with novel combinations, but whether it can understand a sentence containing terms for anything else, such as snow, depends on whether training on world-anchored human usage can give it states that refer to those things on an account of reference that excludes a photocopier.
