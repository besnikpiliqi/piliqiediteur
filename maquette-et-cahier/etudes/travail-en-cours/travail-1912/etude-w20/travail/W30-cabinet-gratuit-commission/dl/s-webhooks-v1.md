# Connect webhooks

Learn how to use webhooks with Connect to be notified of Stripe activity.

Stripe uses *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination) to notify your application when an event happens in your account. All *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) integrations should establish a [webhook endpoint](https://dashboard.stripe.com/account/webhooks) to listen for Connect events.

# Accounts v1


## Connect webhooks

Webhooks for Connect users listen for events in different scopes, depending on the source of the event:

- **Your account**: Most events triggered by resources that exist in your account. That includes most requests made using your API keys and without [authenticating as another Stripe account](https://docs.stripe.com/connect/authentication.md), such as:
  - `v2.core.account.*` events for v2 `Accounts` in your account
  - Events for `Customers` in your account
  - Events for direct charges on your account
  - Events for *indirect charges* (A charge type where customers transact directly with your platform instead of with a connected account. Indirect charges include destination charges and separate charges and transfers) on your account for your connected accounts
- **Connected accounts**: Events triggered by resources that exist in connected accounts and some resources that exist in your account, such as:
  - `v2.core.account.*` events for v2 `Accounts` representing customers and recipients of your connected accounts
  - v1 `account.updated` events for both v1 and v2 `Accounts` representing customers and recipients of your connected accounts
  - *Direct charges* (A charge type where customers transact directly with a connected account, which is always the merchant of record. With each payment, the connected account pays fees to Stripe and, optionally, to your platform) for customers of your connected accounts

> #### Event scopes for v2 Accounts representing connected accounts
> 
> v2 `Account` objects trigger both v1 and v2 `Events`, which can have different scopes. For events triggered by connected accounts, v2 `Events` use the **Your account** scope, while v1 `Events` use the **Connected accounts** scope, even when triggered by the same v2 `Account`.

When you create a webhook in [Workbench](https://dashboard.stripe.com/workbench/webhooks), assign the scope by setting **Events from** to **Your account** or **Connected accounts**. When you create a webhook using the API, assign the scope by setting the [connect](https://docs.stripe.com/api/webhook_endpoints/create.md#create_webhook_endpoint-connect) parameter to false (for **Your account**) or true (for **Connected accounts**).

For Connect webhooks, your development webhook URLs receive only test webhooks, but your production webhook URLs receive both live and test webhooks. This is because you can perform both live and test transactions under a production application. We recommend that you check the `livemode` value when receiving an event webhook to determine whether users need to take action.

You must define separate webhook endpoints for your [sandbox](https://docs.stripe.com/sandboxes.md) accounts to receive events for those accounts.

Each event for a connected account contains a top-level `account` property that identifies the connected account. Because the connected account owns [the object that triggered the event](https://docs.stripe.com/api/events/object.md#event_object-data-object), you must make API requests for that object [as the connected account](https://docs.stripe.com/connect/authentication.md).

```json
{
  "id": "{{EVENT_ID}}",
  "livemode": true,
  "object": "event",
  "type": "customer.created",
  "account": "{{CONNECTED_ACCOUNT_ID}}",
  "pending_webhooks": 2,
  "created": 1349654313,
  "data": {...}
}
```

To retrieve events for a connected account, such as events your endpoint didn’t receive, call [List all events](https://docs.stripe.com/api/events/list.md) and [authenticate as the connected account](https://docs.stripe.com/connect/authentication.md). A list request your platform makes for its own account doesn’t include events from its connected accounts.

The following table describes some of the most common and important events related to connected accounts:

| Event                              | data.object type                                      | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ---------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `account.application.deauthorized` | `application`                                         | Occurs when a connected account disconnects from your platform, including when the connected account is closed (for example, when an Express account self-closes through the Express Dashboard). You can use it to trigger cleanup on your server. Connected accounts with access to the Stripe Dashboard, which includes [Standard accounts](https://docs.stripe.com/connect/standard-accounts.md), can also disconnect from your platform themselves.                                                                                                                           |
| `account.external_account.updated` | An external account, such as `card` or `bank_account` | Occurs when [a bank account or debit card attached to a connected account is updated](https://docs.stripe.com/connect/payouts-bank-accounts.md), which can impact payouts. Available for connected accounts that your platform controls, which includes Custom and Express accounts, and Standard accounts with [platform controls](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md) enabled.                                                                                                                                                  |
| `account.updated`                  | `account`                                             | Allows you to monitor changes to connected account requirements and status changes. Available for all connected accounts.                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `balance.available`                | `balance`                                             | Occurs when your Stripe balance has been updated. For example, when [funds you’ve added from your bank account](https://docs.stripe.com/connect/top-ups.md) are available for transfer to your connected account.                                                                                                                                                                                                                                                                                                                                                                 |
| `payment_intent.succeeded`         | `payment_intent`                                      | Occurs when a payment intent results in a successful charge. Available for all payments, including [destination](https://docs.stripe.com/connect/destination-charges.md) and [direct](https://docs.stripe.com/connect/direct-charges.md) charges.                                                                                                                                                                                                                                                                                                                                 |
| `payout.failed`                    | `payout`                                              | Occurs when [a payout fails](https://docs.stripe.com/connect/manage-connected-account-payouts.md#webhooks). When a payout fails, the external account involved is disabled, and no automatic or manual payouts can be processed until the external account is updated.                                                                                                                                                                                                                                                                                                            |
| `person.updated`                   | `person`                                              | Occurs when a `Person` associated with the `Account` is updated. If you [use the Persons API to handle requirements](https://docs.stripe.com/connect/handling-api-verification.md?accounts-namespace=v1#verification-process), listen for this event to monitor changes to requirements and status changes for individuals. Available for connected accounts that your platform controls, which includes Custom and Express accounts, and Standard accounts with [platform controls](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md) enabled. |

```ruby

require 'json'
require 'sinatra'
require 'stripe'

# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new('$$TEST_KEY_REPLACE_ME$$')

# If you are testing your webhook locally with the Stripe CLI, you can find the
# endpoint's secret by running `stripe listen`. Otherwise, find your
# endpoint's secret in your webhook settings in the Developer Dashboard
endpoint_secret = 'whsec_...'

set :port, 4242

post '/webhook' do
  payload = request.body.read
  event = nil

  # Verify webhook signature and extract the event
  # See https://stripe.com/docs/webhooks#verify-events for more information.
  sig_header = request.env['HTTP_STRIPE_SIGNATURE']
  begin
    event = Stripe::Webhook.construct_event(
      payload, sig_header, endpoint_secret
    )
  rescue JSON::ParserError => e
    # Invalid payload
    status 400
    return
  rescue Stripe::SignatureVerificationError => e
    # Invalid signature
    status 400
    return
  end

  # Handle the event
  case event.type
  when 'account.application.deauthorized'
    # TODO: define and call a function to handle the event account.application.deauthorized
  when 'account.updated'
    # TODO: define and call a function to handle the event account.updated
  when 'person.updated'
    # TODO: define and call a function to handle the event person.updated
  when 'payment_intent.succeeded'
    payment_intent = event['data']['object']
    connected_account_id = event['account']

    if connected_account_id
      # Direct charge: the payment exists on the connected account, so Stripe sends
      # the event with the Connected accounts scope and sets the account property.
      # Fulfill the purchase for this connected account.
    else
      # Destination charge or separate charge and transfer: the payment exists on
      # your platform account, so Stripe sends the event with the Your account
      # scope and doesn't set the account property.
      # Fulfill the purchase for your platform.
    end
  when 'balance.available'
    # TODO: define and call a function to handle the event balance.available
  when 'account.external_account.updated'
    # TODO: define and call a function to handle the event account.external_account.updated
  when 'payout.failed'
    # TODO: define and call a function to handle the event payout.failed
  else
    puts "Unhandled event type: #{event.type}"
  end

  status 200
end
```

## Choose events for your charge type 

Your [charge type](https://docs.stripe.com/connect/charges.md) determines which account owns each payment, refund, and dispute, and therefore which scope receives their events:

- **Direct charges**: The payment, refunds, and disputes exist on the connected account, so their events use the **Connected accounts** scope.
- **Destination charges and separate charges and transfers**: The payment, refunds, and disputes exist on your platform account, so their events use the **Your account** scope. This also applies when you set `on_behalf_of`.

Subscribe to the following events to track payments, refunds, disputes, and payouts:

| Event                           | Description                                                                                                                    | Scope for direct charges | Scope for destination charges and separate charges and transfers |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------ | ---------------------------------------------------------------- |
| `payment_intent.succeeded`      | Occurs when a payment succeeds.                                                                                                | Connected accounts       | Your account                                                     |
| `payment_intent.payment_failed` | Occurs when a payment attempt fails.                                                                                           | Connected accounts       | Your account                                                     |
| `charge.refunded`               | Occurs when a charge receives a full or partial refund.                                                                        | Connected accounts       | Your account                                                     |
| `refund.failed`                 | Occurs when a refund fails. Learn how to [handle failed refunds](https://docs.stripe.com/refunds.md#failed-refunds).           | Connected accounts       | Your account                                                     |
| `charge.dispute.created`        | Occurs when a customer disputes a charge. Learn how [disputes work with Connect](https://docs.stripe.com/connect/disputes.md). | Connected accounts       | Your account                                                     |
| `charge.dispute.updated`        | Occurs when a dispute changes, for example, when you submit evidence.                                                          | Connected accounts       | Your account                                                     |
| `charge.dispute.closed`         | Occurs when a dispute closes. The dispute’s `status` shows the outcome.                                                        | Connected accounts       | Your account                                                     |
| `payout.failed`                 | Occurs when a payout from a connected account to its external account fails.                                                   | Connected accounts       | Connected accounts                                               |

For every charge type, also subscribe to the account events in [Connect webhooks](https://docs.stripe.com/connect/webhooks.md#connect-webhooks), such as `account.updated` and `account.application.deauthorized`, to monitor your connected accounts. These events use the **Connected accounts** scope.

Verify webhook signatures to confirm that events came from Stripe. See [verify events](https://docs.stripe.com/webhooks.md#verify-events).

## Test webhooks locally

To test event webhooks locally with the Stripe CLI:

1. If you haven’t already, [install the Stripe CLI](https://docs.stripe.com/cli/install) on your machine.

2. Log in to your Stripe account and set up the CLI by running `stripe login` on the command line.

3. Allow your local host to receive a simulated event by running [stripe listen](https://docs.stripe.com/cli/listen), depending on the scope of the event:

   - **Connected accounts**: `stripe listen --all-snapshot --forward-connect-to localhost:{{PORT}}/{{CONNECT_WEBHOOK_ENDPOINT}}`
   - **Your account**: `stripe listen --all-snapshot --forward-to localhost:{{PORT}}/{{WEBHOOK_ENDPOINT}}`

4. In another terminal window, trigger a simulated event by running [stripe trigger](https://docs.stripe.com/cli/trigger), depending on the scope of the event:

   - **Connected accounts**: `stripe trigger --stripe-account {{CONNECTED_ACCOUNT_ID}} {{EVENT_NAME}}`
   - **Your account**: `stripe trigger {{EVENT_NAME}}`

## See also

- [Webhook documentation](https://docs.stripe.com/webhooks.md)
- [Event object reference](https://docs.stripe.com/api.md#events)

