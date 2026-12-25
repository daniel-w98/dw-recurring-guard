# Requirements: Recurring Entry Guard

## Problem

You have a monthly invoice of 1,000 with Auto-post. You reset one to draft, correct it and post it again. In Odoo 18, every following month is now booked twice. After a second reset, three times. We repeated this on Odoo 18 and 17 before we built the module.

## The module must

1. Before Odoo makes the next recurring entry, the module looks for a later entry in the same series. If there is one, no second one is made.
2. The history of the entry says so.
3. Works for customer invoices, vendor bills and journal entries.
4. The filter **Recurring Twice** finds months that are already booked twice.
5. A series that is already doubled goes on with one entry per month.

## Limits we chose

- The module never cancels, deletes or changes an entry that exists.
- The filter shows entries of one series in the same month. A second one that you made on purpose is shown as well.
- If you cancel the next draft, the series stops, as in Odoo 19.
- If you delete the next draft and post the previous entry again, the series continues, as in standard Odoo.
- Odoo 19 has a check like this itself, so there is no version for Odoo 19.
