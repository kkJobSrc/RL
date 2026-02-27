from src.common.eval_policy import eval_policy
from src.env.grid_world import grid_world

from collections import defaultdict


    
env = grid_world()
state_value = defaultdict(lambda: 0)
pi = defaultdict(lambda: {0:0.25, 1:0.25, 2:0.25, 3:0.25})
gamma = 0.9

state_value = eval_policy(pi,state_value,env,gamma)
print(state_value)