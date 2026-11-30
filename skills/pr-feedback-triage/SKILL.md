---
name: pr-feedback-triage
description: >-
  Decide whether a received review comment should be fixed, challenged, or
  clarified, and draft the reply. Use when the user asks "o reviewer tem razão?"
  or what to do with review feedback. Do not post or resolve the thread.
---

# PR feedback triage

Start from a review comment the user received. For each point, decide whether
it proceeds and draft a reply when one would help. Answer in the language of
the user or of the destination thread. When the thread does not show a
language, use the language of the user's request.

Use `comment-writing` for tone, accuracy, and the boundary between a draft and
a published comment. When the analysis is already done and the user wants that
finding explained on an issue or pull request, use
`engineering-comment-scenarios`. Applying a change and updating the author's
own pull request belongs to `git-delivery`, and only after the user asks for
that delivery.

## For each point

Split a comment that raises several points. Treat a person and a bot by the
same standard.

1. State the concrete claim. Separate a possible defect, a style preference,
   and a question about the expected behavior. One comment can contain more
   than one of these.
2. Check the claim against the context that is actually available: the code,
   the contract, a test, or a documented convention. A confident tone is not
   evidence. Cite the evidence that supports the recommendation.
3. Recommend one outcome:
   - **Fix**, when the claim matches that context.
   - **Propose an alternative**, when the problem is real and the suggested
     change is a poor fit.
   - **Disagree with evidence**, when the available context contradicts the
     claim.
   - **Ask for clarification**, when the claim or the expected behavior is
     still ambiguous.
4. When the available context cannot decide the point, say that it is
   unchecked. Name the smallest excerpt or fact that would decide it, such as
   one function, one contract clause, or one test. Leave the recommendation
   open until that material is in hand.

## Reply

Keep the decision, written for the user, separate from the reply they can
paste. Offer a reply when it would move the point forward. Write it in the
thread's language.

Match the reply to what is true:

- The user has accepted a change that is not done yet. Say that it will be
  adjusted. Example: "I will rename `cartTotal` to `quoteTotal`."
- The change exists and a check passed. Say that it was fixed and verified,
  and name the check. Example: "Renamed `cartTotal` to `quoteTotal`. The quote
  total test passed."
- The point is a disagreement or an alternative. Give the evidence in one or
  two sentences.
- The point needs a fact. Ask for that fact.

Reserve "fixed and verified" for a change that exists and a check that passed.
The user's agreement supports "I will adjust".

Publishing the reply or resolving the thread requires an explicit request.
Deciding, drafting, or being asked for a reply leaves the text as a draft. A
draft does not authorize a code change.

## Example

A reviewer writes this on a fictional bookstore inventory service:

> Empty carts return 404. Product search returns 200 with an empty list when
> nothing matches. Please return 200 and an empty `lines` array for an empty
> cart so clients treat every empty collection the same way.

Read alone, the comment looks right. An empty collection is often a successful
response, and two empty results with different statuses look inconsistent.

The quote contract says otherwise:

> `GET /quotes/{cart_id}` returns a price for a cart that already has at least
> one line. When the cart exists and has no lines, respond 404 with
> `quote_not_applicable`. A quote is not defined for an empty cart. The client
> should send the shopper back to the cart.
>
> `GET /search` returns 200 with `items: []` when no product matches. An empty
> search result is a successful search.

The evidence that changes the decision is the quote clause for
`quote_not_applicable`. The reviewer describes the current 404 and asks for 200
so an empty cart matches an empty search. Search documents an empty result as
success. The quote contract documents an empty cart as `quote_not_applicable`,
because a quote is a price for a cart that already has a line. Asking both
operations to share one status is a preference. The requested 200 would drop
the documented `quote_not_applicable` response.

Decision for the user: disagree with evidence. Leave the status as specified.

Reply to paste:

> An empty cart stays 404 `quote_not_applicable`. The quote contract defines a
> quote as a price for a cart that already has a line, and tells the client to
> return the shopper to the cart. Search is a different operation: an empty
> result there is 200 with `items: []`. I am leaving the quote status as
> specified.

The reply does not say the status was changed or verified. Nothing is posted.
The sample is in English. Write the decision and the reply in the destination
language.

## Before handing it over

- Every point has a claim, a kind, and either evidence or an explicit gap.
- A gap names the smallest missing piece and reads as unchecked.
- The reply matches the recommendation. "I will adjust" and "fixed and
  verified" stay distinct.
- A person and a bot were held to the same evidence.
- The reply is still a draft unless the user explicitly asked to publish it
  or to resolve the thread.
