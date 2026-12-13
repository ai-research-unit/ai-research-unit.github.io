# __The Classical Harmonic Oscillator and the Two-Sector Structure in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-classical-harmonic-oscillator-and-the-two-sector-structure-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The harmonic oscillator is the first system in this subcategory with a **restoring force**. The free particle of the companion article has a constant velocity and a straight worldline; the oscillator has an acceleration proportional to its displacement, $d^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/d{t'}^2 = -\omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, so its motion is bounded and periodic and its trajectory closes. In the biquaternion framework it is the first system in which the **two-sector structure** of the algebra becomes visible in a classical mechanical quantity rather than in a formal classification.

The observation the article develops is the following. The state of a one-dimensional oscillator is a pair of conjugate real numbers, the displacement $x$ and the momentum $p$, or, in the normalization that makes the motion a rigid rotation, the complex amplitude

$$
\boxed{\;a = x + i\,\frac{p}{m\omega} \in \mathbb{C}\;}.
$$

Because $a$ is a complex number, it embeds in the algebra as a **central** element,

$$
\tilde{A}_{\Phi} = a\,e_t = r_x\,e_t + i\,\frac{p}{m\omega}\,e_t \in \mathbb{B}_{C} = \operatorname{span}_\mathbb{R}\{e_t, ie_t\} .
$$

The centre $\mathbb{B}_{C}$ is the intersection of the algebra with the complex numbers, it is two-real-dimensional, and its two real directions $e_t$ and $ie_t$ lie **one in each sector**: $e_t$ is Hermitian and belongs to $\mathbb{B}_{\Psi}$, while $ie_t$ is anti-Hermitian and belongs to $\mathbb{B}_{\Phi}$. The two conjugate quadratures of the oscillator therefore occupy the two sectors, and the oscillator's phase advance is the **sector exchange restricted to the centre** — the rotation that multiplication by $i$ performs. The energy is the Hermitian form of the amplitude, $\tfrac12 m\omega^2|a|^2$, which is positive definite, in contrast with the indefinite biquaternion norm.

This is a genuinely classical statement and it is deliberately different from the quantum one. In the quantum oscillator the two quadratures are Hermitian operators and both lie in $\mathbb{B}_{\Psi}$; the companion article *The Harmonic Oscillator in Biquaternionic Form* shows that the canonical commutator cannot be realized by two elements of $\mathbb{B}_{\Psi}$ and treats the sector structure accordingly. Here there is no commutator and no operator: a classical real number is not an element of a sector until one chooses where to place it, and the placement that makes the oscillator's phase a rotation places the two quadratures in the two sectors. The two treatments agree that the phase is the sector exchange; they differ in what carries the quadratures, because operators and classical numbers are different objects.

The article is organized as follows. The oscillator is first written in the material sector, where its trajectory and its restoring force live. The complex amplitude is then constructed and decomposed into its two sector parts. The phase advance is identified with the sector exchange, and its generator with the timelike direction of the material sector. The energy is identified with the Hermitian form, and its positivity is contrasted with the indefiniteness of the biquaternion norm. The article closes by asking the quantum companion's question — whether the complexification makes the two sectors two oscillators — and answering it in the classical case.

## The Oscillator in the Material Sector

### The Equation of Motion

