# __The Field Equation of the Traceless-Yukawa Case: The Parent's Connection Equation and a Fermion Mass Matrix That Is Traceless (simplified)__

----> <a href="../articles_physics/the-field-equation-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The ten-row action gives the parent's three equations of motion with one substitution: the fermion equation carries the mass insertion $y\Xi_{0}$ instead of $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. The connection equation keeps both currents because $g_{4}\neq0$; the scalar equation keeps the parent's potential, and its Yukawa source is projected on the fifteen traceless directions, so the trace component is fermion-blind. The mass matrix vanishes at $\Xi=0$, equals $yvD$ on the reference direction, and is traceless everywhere.

## The Load-Bearing Ideas

### 1. The connection equation is the parent's

$$
\sum_{\jmath}\varepsilon_{\jmath}\,D_{\jmath}F_{a,\imath\jmath}=g_{4}\bigl(J^{\xi}_{a,\imath}+J^{\Xi}_{a,\imath}\bigr).
$$

Both currents exist because the case keeps $g_{4}$ and therefore keeps the covariant derivatives. No Yukawa coefficient enters either current. The fifteen first-class constraints and the count $4\times15-30=30$ are unchanged.

### 2. The scalar equation, and where the case enters

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}D_{\imath}\Xi+\frac{\partial V}{\partial\Xi^{\dagger}}=y\,\frac{\partial}{\partial\Xi^{\dagger}}\bigl(\bar\xi\,\Xi_{0}\,\xi\bigr).
$$

The left side is the parent's. The right side is the traceless part of the fermion bilinear $\xi\bar\xi$, i.e. the fifteen-direction projection of it. In the trace direction the projector is zero, so the trace component is sourced by the potential and the gauge sector only.

The trace component is nevertheless **not closed**: $\lambda_{3}$ and $\lambda_{4}$ couple it to $\operatorname{tr}\Xi_{0}^{2}$, and $\lambda_{1}$ couples it to $\operatorname{tr}\Xi_{0}^{3}$. The closed reduction is the opposite one — set $\Xi_{0}=0$ and keep $t$ — and it is the only one the case has.

### 3. The fermion equation and the mass matrix

$$
\Bigl(i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}+y\,\Xi_{0}\Bigr)\xi=0,
\qquad
M(\Xi)=y\,\Xi_{0}.
$$

At $\Xi=0$ the insertion vanishes and the four Dirac fields are massless. On $\Xi=t\mathbb 1+vD$ the projector removes $t$, so

$$
M=yvD,
\qquad
\operatorname{eig}M=\bigl(-3yv,\,+yv,\,+yv,\,+yv\bigr),
\qquad
\operatorname{tr}M=0 .
$$

### 4. What tracelessness says, and what it does not

It says the four signed eigenvalues sum to zero: one line is heavy exactly as much as the other three are light. It does not say the four masses are equal, and it does not say they vanish. A vanishing trace is not a vanishing matrix.

## At a Glance

| object | the parent | the case |
|---|---|---|
| connection equation | sourced, both currents | unchanged |
| scalar equation | six-monomial potential | same potential, projected Yukawa source |
| fermion equation | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $y\Xi_{0}$ |
| mass matrix at $\Xi=0$ | $0$ | $0$ |
| mass matrix on $D$ | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $yvD$, traceless |
| eigenvalues on $D$ | direction-dependent | $-3yv$, $+yv$, $+yv$, $+yv$ |

The article re-derives no variation: the parent's derivation stands, and the case's contribution is one substitution and one trace.
