# __The Berry Phase and Geometric Phases in Biquaternionic Form__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-berry-phase-and-geometric-phases-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

A quantum system whose Hamiltonian is varied slowly around a closed loop in a parameter space need not return to its original state: beside the **dynamical phase** $-2\pi\int  E_n\,dr'_t$, which grows with the duration of the journey, an eigenstate can acquire a **geometric phase** that depends only on the loop. This is the **Berry phase**. Its two defining features are that it is a functional of the path rather than of the speed, and that for a closed path it is defined only modulo $2\pi$.

The phase is computed by two routes. The first integrates the **Berry connection** $\mathcal{A}$ — a $\mathrm{U}(1)$ connection on the parameter space — around the loop; the second integrates the **Berry curvature** $\mathcal{F} = d\mathcal{A}$ over a surface that the loop bounds. Both routes are used below and checked against one another on an explicit example, because their agreement is the content of the statement that the phase is geometric.

This article carries that construction into the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ of the companion articles, and asks what the algebra contributes. The state, observable and trace normalisations are those of [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) and are used unchanged in the operational core of this category ([Quantum Physics in the Biquaternion Framework: The Operational Core and the Frontier](quantum-foundations-in-the-biquaternion-framework-the-operational-core-and-the-frontier.html)); this article applies them and does not redefine them. The read-list notation is inherited unchanged: the algebra $\mathbb{B}$ with basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ and $\vec e_{\imath}^2 = -e_t$; the scalar imaginary $i$; the fixed-point subspaces $\mathbb{B}_{\Psi}$ (Hermitian, the informational sector), $\mathbb{B}_{\Phi}$ (anti-Hermitian, the material sector), $\mathbb{B}_{H}$ (real quaternions), and $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ (the centre); the Hermitian observable $\tilde H_\Psi= h_t e_t + i\vec h_\Psi$; the two value projectors $\tfrac12(e_t \pm i\vec{u})$; the spinor $\tilde{Ξ}$ in the closed subspace $\mathbb{B}\cdot\tfrac12(e_t+i\vec u)$ of the state module; and the scalar part $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ of the Hermitian pairing.

The article's findings are stated here in advance, so that the reader can hold them against the text.

1. The Berry connection is not visible in the state of $\mathbb{B}_{\Psi}$. The instantaneous eigenstate of a Hermitian Hamiltonian is an idempotent of the axis, but the scalar part of its product with its own derivative vanishes identically, so no Berry connection can be built from the projector alone. The connection lives on the spinor $\tilde{Ξ}$ of the state module, and its definition uses the same Hermitian form, read through the scalar part, that gives the Born rule. This is the framework's sharpest statement about the Berry phase: the phase is carried by the spinor, which the Bloch-ball state discards.
2. The connection is a $\mathrm{U}(1)$ connection on parameter space, transforming as $\mathcal{A} \mapsto \mathcal{A} - d\alpha$ under a rephasing of the eigenstate, with curvature $\mathcal{F} = d\mathcal{A}$. Its structure group is the $*$-unitary part of the centre $\mathbb{B}_{C}$ — the same $\mathrm{U}(1)$ that *The Minimal coupling in Biquaternionic Form* attaches to the algebra.
3. The two routes agree on spin-1/2 in a slowly rotating field: the line integral of the connection and the surface integral of the curvature both give $-\theta_{\mathrm{sol}}/2$, where $\theta_{\mathrm{sol}}$ is the solid angle subtended by the loop, for every loop in a one-parameter family.
4. The curvature is quantised only on a closed surface. The cap flux $-\pi(1-\cos\theta_0)$ is continuous in the loop; only the integral over the closed Bloch sphere is quantised, giving the Chern number $\mp 1$ for the two bands, whose sum is zero. The closed surface must avoid the degeneracy point, which is where the gap closes.
5. The Berry connection is not the framework's spacetime connection. It is literally the standard Berry connection, rewritten through the Hermitian form, read through the scalar part. Its relation to the abelian connection $\tilde{A}_{\Phi}$ of the minimal coupling article is an analogy: same structure group, same transformation law, same curvature definition, but a different base space and a different kind of object. It is not claimed to be the same field.

**Which case.** Throughout the article the level is **non-degenerate** and the Berry phase is **abelian** (a $\mathrm{U}(1)$ number). For the two-level Hamiltonian the gap is $\mathcal{G}_{\mathrm{gap}} = 2|\vec h_\Psi|$, and it is required to stay bounded away from zero along the path; at $\vec h_\Psi = 0$ the two levels become degenerate, the gap closes, and the adiabatic theorem fails. The non-abelian (degenerate-level) case is not available in a single-qubit framework; the section *Degenerate Levels and the Abelian Case* states exactly why, and leaves it as a gap.

## The Adiabatic Setting and the Two Phases

Let the Hamiltonian depend on a set of real parameters $R = (R_{1}, R_{2}, \dots)$ taking values in a parameter space $\mathcal{P}$, and let $\tilde H_{\Psi,\mathrm{ham}}(R) \in \mathbb{B}_{\Psi}$ be Hermitian with instantaneous eigenvalues $E_n(R)$ and eigen-spinors $\tilde{Ξ}_n(R)$ in the state module. The **adiabatic theorem** states that if the gap

$$
\mathcal{G}_{\mathrm{gap}}(R) = \min_{n_{\mathrm{band}} \neq n}\bigl|E_{n_{\mathrm{band}}}(R) - E_n(R)\bigr|
$$

is bounded below by a positive constant along the traversed path, and if the path is traversed slowly enough compared with that gap, then a system started in $\tilde{Ξ}_n(R(0))$ remains in the instantaneous eigenstate up to a phase:

$$
\tilde{Ξ}(r'_t)  = \exp(i\theta_{\mathrm{ber}})\,\exp(-i\theta_{\mathrm{dyn}})\,\tilde{Ξ}_n(R(r'_t)) .\qquad \theta_{\mathrm{ber}}=\gamma_n(r'_t),\quad \theta_{\mathrm{dyn}}=2\pi\int_0^{r'_{t}}E_n(R(r'_{t,2}))\,dr'_{t,2}
$$
Both angles are real: the Berry angle because a geometric phase is real, the dynamical angle because $2\pi$ times an energy is real.

Substituting into the Schrödinger equation $i\,\frac{1}{2\pi}\,c\partial/\partial r'_t\tilde{Ξ} = \tilde H_{\Psi,\mathrm{ham}}\tilde{Ξ}$, the dynamical factor cancels, and what remains is

$$
d\gamma_{n}/dr'_t = i\,\langle \tilde{Ξ}_n(R(r'_t)),\frac{d}{dr'_t}\tilde{Ξ}_n(R(r'_t))\rangle_{*} ,
\qquad\text{so}\qquad
\gamma_n = i\int_{\mathcal{C}}\langle \tilde{Ξ}_n,\nabla_R \tilde{Ξ}_n\rangle_{*}\cdot dR .
$$

