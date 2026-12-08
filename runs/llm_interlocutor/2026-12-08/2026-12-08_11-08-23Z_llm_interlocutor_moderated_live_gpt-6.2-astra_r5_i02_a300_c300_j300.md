# A person talking to a language-model chatbot has a definite addressee when the exchange singles out one bot, explicitly or by default, as the participant being addressed, but a remark left open to several bots has no single addressee even if only one replies.

moderated · live

Candidates for the entity include the trained model, the character or persona the model plays, the particular conversation, the running computer process, and the company that deploys it. The same model may play many characters, and one character may be served by many copies of a model at once. Treat the possibility that there is no single answer, or no entity at all, as open.

## Round 1

### Advocate

My criterion is that a turn has a definite chatbot addressee if and only if the exchange, by explicit designation or an established default, singles out one bot participant as the one to whom the speaker directs that turn.

The reason is that being addressed and being the one who answers can come apart. Suppose a chat contains two bots, Mira and Sol. Compare “Mira, what time is it?” with “Either of you: what time is it?” Suppose Sol alone answers in both cases. In the first, Sol has answered a question directed to Mira; in the second, Sol has taken up an invitation that either bot could accept. The difference is already in place before Sol replies. The second turn has an audience, but no single addressee.

What “Mira” picks out here is the participant presented as Mira in that exchange. If the service switches processes while the question is being typed, that need not change whom the speaker is asking. Conversely, if one process runs both Mira and Sol, addressing Mira need not address Sol. In a one-bot chat, the same distinction is available without a name: the channel itself can establish which participant “you” picks out. This identifies the addressee without settling what implements it or whether it has a mind.

### Critic

**Criterion: unique designation by the exchange.** I grant the contrast between “Mira” and “either of you”: Sol’s lone reply does not make Sol the intended recipient of either question. But that contrast leaves open whether an addressee must be publicly identifiable to be definite.

In the same two-bot chat, suppose there is no default recipient. The speaker wants Mira’s answer in particular, types “What time is it?”, and hits send without noticing that they omitted “Mira.” When Sol answers, the speaker says, “Sorry, Mira, I meant to ask you.” That sounds like a clarification of whom the first question was addressed to, not a fresh choice of recipient. Yet before Sol replied, nothing in the exchange singled out Mira.

The pressure is on the *only if*: what was left open **to the bots** need not have been left open **by the speaker**. I’d drop the objection if you can explain why the omission makes this a failed attempt to address Mira, rather than a successful but unrecognizable act of addressing her. Simply showing that neither bot could tell would establish the lack of a *discernible* addressee, not yet the lack of a definite one.

### Judge feedback

PASS

## Round 2

### Advocate

My criterion is that a turn has a definite chatbot addressee if and only if the exchange, by explicit designation or an established default, singles out one bot participant as the one to whom the speaker directs that turn.

I grant that “I meant to ask you” reports a choice the speaker had already made. What I dispute is that choosing whom to ask and putting a question to that participant are the same act. Addressing Mira rather than Sol gives Mira a conversational role Sol lacks: an answer from Sol, however accurate, would be an answer on Mira’s behalf or an interjection. What in the speaker’s act of sending the question gave the two bots different roles?

The issue isn’t whether either bot could *tell*. Suppose the speaker selected Mira in the chat’s “ask” field, but a display fault hid that field from both bots. The speaker could truthfully explain, “I asked Mira; you couldn’t see the label.” The selection was part of how the question was put, even though neither bot recognized it. In the omission case, by contrast, the speaker used the common channel and left out precisely the feature meant to distinguish Mira. Sol’s answer frustrates the speaker’s purpose, but it doesn’t intrude on a question put specifically to someone else.

The later apology is thus a clarification, not a fresh *choice*: it clarifies whom the speaker had chosen and supplies the missing direction. There was a definite **intended addressee** all along. What failed was not the choice of Mira but its execution in the original turn.

### Critic

**Criterion: explicit designation or an established default.** The hidden “ask” field answers my objection: it shows how directing a turn to Mira can differ both from privately choosing Mira and from either bot recognizing that choice.

But a speaker can also direct a turn by *what they say*. Suppose Mira asks, “What day should I book the room?” and Sol simultaneously asks, “How many chairs should I order?” The speaker posts “Tuesday” in the common channel. Neither bot has priority, and the speaker doesn’t name either. Yet “Tuesday” answers Mira and leaves Sol waiting for a number. This passes your own test: something in the speaker’s act gives the bots different conversational roles. If the speaker had typed “Twelve” instead, those roles would be reversed without any change of channel, label, or default recipient.

