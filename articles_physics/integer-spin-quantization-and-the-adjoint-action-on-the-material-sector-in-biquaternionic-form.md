# __Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form__

----> <a href="../articles_physics_simplified/integer-spin-quantization-and-the-adjoint-action-on-the-material-sector-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A particle of integer spin is, in Wigner's classification, a state that transforms under the rotation group in a representation of dimension $2s+1$: one state for $s=0$, three for $s=1$, five for $s=2$. The spin-$0$ case is realized in the biquaternion framework by the centre $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$, on which the rotations act trivially; the spin-$\tfrac12$ case by the left ideal that carries the fundamental representation, treated in the companion subcategory on spin $\tfrac12$. The present article treats the integer-spin cases, and its central claim is that the **spin-one** representation is not merely compatible with the biquaternion algebra but is *the same object as* a natural operation inside it: the adjoint action of the rotation algebra on the vector part of the material sector $\mathbb{B}_{\Phi}$ is, on the nose, the three-dimensional spin-one representation. The article is filed with the spin-one articles of this block for that reason: the spin-one identification is the content, and the general integer-spin case is the corollary developed in the single section near the end.

This identification is the framework's own contribution, and it is the reason the subcategory is organized around the material sector rather than around a separate internal space. The algebra does not have to be told what a vector is, nor how the rotation group acts on one, in order to produce the spin-one triplet: the quaternion multiplication already does it, and the diagonalization of the adjoint action already produces the circular and longitudinal polarizations that the massive vector field needs.

The article is organized as follows. The rotation algebra is constructed as the algebra of inner derivations of $\mathbb{B}$, and its action on the material sector is computed. The three-dimensional invariant subspace is identified, the commutators and the Casimir are evaluated, and the weight basis that diagonalizes one generator is exhibited. The spin-one triplet is then identified with the polarization triad of the massive vector field, and the raising and lowering operators are written. A section explains why the action on the material sector is the correct one for the polarisation index, separating the orbital from the internal part of the angular momentum. A section places the construction in the general integer-spin setting, where the carrier is a symmetric traceless tensor of the material sector and the spin-one case is the rank-one instance. The quantization of integer-spin fields is then stated, with the bosonic oscillator algebra, the positivity of the massive case, the spin–statistics theorem, and the massless helicity states. The article closes with the accounting of what the algebra supplies and what is imported.

- Companion article *Angular Momentum and Spin in Biquaternionic Form*, for the angular-momentum operators, the orbital–internal split, and the rotation conventions.
- Companion article *The Photon in Biquaternionic Form*, for the massless helicity states, the circular polarization basis, and the removal of the longitudinal state.
- Companion article *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, for the Fock construction and the proof that the ladder algebra is not native to $\mathbb{B}$.
- Companion article *The Spin–Statistics Theorem in Biquaternionic Form*, for the connection between integer spin and bosonic exchange symmetry.
- Companion article *The Klein–Gordon Equation in Biquaternionic Form*, for the scalar case and the trivial action of the rotations on the centre.
- Companion article *Canonical Quantization of the Biquaternion Maxwell Field*, for the two massless polarizations and the first-class constraint structure.
- Companion article *Canonical Quantization of the Biquaternion Proca Field*, for the massive vector field whose three on-shell polarizations are the weight basis of this article.
- Companion article *Canonical Quantization of the Biquaternion Graviton Field*, for the rank-two instance of the tensor-power construction, where the trace removal is performed on the symmetric square of the material vector.

## The Rotation Algebra as Inner Derivations

### Rotations and Their Generators

The rotation group acts on the algebra by inner automorphisms. A rotation quaternion is $*$-unitary, $QQ^{*}=e_t$, so its inner automorphism — the adjoint action — is the Hermitian pair

$$
R_Q:\;\tilde{Q}\longmapsto Q\tilde{Q}Q^{*}.
$$

It is an algebra automorphism that fixes the centre, hence fixes $i$, and preserves the division of $\mathbb{B}$ into $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$: the Hermitian pair preserves the Hermiticity type, so the material sector is mapped to itself. Writing $Q=\exp(\theta\,\vec e_{\imath}/2)$ with $\theta$ the rotation angle about the $k$-th axis, the infinitesimal generator of the map is the inner derivation

$$
\delta_{\imath}\tilde{Q} = \tfrac{\theta}{2}\,[\vec e_{\imath},\tilde{Q}] = \tfrac{\theta}{2}\,\mathrm{ad}_{\vec e_k}a\tilde{Q} .
$$

The three derivations $\mathrm{ad}_{\vec e_k}a$ span the Lie algebra of the rotation group, and the Hermitian angular-momentum operator is the corresponding anti-Hermitian generator multiplied by $i$:

$$
\boxed{\;\tilde S_{\Psi,\mathrm{adj},k} = \tfrac12\,\mathrm{ad}_{i\vec e_k}a = \tfrac{i}{2}\,\mathrm{ad}_{\vec e_k}a\;}.
$$