The right-hand side is a line integral of a one-form on parameter space; it does not refer to the rate at which the path is traversed. Replacing $R(r'_t)$ by a reparametrization of the same curve leaves $\gamma_n$ unchanged, while the dynamical phase $-2\pi\int  E_n\,dr'_t$ scales with the duration. This is the precise sense in which the second phase is **geometric** and the first is not; the speed-independence is checked explicitly on the example below.

The eigenstate is defined only up to a phase, so the integrand is not an invariant object by itself. Writing $\tilde{Ξ}_n \mapsto \exp(i\theta_{\mathrm{cph}}(R))\tilde{Ξ}_n$ for a real function $\theta_{\mathrm{cph}}$ whose phase factor $\exp(i\theta_{\mathrm{cph}})$ is single-valued, the phase acquired around a **closed** loop shifts by

$$
\oint \nabla_R\alpha\cdot dR = 2\pi k , \qquad k \in \mathbb{Z},
$$

an integer multiple of $2\pi$. The closed-loop phase is therefore well defined **modulo $2\pi$**, and that is the most that the geometry alone can say. The connection and its curvature, introduced in the next two sections, are the objects that make the statement precise.

For a two-level system in the biquaternion framework, the relevant Hamiltonian is

$$
\tilde H_{\Psi,\mathrm{ham}}(\vec R) = \tfrac12\, i\,\vec R = \tfrac12\, i\,(R_1 \vec e_x + R_2 \vec e_y + R_3 \vec e_z) \in \mathbb{B}_{\Psi} ,
\qquad \vec R \in \mathbb{R}^3 ,
$$

which under the isomorphism $e_t \mapsto I$, $\vec e_{\imath} \mapsto -i_{\mathrm{mat}}\sigma_{\imath}$ (where $i_{\mathrm{mat}}$ is the matrix imaginary, the image of the scalar imaginary $i$) maps to the standard spin Hamiltonian $\tfrac12\vec R\cdot\boldsymbol{\sigma}$. Its spectral decomposition is the one inherited from the parent article,

$$
\tilde H_{\Psi,\mathrm{ham}} = \tfrac{R}{2}\,\tilde\Pi_{\mathrm{id},++}(\vec u_R) - \tfrac{R}{2}\,\tilde\Pi_{\mathrm{id},--}(\vec u_R) ,
\qquad
\tilde\Pi_{\mathrm{id},++}(\vec u_R) = \tfrac12\bigl(e_t + i\vec u_R\bigr) ,
\qquad
\vec u_R = \vec R/R ,
,\qquad 
\tilde H_{\Psi,\mathrm{ham}} = \tfrac{R}{2}\,\tilde\Pi_{\mathrm{id},++}(\vec u_R) - \tfrac{R}{2}\,\tilde\Pi_{\mathrm{id},--}(\vec u_R) ,
\qquad
\tilde\Pi_{\mathrm{id},--}(\vec u_R) = \tfrac12\bigl(e_t - i\vec u_R\bigr) ,
\qquad
\vec u_R = \vec R/R ,
$$

with $R = |\vec R|$. The eigenvalues are $\pm R/2$, so the **gap is $\mathcal{G}_{\mathrm{gap}} = R$**, and it closes exactly at $\vec R = 0$. Both the spectral decomposition and the eigenvalue formula are verified below by direct biquaternion multiplication.

**Parameter space.** The eigenstate $\tilde\Pi_{\mathrm{id},++}(\vec u_R),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_R)$ depends on $\vec R$ only through the unit direction $\vec u_R$, and on the scalar part $h_t$ not at all (the parent article shows that a central phase cancels from the state). The magnitude $R$ sets the gap but not the eigenstate. The parameter space that matters is therefore the unit sphere

$$
\mathcal{P} = \{\vec u_R \in \mathbb{R}^3 : |\vec u_R| = 1\} = S^2 ,
$$

which is exactly the **Bloch sphere** of pure states of $\mathbb{B}_{\Psi}$. This is a structural feature of the two-level framework: the parameter space of the Hamiltonians modulo their trivial parts is the space of idempotents of the informational sector, i.e. the state space of the qubit itself.

## The Eigenstate Is a Spinor, Not an Idempotent

The instantaneous eigenstate of $\tilde H_{\Psi,\mathrm{ham}} = \tfrac12 i\vec R$ is the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_R),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_R)$. It is natural to try to build the Berry connection out of it. One cannot, and the reason is worth stating as a lemma, because it is the first place the framework's two notions of "state" separate.

Lemma (the idempotent is blind to the connection). Let $\tilde Q_{\mathrm{id}}(\digamma_{\mathrm{prm}})$ be a smooth family of idempotents with $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}) = 1$. Then

$$
2\,\mathrm{Sc}\!\left(\tilde Q_{\mathrm{id}}\,\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}\right) = 0
\qquad\text{for every parameter value } \digamma_{\mathrm{prm},\imath} .
$$

**Proof.** Since $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$, differentiating gives $\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}} = (\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}})\tilde Q_{\mathrm{id}} + \tilde Q_{\mathrm{id}}(\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}})$. Taking the scalar part and using cyclicity of $\mathrm{Sc}$ on $\mathbb{B}$,

$$
2\,\mathrm{Sc}(\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}) = 4\,\mathrm{Sc}\!\left(\tilde Q_{\mathrm{id}}\,\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}\right).
$$

But $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}) = 1$ is constant, so $2\,\mathrm{Sc}(\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}) = 0$, and hence $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}) = 0$.

The lemma is not special to the qubit: it is the algebraic statement that a rank-one Hermitian idempotent carries no phase information. For the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_R) = \tfrac12(e_t + i\vec u_R)$ it can also be checked directly, since $\partial/\partial R_{\imath}\tilde\Pi_{\mathrm{id},++} = \tfrac12 i\,\partial/\partial R_{\imath}\vec u_R$ and $\mathrm{Sc}\bigl((e_t + i\vec u_R)\,\partial/\partial R_{\imath}\vec u_R\bigr) = \mathrm{Sc}(\partial/\partial R_{\imath}\vec u_R) + i\,\mathrm{Sc}(\vec u_R\,\partial/\partial R_{\imath}\vec u_R) = 0$, using $\vec u_R\cdot\partial/\partial R_{\imath}\vec u_R = 0$ from $|\vec u_R| = 1$. Both the general proof and the direct computation return zero.

The carrier of the Berry connection is therefore the **spinor** of the state module, not the density matrix. In the minimal left ideal $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ generated by the idempotent along the quantization axis, $\tilde\Pi_{\mathrm{id},++} = \tfrac12(e_t + i\vec e_z)$ — the third axis of the frame, a canonical print, while a state's own axis is the particular spatial direction $\vec u_{\mathrm r}$ — the spin-up eigenstate of $\tfrac12 i\vec R$ is

$$
\tilde{Ξ}_{+}(\theta,\theta_{\mathrm{azm}}) = \cos\tfrac{\theta}{2}\,E_{11} + \exp(i\theta_{\mathrm{azm}})\sin\tfrac{\theta}{2}\,E_{21}
\;\;\longleftrightarrow\;\;
\tilde{Ξ}_{+} = \tfrac12\cos\tfrac{\theta}{2}\bigl(e_t + i\vec e_z\bigr) + \tfrac12 \exp(i\theta_{\mathrm{azm}})\sin\tfrac{\theta}{2}\bigl(i\vec e_x + \vec e_y\bigr) ,
$$

where $\vec u_R = (\sin\theta\cos\theta_{\mathrm{azm}}, \sin\theta\sin\theta_{\mathrm{azm}}, \cos\theta)$ and $E_{11}, E_{21}$ are the matrix units of the isomorphism. The right-hand expression is an element of $\mathbb{B}$, the left-hand expression its matrix image; the two are the same object written in two notations. That $\tilde{Ξ}_{+}$ does lie in the ideal, that it is normalized, that it reproduces the idempotent, and that it is the eigenvector, are all verified by direct multiplication below.

**The bilinear relation.** The two notions of state are related by

$$
\tilde\Pi_{\mathrm{id},++}(\vec u_R) = \frac{\tilde{Ξ}_{+}(\theta,\theta_{\mathrm{azm}})\,\tilde{Ξ}_{+}(\theta,\theta_{\mathrm{azm}})^\dagger}{2\,\mathrm{Sc}\!\left(\tilde{Ξ}_{+}^{\dagger}\tilde{Ξ}_{+}\right)} ,
$$

