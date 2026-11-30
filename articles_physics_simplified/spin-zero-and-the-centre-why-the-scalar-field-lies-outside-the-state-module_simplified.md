# __Spin Zero and the Centre: Why the Scalar Field Lies Outside the State Module (simplified)__

----> <a href="../articles_physics/spin-zero-and-the-centre-why-the-scalar-field-lies-outside-the-state-module.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A scalar field takes its value in the centre $\mathbb{B}_C$ (the elements fixed by conjugation under every rotation) and not in the carrier of states, and it escapes that carrier for three reasons that are one reason seen three ways: no one-dimensional module exists, the rotation-invariant subspace is the centre, and the trivial representation lives in a product of two states.

**Symbols:** $\mathbb{B}$ the algebra; $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ a state, with its label $L$ or $R$; $\tilde\Pi_{\mathrm{id}}(\vec u)$ the pure state of the informational sector with unit direction $\vec u$; $\tilde r$ a unit real quaternion; $\tilde S_{\Psi,k}$ the rotation generators; $\tilde Q=\sum_\imath Q_\imath e_\imath$ a general element; $\mathbb{B}_C$ the centre; $\Box_\Phi$ the central scalar d'Alembertian; $\nu_m=mc/h$; $\tilde U$ a Lorentz element; $\mathfrak b(\tilde\Xi,\tilde\xi)=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\xi)$ the mixed pairing.

## The Load-Bearing Ideas

### 1. A state carries spin one-half and no state is rotationally invariant

Left multiplication keeps the label, so the $L$ part is a carrier of the left action in its own right, and the rotation subgroup acts on it by $\tilde\Xi\mapsto\tilde r\tilde\Xi$ with generators $\tilde S_{\Psi,k}$ whose squares sum to $\tilde S_{\Psi,1}^2+\tilde S_{\Psi,2}^2+\tilde S_{\Psi,3}^2=\frac{3h^2}{16\pi^2}e_t$, exact by recomputation.

No nonzero state is rotation-invariant: if $\tilde r\tilde\Xi=\tilde\Xi$ for every invertible real unit quaternion, the choice $\tilde r=-e_t$ gives $-\tilde\Xi=\tilde\Xi$, hence $\tilde\Xi=0$. The pure state carries the direction the preparation supplies — a rotor of angle $1.1$ about the normalized axis $(0.3,-0.7,0.5)$ sends $\vec e_z$ to $(-0.586,-0.524,0.618)$, a unit vector — while a rotation about $\vec u$ fixes it. A scalar field is the opposite: it has no axis, and no rotation may move it.

### 2. The rotation-invariant elements are exactly the centre

Asking which $\tilde Q$ satisfy $[\vec e_\jmath,\tilde Q]=0$ for $\jmath\in\{x,y,z\}$: with $\vec e_x^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ and $\vec e_x\vec e_z=-\vec e_y$, one finds $[\vec e_x,\tilde Q]=2Q_y\vec e_z-2Q_z\vec e_y$, so the first commutator forces $Q_y=Q_z=0$, the second then forces $Q_x=Q_z=0$, and together $Q_x=Q_y=Q_z=0$. Hence the invariant set is $\mathbb{B}_C$, the centre — a result confirmed independently by solving over the eight real coordinates, where the system has rank six and nullity two, so the solution space is the real two-dimensional subspace spanned by $e_t$ and $ie_t$.

Two features matter: the centre is a field isomorphic to $\mathbb{C}$, since $(Q_te_t)(R_te_t)=(Q_tR_t)e_t$, fixed pointwise by quaternion conjugation; and it is not stable under left multiplication, since $(Q_te_t)\tilde Q=Q_t\tilde Q$ lies in the centre only if $\tilde Q$ does. The centre meets the states only at zero: if $Q_te_t$ carried a pure state, $Q_t(\tilde\Pi_{\mathrm{id}}(\vec u)-e_t)=0$, and the difference is nonzero with $e_t$ invertible, so $Q_t=0$. A second, more elementary face: a state carrying a pure state is a zero divisor, while a nonzero central element $Q_te_t$ is invertible with inverse $Q_t^{-1}e_t$.

