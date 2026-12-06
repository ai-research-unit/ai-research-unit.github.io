# __The Solutions of the Massless-Traceless Case: Fifteen Zero Modes, One $4\mu_{s}$ Mode and the Flat Directions (simplified)__

----> <a href="../articles_physics/the-solutions-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free spectrum is fifteen modes at $k^{2}=0$ and one at $k^{2}+4\mu_{s}=0$. Inside the bounded
region the only constant solution of the potential is $\Xi=0$, so the classical vacuum is a point. At the two
boundaries of the bounded region the potential acquires a *manifold* of constant zeroes — the orbit of the $D$
ray of dimension seven when $\lambda_{1}<0$, the orbit of the even split of dimension nine when $\lambda_{1}>0$
— and the dimension equals the number of vanishing Hessian eigenvalues in both cases.

## The Load-Bearing Ideas

### 1. The free solutions

$$
k^{2}=0\ \text{on the fifteen},\qquad k^{2}+4\mu_{s}=0\ \text{on the trace},
$$

with no mixing, plus fifteen massless connections and eight massless Weyl fields. The fifteen zeros are not the
parent's fifteen masses taken to zero by hand: the term that carried the mass is absent.

### 2. The classical vacuum is a point

Inside the bounded region $f(\mathsf U_{\mathrm{dir}})=\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}>0$ on the cone, so
$V_{0}=\phi^{4}f=0$ only at $\phi=0$. The trace sits at $s=0$ because that is where its potential is lowest; the
trace condition is a consequence and not a constraint.

### 3. Where the flat manifolds live: the cone's edges

The quartic is bounded on $\lambda_{1}+4\lambda_{2}\ge0$ and $\lambda_{1}+\lambda_{2}\ge0$. On an edge it
vanishes on a manifold, and that manifold is the case's flat direction.

### 4. The negative edge: rank-one

At $\lambda_{1}<0$, $\lambda_{2}=\lvert\lambda_{1}\rvert$,

$$
V_{0}=\lvert\lambda_{1}\rvert\phi^{4}\bigl(1-\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\bigr)\ge0,
$$

with equality exactly on the rank-one directions:

$$
\mathcal M_{1}=\{c\,|\psi\rangle\langle\psi|\},\qquad \dim=1+6=7,
$$

the stabiliser being $S(\mathrm{U}(3)\times\mathrm{U}(1))$. The Hessian at $\operatorname{diag}(1,0,0,0)$ is
seven zeros and nine at $2\lvert\lambda_{1}\rvert$: six orbit directions and one radial. Seven zeros, seven
dimensions — flat by tuning, not by symmetry.

### 5. The positive branch's flat manifold

At $\lambda_{1}>0$, $\lambda_{2}=\tfrac14\lambda_{1}$,

$$
V_{0}=\lambda_{1}\phi^{4}\Bigl(\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}-\tfrac14\Bigr)\ge0,
$$

zero exactly at the even splits: $\mathcal M_{E}=\{c\,UEU^{\dagger}\}$, $\dim=1+8=9$. The Hessian at $E$ gives
eight zeros from the eight-block and one from the singlet, nine in all. Again the counts agree.

### 6. They are not Goldstones

Nothing is broken on the flat manifolds: $U\Xi U^{\dagger}$ is another configuration of the same unbroken phase.
The fifteen are flat directions of a symmetric potential, and the case keeps the word "Goldstone" for the broken
phase below $M_{\mathrm{VR}}$.

### 7. The three costs

- **Infrared.** A massless propagator is $1/k^{2}$, so loops with a fifteen in them diverge at zero momentum.
- **Unfixed amplitude.** Scale invariance means $\Xi(x)$ and $\Xi(\lambda x)$ cost the same at tree level, so no
  amplitude is fixed.
- **Degenerate Hessian.** Fifteen zero eigenvalues at the origin: the quadratic approximation cannot order the
  fifteen, so ordering can only happen at the next order.

### 6. The mode expansion

$$
\chi_{a}(x)=\int\frac{d^{3}k}{(2\pi)^{3}}\frac{1}{\sqrt{2\omega_{\mathbf k}}}\bigl[a_{a}e^{-ikx}+a_{a}^{\dagger}e^{ikx}\bigr],
\quad \omega_{\mathbf k}=\lvert\mathbf k\rvert,
$$

and the same for $\tau$ with $\omega_{\mathbf k}=\sqrt{\mathbf k^{2}+4\mu_{s}}$. Fifteen gapless, one gapped.

### 7. Why the two stationary patterns are the only two

Stationarity on the sphere gives
$4\lambda_{1}\Xi_{0}^{3}+(4\lambda_{2}\operatorname{tr}\Xi_{0}^{2}-\mu)\Xi_{0}=\nu\mathbb 1$, so
$\Xi_{0}^{4}\in\operatorname{span}\{\Xi_{0}^{2},\Xi_{0}\}$ and the minimal polynomial has degree two: at most two
distinct eigenvalues. The patterns are $D$ (one against three, orbit dimension $6$) and $E$ (two against two,
orbit dimension $8$), and both are stationary for every $(\lambda_{1},\lambda_{2})$.

### 8. Homogeneity kills the interior

$\Xi\cdot\partial V/\partial\Xi=4V$, so a constant solution with $\phi\neq0$ has $V=0$, which happens only on
the edges. In the interior the only constant solution is $\Xi=0$ — not "none found", none.

## Checks

1. Free spectrum: fifteen at $0$, one at $4\mu_{s}$, no mixing.
2. $V_{0}=0$ only at $\Xi=0$ inside the bounded region.
3. Negative edge: zero set the rank-one orbit, $\dim 7$, Hessian zeros $6+1=7$.
   The traceless hyperplane's $D$ edge ($\lambda_{2}=\tfrac{7}{12}\lvert\lambda_{1}\rvert$) is not on the cone.
4. $E$-boundary: zero set $\mathcal M_{E}$, $\dim 9$, Hessian zeros $8+1=9$.
5. Positive masses at the boundaries: $\tfrac23\lvert\lambda_{1}\rvert$ (eight) and $6\lambda_{1}$ (six).
6. The trace's constant solution is $s=0$.

## One-Sentence Version

Fifteen massless modes, one massive trace, a point-like classical vacuum — and, at the edge of the bounded
region, a flat manifold whose dimension is exactly its number of zero modes, waiting for the loop to choose a
point on it.
