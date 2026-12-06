# __The Effective Theory of the Massless-Traceless Case: What Chooses the Condensate Direction (simplified)__

----> <a href="../articles_physics/the-effective-theory-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.**

$$
V_{\text{eff}}=\phi^{4}\Bigl[f+A\ln\frac{\phi^{2}}{\mu^{2}}+B\Bigr],
\qquad
\phi_{*}^{4}=\mu^{4}e^{-1-2(f+B)/A},
\qquad
\text{the orbit maximises }A\,e^{-2(f+B)/A},
$$

and the point on the orbit is a rotation. The orbit is selected, the radial scale is generated, and the point on
the orbit is not chosen at all.

## The Load-Bearing Ideas

### 1. The four determinants

| field | $n$ | $c$ | contribution to $A$ |
|---|---|---|---|
| sixteen scalars | $+1$ | $\tfrac32$ | $+\operatorname{tr}H^{2}$ |
| connections + ghosts (three polarisations) | $+3$ | $\tfrac56$ | $+3g_{4}^{4}\sum w_{a}^{2}$ |
| four Dirac | $-4$ | $\tfrac32$ | $-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ |

The gauge term has three polarisations and not four because the fixing plus the ghost removes the longitudinal
one. Using four with a scalar's constant gets the term wrong by $\tfrac43$.

### 2. The rule

For fixed $\mathsf U_{\mathrm{dir}}$ the $\phi$ minimum is at $\ln(\phi_{*}^{2}/\mu^{2})=-(f+B)/A-\tfrac12$, with depth
$-\tfrac12A\phi_{*}^{4}$. So the direction maximises $A e^{-2(f+B)/A}$.

- **Tree limit** ($f\gg A$): minimise $f$.
- **Loop limit** ($f\ll A$): maximise $A$.
- The case lives between them, with $f/A$ the parameter.

### 3. The two reference directions

On the traceless hyperplane $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\in[\tfrac14,\tfrac{7}{12}]$, with the ends at the even
split $E$ and the one-against-three direction $D$.

$$
f(D)-f(E)=\frac{\lambda_{1}}{3},
\qquad
A(D)-A(E)=\frac{1}{64\pi^{2}}\Bigl[\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\tfrac43y^{4}\Bigr].
$$

**Three sectors, three answers.** The scalar bracket's sign is $\operatorname{sign}\lambda_{1}$ on the cone; the
gauge term is always positive; the fermion term is always negative. So the loop prefers $D$ when
$8g_{4}^{4}$ beats the scalar bracket plus $\tfrac43y^{4}$, and $E$ otherwise.

- **$\lambda_{1}>0$**: tree prefers $E$, loop prefers $D$ — competition, and the loop wins only in a sliver,
  $\lambda_{1}\lesssim10^{-2}$ at $g_{4}=0.854$, because $\Delta A$ is a constant and $\tfrac23\lambda_{1}$ is
  linear.
- **$\lambda_{1}<0$**: tree prefers $D$, loop prefers $D$ below $\lvert\lambda_{1}\rvert\approx0.5$ and $E$
  above, where $-\tfrac{34}{3}\lvert\lambda_{1}\rvert^{2}$ drags $\Delta A$ under $-\tfrac23\lvert\lambda_{1}\rvert$.

**The rule in one line.** $D$ beats $E$ iff $\Delta A\gtrsim\tfrac23\lambda_{1}$ — a constant against a
linear term, which is why the sign of $\lambda_{1}$, not its size alone, decides.

### 4. The comparison is not at fixed $\phi$

The two directions have different $\phi_{*}$, and the exponential carries the difference. Comparing $A$'s alone
is the loop limit of the rule and picks $E$ everywhere — right only for small quartics.

### 5. Orbit versus point

$V_{\text{eff}}(U\Xi U^{\dagger})=V_{\text{eff}}(\Xi)$, so every point of an orbit has the same energy. What is
physical is the orbit — the stabiliser type, $S(U(3)\times U(1))$ or $S(U(2)\times U(2))$ — and what is a gauge
choice is the point. A computation that "selects a matrix" has selected an orbit and rotated it by hand.

### 6. At the edge of the bounded cone

The cone is $\lambda_{1}+4\lambda_{2}\ge0$ and $\lambda_{1}+\lambda_{2}\ge0$. On the first edge the potential
vanishes on the even-split orbit; on the second, on the rank-one orbit $\{c\lvert\psi\rangle\langle\psi\rvert\}$.
Either way the zero set is one orbit times a scale and $A$ is constant on it: the loop lifts the radial
direction and not the orbit at leading log.

### 7. Validity

One loop is $1.85\%$ of the coupling at $M_{\mathrm{VR}}$; two loops are a few per cent and are declared
neglected. $A$ is scheme-independent, $B$ is not, and the scheme dependence of $\phi_{*}$ is stated. The fermion
corner $y\gtrsim1.3$ can reverse the orbit preference in the negative branch.

## Checks

1. Four determinants; three polarisations, $c=\tfrac56$ for the gauge block.
2. $\phi_{*}^{4}=\mu^{4}e^{-1-2(f+B)/A}$, depth $-\tfrac12A\phi_{*}^{4}$.
3. Rule: maximise $A e^{-2(f+B)/A}$; limits "minimise $f$" and "maximise $A$".
4. $D$ wins iff $\Delta A\gtrsim\tfrac23\lambda_{1}$; the loop's preference follows the size of $8g_{4}^{4}$.
5. Invariance: orbit yes, point no.
6. Boundary: orbit not lifted at leading log.

## One-Sentence Version

The loop chooses the orbit and the radial scale — the first by maximising $A e^{-2(f+B)/A}$, the second by an
exponential — and leaves the point on the orbit to a rotation. The loop's own ordering, $E$ above $D$, is what
makes the $\lambda_{1}<0$ branch a competition.