which is the parent article's $\tilde{Ϛ}_{\Psi} = \tilde{Ξ}\tilde{Ξ}^{\dagger}/2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$. The density matrix forgets the phase of $\tilde{Ξ}_{+}$; the lemma says precisely that this forgotten phase is what the Berry connection measures. So the Berry phase is a property of the **state module** of the framework, not of the Bloch ball.

## The Berry Connection in Biquaternion Form

With the spinor in hand, the connection is defined by the plain form of the framework, read as the Hermitian pairing. For a normalized spinor $\tilde{Ξ}(R) \in \mathbb{B}\tilde Q_{\mathrm{id}}$ depending smoothly on the parameters,

$$
\boxed{\;
\mathcal{A}_{\imath}(R) \;=\; i\;\frac{\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\,\partial/\partial R_{\imath}\tilde{Ξ}\right)}{\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\tilde{Ξ}\right)}
\;}
$$

This is the standard Berry connection, written through the scalar part. Under the isomorphism, the quotient is the module Hermitian pairing $\langle\tilde{Ξ},\partial/\partial R_{\imath}\tilde{Ξ}\rangle_{*}:=\mathrm{Sc}(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ})$ divided by $\langle\tilde{Ξ},\tilde{Ξ}\rangle_{*}$; in the algebra it is the same number, and the two factors of $2$ that a contraction of $\mathbb{B}$ carries cancel between numerator and denominator. The definition uses the pairing that gives the Born rule, which is a structural point and not a coincidence of notation: the connection and the Born rule are two interpretations of one bilinear form on the state module.

**Reality.** For normalized $\tilde{Ξ}$, $2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ}) = 1$ is constant, so differentiating gives

$$
2\,\mathrm{Sc}\!\left(\partial/\partial R_{\imath}\tilde{Ξ}^{\dagger}\,\tilde{Ξ}\right) + 2\,\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ}\right) = 0 .
$$

The first term is the conjugate of the second (complex conjugation in $\mathbb{B}_{C}$ reverses the order inside the scalar part), so $\mathrm{Sc}(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ})$ is purely imaginary and $i$ times it is real. The connection is therefore a **real one-form** on parameter space. It is not an element of $\mathbb{B}_{\Phi}$ and not a biquaternion: it is a real number attached to each direction in parameter space.

**Local transformation.** Let $\theta_{\mathrm{cph}}(R)$ be a real function and let $\tilde{Ξ} \mapsto \tilde{Ξ}_{2} = \exp(i\theta_{\mathrm{cph}})\tilde{Ξ}$. Because $\exp(i\theta_{\mathrm{cph}})$ is central and $*$-unitary, it multiplies $\tilde{Ξ}$ from the left without ordering ambiguity, and

$$
\begin{aligned}
\mathrm{Sc}\!\left(\tilde{Ξ}_{2}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ}_{2}\right)
&= \mathrm{Sc}\!\left(\exp(-i\theta_{\mathrm{cph}})\tilde{Ξ}^{\dagger}\left(i\,\partial/\partial R_{\imath}\theta_{\mathrm{cph}}\,\exp(i\theta_{\mathrm{cph}})\tilde{Ξ} + \exp(i\theta_{\mathrm{cph}})\partial/\partial R_{\imath}\tilde{Ξ}\right)\right) \\
&= i\,\partial/\partial R_{\imath}\alpha\;\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\tilde{Ξ}\right) + \mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ}\right).
\end{aligned}
$$

Dividing by the norm and multiplying by $i$ gives

$$
\boxed{\;\mathcal{A}_{2,\imath} = \mathcal{A}_{\imath} - \partial/\partial R_{\imath}\alpha\;}
\qquad\text{for}\qquad \tilde{Ξ}_{2} = \exp(i\theta_{\mathrm{cph}})\tilde{Ξ} .
$$

This is the transformation law of an **abelian connection**. It is the same law as the electromagnetic local transformation $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ of *The Minimal Coupling in Biquaternionic Form*, and the same law as the electromagnetic Berry connection of the standard theory. The rest of this section makes the analogy precise and states its limits.

### Why the Analogy Is Structural and Not Decorative

The minimal coupling article derives its abelian connection from a precise algebraic object: the **centre** $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ of the algebra, whose $*$-unitary part is $\mathrm{U}(1) = \{\exp(i\theta_{\mathrm{cen}})\}$, with $\theta_{\mathrm{cen}}$ the real central angle. The phase $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$ it localizes is a central $*$-unitary element. The rephasing $\exp(i\theta_{\mathrm{cph}})$ of the eigenstate is also a central $*$-unitary element, of the same group. The two constructions therefore select the same structure group inside the same algebra,

$$
\mathrm{U}(1) = \mathrm{U}(\mathbb{B}_{C}) \subset \mathbb{B}_{C} \subset \mathbb{B} ,
$$

Here $\theta_{\mathrm{cph}}:=2\pi\,q\,\Gamma$ is the connection angle: the charge $q$ and the phase function $\Gamma$ are real, so the exponent is $i$ times a real number and the link is a phase of modulus one.

and the same additive transformation law. In this precise sense the Berry connection is a connection **of the same type** as the one the framework supplies for electromagnetism. What differs is everything else:

| | Minimal coupling connection $\tilde{A}_{\Phi}$ | Berry connection $\mathcal{A}$ |
|---|---|---|
| Base space | spacetime (the material sector) | parameter space $\mathcal{P} = S^2$ (the Bloch sphere) |
| Kind of object | a biquaternion in $\mathbb{B}_{\Phi}$ | a real scalar one-form on $\mathcal{P}$ |
| Structure group | $\mathrm{U}(1) = \mathrm{U}(\mathbb{B}_{C})$ | $\mathrm{U}(1) = \mathrm{U}(\mathbb{B}_{C})$ |
| Origin | localizing the central phase symmetry of a field equation | the rephasing freedom of an instantaneous eigenstate |
| Transformation | $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ | $\mathcal{A}_2 = \mathcal{A} - d\alpha$ |
| Curvature | $\tilde{F} = \mathrm{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}\right)$, $F_{\imath\jmath} = \partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath}$ | $\mathcal{F}_{\imath\jmath} = \partial/\partial R_{\imath}\mathcal{A}_{\jmath} - \partial/\partial R_{\jmath}\mathcal{A}_{\imath}$ |

The two connections share their structure group, their transformation law, and their definition of curvature; they are not the same field. The Berry connection is not obtained from $\tilde{A}_{\Phi}$, does not live on spacetime, and is not $\mathbb{B}_{\Phi}$-valued. It is literally the standard Berry connection, and its relation to the framework's electromagnetic connection is an analogy — an exact analogy of connection-theoretic type, but an analogy nonetheless. The question is returned to in the section *What the Framework Supplements and What Is Only Analogy*.

### The Integer Ambiguity

The transformation law has an immediate consequence for the holonomy. For a closed loop $\mathcal{C}$,

$$
\gamma = \oint_{\mathcal{C}}\sum_{\imath}\mathcal{A}_{\imath}\,dR_{\imath}
\;\longmapsto\;
\gamma - \oint_{\mathcal{C}}\sum_{\imath}\partial/\partial R_{\imath}\alpha\,dR_{\imath}
= \gamma - \oint_{\mathcal{C}} d\alpha .
$$

If $\exp(i\theta_{\mathrm{cph}})$ is single-valued on the loop, the last integral is $2\pi k$ for some integer $k$, the winding number of $\exp(i\theta_{\mathrm{cph}})$ around the loop. A single-valued rephasing of the eigenstate therefore shifts the closed-loop phase by $2\pi k$ and nothing more, so the invariant content is the phase modulo $2\pi$. This is the first of the article's traps, and it is now a statement about the transition functions of a $\mathrm{U}(1)$ bundle rather than about the arbitrariness of a wave function. The curvature below is the object that removes the ambiguity at the level of the integrand.

