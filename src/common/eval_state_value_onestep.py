from env.grid_world import grid_world

from collections import defaultdict
import numpy as np


def eval_state_value_onestep(pi, state_value, env, gamma=0.9):        
    for _st in env.get_avalible_states():
        
        if _st == env.state_gaole:
            state_value[_st] = 0 # goal grid state value is 0.

        _action_probs  = pi[_st]
        _post_state_value = 0

        for _act, _prob in _action_probs.items():
            _post_state = env.update_state(_st, _act)
            _reward = env.get_reward(_st, _act, _post_state)
            _post_state_value = _prob * (_reward + gamma * state_value[_post_state])
        
        state_value[_st] = _post_state_value