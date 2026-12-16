# __The Density and the Action of the Massless-Traceless Case: The Ten-Row Display at $\mu_{\Xi}=0$ and the Trace Spectator (simplified)__

----> <a href="../articles_physics/the-density-and-the-action-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The case's action is the parent's with one quadratic missing. The gauge sector is untouched, the
scalar potential on the traceless hyperplane is two quartics and nothing else, and the trace is a massive
spectator at $4\mu_{s}$ that decouples without regenerating a traceless mass.

## The Load-Bearing Ideas

### 1. The expression

$$
\begin{aligned}
\mathcal L={}&-\tfrac14\operatorname{tr}F_{\imath\jmath}F_{\imath\jmath}
+\bar\xi\,\mathbf{D}\,\xi+\operatorname{tr}(D_{\imath}\Xi)^{2}\\
&-\mu_{s}(\operatorname{tr}\Xi)^{2}
-\lambda_{1}\operatorname{tr}\Xi^{4}-\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}
-\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}-\lambda_{4}(\operatorname{tr}\Xi)^{4}\\
&+y\,\bar\xi\Xi_{0}\xi+y'(\operatorname{tr}\Xi)\bar\xi\xi+\text{h.c.}
+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}} .
\end{aligned}
$$

Every character is the parent's except the missing $-\mu_{\Xi}\operatorname{tr}\Xi^{2}$.

### 2. The separation is exact

With $\Xi=\tfrac14 s\,\mathbb 1+\Xi_{0}$, $\operatorname{tr}\Xi_{0}=0$,

$$
V=\mu_{s}s^{2}+\lambda_{4}s^{4}+\lambda_{1}\operatorname{tr}\Xi_{0}^{4}
+\lambda_{2}(\operatorname{tr}\Xi_{0}^{2})^{2}+\lambda_{3}s^{2}\operatorname{tr}\Xi_{0}^{2},
$$

and on $s=0$ only the two quartics survive. No quadratic, no cubic, no dimensionful coefficient, no scale.

### 3. Boundedness, at the correct end

On the whole space, $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\in[\tfrac14,1]$, so boundedness needs
$\lambda_{1}t+\lambda_{2}\ge0$ on that interval:

$$
\lambda_{1}+4\lambda_{2}\ge0\quad\text{and}\quad\lambda_{1}+\lambda_{2}\ge0 .
$$

For $\lambda_{1}<0$ the binding one is $\lambda_{2}\ge\lvert\lambda_{1}\rvert$. On the *traceless hyperplane*
the range shrinks to $[\tfrac14,\tfrac{7}{12}]$ and the bound weakens to $\lambda_{2}\ge\tfrac{7}{12}\lvert\lambda_{1}\rvert$
— the hyperplane's edge, not the model's.

### 4. The trace's mass

With $\operatorname{tr}(\partial\Xi)^{2}=\tfrac12\sum(\partial\chi_{a})^{2}+\tfrac14(\partial s)^{2}$, the
canonical trace field is $\tau=s/\sqrt2$ and

$$
\tfrac14(\partial s)^{2}-\mu_{s}s^{2}=\tfrac12(\partial\tau)^{2}-\tfrac12(4\mu_{s})\tau^{2},
$$

so the mass is $4\mu_{s}$ and the Hessian in $s$ is $2\mu_{s}$. Both statements are right; only one is a mass.

### 5. The trace decouples cleanly

Its equation of motion gives $s=O(\lambda_{3}\operatorname{tr}\Xi_{0}^{2}/\mu_{s})$, and substituting back
produces $(\lambda_{3}^{2}/\mu_{s})(\operatorname{tr}\Xi_{0}^{2})^{2}$ — dimension six, and no traceless mass.
The fifteen stay massless below $4\mu_{s}$.

### 6. No term can order the fifteen

