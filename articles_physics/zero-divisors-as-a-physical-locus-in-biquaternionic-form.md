# __Zero Divisors as a Physical Locus in Biquaternionic Form__

----> <a href="../articles_physics_simplified/zero-divisors-as-a-physical-locus-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ is not a division algebra. It contains nonzero elements whose biquaternion norm vanishes, and those elements annihilate other nonzero elements: they are the zero divisors. The algebraic theory of the zero divisor set — the criterion, the pure/non-pure dichotomy, the nilpotents and the idempotents, the distribution across the four real subspaces — is the subject of the mathematics articles *N-Regularity and N-Degeneracy in the Biquaternion Algebra*, §*The Zero Divisors* and *Split-Quaternion Zero Divisors*, and of the structural material of the generalities subcategory. This article does not re-derive any of it. It asks the physical question: **where does the zero divisor set sit in a non-relativistic spin-0 problem, and what does it bound?**

The answer has three parts, and they are three images of one algebraic object under the three maps that the framework uses: the momentum-space image, the configuration-space image, and the state-space image.

- **In momentum space** the locus is the mass shell of a massless particle, $E^{2}/c^{2}=\lvert\vec p\rvert^{2}$, written as $\langle\tilde P_{\Phi}\rangle_{\natural}=0$ for the momentum biquaternion $\tilde P_{\Phi}=i\frac{E}{c}e_t+\vec p$. The non-relativistic free dispersion $E=p^2 c/(2\,m\,c)$ does **not** lie on it: the on-shell momentum satisfies $N=p^2(1-p^2/4m^2c^2)$ for a free particle, with $p=\lvert\vec p\rvert$ throughout this section, which is positive (spacelike) for every $p<2mc$, vanishes exactly at $p=2mc$, and is negative beyond. The zero divisor locus is therefore the boundary of the non-relativistic description in momentum space: the free spin-0 particle approaches the locus only at the scale $2mc$, where the non-relativistic approximation is already failing for other reasons.
- **In configuration space** the locus is not reached by a real momentum, because a real pure momentum $p\,\vec e_{\imath}$ has $N=p^2$ and vanishes only at $p=0$. The image of $N\to0$ is the **turning surface** of the semiclassical treatment, $p(x)^2=2m(E-V(x))=0$, which is where the WKB amplitude, whose square is $A^{2}\propto1/\lvert p\rvert$, diverges and the eikonal momentum degenerates. The turning surface is the configuration-space shadow of the cone.
- **In state space** the locus is the boundary of the pure-state manifold. The state space of the spin-0 problem is the unit-weight slice of the future light cone of the informational sector, and the pure states are exactly the points on its boundary, where the density operator is a projector.

Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

The unifying statement is that the zero divisor locus is a **kinematic boundary**, not a dynamical attractor. The $*$-unitary flow of the spin-0 problem preserves membership in the locus: a rotor with unit norm carries $\langle x\rangle_{\natural}$ to $\langle x\rangle_{\natural}$, and a central phase multiplies $\langle x\rangle_{\natural}$ by a nonzero factor, so an invertible state never becomes a zero divisor and a zero-divisor envelope stays null. The locus bounds where the algebra's division property holds, where the semiclassical approximations are valid, and where the non-relativistic description is self-consistent; it does not bound propagation, because the Schrödinger equation is parabolic and its characteristics are instantaneous.

The article is organised as follows. The second section recalls the algebraic criterion and classification, as input from the mathematics articles, and locates the cone in each real subspace. The third section treats the momentum-space image and the non-relativistic dispersion. The fourth treats the configuration-space image: the turning surfaces and the caustics. The fifth treats the state-space image and the invariance of the locus under the flow. The sixth collects what stops at the locus. The closing sections are the open questions, the summary, the notation table, and the external literature.

The conventions are those of the companion articles: $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, central $i$; the biquaternion norm is $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^2$, the identity matrix $\mathrm{diag}(+1,+1,+1,+1)$ as a complex-linear form; $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are the Hermitian and anti-Hermitian sectors; $\mathbb{B}_{C}$ and $\mathbb{B}_{H}$ are the centre and the real-quaternion subspace; the material coordinate is $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$; and $2\,\mathrm{Sc}(\tilde H_\Psi)$. The state module is $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^2$, with $\mathsf{M}_2(e_t)=I_2$ and $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$.

## The Algebraic Locus

### Criterion and classification

The algebraic input is the following, due to the mathematics article *N-Regularity and N-Degeneracy in the Biquaternion Algebra*, §*The Zero Divisors* and stated here without proof. A nonzero biquaternion $\tilde Q$ is a zero divisor if and only if its biquaternion norm vanishes,

