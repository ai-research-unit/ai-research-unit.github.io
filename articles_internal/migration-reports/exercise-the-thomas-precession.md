# exercise-the-thomas-precession

Class A, both files: one rate, printed as an input and as a result.

## Values

| where | printed | replaced by | arithmetic |
|---|---|---|---|
| article, problem 3 (b) | $0.6\ \mathrm{s^{-1}}$ | $8.11\times10^{-44}$ | $0.6/t_P=0.6\times1.351\,385\times10^{-43}=8.108\times10^{-44}$ |
| article, boxed result | $0.694444\times0.6=0.4166667$ rad per unit lab time | $0.694444\times8.11\times10^{-44}=5.63\times10^{-44}$ | $0.694\,444\times8.108\times10^{-44}=5.630\times10^{-44}$ |
| article, parent's formula (4) | $c\,\theta_W/dr'_t=0.41666667\ \mathrm{rad\,s^{-1}}$ | $\theta_W/dr'_t=5.63\times10^{-44}$ | the same rate; $c=1$ |
| mirror, line 66 | the same three | the same three | same |

**A rate is divided by $t_P$, not multiplied.** $0.6\ \mathrm{s^{-1}}$ is a frequency; the Planck-time entry
$7.399\,816\times10^{42}$ is for a *time*. The two directions are reciprocal, and the check is the page's own product:
$0.694\,444\times8.108\times10^{-44}=5.630\times10^{-44}$ is the boxed result to the printed digits.

**$\mathrm{rad\,s^{-1}}$ loses the radian and keeps the rate.** The radian is a ratio of two lengths, so it goes with
no arithmetic; "per unit lab time" also goes, because in Planck units the rate *is* dimensionless — the temporal slot
and the second are the same object ($t'=r'_t$).

## Constants replaced

$c$ in $c\,\theta_W/dr'_t$: the display now reads $\theta_W/dr'_t$, which is the same statement at $c=1$.

## What was left

$v=0.6c$, $\gamma=1.25$, $\gamma^2/(\gamma+1)=0.694444$, the sign, the axis $-\vec e_z$, and problem 4's
$-2\pi(\gamma-1)$ and $-\tfrac12v^2/c^2$ — every one of them is a ratio already.

Sweep: nine zeros in both; sentence `once` in the article and `absent` in the mirror (the mirror's own numbers do not
trip the Planck-scale trigger). Gate: 0 hard.
