# __The Effective Theory of the Degenerate-Scalar Case: The One-Loop Lifting of the Sixteen and the Trace Mass It Generates (simplified)__

----> <a href="../articles_physics/the-effective-theory-of-the-degenerate-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The loop lifts the sixteen. The one-loop mass matrix at $\Xi=0$ is block-diagonal with two values —
one on the fifteen and one on the trace — and the trace value is reached by a split

$$
B_{\lambda}=\frac{\mu_{\Xi}}{4\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr),
$$

which is the mass split and, divided by $4=\operatorname{tr}\mathbb 1$, a generated trace mass
$\mu_{s}^{\lambda}$. The gauge sector splits the two blocks too, by $4g_{4}^{2}$ times the parent's coefficient,
so the accidental $\mathrm{O}(16)$ does not survive untuned.

## The Load-Bearing Ideas

### 1. What is computed

Not a Coleman–Weinberg potential: there is no flat direction to compare two vacua along. What is computed is the
second derivative of the one-loop potential at the origin, that is the mass matrix. Its two $\mathrm{U}(4)$
invariants are the common mass and the split.

Three computations that look alike:

| computation | background | object |
|---|---|---|
| $0.0570\lambda_{1}^{2}$ | $\Xi=\rho\mathbb 1$ | curvature along the radial direction |
| $D$-vacuum, $\mu_{\Xi}=(14\lambda_{1}+24\lambda_{2})v^{2}$ | below $M_{\mathrm{VR}}$ | broken-phase spectrum |
| this article | $\Xi=0$, $\mu_{\Xi}\neq0$ | mass matrix at the symmetric point |

### 2. One diagram

No cubic vertex and no expectation value, so the only one-loop two-point diagram is the quartic tadpole: one
vertex, two legs external, two closed.

$$
\delta M^{2}_{ab}=\frac{\mu_{\Xi}}{32\pi^{2}}
\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)V_{abcc}.
$$

The coefficient is the derivative of $m^{4}(\ln\frac{m^{2}}{\mu^{2}}-\frac32)/64\pi^{2}$ with respect to $m^{2}$,
evaluated at $\mu_{\Xi}$.

### 3. The tensor

With $\operatorname{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and $T_{\mathrm{tr}}=\mathbb 1/(2\sqrt2)$,

$$
V_{abcc}=\bigl(16\lambda_{1}+36\lambda_{2}+4\lambda_{3}\bigr)\delta_{ab}
+\bigl(8\lambda_{1}+80\lambda_{3}+96\lambda_{4}\bigr)P_{ab}.
$$

Verified twice (symbolic Laplacian and finite differences with random couplings), and the same basis reproduces
the identity-background Hessian, fifteen at $\tfrac32\lambda_{1}+2\lambda_{2}$ and one at
$\tfrac32\lambda_{1}+6\lambda_{2}$.

### 4. Which coupling sits where

$$
\begin{aligned}
&\lambda_{2}:\ \text{common shift only, because }(\operatorname{tr}\Xi^{2})^{2}\text{ is the only }
\mathrm{O}(16)\text{-invariant quartic},\\
&\lambda_{1}:\ \text{both, through the trace leg of the identity},\\
&\lambda_{3}:\ \text{both, through its two trace legs},\\
&\lambda_{4}:\ \text{split only, because it is a function of }\operatorname{tr}\Xi\text{ alone.}
\end{aligned}
$$

A derivation that puts the split in $\lambda_{3},\lambda_{4}$ only has dropped $\lambda_{1}$'s trace leg and
predicts the wrong tuning.

### 5. The mass matrix

$$
M^{2}_{1}=\mu_{\Xi}\mathbb 1_{16}
+\frac{\mu_{\Xi}}{32\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\Bigl[\bigl(16\lambda_{1}+36\lambda_{2}+4\lambda_{3}\bigr)\mathbb 1_{16}
+\bigl(8\lambda_{1}+80\lambda_{3}+96\lambda_{4}\bigr)P_{\mathrm{tr}}\Bigr]
+M^{2}_{1,\mathrm{gauge}}+M^{2}_{1,\mathrm{Yuk}}.
$$

It is **not** the identity plus a multiple of the identity: $\mathrm{O}(16)$ is irreducible but the model's
symmetry is $\mathrm{U}(4)=\mathbf{15}\oplus\mathbf{1}$, so every invariant correction has two values.

### 6. Why the gauge sector decides

$C_{2}(\mathbf{15})=4$ and $C_{2}(\mathbf{1})=0$, so the gauge loop shifts the two blocks by $4g_{4}^{2}$ times
the parent's coefficient, nonzero whenever $g_{4}\neq0$. The quartic split can be tuned to zero by one condition;
the gauge split cannot be tuned away without tuning $g_{4}$.

### 7. The condition, and its reading

$$
\lambda_{1}+10\lambda_{3}+12\lambda_{4}+\bigl(\text{gauge}\bigr)+\bigl(\text{Yukawa}\bigr)=0.
$$

At $g_{4}=y=0$ the slice is $\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$; at $\lambda_{3}=\lambda_{4}=0$ it is
$\lambda_{1}=0$; the $\mathrm{O}(16)$ point is inside it. So the case is a point at the matching scale
$\mu_{s}(M_{\mathrm{VR}})=0$ and not a point at $\mu_{\Xi}$.

### 8. Validity and the open check

$\lambda_{i}\ll1$ and $\mu_{\Xi}$ the largest scalar scale. The log's coefficient is scheme-independent, so the
surface is a statement about the running quartics. Whether the degeneracy survives in the *pole* masses needs
the one-loop field-renormalisation matrix, which must be computed and must not be assumed proportional to the
identity.

## The Counts at a Glance

| quantity | value |
|---|---|
| common shift | $16\lambda_{1}+36\lambda_{2}+4\lambda_{3}$ |
| split | $8\lambda_{1}+80\lambda_{3}+96\lambda_{4}$ |
| prefactor | $\frac{\mu_{\Xi}}{32\pi^{2}}(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1)$ |
| generated $\mu_{s}$ | split$/4$ |
| tuning (quartic only) | $\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$ |

## What This Simplification Omits

- The checks list, the notation table, the diagram's evaluation, the tensor's two independent computations and the scheme discussion, and further reading.

Kept: what is computed; one diagram; the tensor; which coupling sits where; the mass matrix; why the gauge sector decides; the condition, and its reading; validity and the open check.