## The Berry Curvature

The **Berry curvature** is the exterior derivative of the connection,

$$
\mathcal{F}_{\imath\jmath} = \partial/\partial R_{\imath}\mathcal{A}_{\jmath} - \partial/\partial R_{\jmath}\mathcal{A}_{\imath} .
$$

It is invariant under the rephasing, because the added term is a gradient:

$$
\mathcal{F}_{2,\imath\jmath} = \mathcal{F}_{\imath\jmath} - \left(\partial^2/\partial R_{\imath}\partial R_{\jmath}\alpha - \partial^2/\partial R_{\jmath}\partial R_{\imath}\alpha\right) = \mathcal{F}_{\imath\jmath} .
$$

This is the same abelian curvature $F_{\imath\jmath} = \partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath}$ that appears in the minimal coupling article as the field strength of the connection, now on parameter space rather than on spacetime. For a three-dimensional parameter space, as here, the curvature is naturally a vector via the Hodge dual, $\mathcal{F}_{\imath} = \tfrac12\epsilon_{\imath ij}\mathcal{F}_{ij}$.

The two routes to the phase. For a closed loop $\mathcal{C} = \partial\mathcal{S}$ bounding a surface $\mathcal{S}$ on which the connection is smooth, Stokes' theorem gives

$$
\oint_{\mathcal{C}}\sum_{\imath}\mathcal{A}_{\imath}\,dR_{\imath} = \int_{\mathcal{S}}\sum_{\imath,\jmath}\mathcal{F}_{\imath\jmath}\,dS_{\imath\jmath} .
$$

The left-hand route integrates the connection; the right-hand route integrates the curvature. Both are used on the example below, and their agreement is what the phrase "the phase is the flux of the curvature" means. The smoothness qualification is not cosmetic: on the sphere the connection has a Dirac-string singularity in any single coordinate patch, and the surface must be chosen in a patch where the connection is regular. The next section exhibits this explicitly, because it is also the mechanism by which the $2\pi$ ambiguity of the previous section appears.

It is worth recording that the curvature is a **local** object while the connection is not. The lemma of the previous section says that the curvature cannot be written as $\mathrm{Sc}(\tilde Q_{\mathrm{id}}\,d\tilde Q_{\mathrm{id}})$ either — like the connection, it requires the spinor. What the idempotent loses is the connection; what it never had is the phase.

## The Two-Level Example: Spin-1/2 in a Slowly Rotating Field

Take a spin-1/2 in a magnetic field whose direction rotates at a fixed polar angle, so that in the biquaternion framework

