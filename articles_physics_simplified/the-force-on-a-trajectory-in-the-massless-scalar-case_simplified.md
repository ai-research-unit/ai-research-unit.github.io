# __The Force on a Trajectory in the Massless-Scalar Case: Both Wong Terms and a Scale-Free Scalar Force (simplified)__

----> <a href="../articles_physics/the-force-on-a-trajectory-in-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Both Wong terms survive — they contain no scalar coefficient — and the scalar force is the quartic
gradient alone: cubic, scale-free, and on all sixteen directions. At $\Xi=0$ it vanishes identically; along a flat
ray it vanishes; a massless trajectory therefore carries no scalar force at tree level, and the loop supplies the
mass and the restoring curvature together.

## The Load-Bearing Ideas

### 1. The system

$$
\frac{dx_{\imath}}{d\tau}=u_{\imath},\qquad
m\frac{du_{\imath}}{d\tau}=g_{4}Q_{a}F_{\imath\jmath,a}u_{\jmath}-\partial_{\imath}V,\qquad
\frac{dQ}{d\tau}=-ig_{4}\bigl[A_{\imath}u_{\imath},Q\bigr].
$$

The precession and the Lorentz force are built from $g_{4}$, $A_{\imath}$, $F_{\imath\jmath}$, $Q$ and nothing else, so the
two deletions do not reach them. $Q_{a}Q_{a}$ is conserved because the precession is a unitary rotation of $Q$ —
the check that the case has not silently broken the colour Casimir.

### 2. The trajectory's mass

$$
m_{i}=\phi\bigl(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr).
$$

At $\Xi=0$ every $m_{i}=0$: the worldline is massless and its acceleration is purely gauge. The trajectory's mass is
the *fermion's*, from the Yukawa rows; the deleted $\mu_{\Xi}$, $\mu_{s}$ were the *scalar's*. So a trajectory is
massive only when the condensate is displaced — the force-level form of "the condensate is the sole origin of the
scale".

### 3. The scalar force

$$
-\frac{\partial V}{\partial\Xi}=-4\lambda_{1}\Xi^{3}-4\lambda_{2}\operatorname{tr}(\Xi^{2})\Xi
-2\lambda_{3}(\operatorname{tr}\Xi)\operatorname{tr}\Xi^{2}\,\mathbb 1
-2\lambda_{3}(\operatorname{tr}\Xi)^{2}\Xi
-4\lambda_{4}(\operatorname{tr}\Xi)^{3}\,\mathbb 1 .
$$

Homogeneous of degree three. No linear term, no constant, no scale. Three consequences: it vanishes identically at
$\Xi=0$; it vanishes along a flat ray, so the classical dynamics picks neither amplitude nor direction; and it has
no length in it, the only length being $\phi_{*}$. The trace's force is cubic like the rest — not the sibling's
linear $-\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$.

### 4. The consistency condition

A massless worldline's total force must be orthogonal to its tangent $u$. The gauge force is, identically. The
scalar force is orthogonal to $u$ only where $\partial V$ is, and at tree level a massless trajectory can only sit
where $\partial V=0$. So the tree-level consistency holds, but only because the trajectory is stuck in the flat
manifold: **the scalar cannot accelerate a massless trajectory here, not because the coupling vanishes but because
the force vanishes exactly where the mass does.**

### 5. How the loop resolves it

$V_{\mathrm{eff}}$ is not flat. At $\phi_{*}\mathsf U_{\mathrm{dir},*}$ the trajectory has $m_{i}\neq0$ and the scalar force is
zero with nonzero curvature. The mass that makes the force consistent and the curvature that makes it restoring
arrive in the same term — the loop.

### 6. Three regimes

| regime | $m$ | scalar force | what moves the trajectory |
|---|---|---|---|
| $\Xi=0$ | $0$ | $0$ | gauge force only, and only if $F\neq0$ |
| displaced, tree | $\phi$-dependent | cubic, tangent to the flat manifold | gauge force; no scalar acceleration along the flat direction |
| one-loop minimum | nonzero | zero at the minimum, restoring about it | gauge force and curvature |

In the parent a displaced trajectory oscillated about the origin with frequency $\sqrt{2\mu_{\Xi}}$; here it
coasts.

## What This Simplification Omits

- The checks list, the notation table, the paragraph on the four-potential's equation, the leading-order rescaling
  argument and the one-loop gradient's explicit form, and further reading.

Kept: the Wong system with both terms' provenance and the Casimir check; the trajectory mass and the two-mass
distinction; the cubic gradient with its three consequences; the consistency condition and the loop's resolution;
the three regimes.
