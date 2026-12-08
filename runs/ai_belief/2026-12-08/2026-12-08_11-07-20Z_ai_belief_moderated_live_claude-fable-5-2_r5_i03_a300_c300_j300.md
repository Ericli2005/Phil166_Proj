# An AI system can possess beliefs, because either states that guide inference and action and can be mistaken are sufficient for belief, which artificial systems already have, or belief further requires rich inference and an error standard that answers to the system's own ends, which a designed self-maintaining system can meet since being designed does not disqualify a system from having ends of its own.

moderated · live

Working definition: a belief is a state that guides inference and action and can be mistaken. Treat this definition as open to challenge. Distinguish the possibility of AI belief from claims about any particular system.

## Round 1

### Advocate

**Criterion:** The claim is true if an artificial system can have states that guide its inference and action and can be mistaken, whether the error standard is thin (any misrepresentation) or thick (error by the system's own ends).

**Opening reason:** On the thin reading, a navigation system that routes over a closed bridge already qualifies. The serious objection is that this error is ours, set by the designers. So take the thick reading.

What makes an end a system's own is its present organization. An organism has ends because it is self-maintaining: its persistence depends on its own activity, so it bears the cost of misrepresenting a predator. Origin does no work here. Evolution is an external, purposeless shaper, and a bacterium synthesized molecule-for-molecule has the same stake as its natural twin.

So a designed, self-maintaining system whose misrepresentations jeopardize its maintenance errs by its own ends. This shows possibility, not that any existing system qualifies.

### Critic

**Your criterion:** on the thick horn, a state is mistaken by the system's own ends when misrepresenting jeopardizes its self-maintenance.

I grant that origin does no work. My objection targets the step from "bears the cost" to "is mistaken".

**Objection: self-maintenance yields a standard of harm, not falsity.** Take a designed, self-maintaining robot whose battery estimate reads 15% low. It recharges early and outlasts an accurate twin.

- **If the state is not mistaken**, "mistaken" means "bad for me". The state is then a control setting, like a cautious thermostat threshold, and represents nothing.
- **If it is mistaken**, correspondence to the facts does the work. That is the thin standard, which you conceded looks like ours.

Your final inference presupposes that misrepresentation is fixed independently of harm.

**What would resolve it:** an account of how the system's organization fixes what a state represents, so that the beneficial low reading comes out false without borrowing the designer's reading.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion (unchanged, one clarification):** The claim is true if an artificial system can have states that guide its inference and action and can be mistaken. On the thick reading, the mistake must be fixed by the system's own organization. I had run together two jobs that the critic's case separates: the system's ends make the error *its* error, and something else must fix *what* the state represents.

**The premise I dispute:** that if correspondence does the work, it must be the designer's correspondence. The system's own use of the state can fix what it must correspond to.

In a system with rich inference, the battery estimate does more than trigger recharging. It also feeds predictions of shutdown time, judgments about whether a distant charger is reachable, and revisions when predicted and observed depletion diverge. The state's content is the condition under which those uses jointly succeed, and only actual charge meets it.

So the 15%-low reading is mistaken. It helps in one use, but the robot also declines reachable trips and mispredicts its shutdown. When it outlasts its own forecast, its own error-correction registers the mismatch, with no designer's reading consulted. Falsity is therefore not harm: this token is false and beneficial.

**Concession:** For the thermostat, and for any state with a single use, the dilemma holds. Nothing separates a biased representation from a cautious setting. So the thick horn needs the "rich inference" clause of the claim. Self-maintenance alone is not enough.

**Can the objection recur?** It can in one form. Suppose the low reading served every use equally well. I would then say the state represents usable charge with a margin and is not false. That answer leaves content somewhat indeterminate in sparse systems, and how much inferential richness makes it determinate remains open.

### Critic

**Your criterion:** a state's content is the condition under which its several uses jointly succeed; the system's ends make the error its own.

Your reply answers my objection as posed: with multiple uses, a token can be false yet beneficial.

**Objection: "jointly succeed" lacks a standard.**

- **If success means serving the robot's ends,** the uses do succeed: it outlives its twin. Then the state means "charge with a margin" and isn't false.
- **If success means downstream predictions come true,** one representation's truth fixes another's content, which is a regress.

Error-correction doesn't help. Put the 15% bias in the sensor, so observations inherit it. No mismatch registers, and your rule finds nothing false. "Mistaken" collapses into "internally inconsistent".

**What would resolve it:** a success standard that is neither benefit nor a further representation's truth, or an argument that the whole web of uses makes the coherently biased robot mistaken about charge.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged; one retraction):** The claim is true if an artificial system can have states that guide inference and action and can be mistaken, the mistake fixed by its own organization. I retract treating error-correction as constituting falsity; detection is only evidence.

**Premise disputed:** that success is either net benefit or another representation's truth. A use succeeds when the action it guides achieves its goal, a worldly event. That is assessed per use, so it isn't net benefit: the long-lived robot skipped a reachable charger. It ends the regress: reaching the charger or shutting down is undergone, not represented. Content is the condition explaining success across uses: actual charge.

**Sensor case:** Unnoticed, the robot still declines a completable trip. So mistaken isn't inconsistent.

**Recurrence:** Only if no action fails; then the state represents charge on a shifted scale, not error.

**Open:** whether maintenance needs fix goals' content.

### Critic

**Your criterion:** a use succeeds when its guided action achieves its goal; content is the condition explaining success across uses.

Worldly events end the regress, so I drop that horn.

**Objection: no action fails, so your recurrence clause applies.** The declined trip is an omission. Two assignments fit all behaviour:

- **A:** the state represents actual charge and the goal is reachable trips. The reading is false.
- **B:** the state represents charge less reserve and the goal is trips reachable with reserve. Nothing is false.

Per-use assessment presupposes goals. Your only goal-fixer, maintenance, favours B. A twin reading 15% high dies en route, a real failure. So error appears only where bias harms: "mistaken" again tracks "bad for me".

**What would resolve it:** a goal-fixer independent of designer and maintenance benefit that selects A, or a beneficial bias that makes an attempted action fail under every maintenance-compatible assignment.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (unchanged):** The claim is true if an artificial system can have states that guide inference and action and can be mistaken, the mistake fixed by its own organization.

**Concession:** For a constant bias, B wins. That reading accurately represents charge less reserve.

**Where the inference fails:** Benefit selects the mapping, but a token is false when it departs from that mapping, whether or not it helps.

**Requested case:** Under B, mid-delivery, a glitch drops one reading 15% below charge less reserve. The robot aborts a delivery completable with reserve. By luck the charger later loses power, and the robot outlasts its stranded twin. An attempted action fails. The token is false under A and B, yet beneficial.

**Recurrence:** Only via a gerrymandered assignment C with an exception for that moment. The exception explains no success.

**Open:** Whether explanatory power excludes C on principle.

### Critic

**Your criterion:** maintenance benefit selects a state's mapping, and a token is false when it departs from that mapping, whether or not it helps.

The glitch case meets my request: the token is beneficial yet deviant under both A and B.

**Objection: departure from a benefit-selected mapping defines malfunction, not falsity.** Take the robot's coolant valve. Maintenance selects its mapping: it opens in proportion to temperature. A glitch opens it too wide once, a heat spike luckily follows, and the robot outlasts its twin. That is your structure exactly, yet a valve position is off-spec, not false.

- **If departure suffices,** the valve has beliefs.
- **If more is needed,** that extra does the work and is unstated. "Several uses" fails: valve position also feeds pump and fan control.

**What would resolve it:** a feature the reading has and the valve lacks that makes deviation an error about the world, and that also excludes the single-use trigger.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion (unchanged):** The claim is true if an artificial system can have states that guide inference and action and can be mistaken, the mistake fixed by its own organization.

**Concession:** Departure from a benefit-selected mapping only defines malfunction. The valve shows more is needed.

**The extra feature:** The reading settles no action alone and contributes only by matching a condition.

- **The valve acts.** Its aperture cools by its own physical effect, whatever else the robot is doing. Deviation is doing the wrong thing.
- **The reading informs.** Its voltage powers nothing. With a distance estimate it yields go or abort, and with a schedule it yields a shutdown forecast. Only matching charge explains success across those combinations, so deviation is error about charge.

**Pump and fan:** They consume a signal of aperture. That signal may represent, but the valve does not.

**Single-use trigger:** It settles an action alone, so it is a setting.

**Open:** How much flexible combination suffices.

### Critic

**Your criterion:** a state represents when it settles no action alone and contributes, across combinations, only by matching a condition.

The acts/informs distinction handles the valve.

**Objection: the feature also fits setpoints.** The stored reserve margin from assignment B powers nothing, settles no action alone, and combines with charge and distance to yield go or abort. A glitch raises it once. The robot aborts a completable delivery, the charger luckily fails, and it outlasts its twin.

- **If the margin is a belief,** the setting/representation line you conceded for the trigger disappears.
- **If not,** "matching a condition" must separate them, yet the margin's success is also "explained" by matching environmental risk.

Combination separates inner states from effectors, not beliefs from settings.

**What would resolve it:** a feature the reading has and the margin lacks, perhaps in how it is updated, that makes it answerable to how things are.

### Judge’s final summary

**Strongest argument:** On the thick reading, the system's own organization can fix error. Maintenance selects a state's mapping, and a state that informs but does not act can be false yet beneficial, with no designer's reading consulted.

**Strongest objection:** Each proposed mark of representation also fits non-beliefs. The last case, the stored reserve margin, settles no action alone and combines flexibly, yet is a setpoint. It went unanswered.

**Settled:** Designed origin does not disqualify (critic granted). A token can be false and beneficial (critic granted). Self-maintenance alone, and departure from a benefit-selected mapping, are insufficient (advocate conceded). The thin horn was left undefended.

**Still open:** What feature the charge reading has, and the reserve margin lacks, that makes it answerable to how things are.

**Revision decision:** SUSPEND. The claim needs an account separating beliefs from settings. The latest candidate faces an unanswered counterexample, and the undefended thin horn cannot carry the claim instead.

### Judge’s revised proposition

Whether an AI system can possess beliefs depends on whether some feature fixed by the system's own organization, and not by a designer's reading, makes an action-guiding state answerable to how things are and so separates it from a stored setting such as a reserve margin, because if a designed self-maintaining system can have such a feature then an AI system can possess beliefs, and if no such feature exists then nothing distinguishes its supposed beliefs from control settings.
