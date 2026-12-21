# __Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra: The Light Cone as a Zero-Divisor Cone__

----> <a href="../articles_physics_simplified/idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone-in-the-biquaternion-algebra-the-light-cone_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ is not a division algebra. It contains nonzero elements whose biquaternion norm vanishes, and those elements annihilate other nonzero elements. This article is about the physical meaning of that fact in its simplest case: the set on which the biquaternion norm vanishes is the **light cone** of the material sector, and its algebraic character as the **zero-divisor set** is what makes the cone a boundary of the algebra and not merely a surface in spacetime.

The starting observation is one line long. For the material coordinate $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$, the biquaternion norm is

$$
\langle\tilde R_\Phi\rangle_{\natural} = \langle\tilde R_\Phi,\tilde R_\Phi\rangle_{\natural} = \tilde R_\Phi\,\tilde{R}_\Phi^{\natural} = -{r'_{t}}^2 +r_x^2+r_y^2+r_z^2 ,
$$

so the equation $\langle\tilde{Q}\rangle_{\natural} = 0$ is exactly the equation of the light cone, $|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z| = |r'_t|$. The Minkowski interval is not imported into the algebra and then made to vanish; it is the algebra's own quadratic form, and the cone is its zero set. What the zero-divisor structure adds is a classification of the points of the cone and a reason why the cone is special: it is the locus where elements of the algebra fail to be invertible, and the failure is precisely the existence of lightlike propagation.

Three threads are developed below.

- **The algebraic criterion.** A nonzero biquaternion has vanishing biquaternion norm if and only if it is a zero divisor, and the zero divisors split into two families — the **nilpotents**, whose scalar part vanishes and whose square is zero, written $\tilde Q_{\mathrm{nil}}$ where the nilpotency is the point (§*The Nilpotent Convention* of *Special Element and Peirce Conventions*), and the **idempotent multiples**, whose scalar part does not. The cone of the material sector is made of the second family, and that is the family that generates the algebra's minimal ideals.
- **The cone in the remarkable subspaces.** The complex scalar line and the real-quaternion subspace are division algebras and contain no zero divisors. The two Hermitian-type subspaces $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ each contain a cone, and the $\mathbb{B}_{\Phi}$ cone is the physical light cone.
- **The cone as the locus of propagation.** The d'Alembertian is the biquaternion norm of the gradient, $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, and a four-wavevector $\tilde P_{\Phi}$ is null exactly when $\langle\tilde P_{\Phi}\rangle_{\natural} = \langle\tilde P_{\Phi},\tilde P_{\Phi}\rangle_{\natural} = 0$. For such a $\tilde P_{\Phi}$ every function of the phase $\mathrm{Sc}(\tilde P_{\Phi}\tilde{Q}^{\natural}) = \langle\tilde P_{\Phi},\tilde{Q}\rangle_{\natural}$ solves the wave equation, so the null directions are the directions in which the algebra propagates without dispersion. The light cone is where the biquaternion norm degenerates, the wave operator factorizes, and signals travel on the same cone.

## The Biquaternion Norm and Its Vanishing Set

The biquaternion norm on $\mathbb{B}$ is

$$
\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\,\tilde{Q}^{\natural} = Q_t^2 + Q_x^2 + Q_y^2 + Q_z^2 ,
\qquad
\tilde{Q} = Q_te_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z ,
$$

a nondegenerate complex quadratic form on $\mathbb{C}^4$. It is the determinant of the matrix realization of $\tilde{Q}$ and the quadratic invariant of the algebra. Its **zero set** is the quadric cone

$$
\mathcal{Z} = \{\, \tilde{Q}\in\mathbb{B} : \tilde{Q}\neq 0,\ \langle\tilde{Q}\rangle_{\natural} = 0 \,\},
$$



The cone carries the two zero-divisor names of the algebra, and in the potency vocabulary it is the scaled idempotent stratum together with the nilpotent one: an element with $Q_t\neq0$ is $\alpha\tilde Q_{\mathrm{id}}$, $\alpha=2Q_t$, and one with $Q_t=0$ is nilpotent. The two strata are separated by $Q_t$, which is the scalar part, and the apex belongs to the second. Since the form is isotropic, the algebra is split by it, and the elements of $\mathcal{Z}$ are exactly the **zero divisors**: a nonzero $\tilde{Q}$ has $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = 0$ if and only if there is a nonzero $\tilde Q_2$ with $\tilde{Q}\tilde Q_2 = 0$ (or with $\tilde Q_2\tilde{Q} = 0$).

On the **real material slice**, writing $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ with $(r'_t,r_x,r_y,r_z)\in\mathbb{R}^4$, the form becomes

$$
\boxed{\ \langle\tilde R_\Phi\rangle_{\natural} = (i r'_{t})^2 +r_x^2+r_y^2+r_z^2 = -{r'_{t}}^2 +r_x^2+r_y^2+r_z^2\ } ,
$$

and the trichotomy of causal type is the trichotomy of sign:

$$
\text{timelike}: \langle\tilde{Q}\rangle_{\natural} < 0,
\qquad
\text{null}: \langle\tilde{Q}\rangle_{\natural} = 0,
\qquad
\text{spacelike}: \langle\tilde{Q}\rangle_{\natural} > 0 .
$$

The vanishing set is therefore the pair of cones $|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z| = |r'_t|$, and the future timelike region, the past timelike region and the spacelike exterior are, respectively, the interior of the future cone, the interior of the past cone, and the exterior of both. In the $i r'_t$ convention the minus sign in $\langle\cdot\rangle_{\natural}$ is carried by the coordinate itself: $(i r'_{t})^2 = -{r'_{t}}^2$. This is the level-2 Minkowski interval appearing as the restriction of the level-1 identity form of the algebra. The cone is not put into the algebra; it is where the algebra's form degenerates.

## Zero Divisors: the Criterion and the Two Families

The two families are separated by the scalar part.

**Pure family.** If $Q_t = 0$ then $\tilde{Q} = \vec Q$ is a pure vector and

$$
\boxed{\ \tilde{Q}^2 = \vec Q\vec Q = -\vec Q\cdot\vec Q = -\langle\tilde{Q}\rangle_{\natural} = 0\ } ,
$$

where the middle equality uses $\vec Q\vec Q = -\vec Q\cdot\vec Q + \vec Q\times\vec Q$ and $\vec Q\times\vec Q = 0$. A pure zero divisor is therefore **nilpotent**, $\tilde{Q}^2 = 0$, and the pure zero divisors form the nilpotent cone $\vec Q\cdot\vec Q = 0$ inside the complex vector space $\mathbb{B}_{V}\cong\mathbb{C}^3$. The simplest example is $\tilde{Q} = \vec e_x + i\vec e_y$, for which $N = 1^2 + i^2 = 0$ and $\tilde{Q}^2 = 0$.

**Non-pure family.** If $Q_t\neq 0$, write $\tilde{Q} = Q_t(e_t + \vec w)$ with $\vec w = \vec Q/Q_t$. The biquaternion norm is $\langle\tilde{Q}\rangle_{\natural} = Q_t^2(1 + \vec w\cdot\vec w)$, so vanishing requires

$$
\vec w\cdot\vec w = -1 ,
\qquad\text{equivalently}\qquad
\vec w^2 = +e_t .
$$

Then

$$
\tilde{Q}^2 = Q_t^2(e_t + \vec w)^2 = Q_t^2(e_t + 2\vec w + \vec w^2) = Q_t^2(2e_t + 2\vec w) = 2Q_t\,\tilde{Q},
$$

using $e_t^2 = e_t$, the cross term $2\vec w$, and $\vec w^2 = +e_t$. Hence a non-pure zero divisor satisfies the algebraic identity

$$
\boxed{\; \tilde{Q}^2 = 2Q_t\,\tilde{Q} \;}
\qquad\Longleftrightarrow\qquad
\tilde Q_{\mathrm{id}} := \frac{\tilde{Q}}{2Q_t}\ \text{ is idempotent, }\ \tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}},\quad \tilde Q_{\mathrm{id}}\neq 0 .
$$

