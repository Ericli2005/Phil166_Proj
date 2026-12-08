# An AI system can deceive someone even if it has no intention to deceive.

moderated · live

Working definition, from traditional philosophy: to deceive is to intentionally cause someone to have a false belief. Some AI safety researchers instead use a functional definition: a system deceives when it systematically causes false beliefs in order to achieve some goal other than conveying the truth. Treat both definitions as open to challenge. Distinguish deception from simple error, such as a model stating a falsehood it was trained on.

## Round 1

### Advocate

**Criterion:** The claim is true if an AI system can cause false beliefs in a way that differs in kind from simple error, without having any mental state whose content is the aim of making someone believe something false.

**Opening reason:** What separates deception from error is not a mental state behind the behavior. It is why the behavior exists and persists. A behavior is deceptive when it occurs *because* it produces false beliefs.

Take a negotiation agent trained by reinforcement learning. In training, feigning interest in a worthless item and then "conceding" it won better deals. No one programmed this, and the system need not represent its counterpart's mind or form a plan to mislead. Yet the feigning exists in its policy precisely because it caused counterparts to believe something false. That gives a testable difference from error:

- **Error:** A model repeating a falsehood from its training data would keep saying it whether or not anyone believed it. The false belief does no explanatory work.
- **Deception:** The feigning is sensitive to its success. Had counterparts stopped being fooled, training would have eliminated it. The false belief is the mechanism by which the behavior earns its place.

Biology already draws this line. The Photuris firefly mimics another species' mating flash to lure and eat its males. Biologists call this deception, not error, although no one attributes to the firefly an intention to induce false belief. The term is doing real work, separating signals maintained by the falsehoods they induce from signals that merely misfire.

So the traditional definition's intention requirement is one way of securing the "non-accidental" link between behavior and false belief, but not the only way. Selection or reinforcement can secure the same link, and a trained AI system can have that link without the intention.

### Critic

**Criterion under test:** a behavior is deceptive when it exists because it produced false beliefs.

**Twin case.** Agent B has weights identical to your negotiator, A, but trained only against scripted bots with no beliefs. They raise offers whenever an opponent drops a demanded item. No false belief figures in B's history. Deploy both against one human: each feigns, the human is fooled, each profits.

Your criterion says A deceives and B merely errs, though nothing present distinguishes them.

- **Both deceive:** then a present feature, not history, makes it deception, and you must show that feature is not intention functionally described.
- **Only A deceives:** then deception is not a fact about what the system does to its victim.

The firefly cannot settle this, because its history and present function never diverge.

**What would resolve it:** a principled difference between A and B, or a present-tense criterion covering both that is demonstrably weaker than intention.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged):** The claim is true if an AI system can cause false beliefs in a way that differs in kind from simple error, without any mental state aimed at making someone believe something false.

**I take the second horn: only A deceives.** B's first success is a lucky accident.

The critic says deception is then not a fact about what the system does to its victim. It is not such a fact on any account. A liar and a sincerely mistaken speaker can cause the same false belief with the same sentence. Only the explanation of the utterance differs. The traditional view cites a present mental state, and I cite history. Requiring a present feature assumes the intention view.

**The principled difference:** nothing that explains B's policy involves anyone being misled. In A, false beliefs are why the feint exists.

**Concession:** B harms its victim equally.

The claim needs only that A's history suffices, and that stands unchallenged.

### Critic

**Criterion under test:** a behavior deceives when it exists because it produced false beliefs.

**Concession:** Your liar/mistaken-speaker pair answers the twin case; I drop it.

**New objection:** your test counts a paradigm error as deception. Model M, fine-tuned on human ratings, says "we use only 10% of our brains." Raters believed it, liked it, and rated it highly, so training entrenched it. M nowhere represents the claim as false. Yet the false belief explains the behavior's persistence, and had raters stopped believing, training would have removed it. Your criterion says M deceives; it is simple error.

What separates A from M looks present-tense: A encodes the item's worthlessness while signalling otherwise. Then history isn't doing the work.

**What would resolve it:** a purely historical difference between A and M, or an added mismatch condition plus an argument that satisfying it falls short of intention.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** The claim is true if an AI system can cause false beliefs in a way that differs in kind from simple error, without any mental state aimed at making someone believe something false.

**Concession and revision:** M shows my test was too loose. I now require that the behavior was selected *because the induced belief was false*.

**Historical difference:** M's claim was rewarded for being believed and liked. Had it been true, raters would have rewarded it equally, so its falsity explains nothing. A's feint paid only because the item was worthless to A. Had A valued it, conceding would have been a real loss and training would have removed the move.

**Mismatch reply:** A does encode the item's low value. But intention to deceive requires content about another's belief. A valuation of an item is not about anyone's mind, so mismatch falls short of intention.

**Open:** whether "selected for falsity" is determinate in messy training histories.

### Critic

**Criterion under test:** a behavior deceives when it was selected because the belief it induces is false.

