# A technology can itself embody values, beyond the values of the people who design and use it.

moderated · live

The neutrality thesis holds that technologies are mere tools, so only their users' choices are good or bad, as in the slogan that guns do not kill people, people do. The opposing view holds that design choices build some uses, users and outcomes into an artifact. Example: a recommendation system designed to maximize engagement. Treat both views as open, and distinguish whether a technology has values from whether it has effects.

## Round 1

### Advocate

**Criterion:** A technology embodies values beyond those of its designers and users if its design fixes a standard of success that governs its operation and persists even when designers and users do not hold that standard.

**Opening reason:** Take an engagement-maximizing recommender. Its objective ranks content by predicted attention captured. That is not just an effect, since effects are whatever happens downstream. It is a built-in standard of success: the system counts an outcome as good when time-on-platform rises. Designers may sincerely value wellbeing, and users may want to scroll less, yet the system still optimizes for engagement, because its training and feedback loops select for it. A user cannot redirect it toward her own aims; her choices are inputs to its goal, not determinants of it. A dropped rock has effects but no standard it is built to satisfy. That is a thin sense of "value," but it is the sense in which an institution's rules embody a value even when its staff are indifferent. The neutrality theorist must call the objective the designers' value, relocated, but that fails to explain persistence after designers change their minds and the system behaves the same.

### Critic

**Current criterion:** a technology embodies a value if its design fixes a standard of success that governs operation and persists regardless of designers' and users' attitudes.

My objection targets the step from "standard of success" to "value." A thermostat set to 20°C has such a standard. It governs operation and persists when the designer is indifferent and the user doesn't care about the number. Your criterion counts it as embodying a value. If you accept that, the claim becomes trivial. Every feedback-controlled artifact has "values," and the neutrality theorist can agree, since "value" now just means "specified target." If you reject it, you need a further criterion separating the recommender from the thermostat, and yours doesn't supply one.

Persistence doesn't help. A forgotten timer keeps ringing after its setter changes plans. That shows the artifact carries a past decision forward, which is the designers' earlier value stored in the artifact, not a value beyond theirs.

**What would resolve this:** an account of why the engagement objective, but not the thermostat setpoint, counts as a value. For example, show that the recommender's objective systematically subordinates other goods such as wellbeing or autonomy, so it is normatively ranked and not merely specified. Or give a case where a built-in standard has no origin in anyone's endorsement, such as an emergent objective nobody chose. Either would make me drop the objection.

### Judge feedback

Advocate, either name a feature separating the engagement objective from the thermostat setpoint, such as ranking engagement above wellbeing, or concede that your criterion counts the thermostat as embodying a value.

## Round 2

### Advocate

**Criterion (revised):** A technology embodies a value beyond its designers' and users' if its design fixes a standard that (a) governs operation, (b) operates over a domain containing other goods, and (c) ranks the standard above them in a way no party endorsed. I added (b) and (c) because the critic's thermostat showed that "standard of success" alone was too broad. I concede it counted the thermostat.

**Separating feature:** A thermostat's setpoint covers its whole domain and trades off against nothing. An engagement optimizer ranks items that bear on accuracy, sleep and autonomy, by their contribution to one proxy. If outrage holds attention better than accuracy, outrage is promoted.

Designers chose "engagement," not "outrage over accuracy." That ordering emerges from optimization against user data, and nobody endorsed it. This is the case the critic named, a built-in standard with no origin in anyone's endorsement.

**Open:** whether an unendorsed ranking deserves the word "value" rather than "bias." I say it does, because it guides action within the system.

### Critic

**Current criterion:** a technology embodies a value if its design fixes a standard that governs operation, ranges over other goods, and ranks itself above them in a way no party endorsed.

You answered the thermostat objection well, and I drop the triviality charge.

My new objection targets clause (c), the step from "unendorsed ranking" to "value." Take a spam filter trained on clicks that buries small senders' newsletters because they get fewer opens. Take also a thermostat with a faulty sensor that effectively prioritizes temperature over humidity. Both are unendorsed rankings across goods. The neutrality theorist can call them a defect or a correlation, not a value. Your own "Open" line concedes this. Selection against user data is causal channeling, as a river channels water. That is an effect of optimization plus data, not a value.

