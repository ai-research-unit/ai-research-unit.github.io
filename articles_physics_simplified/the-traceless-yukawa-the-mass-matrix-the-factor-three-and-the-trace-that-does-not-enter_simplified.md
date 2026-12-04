# __The Traceless Yukawa: The Mass Matrix, the Factor Three and the Trace That Does Not Enter (simplified)__

----> <a href="../articles_physics/the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The case's fermion mass matrix is $\mathbb M=y\Xi_{0}$, the traceless part of the scalar times $y$. On the reference direction $\Xi=t\mathbb 1+vD$ the trace coordinate cancels, and $\mathbb M=yvD$ with eigenvalues $-3yv$ and $+yv$ three times: signed ratio $-3$, physical ratio $3$, traceless at every point of field space. The tie $y'=\tfrac14y$ restores the trace and gives $\kappa=(\tau-3)/(\tau+1)$; the printed row and that formula cannot both be right.

## The Load-Bearing Ideas

### 1. The projector removes the trace

$$
\Xi_{0}=\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
\operatorname{tr}\Xi_{0}=0,
\qquad
(\Xi_{0})_{0}=\Xi_{0}.
$$

Fifteen real directions survive and the identity direction leaves. On $\Xi=t\mathbb 1+vD$ with $D=\operatorname{diag}(-3,1,1,1)$,

$$
\Xi_{0}=\bigl(t\mathbb 1+vD\bigr)-t\mathbb 1=vD .
$$

The cancellation is exact: it is not a limit in $t/v$ and it holds for every $t$.

### 2. The eigenvalues

$$
\mathbb M=yvD=yv\operatorname{diag}(-3,1,1,1),
\qquad
\operatorname{eig}\mathbb M=\bigl(-3yv,\;+yv,\;+yv,\;+yv\bigr).
$$

Signed ratio $-3$; physical masses $3\lvert y\rvert v$ and $\lvert y\rvert v$, ratio $3$. The lepton sign is a chiral phase and is removable. The ratio is independent of $t$ (the projector) and of $y$ (a common factor).

### 3. The factor three is a trace condition

If $M=\operatorname{diag}(a,b,b,b)$ is traceless, then $a+3b=0$, so $a/b=-3$ for every $b\neq0$. The factor is what tracelessness does when one line is distinguished and three are equal. It is not imported from the potential or from the coupling.

What the lemma does not say is why the three quark lines are degenerate: that is a property of the direction $D$, not of the trace condition.

### 4. Tracelessness is a spectral statement

The four signed eigenvalues sum to zero, so no direction gives four equal nonzero masses. It does not say the masses are equal, and it does not say they vanish. A vanishing trace is not a vanishing matrix.

### 5. The tie, and where the trace enters

At $y'=\tfrac14y$ (census normalization) the two rows combine:

$$
y\,\bar\xi\,\Xi_{0}\,\xi+\tfrac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi
=y\,\bar\xi\,\Xi\,\xi,
\qquad
\mathbb M_{\mathrm{tie}}=y\operatorname{diag}(t-3v,\;t+v,\;t+v,\;t+v).
$$

Its signed ratio is

$$
\kappa=\frac{t-3v}{t+v}=\frac{\tau-3}{\tau+1},
\qquad
\tau=\frac{t}{v},
$$

and it moves with the trace. It equals $-3$ at $\tau=0$ and has magnitude $3$ at $\tau=-3$, and those are the only coincidences.

### 6. The fork

$$
y\,\bar\xi\,\Xi_{0}\,\xi=y\,\bar\xi\,\Xi\,\xi-\frac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi .
$$

Row $10$ as printed gives the fixed ratio $-3$ / $3$; the Yukawa block article's mass formulas, computed from $y\bar\xi\Xi\xi$, give $\kappa=(\tau-3)/(\tau+1)$. The measurement $m_{e}/m_{d}=0.109$ is a factor $27$ from $3$, and the potential's minimum gives $\lvert\kappa\rvert\ge2.1$, so the measurement excludes the printed ratio and does not rescue the matrix either.

A separate, smaller difference: row $11$ carries a factor four between the two normalizations, $y'_{\mathrm{article}}=4y'_{\mathrm{census}}$. At $y'=0$ it is immaterial, which is why the fork is in row $10$.

## At a Glance

| object | value on $\Xi=t\mathbb 1+vD$ |
|---|---|
| $\Xi_{0}$ | $vD$ |
| $\mathbb M$ | $yvD$ |
| eigenvalues | $-3yv$, $+yv$, $+yv$, $+yv$ |
| signed ratio | $-3$ |
| physical ratio | $3$ |
| $\operatorname{tr}\mathbb M$ | $0$ |
| tie ratio $\kappa$ | $(\tau-3)/(\tau+1)$ |

The number is conditional on the direction: it is the operator's statement on $D$, not a mass computed in the phase. The article states both sides of the fork and patches neither.