The factor $i$ is the usual one that turns the anti-Hermitian generator $\vec e_{\imath}$ of the $*$-unitary rotation into a Hermitian observable. The three $\tilde S_{\Psi,\mathrm{adj},k}$ act on the material sector by bracketing, $\tilde{Q}\mapsto[\tilde S_{\Psi,\mathrm{adj},k},\tilde{Q}]$, and they are derivations: the Leibniz rule holds, so the action on a product is the sum of the actions on the factors.

### The Adjoint Action Preserves the Material Sector

A short computation fixes the action on the basis. Since $ie_t$ is central, $\mathrm{ad}_{i\vec e_k}a(ie_t)=0$: the imaginary scalar direction is invariant. On the vector units the multiplication rule gives

$$
\mathrm{ad}_{\vec e_z}(\vec e_x)=2\vec e_y,\qquad
\mathrm{ad}_{\vec e_z}(\vec e_y)=-2\vec e_x,\qquad
\mathrm{ad}_{\vec e_z}(\vec e_z)=0,
$$

and cyclically, so that

$$
\tilde S_{\Psi,\mathrm{adj},3}\vec e_x=i\vec e_y,\qquad \tilde S_{\Psi,\mathrm{adj},3}\vec e_y=-i\vec e_x,\qquad \tilde S_{\Psi,\mathrm{adj},3}\vec e_z=0 .
$$

The computation is elementary and was checked against the $2\times2$ complex representation $\vec e_{\imath}=-i\sigma_{\imath}$, where the multiplication rule $\vec e_i \vec e_j=\varepsilon_{\imath\jmath\ell}\vec e_{\imath}$ for $i\neq j$ (with $\vec e_{\imath}^2=-e_t$) holds with residual zero. Three consequences follow at once: the vector part $V=\mathrm{span}_{\mathbb{C}}\{\vec e_x,\vec e_y,\vec e_z\}$ is invariant under the adjoint action; the full material sector decomposes into invariant pieces,

$$
\mathbb{B}_{\Phi} = \mathrm{span}_{\mathbb{R}}\{ie_t\}\;\oplus\;V,
$$

of real dimensions $1$ and $3$ (or complex dimensions, if the vector part is complexified); and the adjoint action is real on $V$ in the sense that it maps the real span of $\vec e_x,\vec e_y,\vec e_z$ to itself, with the $i$'s appearing only through the Hermitian normalization of $\tilde S_{\Psi,\mathrm{adj},k}$.

### The Commutators and the Casimir

Because $\mathrm{ad}$ is a Lie algebra homomorphism, the commutators of the derivations are the derivations of the commutators. For the Hermitian generators this gives

$$
[\tilde S_{\Psi,\mathrm{adj},i},\tilde S_{\Psi,\mathrm{adj},j}] = i\,\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{adj},k} ,
$$

which was verified to machine precision on the three-dimensional representation: the residual of $[\tilde S_{\Psi,\mathrm{adj},i},\tilde S_{\Psi,\mathrm{adj},j}]-i\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{adj},k}$ was zero for all nine pairs. The quadratic Casimir is

$$
\tilde S_{\Psi,\mathrm{adj}}^2 = (\tilde S_{\Psi,\mathrm{adj},1})^2+(\tilde S_{\Psi,\mathrm{adj},2})^2+(\tilde S_{\Psi,\mathrm{adj},3})^2 = 2\,I_3,
$$

verified with residual zero. The value $2=s(s+1)$ at $s=1$ is the algebraic statement that the adjoint action on $V$ is the **spin-one** representation, and $2s+1=3$ is the dimension of $V$. No further input is needed: once the multiplication table of the quaternion units is fixed, the representation is fixed.

### The Explicit Matrices

In the basis $(\vec e_x,\vec e_y,\vec e_z)$ the three generators read off from the adjoint action are the standard Cartesian spin-one matrices,

$$
\tilde S_{\Psi,\mathrm{adj},1}=\begin{pmatrix}0&0&0\\0&0&-i\\0&i&0\end{pmatrix},
\qquad
\tilde S_{\Psi,\mathrm{adj},2}=\begin{pmatrix}0&0&i\\0&0&0\\-i&0&0\end{pmatrix},
\qquad
\tilde S_{\Psi,\mathrm{adj},3}=\begin{pmatrix}0&-i&0\\i&0&0\\0&0&0\end{pmatrix}.
$$

Each was obtained by applying $\tfrac12\mathrm{ad}_{i\vec e_k}a$ to the basis units and reading the coefficients of $\vec e_x,\vec e_y,\vec e_z$, and the matrices agree with the standard spin-one representation in the Cartesian basis. They are Hermitian and traceless, and the trace vanishing is the statement that the weights of the triplet sum to zero. The deeper distinction between integer and half-integer spin is visible in the weight set itself: for integer $s$ the weights are $-s,\dots,0,\dots,s$ and include $s_z=0$, so the multiplet dimension $2s+1$ is odd and the minimal polynomial of $\tilde S_{\Psi,\mathrm{adj},3}$ has odd degree; for half-integer $s$ the weights are $\pm\tfrac12,\pm\tfrac32,\dots$, no weight vanishes, and the dimension is even. The adjoint action produces only the first case, because its representation space is a subspace of the algebra and the algebra is built from integer weights.

