# __The Force on a Trajectory in the Traceless-Yukawa Case (simplified)__

----> <a href="../articles_physics/the-force-on-a-trajectory-in-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Both of the parent's Wong-type terms survive unchanged, because both are built from the connection sector and $g_{4}\neq0$. The one difference is the inertia the trajectory carries, $y\Xi_{0}$ instead of $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. Since the inertia does not depend on the trace coordinate, the trace direction exerts no Yukawa force.

## The Load-Bearing Ideas

### 1. The two terms, and what they are built from

$$
m\frac{dv_{\imath}}{d\tau}=g\sum_{a}\sum_{\jmath}\varepsilon_{\jmath}F_{a,\imath\jmath}q_{a}v_{\jmath},
\qquad
\frac{dq_{a}}{d\tau}=-g\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}v_{\imath}A_{b,\imath}q_{c}.
$$

The force is the field strength and the velocity; the precession is the connection and the structure constants. Neither contains $y$ or $y'$, so neither moves.

### 2. The one change: the inertia

$$
\mathbb M(\Xi)=y\Xi_{0}=y\Bigl(\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1\Bigr),
\qquad
\operatorname{tr}\mathbb M=0 .
$$

On $\Xi=t\mathbb 1+vD$ this is $yvD$, with eigenvalues $-3yv$ and $+yv$ three times.

### 3. The trace direction exerts no Yukawa force

$\mathbb M$ is invariant under $\Xi\to\Xi+\mathbb 1$, so its derivative along the trace coordinate is zero. A force is that derivative, so there is no Yukawa force along the trace.

This does **not** make the trace direction force-free. The potential and the scalar current $J_{\Xi}$ still act on it. The case is *Yukawa*-force-free along the trace, which is weaker.

### 4. The contrast with the parent

In the parent the trace direction carries $y'$, so a trajectory moving along $\mathbb 1$ feels a Yukawa force through $y'(\operatorname{tr}\Xi)$. The deletion removes exactly that. The force law is the clearest place to see what the deletion means: one direction of the scalar's field space stops pulling on fermions.

### The two terms, separated

The force is $g_{4}$ times a curvature times a charge (Lorentz and Wong), plus the scalar gradient's pull. The Yukawa's mass matrix enters only the inertia: $\Xi_{0}$ fixes the eigenvalues, and the trace coordinate fixes none of them. So the trajectory feels the coupling's running and the potential's slope, and never $y$ directly.

## At a Glance

| object | the parent | the case |
|---|---|---|
| force term | $g\,F q v$ | unchanged |
| precession | $-g\,fAq$ | unchanged |
| inertia | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $y\Xi_{0}$ |
| trace of inertia | $4\bigl(y/4+y'\bigr)\operatorname{tr}\Xi$ | $0$ |
| Yukawa force along $\mathbb 1$ | through $y'$ | zero |

No term is added by a deletion, and the guidance equation is not re-derived here: it is the parent's identity of the eigenvalue chart.
