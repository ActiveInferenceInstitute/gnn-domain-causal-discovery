# Exploratory sensitivity to a second assumption

This exercise reuses the 512 recorded labels for each study. We chose the alternative settings after the original analyses. These comparisons give no new independent replication or empirical validation. All parameters outside the two named controls remain at their registered stress values. Each row reports the average paired gain and its standard error. Positive gain favors the proposal. The interaction is the change in gain from the first row to the last under the alternative assumption minus the same change under the original assumption. We form both differences within each label before taking their mean and standard error.

Run from a trusted domain checkout with Python 3.14 or 3.15. Each command replays both contexts, compares the two original endpoint ledgers exactly and checks the complete exploratory output.

```sh
python3.15 -I -B exploratory/sensitivity.py . primary --check exploratory/primary.json
python3.15 -I -B exploratory/sensitivity.py . second --check exploratory/second.json
python3.15 -I -B exploratory/test_sensitivity.py
```

The diagnostic counts exact changes in generated state, released observation, the pair of complete policy outputs, the pair of scores and the oriented gain. A policy output may include probabilities, timing or an internal record alongside a physical decision. A matched label reuses the random stream, while a changed generator parameter can change which events consume it. The two contexts share labels, so subtracting marginal standard errors is invalid. The tables are descriptive. We made no correction for inspecting multiple cells.

## Study I

Does calibrating assumed compliance change the value of a better audit?

The proposal `audit_conditioned` competes with `marginal_readout`. Gain is measured in graph misclassification loss per campaign. The two columns vary `model_compliance`.

| `accuracy` | Original 0.62, gain (SE) | Alternative 0.22, gain (SE) |
| --- | --- | --- |
| 0.58 | -0.017578 (0.016913) | -0.025391 (0.021829) |
| 0.67 | -0.033203 (0.018385) | -0.025391 (0.023838) |
| 0.76 | 0.021484 (0.017351) | 0.042969 (0.021863) |
| 0.85 | 0.037109 (0.019383) | 0.060547 (0.022216) |
| 0.94 | 0.089844 (0.019341) | 0.091797 (0.022689) |

The original endpoint change was 0.10742 (0.025572). The alternative change was 0.11719 (0.030095). Their paired interaction was **0.0097656 (0.027989)** in the same units.

| Original context, first versus last row | Generated state | Observation | Policy output | Score | Gain | Strict preference reversal |
| --- | --- | --- | --- | --- | --- | --- |
| Labels changed out of 512 | 512 | 512 | 512 | 291 | 162 | 5 |

Better audit accuracy first lowers and then raises the advantage of conditioning on compliance. Both settings cross from negative to positive between 0.67 and 0.76. A changed posterior can preserve the final graph choice, so the posterior record alone overstates decision sensitivity.

[Machine-readable grid](primary.json) · [Original protocol](../studies/primary/protocol.json) · [Source model](../studies/primary/operators.py) · [Independent generator and scoring](../studies/primary/validation.py)

## Study II

Does a stronger encouragement contrast change sensitivity to outcome confounding?

The proposal `assignment_instrument` competes with `as_treated`. Gain is measured in squared effect error per sample. The two columns vary `first_stage`.

| `outcome_confounding` | Original 0.12, gain (SE) | Alternative 0.22, gain (SE) |
| --- | --- | --- |
| 0.72 | 0.25145 (0.0030599) | 0.27302 (0.0024043) |
| 0.54 | 0.11969 (0.0031618) | 0.14533 (0.0022919) |
| 0.36 | 0.025077 (0.0031949) | 0.054517 (0.00199) |
| 0.18 | -0.029779 (0.0031571) | -0.0031 (0.0019569) |
| 0.0 | -0.050039 (0.0033888) | -0.02047 (0.0015805) |

The original endpoint change was -0.30149 (0.0044117). The alternative change was -0.29349 (0.0025549). Their paired interaction was **0.007996 (0.0038957)** in the same units.

| Original context, first versus last row | Generated state | Observation | Policy output | Score | Gain | Strict preference reversal |
| --- | --- | --- | --- | --- | --- | --- |
| Labels changed out of 512 | 512 | 512 | 512 | 512 | 512 | 475 |

Reducing outcome confounding moves the advantage of the assignment instrument through zero even with stronger encouragement. In the original context, 475 labels reverse the better estimator between endpoints. The greater variance of an instrumental estimate matters when confounding bias is small.

[Machine-readable grid](second.json) · [Original protocol](../studies/second/protocol.json) · [Source model](../studies/second/operators.py) · [Independent generator and scoring](../studies/second/validation.py)