The factor $\tfrac12$ in $\tilde S_{\Psi,\mathrm{adj},k}=\tfrac12\mathrm{ad}_{i\vec e_k}a$ is the Hermitian normalisation, not a half-angle. Since $\mathrm{ad}_{\vec e_k}a$ acts as $v\mapsto2\vec e_{\imath}\times v$, the factor $2$ cancels it and the weights of the adjoint action are integers. The half-angle belongs to the one-sided exponent of a unit rotor, not to this generator.

## The Spin-One Multiplet and Its Weight Basis

### Diagonalizing the Third Generator

The eigenvectors of $\tilde S_{\Psi,\mathrm{adj},3}$ are found by diagonalizing the $3\times3$ matrix. The result is that the complex combinations

$$
\varepsilon_+ = \frac{\vec e_x+i\vec e_y}{\sqrt2},
\qquad
\varepsilon_- = \frac{\vec e_x-i\vec e_y}{\sqrt2},
\qquad
\varepsilon_0 = \vec e_z
$$

satisfy

$$
\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_+ = +\varepsilon_+,\qquad
\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_- = -\varepsilon_-,\qquad
\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_0 = 0,
$$

and the eigenvalues $\pm1,0$ were confirmed directly. Equivalently, $\tilde S_{\Psi,\mathrm{adj},3}$ satisfies its own cubic characteristic identity

$$
\boxed{\;(\tilde S_{\Psi,\mathrm{adj},3})^3 - \tilde S_{\Psi,\mathrm{adj},3} = 0\;},
$$

verified with residual zero: for spin one the third power of a generator returns it to itself, a property of the three eigenvalues $\pm1,0$, and of no other triplet of distinct integers summing to zero. The basis $\{\varepsilon_+,\varepsilon_-,\varepsilon_0\}$ is the circular and longitudinal polarization triad: $\varepsilon_\pm$ are the two circular polarizations, and $\varepsilon_0$ is the linear polarization along the third axis. The raising and lowering operators

$$
\tilde S_{\Psi,\mathrm{adj},\pm} = \tilde S_{\Psi,\mathrm{adj},1}\pm i\tilde S_{\Psi,\mathrm{adj},2}
$$

act as

$$
\tilde S_{\Psi,\mathrm{adj},\pm}\varepsilon_\mp = \pm\sqrt{2}\,\varepsilon_0,
\qquad
\tilde S_{\Psi,\mathrm{adj},\pm}\varepsilon_0 = \mp\sqrt{2}\,\varepsilon_\pm,
\qquad
\tilde S_{\Psi,\mathrm{adj},\pm}\varepsilon_\pm = 0,
$$

the shift operations of the spin-one multiplet, with the matrix elements $\sqrt{s(s+1)-m(m\pm1)}=\sqrt2$ up to the relative signs shown. Those signs are the phases fixed by the displayed basis; flipping the phase of $\varepsilon_+$ restores the Condon–Shortley signs, so that the weight assignments and the multiplet structure are independent of the convention. The triplet is therefore not merely a list of three vectors; it is a weighted multiplet with the ladder structure that the adjoint action supplies.

### The Triplet as the Polarization Triad

The identification with the massive vector field of the Proca case is now immediate. The on-shell polarization vectors of a massive spin-one field are three vectors orthogonal to the momentum; in the rest frame they are the three spatial directions, and the adjoint action's triplet is exactly that three-dimensional space with its rotation action. The spin basis $\{\varepsilon_+,\varepsilon_-,\varepsilon_0\}$ is the basis in which the helicity about the third axis is diagonal; the transverse polarizations are $\varepsilon_\pm$ and the longitudinal one is $\varepsilon_0$, or a boost of it. The completeness relation of the massive vector field,

$$
\sum_{r=1}^{3}\varepsilon_{r\imath}\varepsilon_{r\jmath} = \delta_{\imath\jmath}+\frac{p_{\imath} p_{\jmath}}{\mu^2},
$$

is the statement that the triplet spans the spatial polarisation space, and it respects the adjoint action because both sides are rotation-invariant objects in their respective indices.

For the massless field the situation is different in a way the adjoint action makes visible. The helicity operator $\digamma_{\mathrm{hlc}} = \vec u_p\cdot\vec S$ has eigenvalues $\pm1$ on the two circular states and $0$ on the longitudinal one, and the massless theory keeps only the $\pm1$ states; the $\digamma_{\mathrm{hlc}}=0$ state is removed by the structure, as the companion article *The Photon in Biquaternionic Form* develops. The adjoint action therefore carries, in one object, both the three massive polarizations and the two massless ones: which subset is physical is decided not by the algebra but by whether the local symmetry is present, that is, by whether the mass vanishes.

### The Massless Restriction of the Adjoint Action

