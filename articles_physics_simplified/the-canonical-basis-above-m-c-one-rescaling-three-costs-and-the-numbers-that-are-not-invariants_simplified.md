# __The Canonical Basis Above $M_{\mathrm{VR}}$: One Rescaling, Three Costs and the Numbers That Are Not Invariants (simplified)__

----> <a href="../articles_physics/the-canonical-basis-above-m-c-one-rescaling-three-costs-and-the-numbers-that-are-not-invariants.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One shift of the trace mode, $\Xi\to\Xi+b(\operatorname{tr}\Xi)\mathbb{1}$, leaves the traceless part fixed and rescales the trace by $1+4b$, and it moves exactly three things — the scalar kinetic term, the potential and one of the two Yukawa matrices — while the count of structures never moves, so the numbers that move are coordinates and not invariants.

## The Load-Bearing Ideas

### 1. The shift, and why anything that moves was never physical

$$
\Xi=\Xi_0+\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb{1},\qquad \operatorname{tr}\Xi_0=0,\qquad \operatorname{tr}\Xi\longrightarrow(1+4b)\operatorname{tr}\Xi .
$$

$\Xi_0$ (the traceless part) is unchanged; the redefinition is invertible for $1+4b\ne0$ and changes no path integral, so anything that moves was never physical and only its count survives.

### 2. The first cost: the kinetic coefficient

$$
\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)=\operatorname{tr}(D_{\imath}\Xi_0)^{\dagger}(D_{\imath}\Xi_0)+\tfrac14\bigl(\partial_{\imath}\operatorname{tr}\Xi\bigr)^2,
$$

with no cross term, because $\operatorname{tr}(D\Xi_0)^{\dagger}=0$. A general kinetic term adds $c\,(\partial\operatorname{tr}\Xi)^2$, so the total $\tfrac14+c$ scales as $(1+4b)^2(\tfrac14+c)$: $c$ is removable, and canonical normalisation sets $1+4b=(1+4c)^{-1/2}$.

### 3. The second cost: the potential, where four couplings move differently

$$
\operatorname{tr}\Xi^2=\operatorname{tr}\Xi_0^2+\tfrac14s^2,\qquad s\equiv\operatorname{tr}\Xi,
$$

$\mu_{\Xi}$ (the coefficient of $\operatorname{tr}\Xi_0^2$) fixed while the trace mass $\mu_{\Xi}+4\mu_s$ is not; and

$$
\operatorname{tr}\Xi^4=\operatorname{tr}\Xi_0^4+s\operatorname{tr}\Xi_0^3+\tfrac38s^2\operatorname{tr}\Xi_0^2+\tfrac{1}{64}s^4,
$$

so the four pieces scale as $(1+4b)^{0,1,2,4}$: one shift moves four couplings, and their number stays four because one parameter cannot collapse four directions.

### 4. The third cost: the Yukawa matrices

$$
\bar\xi_{\alpha}\Xi\,\xi_{\beta}=\bar\xi_{\alpha}\Xi_0\,\xi_{\beta}+\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\bar\xi_{\alpha}\xi_{\beta},\qquad y\longrightarrow y,\qquad y'\longrightarrow\frac{y'}{1+4b},\qquad \frac{y'}{y}\longrightarrow\frac{1}{1+4b}\,\frac{y'}{y}.
$$

The ratio moves; the pair's eight numbers stay eight, and $y$'s spectrum alone is invariant.

### 5. What moves, and what the count does

| object | under the shift |
|---|---|
| the eleven rows | unchanged |
| $\Xi_0$, $\operatorname{tr}\Xi_0^2$ | fixed |
| $\operatorname{tr}\Xi$ | $\times(1+4b)$ |
| kinetic coefficient | $\times(1+4b)^2$ |
| trace mass $\mu_{\Xi}+4\mu_s$ | moves |
| the four $\lambda$'s | move, each differently |
| $y$ | fixed |
| $y'$ | $\times(1+4b)^{-1}$ |

Anything built on $\Xi_0$ is invariant and anything touching the trace is not; the count never moves, a coordinate change being no change in the invariant ring.

### 6. The declared zeros are basis statements

$$
\operatorname{tr}\Xi^3=\operatorname{tr}\Xi_0^3+\tfrac34s\operatorname{tr}\Xi_0^2+\tfrac{1}{16}s^3 .
$$

A basis with no cubic is not a basis with no cubic after a trace shift, so "declared zero" means zero in the canonical basis: a reader who shifts and finds a cubic has changed coordinates, not found an error.

## Five-Sentence Summary

1. One shift $\Xi\to\Xi+b(\operatorname{tr}\Xi)\mathbb{1}$ fixes the traceless part and rescales the trace by $1+4b$, invertibly and with no change to any path integral.
2. It multiplies the kinetic coefficient $\tfrac14+c$ by $(1+4b)^2$, so canonical normalisation sets $1+4b=(1+4c)^{-1/2}$.
3. It moves the trace mass $\mu_{\Xi}+4\mu_s$ and the four quartic couplings with powers $(1+4b)^{0,1,2,4}$, keeping their number at four.
4. It fixes $y$ and divides $y'$ by $1+4b$, so the ratio $y'/y$ moves while the pair's eight numbers and $y$'s spectrum do not.
5. The eleven rows are the same in every basis, and the declared zeros hold only in the canonical one, where a trace shift would turn on a cubic and a second kinetic term.

## One-Sentence Version

The canonical basis is a choice of $b$ removing the second scalar kinetic term, priced by moving the kinetic coefficient, the trace mass, the four quartics and $y'$, while the count and everything built on the traceless part stay put.

## What This Simplification Omits

- The census framing, the checks list, the summary, and the notation table and further reading.
