from itertools import combinations
from typing import Set, FrozenSet


def generate_disjoint_pairs(n: int, m=None):
    if m is None:
        m = round(n / 3)
    else:
        assert n >= 2 * m, "n must be greater than or equal to 2*m"
    elements = list(range(n))
    seen_pairs: Set[FrozenSet[FrozenSet[int]]] = set()
    for set1 in combinations(elements, m):
        balanced = set(elements) - set(set1)
        for set2 in combinations(balanced, m):
            pair = frozenset([frozenset(set1), frozenset(set2)])
            if pair not in seen_pairs:
                seen_pairs.add(pair)
                yield pair



def sum_leaf_entropy(node):
    if all(child is None for child in node.children):
        return node.value  # entropy at the leaf

    total = 0
    for child in node.children:
        if child is not None:
            total += sum_leaf_entropy(child)
    return total
