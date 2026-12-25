from odoo import _, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    dnw_recurring_twice = fields.Boolean(
        "Recurring Twice", compute="_compute_dnw_recurring_twice", search="_search_dnw_recurring_twice",
        help="The same recurring series has more than one entry in this month.")

    def _dnw_recurring_twice_ids(self):
        """Ids of all entries that share their series and month with another entry that is not cancelled."""
        self.env["account.move"].flush_model(["auto_post_origin_id", "date", "state"])
        self.env.cr.execute("""
            SELECT unnest(array_agg(id))
              FROM account_move
             WHERE auto_post_origin_id IS NOT NULL AND state != 'cancel'
          GROUP BY auto_post_origin_id, date_trunc('month', date)
            HAVING count(*) > 1
        """)
        return [row[0] for row in self.env.cr.fetchall()]

    def _compute_dnw_recurring_twice(self):
        twice = set(self._dnw_recurring_twice_ids())
        for move in self:
            move.dnw_recurring_twice = move._origin.id in twice

    def _search_dnw_recurring_twice(self, operator, value):
        positive = (operator in ("=", "in")) == bool(True in value if isinstance(value, (list, tuple)) else value)
        return [("id", "in" if positive else "not in", self._dnw_recurring_twice_ids())]

    def _copy_recurring_entries(self):
        """Skip the copy when the series already has a later entry. Odoo 19 has a check like this, 17 and 18 do not."""
        for move in self:
            later = move.auto_post_origin_id and self.sudo().search([
                ("auto_post_origin_id", "=", move.auto_post_origin_id.id),
                ("date", ">", move.date),
                ("id", "!=", move.id),
            ], order="date, id", limit=1)
            if later:
                move._message_log(body=_("The recurring series already has an entry on %s, so no second one was created.", fields.Date.to_string(later.date)))
            else:
                super(AccountMove, move)._copy_recurring_entries()