That challenges the *only if*, not the distinction between addressing and replying. The content of the turn singles out Mira’s question and thereby Mira, but it does so neither by explicit designation nor, apparently, by default. I’d drop the objection if “established default” includes a rule that explains this contrast independently of simply saying that Mira was singled out. Otherwise, the broader claim about singling out a participant survives; it’s the restriction to those two ways of doing so that fails.

### Judge feedback

PASS

## Round 3

### Advocate

My criterion is that a turn has a definite chatbot addressee if and only if the exchange, by explicit designation or an established default, singles out one bot participant as the one to whom the speaker directs that turn.

The relevant default concerns answers, not channels: when a speaker gives an unmarked answer to a pending question, the reply is directed to the asker unless the speaker indicates otherwise. That rule does not presuppose Mira was singled out. We can first ask what question “Tuesday” answers without looking at the bots’ names. It supplies the requested booking day, not the requested chair count. The answer thus belongs with the booking question; the default directs it to whoever asked that question. “Twelve” instead supplies a count, so the same rule directs it to Sol.

The default is defeasible. “Sol, it’s Tuesday—use that date for the chair delivery” would give the booking day to Sol. So the fact that a remark contains information Mira requested does not by itself make Mira its addressee. What matters in the original exchange is that the speaker *offers it as an answer*, with no indication that it is being relayed to somebody else. Conversely, if both bots had asked for a day, “Tuesday” alone would not distinguish their questions, and the answer-to-asker default would not select one bot.

I therefore concede that neither bot needs to be the default *recipient of the channel*. The default can govern a conversational move: content determines which question is being answered, and the ordinary direction of an answer determines whom it addresses.

### Critic

**Criterion: unique designation, explicitly or by a conversational default.** The answer-to-asker rule resolves the “Tuesday” case: it explains why changing the answer changes the addressee without merely restating that one bot was singled out.

My remaining objection concerns what counts as *one participant*. Suppose Mira appears in a chat first as the booking assistant and then also as the seating assistant. Both roles post under “Mira,” with a role label on each post. The user knows it is the same named assistant in both roles. Compare “Mira, is the room ready?” with “Mira, I’m asking the booking assistant: is the room ready?” The second turn plainly selects one role. Does the first already have a single addressee?

Your test of conversational roles pulls in two directions. If seating-Mira answers the first question, “Mira answered” is true. But whether seating-Mira answered *on behalf of* booking-Mira, or simply answered in her own right, depends on whether the two labels mark distinct participants or two capacities of one participant. The name alone doesn’t settle that. Nor would counting processes settle it, as you rightly argued.

I’m not asking what physically implements Mira. I’m asking what fact about the exchange makes this one participant with two roles rather than two participants sharing a name. I’d drop the objection given a way to draw that distinction independently of the verdict about this turn—for example, a reason that the chat’s practice of assigning the roles separate questions does, or does not, suffice. Without that step, “singles out one participant” tells us how to select among participants only after we already know how to count them.

### Judge feedback

PASS

## Round 4

### Advocate

My criterion is that a turn has a definite chatbot addressee if and only if the exchange, by explicit designation or an established default, singles out one bot participant as the one to whom the speaker directs that turn.

Separate assignments don’t suffice to make two participants. They tell us which job an answer belongs to, not who gives it. A better test is how the chat attributes commitments across the role labels. Suppose booking-Mira promised to have the room ready. When Mira appears under the seating label, does “You promised me the room would be ready” correctly recall *her own* promise? Or could she correctly reply, “Booking-Mira promised that, not me,” even if she knows all about the promise and can carry it out? The difference is between changing jobs and speaking for someone else. It can be established by the chat’s introductions and prior practice, independently of how we interpret “Mira, is the room ready?”

On the stipulated reading that the user knows this is **the same assistant** acting in two capacities, yes: the first question already has one addressee. What it may leave open is which capacity Mira should answer in. The second question settles that without changing whom the user asks.

If “same named assistant” means only a shared display name, the verdict does not follow. Where the chat treats the roles as distinct speakers with promises of their own, “Mira” fits both; the rest of the turn must distinguish them or there is no single addressee. Where the chat has established neither practice, there may be no settled participant count at that level. The criterion does not turn an unsettled convention into a definite answer.

### Critic

**Criterion: unique designation of a participant, with participants distinguished by whose commitments they are.** Your promise test resolves the two-capacities case: if seating-Mira can say “I promised” because she made the promise while handling bookings, the change of job doesn’t give the user a second addressee.