$$
\tilde H_{\Psi,\mathrm{ham}}(r'_t) = \tfrac12\,i\,\vec R(r'_t) , \qquad
\vec R(r'_t) = R\bigl(\sin\theta_0\cos(\omega r'_t/c),\ \sin\theta_0\sin(\omega r'_t/c),\ \cos\theta_0\bigr) ,
$$

with $R > 0$ and $\theta_0 \in (0,\pi)$ fixed. The path is the circle $\theta = \theta_0$ on the Bloch sphere, traversed once per period $T = 2\pi/\omega$, and the gap is $\mathcal{G}_{\mathrm{gap}} = R$ everywhere on the path, so the adiabatic theorem applies provided the rotation is slow compared with the gap, $f_{\mathrm{frq}}\ll  R$. The parameter $\theta_{\mathrm{azm}} = \omega r'_t/c$ runs from $0$ to $2\pi$.

The spin-up spinor is $\tilde{Ξ}_{+}$ of the previous section with $\theta = \theta_0$. Its connection is computed by direct application of the definition, and the result is

$$
\mathcal{A}_\theta = 0 , \qquad
\mathcal{A}_{\theta_{\mathrm{azm}}} = -\sin^2\frac{\theta}{2} = -\frac{1-\cos\theta}{2} .
$$

The component $\mathcal{A}_\theta$ vanishes because $\tilde{Ξ}_{+}$ depends on $\theta$ only through the real factors $\cos(\theta/2)$ and $\sin(\theta/2)$, whose contributions to $\langle\tilde{Ξ},\partial/\partial \theta\tilde{Ξ}\rangle_{*}$ cancel; the component $\mathcal{A}_{\theta_{\mathrm{azm}}}$ comes from the phase $\exp(i\theta_{\mathrm{azm}})$, giving $\langle\tilde{Ξ},\partial/\partial \theta_{\mathrm{azm}}\tilde{Ξ}\rangle_{*} = i\sin^2(\theta/2)$ and hence $\mathcal{A}_{\theta_{\mathrm{azm}}} = -\sin^2(\theta/2)$. Written as a one-form,

$$
\mathcal{A} = -\frac{1-\cos\theta}{2}\,d\theta_{\mathrm{azm}} ,
$$

which is regular at the north pole $\theta = 0$ and singular at the south pole. The singularity is the **Dirac string** of this connection: no single expression for $\mathcal{A}$ is smooth on the whole sphere, and a second patch is needed near the south pole. The curvature needs no patch:

$$
\mathcal{F} = d\mathcal{A} = -\frac{1}{2}\sin\theta\; d\theta \wedge d\theta_{\mathrm{azm}} ,
\qquad
\mathcal{F}_{\theta\theta_{\mathrm{azm}}} = \partial/\partial \theta\mathcal{A}_{\theta_{\mathrm{azm}}} = -\frac{\sin\theta}{2} .
$$

Route 1: the line integral. The loop is at fixed $\theta_0$, so

$$
\boxed{\;\gamma_+ = \oint_{\mathcal{C}}\sum_{\imath}\mathcal{A}_{\imath}\,dR_{\imath} = \int_0^{2\pi}\mathcal{A}_{\theta_{\mathrm{azm}}}\big|_{\theta_0}\,d\theta_{\mathrm{azm}}
= -\frac{1-\cos\theta_0}{2}\cdot 2\pi
= -\frac{\theta_{\mathrm{sol}}}{2}\;}
$$

where

$$
\theta_{\mathrm{sol}} = 2\pi\bigl(1-\cos\theta_0\bigr)
$$

is the solid angle of the spherical cap bounded by the loop.

Route 2: the surface integral. The same loop bounds the north cap $0 \le \theta \le \theta_0$, on which the connection above is regular. Integrating the curvature,

$$
\int_{\mathcal{S}}\mathcal{F} = \int_0^{\theta_0}\!\!\int_0^{2\pi} -\frac{\sin\theta}{2}\,d\theta\,d\theta_{\mathrm{azm}}
= -\frac{1}{2}\cdot 2\pi\bigl(1-\cos\theta_0\bigr) = -\frac{\theta_{\mathrm{sol}}}{2} .
$$

The two routes agree, and they agree for **every** $\theta_0$, not merely at the value used to construct either expression. The agreement is a check of the pair of formulas against each other on a one-parameter family of loops; written out numerically for five values of $\theta_0$,

| $\theta_0$ | $30^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $150^\circ$ |
|---|---|---|---|---|---|
| $\gamma_+$ (line) | $-0.4209$ | $-1.5708$ | $-3.1416$ | $-4.7124$ | $-5.8623$ |
| $\gamma_+$ (surface) | $-0.4209$ | $-1.5708$ | $-3.1416$ | $-4.7124$ | $-5.8623$ |

The equator, $\theta_0 = \pi/2$, is the case $\gamma_+ = -\pi$; the half-angle form $-\theta_{\mathrm{sol}}/2$ is the standard spin-1/2 result, with the sign convention that the spin-up branch is the one followed.

**Speed independence.** Replacing the uniform rotation $\theta_{\mathrm{azm}} = \omega r'_t/c$ by a non-uniform $\theta_{\mathrm{azm}}(r'_t) = 2\pi(r'_t/T)^3$ with the same endpoints changes nothing in either route: the line integral is $\int_0^{2\pi}\mathcal{A}_{\theta_{\mathrm{azm}}}\,d\theta_{\mathrm{azm}}$ once the substitution is made, and the numerical value is again $-\pi$ at the equator and $-\theta_{\mathrm{sol}}/2$ generally. The dynamical phase over the same period is $-2\pi\int_0^T  \frac{R}{2}\,dr'_t = -\pi R\,T$, which scales with $T$; the geometric phase does not. The contrast is the definition of the word "geometric".

**The $2\pi$ ambiguity, exhibited.** The spin-down branch makes the patch structure visible. In the representative adapted to the north pole the spin-down connection is

$$
\mathcal{A}_{\theta_{\mathrm{azm}},(-)} = +\frac{1-\cos\theta}{2} ,
$$

giving $\gamma_- = +\theta_{\mathrm{sol}}/2$. In the representative adapted to the south pole the same band has $\mathcal{A}_{\theta_{\mathrm{azm}},(-)} = -\cos^2(\theta/2)$, which differs from the first by exactly $1$. Around the equator loop the two expressions give phases differing by $2\pi$: $+\pi$ against $-\pi$. Both are legitimate local descriptions of the same band, they differ by the non-single-valued phase $\exp(-i\theta_{\mathrm{azm}})$ on the overlap, and they define the same curvature, $+\tfrac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$. The physical content is the pair of statements $\gamma_- - \gamma_+ = \theta_{\mathrm{sol}}$ and $\gamma_\pm$ defined modulo $2\pi$; stating either phase as a single absolute real number requires choosing a patch, and the choice is not physical. This is the first trap of the introduction, made concrete.

What was checked, and on what case. The spinor normalization $2\,\mathrm{Sc}(\tilde{Ξ}_{+}^{\dagger}\tilde{Ξ}_{+}) = 1$; the reproduction $\tilde{Ξ}_{+}\tilde{Ξ}_{+}^{\dagger} = \tilde\Pi_{\mathrm{id},++}(\vec u_R)$ of the idempotent; the eigenvalue equation $\tilde H_{\Psi,\mathrm{ham}}\tilde{Ξ}_{+} = \tfrac{R}{2}\tilde{Ξ}_{+}$; the spectral decomposition $\tilde H_{\Psi,\mathrm{ham}} = \tfrac{R}{2}\tilde\Pi_{\mathrm{id},++} - \tfrac{R}{2}\tilde\Pi_{\mathrm{id},--}$; the connection components above; the curvature; the two routes and their agreement on the five loops; the speed independence on a non-uniform reparametrization; and the $2\pi$ shift between the two patches of the spin-down band. All were recomputed in exact arithmetic from the quaternion multiplication rules, and the two-route agreement was in addition recomputed independently by numerical quadrature. No formula in this article rests on a single case chosen to fit it.

## Quantisation on a Closed Surface

The example of the previous section computed a flux over a **cap** and found it continuous in the loop: $-\pi(1-\cos\theta_0)$, which ranges continuously from $0$ to $-2\pi$ as $\theta_0$ goes from $0$ to $\pi$. An open surface therefore does not quantise anything — the phase on a loop is a continuous geometric quantity, and that is all.

The situation is different for a **closed** surface. Integrating the spin-up curvature over the whole Bloch sphere,

$$
\int_{S^2}\mathcal{F} = \int_0^{\pi}\!\!\int_0^{2\pi} -\frac{\sin\theta}{2}\,d\theta\,d\theta_{\mathrm{azm}} = -2\pi ,
$$

so the **first Chern number** of the spin-up eigenbundle is the integer

$$
\boxed{\;C_+ = \frac{1}{2\pi}\int_{S^2}\mathcal{F} = -1\;}
$$

For the spin-down branch, in the representative adapted to the north pole, the curvature is $+\tfrac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$ and $C_- = +1$. The two curvatures are equal and opposite at every point,

$$
\mathcal{F}_{(+)} + \mathcal{F}_{(-)} = 0 ,
$$

and the Chern numbers sum to zero. This is required: a rank-two bundle over $S^2$ whose two eigenlines are complementary has total first Chern number zero, because its determinant line is trivial. The check on the second band is a case that the first band did not supply, and it is the two-band completeness relation, not the single-band computation, that fixes the relative sign.

Why the closed surface matters, and why it can be closed. The closed-surface integral is a **topological** statement, not a statement about the loop. The curvature is the field of a point source at the origin of parameter space. Writing $\vec u_R = \vec R/R$, the spin-up curvature three-vector is

$$
\vec{\mathcal{F}} = -\frac{1}{2}\,\frac{\vec u_R}{R_{2}} ,
$$

the field of a point degeneracy of charge $g = -1/2$ at $\vec R = 0$, and the Chern number is twice the charge, $C_+ = 2g = -1$. But $\vec R = 0$ is exactly where the two levels become degenerate and the gap closes; the connection and the adiabatic theorem both fail there. The Bloch sphere at a fixed magnitude $R$ avoids the origin, which is why the integral over it is well defined, and the integer it computes counts the degeneracies enclosed. If the surface were allowed to pass through $\vec R = 0$, or if the gap closed anywhere on it, the integral would not be defined. Quantisation, closedness, and the non-closing gap are therefore one requirement, not three.

**Robustness under deformation.** The integer cannot change under a deformation of the Hamiltonian that keeps the gap open. To see this within the two-level family, let the direction field be distorted by a monotone function $\Theta(\theta)$ with $\Theta(0) = 0$ and $\Theta(\pi) = \pi$. The connection is again $\mathcal{A}_{\theta_{\mathrm{azm}}} = -\sin^2(\Theta/2)$ and the curvature is

$$
\mathcal{F} = -\frac{1}{2}\sin\Theta\;\frac{d\Theta}{d\theta}\; d\theta\wedge d\theta_{\mathrm{azm}} ,
$$

whose integral over the sphere is

$$
-\frac{1}{2}\cdot 2\pi\int_0^{\pi}\sin\Theta\,\frac{d\Theta}{d\theta}\,d\theta
= -\frac{1}{2}\cdot 2\pi\bigl[-\cos\Theta\bigr]_0^{\pi}
= -\frac{1}{2}\cdot 2\pi\cdot 2 = -2\pi ,
$$

independent of $\Theta$. The specific family $\Theta(\theta) = \theta + s\sin\theta$, monotone for $|s| < 1$, was checked at $s = 0, \tfrac12, -\tfrac34, \tfrac{9}{10}$ and gives $C_+ = -1$ at every value. Equivalently, for a general nonvanishing smooth $\vec b(\vec u_R)$, the spin-up curvature is $-\tfrac12$ times the pullback of the area form of $S^2$ by the map $b : S^2 \to S^2$, and its integral is $-2\pi$ times the degree of that map. The degree is an integer that a continuous deformation cannot change without the map passing through zero somewhere — that is, without the gap closing. The quantisation is thus protected by the same condition that makes the adiabatic theorem valid.

## When the Eigenbundle Exists: Three Obstructions

Everything above has assumed that the eigenvectors of the parameterised Hamiltonian form a bundle over the parameter space, and that a continuous branch of the eigenvector can be followed from one end of a loop to the other. That assumption is a topological statement, and it has a price: it is exactly the statement that the fibre is everywhere non-empty and can be chosen continuously. The mathematics literature asks the existence question in its own right — over an arbitrary parameterised family of matrices, *when do the eigenvectors form a bundle?* — and answers it by a classification in terms of cross-sections. The answer is recorded here because the word *eigenbundle* is otherwise used in this article at no cost, and the cost is what makes the word more than a synonym for "eigenvector".

The setting and the classification. Let $Ξ : B \to \operatorname{End}(V)$ be a continuous field of operators over a base space $B$, with $V$ of dimension $n$, and let $k \le n$. The object whose existence is in question is the **$k$-spectral bundle**: the bundle over $B$ whose fibre at $b$ is the $k$-dimensional eigenspace of $Ξ(b)$ for a chosen eigenvalue. Consider the intermediate spaces

$$
L_3 = \bigl\{(b,\eta,W,v) \;:\; \eta \text{ an eigenvalue of } Ξ(b),\; W \text{ a $k$-plane eigenspace of } \eta,\; v \in W \bigr\},
$$

with $L_2$ and $L_1$ the images of $L_3$ under the projections that forget $v$ and then $W$. The projections

$$
L_3 \xrightarrow{\;\pi_z\;} L_2 \xrightarrow{\;\pi_y\;} L_1 \xrightarrow{\;\pi_x\;} B
$$

make $\pi_z$ a $k$-plane bundle wherever it is defined, and the existence question becomes a lifting problem.

**Theorem (classification, Gottlieb 2003).** The $k$-spectral bundles of the field $Ξ$ over $B$ are in one-to-one correspondence with the cross-sections of the composite map $\pi_x \circ \pi_y : L_2 \to B$.

**The three cross-sections.** The composite splits into two, and a further one is needed for an eigenvector field, so the existence question splits into three.

1. $s_1 : B \to L_1$, a continuous eigenvalue branch. A cross-section $s_1(b) = (b, \eta(b))$ exists exactly when there is a continuous function $\eta : B \to K$ whose every value is an eigenvalue of $Ξ(b)$ whose eigenspace has dimension $\ge k$. It fails when the eigenvalue branch cannot be continued — the elementary example is a field of real rotation matrices, which has no real eigenvalue at all over part of the base, or an eigenvalue crossing at which two branches exchange.
2. $s_2 : s_1(B) \to L_2$, a continuous choice of eigenspace. Given the branch, $s_2(b) = (b,\eta(b),W_b)$ is a continuous map $B \to G_{\imath}(V)$ into the Grassmannian of $k$-planes in $V$. It fails when the eigenvalue exists at every point but its eigenspace cannot be selected continuously — the level crossing again, seen one floor up.
3. $s_3$, a nowhere-zero eigenvector field. Given the first two, the spectral bundle $\pi_z$ restricts to a $k$-plane bundle over $B$, and a nowhere-zero cross-section of it is a nowhere-zero eigenvector field. Its existence is the vanishing question for that bundle, and the Chern number computed above is its invariant.

So the eigenbundle of a two-band Hamiltonian over the Bloch sphere exists because all three cross-sections exist: the eigenvalues $\eta_{\pm} = h_t \pm \lvert\vec h_\Psi\rvert$ are continuous and exchange only where $|\vec h_\Psi| = 0$, the eigenline can be chosen continuously on any chart, and the Chern number $C_\pm = \mp 1$ is the invariant of the last step, not of the first two. The adiabatic theorem of this article is stated under precisely the hypothesis that the three exist.

**Boundary.** The classification is a statement of homotopy theory, and this article records it and does not use it. What the corpus takes from it is the sharp form of the assumption it has been making: the "gap does not close along the surface" condition, used above only to make an integral well defined, is the condition that the first two cross-sections extend over the whole surface, and an obstruction at any of the three steps is a topological reason for a phase that cannot be computed. The theory's machinery — the diagram, the lifting spaces, the obstruction classes — is not imported into the algebra, and no biquaternionic statement is claimed to follow from it.

## Degenerate Levels and the Abelian Case

Every phase computed so far is a single real number modulo $2\pi$. That is the **abelian** case, and it holds because the traversed level is non-degenerate: the two eigenvalues $\eta_{\pm} = h_t \pm |\vec h_\Psi|$ of the Hamiltonian are distinct, the eigen-idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u_\Psi),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_\Psi)$ are rank one, and the adiabatic evolution acquires one phase, not a matrix of phases. The general adiabatic theorem for a degenerate level replaces the connection by a matrix-valued one-form and the phase by a $*$-unitary matrix on the degenerate subspace; that is the non-abelian, or Wilczek–Zee, case, and it is a genuinely different object.