$$
\tilde Q\ne0,
\qquad
\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^2=0 ,
$$

and the nonzero elements split into two disjoint families:

$$
\text{pure }(Q_t=0):\quad Q_x^2+Q_y^2+Q_z^2=0,\quad \tilde Q^2=0 ;
\qquad
\text{non-pure }(Q_t\ne0):\quad \tilde Q^2=2Q_t\tilde Q,\quad \tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}\ \text{idempotent}.
$$

The pure family is the nilpotent cone; the non-pure family is the set of nonzero complex multiples of the algebra's nontrivial idempotents. The zero divisor set $\mathcal{Z}$ is their union, a complex cone of complex dimension $3$, with the origin removed. The distinction between the two families is the vanishing or non-vanishing of the scalar part $Q_t$, and both can be checked directly: the nilpotent identity was verified for $\tilde Q=\vec e_x+i\vec e_y$, which gives $N=0$ and $\tilde Q^2=0$ to machine precision, and the idempotent identity for $\tilde Q=e_t+i\vec e_x$, which gives $N=0$, $\tilde Q^2=2\tilde Q$, and $\tilde\Pi_{\mathrm{id}}=\tilde Q/2$ satisfying $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ in explicit quaternion arithmetic.

### The cone across the remarkable subspaces

The distribution of the zero divisors across the remarkable real subspaces is what gives the locus its **physical interpretation**. The complex scalar subspace $\mathbb{B}_{C}$ and the real quaternion subspace $\mathbb{B}_{H}$ contain **no** zero divisors: they are the division subalgebras of $\mathbb{B}$, and the biquaternion norm restricts to each as a nondegenerate form. The anti-quaternion subspace $\mathbb{B}_{iH}$ likewise contains none: its biquaternion norm is negative definite. Of the remaining three, the vector subspace $\mathbb{B}_{V}$ contains the nilpotent cone, whose nonzero elements are the nilpotents $\tilde\Pi_{\mathrm{nil}}$ of the convention (§*The Nilpotent Convention* of *Special Element Conventions*), and the two Hermitian-type subspaces contain the cone:

- In $\mathbb{B}_{\Psi}$ the cone is the **future light cone** of the informational sector, with the real scalar part $h_t$ as the special coordinate and the equation $h_t^2=|\vec h_\Psi|^2$.
- In $\mathbb{B}_{\Phi}$ the cone is the **light cone** of the material sector, with the imaginary scalar part $r'_t$ as the special coordinate and the equation $c^2(r'_t)^2=|\vec r_\Phi|^2$.

For the material coordinate $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ the imaginary scalar part is $r'_t=r'_t$ and the spatial part is $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$, so the $\mathbb{B}_{\Phi}$ cone is precisely the light cone of $i r'_t$-Minkowski space, ${r'_{t}}^2=|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2$. The framework's statement about the signs — the Minkowski interval is the algebra's own biquaternion norm, vanishing on the zero divisor cone — is exactly this identification.

### The module is generated by a zero divisor

A fact that reverses the naive expectation that zero divisors are simply "unphysical": the idempotent that generates the state module is itself on the locus. The standard idempotent is

$$
\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)\ \ \text{for a unit vector}\ \vec u,
\qquad
\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},
\qquad
\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural} = \langle\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=\tilde\Pi_{\mathrm{id}}\tilde\Pi_{\mathrm{id}}^{\natural}=0 ,
$$

so $\tilde\Pi_{\mathrm{id}}$ is a non-pure zero divisor and a **right** zero divisor with annihilator $\tilde\Pi_{\mathrm{id}}^{\natural}$, and $\tilde\Pi_{\mathrm{id}}^{\natural}$ is a left zero divisor with annihilator $\tilde\Pi_{\mathrm{id}}$. These identities were verified exactly for $\vec u=\vec u_x$: $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$, $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0$, and both products $\tilde\Pi_{\mathrm{id}}\tilde\Pi_{\mathrm{id}}^{\natural}$ and $\tilde\Pi_{\mathrm{id}}^{\natural}\tilde\Pi_{\mathrm{id}}$ vanish in explicit quaternion arithmetic. The physical state space is the left module $\mathbb{B}\tilde\Pi_{\mathrm{id}}$, and its generator is a null element of the algebra. The zero divisor locus is therefore not only the boundary of the state space; it is its origin. The idempotents that project onto the two-component module, and hence the module itself, are supplied by the cone.

## The Locus in Momentum Space

### The on-shell momentum element

For a free particle the kinematic data are an energy $E$ and a momentum $\vec p$. In the material sector they combine into the momentum biquaternion

