# User guide: Recurring Entry Guard

Stops recurring invoices, bills and entries from being booked twice after a reset to draft.

## Steps

1. Install the module. New doubles stop at once.
2. Open **Invoicing > Customers > Invoices** (or Bills, or Journal Entries) and choose the filter **Recurring Twice**.
3. Check each pair with your accountant before you cancel or credit one of them.

![The filter Recurring Twice shows every month that is booked twice](../dnw_account_recurring_guard/static/description/01_filter_ce.png)

*Community: The filter Recurring Twice shows every month that is booked twice.*

![The entry was posted again, and the history says that no second copy was made](../dnw_account_recurring_guard/static/description/02_history_ce.png)

*Community: The entry was posted again, and the history says that no second copy was made.*

## Limits

- The module never cancels, deletes or changes an entry that exists.
- The filter shows entries of one series in the same month. A second one that you made on purpose is shown as well.
- If you cancel the next draft, the series stops, as in Odoo 19.
- If you delete the next draft and post the previous entry again, the series continues, as in standard Odoo.
- Odoo 19 has a check like this itself, so there is no version for Odoo 19.