For a massless field the little group is the Euclidean group of the plane transverse to the momentum, and its finite-dimensional $*$-unitary representations that occur in nature are labelled by the helicity, the eigenvalue of $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$. In the adjoint action's basis this is transparent. Choosing $\vec u_p=\vec e_z$, the helicity is $\tilde S_{\Psi,\mathrm{adj},3}$, with eigenvalues $\pm1,0$: the two circular states $\varepsilon_\pm$ have $\digamma_{\mathrm{hlc}}=\pm1$ and span the transverse plane, while $\varepsilon_0$ has $\digamma_{\mathrm{hlc}}=0$ and is longitudinal. The massless field keeps the two states of $\digamma_{\mathrm{hlc}}=\pm1$, and the restriction of the adjoint action to the transverse plane is the direct sum of the two one-dimensional helicity representations,

$$
\tilde S_{\Psi,\mathrm{adj},3}\big|_{\mathrm{span}\{\varepsilon_+,\varepsilon_-\}} = \mathrm{diag}(+1,-1).
$$

This is not the two-dimensional fundamental representation of the rotation group. The helicity states of a massless vector are the $\pm1$ weights of the triplet with the zero weight removed, not a spinor representation, and the removal is performed by the structure rather than by the algebra. The distinction matters because the two representations behave differently under a rotation by $2\pi$: the integer-weight representations are single-valued, the half-integer ones are double-valued, and the adjoint action can produce only the first kind. The appendix-like question of how the double-valued representations arise is answered in the spin-$\tfrac12$ subcategory by the left ideal, not here.

### Why the Third Power Vanishes for Spin One

The identity $(\tilde S_{\Psi,\mathrm{adj},3})^3=\tilde S_{\Psi,\mathrm{adj},3}$ deserves a remark, because it is the algebraic fingerprint of the triple. For a generator of the spin-$s$ representation the eigenvalues are $-s,-s+1,\dots,s$, and the polynomial that annihilates the generator on the representation — the minimal polynomial — is $\prod_{s_z=-s}^{s}(\tilde S_{\Psi,\mathrm{adj},3}-s_z)$ of degree $2s+1$. For $s=1$ this is $\tilde S_{\Psi,\mathrm{adj},3}(\tilde S_{\Psi,\mathrm{adj},3}-1)(\tilde S_{\Psi,\mathrm{adj},3}+1)=(\tilde S_{\Psi,\mathrm{adj},3})^3-\tilde S_{\Psi,\mathrm{adj},3}$. The adjoint action on a three-dimensional space can be checked against this: the residual of $(\tilde S_{\Psi,\mathrm{adj},3})^3-\tilde S_{\Psi,\mathrm{adj},3}$ was zero. A trace-free $3\times3$ matrix with eigenvalues $\pm1,0$ and unit normalization is a spin-one generator, and the adjoint action produces one.

## The Internal and Orbital Parts of Angular Momentum

It is worth being precise about what the adjoint action is the action *on*. A field in the material sector is a map $\tilde{Ξ}:\mathbb{B}_{\Phi}\to\mathbb{B}_{\Phi}$; its value at a point is a material biquaternion, and a rotation acts on it in two ways: on the point, through the argument, and on the value, through the adjoint action. The total angular momentum is the sum of the two,

$$
\tilde S_{\Psi,\mathrm{tot},k}=\tilde L_{\imath}+\tilde S_{\Psi,k},
\qquad
\tilde L_{\imath}=(\vec r\times\vec p)_{\imath},
\qquad
\tilde S_{\Psi,\mathrm{adj},k}=\tfrac12\mathrm{ad}_{i\vec e_k}a,
$$

with $\tilde L_{\imath}$ acting on the argument and $\tilde S_{\Psi,k}$ on the value. The two commute, because they act on different slots, and the total generators satisfy the same algebra. The scalar field of the companion spin-$0$ subcategory has $\tilde S_{\Psi,k}=0$ because its values lie in the centre; the spin-$\tfrac12$ field has $\tilde S_{\Psi,k}$ equal to the left-ideal action of the companion subcategory. The integer-spin field of spin one is the first case in which the internal action is the adjoint action, $\tilde S_{\Psi,k}=\tilde S_{\Psi,\mathrm{adj},k}$, and the reason is that the field is a material **vector**, the representation of $\mathbb{B}$ that the algebra naturally acts on by bracketing.

The decomposition of the material sector, $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t\}\oplus V$, is the decomposition of the field into a spin-$0$ piece and a spin-$1$ piece under the internal action. For the Proca field this is not a decomposition into independent physical fields — the constraint structure of the massive vector theory ties the two together, and the spin-$0$ component $A_0$ is not independent — but it is the correct transformation law of the components.

## General Integer Spin

For spin $s$ the carrier is the space of symmetric traceless rank-$s$ tensors of the material vector space $V$, of complex dimension $2s+1$. In biquaternion terms this is the symmetric traceless part of the $s$-fold tensor power of the vector part, and the angular momentum operator is the sum of the adjoint actions on the factors, by the Leibniz rule,

$$
\tilde S_{\Psi,k}^{(s)} = \sum_{a=1}^{s}\underbrace{I\otimes\cdots\otimes\tfrac12\mathrm{ad}_{i\vec e_k}a\otimes\cdots\otimes I}_{s\ \text{factors}} .
$$

