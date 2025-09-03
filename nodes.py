from typing import FrozenSet, List, Optional

class TernaryNode:
    def __init__(self, value: FrozenSet[FrozenSet[int]] | dict | float):
        self.value = value
        self.children: List[Optional["TernaryNode"]] = [None, None, None]

    def add_children(self, child_nodes: List[Optional["TernaryNode"]]):
        self.children = child_nodes

    def __repr__(self):
        return f"TernaryNode(value={self.value}, children={[bool(c) for c in self.children]})"


class RegularNode:
    def __init__(self, value: FrozenSet[FrozenSet[int]] | dict | float):
        self.value = value
        self.children: List[Optional["RegularNode"]] = []

    def add_child(self, child_node: Optional["RegularNode"]):
        self.children.append(child_node)

    def __repr__(self):
        return f"TernaryNode(value={self.value}, children={[bool(c) for c in self.children]})"