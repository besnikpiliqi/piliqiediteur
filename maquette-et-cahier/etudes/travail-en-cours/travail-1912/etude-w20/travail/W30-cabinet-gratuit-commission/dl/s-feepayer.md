# Fee behavior on connected accounts

Understand how to configure the billing behavior for new connected accounts when using direct charges.

You can identify whether Stripe or your platform is responsible for fee collection on a connected account by examining its properties. The specific property you need to check depends on the version of the Accounts API:

- **Accounts v2**: [defaults.responsibilities.fees_collector](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-responsibilities-fees_collector)
  - To retrieve the `defaults` hash, specify `defaults` in the `include` parameter.
- **Accounts v1:** [controller.fees.payer](https://docs.stripe.com/api/accounts/object.md#account_object-controller-fees-payer)

The fee collection responsibility determines the set of billing behaviors you can expect for direct charges and product usages that occur on this connected account.

> Any activity occurring at the platform account level is billed to your platform regardless of the entity responsible for fee collection. For example, Stripe charges the platform directly for destination charges (with or without `on_behalf_of`) and card account updates for cards stored on your platform account.

## Select billing behavior 

You can specify the fee payer only when you create an account.

### Application fee behavior

Fee collection and reporting for direct charges differs based on your [pricing model](https://docs.stripe.com/connect/saas.md#monetization) and how you configure fee responsibility. If you use application fees to monetize payment processing for your connected accounts:

- If you set the fee collector to `stripe` in Accounts v2 or the fee payer to `account` in Accounts v1, Stripe deducts its processing fee and your application fee from the payment, then pays you your share. Set the application fee amount to include only your fee.
- If you set the fee collector to `application`, you collect the payment and fees, then pay Stripe its processing fee. Set the application fee amount to include both your fee and the Stripe processing fee.

For example, if the Stripe processing fee is 1.00 and your fee is an additional 1.50, for a total cost to the connected account of 2.50:

- If Stripe collects the fees, set the application fee to 1.50. Stripe deducts its processing fee separately.
- If your platform collects the fees, set the application fee to 2.50 so it covers both fees.

> #### Changing your pricing model
> 
> If you change your pricing model or fee collector configuration, you might charge your connected accounts too much or too little. Make sure your connected account configuration applies processing costs as you intend by reviewing your application fees and pricing model before you set or make changes to your responsibilities.

The following sections describe the behavior of each value.

### stripe in Accounts v2 or account in Accounts v1 

Stripe collects fees directly from your connected account. We don’t charge any [Connect fees](https://stripe.com/connect/pricing) to it or to your platform.

Any application fees that your platform bills to the connected account are in addition to Stripe fees.

You can set the fee payer when you create connected accounts. Accounts created with `type=standard` also have this value.

### application

The platform pays payment fees for direct charges and fees for Stripe products such as Radar, Card Account Updater, and Instant Payouts. For complete details, see [Fee payer behaviors](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior.md#fee-payer-behaviors).

The platform also pays [Connect fees](https://stripe.com/connect/pricing) for these accounts .

We recommend that you monetize payments and Stripe products where the platform is billed by collecting fees from your connected accounts.

You can set the payer type to `application` when you create connected accounts.

Platforms that pay Stripe payment fees for direct charges can access dedicated reports.

See [Platform Reporting for direct charge payment fees paid by platform](https://docs.stripe.com/connect/direct-charge-buy-rate-reporting-overview.md).

### application_custom or application_express

> #### Don't use direct charges
> 
> We don’t recommend using direct charges with this legacy setting. Use [destination charges](https://docs.stripe.com/connect/destination-charges.md) instead.

`application_custom` and `application_express` are assigned to accounts created with the legacy account types `type=custom` and `type=express`, respectively. In Accounts v1, you can’t set `controller.fees.payer` to either value.

In Accounts v2, you can set `defaults.responsibilities.fees_collector` to either value when you create an account with `defaults.responsibilities.losses_collector` set to `application`:

- `application_custom`: Set `dashboard` to `none`.
- `application_express`: Set `dashboard` to `express`.

You can’t change the fee payer of an account that already has a configuration. For example, you can’t switch an account from `application_express` to `application`.

Billing behavior for direct charges and other Stripe products matches the behavior of Custom and Express accounts. For complete details, see [Fee payer behaviors](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior.md#fee-payer-behaviors).

We recommend that you monetize payments and Stripe products where the platform is billed by collecting fees from your connected accounts.

## Dispute fees

For connected accounts that use [direct charges](https://docs.stripe.com/connect/direct-charges.md), Stripe always attempts to debit disputed amounts from the connected account’s balance. However, if Stripe can’t debit the amount, ultimate responsibility depends on whether Stripe or the platform is [responsible for negative balances](https://docs.stripe.com/connect/risk-management.md#identify-negative-balance-responsibility).

Regardless of a dispute’s outcome, Stripe doesn’t automatically refund the [application fee](https://docs.stripe.com/connect/direct-charges.md#collect-fees) to the connected account. To return some or all of the application fee on a disputed charge, [refund it](https://docs.stripe.com/api/fee_refunds/create.md) from your platform account.

For dispute-related fees, responsibility depends on your connected account options. The following table shows whether Stripe debits dispute-related fees from the platform or the connected account:

| Account option | Dispute fee payer |
| --- | --- |
| v2 `Account` with [defaults.responsibilities.fees_collector](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-responsibilities-fees_collector) = `application` | Platform |
| v2 `Account` with [defaults.responsibilities.fees_collector](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-responsibilities-fees_collector) = any of the following values, including legacy Standard, Express, and Custom accounts: - `stripe` - `application_custom` - `application_express` | Connected account |
| v1 `Account` with [controller.fees.payer](https://docs.stripe.com/api/accounts/create.md#create_account-controller-fees-payer) = `application` | Platform |
| v1 `Account` with [controller.fees.payer](https://docs.stripe.com/api/accounts/create.md#create_account-controller-fees-payer) = any of the following values, including legacy Standard, Express, and Custom accounts: - `account` - `application_custom` - `application_express` | Connected account |

## List of fee behaviors for payer values 

For Accounts v2, the `ACCOUNT` column applies when `defaults.responsibilities.fees_collector` is `stripe`.

| Product Category | account | application | application_custom | application_express |
| --- | --- | --- | --- | --- |
| **Stripe payment processing fees** | Connected Account | Platform | Connected Account | Connected Account |
| **Interchange Plus Payment Fees** | Connected Account | Platform | Platform | Platform |
| **Dispute fees** | Connected Account | Platform | Connected Account | Connected Account |
| **Instant Payouts** | Connected Account | Platform | Platform | Platform |
| **LPM Payment Failure Fees** | Connected Account | Platform | Connected Account | Connected Account |
| **Premium Payouts** | Connected Account | Platform | Platform | Platform |
| **Faster Payouts** | Connected Account | Platform | Connected Account | Connected Account |
| **Invoicing and Subscriptions** | Connected Account | Platform | Platform | Platform |
| **Radar** | Connected Account | Platform | Varies | Varies |
| **Terminal Add-ons** | Connected Account | Platform | Connected Account | Connected Account |
| **Stripe Tax** | Connected Account | Platform | Platform | Platform |
| **3D Secure** | Connected Account | Platform | Varies | Varies |
| **Adaptive Acceptance** | Connected Account | Platform | Platform | Platform |
| **Card Account Updater** | Connected Account | Platform | Platform | Platform |
| **Checkout Add-ons** | Connected Account | Platform | Platform | Platform |
| **Instant bank account verifications** | Connected Account | Platform | Platform | Platform |
| **Stripe currency conversion fee** | Connected Account | Platform | Connected Account | Connected Account |
| **Instant currency conversion** | Connected Account | Platform | Platform | Platform |