### 3. First obstruction: no one-dimensional module

Suppose a one-dimensional subspace is carried into itself by every left multiplication; for nonzero $\tilde\Xi$ in it, $\tilde Q\tilde\Xi=\varsigma_{\mathrm{ctr}}(\tilde Q)\tilde\Xi$. Then $\varsigma_{\mathrm{ctr}}(\vec e_\imath)^2=-1$, so $\varsigma_{\mathrm{ctr}}(\vec e_\imath)=\pm i$ for each spatial direction, and from $\vec e_x\vec e_y=\vec e_z$ one needs $\varsigma_{\mathrm{ctr}}(\vec e_x)\varsigma_{\mathrm{ctr}}(\vec e_y)=\varsigma_{\mathrm{ctr}}(\vec e_z)$ — but a product of two numbers each $\pm i$ is $\pm1$ while the right side is $\pm i$. The equation has no solution, and the check was repeated over all eight sign choices. Consequence: a scalar field carries the trivial action, so if its value were a carrier of the left action that carrier would be one-dimensional and invariant, and no such subspace exists.

### 4. Second obstruction: the invariant subspace is the centre, which is a subalgebra and not a module

Under the rotation subgroup the algebra separates into spin $0$ and spin $1$; the spin-$0$ carrier is the centre, and its carrier is the adjoint action. It is a subalgebra and not a module because it is not stable under left multiplication, and because the nonzero central elements are invertible while states that carry pure states are zero divisors — the structural separation of scalar from state.

### 5. Third obstruction: the trivial representation lives in a product

The Lorentz scalars come from two pairings: the antisymmetric pairing of two states of one label is invariant, and the mixed pairing $\mathfrak b(\tilde\Xi,\tilde\xi)=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\xi)$ is invariant when the second state carries the dual transformation $\tilde\xi\mapsto(\tilde U^{*})^{\natural}\tilde\xi$, because $\tilde U^{*}$ and $(\tilde U^{*})^{\natural}$ cancel. The four-vector channel is the Hermitian product $H=\frac12(\tilde\Xi\tilde\xi^{*}+\tilde\xi\tilde\Xi^{*})\in\mathbb{B}_\Psi$, Hermitian for every pair unlike the single product $\tilde\Xi\tilde\xi^{*}$; its scalar part is $\sigma=\mathrm{Sc}\,H$, and the physical four-vector is $iH\in\mathbb{B}_\Phi$. This is the algebraic content of the standard fact that a spin-$0$ object can be built from two spin-$\frac12$ objects but is not itself one: the trivial action sits in the product, not in either factor.

### 6. The sector question, and the scalar field written down

The centre meets each sector in exactly one real direction: $e_t$ lies in $\mathbb{B}_\Psi$ and $ie_t$ in $\mathbb{B}_\Phi$, so $\Xi=\xi_{\mathrm{scl},1}e_t+\xi_{\mathrm{scl},2}ie_t$ and the sector decomposition of a scalar field is just the decomposition of a complex number into real and imaginary parts.

Three operations stay distinct: multiplication by $i$ is central and exchanges the sectors; complex conjugation acts on the coefficients and preserves each sector, reflecting the imaginary part; Hermitian conjugation is the involution whose eigenspaces define the sectors and agrees with conjugation on the centre — so there are three maps but only two distinct actions on the scalar line.

