from datetime import date

from freezegun import freeze_time

from odoo import Command
from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged("post_install", "-at_install")
class TestRecurringGuard(AccountTestInvoicingCommon):
    def _move(self, move_type="out_invoice", day=date(2026, 9, 1), **vals):
        if move_type == "entry":
            lines = {"line_ids": [
                Command.create({"account_id": self.company_data["default_account_expense"].id, "debit": 1000}),
                Command.create({"account_id": self.company_data["default_account_revenue"].id, "credit": 1000}),
            ]}
        else:
            lines = {"partner_id": self.partner_a.id, "invoice_date": day, "invoice_line_ids": [Command.create({"name": "Rent", "quantity": 1, "price_unit": 1000, "tax_ids": []})]}
        return self.env["account.move"].create({"move_type": move_type, "date": day, "auto_post": "monthly", **lines, **vals})

    def _series(self, move):
        return self.env["account.move"].search([("auto_post_origin_id", "=", move.auto_post_origin_id.id or move.id)], order="date, id")

    def _run_until(self, move, *months):
        """Post what is due on the second day of each month, as the scheduled job does."""
        for month in months:
            with freeze_time(date(2026, month, 2)):
                self._series(move).filtered(lambda m: m.state == "draft" and m.date <= date(2026, month, 2))._post()

    def _count(self, move):
        months = [m.date.month for m in self._series(move) if m.state == "posted"]
        return [months.count(month) for month in (9, 10, 11, 12)]

    def _repost(self, move):
        move.button_draft()
        move.action_post()

    def test_without_reset(self):
        for move_type in ("out_invoice", "in_invoice", "entry"):
            move = self._move(move_type)
            move.action_post()
            self._run_until(move, 10, 11, 12)
            self.assertEqual(self._count(move), [1, 1, 1, 1], move_type)

    def test_reset_once_and_twice(self):
        for move_type in ("out_invoice", "in_invoice", "entry"):
            for resets in (1, 2):
                move = self._move(move_type)
                move.action_post()
                for _i in range(resets):
                    self._repost(move)
                self._run_until(move, 10, 11, 12)
                self.assertEqual(self._count(move), [1, 1, 1, 1], f"{move_type}, {resets} resets")

    def test_reset_a_later_entry(self):
        move = self._move()
        move.action_post()
        self._run_until(move, 10)
        october = self._series(move).filtered(lambda m: m.date.month == 10)
        with freeze_time(date(2026, 10, 3)):
            self._repost(october)
            self._repost(move)
        self._run_until(move, 11, 12)
        self.assertEqual(self._count(move), [1, 1, 1, 1])

    def test_changed_date_of_the_next_draft(self):
        """The next draft was moved to another day: still no second one."""
        move = self._move()
        move.action_post()
        draft = self._series(move) - move
        draft.write({"invoice_date": date(2026, 10, 5), "date": date(2026, 10, 5)})
        self._repost(move)
        self.assertEqual(len(self._series(move)), 2)

    def test_changes_in_the_next_draft_stay(self):
        move = self._move()
        move.action_post()
        draft = self._series(move) - move
        draft.invoice_line_ids.price_unit = 1200
        self._repost(move)
        self.assertEqual((self._series(move) - move).amount_untaxed, 1200)

    def test_deleted_draft_comes_back(self):
        """Nothing later exists, so posting again continues the series, as in Odoo."""
        move = self._move()
        move.action_post()
        (self._series(move) - move).unlink()
        self._repost(move)
        self.assertEqual(len(self._series(move)), 2)

    def test_end_date(self):
        move = self._move(auto_post_until=date(2026, 10, 31))
        move.action_post()
        self._repost(move)
        self._run_until(move, 10, 11, 12)
        self.assertEqual(self._count(move), [1, 1, 0, 0])

    def test_two_series_do_not_disturb_each_other(self):
        first, second = self._move(), self._move()
        (first | second).action_post()
        self._repost(first)
        self.assertEqual((len(self._series(first)), len(self._series(second))), (2, 2))

    def test_note_in_the_history(self):
        move = self._move()
        move.action_post()
        self._repost(move)
        self.assertTrue(move.message_ids.filtered(lambda m: "already has an entry on 2026-10-01" in (m.body or "")))

    def test_old_doubles_are_found_and_stop_growing(self):
        move = self._move()
        move.action_post()
        double = (self._series(move) - move).copy({"auto_post": "monthly", "auto_post_origin_id": move.id, "date": date(2026, 10, 1), "invoice_date": date(2026, 10, 1)})
        found = self.env["account.move"].search([("dnw_recurring_twice", "=", True), ("auto_post_origin_id", "=", move.id)])
        self.assertEqual(found, self._series(move) - move)
        self.assertTrue(double.dnw_recurring_twice)
        self.assertFalse(move.dnw_recurring_twice)
        self.assertIn(move, self.env["account.move"].search([("dnw_recurring_twice", "=", False), ("auto_post_origin_id", "=", move.id)]))
        self._run_until(move, 10, 11, 12)
        self.assertEqual(self._count(move), [1, 2, 1, 1], "the old double stays, no new ones follow")
        double.button_draft()
        double.button_cancel()
        self.assertFalse(self.env["account.move"].search([("dnw_recurring_twice", "=", True), ("auto_post_origin_id", "=", move.id)]))

    def test_billing_user(self):
        user = self.env["res.users"].create({"name": "Bill", "login": "dnw_bill", "groups_id": [Command.set([self.env.ref("account.group_account_invoice").id])], "company_ids": self.env.company.ids, "company_id": self.env.company.id})
        move = self._move().with_user(user)
        move.action_post()
        self._repost(move)
        self.assertEqual(len(self._series(move)), 2)
