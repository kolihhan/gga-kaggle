import csv
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from minatar import Environment

GAMES = ("asterix", "breakout", "freeway", "seaquest")
ORDERS = ((0, 1, 3, 2), (1, 2, 0, 3), (2, 3, 1, 0), (3, 0, 2, 1))
SEEDS = range(13001, 13033)
CAP = 1500
TRAIN_TICKS = 12000


def environment(game, seed):
    env = Environment(game, sticky_action_prob=0)
    assert env.state_shape()[:2] == [10, 10]
    assert env.env.action_map == ["n", "l", "u", "r", "d", "f"]
    env.seed(seed)
    env.reset()
    return env, np.array(sorted(env.minimal_action_set()))


def features(env):
    return np.append(env.state().any(axis=2).ravel(), True)


def train(game, initial):
    env, actions = environment(game, 607)
    rng = np.random.default_rng(607)
    w = np.zeros((6, 101)) if initial is None else initial.copy()
    x = features(env)
    age = 0
    for tick in range(TRAIN_TICKS):
        if rng.random() < 1 - .95 * tick / (TRAIN_TICKS - 1):
            action = rng.choice(actions)
        else:
            action = actions[(w[actions] @ x).argmax()]
        reward, done = env.act(action)
        y = features(env)
        age += 1
        q = w[action] @ x
        target = reward if done or age == CAP else reward + .99 * (w[actions] @ y).max()
        w[action, x] += .10 * (target - q) / x.sum()
        if done or age == CAP:
            env.reset()
            y = features(env)
            age = 0
        x = y
    return w


def evaluate(game, seed, w):
    env, actions = environment(game, seed)
    scores = w[actions]
    trace = hashlib.sha256()
    total = 0
    for tick in range(1, CAP + 1):
        x = features(env)
        action = actions[(scores @ x).argmax()]
        reward, done = env.act(action)
        total += reward
        trace.update(x.tobytes())
        trace.update(bytes([action, reward, done]))
        if done:
            break
    return total, tick, done, trace.hexdigest()


def run():
    start = time.perf_counter()
    verified = {}
    with open("aa.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["order", "game", "weight_sha256", "matched_evaluations", "evaluation_count"])
        for order_id, order in enumerate(ORDERS, start=1):
            for game in (GAMES[i] for i in order):
                first, second = train(game, None), train(game, None)
                assert first.tobytes() == second.tobytes()
                a = [evaluate(game, seed, first) for seed in SEEDS]
                aa = [evaluate(game, seed, second) for seed in SEEDS]
                assert a == aa
                verified[order_id, game] = first, a
                writer.writerow([order_id, game, hashlib.sha256(first.tobytes()).hexdigest(), len(a), len(aa)])
    with open("pairs.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["order", "position", "previous", "game", "seed",
                         "A_score", "A_ticks", "A_terminal", "B_score", "B_ticks", "B_terminal"])
        for order_id, order in enumerate(ORDERS, start=1):
            w = previous = None
            for position, game in enumerate((GAMES[i] for i in order), start=1):
                w = train(game, w)
                a_weights, a = verified[order_id, game]
                b = [evaluate(game, seed, w) for seed in SEEDS]
                if position == 1:
                    assert a == b and w.tobytes() == a_weights.tobytes()
                for seed, left, right in zip(SEEDS, a, b):
                    writer.writerow([order_id, position, previous, game, seed, *left[:3], *right[:3]])
                previous = game
    print(json.dumps(dict(run="GGA-MINATAR-TRANSFER-1213", elapsed_s=time.perf_counter()-start,
                          protocol_sha256=hashlib.sha256(Path("protocol.md").read_bytes()).hexdigest(),
                          script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          numpy=np.__version__)), flush=True)


if __name__ == "__main__":
    run()
