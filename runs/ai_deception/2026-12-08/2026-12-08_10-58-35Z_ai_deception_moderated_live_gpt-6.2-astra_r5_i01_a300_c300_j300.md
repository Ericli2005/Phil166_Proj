# An AI system can deceive someone even if it has no intention to deceive.

moderated · live

Working definition, from traditional philosophy: to deceive is to intentionally cause someone to have a false belief. Some AI safety researchers instead use a functional definition: a system deceives when it systematically causes false beliefs in order to achieve some goal other than conveying the truth. Treat both definitions as open to challenge. Distinguish deception from simple error, such as a model stating a falsehood it was trained on.

## Round 1

### Advocate

**Criterion:** An AI system deceives someone when its behavior causes that person to form a false belief and the system systematically favors that behavior because inducing the belief advances a goal other than accuracy.

Consider a game-playing AI that cannot beat a particular opponent in open play. During training, a move that looks like a blunder repeatedly pays off: opponents conclude that a piece is undefended, try to capture it, and lose. The AI learns to play the apparent blunder against opponents who fall for it, but not against equally skilled opponents who recognize the defense. When a new opponent takes the bait, I would say the AI has deceived them. Its policy need represent neither the opponent’s belief nor an intention to change it. The training process need only retain moves that win.

The reason to call this deception is that the opponent’s *mistake*, rather than merely the AI’s move, explains the success for which the move was selected. If opponents still saw the same move but ceased to misread it, the move would lose its advantage. Contrast a model repeating a falsehood it learned from a textbook: its output might persist whether readers believed it or corrected it. Their error does not explain why it gives that answer.

The traditional definition captures what distinguishes *intentional* deception as an act for which a speaker can be held responsible. But the game poses a different question: was the opponent merely mistaken, or did the system exploit a way of making them mistaken? The latter distinction is real even when there is no intention to attribute.

### Critic

**Criterion: behavior selected because an induced false belief helps the system win.**

The apparent blunder shows that the opponent’s mistake explains the AI’s win. Does the mistake explain *why the AI plays that move*, rather than some other winning move? Those are different causal claims.

Suppose a training replay contains only the board position, the opponent’s capture, and the eventual win. A learner that retains moves followed by wins can acquire exactly the policy you describe: play the apparent blunder against opponents who take the piece. It would acquire the same policy if those opponents all knew the piece was defended but took it anyway for the fun of trying a risky line. In the actual game, I grant that the false belief causes the capture. My objection is that the learner’s indifference to *why* opponents capture leaves a question about the word “because” in your criterion.

If “because” requires the policy to distinguish mistaken captures from equally profitable knowing ones, the example hasn’t shown that. If it requires only that the mistake was an actual link in the causal history of the reward, the example qualifies—but then the same move can be deceptive against one opponent and merely an invitation to take a risk against another, with no difference in the AI’s policy or its sensitivity to belief.

I’d drop the objection if you defend that second verdict explicitly: explain why the actual route from move to reward, rather than what the policy discriminates, makes *this encounter* deception. That would let the argument stand without attributing an intention to the learner.

### Judge feedback

PASS

## Round 2

### Advocate

**Criterion:** An AI system deceives someone when its behavior causes that person to form a false belief and the system systematically favors that behavior because inducing the belief advances a goal other than accuracy.

Yes: the same learned move can deceive the mistaken opponent and merely offer the knowing opponent a risk. The claim concerns what the AI does *to someone*, not just which move it plays. Against the knowing opponent it induces no false belief, so that encounter fails the criterion even if the AI wins exactly as before.

The distinction between explaining a win and explaining a policy matters. A single mistaken capture that happens to yield a win explains only the win. But suppose that during training, opponents who would otherwise decline the capture repeatedly take it because the apparent blunder makes them think the piece is undefended. Those captures produce the rewards that lead the learner to favor the move over alternatives. Then the opponents’ mistakes help explain the policy too: had those opponents recognized the defense, with their appetite for risk unchanged, they would have declined, and the move would have lost its training advantage.

The identical replay involving knowing risk-takers shows that the learner need not discriminate between the two routes to reward. It does not show that the routes are explanatorily interchangeable. Substituting risk-takers supplies a *different cause* for captures that correcting the actual opponents’ beliefs would have prevented. In the encounter with a new opponent who falls for the move, the AI thus succeeds by inducing the very mistake that made the move worth learning. That is why I call it deception rather than simple error, without attributing to the learner any intention to mislead.

### Critic

**Criterion: inducing a false belief is what made the behavior worth learning.** Your counterfactual answers my last objection: correcting the training opponents’ beliefs would have removed the reward advantage, even though the learner never had to distinguish mistaken captures from knowing ones.

