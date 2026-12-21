# __Peirce Decompositions of the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/the-peirce-decomposition-of-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two equations govern the section — $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ (an idempotent, a question already answered) and $\tilde Q_{\mathrm{nil}}^{2}=0$ (a nilpotent, a mode with no rest frame) — and everything else follows: every idempotent is one root of $+1$ halved, an idempotent generates a minimal left ideal that is one value, the algebra is the direct sum of the two ideals, and the Hermitian idempotents alone are the pure states, which sit exactly on the $N$-cone where the norm vanishes.

## The Load-Bearing Ideas

### 1. The two equations, and the three families of idempotents

An idempotent satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$; the trivial ones are $0$ and $e_t$ (the unit). Two are orthogonal when both products vanish, a family is complete when in addition its members sum to $e_t$, and one is primitive when it is not a sum of two nonzero orthogonal idempotents.

Every root of $+1$ carries a complete orthogonal pair, and the root is their difference:

$$
\tilde\Pi_{\mathrm{id},++}(\tilde Z)=\tfrac12\bigl(e_t+\tilde Z\bigr),\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad \tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=\tilde Z,\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0 .
,\qquad 
\tilde\Pi_{\mathrm{id},--}(\tilde Z)=\tfrac12\bigl(e_t-\tilde Z\bigr),\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad \tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=\tilde Z,\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0 .
$$

The halving map is a bijection between the roots of $+1$ and the idempotents: every idempotent is the image of exactly one root, so the two vocabularies are one vocabulary.

| Family | Form | Hermitian | Parameters |
|---|---|---|---|
| the trivial pair | $0$, $e_t$ | yes | none |
| the Hermitian non-trivial ones | $\tfrac12(e_t\pm i\vec u)$, $\vec u$ a real unit vector | yes | $S^{2}$ |
| the non-Hermitian ones | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ | no | four real |

At $\vec u=\vec e_z$ the pair is the diagonal matrix units, orthogonal, complete and primitive.

A nilpotent is an element of vanishing square, necessarily pure and isotropic:

$$
\tilde Q_{\mathrm{nil}}^{2}=0\iff Q_t=0\ \text{and}\ (\vec Q,\vec Q)=0,
$$

with $Q_t$ the scalar coefficient and $\vec Q$ the vector part. The index is two and there is no other — a vanishing cube already forces a vanishing square — and the nilpotents form a real four-dimensional cone in the vector subspace. In real coordinates $\tilde Q_{\mathrm{nil}}=r(\vec u_p+i\vec u_{p'})$ with $r>0$ and $\vec u_p,\vec u_{p'}$ orthogonal real unit vectors: the two real parts of a nilpotent are orthogonal and of equal length, which is the whole content of the complex isotropy condition.

### 2. The minimal left ideals and the chirality operator

An idempotent generates a left ideal,

$$
S_{+}(\vec u)=\mathbb{B}\,\tilde\Pi_{\mathrm{id},++}(\vec u),\qquad S_{+}=\operatorname{span}_{\mathbb{C}}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\},\qquad S_{-}=\operatorname{span}_{\mathbb{C}}\{\tilde\Pi_{\mathrm{id},--},\vec\Pi_{\mathrm{nil},+-}\},
,\qquad 
S_{-}(\vec u)=\mathbb{B}\,\tilde\Pi_{\mathrm{id},--}(\vec u),\qquad S_{+}=\operatorname{span}_{\mathbb{C}}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\},\qquad S_{-}=\operatorname{span}_{\mathbb{C}}\{\tilde\Pi_{\mathrm{id},--},\vec\Pi_{\mathrm{nil},+-}\},
$$

each of four real dimensions, two complex, and minimal: no left subideal other than $0$ and itself, and every nonzero element generates it. The algebra is the direct sum

$$
\mathbb{B}=S_{+}\oplus S_{-},\qquad 4+4=8\ \text{real},\qquad 2+2=4\ \text{complex},
$$

and the two ideals are isomorphic as left modules and distinct as subspaces; right multiplication by the companion nilpotent carries one to the other. The lattice of left ideals is the lattice of subspaces of $\mathbb{C}^{2}$ — $0$, a projective line of minimal ideals, $\mathbb{B}$ — and since the algebra is simple its only two-sided ideals are $0$ and $\mathbb{B}$.

The algebra is simple, so there is no two-sided carrier: $\mathbb{B}$ itself is reducible, hence every irreducible left module is a minimal left ideal, and the algebra is the sum of its minimal left ideals and never one of them. The axis is a parameter, not a datum: the unit real quaternions act transitively on the axes, so all minimal left ideals have one type, and a result that changes when the axis changes is a result about the frame.

### 3. The idempotent cut and its degenerate corner algebra

A complete orthogonal pair cuts the algebra into four corners, each a complex line:

$$
\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t},\qquad \mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--},\qquad \mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}.
$$

