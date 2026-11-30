# __Zero Divisors as a Physical Locus in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/zero-divisors-as-a-physical-locus-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The zero divisor set $\mathcal{Z}=\{\tilde Q\ne0:\langle\tilde Q\rangle_{\natural}=0\}$ is the boundary of the algebra's division property, and under the framework's three maps it appears as the massless shell, the semiclassical turning surface, and the boundary of the pure-state manifold — a kinematic boundary that no congruence can cross, not a dynamical attractor.

**Symbols:** $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_\imath Q_\imath^{2}$ the biquaternion norm; $Q_t$ its scalar part; $\mathcal{Z}$ the zero divisor set; $N$ the real part of $\langle\tilde Q\rangle_{\natural}$; $\tilde P_\Phi=i\frac{E}{c}e_t+\vec p$ the momentum biquaternion; $E$ the energy; $\vec p$ the momentum; $m$ the mass; $p(x)=\sqrt{2m(E-V(x))}$ the semiclassical momentum; $A$ the WKB amplitude; $\mathcal{V}_{\mathrm{VV}}$ the van Vleck determinant; $\vec s_\Psi$ the Bloch vector of a state; $\tilde U_{\mathrm{lor}}$ a Lorentz rotor; $\theta_{\mathrm{pha}}$ a central phase; $q$ a complex scalar solution; $\tilde\Pi_{\mathrm{id}}$ the idempotent generating the module.

## The Load-Bearing Ideas

### 1. The algebraic criterion splits the set into two families

A nonzero biquaternion is a zero divisor if and only if $\langle\tilde Q\rangle_{\natural}=0$; the pure family with $Q_t=0$ has $Q_x^{2}+Q_y^{2}+Q_z^{2}=0$ and $\tilde Q^{2}=0$, the non-pure family with $Q_t\ne0$ has $\tilde Q^{2}=2Q_t\tilde Q$ and $\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}$ idempotent. So $\mathcal{Z}$ is the union of the nilpotent cone and the nonzero complex multiples of the idempotents: a complex cone of complex dimension $3$ with the origin removed. $\mathbb{B}_C$ and $\mathbb{B}_H$ contain no zero divisors (they are division subalgebras); in $\mathbb{B}_\Psi$ the cone is the future light cone of the informational sector, $h_t^{2}=\lvert\vec h_\Psi\rvert^{2}$, and in $\mathbb{B}_\Phi$ it is the light cone of the material sector, $c^{2}r'^{2}_t=\lvert\vec r_\Phi\rvert^{2}$.

### 2. The momentum-space image is the massless shell and the $p=2mc$ threshold

$\langle\tilde P_\Phi\rangle_{\natural}=-(E/c)^{2}+\vec p^{2}$ vanishes precisely on the massless shell $E=\lvert p\rvert c$. For the non-relativistic dispersion $E=p^{2}c/(2mc)$ it becomes $\langle\tilde P_\Phi\rangle_{\natural}=p^{2}-\frac{p^{4}}{4m^{2}c^{2}}=p^{2}(1-\frac{p^{2}}{4m^{2}c^{2}})$, verified in explicit complex arithmetic with the momentum in units of $mc$: $N=+0.234375,+0.750000,+0.984375$ at $p=0.5,1.0,1.5$; $+0.003995$ at $p=1.999$; $0$ at $p=2$; and $-0.004005,-11.250000$ beyond. The locus is therefore reached at $p=2mc$, $E=2mc^{2}$ — the threshold where the non-relativistic kinetic description meets the relativistic energy scale — so the theory is consistent on the spacelike side and its boundary is $p=2mc$. A classically forbidden region does not put the particle there: with $\vec p=ip_{\Phi,\mathrm{ev}}\vec u$ the norm is $-\frac{E^{2}}{c^{2}}-p_{\Phi,\mathrm{ev}}^{2}<0$, strictly timelike, so tunnelling stays well inside the timelike cone.

### 3. The configuration-space image is the turning surface

With $\tilde p=p(x)\vec e_\imath$ and $\langle\tilde p\rangle_{\natural}=p(x)^{2}$, the locus $N=0$ is reached only where $E=V(x)$, which separates the allowed from the forbidden region; the WKB amplitude, whose square is $A^{2}=C^{2}/\lvert p(x)\rvert$, diverges there. One-dimensional example: for $V=\frac12m\omega^{2}x^{2}$ the turning points are $x_\pm=\pm\sqrt{2E/(m\omega^{2})}$, and with $E=2$ in the stated units they are $x=\pm2$, the momentum evaluated numerically as $2.000000$, $1.732051$, $0.624500$, $0.199750$, $0$ at $x=0,1,1.9,1.99,2$. Caustics are the same locus read on the propagator: the van Vleck determinant $\mathcal{V}_{\mathrm{VV}}=\lvert\det\partial^{2}S_{\mathrm{cl}}/\partial x_i\partial x_f\rvert$ is singular at conjugate points, and its square root is the amplitude.

### 4. The state-space image is the pure-state boundary

