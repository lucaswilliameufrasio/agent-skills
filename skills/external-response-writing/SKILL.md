---
name: external-response-writing
description: >-
  Turn notes or a draft into a ready reply to a partner, vendor, client, or
  external evaluator. Use when contesting a conclusion, refusing a
  recommendation ("recusar uma recomendação"), or asking for evidence.
---

# External response writing

Use this when the user must answer a partner, a vendor, a client, or an
external evaluator. Accept loose notes or a draft. Deliver a response that is
ready to send, and send it only when the user explicitly asks.

Use `comment-writing` for audience, accuracy, and the boundary between a draft
and a sent message. The rules below are the extra constraints for an outside
reader. When the analysis is already done and belongs on an issue or pull
request, use `engineering-comment-scenarios`. When the question is whether a
review comment holds, use `pr-feedback-triage`.

Write in the language of the user or of the destination conversation.

## Position

Separate four things before rewriting:

- **Accepted facts.** What the user treats as established. Keep an awkward fact
  they accept. Leave a guess as a guess.
- **Disagreement.** The conclusion or recommendation they reject. A polite
  sentence keeps that refusal. It does not become agreement or a concession.
- **Authorized offer.** Only what the user said they can offer. Add no remedy,
  apology, admission of fault, deadline, or other commitment.
- **Leave out.** Accusations, guesses about the other party's intent, and
  internal detail the recipient does not need in order to act. Internal detail
  includes unreleased plans, other customers, blame inside the team, and
  operational specifics that do not change the answer.

When the disagreement depends on evidence, ask for one thing the recipient can
produce: a trace, a file identifier, a clause, a measurement, or a revised
statement. Say what that evidence would change. "Share more context" is too
vague to send.

When the notes and the draft disagree, follow the notes for what is
authorized. When the position itself is ambiguous, ask one question and wait.
Do not soften a refusal to make the message sound cooperative.

## Shape

The sendable text has three short moves:

1. The accepted fact, or the point being answered.
2. The refusal, correction, or alternative, with the reason.
3. The evidence that would justify another look, or the single authorized next
   step.

Hand the user two separate parts. The position check lists accepted facts, the
disagreement, the authorized offer, and what was removed. It stays with the
user. The sendable response stands alone: it carries the answer, and it leaves
out the check's labels and the removed material.

## Example

Notes from the user:

- The integration note, revision 4, section "Transient errors", tells clients
  to retry HTTP 503 up to three times with backoff. Our client does that.
- No trace shows those retries making a timeout worse.
- Refuse the recommendation to disable retries.
- Look again only if they send one sandbox trace in which a retry repeats a
  non-transient error, or a revised note that withdraws the 503 rule. Looking
  again is not an agreement to disable retries.
- Do not apologize, admit fault, set a date, or offer a different client change.

Defensive draft:

> We reject your recommendation to disable retries. You clearly did not read
> the integration note, and your team is again blaming our client for timeouts
> that start in your sandbox. Fix the sandbox by Friday. We are not accepting
> fault, and we will not change anything.

Position check for the user:

- Accepted fact: revision 4 still says clients retry HTTP 503 up to three
  times with backoff, and the client does that. There is no trace that those
  retries make a timeout worse.
- Disagreement: retries stay. The recommendation to disable them is refused.
- Authorized offer: another look if they send the trace or the revised note.
  That look is not a promise to disable retries.
- Removed: the claim that they did not read, the claim that they are blaming
  the client, the Friday deadline, and the word "fault".

Sendable response:

> We are keeping retries for HTTP 503. Revision 4 of the integration note says
> clients should retry those responses up to three times with backoff, and that
> is what the client does.
>
> We are not disabling retries. A timeout that starts before any response is a
> different case, and we do not have a trace that shows these retries make that
> timeout worse.
>
> We will look again if you send one sandbox trace in which a retry repeats a
> non-transient error, or a revised note that withdraws the 503 rule. Either
> item is the evidence that would justify reconsidering the recommendation.

The refusal stands. The reason is the published rule. The last paragraph names
the evidence that would justify another look, and it does not promise to adopt
the recommendation. Nothing is sent. The sample is in English. Write the
position check and the response in the destination language.

## Before handing it over

- The sendable text still carries the user's facts, disagreement, and offer.
- Politeness has left the refusal intact.
- No guilt, concession, deadline, or commitment was added.
- A request for evidence names something the recipient can attach or cite.
- Accusations, intent, and unnecessary internal detail are out of the sendable
  text.
- The message is still a draft unless the user explicitly asked to send it.