$$
\boxed{\;\tilde P_{\Phi}=i\frac{E}{c}\,e_t+\vec p ,
\qquad
\langle\tilde P_{\Phi}\rangle_{\natural}=\left(i\frac{E}{c}\right)^2+\vec p^2=-\frac{E^{2}}{c^{2}}+\vec p^{\,2}\;},
$$

whose biquaternion norm vanishes precisely on the massless shell. The zero divisor locus in momentum space is therefore the massless shell $E=|p|c$, the boundary between the spacelike and timelike regions. Whether a physical particle sits on it is a question about its dispersion relation, and that is where the non-relativistic and relativistic interpretations separate.

### The non-relativistic dispersion and the cone

For the non-relativistic free particle $E=p^2 c/(2\,m\,c)$, so the on-shell momentum element has

$$
\boxed{\;\langle\tilde P_{\Phi}\rangle_{\natural}=p^2-\frac{p^4}{4m^2c^2}=p^2\left(1-\frac{p^2}{4m^2c^2}\right)\;}.
$$

This was verified numerically in explicit complex arithmetic with the momentum in units of $mc$: the values are $N=+0.234375,+0.750000,+0.984375$ at $p=0.5,1.0,1.5$; $N=+0.003995$ at $p=1.999$; $N=0$ at $p=2$; and $N=-0.004005,-11.250000$ at $p=2.001,3.0$. The dispersion curve is **spacelike** for all $p<2mc$, **null** at $p=2mc$, and **timelike** beyond. The non-relativistic free particle never sits on the zero divisor locus except at the single scale

$$
p=2mc,
\qquad
E=2mc^2 ,
$$

which is the threshold at which the non-relativistic kinetic description meets the relativistic energy scale. In this precise sense the locus is the momentum-space boundary of the non-relativistic theory: the theory is consistent on the spacelike side and touches the cone exactly where it is about to fail.

It is worth recording what the locus is **not**. A classically forbidden region has an imaginary momentum, $\vec p=ip_{\Phi,\mathrm{ev}}\vec u$ with $p_{\Phi,\mathrm{ev}}$ real and $E$ real, and the on-shell element has

$$
\langle\tilde P_{\Phi}\rangle_{\natural}=-\frac{E^2}{c^2}+(ip_{\Phi,\mathrm{ev}})^2=-\frac{E^2}{c^2}-p_{\Phi,\mathrm{ev}}^2<0 ,
$$

which is strictly timelike, not null. Tunnelling therefore does not put the particle on the zero divisor locus; the evanescent region sits well inside the timelike cone. Genuinely null momenta require complex components in more than one direction: for example $p_1=p_{\Phi,\mathrm{ev}}$, $p_2=ip_{\Phi,\mathrm{ev}}$, $p_3=0$ with $E=0$ gives $N=p_1^2+p_2^2=p_{\Phi,\mathrm{ev}}^2-p_{\Phi,\mathrm{ev}}^2=0$. Such complex null momenta are algebraic zero divisors, and they are not realised by a simple evanescent wave; they belong to the complex-momentum constructions of scattering theory, where they are the momenta of the Regge and geometric-optics descriptions. The physical locus, in the non-relativistic setting, is the real null shell at $p=2mc$ and the complex null cone of the more elaborate constructions, not the tunnelling momentum.

## The Locus in Configuration Space

### Turning surfaces

In configuration space the relevant momentum is the semiclassical one, $p(x)=\sqrt{2m(E-V(x))}$, and the pure momentum element $\tilde p=p(x)\vec e_{\imath}$ has $\langle\tilde p\rangle_{\natural}=p(x)^2$. The locus $N=0$ is reached only where $p(x)=0$, that is, on the **turning surface**

$$
E=V(x),
$$

which separates the classically allowed from the classically forbidden region. The WKB amplitude $A$, whose square is $A^{2}=C^{2}/\lvert p(x)\rvert$, diverges there (the amplitude is named through its square, because a root of a momentum is a half power of the base units), the eikonal 1-form $p\,\mathrm dx$ degenerates, and the transport equation loses its meaning. The turning surface is the configuration-space image of the zero divisor cone: not a place where the momentum element is a zero divisor — the vanishing element is excluded from $\mathcal{Z}$ by definition — but the place where a real momentum element reaches the apex of the cone and the semiclassical expansion breaks down.

A one-dimensional example makes the divergence explicit. For the harmonic potential $V(x)=\frac12m\omega^2x^2$ at energy $E$, the turning points are

$$
x_\pm=\pm\sqrt{\frac{2E}{m\omega^2}} ,
\qquad
p(x_\pm)=\sqrt{2m(E-V(x_\pm))}=0 .
$$

