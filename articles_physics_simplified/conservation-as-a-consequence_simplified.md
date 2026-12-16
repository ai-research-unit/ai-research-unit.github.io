# __Conservation as a Consequence (simplified)__

----> <a href="../articles_physics/conservation-as-a-consequence.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus's four conservation laws are Noether consequences of one identity, but that identity uses a *constant* translation — a symmetry of the flat frame and not of a general one — so on a curved frame the ordinary divergence of the stress is not zero and should not be, being the force density, while the covariant divergence vanishes only to the order the hydrostatic balance holds, leaving the identity pointwise correct and globally insufficient.

**Symbols:** $\tilde E_{\Phi,\imath}$ the frame legs with Gram matrix $g_{\imath\jmath}$, inverse $G_{\imath\jmath}$, volume density $\sqrt{|g|}$; $\partial\cdot T\equiv\sum_{\imath}\partial_{\imath} T_{\imath\jmath}$ the ordinary divergence, $\nabla\cdot T\equiv\sum_{\imath}\nabla_{\imath} T_{\imath\jmath}=\partial\cdot T+\sum_{\lambda}\Gamma_{\imath\imath\lambda}T_{\lambda\jmath}+\sum_{\lambda}\Gamma_{\jmath\imath\lambda}T_{\imath\lambda}$ the covariant one, $\Gamma_{\imath\lambda\imath}$ the Christoffel symbols; $T_{\imath\jmath}=(\rho+p)u_{\imath} u_{\jmath}+pG_{\imath\jmath}$ the perfect-fluid stress with $\sum_{\imath}\varepsilon_{\imath} u_{\imath} u_{\imath}=-1$, $\rho$ density, $p$ pressure, $u_{\imath}$ four-velocity, $\varepsilon_{\imath}$ signs; $\tilde\Xi$ a matter field, $\mathcal L$ the Lagrangian, $J_{\imath}$ a Noether current, $S_{\imath\jmath k}$ the spin current, $\tau_{\jmath k}$ the torque; $\xi_{\mathrm{grv}}=-GM/r$ the Newtonian potential, $M$ a mass, $r$ radius, $G$ Newton's constant, the light speed; $\zeta$ a translation parameter, $\alpha,\beta$ phase parameters, $D_{\imath}$ the covariant derivative, $\vec\Gamma_{\imath}$ the spin connection, $\vec\Omega_{\imath}$ the rotor connection, $\mathcal G_{\imath\jmath}$ the Einstein tensor, $p'$ the pressure gradient.

## The Load-Bearing Ideas

### 1. Where the identity comes from, and the hypothesis it uses

For an action $S=\int\mathcal L(\tilde\Xi,\partial\tilde\Xi)d^{4}x$ invariant under $x\mapsto x+\zeta$ with $\zeta$ constant, the stress is $T_{\imath\jmath}=(\partial\mathcal L/\partial(\partial_{\imath}\tilde\Xi))\partial_{\jmath}\tilde\Xi-G_{\imath\jmath}\mathcal L$ and the invariance gives $\sum_{\imath}\partial_{\imath} T_{\imath\jmath}=0$ on shell — the corpus's derivation, and the standard one. What the derivation uses, and it is a hypothesis the corpus states, is that the translation is constant in the coordinates: $\partial_{\imath}\zeta=0$ is used twice, once to move the derivative off the parameter and once to drop a boundary term. Two ways out exist and the corpus takes neither: diffeomorphism invariance, which would give $\sum_{\imath}\nabla_{\imath} T_{\imath\jmath}=0$ with the extra terms combining into the connection; and the contracted Bianchi identity, which would need a gravitational action to give $\sum_{\imath}\nabla_{\imath}\mathcal G_{\imath\jmath}=0$ and a field equation to convert it. So the conservation laws are flat-frame results, exact there and not transportable by the same derivation.

### 2. The two divergences differ, and by the force density

On a curved frame the ordinary divergence of the stress is not zero and should not be: it is the force density, the rate at which energy and momentum are exchanged with the gravitational field. The verification uses a static, spherically symmetric fluid in the weak field, with $\xi_{\mathrm{grv}}=-GM/r$, $g_{00}=-(1+2\xi_{\mathrm{grv}})$, $g_{\imath\jmath}=(1-2\xi_{\mathrm{grv}})\delta_{\imath\jmath}$ and a pressure in hydrostatic balance.

| $r$ | $\xi_{\mathrm{grv}}$ | $p'=-\rho\xi_{\mathrm{grv}}'$ | $\partial\cdot T$ (radial slot) | $\nabla\cdot T$ (radial slot) | ratio |
| --- | --- | --- | --- | --- | --- |
| $0.2$ | $-5.0\times10^{-3}$ | $-2.50\times10^{-2}$ | $-2.45\times10^{-2}$ | $3.8\times10^{-4}$ | $1.5\times10^{-2}$ |
| $0.5$ | $-2.0\times10^{-3}$ | $-4.00\times10^{-3}$ | $-3.97\times10^{-3}$ | $2.4\times10^{-5}$ | $6.2\times10^{-3}$ |
| $1.0$ | $-1.0\times10^{-3}$ | $-1.00\times10^{-3}$ | $-9.96\times10^{-4}$ | $3.1\times10^{-6}$ | $3.1\times10^{-3}$ |