Which case is available here. For a single-qubit Hamiltonian the degeneracy condition is $h_t + |\vec h_\Psi| = h_t - |\vec h_\Psi|$, i.e. $|\vec h_\Psi| = 0$, i.e. $\vec h_\Psi = 0$. So the only degenerate Hamiltonian in $\mathbb{B}_{\Psi}$ is a multiple of the identity, $\tilde H_{\Psi,\mathrm{ham}} = h_t e_t$, for which the two levels coincide and the eigen-idempotents are not defined at all. That is the same point at which the gap closes and the adiabatic theorem fails. There is therefore no level of multiplicity greater than one in a single-qubit framework: degeneracy and gap closing coincide, and the abelian case is the only case. The non-abelian Berry phase requires a level of dimension greater than one separated from the rest of the spectrum, which in this framework means at least three levels, hence at least $\mathbb{B}^{\otimes n}$ for $n \geq 2$. The parent article leaves the tensor product $\mathbb{B}^{\otimes_\mathbb{C} n} \cong M_{2^n}(\mathbb{C})$ as an open question, so the non-abelian case is out of reach of the present article and is recorded as a gap rather than approximated.

*Reading of the symbol.* $\mathbb{B}^{\otimes_\mathbb{C} n}$ is the tensor power over $\mathbb{C}$, isomorphic to $M_{2^{n}}(\mathbb{C})$ on $S^{\otimes n}=\mathbb{C}^{2^{n}}$; the reading of the register is fixed in [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).

This is a case where the framework's smallness is informative rather than limiting: the reason the Berry phase is abelian here is not a choice of convenience but a fact about a two-level algebra, and the reason it cannot be made non-abelian is the same fact.

## What the Framework Supplements and What Is Only Analogy

The question left open in the introduction can now be answered precisely. The biquaternion framework's connection is not the Berry connection, and the Berry connection is not its connection. The two statements are different and both matter.

The Berry connection is literally the standard one. Written in the algebra it is

$$
\mathcal{A}_{\imath} = i\,\frac{\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ}\right)}{\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\tilde{Ξ}\right)} ,
$$

and under the isomorphism this is the standard expression $i\langle\tilde{Ξ},\partial/\partial R_{\imath}\tilde{Ξ}\rangle_{*}/\langle\tilde{Ξ},\tilde{Ξ}\rangle_{*}$ on $\mathbb{C}^2$. No new field is introduced and no new phase is predicted: the biquaternion article and the standard article compute the same numbers, as the two-route check on the rotating field demonstrates. The framework's contribution to the *object* is notational.

The relation to the framework's own connection is an analogy. The abelian connection $\tilde{A}_{\Phi}$ of *The Minimal Coupling in Biquaternionic Form* is a biquaternion-valued field on spacetime, obtained from localizing the central phase symmetry of a field equation. The Berry connection is a real one-form on parameter space, obtained from the rephasing freedom of an instantaneous eigenstate. They are of the same *connection type* — same structure group $\mathrm{U}(1) = \mathrm{U}(\mathbb{B}_{C})$, same transformation law, same curvature definition — but they are different objects on different base spaces, and the framework does not identify them. Anyone who reads the shared $\mathrm{U}(1)$ as an identity has read more than is there.

What the framework does supply, beyond the rewriting, is a set of structural placements.

