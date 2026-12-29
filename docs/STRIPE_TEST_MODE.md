# Stripe Test Mode Setup

The application uses Stripe Checkout in INR. Keep the secret key and webhook signing secret in `.env`; do not commit their values.

## Stripe Dashboard

1. Sign in to the Stripe Dashboard and turn on **Test mode** using the test data switch.
2. Open **Developers → API keys** (or **Workbench → API keys** in the newer Dashboard). Copy the test publishable key (`pk_test_…`) and test secret key (`sk_test_…`). Eventra currently makes Checkout redirects server-side, so only the secret key is used by the backend.
3. For a publicly reachable app, open **Developers/Workbench → Webhooks → Add endpoint**. Enter `https://YOUR_HOST/payments/stripe/webhook/` and select these event types:
   - `checkout.session.completed`
   - `checkout.session.async_payment_succeeded`
   - `checkout.session.async_payment_failed`
   - `checkout.session.expired`
   - `payment_intent.payment_failed`
4. Reveal that endpoint's **Signing secret** (`whsec_…`). It is separate from the API keys. Copy it into `.env`.

For local development, use Stripe CLI instead of adding localhost as a Dashboard endpoint. In a second terminal run:

```powershell
stripe login
stripe listen --forward-to localhost:8000/payments/stripe/webhook/
```

Copy the `whsec_…` printed by `stripe listen` into `STRIPE_WEBHOOK_SECRET`. Keep the listener running while testing. The CLI listener signing secret is for local forwarded events; use the Dashboard endpoint's signing secret for a deployed endpoint.

Set the keys in the project `.env` file, then restart Django:

```dotenv
STRIPE_PUBLIC_KEY=pk_test_replace_me
STRIPE_SECRET_KEY=sk_test_replace_me
STRIPE_WEBHOOK_SECRET=whsec_replace_me
```

Never use `pk_live_…`, `sk_live_…`, or a live webhook secret for this test-mode workflow.

## Test a payment

1. Start Django and sign in as an attendee.
2. Open a published event, choose a paid ticket category and quantity, then submit the booking.
3. On the booking page, select **Pay securely with Stripe**.
4. For a successful card payment, enter `4242 4242 4242 4242`, any future expiry date, any three-digit CVC, and any valid postal code.
5. Return to Eventra. The browser return page only reports that verification is pending. The signed Stripe webhook confirms the booking and issues tickets; check **My bookings** or **My tickets** after delivery.

To test cancellation, use Stripe Checkout's back/cancel navigation. Eventra leaves the reservation pending and available for another attempt until the hold expires; it does not treat a browser cancel redirect as proof of payment failure. Stripe's signed expired-session event records the attempt as failed. To test an issuer decline, use Stripe's test card list in the test Dashboard/documentation; Stripe Checkout may allow correcting the declined card within the same session.

The checkout session expires with its 35-minute inventory reservation. A successful payment arriving after the reservation expires is recorded as succeeded for reconciliation, but it does not confirm the booking or issue tickets.