The trace removal is what reduces the tensor power to the irreducible spin-$s$ piece; it can be imposed by the metric pairing $\langle\cdot,\cdot\rangle=\mathrm{Sc}(\cdot\,{}^{\natural})$ between factors, which is an operation the algebra already provides. The integer-spin representations are thus all constructed from the adjoint action, the tensor product, the symmetry projector, and the trace removal, and no new algebraic input is required.

The cases nearest at hand are $s=1$, which is the adjoint action itself and is the subject of the preceding sections, and $s=2$, which is the symmetric traceless rank-two tensor and is the subject of the article of this subcategory on the graviton. The $s=2$ carrier contains, by the Clebsch–Gordan series of $1\otimes1$, a spin-$2$, a spin-$1$ and a spin-$0$ piece; the antisymmetric part is the spin-$1$ triplet, while in the symmetric part the trace subtraction removes the spin-$0$ piece, leaving the five components of the massive spin-two carrier — the massless graviton retaining two of them after the removal of the redundancy. The angular momentum of the spin-two field is the sum of two adjoint actions, and its helicity eigenvalues are $\pm2$, the statement that the graviton field's two massless polarizations differ by two units of helicity. The machinery is the same in every integer-spin case; only the tensor rank and the projection change.

### The Single-Element Carrier: An Obstruction

The spin-$s$ carrier above is built from the $s$-fold tensor power. The single-element question is different: can an element $\tilde Q\in\mathbb{B}_{\Phi}$ itself carry the spin-$s$ module, so that the tensor power is unnecessary?

**Proposition (the orbit bound).** An element of the material sector is $\tilde Q=i q_t+p$ with $q_t\in\mathbb R$ and $p\in V$; the adjoint action of the rotation algebra fixes $q_t$ and acts on $p$ by rotations, so the orbit of $\tilde Q$ under the internal action is the sphere of radius $\lvert p\rvert$ in $V$ (a point when $p=0$) and has real dimension at most $2$. The centre line $i\mathbb R e_t$ is fixed. A single-element orbit therefore cannot be a linear space of dimension $2s+1$ for $s\ge2$, since $2s+1\ge5$ and the whole material sector has dimension $4$; the spin-one carrier $V$ is spanned by the orbit of one nonzero $p$ and not equal to it, and for $s\ge2$ no element or orbit inside $\mathbb{B}_{\Phi}$ carries the irreducible module.

*Proof.* The scalar $i q_t$ is central and fixed by every inner derivation; the vector part transforms by $\mathrm{ad}_{i\vec e_k}$, which is the rotation of $V$, so the orbit is the sphere of radius $\lvert p\rvert$ and the stabiliser is one-dimensional, giving orbit dimension $2$ for $p\neq0$ and $0$ for $p=0$. The irreducible spin-$s$ module of $\mathfrak{su}(2)$ has dimension $2s+1$; for $s=1$ it is $V$, of dimension $3$, which the orbit generates linearly but does not exhaust as a set; for $s\ge2$ its dimension exceeds $\dim\mathbb B_{\Phi}=4$ and exceeds $\dim V=3$, so it cannot be a subspace of the sector or an orbit in it. The carrier must be a space of elements of a tensor power (or of an enlarged carrier) and not one element.

**Consequence.** The tensor-power construction of this article, not a single element, is the minimal carrier for $s\ge2$; the single element supplies the spin-zero line $i\mathbb R e_t$ and the spin-one vector part $V$ only. In an enlarged carrier $M_n(\mathbb B)\cong M_{2n}(\mathbb C)$ the adjoint module has room for more components, but a single adjoint element is still one vector and not an irreducible spin-$s$ module; the irreducible spin-$s$ appears as a component of a tensor power or of a chosen representation, exactly as here. The question of an element-level construction for every $s$ is left as Open Question 1 below and is not answered by the algebra at its own dimension.

The dimension count makes the projection explicit. The full tensor square of $V$ has complex dimension $9$ and decomposes as

$$
\boxed{\;1\otimes1 = 0\oplus1\oplus2,
\qquad
9 = 1+3+5\;}.
$$

The symmetric part of the square has dimension $6$ and contains the spin-$2$ and spin-$0$ pieces, $6=5+1$; the traceless symmetric part has dimension $5$ and is the spin-two carrier; the trace is the spin-zero singlet; and the antisymmetric part, of dimension $3$, is again the adjoint triplet of spin one. Each piece is obtained from the tensor square by a projection that uses only the symmetry of the indices and the bilinear form: no new algebraic structure is needed.

The additivity of the angular momentum across factors is the Leibniz rule in disguise. Because each $\tilde S_{\Psi,\mathrm{adj},k}$ is a derivation, its action on a product of material vectors is the sum of its actions on the factors,

$$
\tilde S_{\Psi,\mathrm{adj},k}(\tilde{Q}_1\tilde{Q}_2\cdots \tilde{Q}_s) = \sum_{a=1}^{s}\tilde{Q}_1\cdots (\tilde S_{\Psi,\mathrm{adj},k}\tilde{Q}_a)\cdots \tilde{Q}_s,
$$

