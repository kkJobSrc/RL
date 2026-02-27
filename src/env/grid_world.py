import numpy as np

class grid_world:
    action_space    = [0, 1, 2, 3]
    action_mean_map = {0:"UP", 1:"DOWN", 3:"RIGHT", 4:"LEFT"}
    action_move     = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    reward_map = np.array([[0, 0,    0,  1]
                           [0, None, 0,  0] 
                           [0, 0,    0, -1]])

    state_gole =  (3, 0)
    state_wall =  (1, 1)
    state_start = (0, 2) 

    def __init__(self, *args, **kwargs):
        self.agent_state = self.state_start
        
    @property
    def width(self):
        return (self.reward_map.shape[0])

    @property
    def height(self):
        return (self.reward_map.shape[1])

    @property
    def shape(self):
        return (self.reward_map.shape)


    def get_action_space(self):
        return (self.reward_map.shape)

    def get_available_states(self):
        for _x in range(self.width):
            for _y in range(self.height):
                yield(_x, _y)

    def update_state(self, state, action):
        _move  = self.action_move[action]
        _updated_state = state + _move

        # cours out
        if _updated_state[0] < 0 or self.width < _updated_state[0]:
           return state

        # cours out
        if _updated_state[1] < 0 or self.height < _updated_state[1]:
            return state

        # collision wall
        if _updated_state == self.state_wall:
            return state

        # next state is aviable
        return _updated_state

    def get_reward(self, action, state, next_state):
        return self.reward_map[next_state]