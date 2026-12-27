# Dice Re-roll Strategy

You roll a fair die up to 3 times. After each roll you either keep the number
or give it up and roll again. The last roll must be kept.
**When should you stop?**

## Method

Let $V_n$ be the optimal expected score with $n$ rolls left:

$$V_1 = 3.5, \qquad V_n = \mathbb{E}[\max(X, V_{n-1})]$$

Keep the current roll only if it beats $V_{n-1}$, the value of continuing.

With 3 rolls:
- 1st roll: keep 5 or 6
- 2nd roll: keep 4, 5 or 6
- 3rd roll: keep anything

## Results

Each strategy was simulated for 100,000 games.

| Strategy | Theory | Simulation |
|---|---|---|
| Never stop early | 3.500 | 3.506 |
| Stop early only on 6 | 4.264 | 4.271 |
| Stop early on 5 or 6 | 4.611 | 4.614 |
| Optimal | 4.667 | 4.666 |

The simulations agree with the theory.

"Stop early on 5 or 6" differs from the optimal strategy only when the second
roll is a 4. This happens with probability 4/6 × 1/6 and costs 0.5 points,
so the expected loss is 1/18.

## Run

```
python3 dice.py
```