The nonzero complex multiples of idempotents are therefore exactly the non-pure zero divisors. The standard idempotent is

$$
\tilde Q_{\mathrm{id}}(\vec u) = \tfrac12\left(e_t + i\vec u\right),
\qquad
\vec u = u_x\vec e_x + u_y\vec e_y + u_z\vec e_z,\quad \vec u\cdot\vec u = 1 ,
$$

for which $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural} = \tfrac14(1 - (i\vec u)^2) = \tfrac14(1 - \vec u\cdot\vec u) = 0$ and $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$, using $(i\vec u)^2 = +\vec u\cdot\vec u$ and $\vec u\cdot\vec u=1$. The verification is one line in explicit quaternion arithmetic:

$$
\tilde Q_{\mathrm{id}}^2 = \tfrac14\left(e_t + 2i\vec u + (i\vec u)^2\right)
= \tfrac14\left(e_t + 2i\vec u - \vec u\vec u\right)
= \tfrac14\left(e_t + 2i\vec u + e_t\right)
= \tilde Q_{\mathrm{id}} .
$$

The two families are disjoint, because the vanishing of the scalar part is what separates them, and they exhaust the zero divisors. The set $\mathcal{Z}$ is the union of the nilpotent cone and the cone of idempotent multiples — a single complex cone of complex dimension three, stratified by the vanishing of $Q_t$.

**The pacwoman property.** A null element of the non-pure family carries a one-line multiplication rule that is used whenever a transformation is applied to a lightlike object. With $\vec u$ a real unit vector, the element $e_t + i\vec u$ is **gobbled** by its own vector part:

$$
\left(i\vec u\right)\left(e_t + i\vec u\right)
\;=\;
\left(e_t + i\vec u\right)\left(i\vec u\right)
\;=\;
e_t + i\vec u ,
$$

since $(i\vec u)^2 = +\vec u\cdot\vec u = +e_t$. In the material sector the same statement reads, for the null four-wavevector direction $\vec u_\Phi$ of a real unit vector,

$$
\vec u_\Phi\left(i + \vec u_\Phi\right) \;=\; i\left(i + \vec u_\Phi\right) \;=\; \left(i + \vec u_\Phi\right)\vec u_\Phi,
$$

which is the form in which it appears in the boost of a plane wave. The name, due to Baylis, records that a null element can absorb a factor matched to its own direction without changing. It is a property of the null cone alone: for a general element $e_t+\vec q$ the product with $\vec q$ is $\vec q-\vec q\cdot\vec q$, which equals $e_t+\vec q$ only when $\vec q\cdot\vec q=-1$, that is, only when $e_t+\vec q$ is itself null.

## The Cone in the Remarkable Subspaces

Which real subspaces meet $\mathcal{Z}$ is the question that gives the cone its **physical interpretation**.

**The scalar line and the real quaternions are division subalgebras.** On $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ a general element is $\tilde{Q} = (q_t + iq'_t)e_t$ and $\langle\tilde{Q}\rangle_{\natural} = (q_t+iq'_t)^2$, which vanishes only at $q_t = q'_t = 0$. On $\mathbb{B}_{H}$ a general element is a real quaternion $\tilde{Q} = q_te_t + \vec q$ with $\langle\tilde{Q}\rangle_{\natural} = q_t^2 + \vec q^2$, a sum of real squares, which likewise vanishes only at the origin. Neither subspace contains a zero divisor: they are the division subalgebras of $\mathbb{B}$, and on them the biquaternion norm is anisotropic. The set $\mathcal{Z}$ lives in the complement of those two subspaces.

**The material cone.** On $\mathbb{B}_{\Phi}$ the general element is $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ with $r'_t, r_x, r_y, r_z$ real, and

$$
\langle\tilde R_\Phi\rangle_{\natural} = (i r'_t)^2 +r_x^2+r_y^2+r_z^2 = -{r'_t}^2 +r_x^2+r_y^2+r_z^2 .
$$

The vanishing locus is the light cone of Minkowski space. For a nonzero null element with $r'_t\neq 0$, writing $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z = r'_t\vec u_x$ with $\vec u_x$ a real unit vector gives

$$
\tilde R_\Phi = i r'_t\left(e_t - i\vec u_x\right) = 2i r'_t\,\tilde Q_{\mathrm{id}}(-\vec u_x),
\qquad
\tilde Q_{\mathrm{id}}(-\vec u_x) = \tfrac12\left(e_t - i\vec u_x\right),
$$