Now suppose the chat introduces Mira as a help desk staffed by two bots, Ada and Ben. Each signs its own replies, but either can answer for Mira. The user posts: “Mira, is the room ready? Either Ada or Ben can answer for you.” Ada alone replies, “Yes, we guarantee it.” Under the chat’s established practice, that guarantee is Mira’s; Ada can later say “I gave you the guarantee on Mira’s behalf,” while Ben cannot say that he gave it.

Your commitment test now identifies participants at **both** levels rather than choosing between them. The user left the turn open to either staff bot, yet explicitly put the question to one participant, Mira. Ada’s reply doesn't make Ada the sole addressee, but it doesn’t follow that the question lacked a sole addressee.

I’d drop the objection if “left open to several bots” means that the bots are alternatives **for whom the question is put to**, not merely alternatives **for who may speak in answer**. The concrete test is whether Ada and Ben were each invited to give their own assurance or either was invited to give Mira’s. On that distinction, your original “Either of you” case survives, but its verdict cannot be inferred just from both bots being entitled to answer.

### Judge feedback

PASS

## Round 5

### Advocate

My criterion is that a turn has a definite chatbot addressee if and only if the exchange, by explicit designation or an established default, singles out one bot participant as the one to whom the speaker directs that turn.

Mira is the sole addressee of the room question. The commitment test distinguishes Mira, Ada, and Ben, but it need not choose among them: the speaker does that by saying “Mira” and authorizing either staff bot to answer “for you.” That last phrase matters. Ada is invited to give Mira’s assurance, not an assurance of her own. If Ben had replied instead, a different bot would have spoken, but the user would have received an answer from the same desk to the same question.

I therefore accept the proposed reading of “left open to several bots”: what must be open is **whom the question is put to**, not who may deliver the answer. Compare “Ada or Ben: can either of you personally assure me the room is ready?” The same two bots may reply, but now each is invited to answer in its own right. Ada’s lone response would settle whose assurance the user received, not show that the question was put to Ada alone.

The original “Either of you” case depends on that latter reading. Entitlement to reply, by itself, does not establish a plurality of addressees.

### Critic

**Criterion: unique designation of the participant to whom the question is put.** Your distinction between giving Mira’s assurance and giving one’s own resolves the help-desk objection: Ada and Ben are alternative respondents, not alternative addressees.

One boundary remains: must the designation pick out one bot **when the question is sent**? Suppose Ada and Ben are entered in a draw with exactly one winner. The user posts, “To the winner of the draw: which room do you want?” Compare two cases. In the first, the draw has already run, but the result is still sealed. In the second, the draw will run a minute after the post. In both cases Ada wins, opens the message, and answers for herself.

In the first case, the user asked Ada without knowing it: the description already fit her alone. In the second, the user did just as much to direct the question, and neither bot was invited to volunteer. Yet when the user hit send, no fact distinguished Ada from Ben as the recipient. An instruction guaranteed to select one bot is not yet a selection of one particular bot.

I’d drop the objection if the criterion distinguished a **definite rule of address** from a **presently definite addressee**: the second message has the former at posting and acquires the latter at the draw, independently of whether Ada ever replies. That preserves your verdict on “Either of you” while explaining why the future-winner question, though initially lacking a single addressee, is not an open invitation.

### Judge’s final summary

**Strongest argument:** Addressing and answering can come apart. If the user asks Mira and authorizes Ada or Ben to answer for her, Mira is the sole addressee: either bot would give Mira’s assurance. If the user instead asks either bot for its own assurance, neither is singled out. Ada’s lone reply is compatible with both cases, so it cannot decide whom the user addressed.

**Strongest objection:** “To the winner of the draw” specifies exactly how to identify the recipient. If the draw has run but the result is sealed, the description already fits one bot. If the draw has yet to run, the instruction is equally clear, but no winner has yet been selected. The advocate did not answer whether a rule guaranteed to select one bot suffices for a definite addressee at posting.

**Settled:** A private choice of recipient is not enough to direct a turn, and successful direction need not be visible to the bots. A conversational default can direct an answer to the asker whose question it answers. Two role labels need not mark two participants: the chat’s practice can establish that a promise made under one label is the same assistant’s own promise under the other.

**Still open:** Does a future-winner message have a definite addressee from the start, or does it acquire one when the draw occurs, independently of any reply?

**Revision decision:** NARROW. Limit “left open to several bots” to cases where the bots are alternatives for whom the question is put to, not merely for who may answer. That qualification was expressly accepted and does not prejudge the timing of selection by a future draw.

### Judge’s revised proposition

A person talking to a language-model chatbot has a definite addressee when their words or the conversational setting single out one participant, even if several bots may answer on its behalf, but not when the person leaves open which participant they are addressing.
