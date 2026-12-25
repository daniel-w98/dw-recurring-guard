# Recurring Entry Guard

Stops recurring invoices, bills and entries from being booked twice after a reset to draft.

## What it does

- Before Odoo makes the next recurring entry, the module looks for a later entry in the same series. If there is one, no second one is made.
- The history of the entry says so.
- Works for customer invoices, vendor bills and journal entries.
- The filter **Recurring Twice** finds months that are already booked twice.
- A series that is already doubled goes on with one entry per month.

## How to use it

1. Install the module. New doubles stop at once.
2. Open **Invoicing > Customers > Invoices** (or Bills, or Journal Entries) and choose the filter **Recurring Twice**.
3. Check each pair with your accountant before you cancel or credit one of them.

## Limits

- The module never cancels, deletes or changes an entry that exists.
- The filter shows entries of one series in the same month. A second one that you made on purpose is shown as well.
- If you cancel the next draft, the series stops, as in Odoo 19.
- If you delete the next draft and post the previous entry again, the series continues, as in standard Odoo.
- Odoo 19 has a check like this itself, so there is no version for Odoo 19.

## Contact

Found a problem or missing something? Write to [hello@danielwidjojo.dev](mailto:hello@danielwidjojo.dev). Please add your Odoo version, the edition and the steps.

Need an Odoo implementation, a custom module or training? See [danielwidjojo.dev](https://danielwidjojo.dev).

## Licence

LGPL-3. Odoo is a trademark of Odoo S.A. This module is not made or endorsed by Odoo S.A.
