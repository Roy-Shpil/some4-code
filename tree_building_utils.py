import numpy as np

def get_child_node(node, i):
    child_node = {
        'pair': node['pair'].children[-1],
        'entropy': node['entropy'].children[-1],
        'state': node['state'].children[i]
    }
    return child_node


def num_children(node):
    return len(node['state'].children)


def state_is_possible(node, i):
    return node['state'].children[i] is not None


def get_options_from_state(state_node):
    if state_node is None:
        return 0
    state_dict = state_node.value
    return len(state_dict['light']) + len(state_dict['heavy']) + 2 * len(state_dict['unknown'])

def get_state_entropy(state: dict) -> float:
    n_states = get_n_states(state)
    entropy = np.log2(n_states).astype(float)
    return entropy


def get_n_states(state: dict) -> int:
    return int(len(state['light']) + len(state['heavy']) + len(state['unknown']) * 2)