so every future (or past) null point of the real material slice is a real multiple of an idempotent: the material cone is the non-pure family, realized over the reals. The apex $\tilde R_\Phi = 0$ is excluded from $\mathcal{Z}$ by the definition, since it is not a zero divisor. The real pure case would require $\langle r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\rangle_{\natural} =r_x^2+r_y^2+r_z^2 = 0$ with $(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\neq 0$ and real, which is impossible; the nilpotent family on the material cone therefore needs complex spatial components, and the real cone is entirely of the idempotent type.

**The informational cone.** On $\mathbb{B}_{\Psi}$ the general element is $\tilde H_\Psi= h_t\,e_t + i\vec h_\Psi$ with $h_t, \vec h_\Psi$ real, and $\langle\tilde H_\Psi\rangle_{\natural} = h_t^2 - \vec h_\Psi^{2}$. Its vanishing set is a cone with the real scalar $h_t$ as the distinguished coordinate — the future and past cones of the informational sector. It is a genuine cone of the same type, but its **physical interpretation** is the informational one and belongs to the companion article *States, Observables and the Born Weight*; here it is recorded only to make the point that both Hermitian-type subspaces, and only those, carry the zero-divisor cone.

The distribution is therefore forced by the topology of the four real slices: the two division slices $\mathbb{B}_{C}$ and $\mathbb{B}_{H}$ are anisotropic, and the two slices on which $i$ appears with a relative sign — $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ — carry the cone. The physical light cone is the branch of $\mathcal{Z}$ that lies in the material sector.

## The Cone and the Wave Operator

The biquaternion norm is not only the interval; it is also the d'Alembertian. Composing the gradient with its quaternion conjugate gives

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2 =: \Box_\Phi ,
$$

because the cross terms cancel and the spatial part gives $+\sum_{\imath\in\{x,r_y,r_z\}}\partial^2/\partial R_{\imath}^2$, the minus sign in $(\tilde\nabla_\Phi)^{\natural}$ combining with $\vec e_{\imath}^2 = -e_t$. The wave operator is thus the biquaternion norm of the gradient biquaternion, exactly as $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ is the biquaternion norm of $\tilde{Q}$. The factorization $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ is available in the algebra and is not available in a scalar wave operator; it is the algebraic statement that the second-order operator is a product of first-order ones.

Now let $\tilde P_{\Phi}$ be a four-wavevector, meaning an element of $\mathbb{B}_{\Phi}$ written as

$$
\tilde P_{\Phi} = i\,\omega\,e_t + 2\pi\vec\nu_\Phi,
\qquad
\langle\tilde P_{\Phi}\rangle_{\natural} = -\omega^2 + 4\pi^{2}\nu_{\Phi}^{2} .
$$

For a plane wave $Ξ = f(s)$ with $s = \mathrm{Sc}(\tilde P_{\Phi}\tilde{Q}^{\natural}) = -\omega r'_t + 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, the chain rule gives

$$
\partial/\partial R_t\,s = i\omega = K_0,
\qquad
\partial/\partial R_{\imath} s = 2\pi\nu_{\Phi k} ,
$$

so that

$$
\Box_\Phi f(s) = \left[(\partial/\partial R_t\,s)^2 + \sum_{\imath\in\{x,r_y,r_z\}}(\partial/\partial R_{\imath} s)^2\right] \frac{d^2f}{ds^2}(s)
+ \bigl(\Box_\Phi s\bigr) \frac{df}{ds}(s)
= \left[-\omega^2 + 4\pi^{2}\nu_{\Phi}^{2}\right] \frac{d^2f}{ds^2}(s)
= \langle\tilde P_{\Phi}\rangle_{\natural}\,\frac{d^2f}{ds^2}(s),
$$

since $s$ is linear and $\Box_\Phi s = 0$. Hence

$$
\boxed{\; \Box_\Phi f(s) = 0 \ \text{ for every smooth } f \;}
\qquad\Longleftrightarrow\qquad
\langle\tilde P_{\Phi}\rangle_{\natural} = 0 .
$$

A four-wavevector supports a dispersionless wave precisely when it is null, and the null condition is the zero-divisor condition: $\tilde P_{\Phi}\in\mathcal{Z}$. The wave is null because $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$ reads $\omega = |2\pi\vec\nu_\Phi|$, and it is the biquaternion norm of the wavevector, not a separate postulate, that fixes the propagation speed at one. Equivalently, the lightlike $\tilde P_{\Phi} = i\omega\,e_t + 2\pi\vec\nu_\Phi$ with $\omega = |2\pi\vec\nu_\Phi|$ has the form $i\omega(e_t - i\vec u_\Phi) = 2i\omega\,\tilde Q_{\mathrm{id}}(-\vec u_\Phi)$, an idempotent multiple, so the null wavevectors are exactly the non-pure zero divisors of the material sector, in parallel with the null positions of the previous section.

A superposition of three such modes checks the cancellation explicitly. Let
$$
Ξ(\tilde{Q}) = \exp(is_1) + \tfrac12 \exp(is_2) + \tfrac13 \exp(is_3),
\qquad
\vec\nu_1 = (1,0,0),\quad \vec\nu_2 = (0,1,0),\quad \vec\nu_3 = (0.6,0.8,0),
$$

with $\omega_i = |2\pi\vec\nu_i|$, so that each $\langle\tilde P_{\Phi,i}\rangle_{\natural} = 0$. Evaluating $\Box_\PhiΞ = \partial^2/\partial R_t^2Ξ + \Delta_\PhiΞ$ numerically at a generic event gives $|\Box_\PhiΞ| \sim 10^{-8}$ at the finite-difference resolution used, i.e. zero. The cross terms between different modes, which the single-mode test cannot see, are the content of the check and they cancel because each mode is separately in the kernel of $\Box_\Phi$.

The factorization has a second face. Because $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ and the two factors commute, the wave equation is also $\tilde\nabla_\Phi((\tilde\nabla_\Phi)^{\natural}Ξ) = 0$, and the cone is the set of directions in which the first-order operator $(\tilde\nabla_\Phi)^{\natural}$ has a nontrivial kernel of the special form $f(\mathrm{Sc}(\tilde P_{\Phi}\tilde{Q}^{\natural}))$. The light cone is the characteristic cone of the operator, and it is the same object as the zero set of the biquaternion norm.

## Invariance of the Cone

The cone is preserved by the group that preserves the biquaternion norm. A **rotor** is a unit-norm biquaternion,

$$
\tilde{U}\tilde{U}^{\natural} = e_t ,
$$

and it acts on the material sector by conjugation, $\tilde{Q}\mapsto\tilde{U}\tilde{Q}\tilde{U}^{*}$. Since

$$
\boxed{\ \langle\tilde{U}\tilde{Q}\tilde{U}^{*}\rangle_{\natural}
= \langle\tilde{U}\rangle_{\natural}\,\langle\tilde{Q}\rangle_{\natural}\,\langle\tilde{U}^{*}\rangle_{\natural}
= \langle\tilde{Q}\rangle_{\natural}\ } ,
$$

using the multiplicativity of the biquaternion norm and $\langle\tilde{U}\rangle_{\natural} = 1$, $\langle\tilde{U}^{*}\rangle_{\natural} = 1$, the action carries a null element to a null element and a timelike (or spacelike) element to one of the same type. The rotor also maps $\mathbb{B}_{\Phi}$ to itself, because $(\tilde{U}\tilde{Q}\tilde{U}^{*})^{*} = \tilde{U}\tilde{Q}^{*}\tilde{U}^{*} = -\tilde{U}\tilde{Q}\tilde{U}^{*}$ for $\tilde{Q}\in\mathbb{B}_{\Phi}$. The cone is therefore a Lorentz-invariant set, and the causal classification is frame-independent. Conversely, the cone determines the causal structure, and the group that preserves the cone is the group generated by the rotors together with the discrete transformations that do not preserve the arrows of time and space; the identity component is exactly the connected Lorentz group.

Two consequences are worth stating because they are the reason the cone is a physical object and not a coordinate artefact. First, the cone has an intrinsic characterization: it is the set where the algebra's biquaternion norm degenerates, and this characterization is invariant under every algebra automorphism, not merely under the rotors. Second, the cone is the boundary of the region in which the free particle of the companion article *The Relativistic Particle in Biquaternionic Form* can move: its timelike worldline stays strictly inside, and the mass-shell hyperboloid $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2$ approaches the cone as $m\to 0$. In this precise sense the zero-divisor cone is the boundary of the massive, invertible, subluminal sector of the algebra.

## The Cone in the Algebra's Other Guises

The same set appears wherever the biquaternion norm is evaluated, and three guises are worth naming, because they show that the cone is one object seen in different variables.

- **Momentum space.** The four-momentum $\tilde{P}_{\Phi} = iE\,e_t + \vec p_\Phi$ is null when $E = |\vec p|$: the massless shell. The zero-divisor condition on momentum is the statement that the particle is massless, and for a massive particle $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2 < 0$ keeps the momentum strictly timelike.
- **Field space.** The field-strength biquaternion $\tilde{F} = i\vec E - \vec B$ is a pure vector $(F_0 = 0)$, so its biquaternion norm is $\langle\tilde{F}\rangle_{\natural} = \langle\tilde{F},\tilde{F}\rangle_{\natural} = \tilde{F}\tilde{F}^{\natural} = \sum_{\imath\in\{x,y,z\}} F_{\imath}^2$, and it vanishes exactly for a **null (radiative) field**: $\vec E\perp\vec H$ and $|\vec E| = |\vec B|$. This is the zero-divisor cone realized inside the six-dimensional complex vector space of the field strength, and it is developed in the companion article *The Field-Strength Biquaternion and Its Invariants*. The energy–momentum tensor of such a field has rank one, as the companion exercise *Exercise: The Electromagnetic Energy–Momentum Tensor* shows.
- **Wave space.** The four-wavevector $\tilde P_{\Phi}$ is null when the plane wave is dispersionless, as derived above.

**A fourth guise is the cone of squares, and it is the one the cone comes from.** The vanishing set is not the only cone the algebra carries. On the Hermitian sector the symmetrised plain product has a cone of squares, $C=\{\tilde Q\bullet\tilde Q\}$, which is the Lorentz cone $\{te_t+i\vec s : t\geq\lvert\vec s\rvert\}$ of *The Biquaternion Algebra as a JB-Algebra*; and the zero-divisor cone of this article is its boundary under the exchange of the two sectors,
$$
\mathcal{Z}\cap\mathbb{B}_{\Phi}=i\bigl(\partial C\cup\partial(-C)\bigr).
$$
The identity is not a rephrasing. It says that the surface on which the biquaternion norm vanishes is the boundary of an object defined by a product and by no form, that the object is a symmetric cone, and that the two nappes of the light cone come from the two symmetric nappes that every pointed cone has. The norm supplies the equation; the product supplies the object the equation bounds.

In each case the statement is the same: a physically distinguished class of objects — massless particles, radiative fields, dispersionless waves — is exactly the class on which the algebra's biquaternion norm vanishes, and the class is closed under the Lorentz group. The fourth guise adds that the class is the boundary of the cone of squares of the Hermitian sector, which is the object the order and the states of the corpus are built on.

## The Cone as the Boundary of Invertibility

The name "zero divisor" records the property that makes the cone a boundary rather than an ordinary surface. An element $\tilde{Q}$ is invertible in $\mathbb{B}$ exactly when $\langle\tilde{Q}\rangle_{\natural}\neq 0$, with the two-sided inverse

$$
\tilde{Q}^{-1} = \frac{\tilde{Q}^{\natural}}{\langle\tilde{Q}\rangle_{\natural}},
\qquad
\tilde{Q}\tilde{Q}^{-1} = \frac{\tilde{Q}\tilde{Q}^{\natural}}{\langle\tilde{Q}\rangle_{\natural}} = e_t ,
$$

and the corresponding right inverse is the same expression. Off the cone the biquaternion norm is a nonzero complex number, the inverse exists, and the element is invertible that generates the whole algebra as a two-sided ideal. On the cone the inverse does not exist, and the failure is not a limit that can be repaired: $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = 0$ makes every candidate inverse of the form $\tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$ undefined, and the existence of a nonzero annihilator is exactly the statement that multiplication by $\tilde{Q}$ has a nontrivial kernel.

The **physical interpretation** of this algebraic boundary is the content of the preceding sections. A massive particle has $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2 \neq 0$, so its momentum is invertible and its worldline lies in the interior of the cone; a massless particle has $\langle\tilde{P}_{\Phi}\rangle_{\natural} = 0$, so its momentum is a zero divisor and lies on the boundary. A timelike worldline can be continuously deformed into a lightlike one only at the cost of sending $m\to 0$, where the invertibility of the momentum is lost. The cone is therefore not merely the set of paths that light follows; it is the locus where the algebra's multiplication loses invertibility, and the two statements are the same statement in this framework.

## What the Algebra Supplies and What It Is Standard

**Supplied by the algebra.** The identification of the interval with the biquaternion norm, hence of the light cone with the zero set of the algebra's quadratic form; the criterion that the non-pure zero divisors are exactly the idempotent multiples, with the identity $\tilde{Q}^2 = 2Q_t\tilde{Q}$; the placement of the real light cone in the non-pure family; the factorization $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ and the resulting characterization of null propagation as the kernel of the first-order operator; and the invariance of the cone under rotor conjugation, which is multiplicativity of the biquaternion norm.

**Standard physics transcribed.** The light-cone structure of Minkowski space, the dispersion relation $\omega = |2\pi\vec\nu_\Phi|$, the classification of the electromagnetic field as null/radiative when both invariants vanish, and the characteristic-cone interpretation of a second-order hyperbolic operator are all standard. The algebra reproduces them; it does not add a new propagation law.

**Interpretation.** The interpretation of the material cone as physical spacetime's causal structure, and of its zero-divisor character as the boundary of the invertible sector, is the framework's structural hypothesis. The mathematics is exact and standard; the physical assignment is the hypothesis.

## Open Questions

1. **The cone and the manifold structure of $\mathcal{Z}$.** The zero-divisor set is a complex cone with a singularity at the origin and a stratification by the scalar part. Does the physical state space, restricted to the material real slice, inherit a natural stratification, and does the apex play any role in the classical theory?

2. **Complexified spacetime.** The Maxwell article complexifies $\tilde{A}_{\Phi}$ and $\tilde{F}$. In the fully complexified theory the cone of the algebra and the real light cone of the material slice are different subsets — the complex null cone is larger. Which of the two is the causal cone of the complexified theory is not settled by the algebra alone.

3. **The cone and the medium.** The propagation speed is $c = 1/\sqrt{\epsilon\mu}$, so the biquaternion norm and the cone it defines are local in a medium. Does a spatially varying medium deform the cone into a field of cones, and can this be written as a position-dependent biquaternion norm on $\mathbb{B}_{\Phi}$ without leaving the algebra?

4. **The nilpotent family in physics.** The real light cone is entirely of the idempotent type; the nilpotent family requires genuinely complex spatial components. Are there classical configurations — complexified momenta, geometric-optics rays, Regge-type constructions — for which the nilpotent branch of $\mathcal{Z}$ is the physically relevant one?

5. **The cone and the metric levels.** The cone is the zero set of the level-1 identity form on $\mathbb{C}$, whose restriction to the real material slice is the Minkowski interval in the $i r'_t$ coordinate, $Q_t=i q'_t$. A reader moving to the level-3 tetrad metric $g_{\imath\jmath}(x)$ must not conflate the three; whether the Clifford translation of the cone adds anything to its algebraic definition is an open question of the series rather than of this article.

The conventions of the construction are those of the following companion articles:

- Companion article *Introduction to the Biquaternion Universe*, for the notation, the biquaternion norm and the causal trichotomy.
- Companion article *Algebra and Element Conventions*, for the algebra and basis, the conjugations, the real subspaces and the metric (its three levels are ruled on in *Comparison of the Four Products, Their Forms and Their Halves*).
- Companion article *Four-Vectors and the Interval*, for the real quaternion slice and the four-vector representation.
- Companion article *The Relativistic Particle in Biquaternionic Form*, for the particle's four-momentum, mass shell and causal classification.
- Companion article *The Field-Strength Biquaternion and Its Invariants*, for the field strength on the null cone and its invariants.
- Companion article *Exercise: The Electromagnetic Energy–Momentum Tensor*, for the null field's energy–momentum and its rank-one form.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null generator of the cone, and the projection read is the side of the cone. The two future rays along that axis are the null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the generator through $\vec u_{\mathrm r}$ is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ and the opposite generator is $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}$, so the side of the cone read below is the choice of ray. The identity of the two rays with the two projectors is the multiplication by $i$ written above.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## The Cone as a Horizon

**The question.** [The Unruh Effect in Biquaternionic Form](the-unruh-effect-in-biquaternionic-form.html) closes with a question of this article's object: the horizon is the zero-divisor cone, so do the zero divisors — which have no inverse — play the role of the horizon's degeneracy in a *derivation* of the temperature, rather than only in its description? The section answers what the algebra settles and names the one thing it cannot.

**The defining property is exact.** In the $2\times2$ image the quaternionic norm is the determinant, $\langle\tilde{Q}\rangle_{\natural}=\det\mathsf M_2(\tilde{Q})$, so the cone is exactly the singular locus: the set on which the element is not invertible, which is the preceding section's boundary of $\mathbb{B}^{\times}$. That is the property a horizon has. The algebra's statement is about multiplication by the element — a zero divisor annihilates something, so multiplication by it has a nontrivial kernel — and a horizon is the locus on which the frame's propagation degenerates. The two are not the same object, and the identification of them is the framework's hypothesis; what is exact is that the algebra supplies an object with the defining property rather than an analogy to it.

**The count is the slice's, not the algebra's.** $N=0$ is one complex equation on the eight real dimensions of $\mathbb{B}$, so the cone has real codimension two on the algebra away from the apex. On the material slice the norm is real, and one real equation on four real dimensions leaves the three-dimensional stratum of [The four strata on the Two Indefinite Slices](relations-between-the-n-norm-and-the-regular-and-radial-strata-the-two-indefinite-slices.html) with the apex as the only point of the zero-dimensional one. A horizon is a surface of codimension one in a four-dimensional slice, and the count that makes the cone one is the slice's real form and not the algebra's complex structure. The apex is the one point at which the stratum, and with it every ruling, degenerates.

**The flow is already there.** The cone is invariant under the rotor congruence because the biquaternion norm is multiplicative, the congruence is linear, and a ruling of a cone is a complex line through the origin; so the flow carries a ruling to a ruling and is tangent to the cone. Each ruling is null, since every element of it is a multiple of a null one. A horizon is a surface whose generators are null and along which the horizon-generating field is tangent — and that is a property the cone has before any physics is assigned to it.

**What the cone does not carry is the normalisation.** The temperature is $T=\kappa/(2\pi)^{2}$, and $\kappa$ is a rate. The cone is a level set of a quadratic form, and a level set fixes a locus and the orbits in it, not the parameter along an orbit. This is the second row of the empirical-equivalence ledger read on this object: a dimensionless algebra importing all its constants fixes no scale ([What Would Count as a Test](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html)). So the degeneracy of the zero divisors *is* the horizon's degeneracy, and that is exactly why the temperature does not follow from it: a degeneracy can be algebraic, and a temperature is a rate.

**Consequence, stated as the test.** If the imported scale is the surface gravity read from the induced geometry, the answer is $\kappa/(2\pi)^{2}$ — the standard $\kappa/2\pi$ divided by $2\pi$, the division being the corpus's action convention and nothing else — and the framework has transcribed the standard result. If the orbit supplies its own normalisation — the cone is invariant under $J$, and $J$ is periodic with period four — the answer differs from $\kappa/(2\pi)^{2}$ by a computable factor, and that would be a prediction. The corpus cannot choose between the two, because choosing needs an action and a conjugate momentum, and the framework has neither ([Cosmology in the Biquaternion Framework](cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source.html), [Quantum Gravity in the Biquaternion Framework](quantum-gravity-in-the-biquaternion-framework-the-two-sided-obstruction-and-the-modular-temperature.html)). The honest ledger entry is therefore: the locus and the flow are algebraic; the scale is imported; the open computation is the normalisation.

**The boundary.** The section derives no temperature and does not claim the cone *is* a horizon in the geometric sense. It states which part of a derivation the algebra owns and which part must be added, and the split is the same split the rest of the series reports: the algebra fixes the objects and the structure, and the scale and the dynamics are imported.

## Summary

The biquaternion norm of the biquaternion algebra is $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$. Its vanishing set is the zero-divisor set $\mathcal{Z}$, a complex cone of complex dimension three, stratified into a **pure** family ($Q_t = 0$, nilpotent, $\tilde{Q}^2 = 0$) and a **non-pure** family ($Q_t\neq 0$, idempotent multiple, $\tilde{Q}^2 = 2Q_t\tilde{Q}$). On the real material slice $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ the form restricts to

$$
\langle\tilde R_\Phi\rangle_{\natural} = -{r'_{t}}^2 +r_x^2+r_y^2+r_z^2 ,
$$

so $\mathcal{Z}$ meets the material sector exactly in the light cone $|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z| = |r'_t|$, and every nonzero real null point is a real multiple of an idempotent $\tilde Q_{\mathrm{id}}(-\vec u_x) = \tfrac12(e_t - i\vec u_x)$. The division subalgebras $\mathbb{B}_{C}$ and $\mathbb{B}_{H}$ contain no zero divisors; the cones in the two Hermitian-type sectors $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ are the two real faces of $\mathcal{Z}$, of which the material one is the physical light cone.

The cone is also the locus of propagation. Because $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ is the biquaternion norm of the gradient, a four-wavevector $\tilde P_{\Phi}$ satisfies $\Box_\Phi f(\mathrm{Sc}(\tilde P_{\Phi}\tilde{Q}^{\natural})) = \langle\tilde P_{\Phi}\rangle_{\natural}\frac{d^2f}{ds^2}$ for every smooth $f$; the wave equation holds for every such phase precisely when $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$, which is $\omega = |2\pi\vec\nu_\Phi|$ and the zero-divisor condition on $\tilde P_{\Phi}$. The cone is invariant under rotor conjugation because the biquaternion norm is multiplicative, and its three physical guises — the massless shell in momentum space, the null field in field space, and the dispersionless wavevector in wave space — are one algebraic locus.

The light cone is the set on which elements of the biquaternion algebra cease to be invertible; the algebra's failure of division is the algebraic form of the existence of lightlike propagation. Read as a horizon, that boundary supplies the locus and the flow a temperature is built on and not its scale, because a level set of a quadratic form fixes no rate.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra; basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm (level 1: identity on $\mathbb{C}$) |
| $\mathcal{Z} = \{\tilde{Q}\neq0 : \langle\tilde{Q}\rangle_{\natural}=0\}$ | Zero-divisor set: the cone |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{C}, \mathbb{B}_{H}$ | Division subalgebras: complex scalar line (centre); real quaternions |
| $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material coordinate, $\mathbb{B}_{\Phi}$ |
| $\langle\tilde{Q}\rangle_{\natural} = -{r'_{t}}^2 +r_x^2+r_y^2+r_z^2$ | Interval; zero set is the light cone |
| $\tilde Q_{\mathrm{id}}(\vec u) = \tfrac12(e_t + i\vec u)$ | Idempotent; $N=0$, $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ |
| $\tilde{Q}^2 = 2Q_t\tilde{Q}$ | Non-pure zero-divisor identity |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}$, $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | Gradient, conjugate gradient, d'Alembertian |
| $\tilde P_{\Phi} = i\omega e_t + 2\pi\vec\nu_\Phi$ | Four-wavevector, $\mathbb{B}_{\Phi}$ |
| $\langle\tilde P_{\Phi}\rangle_{\natural} = -\omega^2 + 4\pi^{2}\nu_{\Phi}^{2}$ | Null condition $\Leftrightarrow$ dispersionless wave |
| $\tilde{U}\tilde{U}^{\natural} = e_t$ | Lorentz rotor (unit norm) |
| $\tilde{Q}\mapsto\tilde{U}\tilde{Q}\tilde{U}^{*}$ | Rotor conjugation; preserves the cone |
| $c = 1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Hermann Minkowski, "Space and Time" (1908), reprinted in *The Principle of Relativity* (Dover), for the light-cone structure of spacetime.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the causal structure of Minkowski space and the null cone.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for isotropic vectors, zero divisors and the classification of the real algebras $\mathbb{C}\otimes\mathbb{H}$ and $M_2(\mathbb{C})$.
- F. Reese Harvey, *Spinors and Calibrations* (Academic Press, 1990), for isotropy, null cones and the geometry of quadratic forms on matrix algebras.
- T. Y. Lam, *A First Course in Noncommutative Rings* (Springer, 2001), for idempotents, minimal ideals and the structure of matrix algebras.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the null cone and the factorization of the wave operator in geometric algebra.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the characteristic cone and null directions in the spacetime algebra.
- Ludwik Silberstein, "Elektromagnetische Grundgleichungen in bivektorieller Behandlung", *Annalen der Physik* **22** (1907) 579–586, for the complex-vector formulation whose null fields are the radiative case.
- Iwo Białynicki-Birula and Zofia Białynicka-Birula, "The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism", *Journal of Physics A* **46** (2013) 053001, for the null-field conditions in the complex-vector formulation.
- [Relations between the N Norm and the Regular and Radial Strata: The Two Indefinite Slices, Dimensions, Mass and Purity](relations-between-the-n-norm-and-the-regular-and-radial-strata-the-two-indefinite-slices.html), for the four strata restricted to the two indefinite slices, the real dimensions $4$, $1$, $3$ and $0$, and the light cone as the three-dimensional stratum whose apex is the zero momentum.
- [The Biquaternion Algebra as a JB-Algebra](../articles_maths/the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra), for the cone of squares of the Hermitian sector, its symmetry, and the identity $\mathcal{Z}\cap\mathbb{B}_{\Phi}=i(\partial C\cup\partial(-C))$ that makes the light cone the boundary of that cone.
