
from eval_state_value_onestep import eval_state_value_onestep

def eval_policy(pi,state_value, env, gamma, threshold=0.001):
    while True:
        _pre_state_value = state_value.copy()
        state_value = eval_state_value_onestep(pi, state_value, env, gamma)

        _delta = 0 
        for _st in state_value.keys():
           _diff =  abs(state_value[_st] - _pre_state_value[_st])
           
           if _delta < _diff:
               _delta = _diff

        if _delta <  threshold:
            break
    return state_value