$V(U\Xi U^{\dagger})=V(\Xi)$ for every $U\in\mathrm{SU}(4)$, because the potential is built from traces. An
invariant that could prefer a direction would have to carry an index, and the display has none. Along the orbit
$e^{\epsilon t_{a}}\Xi e^{-\epsilon t_{a}}$ the potential is exactly constant, so orbit directions are flat in
the exponential sense even where the linear Hessian is nonzero.

### 7. What the action is not

- **Not the massless-scalar action**: that deletes row $5$ too and has no quadratic at all.
- **Not the no-potential action**: that deletes rows $4$–$9$.
- **Not the free action**: $g_{4}\neq0$, so the commutator and eighty brackets are present.
- **Not the broken-phase action**: no vacuum value is inserted and no connection is massive.
- **Not a constrained model**: the trace is a field.

## The Counts at a Glance

| object | value |
|---|---|
| written rows | $10$ |
| constants | $9=1+1+4+3$ |
| blocks | $4$ |
| ledger | $14=9+5$ |
| gauge parameter, angle | $1$, $1$ |

### 5. The potential in slots

$$
V=\mu_{s}s^{2}+\Bigl(\tfrac{\lambda_{1}}{2}+\lambda_{2}\Bigr)\bigl(\operatorname{tr}\Xi_{0}^{2}\bigr)^{2}
-4\lambda_{1}\det\Xi_{0}+\lambda_{1}s\operatorname{tr}\Xi_{0}^{3}+\kappa s^{2}\operatorname{tr}\Xi_{0}^{2}+\nu s^{4},
$$

with $\kappa=\tfrac{3\lambda_{1}}{8}+\tfrac{\lambda_{2}}{2}+\lambda_{3}$ and
$\nu=\tfrac{\lambda_{1}}{64}+\tfrac{\lambda_{2}}{16}+\tfrac{\lambda_{3}}{4}+\lambda_{4}$. Five couplings, five
jobs: trace mass, radial stiffness, shape, mixing, trace couplings.

### 6. What the trace does when integrated out

Its tree-level solution is $s=0$ exactly at $\Xi_{0}=0$; at $\Xi_{0}\neq0$ it shifts by
$-\lambda_{1}\operatorname{tr}\Xi_{0}^{3}/(2\mu_{s})$ and induces $-\lambda_{1}^{2}(\operatorname{tr}\Xi_{0}^{3})^{2}/4\mu_{s}$
— a sextic in the cubic invariant, and nothing else.

### 7. One normalisation, stated once

Canonical means $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$, so the identity masses are
$\tfrac32\lambda_{1}\phi^{2}$, $\operatorname{tr}H^{2}=36\lambda_{1}^{2}$, and hence
$A=36\lambda_{1}^{2}/64\pi^{2}=9\lambda_{1}^{2}/16\pi^{2}$.
In the other normalisation every mass doubles and every $\operatorname{tr}H^{2}$ quadruples. Mixing the two is the
commonest error in this subject.

## Checks

1. Ten rows, gap at $4$, $g_{4}$ in rows $1$, $2$, $3$.
2. On $s=0$ the potential is $\lambda_{1}\operatorname{tr}\Xi_{0}^{4}+\lambda_{2}(\operatorname{tr}\Xi_{0}^{2})^{2}$.
3. Bounds: $\lambda_{1}+4\lambda_{2}\ge0$ and $\lambda_{1}+\lambda_{2}\ge0$; hyperplane: $\tfrac{7}{12}$.
4. Trace mass $4\mu_{s}$; Hessian in $s$ equals $2\mu_{s}$.
5. Integrating out the trace gives dimension six only.
6. $V$ is $\mathrm{SU}(4)$-invariant, so no direction is preferred.
7. Nine constants, four blocks, ledger $14$.

## One-Sentence Version

The action is the parent's minus the traceless quadratic: two quartics on the fifteen, a spectator trace at
$4\mu_{s}$, and a classical scalar sector with no scale in it.