- The parameter space is the state space. For the two-level Hamiltonian the effective parameter space is the Bloch sphere $S^2$, which is the manifold of idempotents $\tilde\Pi_{\mathrm{id},++}(\vec{u})$ of $\mathbb{B}_{\Psi}$ — the pure states of the informational sector. The Berry connection is thus a connection on a bundle over the space of pure states, and the Chern number is a property of that space's topology. This is a genuine placement: the framework names both the state space and the parameter space as the same canonical object.
- One pairing for the Born rule and the connection.  Both $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ and $\mathcal{A}_{\imath}$ are built from the Hermitian form of the state module, read through the scalar part; the framework makes it visible that the Born rule and the Berry connection are two interpretations of one bilinear form.- The structure group is already in the algebra. The $\mathrm{U}(1)$ of the Berry phase is the $*$-unitary part of the centre $\mathbb{B}_{C}$ — the same group, in the same algebra, that the minimal coupling article attaches to electromagnetism. The framework does not have to be supplied with a phase group; it has one.
- The connection requires the spinor, not the density matrix. The lemma $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}) = 0$ is the cleanest form of the statement that the geometric phase is a property of the module vector's phase, not of the Bloch-ball point. The framework forces the distinction between the spinor and the idempotent that the algebraic formulation otherwise leaves implicit.
- The same scalar imaginary. The $i$ in $\mathcal{A} = i\langle\tilde{Ξ},d\tilde{Ξ}\rangle_{*}$ is the central scalar imaginary that also appears in $i r'_t$, in the central phase $\exp(i\theta_{\mathrm{cph}})$, and as the complex structure of the state module. The minimal coupling article flagged the shared generator as possibly vacuous because the phase is central; the Berry connection adds a third appearance without resolving the question. It is recorded as an observation, not a result.
- The classical counterpart is the same holonomy. Hannay's angle is the classical counterpart of the Berry phase, and *Hannay's Angles and the Classical Geometric Phase in Biquaternionic Form* derives it on the coadjoint orbit of a classical spin, where the angle is the accumulated twist of the rotor about the direction and the loop is the cycle of the slowly varied parameters. The quantum statement here and the classical statement there are one geometric fact on two state spaces: the Bloch sphere of $\mathbb{B}_{\Psi}$ and the orbit of a pure quaternion. The factor $\tfrac12$ of the half-solid-angle rule appears in both, and for the same reason — the rotor covers the rotation twice.

**What is only transcribed.** The adiabatic theorem, the Berry phase formula, the Stokes relation, and the Chern-number quantisation are standard results carried into the algebra. The framework supplies the $\frac{1}{2\pi}$ from outside, as the corpus notes: until the single-valuedness of a phase is imposed, the algebra is a classical complexified structure. The integer $C = \pm 1$ is a fact about the degree of a map of $S^2$, not a fact about $\mathbb{B}$. For a single qubit this article reports a reformulation and no new physics.

A second, independent occurrence of the same factor, kept apart. The mathematics literature on fields of Lorentz transformations contains a factor of the same algebraic form. There the eigenvector of the transformation field at a point is followed from one observer to another, and in the null case the eigenvector is multiplied by $\sqrt{(1-\beta)/(1+\beta)}$ — the expression that *Exercise: The Relativistic Doppler Effect* derives as the longitudinal receding factor, and nothing else. The source presents the eigenvector factor as analogous to Berry's phase. The corpus records the coincidence of the expression and does not merge the two objects: the transport factor there is real, is a function of the two observers and the field alone, and carries no loop and no holonomy, while the Berry factor is complex and depends on the history of a path in parameter space. The analogy is the source's, and the equation is the only thing the two share.

A neighbouring sense of "geometric phase", to be kept apart. The phases above are holonomies of a $\mathrm{U}(1)$ connection on a parameter space, and they are quantum-mechanical. The biquaternionic literature uses the phrase for a second, unrelated object. In the complex-quaternionic constructions treated in the companion article *The Lorentz Group as Biquaternion Norm Automorphisms*, the invariant $\sigma = z_1^2+z_2^2+z_3^2$ of the algebra automorphisms is complex, and its argument,

$$
\alpha = \arg\sigma , \qquad \tan\alpha = \frac{2\,\vec p\cdot\vec q}{|\vec p|^2-|\vec q|^2} , \qquad z_a = p_a+iq_a ,
$$

is a **Lorentz invariant** — the argument of an invariant is invariant — and the source calls it a "geometric phase" accompanying a displacement in spacetime. It is geometric in the plain sense that it is a function of the complexified metric rather than of the dynamics, and the source proposes it as the origin of quantum interference. It is *not* a Berry phase, and it shares with one nothing but the name: there is no adiabatic loop, no connection, no $\mathrm{U}(1)$ holonomy, no parameter space of Hamiltonians, and no $\frac{1}{2\pi}$. It is the phase that labels the fibre of the bilinear map from $\mathbb{C}^3$ to the induced real coordinates, so it is a function of the point and carries no path dependence at all — the opposite of the defining property of the Berry phase. The corpus records it as a distinct sense of the words and does not identify the two.

## Open Questions

1. The non-abelian case. The Wilczek–Zee phase needs a degenerate level separated from the rest of the spectrum. In a single qubit this is impossible; it requires $\mathbb{B}^{\otimes_\mathbb{C} n}$, whose tensor product the parent article leaves open. Does the framework's own non-commutativity supply a natural matrix-valued connection on a many-qubit state module, and if so is it the standard one?

2. A $\mathbb{B}$-valued geometric phase. The connection defined here is $\mathrm{U}(1)$-valued because the eigenstate's rephasing freedom is central. Could a non-central, $\mathbb{B}$-valued connection on the state module define a geometric phase intrinsic to the algebra, without tensor products? The non-abelian structure of the minimal coupling article suggests the algebra has the wherewithal; nothing here constructs it.

3. The local complex structure. The series makes the spacetime complex structure local through $c = 1/\sqrt{\epsilon\mu}$, while the scalar imaginary $i$ of the state module is a global central element. If the complex structure is local, does the Berry phase — which uses $i$ as the complex structure of the state module — see the local structure? *The Schrödinger Equation in Biquaternionic Form* records the same tension as an open question, and this article inherits it.

4. The relativistic Berry phase. The spinor module of $\mathbb{B}$ carries a Lorentz action and the framework contains a biquaternion Dirac equation. What is the geometric phase of a relativistic spinor under an adiabatic Lorentz transformation, and does the boost (non-$*$-unitary) part contribute? Not addressed here.

5. Empirical content. The Berry phase is observable in interference experiments. The reformulation predicts exactly what the standard theory predicts; whether the framework's additional structure implies any deviation is, as everywhere in the series, the open question.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the direction the loop encircles, and the projection read is the spin weight along it.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Berry phase is the geometric phase acquired by an adiabatic eigenstate around a closed loop in parameter space. It is computed by two equivalent routes, the line integral of the **Berry connection** and the surface integral of the **Berry curvature**, and it is defined modulo $2\pi$ because a rephasing of the eigenstate is a local transformation.

In the biquaternion framework the instantaneous eigenstate of $\tilde H_{\Psi,\mathrm{ham}} = \tfrac12 i\vec R$ is the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_R),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_R)$, but the idempotent is **blind** to the connection: $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}}) = 0$ identically. The connection is carried by the **spinor** $\tilde{Ξ}$ of the carrier $\mathbb{B}\tilde Q_{\mathrm{id}}$, a closed subspace of complex dimension two, and is defined by the Hermitian form of the state module, read through the scalar part,

$$
\mathcal{A}_{\imath} = i\,\frac{\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ}\right)}{\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger}\tilde{Ξ}\right)} ,
\qquad
\mathcal{A}_{2,\imath} = \mathcal{A}_{\imath} - \partial/\partial R_{\imath}\alpha
\quad\text{for}\quad \tilde{Ξ}_{2} = \exp(i\theta_{\mathrm{cph}})\tilde{Ξ} ,
\qquad
\mathcal{F}_{\imath\jmath} = \partial/\partial R_{\imath}\mathcal{A}_{\jmath} - \partial/\partial R_{\jmath}\mathcal{A}_{\imath} .
$$