Two things in the table are worth reading: the ordinary divergence is the pressure gradient, matching $p'=-\rho\xi_{\mathrm{grv}}'$ to about one per cent, the residual being the $\mathcal{O}(\xi_{\mathrm{grv}})$ corrections to the metric's spatial part; and the covariant divergence is smaller by $|\xi_{\mathrm{grv}}|$, the ratio falling linearly as $GM$ is reduced — $6.5\times10^{-2}$, $6.2\times10^{-3}$, $7.0\times10^{-4}$, $1.6\times10^{-4}$ for $GM=10^{-2}$ down to $10^{-5}$. The reading: the corpus's identity $\sum_{\imath}\partial_{\imath} T_{\imath\jmath}=0$ is the statement that no force acts — true on a flat frame, because no force does act; on a curved frame a force does act, and the ordinary divergence measures it.

### 3. Riemann normal coordinates, and what the identity is worth

At any point $p$ there are coordinates in which $\Gamma_{\imath\lambda\imath}(p)=0$, and there the two divergences agree at $p$: $\nabla\cdot T|_p=\partial\cdot T|_p$ whenever $\Gamma(p)=0$. So the corpus's identity, evaluated in Riemann normal coordinates at a point, *is* the covariant law at that point; nothing in it is wrong, and what it lacks is the passage from the point to the neighbourhood, which costs the connection. Three consequences: the identity is pointwise true and globally insufficient, since a conservation law at a point is not a conservation law; it is nevertheless the right statement for the source dictionary, which never used conservation — $\delta S/\delta E_{\imath a}=\sqrt{|g|}\Theta_{\imath\jmath}(E\digamma_{\mathrm{met}})_{\jmath a}$ is a chain rule and holds whatever the divergence does; and the identity's failure on a frame is the framework's failure restated in one line, since the corpus can write $\partial\cdot T=0$ and verify it flat but cannot derive $\nabla\cdot T=0$.

### 4. The four laws and their frame versions

The one identity yields four laws, and on a frame each acquires a frame-dependent term of the same kind: the phase law $\sum_{\imath}\partial_{\imath} J_{\imath}=0$ becomes $\sum_{\imath}\nabla_{\imath} J_{\imath}=0$, supplied by the connection in $D_{\imath}$; the translation law becomes the covariant divergence of $T$, supplied by the Christoffels; the rotation law $\sum_{\imath}\partial_{\imath} S_{\imath\jmath k}=\tau_{\jmath k}$ becomes its covariant form, supplied by the contortion if torsion is present; and the probability law $\sum_{\imath}\partial_{\imath}(\bar{\tilde\Xi}\mathbf{g}_{\imath}\tilde\Xi)=0$ becomes the same with $\nabla$, supplied by the connection, which cancels for a $U(1)$ phase. Two entries deserve a sentence: the rotation law is already a torque even flat, its right-hand side not zero, computed by the spin-half article as a commutator with the rotor connection; and the probability law's connection cancels because $\mathbf{g}_{\imath}$ is covariantly constant in a metric-compatible connection.

### 5. What is established and what is left open

Established: the laws are Noether consequences of one identity whose hypothesis is a constant translation; on a curved frame the ordinary divergence is the force density, verified at $p'=-\rho\xi_{\mathrm{grv}}'$ to one per cent; the covariant divergence vanishes at the order the balance holds, with the residual a relative $|\xi_{\mathrm{grv}}|$, verified across four decades of $GM$; the two agree at a point in Riemann normal coordinates; and the four laws' frame versions differ from their flat forms in the connection, two of them — translation and rotation — ending at the same open object. Left open: $\mathrm{Diff}(M)$, since without a representation of diffeomorphisms there is no derivation of the covariant law from the matter action's invariance; the Bianchi identity, since without a gravitational action there is no $\nabla\cdot\mathcal G=0$ and hence no second route to $\nabla\cdot T=0$; and the connection, since $\vec\Gamma_{\imath}$ is undetermined by the matter action and is the object that would carry all four laws from the point to the neighbourhood.

## What the Article Does Not Claim

It does not claim the corpus's identity is wrong: it is pointwise correct in Riemann normal coordinates. It does not claim the ordinary divergence vanishes on a curved frame: it is the force density. It does not claim the covariant divergence vanishes exactly: it vanishes at the order the balance holds, with residual of relative size $|\xi_{\mathrm{grv}}|$. It does not claim a conservation law at a point is a conservation law. It does not claim the corpus derives the covariant law: it lacks $\mathrm{Diff}(M)$ and the Bianchi route. It does not claim the spin connection is determined. It does not claim the source dictionary needs conservation: it is a chain rule.

## Five-Sentence Summary

1. The four conservation laws follow from one Noether identity, and that identity assumes a constant translation, a symmetry of the flat frame only.
2. On a curved frame the ordinary divergence of the stress equals the force density, matching the pressure gradient to about one per cent.
3. The covariant divergence is smaller by $|\xi_{\mathrm{grv}}|$, falling linearly across four decades of $GM$ in the verification.
4. In Riemann normal coordinates the two agree at a point, so the identity is pointwise correct and globally insufficient, and the source dictionary never needed it.
5. Each of the four laws takes a frame-dependent connection term, and diffeomorphism invariance, the Bianchi identity and the connection itself remain open.

## One-Sentence Version

Conservation is a consequence of a flat-frame identity, and on a curved frame it degrades exactly into the force density plus a residual of relative size $|\xi_{\mathrm{grv}}|$, which is why it must be repaired by a connection the corpus does not yet determine.

## What This Simplification Omits

- The full Noether derivation; the detailed fluid solution; the notation table and further reading.

Kept: the claim; the symbol list; the constant-translation hypothesis and the two unused ways out; the numerical table with every entry and the four-decade ratio list; the Riemann-normal-coordinate reconciliation and its three consequences; the four laws in prose; the established and open lists; every non-claim.
