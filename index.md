---
abstract: |
  Replace this with your abstract. It is lifted into the site, the PDF cover page and the Zenodo
  deposit.
---

# A Starter Paper

## Introduction

A simple learner keeps an estimate $V$ of the reward it expects, and moves it toward each new reward $r_t$ by a fraction $\alpha$, the learning rate:

```{math}
:label: eq-update
V_{t+1} = V_t + \alpha \, (r_t - V_t)
```

Learning can also speed up by transfer between related tasks [@doi:10.5281/zenodo.15126384].

## Results

[](#fig-learning-curves) shows $V$ for three learning rates on the same rewards, which are 1 with probability 0.7. A small $\alpha$ is slow but steady; a large one is fast but follows every reward.

:::{figure} learning-curves.png
:label: fig-learning-curves
$V$ over 100 trials for three learning rates. The dashed line is the expected reward.
:::

With a constant reward of 1 and $V_0 = 0$, Equation [](#eq-update) gives $V_t = 1 - (1 - \alpha)^t$. On the website, move the slider in [](#fig-closed-form) to change $\alpha$.

:::{figure} #fig-alpha
:label: fig-closed-form
$V$ over trials for a constant reward of 1.
:::