The right index of the first factor must equal the left index of the second — a row index must meet a column index — and the four lines are graded by parity with $A_0=\mathbb{B}_{++}\oplus\mathbb{B}_{--}$, $A_1=\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}$: $A_0A_0\subseteq A_0$, $A_0A_1\subseteq A_1$, $A_1A_0\subseteq A_1$, $A_1A_1\subseteq A_0$, where $A_0$ is the commutative algebra $\mathbb{C}\times\mathbb{C}$ with unit $e_t$. The decomposition gives the lines and nothing else — no element of a mixed line, no basis, no representative, no spinor.

The corner functional is the diagonal coefficient: $\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},++}=\varsigma_{\mathrm{prc}}(\tilde Q)\tilde\Pi_{\mathrm{id},++}$ with $\varsigma_{\mathrm{prc}}(\tilde Q)=Q_t-iQ_z$. It is complex-linear and not multiplicative:

$$
\varsigma_{\mathrm{prc}}(\vec e_x\vec e_y)=\varsigma_{\mathrm{prc}}(\vec e_z)=-i,\qquad \varsigma_{\mathrm{prc}}(\vec e_x)\,\varsigma_{\mathrm{prc}}(\vec e_y)=0 .
$$

The failure is forced: a multiplicative functional onto $\mathbb{C}$ would have a nontrivial two-sided ideal as its kernel, and the algebra is simple. Inside a corner the product collapses to a scalar, $a\tilde Q_{\mathrm{id}}\cdot b\tilde Q_{\mathrm{id}}=\varsigma_{\mathrm{prc}}(b)\,a\tilde Q_{\mathrm{id}}$, so a chirality is not a subalgebra and has no invertible element of its own — the algebra's unit lies in neither ideal, and no multiplicative charge can live on a chirality.

The basis, and its redundancy. One point in each mixed line completes the cut:

$$
\mathcal{B}(\vec u)=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}),\qquad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec a+\vec b),\qquad \vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec a-\vec b),
$$

with $\vec a,\vec b$ unit real vectors completing $\vec u$ to a right-handed orthonormal triple; the nilpotents square to zero and their two products return the idempotents. Bases of one family form a torsor under a one-parameter complex representative,

$$
\vec Q_{\mathrm{nil}}'{}_{+}=t^{-1}\vec\Pi_{\mathrm{nil},+-},\qquad \vec Q_{\mathrm{nil}}'{}_{-}=t\,\vec\Pi_{\mathrm{nil},-+},\qquad t\in\mathbb{C}^{\times},
$$

two real parameters, no basis distinguished: the modulus rescales the two nilpotent directions reciprocally, the argument rotates them, and the product normalisation fixes the product of the scalings while leaving their ratio free — that ratio freedom is the ray freedom of a state vector. The whole idempotent basis has vanishing norm, all four elements being rank one in the matrix model where the norm is the determinant, so the basis of a measurement is a basis of the null cone.

### 4. Purity is being on the cone

A pure state has vanishing norm and is a zero divisor — one fact in three vocabularies. For $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$ with $\vec u$ a real unit vector the vector part is $\tfrac12i\vec u$, so

$$
B^{2}=\bigl(\tfrac12i\vec u,\tfrac12i\vec u\bigr)=\tfrac14i^{2}(\vec u,\vec u)=-\tfrac14,\qquad N(\tilde Q_{\mathrm{id}})=\tfrac14-\tfrac14=0 .
$$

So pure states sit exactly on the $N$-cone and mixed states in the interior where $N>0$; a pure state, a zero-entropy state, a zero-divisor state and a perfectly resolvable state are four names for one element, and the von Neumann entropy is a monotone function of $\operatorname{Sc}(\tilde Q_{\mathrm{id}}^{2}-\tilde Q_{\mathrm{id}})$, vanishing exactly on the idempotents, while the Fisher information with respect to the Bloch radius diverges there.

Being on the cone is necessary for purity and not sufficient: nilpotents and non-Hermitian idempotents are on it too. Purity is the conjunction of three conditions — idempotent, Hermitian, rank one. Correspondingly, only the Hermitian non-trivial idempotents are states (the Bloch sphere, normalised by $2\operatorname{Sc}\tilde Q_{\mathrm{id}}=1$ and lying on the boundary of the positive cone); the non-Hermitian ones are not states, lie in no remarkable subspace, and serve only as the bookkeeping object that makes the zero-divisor set two families instead of one, since every non-pure zero divisor is a complex multiple of one of them.

### 5. Two-outcome observables

A Hermitian root of $+1$ is an observable with two eigenvalues, $+1$ and $-1$, and its halving map gives the two outcome states:

$$
\tilde Z\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}\tilde Z=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde Z\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde Z=-\tilde\Pi_{\mathrm{id},--},\qquad
\tilde Z=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}.
$$

The observable, its two eigenvalues and its two outcomes are one object, and the bijection means a measurement and its possible results determine one another. The family of non-trivial Hermitian roots is one observable for each point of $S^{2}$: the eigenvalues never change, only the eigenbasis does, and the antipodal point is the same pair of projectors with the outcomes exchanged. Not every observable is a root of $+1$: a general Hermitian element $h_te_t+i\vec h$ has eigenvalues $h_t\pm\lvert\vec h\rvert$ and is a root only when $h_t^{2}+\lvert\vec h\rvert^{2}=1$ and $h_t\vec h=0$.