A particle of mass $m$ bound to the origin by the linear restoring force $\vec F = -k(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, with $k = m\omega^2$, obeys

$$
md^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/d{t'}^2 = -m\omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z), \qquad \,d^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/d{t'}^2 + \omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = 0 .
$$

In the framework the worldline is the material-sector curve

$$
\tilde R_\Phi(r'_t) = i r'_{t}\,e_t + r_x(r'_t)\,\vec e_x+r_y(r'_t)\,\vec e_y+r_z(r'_t)\,\vec e_z, \qquad (r_x(r'_t)\,\vec e_x+r_y(r'_t)\,\vec e_y+r_z(r'_t)\,\vec e_z) = r_x(r'_t)\,\vec e_x + r_y(r'_t)\,\vec e_y + r_z(r'_t)\,\vec e_z ,
$$

and the equation of motion is a statement about its vector part alone. The scalar direction $ie_t$ is untouched: the restoring force acts on the spatial displacement and not on the time. This is the same split that the free particle exhibits, now with a nontrivial vector equation.

For the present article it is enough to take the motion one-dimensional along a fixed direction $\vec u$, so that

$$
r_x(r'_t)\,\vec e_x+r_y(r'_t)\,\vec e_y+r_z(r'_t)\,\vec e_z = \zeta(r'_t)\,\vec u, \qquad \zeta(r'_t) = A\cos(\omega r'_t + \theta_{\mathrm{pha}}),
$$

with amplitude $A$ and phase $\theta_{\mathrm{pha}}$. The general motion is a superposition of three such one-dimensional motions, or a single one after the orientation of the axes is chosen; nothing in the sector structure depends on the number of dimensions, and the one-dimensional case carries all of it.

### The Restoring Force as a Central Material Vector

The force $\vec F = -m\omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ is a real pure quaternion: it lies in the vector part of the material sector, the real three-space $\operatorname{span}\{\vec e_x, \vec e_y, \vec e_z\} \subset \mathbb{B}_{\Phi}$. It is proportional and opposite to the position, so it is a **central force** in the mechanical sense of being directed along the radius from the origin; the oscillator is therefore the simplest member of the family of central-force problems that the later articles of this subcategory treat. Its force law is linear rather than inverse-square, and its orbits are the closed ellipses of the phase plane rather than the conic sections of the Kepler problem, but the structural placement is the same: a real force vector in $\mathbb{B}_{\Phi}$ acting on a real position vector in $\mathbb{B}_{\Phi}$.

Because the force is a pure vector, its product with the position is a pure quaternion with both a scalar and a vector part,

$$
\vec F\,(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = -\vec F\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) + \vec F\times(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = m\omega^2|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2\,e_t + 0 ,
$$

the vector part vanishing because $\vec F$ and $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ are parallel. The scalar part of the product is the negative of the potential energy's double, $-\vec F\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = m\omega^2|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2$, and the vanishing of the vector part is the algebraic statement that the force is central: a force is central about the origin exactly when its product with the position has no vector part, equivalently when $\vec F$ and $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ commute, $[\vec F, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z] = 0$. The later articles of this subcategory develop this criterion; for the oscillator it is immediate.

### Energy

The energy is the sum of the kinetic and elastic terms,

$$
E = \frac{1}{2}m\left(d\zeta/dt'\right)^{2} + \frac{1}{2}m\omega^2\zeta^2 ,
$$

and it is conserved, $dE/dt' = 0$, by the equation of motion. With $t'=r'_t$ the derivative is against the time; in the normalized variables $x = \zeta$ and $p = md\zeta/dt'$ it reads $E = p^2/(2m) + \tfrac12 m\omega^2x^2$, and in the amplitude normalization below it will take the compact form $\tfrac12 m\omega^2|a|^2$. The energy is a real scalar; its placement in the algebra is the subject of the section "Energy and the Hermitian Form".

## The Complex Amplitude and the Centre

### The Amplitude

Introduce the normalized momentum and the complex amplitude

$$
\varpi = \frac{p}{m\omega}, \qquad a = x + i\varpi = x + i\,\frac{p}{m\omega} \in \mathbb{C} .
$$

The two real numbers $x$ and $\varpi$ are the standard quadratures of the oscillator; the passage from $(x, \varpi)$ to $a$ is the passage from the real phase plane to the complex plane, and it is what makes the oscillator's flow a rigid rotation. Embedding the complex number in the algebra gives the central element

$$
\tilde{A}_{\Phi} = a\,e_t = r_x\,e_t + i\,\varpi\,e_t \in \mathbb{B}_{C} .
$$

The centre is the natural home of a complex amplitude, because it is exactly the part of the algebra isomorphic to $\mathbb{C}$: it commutes with everything, and its two real directions are the only central directions available.

### The Two-Sector Decomposition

The element $\tilde{A}_{\Phi}$ decomposes into its Hermitian and anti-Hermitian parts. Since $e_t^{*} = e_t$ and $i^{*} = -i$,

$$
\tilde{A}_{\Phi} = \underbrace{x\,e_t}_{\text{Hermitian}} + \underbrace{i\,\varpi\,e_t}_{\text{anti-Hermitian}} ,
$$

so that

$$
\tilde{A}_{\Phi,\mathbb{B}_{\Psi}} = \frac{1}{2}\left(\tilde{A}_{\Phi} + \tilde{A}_{\Phi}^{*}\right) = r_x\,e_t \in \mathbb{B}_{\Psi} , \qquad
\tilde{A}_{\Phi,\mathbb{B}_{\Phi}} = \frac{1}{2}\left(\tilde{A}_{\Phi} - \tilde{A}_{\Phi}^{*}\right) = i\,\varpi\,e_t \in \mathbb{B}_{\Phi} .
$$

This is the two-sector structure of the oscillator: **the two conjugate quadratures lie one in each sector**. The position quadrature sits along the central Hermitian direction $e_t$, the normalized momentum quadrature along the central anti-Hermitian direction $ie_t$. The decomposition is summarized by

$$
\tilde{A}_{\Phi} = \tilde{A}_{\Phi,\mathbb{B}_{\Psi}} + \tilde{A}_{\Phi,\mathbb{B}_{\Phi}}, \qquad i\tilde{A}_{\Phi,\mathbb{B}_{\Psi}} = \text{an element of } \mathbb{B}_{\Phi} , \qquad i\tilde{A}_{\Phi,\mathbb{B}_{\Phi}} = \text{an element of } \mathbb{B}_{\Psi} ,
$$

and the sector exchange that $i$ performs is exactly the map that interchanges the two quadratures.

Two remarks fix the interpretation. First, the assignment of $x$ to the Hermitian direction and $\varpi$ to the anti-Hermitian one is a **phase convention**, not a dynamical fact: replacing $a$ by $-ia$ swaps the roles of the two quadratures and exchanges the sector assignments, and this is the quarter-period shift of the oscillation. What is convention-independent is that the two quadratures occupy the two central directions, and those two directions lie in different sectors. Second, the decomposition uses only the **central** part of the sector split: $\mathbb{B}_{\Psi} \cap \mathbb{B}_{C}$ is the real axis $e_t\mathbb{R}$ and $\mathbb{B}_{\Phi} \cap \mathbb{B}_{C}$ the imaginary axis $ie_t\mathbb{R}$. The vector directions $i\vec e_{\imath}$ of $\mathbb{B}_{\Psi}$ and $\vec e_{\imath}$ of $\mathbb{B}_{\Phi}$ are not involved. The oscillator's sector structure is the one-dimensional-per-sector structure of the centre, and it is the simplest case of the general split.

### Contrast with the Quantum Oscillator

The classical decomposition above should be compared carefully with the quantum treatment, because the two statements look similar and are not. In the quantum oscillator the quadratures are **operators** $x$ and $p$, both of which are observables and both of which therefore lie in $\mathbb{B}_{\Psi}$; the canonical commutator is $[r_x, p] =i\,\frac{1}{2\pi}\,e_{t}$, whose right-hand side lies in $\mathbb{B}_{\Phi}$. The companion article *The Harmonic Oscillator in Biquaternionic Form* shows that this equation cannot be satisfied by two elements of $\mathbb{B}_{\Psi}$: the commutator of two Hermitian biquaternions is a pure real quaternion with a vanishing scalar part, whereas $i\,\frac{1}{2\pi}\,e_{t}$ is a purely imaginary scalar. The quantum oscillator's phase space is not a pair of elements of the two sectors.

The classical oscillator is different because a classical number is not an operator. The real number $\varpi$ has no Hermiticity of its own; one may place it along $e_t$, along $ie_t$, or anywhere else, and the physically meaningful placement is the one dictated by the complex structure of the amplitude. Placing $x$ along $e_t$ and $\varpi$ along $ie_t$ makes the flow a rotation, and that is the placement used here. The quantum and classical statements agree on the **role of the phase** — it is the sector exchange — and disagree on the carrier of the quadratures, because the operator and the classical number are different kinds of object. The quantum companion puts its side of the contrast sharply: in any representation inside $\mathbb{B}$ each quadrature would be an observable, observables are Hermitian, so both quadratures lie in $\mathbb{B}_{\Psi}$, and the sectors separate the observable content of the amplitude from its generator content rather than the amplitude's two real degrees of freedom. Nothing in the classical construction contradicts that. A classical real number carries no Hermiticity, and placing $x$ along $e_t$ and $\varpi$ along $ie_t$ is the embedding of $\mathbb{C}$ into the centre under which the flow is a rotation; the constraint that forces both quantum quadratures into one sector is simply absent here, and the placement along the two central directions is available. Neither statement is a deformation of the other; they are about different algebras of observables.

## The Phase Advance as the Sector Exchange

### The Solution as a Rotation of the Centre

The equation of motion in the amplitude variables is the pair

$$
dr_x/dt' = \omega\varpi, \qquad \,d\varpi/dt' = -\omega r_x ,
$$

which is equivalent to the single complex equation

$$
\boxed{\;\frac{d\tilde{A}_{\Phi}}{dt'} = -i\omega\,\tilde{A}_{\Phi}\;}.
$$

Its solution is the phase rotation

$$
\tilde{A}_{\Phi}(r'_t) = \exp(-i\theta_{\mathrm{pwt}})\tilde{A}_{\Phi}(0), \qquad a(r'_t) = \exp(-i\theta_{\mathrm{pwt}})a(0),
$$

Throughout, $\theta_{\mathrm{pwt}}:=\omega r'_t$ is the plane-wave time angle: $\omega$ is real for a monochromatic wave, so the factor $\exp(-i\theta_{\mathrm{pwt}})$ is a phase of modulus one and it is the time part of the plane-wave angle of the full wave form.

so that the trajectory in the centre is a circle of radius $|a|$ traversed at angular rate $\omega$. Multiplying the decomposition $\tilde{A}_{\Phi} = r_x\,e_t + i\varpi\,e_t$ by $\exp(-i\theta_{\mathrm{pwt}})$ and using the centrality of $i$ gives

$$
r_x(r'_t) = r_{0x}\cos(\omega r'_t) + \varpi_0\sin(\omega r'_t), \qquad \varpi(r'_t) = \varpi_0\cos(\omega r'_t) - r_{0x}\sin(\omega r'_t) ,
$$

which is the standard solution written with the standard initial conditions. In terms of the momentum, $\varpi(r'_t) = p(r'_t)/(m\omega)$, so this is $r_x(r'_t) = r_{0x}\cos(\omega r'_t) + \frac{p_0}{m\omega}\sin(\omega r'_t)$ and $p(r'_t) = p_0\cos(\omega r'_t) - m\omega r_{0x}\sin(\omega r'_t)$.

### The Generator Lies in the Material Sector

The generator of the phase rotation is the central element

$$
-i\omega\,e_t = \omega\,(ie_t)\cdot(-1) ,
$$

a real multiple of $ie_t$, which lies in $\mathbb{B}_{\Phi}$: it is along the **timelike direction of the material sector**. The phase advance is therefore generated by the material sector's own time direction, and the rotation it generates is a rotation of the centre by the sector-exchange element $i$. Written as an action on the two quadratures, the generator maps the $\mathbb{B}_{\Psi}$ part of $\tilde{A}_{\Phi}$ into the $\mathbb{B}_{\Phi}$ part and back:

$$
-i\omega\left(r_x\,e_t + i\varpi\,e_t\right) = \omega\left(\varpi\,e_t - i r_x\,e_t\right),
$$

so that a quarter period later the position quadrature has become the momentum quadrature. This is the precise sense in which the oscillator's phase is the sector exchange: the flow generated by the material time direction rotates the Hermitian quadrature into the anti-Hermitian one and returns it after a full period.

The rotation is a **one-parameter group**, and this is special to the oscillator. For a general Hamiltonian system the phase flow is not the orbit of a fixed algebra element, because the Hamiltonian is not quadratic. For the oscillator the amplitude equation is linear with constant coefficients, the generator $-i\omega e_t$ is constant, and the flow is the exponential of a fixed central element. The oscillator is thus the exact classical analogue of a one-parameter $*$-unitary group, with the generator in the material sector and the flow acting on the centre.

### Phase Space and the Sector Split

It is worth recording the geometric picture. The classical phase plane is coordinatized by $(x, \varpi)$, and the algebra sees it as the centre $\mathbb{B}_{C} \cong \mathbb{R}^2$. The complex structure of the plane — the operation $J$ that sends $(x, \varpi)$ to $(-\varpi, x)$, which is what a quarter-period advance does — is multiplication by $i$. The phase plane is therefore the centre, and $J$ is the algebra's scalar imaginary restricted to it. The two-sector split of the centre is the split of the phase plane into the real and imaginary axes, and the Hamiltonian flow is the rotation generated by $J$ composed with the frequency.

This gives a compact statement of the oscillator's sector structure:

$$
\boxed{\;\text{phase plane} = \mathbb{B}_{C} = \left(\mathbb{B}_{\Psi} \cap \mathbb{B}_{C}\right) \oplus \left(\mathbb{B}_{\Phi} \cap \mathbb{B}_{C}\right), \qquad
J = i\big|_{\mathbb{B}_{C}} \ \text{swaps the two summands.}\;}
$$

The oscillator is the system that makes this picture dynamical. A general classical system with $n$ degrees of freedom has a $2n$-dimensional phase space; the oscillator is the case $n=1$ in which the phase space is the centre and the flow is the algebra's complex structure. The higher-dimensional and nonlinear cases are the business of the companions on central forces.

## Energy and the Hermitian Form

### The Energy Is the Hermitian Form

With the amplitude $a = x + i\varpi$ the energy is

$$
E = \frac{1}{2}m\omega^2\left(x^2 + \varpi^2\right) = \frac{1}{2}m\omega^2|a|^2 .
$$

In the algebra, $|a|^2$ is the scalar part of the Hermitian form of the central element $\tilde{A}_{\Phi}$:

$$
\boxed{\;\tilde{A}_{\Phi}\,\tilde{A}_{\Phi}^{*} = |a|^2\,e_t, \qquad E = \frac{1}{2}m\omega^2\,\mathrm{Sc}\!\left(\tilde{A}_{\Phi}\tilde{A}_{\Phi}^{*}\right)\;}.
$$

The energy is therefore the **Hermitian form** of the amplitude, and it is positive definite: $\tilde{A}_{\Phi}\tilde{A}_{\Phi}^{*} = 0$ if and only if $\tilde{A}_{\Phi} = 0$. This is what makes the oscillator bounded — the orbit in the centre is a circle and the energy is the squared radius. The positivity of the energy and the compactness of the orbit are the same fact.

### The Biquaternion Norm Instead of the Hermitian Form

The contrast with the **biquaternion norm** is instructive. The biquaternion norm of the central element is not the squared modulus but the complex square,

$$
\langle\tilde{A}_{\Phi}\rangle_{\natural} = \langle\tilde{A}_{\Phi},\tilde{A}_{\Phi}\rangle_{\natural} = \tilde{A}_{\Phi}\,\tilde{A}_{\Phi}^{\natural} = a^2\,e_t = \left(r_x^2 - \varpi^2\right)e_t + 2ix\varpi\,e_t ,
$$

which is indefinite: it vanishes on the pair of lines $x = \pm\varpi$ and is negative for $|\varpi| > |x|$. A "energy" built from the biquaternion norm would be unbounded below on the centre, and the orbit would be a hyperbola rather than a circle. The oscillator's stability is precisely the statement that its energy is the Hermitian form and not the biquaternion norm. This is the same distinction that separates the two sectors: $\langle\cdot\rangle_{\natural}$ restricted to $\mathbb{B}_{\Phi}$ has the Lorentzian sign pattern $(3,1)$ and restricted to $\mathbb{B}_{\Psi}$ has the inertia $(1,3)$, while the Hermitian form $\tilde{Q}\tilde{Q}^{*}$ is positive definite on the centre.

The two forms coincide only on the real axis: for $\tilde{A}_{\Phi} = r_x\,e_t$, $\langle\tilde{A}_{\Phi}\rangle_{\natural} = \langle\tilde{A}_{\Phi},\tilde{A}_{\Phi}\rangle_{\natural} = \tilde{A}_{\Phi}\tilde{A}_{\Phi}^{*} = r_x^2e_t$. The discrepancy grows with the imaginary (momentum) quadrature, which is exactly the quadrature that the sector decomposition places in $\mathbb{B}_{\Phi}$.

## The Flow as a Bracket Derivation

The phase rotation can also be written as a Hamiltonian flow, and the exercise makes the sector roles precise. With the normalized momentum $\varpi = p/(m\omega)$ the canonical bracket is $\{x, \varpi\} = 1/(m\omega)$, inherited from $\{x,p\} = 1$, and the energy is $H = \tfrac12 m\omega^2(r_x^2 + \varpi^2)$. The equations of motion are the bracket equations

$$
dr_x/dt' = \{r_x, H\} = \frac{\partial H}{\partial p} = \omega\varpi, \qquad
\,d\varpi/dt' = \{\varpi, H\} = -\frac{1}{m\omega}\frac{\partial H}{\partial r_x} = -\omega r_x ,
$$

which are the two real equations of the phase advance. Assembling them into the amplitude gives $d\tilde{A}_{\Phi}/dt' = -i\omega\tilde{A}_{\Phi}$ again.

The bracket shows how the sector split interacts with the flow. The energy is a central scalar and lies in the central part of $\mathbb{B}_{\Psi}$; the bracket with it is a derivation on the space of functions of the centre, and that derivation carries the real part of the amplitude into the imaginary part and back. The oscillator is thus the case in which the Hamiltonian derivation generated by an element of $\mathbb{B}_{\Psi}$ is the sector exchange on the centre — the classical, single-degree-of-freedom instance of the general relation between the bracket and the algebra discussed in the companion article *Similitudes Between the Poisson Bracket and the Quantum Commutator*. Nothing quantum is used: the bracket is the classical one, and the derivation is a derivation on classical functions, not a commutator with an operator.

### Numerical Checks

The structural claims of this section were verified by explicit computation with complex-coefficient quaternions. The Hermitian and anti-Hermitian parts of the central amplitude were computed and found to be $r_x\,e_t$ and $i(p/m\omega)e_t$ respectively; the phase rotation $a\mapsto \exp(-i\theta_{\mathrm{pwt}})a$ was found to reproduce the standard oscillator solution for the displacement and the momentum to twelve decimal places; the energy was found to equal $\tfrac12 m\omega^2|a|^2$ and to equal the scalar part of $\tilde{A}_{\Phi}\tilde{A}_{\Phi}^{*}$; and the biquaternion norm was found to be $a^2e_t$, indefinite. Separately, the commutator of two Hermitian biquaternions was computed and found to be the pure real quaternion $-2\,\vec h_\Psi\times\vec\nu_\Phi$ with a vanishing scalar part, which is the fact that prevents the canonical commutator from being realized in $\mathbb{B}_{\Psi}$.

## One Oscillator or Two?

The companion article on the quantum oscillator asks whether the complexification that defines $\mathbb{B}$ makes the material and informational sectors behave as two oscillators, and answers the question in the quantum setting. The classical case has a clean answer, and it is worth stating.

**The classical oscillator is one oscillator, not two.** The phase rotation is a single one-parameter group, with a single frequency $\omega$ and a single conserved energy. There is no second frequency and no independent second degree of freedom. The phase plane is two-real-dimensional, and it is exhausted by the two quadratures of the single amplitude.

**The two sectors carry the two quadratures, not two modes.** The $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ parts of $\tilde{A}_{\Phi}$ are $r_x\,e_t$ and $i\varpi\,e_t$; they are the real and imaginary parts of one complex number, coupled rigidly by the phase rotation. They are not independently excitable: setting one to zero at one time does not keep it zero, because the flow carries it into the other after a quarter period. The sector split of the centre is a **direct-sum decomposition of the phase plane**, and the dynamics is a rotation that does not respect it.

**The two first-order equations are the sector pair.** The equation of motion, written as $dr_x/dt' = \omega\varpi$ and $d\varpi/dt' = -\omega r_x$, is a pair of real equations, one for each sector component. The pair is coupled, and the coupling constant is the frequency. In this interpretation the two sectors do carry the two equations of motion, and the phase advance is the coupling. This is the most one can say: the sectors are the two quadratures, and the oscillator is the coupling between them.

A genuinely two-oscillator structure would require two independent complex amplitudes, hence a four-real-dimensional phase space and two frequencies. That is what a two-dimensional isotropic oscillator has, and it is not the structure of the centre. The centre is one complex dimension, and the two sectors are its real and imaginary axes.

## Summary

The classical harmonic oscillator in biquaternionic form has its trajectory, its restoring force and its energy in the material sector, and its phase structure in the centre. The trajectory is $\tilde R_\Phi = i r'_{t}\,e_t + r_x(r'_t)\,\vec e_x+r_y(r'_t)\,\vec e_y+r_z(r'_t)\,\vec e_z$ with $d^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/d{t'}^2 = -\omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$; the restoring force $\vec F = -m\omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ is a real vector in $\mathbb{B}_{\Phi}$ and is central about the origin.

The complex amplitude $a = x + ip/(m\omega)$ embeds in the algebra as the central element

$$
\tilde{A}_{\Phi} = a\,e_t = \underbrace{x\,e_t}_{\in \mathbb{B}_{\Psi}} + \underbrace{i\,\frac{p}{m\omega}\,e_t}_{\in \mathbb{B}_{\Phi}},
$$

so that the two conjugate quadratures occupy the two sectors, along the two real directions of the centre $\mathbb{B}_{C} = \operatorname{span}_\mathbb{R}\{e_t, ie_t\}$. The assignment of which quadrature occupies which sector is a phase convention; the fact that they occupy different sectors is not.

The equation of motion is $d\tilde{A}_{\Phi}/dt' = -i\omega\tilde{A}_{\Phi}$, whose solution is the phase rotation $\tilde{A}_{\Phi}(r'_t) = \exp(-i\theta_{\mathrm{pwt}})\tilde{A}_{\Phi}(0)$. The generator $-i\omega\,e_t$ lies in $\mathbb{B}_{\Phi}$ along the timelike direction $ie_t$, and the rotation it generates is the **sector exchange restricted to the centre**: the $\mathbb{B}_{\Psi}$ quadrature is carried into the $\mathbb{B}_{\Phi}$ quadrature and back. The oscillator is therefore the system in which the sector exchange is a classical mechanical motion.

The energy is the Hermitian form,

$$
E = \frac{1}{2}m\omega^2|a|^2 = \frac{1}{2}m\omega^2\,\mathrm{Sc}\!\left(\tilde{A}_{\Phi}\tilde{A}_{\Phi}^{*}\right),
$$

positive definite and bounded below, whereas the biquaternion norm $\langle\tilde{A}_{\Phi}\rangle_{\natural} = a^2e_t$ is indefinite. The oscillator is one oscillator, not two: its two sectors carry the two quadratures of a single complex amplitude, coupled by the phase rotation, and a genuine two-oscillator structure would require a second complex dimension that the centre does not have.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = \epsilon_{\imath\jmath k}\vec e_{\imath}$ $(\imath\neq \jmath)$ |
| $i$ | Central scalar imaginary, $i^2 = -e_t$; $i\,\mathbb{B}_{\Psi} = \mathbb{B}_{\Phi}$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian (material) sector: $iq'_te_t + \vec q$ |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) sector: $h_t\,e_t + i\vec h_\Psi$ |
| $\mathbb{B}_{C} = \operatorname{span}_\mathbb{R}\{e_t, ie_t\}$ | Centre; the phase plane of the oscillator |
| $\mathbb{B}_{\Psi} \cap \mathbb{B}_{C} = e_t\mathbb{R}$ | Real axis of the phase plane (position quadrature) |
| $\mathbb{B}_{\Phi} \cap \mathbb{B}_{C} = ie_t\mathbb{R}$ | Imaginary axis of the phase plane (momentum quadrature) |
| $\tilde R_\Phi = i r'_{t}\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Worldline, in $\mathbb{B}_{\Phi}$ |
| $\omega$, $k = m\omega^2$ | Angular frequency; spring constant |
| $\vec F = -m\omega^2(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ | Restoring force, real vector in $\mathbb{B}_{\Phi}$; central, $[\vec F,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z]=0$ |
| $x$, $p$, $\varpi = p/(m\omega)$ | Displacement, momentum, normalized momentum |
| $a = x + i\varpi \in \mathbb{C}$ | Complex amplitude |
| $\tilde{A}_{\Phi} = a\,e_t \in \mathbb{B}_{C}$ | Central embedding of the amplitude |
| $\tilde{A}_{\Phi,\mathbb{B}_{\Psi}} = \tfrac12(\tilde{A}_{\Phi} + \tilde{A}_{\Phi}^{*})$, $\tilde{A}_{\Phi,\mathbb{B}_{\Phi}} = \tfrac12(\tilde{A}_{\Phi} - \tilde{A}_{\Phi}^{*})$ | Sector components: $r_x\,e_t$ and $i\varpi\,e_t$ |
| $d\tilde{A}_{\Phi}/dt' = -i\omega\tilde{A}_{\Phi}$ | Amplitude equation; generator $-i\omega\,e_t \in \mathbb{B}_{\Phi}$ |
| $\exp(-i\theta_{\mathrm{pwt}})$ | Phase rotation; sector exchange on the centre |
| $E = \tfrac12 m\omega^2\lvert a\rvert^2$ | Energy; the Hermitian form of the amplitude |
| $\tilde{A}_{\Phi}\tilde{A}_{\Phi}^{*} = \lvert a\rvert^2e_t$ | Hermitian form (positive definite) |
| $\langle\tilde{A}_{\Phi}\rangle_{\natural} = a^2e_t$ | Biquaternion norm (indefinite) |
| $J = i\lvert_{\mathbb{B}_{C}}$ | Complex structure of the phase plane; swaps the two sectors |
| $\{x, p\} = 1$ | Poisson bracket; bracket conventions of the companion article |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Herbert Goldstein, Charles Poole and John Safko, *Classical Mechanics* (Pearson, 2002), for the harmonic oscillator, normal modes and phase-space orbits.
- L. D. Landau and E. M. Lifshitz, *Mechanics* (Pergamon, 1976), for the oscillator, action-angle variables and the phase plane.
- Vladimir I. Arnold, *Mathematical Methods of Classical Mechanics* (Springer, 1989), for the complex structure and the linear symplectic form of the oscillator.
- V. Bargmann, "On a Hilbert space of analytic functions and an associated integral transform," *Communications on Pure and Applied Mathematics* **14** (1961) 187–214, for the complex-amplitude description of the oscillator.
- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the operator treatment of the oscillator and the canonical commutator.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the biquaternion algebra, its centre and its two real subspaces.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of rotations and complex structures.