The spin-0 state space is the unit-weight slice of the future light cone of $\mathbb{B}_\Psi$, and the pure states are its extremal points, where $\vec s_\Psi=(2\mathrm{Re}(\alpha\bar\beta),2\mathrm{Im}(\alpha\bar\beta),\lvert\alpha\rvert^{2}-\lvert\beta\rvert^{2})$ has $\lvert\vec s_\Psi\rvert^{2}=1$ — verified for four random normalised module elements with residuals at the level of $10^{-16}$ — while mixed states have $\lvert\vec s_\Psi\rvert<1$ and lie strictly inside.

### 5. The flow preserves the sign, not just the membership

A unit-norm rotor satisfies $\langle\tilde U_{\mathrm{lor}}\tilde Q\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$ and a central phase multiplies the norm by $\exp(2i\theta_{\mathrm{pha}})$; both were verified to machine precision, the first with rapidity $0.7$ on a random invertible element (residual $2\times10^{-16}$). More strongly, $\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}=\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}\langle\tilde Q\rangle_{\natural}$, verified on three hundred random pairs with the worst relative deviation $3.1\times10^{-14}$: the factor is positive for invertible $\tilde U$, so the sign of $N$ is preserved. Three consequences: a unit rotor preserves the value; any invertible element preserves the sign; and the algebra is cut into three regions $N<0$, $N=0$, $N>0$ that no congruence can cross. This is stronger than "the flow cannot reach the locus", since a flow that merely could not reach it might still cross in one step.

| | $N<0$ | $N=0$ | $N>0$ |
| --- | --- | --- | --- |
| material | timelike | null, the light cone | spacelike |
| informational | outside the ball | the pure states | inside the ball, the mixed states |

So the material element never crosses the light cone and a state never crosses the boundary of the ball, and neither is a dynamical prohibition — both follow from one sign. A numerical caveat that is not a violation: the representative grows under a boost even though the form does not, because a boost rotor is Hermitian. Crossing the level sets requires a non-congruence: for the mixture with the identity the values are $N=0.160000$, $0.199375$, $0.227500$, $0.244375$, $0.250000$ at $\mu=0,\frac14,\frac12,\frac34,1$, and such a map is non-invertible. And the cone is not a causal boundary here, because the Schrödinger equation is parabolic.

### 6. Null solutions, and two cones that must not be identified

The equation is central and linear, so $\tilde\Xi=q\tilde Q$ solves it whenever $q$ does, with $\langle\tilde\Xi\rangle_{\natural}=q^{2}\langle\tilde Q\rangle_{\natural}$; choosing $\tilde Q=\vec e_x+i\vec e_y$ gives a null solution with the norm vanishing identically. For the module the vanishing is automatic: the module is generated by the idempotent $\tilde\Pi_{\mathrm{id}}$, whose norm is zero. The construction was verified with $q=(1+ir'_t)^{-1/2}\exp[-\frac{(r_x-2\pi\nu'_tr'_t)^{2}}{2(1+ir'_t)}+i(2\pi\nu'_tr_x-\frac12 4\pi^{2}\nu'^{2}_tr'_t)]$, whose free-equation residual was $2\times10^{-9}$ and whose norm vanished to machine precision. And an algebraic null state can still carry a nonvanishing density: $\langle\tilde\Xi\rangle_{\natural}=0$ with $\sum_\imath\lvert Q_\imath\rvert^{2}=2\lvert q\rvert^{2}\ne0$, verified in explicit complex arithmetic — so the complex null cone $N=0$ is not the zero-probability locus, and nothing in the Born rule excludes such a state.

## What the Article Does Not Claim

The locus bounds nothing dynamically: the $*$-unitary flow preserves membership and every congruence preserves the sign of the norm, so $\mathcal{Z}$ is a kinematic feature, not a decay channel or an attractor. The momentum-space locus at $p=2mc$ lies far outside the non-relativistic regime, and whether any experiment is sensitive to proximity to the cone is left open. Every statement is about the algebraic location of standard quantities; no prediction distinguishing the reformulation from scalar non-relativistic quantum physics is offered.

## Five-Sentence Summary

1. The zero divisor set is the norm-zero cone, split into pure nilpotents and non-pure idempotent multiples.
2. In momentum space it is the massless shell, reached by the non-relativistic dispersion only at $p=2mc$.
3. In configuration space it is the turning surface where $E=V(x)$ and the WKB amplitude diverges.
4. In state space it is the boundary of the pure states in the unit-weight slice.
5. Every congruence preserves the sign of the norm, so the locus is inert: the algebra is cut into three regions no reversible motion crosses.

## One-Sentence Version

The zero divisor cone is the algebraic boundary that appears as the massless shell, the turning surface and the pure-state boundary, and no congruence can move an element across it.

## What This Simplification Omits

- The proof of the algebraic criterion; the development of the connection formulas; the details of the boost-representative caveat; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the criterion and classification with the two sector cones; the momentum image with every sampled value and the evanescent remark; the turning-surface example and the van Vleck determinant; the pure-state boundary with its residual; the sign-preservation argument with all three tolerances, the sector table and the mixture values; and the null solutions with the two-cones distinction.