### 6. The special decomposition: two intrinsic numbers, everything else presentation

Every element factorises relative to any root,

$$
\tilde Q=\tilde U\bigl(r e_t+s\tilde Z\bigr)\tilde V^{*},\qquad \tilde U,\tilde V\in\mathrm{U}(\mathbb{B}),\qquad r\ge s\ge0,
$$

the middle factor being diagonal in the idempotent basis of the root with coefficients $r+s$ and $r-s$, which are the two singular values of $\tilde Q$. The numbers are intrinsic and the presentation is a choice: the root, the basis and its representative do not enter them. For $r>s>0$ the two unitaries are unique only up to a simultaneous right multiplication by $e^{i\theta_+}\tilde\Pi_{\mathrm{id},++}+e^{i\theta_-}\tilde\Pi_{\mathrm{id},--}$; for $r=s>0$ the freedom is larger, so an argument that reads a frame off an element with $r=s$ is reading a convention.

The nilpotent cone is not the light cone. A material element $\tilde R_\Phi=ir'_te_t+\vec r$ has $N=-r_t^{\prime\,2}+\lvert\vec r\rvert^{2}$, so null momenta are zero divisors; a nilpotent needs $Q_t=0$, that is $r'_t=0$, and then nullness forces $\vec r=0$ — the only nilpotent of the material sector is zero. Every nonzero null momentum lies in the zero-divisor set and outside the nilpotent cone; the nilpotent cone is four real dimensions inside the vector subspace, the material light cone three real dimensions inside a different slice, and they meet only on the pure material elements with vanishing scalar part.

## What the Article Does Not Claim

- The entry reads the cut and not the spectrum: the spectral projectors of a general element, the eigenvalue pair and the semisimple–nilpotent split belong to the entry on the spectrum.
- It does not read what the ideals carry: a module structure, a field, a representation of the Lorentz group on the carrier is each a further datum.
- Two readings are labelled and not proved: the identification of Hermitian idempotents with states and of Hermitian roots with two-outcome observables uses the star and the Born pairing, which is a convention of the corpus; the non-Hermitian idempotents are given no physical name at all, deliberately.
- The nilpotent is given no dynamics: the mode reading says what a square-zero element cannot be, not what steps; the differential, cohomology and supercharge are a further structure.
- The lightlike property is the vanishing of the quaternionic norm $N$, not of the Hermitian form, which is positive definite on the informational sector.

## Five-Sentence Summary

1. An idempotent is a root of $+1$ halved and the halving map is a bijection, with three families — the trivial pair, the Hermitian ones over $S^{2}$, and a four-real-parameter non-Hermitian family — while a nilpotent is pure and isotropic of index two and forms a real four-dimensional cone.
2. An idempotent generates a minimal left ideal of complex dimension two, the algebra is the direct sum of the two ideals at an axis, and being simple it has no two-sided carrier, so every carrier is a plane whose first closure is a minimal left ideal, and the axis is a parameter.
3. The four corners are four complex lines obeying $\mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}$ with a parity grading, and the corner functional $Q_t-iQ_z$ is linear but not multiplicative because the algebra is simple.
4. The Hermitian idempotents are the pure states, sitting exactly on the $N$-cone, and the Hermitian roots of $+1$ are the two-outcome observables — though not every observable is a root.
5. Every element factorises as $\tilde U(re_t+s\tilde Z)\tilde V^{*}$ with $r\ge s\ge0$ its singular values, independent of the root, and the nilpotent cone is not the light cone: the only nilpotent of the material sector is zero.

## One-Sentence Version

The cut of the algebra by an idempotent gives its carriers, its observables and its states at once, and the two numbers of its special decomposition are the only intrinsic data the element has.

## What This Simplification Omits

- The readings I.3.f to I.3.l as separate sections (the axis as parameter, the four corners as populations and coherences, the corner degeneracy, the basis redundancy, the nilpotent as a mode, the lightlike basis and the Schmidt form), of which the load-bearing statements are folded above; the Peirce coordinates at the axis and the special-decomposition uniqueness cases in full; the Summary of Notation and Further Reading.

Kept: both defining equations with the nilpotent criterion and its real-coordinate form; the halving bijection and the three-family table; the two ideals with dimensions, isomorphism-versus-distinctness and the simplicity argument; the Peirce corners with the corner rule and parity grading; the functional with its numerical failure; the corner product collapse and the absence of an invertible; the basis, the torsor freedom and the all-null property; the purity computation with $B^{2}=-\tfrac14$ and $N=0$, the three-condition conjunction and the cone caution; the two-outcome observable with its root conditions; the special decomposition with $r\ge s\ge0$ and its degeneracy warning; and the nilpotent-cone-versus-light-cone distinction with the dimension counts.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
