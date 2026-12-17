"""Check the deletion contract for an arbitrary stored row."""
from z3 import And, Bool, Consts, EnumSort, Ints, Not, Or, sat, unsat

from verify_checks import check

kind, (entry, page) = EnumSort("Kind", ["Entry", "Page"])
row_kind, tool_kind = Consts("row_kind tool_kind", kind)
row_id, target_id = Ints("row_id target_id")
confirmed = Bool("confirmed")
authorized = Bool("authorized")

# A row is removed if the request passes these guards.
removed = And(confirmed, authorized, row_id == target_id, row_kind == tool_kind)


checks = [
    ("DeleteEntry", And(removed, tool_kind == entry), sat),
    ("DeletePage", And(removed, tool_kind == page), sat),
    ("PreserveOtherRows", And(removed, Or(row_id != target_id, row_kind != tool_kind)), unsat),
    ("RequireApproval", And(removed, Not(And(confirmed, authorized))), unsat),
]
if __name__ == "__main__":
    results = [check(*case) for case in checks]
    raise SystemExit(0 if all(results) else 1)