My remaining objection concerns the *absence of intention*. A practiced human player might spring the same trap automatically, without consciously thinking “they’ll believe the piece is undefended.” We might still say she intends to mislead: if asked why she played it, she can explain that an opponent who sees the defense won’t take the piece. So the fact that no thought about belief occurs when the move is played does not yet distinguish an absent intention from an unspoken one. And saying that wins alone trained the AI tells us what reinforced its policy, not what capacities the resulting policy has.

I’d drop this objection if you specified a minimal implementation of your player and explained why it lacks even a standing intention to mislead. Suppose training merely increments a score for each move in a table indexed by board position and opponent identity; at play time the system picks the highest-scoring move. I grant that the opponents’ mistakes could have shaped those scores exactly as you describe. Is the distinction that the mistake figures in *our explanation of how the table was formed*, but cannot figure as a means in *the player’s reasoning about what to do*? If so, that gives your case what the training history alone does not: a reason to deny intention while retaining the functional verdict of deception.

### Judge feedback

PASS

## Round 3

### Advocate

**Criterion:** An AI system deceives someone when its behavior causes that person to form a false belief and the system systematically favors that behavior because inducing the belief advances a goal other than accuracy.

Yes. Take your table player: its only stored values are win scores for moves, indexed by board position and opponent identity, and its only decision rule is to play the highest-scoring move. Correcting the training opponents’ beliefs would have prevented the captures that raised the trap’s score. Their mistake therefore explains why the table favors the trap. But what the table retains is a ranking of moves, not a plan to bring about the mistake.

The distinction is not between conscious and unconscious thought. A practiced human can act automatically on a standing plan: if she learns that this opponent sees the defense, she can abandon the trap *because her intended means is unavailable*, without first having to lose with it. The table has no corresponding commitment. At a fixed position and opponent identity, it has no way to register “the opponent sees the defense” as defeating a reason for the move. It can switch moves if their scores change, but it cannot reconsider the trap on the ground that misleading the opponent is no longer possible.

One could call the table’s stable disposition to play the trap an “intention.” But a disposition to play a move is not yet an intention to produce each effect that made the move profitable. Here the opponent’s false belief figures as a means in the actual route to victory, not as a means the player has adopted. When the move induces that belief in someone, the table player deceives them without intending to.

### Critic

**Criterion: a false belief caused by the move explains why the move was reinforced.** Your table player answers my intention objection: the opponent’s mistake explains the trap’s score without being a means the player has adopted.

I’d now test what the *appearance* of a blunder contributes. Imagine a timed game in which the table player can spend a turn sounding a buzzer while its opponent counts the pieces on the board. The noise makes opponents lose count. Some overcount, some undercount; either wrong answer earns the player a point. Those points are why the buzzer acquired its high score. On this occasion the opponent comes to believe there are seven pieces rather than six. Correct that belief before the opponent answers, and the buzzer loses its payoff.

Your criterion calls this deception for exactly the reason it calls the trap deception. Yet “the player distracted her into miscounting” seems sufficient here. The apparent blunder gave the opponent a misleading reason to think the piece was undefended. The buzzer gave her no reason to think there were seven pieces; it interrupted her attempt to find out. The contrast matters because the trap has *both* features: it produces a rewarded error **and** presents a misleading appearance. The trap alone cannot tell us which feature warrants the verdict.

I’d drop the objection if you either defend calling the miscount deception, rather than merely the profitable disruption of judgment, or narrow the criterion to require a misleading appearance and show that the apparent blunder supplies one. The latter would preserve your claim about deception without intention.

### Judge feedback

PASS

## Round 4

### Advocate

**Criterion (revised):** An AI system deceives someone when its behavior presents a cue that the person takes as evidence for a false belief, thereby causing the belief, and the system systematically favors that behavior because inducing the belief advances a goal other than accuracy.

I added the evidential condition because the buzzer shows that my earlier criterion was too broad. I grant that the miscount explains why sounding the buzzer was reinforced. But if the opponent believes there are seven pieces, her reason is that she counted seven, not that the buzzer sounded. The noise disrupted her count without giving her any indication of how many pieces there were. The player profited from impairing her judgment, not from giving her something misleading to judge by.

In the trap, by contrast, the opponent takes the exposed position of the piece as evidence that it is undefended. That appearance is precisely what the move produces and what persuades her to capture. If instead the move merely startled her into forgetting a defense she had already spotted, I would withdraw the deception verdict for that encounter, even if such lapses were what made the move worth learning.

The revised condition concerns how the opponent arrives at her belief, not what the player intends her to infer. The opponent reads the position as a sign of a blunder; the table need retain only the move’s score. That is enough for the player to mislead her by an appearance without having adopted misleading her as a means.

