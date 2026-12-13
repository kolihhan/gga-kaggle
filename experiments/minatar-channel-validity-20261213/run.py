import csv
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from minatar import Environment

GAMES = ("asterix", "breakout", "freeway", "seaquest")
TRAIN_SEEDS = (701, 709, 719)
SEEDS = range(14001, 14033)
CAP = 1500
TRAIN_TICKS = 12000


def environment(game, seed):
    env = Environment(game, sticky_action_prob=0)
    assert env.state_shape()[:2] == [10, 10]
    assert env.env.action_map == ["n", "l", "u", "r", "d", "f"]
    env.seed(seed)
    env.reset()
    return env, np.array(sorted(env.minimal_action_set()))


def features(env, channels):
    state = env.state()
    assert state.shape[2] <= 10
    x = np.zeros((10, 10, 10))
    if channels:
        counts = np.maximum(1, state.sum(axis=2, keepdims=True))
        x[:, :, :state.shape[2]] = state / np.sqrt(counts)
    else:
        x[:, :, 0] = state.any(axis=2)
    return np.append(x.ravel(), 1.)


def train(game, seed, channels):
    env, actions = environment(game, seed)
    rng = np.random.default_rng(seed)
    w = np.zeros((6, 1001))
    x = features(env, channels)
    age = 0
    for tick in range(TRAIN_TICKS):
        if rng.random() < 1 - .95 * tick / (TRAIN_TICKS - 1):
            action = rng.choice(actions)
        else:
            action = actions[(w[actions] @ x).argmax()]
        reward, done = env.act(action)
        y = features(env, channels)
        age += 1
        q = w[action] @ x
        target = reward if done or age == CAP else reward + .99 * (w[actions] @ y).max()
        w[action] += (.10 * (target - q) / (x @ x)) * x
        if done or age == CAP:
            env.reset()
            y = features(env, channels)
            age = 0
        x = y
    return w


def evaluate(game, seed, w, channels):
    env, actions = environment(game, seed)
    scores = w[actions]
    trace = hashlib.sha256()
    total = 0
    for tick in range(1, CAP + 1):
        x = features(env, channels)
        action = actions[(scores @ x).argmax()]
        reward, done = env.act(action)
        total += reward
        trace.update(x.tobytes())
        trace.update(bytes([action, reward, done]))
        if done:
            break
    return total, tick, done, trace.hexdigest()


def run():
    begin = time.perf_counter()
    verified = {}
    with open("aa.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["game", "train_seed", "weight_sha256", "matched_evaluations"])
        for game in GAMES:
            for seed in TRAIN_SEEDS:
                first, second = train(game, seed, False), train(game, seed, False)
                assert first.tobytes() == second.tobytes()
                a = [evaluate(game, start, first, False) for start in SEEDS]
                aa = [evaluate(game, start, second, False) for start in SEEDS]
                assert a == aa
                verified[game, seed] = a
                writer.writerow([game, seed, hashlib.sha256(first.tobytes()).hexdigest(), len(a)])
    aa_elapsed = time.perf_counter() - begin
    with open("pairs.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["game", "train_seed", "seed",
                         "A_score", "A_ticks", "A_terminal", "B_score", "B_ticks", "B_terminal"])
        for game in GAMES:
            for seed in TRAIN_SEEDS:
                w = train(game, seed, True)
                for start, a in zip(SEEDS, verified[game, seed]):
                    b = evaluate(game, start, w, True)
                    writer.writerow([game, seed, start, *a[:3], *b[:3]])
    print(json.dumps(dict(run="GGA-MINATAR-CHANNEL-VALIDITY-1213",
                          aa_elapsed_s=aa_elapsed, elapsed_s=time.perf_counter()-begin,
                          protocol_sha256=hashlib.sha256(Path("protocol.md").read_bytes()).hexdigest(),
                          script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          numpy=np.__version__)))


if __name__ == "__main__":
    run()
