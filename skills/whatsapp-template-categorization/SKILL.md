---
name: whatsapp-template-categorization
description: >-
  Draft and audit Meta WhatsApp Business message templates. Use for Utility,
  Marketing or Authentication classification, birthday or appointment
  messages, approval examples, variable checks, and Meta recategorization.
---

# WhatsApp template categorization

Consult Meta's [template categorization guidelines](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization#template-category-guidelines)
and the [WhatsApp Business Messaging Policy](https://whatsappbusiness.com/policy/).
Classify by the trigger, the recipient's context, and the full message the
recipient will see. Keep the recommended category separate from Meta's current
category and approval status.

## Classify the actual message

Identify who receives it, why it is sent, and what event triggers it. Inspect
the header, body, footer, buttons, and representative rendered variants in
each intended language. For an existing integration, trace the event and
variable values to the code that selects and renders the template. Label
missing evidence rather than assuming the submission sample matches production.

| Category | Decision rule | Example |
| --- | --- | --- |
| `UTILITY` | Non-promotional and specific to or requested by the recipient, or essential under Meta's criteria. | A reminder for an actual appointment, with its date and time and a way to reschedule. |
| `MARKETING` | Promotion, sales, relationship-building, mixed utility and promotional content, or unclear content. | A standalone birthday greeting, even without a coupon; an order update that includes a discount for the next purchase. |
| `AUTHENTICATION` | A one-time passcode for identity verification, in Meta's prescribed format: no URL, media or emoji, parameters up to 15 characters, and an OTP button (copy-code or one-tap). | A code requested during sign-in. |

When the business has two different purposes, draft separate templates and
give each its own trigger. Keep a transactional reminder focused on the
recipient's real appointment, order, or account event. Give a birthday
campaign a dedicated Marketing template and verify the audience's opt-in and
opt-out state before sending.

## Validate the draft and its use

1. Give each placeholder a fixed meaning and source. For example, an
   appointment time comes from the appointment record and is formatted for
   the template's locale. Keep the purpose visible in the fixed text.
2. Use realistic fictional values for submission examples. Render the same
   template through the application's normal path with representative test
   data. Verify that each trigger, variable binding, locale, and button
   preserves the purpose shown in the submission. Test missing or invalid
   values and confirm they prevent dispatch of an incorrect message.
3. For authentication, confirm there is no URL, media or emoji, every parameter
   has at most 15 characters, and the OTP button is present. If any check
   fails, rewrite the template instead of submitting it as authentication.
4. If a sender reuses an approved template for a different purpose, flag that
   mapping as ineligible for dispatch. Separate the triggers and template IDs,
   add a check at send time, and exercise both the accepted and rejected
   mappings locally. Use synthetic data without sending live messages.
5. Before a real rollout, verify the exact template and language are approved
   for the intended category and check current opt-in requirements and opt-outs.
   If Meta reclassifies it, verify the latest category and review routing and
   cost against it before resuming the affected flow. If the classification
   appears incorrect, use Meta's official review process with the actual
   trigger and faithful rendered examples.

## Deliver the result

For a draft, provide the proposed category, actual trigger, language, template
copy, and the meaning and synthetic example for each variable. For an audit,
name the affected template and sending flow, state the expected category and
observed category/status (or mark them unverified), and give the smallest
correction and the local check that proves it. Drafting or auditing a template
does not submit it or authorize sending it.
