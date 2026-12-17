"""One move among three folders in one blog. Zero denotes the root."""
from z3 import And, Array, IntSort, Ints, Not, Store, sat, unsat
from verify_checks import check

folders = range(1, 4)
parent = Array("parent", IntSort(), IntSort())
folder, destination = Ints("folder destination")


def path(tree, node):
    nodes = [node]
    for _ in folders:
        nodes.append(tree[nodes[-1]])
    return nodes


def rooted(tree):
    return And([path(tree, node)[-1] == 0 for node in folders])


before = And(parent[0] == 0, rooted(parent),
             *[And(parent[i] >= 0, parent[i] <= 3) for i in folders])
request = And(folder >= 1, folder <= 3, destination >= 0, destination <= 3)
allowed = And([ancestor != folder for ancestor in path(parent, destination)])
after = Store(parent, folder, destination)
move = And(before, request, allowed)

if __name__ == "__main__":
    results = [
        check("MoveUnderNewParent", And(move, destination != 0, parent[folder] != destination), sat),
        check("MoveToRoot", And(move, destination == 0, parent[folder] != 0), sat),
        check("PreserveForest", And(move, Not(rooted(after))), unsat),
    ]
    raise SystemExit(0 if all(results) else 1)
