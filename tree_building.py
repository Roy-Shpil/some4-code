import copy
from typing import FrozenSet

import numpy as np

from nodes import TernaryNode, RegularNode
from tree_building_utils import get_n_states, get_state_entropy


def get_children_states(n: int, state: dict, pair: FrozenSet[FrozenSet[int]]) -> tuple[float, list[dict]]:
    on_the_weight = {}
    # The sets of coins that were placed on the left and right side of the scale, respectively
    on_the_weight['left'], on_the_weight['right'] = pair.copy()

    children_states = []
    children_entropies = []
    children_state_counts = []

    # Defining all possible outcomes:
    sides = ['left', 'balanced', 'right']

    # Going through all possible outcomes:
    for i, side in enumerate(sides):
        new_state = copy.deepcopy(state)
        # If the scale doesn't balance:
        if side in ['left', 'right']:
            # The new unknown set is now empty
            new_state['unknown'] = set()

            # The new heavy set is the intersection between the union of the old heavy and unknown sets, and the heavy
            # side of the scale
            new_state['heavy'] = (state['heavy'].union(state['unknown'])).intersection(on_the_weight[sides[i]])

            # The new light set is the intersection between the union of the old light and unknown sets, and the light
            # side of the scale
            new_state['light'] = (state['light'].union(state['unknown'])).intersection(on_the_weight[sides[2 - i]])

            # The new balanced (neutral) set is what's left
            new_state['balanced'] = set(range(n)) - new_state['heavy'] - new_state['light']

        # If the scale is balanced:
        elif side == 'balanced':
            # The set of all coins that were placed on the scale
            on_the_weights = on_the_weight['left'].union(on_the_weight['right'])

            # All coins that were on the scale are added to the neutral set
            new_state['balanced'].update(on_the_weights)

            # All coins that were on the scale are removed from their previous set
            new_state['heavy'].difference_update(on_the_weights)
            new_state['light'].difference_update(on_the_weights)
            new_state['unknown'].difference_update(on_the_weights)

        new_n_states = get_n_states(new_state)
        if new_n_states > 0:

            children_states.append(new_state)
            children_state_counts.append(new_n_states)
            children_entropies.append(get_state_entropy(new_state))
        else:
            children_states.append(None)

    children_probs = (np.array(children_state_counts) / sum(children_state_counts)).tolist()
    new_entropy = np.dot(children_probs, children_entropies)
    return new_entropy, children_states


def create_children(old_node: dict, best_new_states, best_pair, lowest_entropy):
    pair_node = old_node['pair']
    entropy_node = old_node['entropy']
    state_node = old_node['state']

    if pair_node is None:
        pair_node = RegularNode(best_pair)
    else:
        pair_node.add_child(RegularNode(best_pair))

    entropy_node.add_child(RegularNode(lowest_entropy))

    children_states = []
    if best_new_states is None:
        new_node = {
            'pair': pair_node,
            'entropy': entropy_node,
            'state': TernaryNode(None),
        }
        return new_node
    for new_state in best_new_states:
        if new_state is not None:
            children_states.append(TernaryNode(new_state))
        else:
            children_states.append(None)

    state_node.add_children(children_states)

    new_node = {
        'pair': pair_node,
        'entropy': entropy_node,
        'state': state_node,
    }
    return new_node


def create_root_node(state=None, pair=None, entropy=None):
    state_tree = TernaryNode(state)
    pair_tree = RegularNode(pair)
    entropy_tree = RegularNode(entropy.astype(float))
    tree = {
        'pair': pair_tree,
        'entropy': entropy_tree,
        'state': state_tree,
    }
    return tree
