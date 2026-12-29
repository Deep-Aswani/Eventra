# Stripe Test Mode Setup

## Purpose and payment boundary

Eventra uses Stripe Checkout for paid bookings. The current project workflow is for test transactions only. Test mode lets the team exercise checkout, webhook delivery, booking state, and ticket issuance without charging a real payment method. Do not describe a test payment as revenue, and do not switch to live keys as an informal deployment fix.

Eventra creates the checkout session on the server. Stripe collects payment details on its hosted page. Eventra trusts signed webhook events to confirm the result. A browser return to the Eventra success page is not proof that payment succeeded and does not by itself issue tickets.

## Required configuration

Keep secret values in a local untracked environment file during development or in the hosting provider’s secret environment settings for a deployed service. Do not commit actual keys, paste them into screenshots, or add them to documentation. The repository’s environment example should contain placeholders only.

| Variable | Purpose | Example format |
|---|---|---|
| STRIPE_PUBLIC_KEY | Test publishable key, if used by the configured interface | pk_test_placeholder |
| STRIPE_SECRET_KEY | Server credential used to create Checkout sessions | sk_test_placeholder |
| STRIPE_WEBHOOK_SECRET | Signing secret for the selected webhook endpoint | whsec_placeholder |

The backend needs the secret key and webhook secret for the server-side flow. A publishable key is not a substitute for a secret key. Keep each value from the same Stripe account and mode. A webhook secret is endpoint-specific; the Stripe CLI forwarding secret is different from the Dashboard endpoint’s secret.

## Dashboard setup for a hosted service

1. Open the Stripe Dashboard and enable Test mode.
2. Locate the test API keys and copy the test secret key. Use the publishable key only if the current project interface requires it.
3. Create a webhook endpoint with the deployed application URL followed by /payments/stripe/webhook/.
4. Subscribe to the events required by the payment implementation: checkout.session.completed, checkout.session.async_payment_succeeded, checkout.session.async_payment_failed, checkout.session.expired, and payment_intent.payment_failed.
5. Reveal the endpoint signing secret and store it as STRIPE_WEBHOOK_SECRET in the host’s environment settings.
6. Save the environment values and trigger a deployment or restart so the running process receives them.
7. Confirm that the endpoint is reachable over HTTPS and that Stripe reports successful delivery of a test event.

Do not add localhost as a public Dashboard endpoint. For local development use Stripe CLI:

```powershell
stripe login
stripe listen --forward-to localhost:8000/payments/stripe/webhook/
```

Copy the secret printed by the listener into the local environment file and keep the listener running while testing. When the forwarding process restarts, its signing secret may change.

## Test a successful paid booking

1. Start the Django application and sign in with an attendee account.
2. Open a published event with a paid ticket category and available quantity.
3. Submit a booking and continue to Stripe Checkout.
4. In Stripe test mode, use the documented successful test card, for example 4242 4242 4242 4242, with a future expiration date, any three-digit CVC, and a valid postal code.
5. Return to Eventra and wait for webhook processing.
6. Open My bookings or My tickets and verify the booking state and issued ticket.
7. Review the Stripe Dashboard test event and the application’s payment record when troubleshooting.

The browser return page may show a pending verification message while the webhook is still being processed. Refreshing or revisiting the return URL should not create duplicate tickets.

## Failure and edge-case checks

Use Stripe’s test card references to exercise declines and authentication scenarios. A cancelled Checkout session should not be treated as a confirmed payment. An expired session should release its inventory hold through the configured expiration behavior. Retry or duplicate webhook delivery should be safe and should not issue extra tickets. Check application logs for signature failures, missing configuration, and provider API errors without exposing secret values.

The checkout session and inventory reservation use a 35-minute expiry in the current design. A successful payment arriving after its reservation expires is recorded for reconciliation, but it does not automatically confirm the booking or issue tickets. This protects inventory consistency and requires an operator to follow the documented reconciliation policy if such a case occurs.

## Troubleshooting checklist

- Confirm that the application is using Test mode keys and that the account is the same one that owns the webhook endpoint.
- Check that the webhook URL includes the exact path and uses HTTPS in the hosted environment.
- Check that STRIPE_WEBHOOK_SECRET belongs to the configured endpoint, not a different endpoint or local CLI listener.
- Verify the host environment values are saved and that the service restarted or redeployed afterward.
- Inspect delivery status in Stripe and application logs; never print key contents.
- Confirm the booking’s state and reservation expiry before retrying a checkout.
- If the endpoint returns a server error, inspect the webhook processing path and database availability before sending repeated test events.

## Scope note

Stripe Test Mode demonstrates integration flow only. Live processing requires a separately reviewed release plan, valid live credentials, production webhook setup, refund and reconciliation procedures, monitoring, and clear user-facing payment policies. See TRD.md and RULES.md for the broader technical and security requirements.