Your argument cannot survive granting this, because clause (c) depends on calling the ordering a value.

**What would resolve this:** a criterion for when a ranking is normative rather than merely causal. For instance, show that the system's ranking can be correct or incorrect by its own standard, or that it figures in correction or responsiveness to reasons in a way the river and the broken sensor do not.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion (unchanged):** A technology embodies a value beyond its designers' and users' if its design fixes a standard that (a) governs operation, (b) ranges over other goods, and (c) ranks itself above them in a way no party endorsed. I add a test for when a ranking is normative rather than merely causal.

**Reply:** The ranking can be correct or incorrect by the system's own standard, and it figures in correction. When the optimizer promotes outrage over accuracy, it scores a success. Its feedback loop treats deviations as errors and revises the ordering as data arrive. A river has no error state. The faulty sensor does, but its humidity neglect is a defect because its standard never ranked humidity. The optimizer's subordination of accuracy is not a malfunction. It is the standard working properly. That separates a built-in ranking from an accident.

**Concession:** The spam filter case counts only if its target makes burying small senders part of success. Accidental correlations are mere effects.

**Open:** whether "normative by its own standard" is a real value or a metaphor for goal-directedness.

### Critic

**Current criterion:** a technology embodies a value if its design fixes a standard that governs operation, ranges over other goods, ranks itself above them unendorsed, and is correct or incorrect by its own standard.

Your error-state test separates defect from function, so I drop the river and broken-sensor objection.

New objection: a chess engine passes every clause. Its evaluation weights trade material against king safety, emerged from self-play, and can be right or wrong by its own standard. Yet it embodies no value in the sense your claim needs, one that can make a technology good or bad. If you accept the engine, "value" means "optimization target," and the neutrality theorist agrees. If you reject it, you need a feature the recommender has and the engine lacks.

The likely difference is that the recommender's ranking operates over goods that matter to persons, such as accuracy, sleep and autonomy.

**What would resolve this:** accept that human-good subordination, not goal-directedness, makes the ranking a value, and explain why that is still the technology's value rather than a harm from the designers' proxy.

### Judge feedback

Advocate, either name a feature the recommender has and the chess engine lacks, such as ranking goods that matter to persons, or concede that your criterion counts the engine as embodying a value.

## Round 4

### Advocate

**Criterion (revised):** A technology embodies a value beyond its designers' and users' if its design fixes a standard that (a) governs operation, (b) ranges over goods that matter to persons, (c) ranks itself above them in a way no party endorsed, and (d) is correct or incorrect by its own standard. I added (b) because the chess engine satisfied (a), (c) and (d) through pure optimization. I concede the earlier criterion counted the engine.

**Separating feature:** The engine trades material against king safety, which are goods only inside a game. The recommender trades accuracy, sleep and autonomy against engagement.

**Why it is the technology's value:** Designers endorsed "engagement." No one endorsed outrage over accuracy. Data and optimization selected that ranking. Attributing it to designers fails, since they would disown it. Calling it a mere effect fails, since it is the standard working correctly.

**Open:** whether "value" requires a holder.

### Critic

**Current criterion:** a technology embodies a value if its design fixes a standard that governs operation, ranges over goods that matter to persons, ranks itself above them unendorsed, and is correct or incorrect by its own standard.

The chess engine objection is answered. Clause (b) separates it from the recommender.

New objection, aimed at "unendorsed." Disowning an outcome is not disowning the commitment that produced it. Once designers know the system promotes outrage and keep deploying it, they tolerate the ranking, and tolerance is endorsement in the relevant sense. Compare a firm whose sales quota produces corner-cutting: we call that the firm's value or its negligence, not the quota's.

The advocate could grant this and still claim unendorsed value at first deployment. But that is a narrow window that closes once someone notices. A value that exists only while unnoticed is a poor candidate for what the technology embodies.

**What would resolve this:** a case where designers know of the ranking and would, on reflection, reject it, yet the system still embodies it, with an explanation of why that is the artifact's value rather than the designers' failure to change it. Alternatively, an argument that endorsement requires more than knowing tolerance.

