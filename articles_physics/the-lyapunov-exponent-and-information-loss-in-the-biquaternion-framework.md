# __The Lyapunov Exponent and Information Loss in the Biquaternion Framework__

----> <a href="../articles_physics_simplified/the-lyapunov-exponent-and-information-loss-in-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A Lyapunov exponent is the rate at which a dynamical system loses track of its initial condition. Two trajectories that start a distance $\epsilon$ apart separate as $\epsilon\,\exp(\varkappa_{\mathrm{lyp}} r'_t)$, and $\varkappa_{\mathrm{lyp}}$ is the exponent; a positive exponent means exponential divergence, that is, sensitivity to initial conditions, and a negative exponent means exponential contraction, that is, the erasure of a distinction. The exponents are the rates in the information budget of a flow.

This article computes the Lyapunov exponents of the informational sector $\mathbb{B}_{\Psi}$ of the biquaternion algebra, and locates the information loss of the framework in the sign of those exponents. The sector's state space is the Bloch ball, $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t+i\vec s_{\Psi})$ with $|\vec s_{\Psi}|\le1$, and the natural measure of a tangent vector is the sector's biquaternion norm: a tangent vector to the state space is a scalar-free element of $\mathbb{B}_{\Psi}$, and its biquaternion norm is negative definite there, so $|\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural}|^{1/2}$ is the length of the tangent vector. The Lyapunov exponent of a tangent vector is

$$
\varkappa_{\mathrm{lyp}}(v) = \lim_{r'_t\to\infty}\frac{1}{2r'_t}\log\frac{\left|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}\right|}{\left|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}\right|},
$$

the factor $\tfrac{1}{2}$ being present because the biquaternion norm is quadratic.

Two classes of dynamics are natural on the sector, and they exhaust what the framework's linear structure supplies. The **reversible** class is rotor conjugation, $\tilde{Ϛ}_{\Psi}\mapsto\tilde u\tilde{Ϛ}_{\Psi}\tilde u^{*}$ with $\tilde u\tilde u^{*} = e_t$, which is an isometry of the biquaternion norm; and the **irreversible** class is a semigroup of coarse-graining or dephasing channels, whose Bloch action is an affine contraction. The article's central statement is that both classes have **non-positive** Lyapunov spectra. The reversible class is exactly Lyapunov-neutral — every exponent is zero — and the irreversible class is contracting, with exponents set by the contraction coefficients of the channel. In particular the dephasing semigroup of strength $\Gamma$ has the spectrum

$$
\{0,\,-\Gamma,\,-\Gamma\},
$$

with the zero along the pointer axis and the two negative exponents in the plane transverse to it. Information is lost at the rate $\Gamma$ in each transverse direction. Because the biquaternion norm is quadratic, the scalar $|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}|$ decays at twice that rate, $\exp(-2\Gamma r'_t)$; the Lyapunov exponent defined above carries the compensating factor $\tfrac{1}{2}$, so it is the decay rate of the length $\sqrt{\left|\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural}\right|}$ and equals the vector exponent $-\Gamma$. The factor of two is a property of the quadratic form, not of the exponent.

The article also states what the framework does **not** produce: positive Lyapunov exponents. A positive exponent from linear dynamics would require an expansion, and an expansion carries states out of the Bloch ball, so the linear dynamics of the sector — an isometry in the reversible class, a contraction in the irreversible one — has a non-positive spectrum. The remaining dynamics of the framework is nonlinear, and it lives on a phase space too small to host chaos. The compact coadjoint orbit of the framework is the two-sphere $|\vec S| = \text{const}$ — the Bloch sphere at the spin-$\tfrac{1}{2}$ radius — a two-dimensional symplectic manifold, and every Hamiltonian flow on a two-dimensional symplectic manifold is integrable, so its exponents vanish; for a Hamiltonian flow a positive exponent first becomes possible at four phase-space dimensions, which the material sector supplies and the informational sector does not. The information loss of the framework is therefore **contraction, not chaos**: the entropy produced in a coarse-graining is the deficit of the contracting directions, and the Kolmogorov–Sinai entropy of the framework's linear flows is zero.

The treatment is classical and non-relativistic. The exponents are those of a classical flow on a state space, measured with the algebra's biquaternion norm. The tools imported are the standard ones of smooth dynamical systems: the multiplicative ergodic theorem, the contraction of completely positive trace-preserving maps, Pesin's formula, and the integrability of two-dimensional Hamiltonian flows. The connexion to the notion of information used elsewhere in the subcategory is direct: the entropy functional of the companion article *Coarse-Graining and the Biquaternion Entropy Functional* is a function of the biquaternion norm, and the Lyapunov exponent is the rate of decay of the logarithm of the biquaternion norm of a tangent vector; the two are the same quantity read at a point and along a flow.

The conventions are those of the companion articles. The algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$; the scalar imaginary $i$ is central; the sectors are $\mathbb{B}_{\Psi}$ (Hermitian, informational) and $\mathbb{B}_{\Phi}$ (anti-Hermitian, material); the doubled scalar part is $2\,\mathrm{Sc}(\tilde{Q}) = 2\,\mathrm{Sc}(\tilde{Q})$ with $2\,\mathrm{Sc}(e_t) = 2$; the biquaternion norm is $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$; and a state is $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t + i\vec s_{\Psi})$.