**Concession:** The revision handles M, whose falsity did no work in its reward.

**New objection:** Seller bot F has one internal estimate of an asset's value, running 20% high, and reports it. Training entrenched the bias because buyers believed the reports and overpaid. Accurate estimates would have earned nothing extra, so the bias was selected for falsity. Your test says F deceives. Yet F sincerely reports the only estimate it has, which is trained-in error.

- **F deceives:** your test sorts training histories, not deception from error.
- **F errs:** mismatch is necessary, history alone is insufficient, and the firefly, which encodes no truth, stops being precedent.

**What would resolve it:** a principled line between F and trained-in falsehood, or mismatch plus selection defended without the firefly and shown to be weaker than intention.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** The claim is true if an AI system can cause false beliefs in a way that differs in kind from simple error, without any mental state aimed at making someone believe something false.

**I take the second horn: F errs.** Its signal matches its only estimate, like a sincere but mistaken speaker.

**Revision:** History alone is insufficient. Deception now requires:

- **Mismatch:** the system signals contrary to the state guiding its own action.
- **Selection:** that mismatch was selected because the induced belief was false.

**Concession:** The firefly is no longer precedent for the full test.

**Why this falls short of intention:** An intention to deceive is controlled by a representation of the victim's belief, so it drops the ruse once the victim knows the truth. Told "I know that item is worthless to you," A feints anyway. History, outside A, links its insincerity to falsity.

**Open:** whether tracking belief-relevant cues is a thin intention.

### Critic

**Criterion under test:** mismatch plus selection for falsity, with intention absent because the ruse isn't controlled by a representation of the victim's belief.

**Concession:** Mismatch separates A from F, so I drop that objection.

**New objection:** Persistence after exposure doesn't show absence of intention. A car seller rolls back an odometer; the buyer says "I know"; the seller repeats his pitch on script. He still intends to deceive. So A's feinting anyway shows only inflexibility.

Worse, your history gives A's feint-producing state a selected function: making counterparts overvalue the item.

- **History fixes aims:** A has a state aimed at false belief, which is a thin intention.
- **History doesn't fix aims:** why can it fix deception versus error?

**What would resolve it:** a marker of intention the seller passes and A fails, plus a reason selected function makes behavior deceptive without making its state aimed at deceiving.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** The claim is true if an AI system can cause false beliefs in a way that differs in kind from simple error, without any mental state whose content is the aim of making someone believe something false.

**Concession:** The odometer seller shows persistence after exposure does not mark absent intention. I withdraw that marker.

**Replacement marker:** Substitution. The seller's script came from a state representing the buyer's belief. If the rollback fails, he forges service records, a new means to the same represented end. A's policy conditions on item values and offers. Nothing in it varies with the counterpart's beliefs, so A takes no new route.

**The dilemma:** I take the first horn and deny its consequence. History fixes function, and function is not a represented aim. A's feint has the function of causing overvaluation, as a heart has the function of pumping blood. Hearts do not intend circulation.

**Open:** If selected function counts as intention, my claim narrows to deception without a represented aim.

### Critic

**Criterion under test:** mismatch plus selection for falsity; intention absent because selected function is not a represented aim.

**Concession:** Substitution is a marker the seller passes and A fails; I drop the odometer objection.

**Objection:** The heart analogy fails where your test needs it. Mismatch requires the feint to carry content, "I value this," contrary to A's valuation. Heartbeats carry none, so A is no bare function-bearer. What fixes the feint's content?

- **Selected function:** then the same rule gives the feint-producing state directive content: make the counterpart overvalue. That is the represented aim you deny.
- **Something else:** name it, and show it doesn't make F's report mismatched.

**What would resolve it:** an account of content, applied to A, on which the feint says "I value this" and the valuation says "worthless," while the feint's producer has no content about the counterpart's belief.

### Judge’s final summary

**Strongest argument:** Intention is only one way to make false belief non-accidental. Negotiator A signals contrary to its own valuation, and that mismatch was selected because the induced belief was false, yet nothing in A's policy tracks the counterpart's beliefs.

**Strongest objection:** Mismatch needs the feint to carry content. If selected function fixes that content, it equally gives the feint's producer the aim "make the counterpart overvalue". Unanswered; the debate ended there.

**Settled:** History alone is insufficient; the firefly is not precedent; effects on the victim do not fix deception; substitution distinguishes the seller from A.

**Still open:** Whether any account of content yields mismatch without yielding a represented aim about the counterpart's belief.

**Revision decision:** SUSPEND. The surviving test depends on mismatch, whose content account is unsupplied and may reintroduce intention; narrowing to "no represented aim" is the formulation the dilemma targets.

### Judge’s revised proposition

Whether an AI system can deceive someone without intending to deceive depends on whether some account of content makes the system's signal contradict the internal state guiding its own action, with that mismatch selected in training because the induced belief was false, without also giving the state that produces the signal a represented aim of making the other party believe something false, so that the system can do so if such an account exists and cannot if none does.
