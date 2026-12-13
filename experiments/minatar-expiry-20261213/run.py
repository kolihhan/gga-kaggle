import hashlib
import json
import time
from importlib.metadata import version
from pathlib import Path

import numpy as np
from minatar import Environment

GAMES = ("asterix", "breakout", "freeway", "seaquest")
TRAIN = (31, 37, 43)
STARTS = range(12001, 12033)
CAP = 1500


def features(env):
    return np.append(env.state().reshape(-1), True)


def train(game, seed):
    env = Environment(game, sticky_action_prob=0)
    env.seed(seed)
    rng = np.random.default_rng(seed)
    env.reset()
    actions = env.minimal_action_set()
    x = features(env)
    w = np.zeros((len(actions), len(x)))
    age = 0
    for tick in range(30000):
        q = w @ x
        a = rng.integers(len(actions)) if rng.random() < 1 - .95 * tick / 29999 else q.argmax()
        reward, done = env.act(actions[a])
        y = features(env)
        target = reward if done else reward + .99 * max(w @ y)
        w[a, x] += .10 * (target - q[a]) / x.sum()
        age += 1
        if done or age == CAP:
            env.reset()
            y = features(env)
            age = 0
        x = y
    w.flags.writeable = False
    return w


def episode(game, seed, w, drop):
    env = Environment(game, sticky_action_prob=0)
    env.seed(seed)
    env.reset()
    actions = env.minimal_action_set()
    delays = np.random.default_rng([1213, seed]).choice([0, 1, 3], CAP, p=[.5, .2, .3])
    pending = {}
    rewards = []
    digest = hashlib.sha256()
    expired = replaced = 0
    for tick, delay in enumerate(delays):
        x = features(env)
        pending[tick + delay] = (tick, x)
        action = 0
        if tick in pending:
            captured, obs = pending.pop(tick)
            action = actions[(w @ obs).argmax()]
            if tick - captured > 1:
                expired += 1
                if drop:
                    replaced += action != 0
                    action = 0
        digest.update(x.tobytes())
        r, done = env.act(action)
        rewards.append(int(r))
        digest.update(bytes([action, int(done)]))
        if done:
            break
    return dict(rewards=rewards, score=sum(rewards), ticks=len(rewards), terminal=bool(done),
                expired=expired, replaced=replaced, trace=digest.hexdigest())


def emit(**row):
    print(json.dumps(row), flush=True)


def main():
    started = time.perf_counter()
    emit(stage="start", run="GGA-MINATAR-EXPIRY-1213", minatar=version("minatar"),
         numpy=np.__version__, protocol_sha256=hashlib.sha256(Path("protocol.md").read_bytes()).hexdigest(),
         code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    frozen = {}
    for game in GAMES:
        w = train(game, TRAIN[0])
        frozen[game] = w
        for seed in list(STARTS)[:10]:
            a = episode(game, seed, w, False)
            aa = episode(game, seed, w, False)
            emit(stage="AA", game=game, seed=seed, identical=a == aa, **{k:v for k,v in a.items() if k != "rewards"})
            assert a == aa
    for game in GAMES:
        for model_seed in TRAIN:
            w = frozen[game] if model_seed == TRAIN[0] else train(game, model_seed)
            np.save(f"{game}-{model_seed}.npy", w)
            emit(stage="policy", game=game, model_seed=model_seed, sha256=hashlib.sha256(w.tobytes()).hexdigest())
            for seed in STARTS:
                a = episode(game, seed, w, False)
                b = episode(game, seed, w, True)
                overlap = min(a["ticks"], b["ticks"])
                shared = sum(b["rewards"][:overlap]) - sum(a["rewards"][:overlap])
                delta = b["score"] - a["score"]
                del a["rewards"], b["rewards"]
                emit(stage="AB", game=game, model_seed=model_seed, seed=seed, A=a, B=b,
                     delta=delta, shared_delta=shared, tail_delta=delta-shared)
    emit(stage="complete", elapsed_s=time.perf_counter() - started)


if __name__ == "__main__":
    main()
