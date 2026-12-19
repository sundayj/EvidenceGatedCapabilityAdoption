"""Prospective sensitivity only. No study inputs, provider, or execution interface."""
import csv
import sys
from math import sqrt

import numpy as np
from scipy.stats import t

SEED = 20261218
DRAWS = 10000
# task SD of C-D, within-arm SD, D success, common difficulty, C success slope
SCENARIOS = {
    "low": (.125, .50, .95, .02, .02),
    "middle": (.25, .75, .90, .04, .05),
    "high": (.50, .75, .80, .08, .10),
}


def estimate(x):
    """Equal weights, six balanced strata, independent task contrasts."""
    n = x.shape[-1]
    blocks = x.reshape(*x.shape[:-1], 6, n // 6)
    se = np.sqrt(blocks.var(axis=-1, ddof=1).mean(axis=-1) / n)
    return x.mean(axis=-1), se


def holm(p):
    order = p.argsort(axis=0)
    ranked = np.take_along_axis(p, order, axis=0)
    passed = np.logical_and.accumulate(ranked <= .05 / np.arange(4, 0, -1)[:, None], axis=0)
    return np.take_along_axis(passed, order.argsort(axis=0), axis=0)


def equivalents(m, se, q):
    return (se > 0) & (abs(m) + q * se < .25)


def saving(tokens, time):
    return ((tokens <= .80) & (time <= 1.10)) | ((time <= .80) & (tokens <= 1.10))


def simulate(name, n, r, draws=DRAWS):
    slope, noise, base, difficulty, shift = SCENARIOS[name]
    assert n % 6 == 0 and n >= 24 and 5 <= r <= 20
    assert 0 < base - difficulty - shift - .05 < base + difficulty + shift < 1
    rng = np.random.default_rng([SEED, list(SCENARIOS).index(name), n, r])
    costs = np.random.default_rng([SEED, list(SCENARIOS).index(name), n, r, 1])
    df = n - 6
    q90, q95 = t.ppf([.95, .975], df)
    counts = {}
    for i in range(0, draws, 500):
        shape = (min(500, draws - i), n)
        # Architecture composites on the 1..5 scale, averaged over r runs.
        def signs():
            return 2 * rng.integers(2, size=shape) - 1
        task = signs()
        a, b, c, d = 3 + .25 * task + noise * (
            2 * rng.binomial(r, .5, size=(4, *shape)) / r - 1)
        c += slope * signs()
        # Same paired draws for true D-C = 0 and +.25. A/B centered with C.
        m, se = estimate(c - d)
        eq = equivalents(m, se, q90)
        contrasts, errors = estimate(np.stack([c - d, b - c, a - b, a - d]))
        for delta, key in [(0, 'null_reject'), (.25, 'detect')]:
            means = contrasts - np.array([delta, 0, 0, delta])[:, None]
            stat = np.divide(abs(means), errors, out=np.zeros_like(means), where=errors > 0)
            flags = holm(2 * t.sf(stat, df))
            counts[key] = counts.get(key, 0) + flags[0].sum()
            if delta:
                counts['material'] = counts.get('material', 0) + (
                    flags[0] & (means[0] <= -.25)).sum()
        # Common task difficulty. Independent runs conditional on task probabilities.
        pd = base + difficulty * task
        pc = pd + shift * signs()
        success_d = rng.binomial(r, pd)
        def noninferior(prob):
            gap, err = estimate((rng.binomial(r, prob) - success_d) / r)
            return (err > 0) & (gap - q95 * err > -.05)
        ok = noninferior(pc)
        # Exact sampling distribution of two paired mean log ratios under
        # Gaussian task and run errors. Residual correlation across costs = .5.
        u, v = costs.normal(size=(2, shape[0])) * sqrt((.2**2 + .5**2 / r) / n)
        time = np.exp(.5*u + sqrt(.75)*v)
        token = np.exp(u)
        for key, event in [('equiv', eq), ('ni', ok), ('both', eq & ok),
                           ('both_save25', eq & ok & saving(.75*token, time)),
                           ('both_save20', eq & ok & saving(.80*token, time)),
                           ('both_save10', eq & ok & saving(.90*token, time)),
                           ('eq_at_margin', equivalents(m - .25, se, q90)),
                           ('ni_at_margin', noninferior(pc - .05))]:
            counts[key] = counts.get(key, 0) + event.sum()
    return dict(scenario=name, tasks=n, repeats=r, runs=4*n*r,
                hours_10min=round(8*n*r/6, 1),
                **{k: round(float(v)/draws, 4) for k, v in counts.items()})


def check():
    x = np.tile([-1., 1., -1., 1.], 6)
    assert np.allclose(estimate(x), (0, sqrt(4 / 3 / 24)))
    assert holm(np.array([[.03], [.01], [.02], [.9]])).ravel().tolist() == [False, True, False, False]
    assert holm(np.array([[.04], [.01], [.015], [.02]])).all()
    assert saving(.8, 1.1) and saving(1.1, .8)
    assert not saving(.79, 1.11) and not saving(.81, .81)
    assert not equivalents(.125, .0625, 2)
    assert not equivalents(0., 0., 2)
    assert simulate('middle', 24, 5, 100) == simulate('middle', 24, 5, 100)


if __name__ == '__main__':
    check()
    writer = None
    for label in SCENARIOS:
        for tasks in (24, 48, 72, 96):
            for repeats in (5, 10, 20):
                row = simulate(label, tasks, repeats)
                if writer is None:
                    writer = csv.DictWriter(sys.stdout, fieldnames=list(row), lineterminator='\n')
                    writer.writeheader()
                writer.writerow(row)