## Lyapunov Exponents: The Standard Setting

### Definition for a Flow

Let $\xi_{\mathrm{flw},r'_{t}}$ be a smooth flow on a manifold $M$ and let $r_x(r'_t) = \xi_{\mathrm{flw},r'_{t}}(x_0)$ be a trajectory. The linearisation of the flow about the trajectory is the family of tangent maps

$$
D\xi_{\mathrm{flw},r'_{t}} : T_{x_0}M \longrightarrow T_{x(r'_t)}M ,
$$

and for a tangent vector $v\in T_{x_0}M$ the **Lyapunov exponent** is

$$
\varkappa_{\mathrm{lyp}}(v) = \lim_{r'_t\to\infty}\frac{1}{r'_{t}}\log\frac{\left\|D\xi_{\mathrm{flw},r'_{t}}\,v\right\|}{\left\|v\right\|},
$$

whenever the limit exists. The flow parameter is the material length $r'_t=t'$, so the exponents above are per unit length; with the unit speed equal to one the per-second exponents coincide with them, and the symbols $\varkappa_{\mathrm{lyp},\imath}$ and $\Gamma$ denote the per-length ones throughout. The **multiplicative ergodic theorem** of Oseledets guarantees that, for an invariant measure, the limit exists for almost every initial condition and takes finitely many values $\varkappa_{\mathrm{lyp},1}\ge\varkappa_{\mathrm{lyp},2}\ge\cdots\ge\varkappa_{\mathrm{lyp},n}$, the **Lyapunov spectrum** of the flow. A positive exponent is exponential divergence of nearby trajectories; a negative exponent is exponential contraction; a zero exponent is neutrality, and the direction of the flow itself is always neutral.

### Three Standard Facts

Three facts are used below, and each is transcribed from the standard theory rather than re-derived.

**Divergence and volume.** The sum of the exponents is the average rate of change of the volume element,

$$
\sum_{\imath\in\{x,y,z\}} \varkappa_{\mathrm{lyp},\imath} = \lim_{r'_t\to\infty}\frac{1}{r'_{t}}\log\left|\det D\xi_{\mathrm{flw},r'_{t}}\right| = \left\langle \vec\nabla_\Phi\cdot f\right\rangle ,
$$

where $f$ is the vector field of the flow. For a Hamiltonian flow the divergence vanishes, the flow is volume-preserving, and the exponents come in pairs $\pm\varkappa_{\mathrm{lyp}}$ with the total zero. For a dissipative flow the sum is negative and the volume contracts.

**Pesin's formula.** For a smooth flow with an invariant measure, the Kolmogorov–Sinai entropy equals the sum of the positive exponents,

$$
h_{\rm KS} = \sum_{\varkappa_{\mathrm{lyp},\imath}>0}\varkappa_{\mathrm{lyp},\imath} .
$$

This is the precise sense in which positive Lyapunov exponents are the rate of *information production* of a chaotic flow: they are the rate at which the flow generates new distinctions.

**Two-dimensional Hamiltonian flows are integrable.** On a two-dimensional symplectic manifold the Hamiltonian is the only independent invariant, its level sets are curves, and the motion is periodic or quasi-periodic on them. Every Lyapunov exponent of such a flow vanishes. For a Hamiltonian flow, chaos — and with it a positive exponent — requires a phase space of dimension four or more: in two dimensions the energy surface is one-dimensional, so the motion is periodic or quasi-periodic and every exponent vanishes. The restriction to Hamiltonian flows matters: a dissipative flow need not pair its exponents, and three dimensions already suffice for chaos there.

## Reversible Rotor Flow Is Lyapunov-Neutral

The reversible evolution of the informational sector is rotor conjugation. Let $\tilde u(r'_t)$ be a one-parameter family of matrix-unitary elements,

$$
\tilde u(r'_t)\tilde u(r'_t)^{*} = \tilde u(r'_t)^{*}\tilde u(r'_t) = e_t ,
$$

generated by the anti-Hermitian element $-i H$: $\tilde u(r'_t) = \exp(-ir'_t\tilde H_{\Psi,\mathrm{ham}})$ with $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ Hermitian. The state evolves by

$$
\tilde{Ϛ}_{\Psi}(r'_t) = \tilde u(r'_t)\,\tilde{Ϛ}_{\Psi}(0)\,\tilde u(r'_t)^{*} ,
$$

and the tangent map is the same conjugation acting on the scalar-free part,

$$
\delta\tilde{Ϛ}_{\Psi}(r'_t) = \tilde u(r'_t)\,\delta\tilde{Ϛ}_{\Psi}(0)\,\tilde u(r'_t)^{*} .
$$

The biquaternion norm is invariant under this action, because the rotor is $*$-unitary and the biquaternion norm is multiplicative:

$$
\langle\tilde u\,\tilde{Q}\,\tilde u^{*}\rangle_{\natural}
= \tilde u\,\tilde{Q}\,\tilde u^{*}\,\left(\tilde u\,\tilde{Q}\,\tilde u^{*}\right)^{\natural}
= \tilde u\,\tilde{Q}\,\tilde{Q}^{\natural}\,\tilde u^{*}
= \langle\tilde{Q}\rangle_{\natural}\,\tilde u\tilde u^{*}
= \langle\tilde{Q}\rangle_{\natural} .
$$

The same computation applies to the bilinear pairing, $2\,\mathrm{Sc}((\tilde u\tilde{Q}\tilde u^{*})^2) = 2\,\mathrm{Sc}(\tilde{Q}^2)$, since the conjugation is an algebra automorphism. Therefore

$$
\left|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}\right| = \left|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}\right|
\quad\text{for all } r'_t ,
$$

and every Lyapunov exponent vanishes identically:

$$
\boxed{\;\varkappa_{\mathrm{lyp}}(v) = 0 \quad\text{for every tangent vector } v \text{ of a reversible rotor flow.}\;}
$$

No averaging is needed; the invariance is exact. In Bloch coordinates the rotor conjugations are the rotations of the ball, $|\vec s_{\Psi}(r'_t)| = |\vec s_{\Psi}(0)|$, and the tangent flow is the corresponding rotation of the tangent plane. The result is the biquaternion form of the statement that a Hamiltonian flow preserves phase-space volume and, more strongly, preserves the metric of the state space: reversible classical dynamics is **information-preserving** in the strictest sense, and its information loss is zero.

The coadjoint-orbit picture of the companion article *Similitudes Between Biquaternion Rotors and Hamiltonian Flow* gives the same conclusion from the Hamiltonian side. On the orbit $|\vec S| = \text{const}$ with the Lie–Poisson bracket the Hamiltonian flow preserves the Casimir $\vec S^2$, so the motion is an area-preserving flow on a sphere; the tangent vectors are advected by the flow without change of length, and the exponents vanish. The two descriptions — rotor conjugation on the algebra and Hamiltonian flow on the orbit — agree on this invariant, which is exactly the invariant the similitude preserves.

## Irreversible Dynamics: Channel Semigroups Are Contractions

Irreversibility enters the sector through coarse-graining, and the general form of a coarse-graining semigroup is known. A one-parameter semigroup $Ξ_{r'_{t}}$, $r'_t\ge0$, of completely positive trace-preserving maps with $Ξ_0 = \mathrm{id}$ and $Ξ_{s+r'_t} = Ξ_s\circΞ_{r'_{t}}$ acts on the Bloch vector affinely,

$$
\vec s_{\Psi} \longmapsto \vec s_{\Psi}(r'_t) = L(r'_t)\,\vec s_{\Psi}(0) + \vec t(r'_t),
$$

with $L(r'_t)$ a real $3\times3$ matrix and $\vec t(r'_t)$ a translation; the translation vanishes for a unital semigroup, which is the case for a coarse-graining. The tangent map is the linear part alone,

$$
\delta\vec s_{\Psi}(r'_t) = L(r'_t)\,\delta\vec s_{\Psi}(0),
$$

so the Lyapunov exponents of the tangent dynamics are read from $L(r'_t)$. Writing $\sigma_1\ge\sigma_2\ge\sigma_3$ for the singular values of $L(r'_t)$, the exponents are

$$
\varkappa_{\mathrm{lyp},\imath} = \lim_{r'_t\to\infty}\frac{1}{r'_{t}}\log\sigma_{\imath}\!\left(L(r'_t)\right),
$$

and for a semigroup $L(r'_t) = \exp(r'_t A)$, $\varkappa_{\mathrm{lyp},\imath}$ are the real parts of the eigenvalues of the generator $A$.

The physical constraint now does the work. Every completely positive trace-preserving map is a **contraction in the trace distance**, $\|Ξ(\rho)-Ξ(\sigma)\|_1 \le \|\rho-\sigma\|_1$, and for a qubit the trace distance is half the Euclidean distance between Bloch vectors, $\tfrac{1}{2}\|\rho-\sigma\|_1 = \tfrac{1}{2}|\vec s_{\Psi}-\vec s|$. Hence

$$
\left|L(r'_t)\left(\vec s_{\Psi}-\vec s\right)\right| \le \left|\vec s_{\Psi}-\vec s\right| \quad\text{for all } r'_t\ge0 ,
$$

that is, $L(r'_t)$ is a Euclidean contraction, $\sigma_1(L(r'_t))\le1$, and therefore

$$
\boxed{\;\varkappa_{\mathrm{lyp},\imath} \le 0 \quad\text{for every completely positive trace-preserving semigroup.}\;}
$$

The same conclusion follows from the Kadison–Schwarz inequality for the unital case, and it is the dynamical form of the contraction used in the companion article *Coarse-Graining and the Biquaternion Entropy Functional* to prove the monotonicity of the entropy. It has a sharp interpretation: **the framework's physical, memoryless irreversible dynamics cannot amplify a distinction.** Information is lost, never gained, along such a flow; the exponents are the rates of loss.

## The Dephasing Semigroup

### The Spectrum

The canonical irreversible dynamics of the sector is dephasing along an axis $\vec u$, with transverse components decaying at rate $\Gamma$ and the axial component untouched. In the frame $(\vec u_\perp,\vec u_{\perp,2},\vec u)$ the Bloch action is

$$
\vec s_{\Psi}(r'_t) = \left(\exp(-\Gamma r'_t)s_x,\; \exp(-\Gamma r'_t)s_y,\; s_z\right),
\qquad
L(r'_t) = \mathrm{diag}\!\left(\exp(-\Gamma r'_t),\,\exp(-\Gamma r'_t),\,1\right).
$$

The singular values are the diagonal entries, so the **Lyapunov spectrum** is

$$
\boxed{\;\varkappa_{\mathrm{lyp},1} = 0, \qquad \varkappa_{\mathrm{lyp},2} = \varkappa_{\mathrm{lyp},3} = -\Gamma\;}.
$$

The zero exponent is the pointer axis, along which the state is unchanged; the two negative exponents are the transverse directions, in which distinctions decay at rate $\Gamma$. The sum of the exponents gives the volume contraction,

$$
\sum_{\imath\in\{x,y,z\}}\varkappa_{\mathrm{lyp},\imath} = -2\Gamma = \frac{d}{dr'_t}\log\det L(r'_t),
$$

so the Bloch ball shrinks in volume at rate $2\Gamma$ and the state is driven onto the pointer diameter.

### The Biquaternion-Norm Exponent

The tangent vector of the sector is a scalar-free element of $\mathbb{B}_{\Psi}$. Writing a tangent displacement as $\delta\tilde{Ϛ}_{\Psi} = \tfrac{i}{2}\,\delta\vec s_{\Psi}$, its biquaternion norm is

$$
\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural} = -\frac{1}{4}\left|\delta\vec s_{\Psi}\right|^2 e_t ,
$$

the identity established in the companion article *Fisher Information and the Biquaternion Norm*. Under the dephasing semigroup the transverse displacement decays, so

$$
\left|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}\right| = \frac{1}{4}\left|\delta\vec s_{\Psi}(r'_t)\right|^2 ,
$$

and a transverse tangent vector has

$$
\lim_{r'_t\to\infty}\frac{1}{2r'_t}\log\frac{\left|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}\right|}{\left|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}\right|}
= \lim_{r'_t\to\infty}\frac{1}{2r'_t}\log \exp(-2\Gamma r'_t)
= -\Gamma .
$$

The value is the same as the vector exponent, as it must be: $\varkappa_{\mathrm{lyp}}$ is the decay rate of the length $\sqrt{|\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural}|} = \tfrac{1}{2}|\delta\vec s_{\Psi}|$, which is proportional to the displacement itself. The factor of two is real but it belongs to the **quadratic form**, not to the exponent. The un-normalised logarithm of the biquaternion norm decays at twice the vector rate,

$$
\frac{1}{r'_{t}}\log\frac{\left|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}\right|}{\left|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}\right|} = -2\Gamma ,
$$

and the factor $\tfrac{1}{2}$ in the definition of $\varkappa_{\mathrm{lyp}}$ removes it. **The exponent of the length is the vector exponent; the logarithm of the quadratic form decays at twice that rate.**

Both numbers were verified numerically on the transverse tangent element $\delta\tilde{Ϛ}_{\Psi} = \tfrac{i}{2}\vec e_x$, taken as a tangent to the interior superposition state $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(\tilde\Pi_{\mathrm{id},++}(\vec e_x)+\tilde\Pi_{\mathrm{id},++}(\vec e_y))$ rather than to a single idempotent, under the semigroup with $\Gamma = 0.7$. At $r'_t = 0.5$, $1.0$ and $2.0$ the displacement ratio $|\delta\vec s_{\Psi}(r'_t)|/|\delta\vec s_{\Psi}(0)| = \exp(-\Gamma r'_t)$ gives the Lyapunov exponent $\varkappa_{\mathrm{lyp}} = -0.7000000000 = -\Gamma$, while the logarithm of the quadratic form gives $\tfrac{1}{r'_{t}}\log|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}/\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}| = -1.4000000000 = -2\Gamma$; the two differ by exactly the factor of two that the definition of $\varkappa_{\mathrm{lyp}}$ absorbs. The representation used is the four-complex-coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ with the algebra's product.

### Information Loss and Entropy Production

The exponents are the rates, and the entropy functional of the companion article *Coarse-Graining and the Biquaternion Entropy Functional* is the stock. With $s = |\vec s_{\Psi}(r'_t)|$ and $s_\perp(r'_t) = \exp(-\Gamma r'_t)\sqrt{r_1(0)^2 + r_2(0)^2}$ the **instantaneous** transverse component in the frame of the dephasing display above, the entropy production rate of the dephasing semigroup is

$$
\frac{d}{dr'_t}\mathcal{S} = \Gamma\,\frac{s_\perp(r'_t)^2}{s(r'_t)}\,\mathrm{artanh}\,s(r'_t) \;\ge\; 0 ,
$$

as derived there. The rate is quadratic in the transverse component and carries the full factor $\exp(-2\Gamma r'_t)$ of the contraction; writing the initial $s_\perp(0)$ instead of $s_\perp(r'_t)$ would overstate it for every $r'_t>0$, and the two agree only at $r'_t = 0$ or when the state has no axial part. The expression organises the bookkeeping: the rate is proportional to the contraction coefficient $\Gamma$, it is supported entirely by the transverse component that the negative exponents act on, and it vanishes when $s_\perp(r'_t) = 0$, that is, when the state already lies on the pointer axis and the tangent vector has no contracting component. The total entropy produced over the whole relaxation is $\mathcal{S}(\infty)-\mathcal{S}(0) = h(|r_3|) - h(|\vec s_{\Psi}(0)|)$, the entropy of the retained classical bit less the entropy of the state.

The stock-and-rate relation can be written in general form. Since $\mathcal{S} = h(r)$ and $\frac{dh}{dr}(r) = -\mathrm{artanh}\,r$,

$$
\frac{d\mathcal{S}}{dr'_t} = -\mathrm{artanh}\,r \cdot \frac{d r}{dr'_t},
$$

and $ds/dr'_t$ is the rate of the tangent flow along the radius, which is a weighted average of the exponents: since $s = |\vec s_{\Psi}(r'_t)|$ and $\partial/\partial R_i r = \vec{u_s}_i$, with $\vec u_s = \vec s_{\Psi}(r'_t)/s(r'_t)$ the **instantaneous** direction, the chain rule gives $ds/dr'_t = r\sum_{\imath\in\{x,y,z\}}\varkappa_{\mathrm{lyp},\imath}\vec{u_s}_{\imath}^2$ in the dephasing case, so the weights are the instantaneous squared components of $\vec u_s$, and the result is the formula above. The information loss of the flow is therefore the negative exponents **weighted by how much of the state lies in the directions they contract**, not the bare sum of the exponents. The two are different objects: the bare sum $\sum_{\imath\in\{x,y,z\}}\varkappa_{\mathrm{lyp},\imath} = -2\Gamma$ is the volume contraction, a constant of the semigroup and independent of the state, while the weighted sum $\sum_{\imath\in\{x,y,z\}}\varkappa_{\mathrm{lyp},\imath}\vec{u_s}_{\imath}^2 = -\Gamma(\vec{u_s}_1^2+\vec{u_s}_2^2)$, in the frame above, whose first two directions are transverse to the pointer axis, is state-dependent, is carried entirely by the directions with negative exponents, and vanishes on the pointer axis, where the weights of the contracting pair are zero.

## Positive Exponents: Where They Cannot Come From

The framework's linear dynamics has no positive exponent, and it is worth being precise about why, and about what would be needed.

**Contraction forbids them for channels.** The trace-distance contractivity of completely positive trace-preserving maps gives $\sigma_1(L(r'_t))\le1$ and hence $\varkappa_{\mathrm{lyp},\imath}\le0$ for every exponent, without exception. A hypothetical positive exponent would require a map that increases the trace distance, and no completely positive trace-preserving map does. A positive exponent therefore cannot be manufactured from a channel, however the channel is chosen; the loss of information is forced.

**Isometry forbids them for rotor flow.** The reversible class has $\varkappa_{\mathrm{lyp},\imath} = 0$ exactly, as derived above.

**The compact orbit is too small for chaos.** The framework's natural nonlinear classical system is a Hamiltonian flow on the coadjoint orbit, and the compact orbit is the two-sphere $|\vec S| = \text{const}$. A Hamiltonian flow on a two-dimensional symplectic manifold is integrable, so its exponents vanish. A positive exponent requires, for a Hamiltonian flow, at least four phase-space dimensions, that is, two degrees of freedom; the informational sector's state space supplies three dimensions in total and only the sphere's two for a fixed radius, so it cannot host chaos.

The last point locates the boundary precisely. Positive Lyapunov exponents are a property of a **nonlinear** flow on a **sufficiently large** phase space; the framework's single-qubit informational sector is linear and small, and its information loss is therefore contraction rather than chaos. A nonlinear Hamiltonian on a larger algebra, or on the four-dimensional material sector, can in principle have positive exponents, but that is a statement about the particular Hamiltonian, not about the biquaternion algebra. The algebra supplies the biquaternion norm with which the exponents are measured; it does not supply the nonlinearity. By Pesin's formula the Kolmogorov–Sinai entropy of every flow considered here is zero, so the framework's linear classical dynamics generates no information by chaos — a point to keep distinct from the entropy it produces by coarse-graining.

## What Is Derived and What Is Imported

**Derived from the algebra.** The invariance of the biquaternion norm and the scalar pairing under rotor conjugation, and therefore the vanishing of every Lyapunov exponent of a reversible flow — this is proved directly from the multiplicativity of the biquaternion norm, not assumed; the affine Bloch action of a channel semigroup and the identification of its exponents with the singular values of $L(r'_t)$; the dephasing spectrum $\{0,-\Gamma,-\Gamma\}$ and the volume contraction rate $2\Gamma$; the relation between the decay of the quadratic biquaternion norm and the vector exponent, including the exact factor of two between them; the identity $\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural} = -\tfrac{1}{4}|\delta\vec s_{\Psi}|^2e_t$; and the entropy production rate of the dephasing semigroup. The numerical checks use the four-complex-coefficient representation of $\mathbb{B}$ and a transverse tangent vector, that is, a superposition-level object rather than a single plane wave.

**Imported from standard dynamical-systems theory.** The definition of the Lyapunov exponent and the multiplicative ergodic theorem; the divergence identity $\sum_{\imath\in\{x,y,z\}}\varkappa_{\mathrm{lyp},\imath} = \langle\vec\nabla_\Phi\cdot f\rangle_{*}$; Pesin's formula $h_{\rm KS} = \sum_{\varkappa_{\mathrm{lyp},\imath}>0}\varkappa_{\mathrm{lyp},\imath}$; the integrability of two-dimensional Hamiltonian flows; and the trace-distance contractivity of completely positive trace-preserving maps. These are transcribed as standard.

**Not supplied.** The framework does not derive the dephasing rate $\Gamma$; it does not select which channel is realised; it has no positive exponent and therefore no chaos in its linear part; and it makes no prediction that differs from the standard Lyapunov analysis of a two-level system. What it supplies is the geometric quantity — the biquaternion norm — in terms of which the exponents and the entropy production are one accounting.

## Summary

The Lyapunov exponent of a tangent vector of the informational sector is measured by the sector's biquaternion norm,

$$
\boxed{\;\varkappa_{\mathrm{lyp}}(v) = \lim_{r'_t\to\infty}\frac{1}{2r'_t}\log\frac{\left|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}\right|}{\left|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}\right|}\;},
$$

the factor $\tfrac{1}{2}$ reflecting the quadratic character of $\langle\cdot\rangle_{\natural}$. Since $\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural} = -\tfrac{1}{4}|\delta\vec s_{\Psi}|^2e_t$ for a tangent vector, this is the Euclidean growth rate of the Bloch displacement.

**Reversible rotor flow is Lyapunov-neutral.** Conjugation by a matrix-unitary rotor leaves the biquaternion norm and the scalar pairing invariant, so every exponent is exactly zero and no information is lost. This is the biquaternion form of the volume preservation of a Hamiltonian flow, and it agrees with the conservation of the Casimir on the coadjoint orbit.

**Irreversible channel semigroups are contractions.** The affine Bloch action $\vec s_{\Psi}\mapsto L(r'_t)\vec s_{\Psi}+\vec t(r'_t)$ has tangent map $L(r'_t)$, whose singular values are the exponential rates; trace-distance contractivity of completely positive trace-preserving maps gives $\sigma_1(L(r'_t))\le1$, hence every exponent is non-positive. The dephasing semigroup has the spectrum $\{0,-\Gamma,-\Gamma\}$, sum $-2\Gamma$ equal to the volume contraction rate, and entropy production rate $\Gamma(s_\perp(r'_t)^2/s(r'_t))\,\mathrm{artanh}\,s(r'_t)$, with $s_\perp(r'_t)$ the instantaneous transverse component. The quadratic biquaternion norm of a transverse tangent vector decays at $\exp(-2\Gamma r'_t)$, twice the vector rate $\exp(-\Gamma r'_t)$, because the biquaternion norm is quadratic; the Lyapunov exponent $\varkappa_{\mathrm{lyp}}$, defined with the compensating factor $\tfrac{1}{2}$, is the vector exponent $-\Gamma$ itself.

**No positive exponents are available.** Isometry forbids them for rotor flow, contraction forbids them for channels, and the compact coadjoint orbit is a two-dimensional symplectic manifold, where Hamiltonian flows are integrable. Chaos in a Hamiltonian flow needs four phase-space dimensions and a nonlinearity, neither of which the single-qubit informational sector has. The information loss of the framework is therefore contraction, not chaos, and the Kolmogorov–Sinai entropy of its linear flows is zero by Pesin's formula.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) subspaces |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary |
| $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t+i\vec s_{\Psi})$ | State, Bloch vector $\vec s_{\Psi}$, $|\vec s_{\Psi}|\le1$ |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm |
| $\delta\tilde{Ϛ}_{\Psi} = \tfrac{i}{2}\delta\vec s_{\Psi}$ | Tangent vector (scalar-free element of $\mathbb{B}_{\Psi}$) |
| $\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural} = -\tfrac{1}{4}|\delta\vec s_{\Psi}|^2 e_t$ | Biquaternion norm of a tangent vector (negative definite) |
| $\varkappa_{\mathrm{lyp}}(v) = \lim_t \tfrac{1}{2r'_t}\log|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}/\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}|$ | Lyapunov exponent in the biquaternion norm |
| $\varkappa_{\mathrm{lyp},1}\ge\varkappa_{\mathrm{lyp},2}\ge\varkappa_{\mathrm{lyp},3}$ | Lyapunov spectrum |
| $\tilde u(r'_t)$, $\tilde u\tilde u^{*} = e_t$ | Matrix-$*$-unitary rotor (reversible flow) |
| $\tilde{Ϛ}_{\Psi}\mapsto\tilde u\tilde{Ϛ}_{\Psi}\tilde u^{*}$ | Rotor conjugation; isometry, $\varkappa_{\mathrm{lyp},\imath}=0$ |
| $Ξ_{r'_{t}}$, $L(r'_t)$, $\vec t(r'_t)$ | Channel semigroup and its affine Bloch action |
| $\vec s_{\Psi}\mapsto L(r'_t)\vec s_{\Psi}+\vec t(r'_t)$ | Affine Bloch action of a channel |
| $\sigma_{\imath}(L(r'_t))$ | Singular values; $\varkappa_{\mathrm{lyp},\imath} = \lim_t\tfrac{1}{r'_{t}}\log\sigma_{\imath}$ |
| $\sigma_1(L(r'_t))\le1$ | Contraction (trace-distance contractivity of CPTP maps) |
| $\varkappa_{\mathrm{lyp},\imath}\le0$ | No positive exponent for a channel semigroup |
| $L(r'_t) = \mathrm{diag}(\exp(-\Gamma r'_t),\exp(-\Gamma r'_t),1)$ | Dephasing semigroup |
| $\{0,-\Gamma,-\Gamma\}$ | Dephasing Lyapunov spectrum |
| $\sum_{\imath\in\{x,y,z\}}\varkappa_{\mathrm{lyp},\imath} = -2\Gamma$ | Volume contraction rate |
| $\varkappa_{\mathrm{lyp}} = -\Gamma$, $\left|\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural}\right|\propto \exp(-2\Gamma r'_t)$ | Transverse tangent vector: length exponent $-\Gamma$, quadratic form decaying at $-2\Gamma$ |
| $d\mathcal{S}/dr'_t = \Gamma(s_\perp(r'_t)^2/s(r'_t))\,\mathrm{artanh}\,s(r'_t)$ | Entropy production rate (instantaneous $s_\perp$) |
| $h_{\rm KS} = \sum_{\varkappa_{\mathrm{lyp},\imath}>0}\varkappa_{\mathrm{lyp},\imath}$ | Pesin's formula (standard) |
| $|\vec S| = \text{const}$ | Coadjoint orbit (Bloch sphere); Hamiltonian flows integrable |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the Hermitian sesquilinear form $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Material Physics's [Coarse-Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html). The entropy functional whose production rate this article computes under dephasing.
- [Landauer's Principle and the Material–Informational Exchange in Biquaternionic Form](landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.html). Erasure as the contraction with empty spectrum.
- [Quantum Channels and the Reversible/Irreversible Dichotomy](quantum-channels-and-the-reversible-irreversible-dichotomy.html). The channel semigroups and the reversible/irreversible split.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](../articles_maths/biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html). The algebraic channel classification used here.
- A. M. Lyapunov, *The General Problem of the Stability of Motion* (Kharkov, 1892; English translation Taylor & Francis, 1992), for the original definition of the characteristic exponents.
- V. I. Oseledets, "A multiplicative ergodic theorem: Lyapunov characteristic numbers for dynamical systems," *Transactions of the Moscow Mathematical Society* **19** (1968) 197–231, for the existence of the spectrum.
- Ya. B. Pesin, "Characteristic Lyapunov exponents and smooth ergodic theory," *Russian Mathematical Surveys* **32** (1977) 55–114, for Pesin's formula relating the exponents to the Kolmogorov–Sinai entropy.
- J.-P. Eckmann and D. Ruelle, "Ergodic theory of chaos and strange attractors," *Reviews of Modern Physics* **57** (1985) 617–656, for the standard account of Lyapunov exponents, volume contraction and information loss.
- V. I. Arnold, *Mathematical Methods of Classical Mechanics* (Springer, 1989), for Hamiltonian flows, Liouville's theorem, and the integrability of two-dimensional Hamiltonian systems.
- R. Alicki and M. Fannes, *Quantum Dynamical Systems* (Oxford, 2001), for contractive semigroups and the contraction of completely positive trace-preserving maps.
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the monotonicity of the trace distance under completely positive trace-preserving maps.
- R. Bhatia, *Matrix Analysis* (Springer, 1997), for singular values and the logarithmic norm of a matrix exponential.
