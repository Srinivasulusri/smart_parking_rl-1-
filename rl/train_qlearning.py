# rl/train_qlearning.py
import numpy as np
import random

def train_qlearning(env, episodes=600, alpha=0.7, gamma=0.95, epsilon=0.2):
    n_states = env.size * env.size
    n_actions = env.action_space
    Q = np.zeros((n_states, n_actions))
    rewards = []
    for ep in range(episodes):
        state = env.reset()
        total_r = 0
        done = False
        steps = 0
        while not done and steps < 500:
            if random.random() < epsilon:
                action = random.randint(0, n_actions-1)
            else:
                action = int(np.argmax(Q[state]))
            next_state, reward, done, _ = env.step(action)
            Q[state, action] = Q[state, action] + alpha * (reward + gamma * np.max(Q[next_state]) - Q[state, action])
            state = next_state
            total_r += reward
            steps += 1
        rewards.append(total_r)
    return Q, rewards