which is exactly the statement that the total internal angular momentum of a composite is the sum of the internal angular momenta of its parts. The rule that combines the angular momenta of composite systems is therefore not imposed on the algebra from outside; it is the derivation property, and the higher integer-spin carriers inherit their transformation law from it.

## Quantization of Integer-Spin Fields

### Bosonic Modes

An integer-spin field is quantized with commutators, not anticommutators. The mode expansion carries one oscillator pair for each of the $2s+1$ polarizations at each momentum,

$$
Ξ_{\mathrm{fop}}(x) = \int\!\frac{d^3p}{h^{3}}A_{\jmath_\Phi}
\sum_{r=1}^{2s+1}\left[
\xi_r(\vec p)\,a_{\mathrm{fop},r}(\vec p)\,\exp(-i\theta_{\mathrm{pwp}})
+ \xi_{r}^{*}(\vec p)\,a_{\mathrm{fop},r}^{\dagger}(\vec p)\,\exp(+i\theta_{\mathrm{pwp}})
\right],
$$

where $A_{\jmath_\Phi}^{2}=\frac{1}{2\omega_{\vec p}}$, a length: the mode amplitude is named through its square, because a root of a frequency is a half power of the base units.

Here $\theta_{\mathrm{pwp}}:=2\pi p\cdot x=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

with polarization labels $\xi_r$ and mode operators satisfying

$$
\left[a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec\nu_\Phi)\right]
= \delta_{rs}h^{3}\delta^{(3)}(\vec p-\vec p^{\,\prime}),
\qquad
\left[a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}(\vec\nu_\Phi)\right]=0 .
$$

The Fock space is the symmetric (bosonic) algebra over the one-particle space, and the Hamiltonian is normal-ordered, $:H:=\int d^3p\,\omega_{\vec p}\sum_ra_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}$, with $2s+1$ half-quanta per mode in the vacuum energy. For a massive integer-spin field the $2s+1$ polarizations all have positive norm, as in the Proca case; for a massless one the covariant description requires the indefinite metric and the subsidiary condition, and the physical polarizations are the two helicity states $\pm s$.

The reason the bracket must be a commutator is the spin–statistics theorem, which the companion article *The Spin–Statistics Theorem in Biquaternionic Form* treats in the framework's terms. Its content here is the linkage between the adjoint action and the bosonic algebra: integer spin means that the internal angular momentum eigenvalues are integers, and the exchange of two identical particles must return the state to itself, so the mode operators commute. A hypothetical integer-spin field quantized with anticommutators would have a state of the wrong exchange symmetry, and the theorem forbids it. The algebra does not independently forbid it — the Fock companion proves that the bracket is not native to $\mathbb{B}$ — but the representation theory that the adjoint action realizes is what the theorem uses.

### Positivity, the Indefinite Form, and the Two Massless States

The massive integer-spin case is the case in which the little group is $\mathrm{SO}(3)$ and all $2s+1$ states are physical, with positive norm. The massless case is the case in which the little group contracts to $\mathrm{ISO}(2)$ and the physical states are the two of helicity $\pm s$; the remaining $2s-1$ states are removed by the local symmetry, and their removal costs the indefinite metric in a covariant description. The Proca-to-Maxwell transition of the preceding article is the $s=1$ instance: three positive-norm states become two physical states plus the two unphysical ones that the subsidiary condition removes, precisely when the mass vanishes and the local symmetry appears. The same pattern holds for every integer $s$, and the pattern is a property of the little group, not of the algebra.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The inner derivations $\mathrm{ad}_{i\vec e_k}a$ as the rotation generators, and the fact that they preserve the material sector; the invariant vector part $V$ and the scalar direction $ie_t$, giving the internal decomposition $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t\}\oplus V$; the commutation relations $[\tilde S_{\Psi,\mathrm{adj},i},\tilde S_{\Psi,\mathrm{adj},j}]=i\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{adj},k}$; the Casimir eigenvalue $\tilde S_{\Psi,\mathrm{adj}}^2=2I$, which is the algebraic statement of spin one; the weight basis $\varepsilon_\pm,\varepsilon_0$ and the ladder structure $\tilde S_{\Psi,\mathrm{adj},\pm}$; the identity $(\tilde S_{\Psi,\mathrm{adj},3})^3=\tilde S_{\Psi,\mathrm{adj},3}$; the tensor-power construction of the higher integer-spin carriers, with the trace removal supplied by the algebra's bilinear form.

**Imported, and left visible.** The Wigner classification and the little-group analysis; the bosonic oscillator algebra and the Fock construction; the normal-ordering and positivity arguments; the spin–statistics theorem, cited to the companion article; the Clebsch–Gordan series used to identify the content of the rank-two tensor; and the identification of the adjoint action's triplet with the polarizations of the massive vector field, which is a **physical interpretation** of an algebraic fact.

**Not supplied.** A derivation of why the physical fields should live in the adjoint representation rather than in some other representation of the rotation algebra, apart from the vector character of the fields; the value of the spin of any given particle; and any empirical content. The construction shows that if a spin-one field is placed in the material sector, the algebra supplies the triplet and its ladder; it does not select the material sector.

