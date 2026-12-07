
This section is informative; the team settings, charter, finding and report below are illustrations, not a required format.

One team's settings of the two slots, which the charter below follows:

```text
charter-optional-fields: scope, focus areas in priority order, out of scope, planned duration
session-time-box-length: 60 to 120 minutes
```

A charter:

```text
Explore the checkout flow
With saved payment methods, a slow network profile and a second browser tab
To discover how the order total and payment state hold up when the cart changes mid-checkout

Scope: cart review, payment entry and order confirmation
Focus, in priority order: 1. order total  2. payment retries  3. confirmation page
Out of scope: account settings, promotional banners
Planned duration: 60 minutes (the time the team is prepared to spend, not an estimate)
```

A finding:

```text
Title: Confirmation page shows the old total after the cart changes in another tab
Where: /checkout/confirmation
Observed: after removing an item in a second tab and returning, the confirmation page showed
  the old total (3 items, 42.00); the receipt email showed the new total (2 items, 30.00).
Expected: the confirmation page shows the current cart total, 2 items, 30.00.
Oracle: the confirmation page and the receipt disagree for the same order.
Steps: 1. add three items to the cart  2. open the cart in a second tab and remove one item
  3. return to the first tab and confirm the order
Evidence: screenshot of the confirmation page and the receipt email.
Environment: build 2.14.0, Firefox 133 on macOS 15
Repeatability: retried four times with the same steps; reproduced three times (occasionally).
Other sightings: seen once before in the previous session on build 2.13.2; the failed retry
  was the only one in which the second tab was closed before confirming.
```

A session report with no problems found:

```text
Result: no problems found.
Covered: cart review and payment entry with saved cards and a slow network profile,
  operated in two browser tabs; observed the totals, the network log and the receipt emails.
Not covered: the confirmation page on mobile browsers (no device available this session).
How good: the order total, the highest-priority focus area, was checked on every path
  the charter names.
Why enough: every path the charter names was run; the one gap is a device, not a path.
Time: 50 minutes on charter, 10 on opportunity (the order-history page linked from the confirmation).
New charter noted: explore the order-history page for orders whose cart changed mid-checkout.
```