A spin-$0$ field of mass $m$ is a function into the centre, $\Xi(r_x)=\xi_{\mathrm{scl}}(r_x)e_t$ with $\xi_{\mathrm{scl}}\in\mathbb{C}$, obeying $(\Box_\Phi-4\pi^2\nu_m^2)\Xi=0$; because $\Box_\Phi$ is central and scalar it acts coefficient by coefficient, giving the ordinary complex Klein–Gordon equation $(\Box_\Phi-4\pi^2\nu_m^2)\xi_{\mathrm{scl}}=0$ with no additional content. The plane-wave solutions exhibit it: $\Xi=\xi_{\mathrm{scl},0}\exp(i(2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t^{\prime}/c))e_t$, central exponential, with mass shell $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\frac{\omega^2}{c^2}+4\pi^2\nu_x^2+4\pi^2\nu_y^2+4\pi^2\nu_z^2=-\nu_m^2$, which is the standard dispersion relation — the scalar field's entire algebraic content is the biquaternion norm of a four-vector, not the action of the algebra on a state. The only operator the scalar equation uses is the central scalar $\Box_\Phi$; the framework's first-order operators act on states and change their content, and the scalar has no such action.

### 7. The composite route, and the check

The obstructions do not say states are irrelevant to scalar physics: the invariant scalar built from two states is $\sigma=\mathrm{Sc}\,H=\mathrm{Re}\,\mathrm{Sc}(\tilde\Xi\tilde\xi^{*})$, real, and under $\tilde\Xi\mapsto\tilde U\tilde\Xi$ it maps as $H\mapsto\tilde UH\tilde U^{*}$, the four-vector action, with the physical four-vector $iH$. The scalar part is invariant under the rotation subgroup, where $\tilde U^{*}=\tilde U^{-1}$, but not under boosts. Check: with $\tilde\Xi=\tilde\Pi_{\mathrm{id}}(\vec e_z)$ and $\tilde\xi=\tilde\Pi_{\mathrm{id}}(\vec e_z)+0.3\vec e_x$, a rotation of angle $1.1$ about the normalized axis $(0.3,-0.7,0.5)$ leaves $\sigma$ unchanged with residual $0$, while a boost of rapidity $1.3$ along $\vec e_x$ multiplies $\sigma$ by $\cosh1.3=1.9709$. A state is an element and carries spin $\frac12$ whether or not it solves any equation; a field built from two states can be a scalar, and that is why the scalar field lies outside the state module.

## Five-Sentence Summary

1. A state is an element carrying spin one-half under left multiplication, and no nonzero state is invariant under every rotation.
2. The elements invariant under the rotation subgroup are exactly the centre, computed as the centralizer with rank six and nullity two, a subalgebra that is not a module and meets the states only at zero.
3. No one-dimensional invariant subspace exists, so a scalar value cannot be a carrier; the trivial action of the rotations lives in a product of two states, not in either factor.
4. The centre meets each sector in one real direction, so a scalar's sector decomposition is just a complex number's real and imaginary parts, and its whole algebraic content is the norm of a four-vector.
5. The composite route builds a real scalar from two states, invariant under rotations but not boosts, which is why spin zero lies outside the state module.

## One-Sentence Version

A scalar field takes its value in the centre rather than in the carrier of states, because no one-dimensional invariant subspace exists and the trivial rotation action lives only in a product of two spin-half states.

## What This Simplification Omits

- The open questions, the legacy Pauli gamma formulation and its two displays, the detailed argument locating the scalar between the two sectors, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the spin-half generator sum at $3h^2/16\pi^2$; the $-e_t$ invariance argument; the $1.1$-angle rotor check with all three components; the full commutator computation; the rank-six/nullity-two confirmation with the two-dimensional span; the field-isomorphism and left-multiplication instability; the centre-meets-states-at-zero argument; the zero-divisor versus invertible contrast; the no-one-dimensional-module sign contradiction with all eight sign choices; the spin-0/spin-1 separation and the subalgebra-not-module statement; both invariant pairings with the dual transformation; the Hermitian product with its scalar part and four-vector; the product-not-factor reading; the sector directions and the complex-number reading; the three operations and the two distinct actions; the field definition, both Klein–Gordon forms and the no-additional-content verdict; the plane-wave solution, the mass-shell norm and the dispersion relation; the first-order-operator contrast; the composite scalar with its transformation and rotation-versus-boost behaviour; the residual-$0$ and $\cosh1.3=1.9709$ check; and the outside-the-module conclusion.
