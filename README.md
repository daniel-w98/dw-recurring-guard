# Recurring Entry Guard for Odoo 17

Stops recurring invoices, bills and entries from being booked twice after a reset to draft. Free and open source.

![The filter Recurring Twice shows every month that is booked twice](dnw_account_recurring_guard/static/description/01_filter_ee.png)

## The problem

You have a monthly invoice of 1,000 with Auto-post. You reset one to draft, correct it and post it again. In Odoo 17, every following month is now booked twice. After a second reset, three times.

## What it does

- Before Odoo makes the next recurring entry, the module looks for a later entry in the same series. If there is one, no second one is made.
- The history of the entry says so.
- Works for customer invoices, vendor bills and journal entries.
- The filter **Recurring Twice** finds months that are already booked twice.
- A series that is already doubled goes on with one entry per month.

## Install

1. Download this repository, branch `17.0`, and add its folder to `addons_path`.
2. Restart Odoo. Turn on developer mode and choose **Apps > Update Apps List**.
3. Remove the **Apps** filter, search for **Recurring Entry Guard** and press **Activate**.

It needs: Invoicing. Try new modules on a copy of your database first.

## Good to know

- This branch is for Odoo 17. Branch `18.0` is for Odoo 18.
- The module never cancels, deletes or changes an entry that exists.
- The filter shows entries of one series in the same month. A second one that you made on purpose is shown as well.
- If you cancel the next draft, the series stops, as in Odoo 19.
- If you delete the next draft and post the previous entry again, the series continues, as in standard Odoo.
- Odoo 19 has a check like this itself, so there is no version for Odoo 19.

## Documents

- [User guide](docs/user-guide.md)
- [Requirements](docs/requirements.md)
- [Test report](docs/test-report.md)

## Help and contact

Found a problem or missing something? Write to [hello@danielwidjojo.dev](mailto:hello@danielwidjojo.dev). Please add your Odoo version, the edition and the steps.

Need an Odoo implementation, a custom module or training? See [danielwidjojo.dev](https://danielwidjojo.dev).

## Licence

[LGPL-3](LICENSE). Odoo is a trademark of Odoo S.A. This module is not made or endorsed by Odoo S.A.
