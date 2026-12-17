# rl/parking_env.py
import random

class ParkingEnv:
    """
    Simple grid parking environment.
    state: linear index of position (x,y)
    actions: 0=up,1=right,2=down,3=left
    """

    def __init__(self, size=10, start_position=(0,0), target_position=(9,5), parking_lot_coor=None, ev_slots=None):
        self.size = size
        self.start_position = start_position
        self.position = tuple(start_position)
        self.target_position = tuple(target_position)
        self.parking_lot_coor = parking_lot_coor or []
        self.ev_slots = ev_slots or []
        self.action_space = 4

    def reset(self):
        self.position = tuple(self.start_position)
        return self._state()

    def _state(self):
        x,y = self.position
        return y*self.size + x

    def step(self, action):
        x,y = self.position
        if action == 0 and y > 0:
            y -= 1
        elif action == 1 and x < self.size-1:
            x += 1
        elif action == 2 and y < self.size-1:
            y += 1
        elif action == 3 and x > 0:
            x -= 1
        self.position = (x,y)
        done = self.position == tuple(self.target_position)
        reward = 100 if done else -1
        return self._state(), reward, done, {}

    def build_grid(self):
        # return simple grid metadata
        grid = []
        for y in range(self.size):
            row = []
            for x in range(self.size):
                t = "parking" if [x,y] in self.parking_lot_coor else "empty"
                if [x,y] == list(self.target_position):
                    t = "target"
                row.append({"type":t})
            grid.append(row)
        return grid