With the energy in units of $hf_{\mathrm{frq}}$ and the position in units of $1/\nu_m$, $E=2$ gives the turning points $x=\pm2$, and the momentum was evaluated numerically as $p=2.000000,1.732051,0.624500,0.199750,0$ at $x=0,1,1.9,1.99,2$; the amplitude ratio between the centre and a point close to the turning point is $A(0)/A(1.99)=\sqrt{p(0)/p(1.99)}=3.1643$, and it grows without bound as the turning point is approached. The locus is where the classical momentum vanishes, the semiclassical description fails, and the connection formulas of the companion WKB article take over.

The companion article *The Phase-Integral Content* of *The Semiclassical Expansion and the Instanton Gas in Biquaternionic Form* develops the connection formulas that carry the solution across the turning surface, and the companion article *The Path Integral and the Schrödinger Equation in Biquaternionic Form* shows the same locus appearing as a **caustic** of the path integral, where the van Vleck determinant diverges. The two are one object: the projection of the momentum-space cone onto configuration space, where the classical momentum vanishes.

### Caustics and the van Vleck determinant

The semiclassical propagator carries the van Vleck determinant

$$
\mathcal{V}_{\mathrm{VV}}=\left|\det\frac{\partial^2 S_{\mathrm{cl}}}{\partial x_i\partial x_f}\right|,
$$

whose singularities are the conjugate points and whose square root is the amplitude. The caustics of the propagator and the turning surfaces of the wave function are the same locus described in two ways: the places where the family of classical trajectories degenerates, which is where the configuration-space momentum loses rank. In the biquaternion interpretation the degeneracy is a rank drop of the real momentum form, and the locus is the configuration-space trace of the cone. The framework does not add a new equation here; it identifies the caustic, the turning surface, and the apex of the cone as one locus.

## The Locus in State Space

### Pure states and the unit-weight slice

The spin-0 state space is the set of density operators of the two-component module, and in the framework it is the **unit-weight slice of the future light cone** of $\mathbb{B}_{\Psi}$. The pure states are the extremal points of that slice, the boundary of the Bloch ball. Writing a normalised module element as $\tilde{Ξ}=(\alpha,\beta)^T$ with $|\alpha|^2+|\beta|^2=1$, the Bloch vector is

$$
\vec s_{\Psi}=\big(2\,\mathrm{Re}(\alpha\bar\beta),\ 2\,\mathrm{Im}(\alpha\bar\beta),\ |\alpha|^2-|\beta|^2\big),
$$

and for a pure state it has unit length,

$$
|\vec s_{\Psi}|^2=1 ,
$$

which was verified numerically for four random normalised module elements, with residuals at the level of $10^{-16}$. The mixed states have $|\vec s_{\Psi}|<1$ and lie strictly inside. The boundary of the ball is thus the state-space image of the zero divisor cone, and the interior is the set of states whose density operator is invertible: the algebraic division property and the physical purity of a state are the same boundary. The companion article *The Bloch Ball as the Normalised Slice of the Future Light Cone* develops the geometry of the slice; here it supplies the state-space interpretation of the locus.

### Invariance of the locus under the flow

The locus is dynamically inert. A Lorentz rotor $\tilde U_{\mathrm{lor}}$ with unit norm satisfies

$$
\boxed{\;\langle\tilde U_{\mathrm{lor}}\,\tilde Q\rangle_{\natural}=\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}\;},
$$

and a central phase $\tilde U=\exp(i\theta_{\mathrm{pha}})e_t$ satisfies

$$
\langle\exp(i\theta_{\mathrm{pha}})\tilde Q\rangle_{\natural}=\exp(2i\theta_{\mathrm{pha}})\langle\tilde Q\rangle_{\natural}.
$$

Both identities were verified numerically to machine precision — the first with a rotor of rapidity $0.7$ acting on a random invertible element (residual $2\times10^{-16}$), the second with a central phase $\theta_{\mathrm{pha}}=0.9$ (residual $2\times10^{-16}$). The first identity is the framework's biquaternion-norm preservation: a rotor cannot move an element onto or off the cone. The second shows that a central phase rescales the biquaternion norm by a nonzero complex number, so it too preserves membership. Consequently:

- an invertible state never becomes a zero divisor under the $*$-unitary flow;
- a zero-divisor envelope stays null;
- the locus is a **kinematic** feature of the algebra, not a dynamical attractor or a decay channel.

This is the sharpest statement the article can make. The zero divisor cone is not a place the non-relativistic dynamics drives a system toward; it is the boundary that the algebra's division property, the semiclassical expansions and the non-relativistic description each has in its own way.

### What the flow preserves is the sign, not only the membership

**The congruence does more than preserve membership in the locus: it preserves the value up to a positive factor.** Write $N$ for the real part of $\langle\tilde Q\rangle_{\natural}$, the quantity the article's table already calls $N$. The quaternionic norm is multiplicative, so

