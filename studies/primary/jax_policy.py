"""Primary-study decision policies. Only the GNN observation branch reaches these kernels."""

from itertools import product

import jax

from jax import lax

import jax.numpy as jnp

import numpy as np

jax.config.update("jax_enable_x64", True)

def _batch(fn, *values):
    arrays = jax.jit(jax.vmap(fn))(*(jnp.asarray(v) for v in values))
    return jax.tree.map(lambda v: np.asarray(v).tolist(), arrays)

def causal(rows, p, proposed):
    reports = [[[r["audit"], r["readout"]] for r in o["readouts"]] for o in rows]

    def infer(x):
        compliance = p["model_compliance"]
        quality = p["model_accuracy"]
        sensitivity = jnp.where(x[:, 0], quality, 1 - quality)
        numerator = compliance * sensitivity
        total = numerator + (1 - compliance) * (1 - sensitivity)
        conditional = jnp.where(total > 0, numerator / jnp.where(total > 0, total, 1), compliance)
        signal = 2 * p["strength"] * (conditional if proposed else compliance)
        return jax.nn.sigmoid(jnp.log1p(jnp.where(x[:, 1], signal, -signal)).sum())

    return [dict(probability=x, predict_fork=x >= 0.5) for x in _batch(infer, reports)]

KERNELS = {"causal-discovery": causal}