The structure group is the $*$-unitary part of the centre $\mathbb{B}_{C}$, the same $\mathrm{U}(1)$ that the minimal coupling article attaches to the algebra, and the transformation law is the same additive law as $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$. The relation between the two connections is an exact **analogy of connection type**, not an identity: they live on different base spaces, are objects of different kinds, and the framework does not equate them.

On spin-1/2 in a slowly rotating field with the loop at polar angle $\theta_0$, the connection is $\mathcal{A} = -\tfrac{1-\cos\theta}{2}d\theta_{\mathrm{azm}}$, the curvature is $\mathcal{F} = -\tfrac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$, and both routes give $\gamma_+ = -\theta_{\mathrm{sol}}/2$ for every $\theta_0$, where $\theta_{\mathrm{sol}} = 2\pi(1-\cos\theta_0)$ is the solid angle of the loop. The phase is independent of the speed of traversal, unlike the dynamical phase. The two spin branches have equal and opposite curvatures and Chern numbers $C_\pm = \mp 1$, summing to zero. Over a **closed** surface the flux is quantised as the Chern number and is robust under gap-preserving deformations; over an open cap it is the continuous solid angle, so the quantisation is specifically a closed-surface statement, and the surface must avoid the degeneracy point $\vec R = 0$ where the gap closes and the connection is singular. That point is a parameter-space degeneracy, and the flux it carries is quantised.

The level is non-degenerate throughout, so the phase is abelian; the non-abelian (degenerate-level) case is unavailable in a single-qubit framework, where degeneracy and gap closing coincide, and it is left as a gap together with the many-qubit tensor product. For a single qubit the article is a reformulation; its structural content is that the parameter space is the Bloch sphere of $\mathbb{B}_{\Psi}$, that the connection and the Born rule come from one plain form, read as the Hermitian pairing, that the connection requires the spinor rather than the density matrix, and that the $\mathrm{U}(1)$ of the phase is the centre of the algebra rather than an imported group.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, central; complex structure of the state module |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ | Centre of the algebra; $\mathrm{U}(1) = \mathrm{U}(\mathbb{B}_{C})$ its $*$-unitary part |
| $\mathbb{B}_{\Psi}, \mathbb{B}_{\Phi}$ | Hermitian (informational) and anti-Hermitian (material) sectors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $\tilde H_\Psi = h_t e_t + i\vec h_\Psi$ | General Hermitian observable |
| $\tilde H_{\Psi,\mathrm{ham}} = h_t e_t + i\vec h_\Psi$ | Hermitian Hamiltonian, the energy |
| $\tilde\Pi_{\mathrm{id},++}(\vec{u}) = \tfrac12(e_t + i\vec{u}),\quad \tilde\Pi_{\mathrm{id},--}(\vec{u}) = \tfrac12(e_t - i\vec{u})$ | Idempotent (pure state / eigen-idempotent) |
| $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | Scalar part of the Hermitian pairing (Born rule and the connection) |
| $\langle\tilde{Ξ}_1,\tilde{Ξ}_2\rangle_{*}=\mathrm{Sc}(\tilde{Ξ}_1^{\dagger}\tilde{Ξ}_2)$ | Module Hermitian pairing of spinors |
| $\mathbb{B}\tilde Q_{\mathrm{id}}$ | Minimal left ideal; the state module of spinors $\tilde{Ξ}$ |
| $\tilde{Ξ}_{\pm}$ | Normalized instantaneous eigen-spinor |
| $\tilde{Ϛ}_{\Psi} = \tilde{Ξ}\tilde{Ξ}^{\dagger}/2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ | Density matrix associated to a spinor |
| $\vec R$, $R = \lvert\vec R\rvert$, $\vec u_R$ | Parameter vector, its magnitude, its direction; $\vec u_R \in S^2$ |
| $\mathcal{P} = S^2$ | Parameter space = Bloch sphere of $\mathbb{B}_{\Psi}$ |
| $\theta, \theta_{\mathrm{azm}}$ | Polar and azimuthal angles on the Bloch sphere |
| $\mathcal{A}_{\imath}$ | Berry connection, $i\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\tilde{Ξ})/\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ |
| $\mathcal{A}_{2,\imath} = \mathcal{A}_{\imath} - \partial/\partial R_{\imath}\alpha$ | Local transformation of the Berry connection |
| $\mathcal{F}_{\imath\jmath} = \partial/\partial R_{\imath}\mathcal{A}_{\jmath} - \partial/\partial R_{\jmath}\mathcal{A}_{\imath}$ | Berry curvature |
| $\gamma_\pm$ | Berry phase of the spin-up / spin-down band |
| $\theta_{\mathrm{sol}} = 2\pi(1-\cos\theta_0)$ | Solid angle of the cap bounded by the loop |
| $\mathcal{G}_{\mathrm{gap}} = R$ | Spectral gap; closes at $\vec R = 0$ |
| $C_\pm = \mp 1$ | First Chern numbers of the two bands over $S^2$ |
| $B$, $Ξ : B \to \operatorname{End}(V)$, $V$ | Base (parameter) space, matrix field, fibre $V$ of dimension $n$ |
| $L_1 \subset B\times K$, $L_2 \subset B\times K\times G_{\imath}(V)$, $L_3$ | Eigenvalue, eigenspace and eigenvector incidence spaces of the field |
| $s_1, s_2, s_3$ | The three cross-sections: continuous eigenvalue branch, continuous $k$-plane selection, nowhere-zero eigenvector field |
| $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ | Minimal coupling connection and its transformation (for contrast) |

## Further Reading

- M. V. Berry, "Quantal phase factors accompanying adiabatic changes," *Proceedings of the Royal Society of London A* 392 (1984) 45–57, for the original geometric phase.
- B. Simon, "Holonomy, the quantum adiabatic theorem, and Berry's phase," *Physical Review Letters* 51 (1983) 2167–2170, for the fibre-bundle formulation and the connection.
- F. Wilczek and A. Zee, "Appearance of gauge structure in simple dynamical systems," *Physical Review Letters* 52 (1984) 2111–2114, for the non-abelian phase of a degenerate level.
- Y. Aharonov and J. Anandan, "Phase change during a cyclic quantum evolution," *Physical Review Letters* 58 (1987) 1593–1596, for the non-adiabatic generalisation.
- D. H. Gottlieb, "Eigenbundles, Quaternions, and Berry's Phase," arXiv:math/0304281 [math.AT] (2003), for the existence question treated as a homotopy-theoretic classification: the three cross-sections $s_1, s_2, s_3$ of the spectral bundle, recorded in the section above, and a 4 by 4 complex-quaternion realization used only as an example.
- A. Shapere and F. Wilczek, *Geometric Phases in Physics* (World Scientific, 1989), for the collected theory and its applications.
- M. Nakahara, *Geometry, Topology and Physics* (Institute of Physics, 2003), for connections, curvature, Chern numbers, and the fibre-bundle formulation.
- The companion articles of this series: [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html), [Four-Vectors and the Interval](four-vectors-and-the-interval.html), [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), [Quantum Physics in Biquaternionic Form](quantum-physics-in-biquaternionic-form.html), [The Schrödinger Equation in Biquaternionic Form](the-schrodinger-equation-in-biquaternionic-form.html), [Spin-1/2 Quantum Physics in Biquaternionic Form](spin-1-2-quantum-physics-in-biquaternionic-form.html), [Exercise: Spin Precession in a Magnetic Field](exercise-spin-precession-in-a-magnetic-field.html), Generic Model's [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html), [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html), and [Quantum Gates and Circuits in Biquaternionic Form](quantum-gates-and-circuits-in-biquaternionic-form.html).