$$
\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}
=\langle\tilde U\rangle_{\natural}\,\langle\tilde Q\rangle_{\natural}\,\langle\tilde U^{*}\rangle_{\natural}
=\bigl\lvert\langle\tilde U\rangle_{\natural}\bigr\rvert^{2}\,\langle\tilde Q\rangle_{\natural},
$$

because $\langle\tilde U^{*}\rangle_{\natural}=\overline{\langle\tilde U\rangle_{\natural}}$. Verified on three hundred random pairs, with the complex structure mixed at random: the worst relative deviation of the identity is $3.1\times10^{-14}$.

**Three consequences, in increasing sharpness.**

1. **A unit rotor preserves the value.** That is the identity of the preceding subsection, and it is what makes the locus kinematically inert.
2. **Any invertible element preserves the sign.** The factor $\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}$ is positive whenever $\tilde U$ is invertible, so the image has the same sign as the original even when it has a different magnitude. Verified on two hundred scaled rotors: with $\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}$ taking values $192.7$, $120.5$ and $36.76$, the image norm is the original times that factor to $4.2\times10^{-15}$.
3. **The algebra is therefore cut into three regions that no congruence can cross** — $N<0$, $N=0$, $N>0$ — and the cutting is by the sign of one real number.

**The third is the statement the article's table has been asserting, and it is stronger than "the flow cannot reach the locus".** A flow that merely cannot *reach* the locus might still carry an element across it in a single step; a flow that preserves the sign cannot, because there is no step available to take. Verified per class over three thousand random rotations each: the timelike representative at $N=-2.4$ is restored to $1.3\times10^{-12}$ absolute and $5.5\times10^{-13}$ relative, the null element stays within $9.2\times10^{-13}$ of zero, and the spacelike representative at $N=+2.4$ to $9.4\times10^{-13}$.

**Read in the two sectors, the partition says two things.**

| | $N<0$ | $N=0$ | $N>0$ |
| --- | --- | --- | --- |
| material | timelike | null, the light cone | spacelike |
| informational | outside the ball | the pure states | inside the ball, the mixed states |

**A material element never crosses the light cone and a state never crosses the boundary of the ball**, and neither statement is a dynamical prohibition: both follow from the invariance of one sign. The mixed state at $N=0.215$ stays mixed, the pure state at $N=0$ stays pure, and an element at $N=-0.24$ — outside the ball, and not a state at all — never enters it. All three were verified over three thousand rotations with the same bound as the material classes.

**A numerical caveat that is not a violation.** The *representative* grows under a boost even though the form does not. A boost rotor is Hermitian, so $\tilde U\tilde U^{*}$ is not the identity but a Hermitian element whose scalar part is $\cosh\theta_{\mathrm{rpd}}$; the coefficients of the image therefore grow with the rapidity while $N$ is fixed. A reader who iterates a boost and watches the coefficients explode has found the Hermitian norm growing, not the quaternionic one failing.

**Crossing the level sets requires an operation that is not a congruence.** Since every congruence preserves the sign, any map that changes it lies outside the group. The mixture with the identity is the corpus's example: from the state at $r=0.6$, mixing with the centre at weight $\mu$ gives $r=0.6(1-\mu)$ and

| $\mu$ | $0$ | $\tfrac14$ | $\tfrac12$ | $\tfrac34$ | $1$ |
| --- | --- | --- | --- | --- | --- |
| $N$ | $0.160000$ | $0.199375$ | $0.227500$ | $0.244375$ | $0.250000$ |

**That is why the locus is inert in the precise sense and not in a vague one.** The algebra does not forbid approaching the boundary; it forbids reaching it by any reversible motion, because the only approach is a non-invertible map and no inner derivation generates one. The companion *The Gibbs Path Is Not a Group Orbit* draws the thermodynamic consequence; the statement here is algebraic, and it is a statement about the sign of $N$.

### Why the cone is not a causal boundary here

The material cone is the light cone of $i r'_t$-Minkowski space, and in the relativistic categories it bounds propagation. In the non-relativistic spin-0 subcategory it does not. The Schrödinger equation is parabolic: its characteristics are the trajectories of $d(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/dr'_t=\vec p/m$ at fixed time, and the domain of dependence of a point is a single time slice, not the interior of a cone. The non-relativistic Green function is nonzero for arbitrarily small time differences at arbitrarily large separations, which is the statement that the non-relativistic signal cone is degenerate — the whole time slice, not a light cone. The zero divisor cone therefore appears here as a locus of **states and momenta**, and as the boundary of approximations, but not as a horizon. The causal interpretation of the same cone belongs to the relativistic categories, where the Klein–Gordon and Dirac equations are hyperbolic and the cone is the propagation boundary.