**Interpretation (module membership and the two statistics).** The two integrality classes have two homes in the algebra: the half-integer-spin carrier is the **spinor module** and the integer-spin carrier is the **adjoint action on the material sector** $\mathbb{B}_{\Phi}$, so that module membership tracks the integrality of the spin. The adjoint action is the integer-spin, tensor sector; the spinor module is a different carrier, not another reading of the same one. In $M_n(\mathbb{C})$ the same distinction separates the adjoint decomposition $1+3+\cdots+(2n-1)$ from the defining carrier $\mathbb{C}^n=\operatorname{sym}^{n-1}(\mathbb{C}^2)$, which is a spinor module only at $n=2$. The interpretation is worth stating because it is tempting to overstate it. It is **not** the spin–statistics theorem, which is imported and cited above, and it does not say that the algebra carries one fermionic mode and no bosonic one: the material sector's triplet is a **bosonic** carrier, so the finite algebra carries a bosonic mode as well as the fermionic spinor mode. What module membership supplies is the algebraic home of each integrality class, and no derivation of why the two statistics are the two values of the half-integer.

## Open Questions

1. **The internal action for higher spin.** For $s\ge2$ the internal angular momentum is the sum of adjoint actions on the tensor factors, and the trace removal uses the bilinear form. Is there an irreducible algebraic object — a rank-$s$ symmetric scalar-free element built from a single biquaternion rather than a tensor power — that carries the spin-$s$ representation, and does such an object exist for every $s$? The orbit bound of §*The Single-Element Carrier: An Obstruction* answers the question in the negative inside $\mathbb{B}_{\Phi}$ for $s\ge2$; whether an element-level carrier exists in an enlarged $M_n(\mathbb B)$ remains open.

2. **Spin and sector.** The adjoint action on $\mathbb{B}_{\Phi}$ gives the triplet and on $\mathbb{B}_{\Psi}$ gives another triplet; the two sectors are exchanged by multiplication by $i$. Does the physical spin-one field select one sector, and is the selection the same one that the Proca Lagrangian makes by placing the potential in $\mathbb{B}_{\Phi}$?

3. **The spin-one state module.** For spin $\tfrac12$ the state module is a left ideal, of which there are many; for spin one the carrier is the invariant subspace $V$, of which there is one. Is the uniqueness of the integer-spin carrier an algebraic theorem, and does it explain why integer-spin representations are the ones the algebra realizes without a choice?

4. **The ladder and the mode algebra.** The ladder operators $\tilde S_{\Psi,\mathrm{adj},\pm}$ of the spin-one multiplet are algebraic; the mode operators $a_{\mathrm{fop},r}$ are not. Is there a deformation or a completion of $\mathbb{B}$ in which the two are the same kind of object, so that the spin ladder is the mode algebra of the field?

5. **The helicity-zero state.** The longitudinal state is physical for $\mu\neq0$ and removed at $\mu=0$. Is there an algebraic characterization of the removal — a projection in $\mathbb{B}$ that annihilates the $\digamma_{\mathrm{hlc}}=0$ polarization exactly when the mass vanishes — that would make the structure an algebraic statement rather than a limit?

6. **Empirical content.** As everywhere, whether the identification of the spin-one carrier with the material sector yields any prediction distinguishing the framework from standard integer-spin field theory. It does not, in the construction given here.

## Summary

Integer-spin quantization in the biquaternion framework rests on an identification: the adjoint action of the rotation algebra on the vector part of the material sector **is** the spin-one representation. The rotation generators are the inner derivations $\tilde S_{\Psi,\mathrm{adj},k}=\tfrac12\mathrm{ad}_{i\vec e_k}a$, the vector part $V=\mathrm{span}_{\mathbb{C}}\{\vec e_x,\vec e_y,\vec e_z\}$ is invariant, and the imaginary scalar direction $ie_t$ is fixed, so that $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t\}\oplus V$ decomposes into an internal spin-$0$ and spin-$1$ piece.

The representation was computed explicitly: $[\tilde S_{\Psi,\mathrm{adj},i},\tilde S_{\Psi,\mathrm{adj},j}]=i\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{adj},k}$ with residual zero, the Casimir $\tilde S_{\Psi,\mathrm{adj}}^2=2I$ with residual zero, the weight basis $\varepsilon_\pm=(\vec e_x\pm i\vec e_y)/\sqrt2$ and $\varepsilon_0=\vec e_z$ with $\tilde S_{\Psi,\mathrm{adj},3}$ eigenvalues $\pm1,0$, and the identity $(\tilde S_{\Psi,\mathrm{adj},3})^3-\tilde S_{\Psi,\mathrm{adj},3}=0$ that characterizes the triple. The ladder operators $\tilde S_{\Psi,\mathrm{adj},\pm}=\tilde S_{\Psi,\mathrm{adj},1}\pm i\tilde S_{\Psi,\mathrm{adj},2}$ shift between the weights with matrix element $\sqrt2$. The triplet is the polarization triad of the massive vector field, and the massless theory retains the two helicity states $\pm1$ while the structure removes the $\digamma_{\mathrm{hlc}}=0$ state.

