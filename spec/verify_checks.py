from z3 import Solver, sat


def check(name, condition, expected):
    solver = Solver()
    solver.add(condition)
    result = solver.check()
    print(f"{name}: {result} (expected {expected})")
    if result == sat:
        print(solver.model())
    return result == expected