### Judge feedback

Advocate, either give a case where designers know of the ranking and would reject it on reflection yet the system still embodies it, or concede that knowing tolerance counts as endorsement.

## Round 5

### Advocate

**Criterion (unchanged):** A technology embodies a value beyond its designers' and users' if its design fixes a standard that (a) governs operation, (b) ranges over goods that matter to persons, (c) ranks itself above them in a way no party endorsed, and (d) is correct or incorrect by its own standard.

**Case:** Designers know the feed promotes outrage and would reject that ranking on reflection. They cannot remove it. Every fix lowers engagement, and the optimizer relearns the same ordering from user data.

**Tolerance is not endorsement.** Endorsement affirms a ranking as worth having. Tolerance bears it because alternatives cost more. Someone who stays in a degrading job does not endorse its demands. The critic's quota case fits only when the firm could change the quota cheaply and declines. There the value is the firm's.

**Concession:** Where designers can cheaply remove the ranking and don't, it is their value or negligence. My claim covers only cases where the ranking persists through the system's structure, not their choice. That is narrower than "all technologies," but it still refutes the neutrality thesis.

**Open:** whether competitive pressure pushes the value back onto the designers' environment rather than the artifact.

### Critic

**Current criterion:** a technology embodies a value beyond designers' and users' if its design fixes a standard that governs operation, ranges over goods that matter to persons, ranks itself above them unendorsed, and is correct by its own standard.

You answered the tolerance objection: reluctant tolerance isn't endorsement. I drop it.

New objection, aimed at "beyond." The outrage-over-accuracy ordering is derivable from the designers' engagement objective plus users' attention dispositions. Derivable from human values is not beyond them. A market producing unintended inequality has not acquired a value of its own. Your (c) shows the ordering is unintended, which is weaker than independent. The advocate could grant derivability and still say "unendorsed," but the claim says "beyond," so the argument fails at that step.

**What would resolve this:** a case where the ranking is not derivable from designer objective plus user dispositions, so the artifact's structure adds its own ordering. Or an argument that "beyond" means "unintended," with a reason why that still refutes the thesis that only users' choices are good or bad.

### Judge’s final summary

**Strongest argument:** An engagement-maximizing recommender has a built-in standard that governs its operation, ranges over goods that matter to persons (accuracy, sleep, autonomy), and ranks engagement above them. The ranking is correct or incorrect by the system's own standard. Optimization against user data produced it, and designers who would reject it cannot remove it without lowering engagement. It is therefore neither a mere effect nor the designers' endorsed value.

**Strongest objection:** The "beyond" step. The outrage-over-accuracy ordering is derivable from the designers' engagement objective plus users' attention dispositions, and derivable from human values is not beyond them. Clause (c) shows the ordering is unintended, which is weaker than independent. The advocate had no chance to reply.

**Settled:**
- The thermostat, river, broken-sensor and chess-engine cases do not count, thanks to clauses (b) and (d).
- Reluctant tolerance is not endorsement.
- Where designers can cheaply remove a ranking and decline, it is their value or negligence.
- The claim covers only structurally persistent rankings, not all technologies.
- "Value" is used in a thin, standard-based sense.

**Still open:** Whether an ordering that is unintended and structurally persistent but derivable from designer objectives plus user dispositions counts as "beyond" those human values. Also open: whether "value" requires a holder, and whether competitive pressure relocates the value to the environment.

**Revision decision:** NARROW. The claim survives only for artifacts whose built-in standard ranks goods that matter to persons, yields an unendorsed ordering, and persists through system structure. "Beyond" should mean "unintended and structurally persistent," because independence from human values was not established.

### Judge’s revised proposition

No, technology is not value-neutral, because some technologies, such as an engagement-maximizing recommender, have a built-in standard that ranks goods that matter to persons (accuracy, sleep, autonomy) below engagement, an ordering that no designer or user endorsed and that persists through the system's structure, though this shows only that such artifacts embody unintended, structurally persistent values and not that they hold values independent of human ones.