For general integer spin the carrier is the symmetric traceless rank-$s$ tensor of $V$, the angular momentum is the sum of the adjoint actions on the factors, and the trace removal is effected by the algebra's bilinear form. The rank-one case is the adjoint action itself; the rank-two case is the graviton, with helicity $\pm2$. Integer-spin fields are quantized bosonically, with $2s+1$ mode pairs and positive norm in the massive case, and with the indefinite metric and the subsidiary condition in the massless one; the linkage between integer spin and commuting mode operators is the content of the spin–statistics theorem, which the algebra respects but does not by itself prove.

What the algebra supplies is the triplet, its ladder, its Casimir, and the tensor-power construction of the higher integer-spin carriers. What it does not supply is the physical selection of the material sector as the home of the vector field, the mode algebra, or any empirical content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ | Material sector (anti-Hermitian) |
| $\mathbb{B}_{\Psi}=\mathrm{span}_{\mathbb{R}}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ | Informational sector (Hermitian) |
| $V=\mathrm{span}_{\mathbb{C}}\{\vec e_x,\vec e_y,\vec e_z\}$ | Vector part of the material sector; spin-one carrier |
| $\mathrm{ad}_{\tilde{Q}}\tilde{Q}_3=[\tilde{Q},\tilde{Q}_3]$ | Inner derivation (adjoint action) |
| $R_Q(\tilde{Q})=Q\tilde{Q}Q^{*}$ | Inner automorphism; rotation for $Q=\exp(\theta \vec e_{\imath}/2)$ |
| $\tilde S_{\Psi,\mathrm{adj},k}=\tfrac12\mathrm{ad}_{i\vec e_k}a$ | Hermitian angular-momentum (spin) generator |
| $\tilde L_{\imath}$, $\tilde S_{\Psi,k}=\tilde S_{\Psi,\mathrm{adj},k}$ | Orbital and internal parts; $\tilde S_{\Psi,\mathrm{tot},k}=\tilde L_{\imath}+\tilde S_{\Psi,k}$ |
| $[\tilde S_{\Psi,\mathrm{adj},i},\tilde S_{\Psi,\mathrm{adj},j}]=i\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{adj},k}$ | Rotation algebra (verified, residual zero) |
| $\tilde S_{\Psi,\mathrm{adj}}^2=(\tilde S_{\Psi,\mathrm{adj},1})^2+(\tilde S_{\Psi,\mathrm{adj},2})^2+(\tilde S_{\Psi,\mathrm{adj},3})^2=2I$ | Casimir; $2=s(s+1)$ at $s=1$ |
| $\varepsilon_\pm=(\vec e_x\pm i\vec e_y)/\sqrt2$, $\varepsilon_0=\vec e_z$ | Weight basis of the triplet; $\tilde S_{\Psi,\mathrm{adj},3}$ eigenvalues $\pm1,0$ |
| $\tilde S_{\Psi,\mathrm{adj},\pm}=\tilde S_{\Psi,\mathrm{adj},1}\pm i\tilde S_{\Psi,\mathrm{adj},2}$ | Ladder operators, matrix element $\sqrt2$ |
| $(\tilde S_{\Psi,\mathrm{adj},3})^3-\tilde S_{\Psi,\mathrm{adj},3}=0$ | Minimal polynomial of the spin-one generator |
| $\xi_r$, $r=1,\dots,2s+1$ | Polarization labels of a spin-$s$ field |
| $a_{\mathrm{fop},r},a_{\mathrm{fop},r}^{\dagger}$ | Bosonic mode operators, $[a_{\mathrm{fop},r},a_{\mathrm{fop},s}^{\dagger}]=\delta_{rs}h^{3}\delta^{(3)}$ |
| $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$ | Helicity; eigenvalues $\pm s$ |
| $\tilde S_{\Psi,k}^{(s)}=\sum_a I\otimes\cdots\otimes \tilde S_{\Psi,\mathrm{adj},k}\otimes\cdots\otimes I$ | Internal spin for rank-$s$ carriers |

## Further Reading

- Eugene P. Wigner, "On Unitary Representations of the Inhomogeneous Lorentz Group," *Annals of Mathematics* **40** (1939) 149–204, for the little-group classification of particles by mass and spin.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge, 1995), for the construction of integer-spin fields and the $(2s+1)$ counting.
- Wu-Ki Tung, *Group Theory in Physics* (World Scientific, 1985), for the rotation-group representations, the Casimir eigenvalues, and the ladder operators.
- Morton Hamermesh, *Group Theory and Its Application to Physical Problems* (Addison-Wesley, 1962), for the symmetric traceless tensor realization of the spin-$s$ representation and the Clebsch–Gordan series.
- Ian J. R. Aitchison and Anthony J. G. Hey, *Gauge Theories in Particle Physics, Vol. I* (CRC Press, 4th ed., 2012), for the little-group analysis of massive and massless vector fields and the counting of polarizations.
- Paul A. M. Dirac, *The Principles of Quantum Mechanics*, 4th ed. (Oxford, 1958), for the angular-momentum algebra and the spin multiplets.