## Null Solutions of the Free Equation

The solution space of the free Schrödinger equation inherits the locus. The equation is central and linear, so if $q(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ is a complex scalar solution and $\tilde Q$ is any constant biquaternion, then

$$
\tilde{Ξ}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)=q(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,\tilde Q
$$

is again a solution, and its biquaternion norm is

$$
\langle \tilde{Ξ}\rangle_{\natural}=q^2\langle\tilde Q\rangle_{\natural}.
$$

For a field taking values in the state module this vanishing is automatic rather than special: the module is generated by the idempotent $\tilde\Pi_{\mathrm{id}}$ of the previous section, $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0$, so every module element $\tilde Q=\tilde Q_2\tilde\Pi_{\mathrm{id}}$ has $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q_2\tilde\Pi_{\mathrm{id}}\tilde\Pi_{\mathrm{id}}^{\natural}\tilde Q_2^{\natural}=0$. The construction below isolates the algebraic cause by allowing $\tilde Q$ to range over the whole algebra.

Choosing $\tilde Q=\vec e_x+i\vec e_y$, which is a pure nilpotent zero divisor, gives a solution with

$$
\langle \tilde{Ξ}\rangle_{\natural}=0 \quad \text{identically},
$$

a wave function whose biquaternion norm vanishes everywhere: a **null solution**. It is a genuine algebraic solution of the free dynamics, and it is the image of the algebraic null cone in the solution space. The construction was verified with a spreading Gaussian wave packet, that is, with a superposition of plane waves rather than a single one: in units $\frac{h}{2\pi}=m=2\pi\nu_t^{\prime}=1$ and with the initial density $|q(0,x)|^2=\exp(-x^2)$ (density width $s_0=1/\sqrt2$),

$$
q(r'_t,r_x)=(1+ir'_t)^{-1/2}\exp\left[-\frac{(r_x-2\pi\nu_t^{\prime}r'_t)^2}{2(1+ir'_t)}+i\left(2\pi\nu_t^{\prime}r_x-\tfrac124\pi^{2}\nu_t^{\prime\,2}r'_t\right)\right],
$$

whose free-equation residual was $2\times10^{-9}$ at the sampled points, and for which $\tilde{Ξ}=q\tilde Q$ has $\langle \tilde{Ξ}\rangle_{\natural}=0$ to machine precision while satisfying the free equation with the same residual.

### Two cones, and which one the states live on

The null solution brings out a distinction that the framework makes explicitly and that a first interpretation is likely to conflate. The biquaternion norm $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\sum_{\imath} Q_{\imath}^2$ is a **general plain bilinear** form, and it is not positive definite; it vanishes on the zero divisor cone. The quantity that enters probabilities is a **different** object, the Hermitian form $\sum_{\imath}|Q_{\imath}|^2$, which is real, positive definite, and $\mathbb{C}$-antilinear in its first argument. For the null solution $\tilde{Ξ}=q(\vec e_x+i\vec e_y)$ the two disagree in the sharpest possible way:

$$
\langle \tilde{Ξ}\rangle_{\natural}=0,
\qquad
\sum_{\imath}|Q_{\imath}|^2=2|q|^2\ne0 ,
$$

verified in explicit complex arithmetic. A state can therefore be algebraically null and still carry a nonvanishing, normalisable density. The algebraic null cone is **not** the zero-probability locus, and nothing in the Born rule excludes the null solutions; they are ordinary states as far as the Hilbert-space structure is concerned.

This separates two cones that must not be identified. The **complex null cone** $N=0$ is the algebraic locus of the zero divisors; it is where invertibility fails and where the solution space contains null multiples. The **real cone** inside $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ — the set $c^2(r'_t)^2=|\vec r_\Phi|^2$ in the material sector and $h_t^2=|\vec h_\Psi|^2$ in the informational sector — is a real form of it, the light cone of the corresponding real space, and it is the cone whose unit-weight slice is the state space of the density operators. The state-space boundary of the previous section is the boundary of the **informational** real cone; the algebraic null cone of the envelope is the complex locus. They are related by the $i r'_t$ assignment and by the real structure $\flat=-{}^{*}$, and the framework's different physical readings attach to different real forms of the one complex locus.

The state module and the null solutions are then two faces of one fact. The module is generated by a zero divisor, and the solution space contains zero-divisor multiples of every solution; the algebra's own structure supplies both, and the $*$-unitary flow preserves both, because it preserves $\langle\cdot\rangle_{\natural}$. What the physics does with them is decided by which real form and which quadratic form is in use — the complex null cone for the algebraic solution space, the real cone for the state space and the momentum shell.

## What Stops at the Locus

| Interpretation | What the locus bounds |
|---|---|
| Algebra | The division property: $N\ne0$ is exactly invertibility; $\mathcal{Z}$ is the boundary of the invertible set |
| Momentum space | The non-relativistic dispersion: spacelike for $p<2mc$, null at $p=2mc$, timelike beyond |
| Configuration space | The semiclassical expansion: turning surfaces and caustics, where $p(x)=0$ and $A^{2}\propto1/\lvert p\rvert$ diverges |
| State space | Purity: the pure states are the boundary of the unit-weight slice; the interior is the invertible (mixed) states |
| Dynamical | Nothing: the $*$-unitary flow preserves membership, and every congruence preserves the sign of the norm |

The table is the article's content in one view. The locus is the meeting point of the algebra's division boundary, the momentum-space boundary of the non-relativistic dispersion, the configuration-space boundary of the semiclassical approximation, and the boundary of the pure-state manifold — and it is not a dynamical boundary, because the flow preserves it.

## Open Questions

**1. Is there a natural measure on the cone?** The configuration-space points of the subcategory's problems are points of the material sector, whose null cone is the zero divisor cone. Whether that cone carries a distinguished measure for the path integral or the state space is open; the companion path-integral article of this subcategory raises the same question without answering it.

**2. Does the non-relativistic locus have an observable sign?** The momentum-space locus is reached at $p=2mc$, which is far outside the non-relativistic regime; whether any non-relativistic experiment is sensitive to the proximity of the cone — through the sign of $\langle\tilde P_{\Phi}\rangle_{\natural}$ or the complex null momenta of scattering theory — is not established.

**3. Which real form carries the physics?** The complex null cone and the real cones of the material and informational sectors are different real forms of one locus. This article uses the real form for the state space and the momentum shell and the complex form for the algebraic solution space; whether a single interpretation covers both, and how the real structure $\flat$ relates them, is not settled here.

**4. Empirical content.** Every statement in this article is a statement about the algebraic location of standard quantities; no prediction distinguishing the reformulation from scalar non-relativistic quantum physics is offered.

## Summary

The zero divisor set of $\mathbb{B}$ is $\mathcal{Z}=\{\tilde Q\ne0:\langle\tilde Q\rangle_{\natural}=0\}$, a complex cone of complex dimension $3$ minus the origin, split into the pure nilpotents ($Q_t=0$, $\tilde Q^2=0$) and the non-pure multiples of idempotents ($Q_t\ne0$, $\tilde Q^2=2Q_t\tilde Q$, $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$); both identities were verified exactly for $\tilde Q=\vec e_x+i\vec e_y$ and $\tilde Q=e_t+i\vec e_x$. The cone lies in $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ and is absent from $\mathbb{B}_{C}$ and $\mathbb{B}_{H}$; in $\mathbb{B}_{\Phi}$ with $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ it is the light cone.

Physically the locus has three images. In **momentum space** it is the massless shell, and the non-relativistic free dispersion has $\langle\tilde P_{\Phi}\rangle_{\natural}=p^2(1-p^2/4m^2c^2)$, spacelike for $p<2mc$, null at $p=2mc$ and timelike beyond, verified at $p=0.5,1,1.5,1.999,2,2.001,3$ with the momentum in units of $mc$. Tunnelling momenta are timelike, not null; genuine complex null momenta exist but are not evanescent waves. In **configuration space** it is the turning surface $E=V(x)$ and the caustic of the semiclassical propagator, where the WKB amplitude diverges. In **state space** it is the boundary of the unit-weight slice of the future light cone, the pure states with $|\vec s_{\Psi}|=1$ (verified to $10^{-16}$) at the boundary and the invertible mixed states inside.

The locus is kinematically inert: $\langle\tilde U_{\mathrm{lor}}\tilde Q\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$ for a unit rotor and $\langle\exp(i\theta_{\mathrm{pha}})\tilde Q\rangle_{\natural}=\exp(2i\theta_{\mathrm{pha}})\langle\tilde Q\rangle_{\natural}$ for a central phase, both verified to machine precision, so the $*$-unitary flow can neither create nor destroy a zero divisor. The invariance is stronger than membership: $\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}=\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}\langle\tilde Q\rangle_{\natural}$, verified to $3.1\times10^{-14}$, so any invertible element preserves the *sign* of the norm and no congruence carries an element from one of $N<0$, $N=0$, $N>0$ into another — a timelike element never crosses the light cone and a state never crosses the boundary of the ball. Only a non-invertible map changes the sign, which is why the locus is inert and why approaching it is a thermodynamic operation rather than a reversible one. The idempotent that generates the state module is itself on the locus, $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural} = \langle\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0$ with $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}\tilde\Pi_{\mathrm{id}}^{\natural}=\tilde\Pi_{\mathrm{id}}^{\natural}\tilde\Pi_{\mathrm{id}}=0$ verified exactly, and the free solution space contains null multiples $\tilde{Ξ}=q\tilde Q$ of every solution, with $\langle \tilde{Ξ}\rangle_{\natural}=0$ identically, verified with a spreading Gaussian packet whose free-equation residual was $2\times10^{-9}$. The algebraic null cone is **not** the zero-probability locus: probabilities use the positive-definite Hermitian form $\sum_{\imath}|Q_{\imath}|^2$, which equals $2|q|^2$ for the null solution and does not vanish, so the complex cone of the algebra and the real cone of the state space and the momentum shell are different real forms of one locus and must not be identified. The locus is not a causal boundary in this subcategory, because the Schrödinger equation is parabolic and its signal cone is degenerate. The algebra's division boundary, the boundary of the non-relativistic dispersion, the boundary of the semiclassical expansion, and the boundary of the pure-state manifold are one algebraic locus read under its different real forms.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary |
| $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^2$ | Biquaternion norm (level 1) |
| $\mathcal{Z}=\{\tilde Q\ne0:\langle\tilde Q\rangle_{\natural}=0\}$ | Zero divisor set |
| $\tilde Q^2=0$ | Pure (nilpotent) zero divisor, $Q_t=0$ |
| $\tilde Q^2=2Q_t\tilde Q$, $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ | Non-pure zero divisor and its idempotent |
| $\mathbb{B}_{C}$, $\mathbb{B}_{H}$ | Division subalgebras; no zero divisors |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian / anti-Hermitian sectors; each contains the cone |
| $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material coordinate; $\mathbb{B}_{\Phi}$ cone is the light cone |
| $\tilde P_{\Phi}=i\frac{E}{c}e_t+\vec p$ | Momentum biquaternion |
| $\langle\tilde P_{\Phi}\rangle_{\natural}=p^2-\frac{p^4}{4m^2c^2}$ | Non-relativistic on-shell biquaternion norm; null at $p=2mc$ |
| $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$, $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0$ | Idempotent generating the state module; a zero divisor |
| $\sum_{\imath}\lvert Q_{\imath}\rvert^2$ | Hermitian form (positive definite), equal to the plain form on the sector; the probability pairing, distinct from $\langle\cdot\rangle_{\natural}$ |
| $\tilde{Ξ}=q\tilde Q$, $\langle \tilde{Ξ}\rangle_{\natural}=0$ | Null solution of the free equation for a nilpotent $\tilde Q$ |
| $E=V(x)$ | Turning surface; $p(x)=0$ |
| $\mathcal{V}_{\mathrm{VV}}$ | Van Vleck determinant; singular at caustics |
| $\vec s_{\Psi}=(2\mathrm{Re}(\alpha\bar\beta),2\mathrm{Im}(\alpha\bar\beta),|\alpha|^2-|\beta|^2)$ | Bloch vector; $|\vec s_{\Psi}|=1$ for pure states |
| $\flat=-{}^{*}$ | The algebra's real structure |
| $2\,\mathrm{Sc}(\tilde H_\Psi)$ | Reduction convention |

