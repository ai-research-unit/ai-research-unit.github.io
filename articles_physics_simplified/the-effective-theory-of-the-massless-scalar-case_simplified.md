# __The Effective Theory of the Massless-Scalar Case: The One-Loop Potential, the Direction and the Condensate's Sole Scale (simplified)__

----> <a href="../articles_physics/the-effective-theory-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The tree has no scale and, for generic quartics, no direction. The one-loop potential supplies both:
$\phi_{*}$ sits exponentially below $\mu$, and the direction minimises $f/A+c-\ln A$. The case's novelty is that
the identity $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ can generate a scale **without** breaking the gauge group.

## The Load-Bearing Ideas

### 1. Four determinants

| field | $n_{i}$ | $c_{i}$ | contribution to $64\pi^{2}A$ |
|---|---|---|---|
| $16$ scalars | $+1$ | $\tfrac32$ | $+\operatorname{tr}H^{2}$ |
| $15$ connections + ghosts | $+3$ | $\tfrac56$ | $+3g_{4}^{4}\sum_{a}w_{a}^{2}$ |
| $8$ Weyl fields | $-4$ | $\tfrac32$ | $-4\sum_{i}(\text{mass}_{i}/\phi)^{4}$ |

The trace is one of the sixteen: no spectator to set aside. The fermion term carries both $y$ and $y'$, because
the trace is present — $\mathbb M=y\Xi+(y'-\tfrac14y)(\operatorname{tr}\Xi)\mathbb 1$.

### 2. The potential and the rule

$$
V_{\mathrm{eff}}=\phi^{4}\Bigl[f+A\ln\frac{\phi^{2}}{\mu^{2}}+B\Bigr],\qquad B=Ac,
$$

$$
\ln\frac{\phi_{*}^{2}}{\mu^{2}}=-\frac12-\frac{f}{A}-c,\qquad
V_{\mathrm{eff}}(\phi_{*})=-\frac{A}{2}\phi_{*}^{4}=-\frac{A\mu^{4}}{2}e^{-1-2(f/A+c)}.
$$

The direction minimises $\frac{f}{A}+c-\ln A$: a ratio of couplings against a logarithm of one. The tree wins
unless $f$ is accidentally small; the loop's preference for large $A$ is the logarithmic correction.

### 3. The scalar coefficient at the four directions

| direction | $\operatorname{tr}H^{2}$ |
|---|---|
| $D$ | $\tfrac43(23\lambda_1^2+69\lambda_1\lambda_2+9\lambda_1\lambda_3+72\lambda_2^2+12\lambda_2\lambda_3+12\lambda_3^2)$ |
| $E$ | $4(5\lambda_1^2+19\lambda_1\lambda_2+3\lambda_1\lambda_3+24\lambda_2^2+4\lambda_2\lambda_3+4\lambda_3^2)$ |
| $I$ | $15h_{15}^2+h_{1}^2$, $h_{15}=\tfrac32\lambda_1+2\lambda_2+4\lambda_3$, $h_{1}=\tfrac32(\lambda_1+4\lambda_2+16\lambda_3+64\lambda_4)$ |
| $P$ | $12(5\lambda_1^2+10\lambda_1\lambda_2+8\lambda_1\lambda_3+6\lambda_1\lambda_4+\dots)$ |

At $\lambda_2=\lambda_3=\lambda_4=0$, all sixteen at $\tfrac32\lambda_1$ gives $\operatorname{tr}H^2=36\lambda_1^2$
and $A=0.0570\lambda_1^2$. Gauge pieces: $\tfrac{32}{3}g_4^4$ at $D$, $24g_4^4$ at $E$, $18g_4^4$ at $P$, **zero**
at $I$. Fermion pieces: $-\tfrac73y^4$, $-y^4$, $-256y'^4$ respectively. And
$c(I)=\ln(\tfrac32\lambda_1)-\tfrac32$ on the $\lambda_2=0$ slice, so $c$ is not a constant.

### 4. The comparisons

$$
f(D)-f(E)=\frac{\lambda_1}{3},\qquad f(I)-f(E)=4\lambda_3+16\lambda_4,\qquad f(P)-f(E)=\frac34\lambda_1+\lambda_3+\lambda_4,
$$

$$
64\pi^{2}[A(D)-A(E)]=\frac{32}{3}\lambda_1^2+16\lambda_1\lambda_2+8g_4^4-\frac43y^4,
$$

$$
64\pi^{2}[A(I)-A(E)]=16\lambda_1^2-24g_4^4-256y'^4\quad(\lambda_2=\lambda_3=\lambda_4=0).
$$

The $\tfrac{32}{3}$ exceeds the traceless model's $\tfrac{14}{3}$ by exactly $6$, the sixteenth mode's
contribution. At $\lambda_3=\lambda_4=0$ the tree cannot tell $I$ from $E$, so the loop decides — and it
penalises $I$ by $24g_4^4+256y'^4$. The identity can therefore win only when the tree strongly prefers it
($4\lambda_3+16\lambda_4$ negative and large): a candidate, not a conclusion.

### 5. The identity: a scale without a breaking

At $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ the residual group is all of $\mathrm{SU}(4)$ and $w_{a}=0$ for every generator, so
no connection acquires a mass: $v\neq0$ with the gauge group intact. The bosons are massless because
$\mathrm{ad}(\mathsf U_{\mathrm{dir}})=0$, not because $g_4=0$ — the coupling and the eighty brackets are untouched. That is the
sharpest signature the case has, and the opposite of the broken-phase rule "$v$ implies $g_4v$".

### 6. What is chosen

The *orbit* (equivalently the stabiliser type) is chosen; the *point* on it is a gauge rotation; the *radial*
scale is chosen by the same competition. On the cone's edge the tree is degenerate and the loop lifts only the
radial direction, leaving the whole orbit at $\phi_{*}$.

### 7. The generated spectrum

Gauge: $g_4v$ outside the stabiliser, zero at the identity. Fermions:
$\phi_{*}(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}_{*})$, i.e. $2y'v$ for all four at the identity and
$-3/+3$ at $D$, with no fixed ratio off the traceless directions. Scalars: the Hessian of $V_{\mathrm{eff}}$, not
of $V_{0}$. Dilaton: **not computed here** — it needs the $\partial_{\mathsf U_{\mathrm{dir}}}A$ and $\partial_{\mathsf U_{\mathrm{dir}}}c$ terms that
leading-log bookkeeping drops, so quoting it from the anomaly coefficient would be quoting another model.

### 8. What this article does not compute

Three things are called "the coefficient" and none is interchangeable with another: (i) the identity-background
$0.0570\lambda_1^2$, which is one entry of $A(\mathsf U_{\mathrm{dir}})$, not $A$, and produces no $v$; (ii) the broken-phase
$D$-vacuum computation, which needs $\mu_{\Xi}\neq0$, $\lambda_5=-\lambda_1$ and $\mu_s\neq0$, all absent here;
(iii) this article's all-massless sixteen-direction potential with a generated $v$. Mixing them gives a
consistent-looking but wrong spectrum.

## What This Simplification Omits

- The checks list, the notation table, the derivation of the rule, the orbit/cone discussion in full, the
  validity conditions with the explicit spread criterion, and further reading.

Kept: the four determinants; $V_{\mathrm{eff}}$ and both minimisation formulas; the four $\operatorname{tr}H^2$
polynomials; the gauge and fermion pieces with the identity's zero; $c(I)$; the three comparison formulas with the
$+6$ remark; the identity-without-breaking statement and its price; what is chosen and what is not; the generated
spectrum with the dilaton's absence; and the three-computations guardrail.