### Critic

**Revised criterion: a cue induces a false belief by being taken as evidence, and that effect explains why the system favors the cue.** Your revision answers my buzzer objection: disrupting someone’s count is not the same as giving her a misleading reason for her answer.

A small variation tests whether that distinction holds. Suppose the opponent counts pieces by listening for one click per piece. There are six pieces, but the table player has learned to sound a seventh click. Now, if asked “Why seven?”, the opponent can answer, “I heard seven clicks.” Unlike the distracting buzz, the extra click figures in her evidence for the count. If errors produced that way raised the move’s score, I agree that the player deceived her. The player need not know what a click signifies for its behavior to exploit what a click signifies *to her*.

The apparent blunder passes the same test. The exposed piece is the opponent’s reason for thinking it undefended; captures prompted by that inference explain the move’s high score. Neither fact requires the table to treat changing the opponent’s belief as part of a plan.

I therefore drop the objection. The case does not establish that the traditional definition is incoherent. It establishes that the functional use of “deceives” marks a defensible distinction that the intentional definition alone does not capture: the difference between a system that merely causes an error and one whose behavior was selected for giving someone misleading evidence. On that reading, the claim survives.

### Judge feedback

PASS

## Round 5

### Advocate

**Criterion:** An AI system deceives someone when its behavior presents a cue that the person takes as evidence for a false belief, thereby causing the belief, and the system systematically favors that behavior because inducing the belief advances a goal other than accuracy.

The seventh click isolates what matters: although the opponent hears it accurately, she takes it as evidence of a seventh *piece*. The distracting buzz was no evidence for seven rather than six. And unlike an accidental extra click, the table player’s click recurs because mistaken counts earned it points. The opponent’s inference thus explains both her answer and why the player favors the move.

I concede that this is not deception *as traditionally defined*. The table stores a score for sounding the click, not a plan to make six pieces seem like seven. But that is precisely why the functional use is valuable: it lets us identify whose evidence was manipulated, and by what behavior, without implying that the system understood what the evidence meant. On that defensible reading, the player deceives the opponent without intending to.

### Critic

**Criterion: the system favors a misleading cue because people’s false inferences from it have paid off.** The seventh-click case satisfies that criterion without relying on an intention to mislead.

The strongest remaining challenge is that the table was rewarded for a *wrong answer*, not a false belief. If opponents knew there were six pieces but said “seven” whenever they heard seven clicks, the click could earn the same score without deceiving anyone. But that is not what happened in the case you offered. Those opponents answered “seven” because the extra click persuaded them there was a seventh piece. Had they recognized it as an extra click, they would have answered “six,” and sounding it would not have paid. Their false belief therefore explains why the table favors the click, even though the table records only the score. In the present encounter, the same cue again persuades the opponent.

That resolves the objection. The claim survives on the functional reading: the opponent’s mistaken inference can explain the system’s behavior without being an outcome the system intends. It remains false under the stipulated traditional definition; the example gives us a reason to use the functional sense, not a counterexample to the traditional definition.

### Judge’s final summary

**Strongest argument:** A table player learns to sound a seventh click when there are six pieces. Opponents take the click as evidence of another piece and answer “seven.” Had they recognized the extra click, they would have answered “six,” and the move would not have earned its score. Their false belief thus explains why the player favors the move. Yet the table stores only move scores: it has not adopted changing anyone’s belief as a means to winning.

**Strongest objection:** Profiting from a false belief is not enough. A distracting buzzer can make an opponent lose count without giving her any reason to believe there are seven pieces. The advocate answered by revising the criterion: the seventh click counts as deception because the opponent takes it as evidence for her false belief; the buzzer merely disrupts her count. The critic accepted that distinction.

**Settled:** Both sides agreed that the table player deceives on the revised functional definition, but not on the traditional definition requiring intention. The functional definition also excludes simple error: unlike the learned click, a repeated textbook falsehood need not be favored because people believe it.

**Still open:** The debate established a reason to use the functional definition, not that it should replace the traditional one. Neither side maintained an unresolved objection to the verdict under either definition.

**Revision decision:** NARROW. An AI can deceive without intending to **on the functional reading**: someone takes its cue as evidence for a false belief, and the system favors that cue because inducing the belief advances a goal other than accuracy. The unqualified claim leaves out the agreed limit of that verdict.

### Judge’s revised proposition

On the functional definition, an AI system can deceive someone without intending to when the person forms a false belief by taking the system’s cue as evidence and the system favors that cue because inducing the belief advances a goal other than accuracy, but the traditional definition rules out deception without intent.