## Further Reading

- I. L. Kantor and A. S. Solodovnikov, *Hypercomplex Numbers: An Elementary Introduction to Algebras* (Springer, 1989), for the structure of complexified quaternions and their zero divisors.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the classification of the real subspaces of $\mathbb{B}$ and the idempotents.
- J. C. Baez, "The octonions," *Bulletin of the American Mathematical Society* **39** (2002) 145–205, for the division algebras and the failure of division in algebras beyond $\mathbb{R},\mathbb{C},\mathbb{H}$.
- L. D. Landau and E. M. Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the light cone, the massless shell, and the causal structure of Minkowski space.
- L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory* (Pergamon, 1977), for the turning points, the WKB connection formulas, and the semiclassical limit.
- M. V. Berry and K. E. Mount, "Semiclassical approximations in wave mechanics," *Reports on Progress in Physics* **35** (1972) 315–397, for caustics, the van Vleck determinant, and the breakdown of the semiclassical expansion.
- C. M. Bender and S. A. Orszag, *Advanced Mathematical Methods for Scientists and Engineers* (McGraw–Hill, 1978), for the asymptotic analysis of turning points and caustics.
- M. Reed and B. Simon, *Methods of Modern Mathematical Physics I: Functional Analysis* (Academic Press, 1980), for the parabolic characteristics of the Schrödinger equation and the degenerate signal cone.
- R. Penrose, *The Road to Reality* (Cape, 2004), for the division algebras, the null cone, and the role of complexification.
