"""Pure, batched JAX policies. Kernels consume only observations and disclosed parameters."""

from itertools import product

import jax

import jax.numpy as jnp

from jax import lax

jax.config.update("jax_enable_x64", True)

def as_float(x):
    return jnp.asarray(x, dtype=jnp.float64)

def batched(fn, *inputs):
    """Map observations over the seed axis, holding policy settings fixed."""
    values = jax.jit(jax.vmap(fn))(*inputs)
    return jax.device_get(values).tolist()

def causal(rows, p, proposed):
    def contrast(group, values):
        n = jnp.sum(group)
        m = group.size - n
        high = jnp.sum(group * values) / jnp.maximum(n, 1)
        low = jnp.sum((1.0 - group) * values) / jnp.maximum(m, 1)
        return jnp.where((n > 0) & (m > 0), high - low, 0.0)

    def policy(sample):
        z, d, y = sample.T
        if not proposed:
            return contrast(d, y)
        # Balanced assignment permits an exact comparison on counts.
        from fractions import Fraction
        cut = Fraction(str(p["min_first_stage"]))
        signs = (2 * z - 1).astype(jnp.int64)
        gap = jnp.sum(signs * d.astype(jnp.int64))
        admitted = (gap > 0) & (gap * cut.denominator >= cut.numerator * p["per_arm"])
        ratio = jnp.sum(signs * y.astype(jnp.int64)) / jnp.where(admitted, gap, 1)
        return jnp.where(admitted, jnp.clip(ratio, -1.0, 1.0), 0.0)

    return [{"estimate": v} for v in batched(policy, as_float([o["sample"] for o in rows]))]

KERNELS = {"causal-discovery": causal}
