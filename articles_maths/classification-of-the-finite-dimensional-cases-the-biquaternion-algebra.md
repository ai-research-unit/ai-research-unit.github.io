# __Classification of the Finite-Dimensional Cases: The Biquaternion Algebra__

## Introduction

This is the biquaternion instance of [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html), now in the Part V Foundations group Classification of the Finite-Dimensional Cases. The sector article [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) treats the sector, the carrier and the qubit; this article verifies the ten requirements at $\mathbb B$ and proves the minimality statement. The notation is that of [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html):
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),\qquad {}^{*}=\overline{{}^{\natural}}.
$$

## The Ten Requirements

The ten requirements of the Part V article, verified at $\mathbb B$:

| requirement | in $\mathbb B$ |
|---|---|
| finite-dimensional unital complex $*$-algebra with positive involution | $\mathbb B\cong M_2(\mathbb C)$ with conjugate transpose; complex dimension $4$, real dimension $8$ |
| Hermitian decomposition | $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$, with $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ and $\mathbb B_\Phi=\mathfrak u(2)$, each of real dimension $4$ |
| positive cone, order unit | Lorentz cone $C=\{q_te_t+i\vec q':q_t\ge|\vec q'|\}$, order unit $e_t$ |
| Euclidean Jordan structure and spectral resolution | real eigenvalues $q_t\pm|\vec q'|$, orthogonal rank-one Hermitian idempotents, functional calculus |
| faithful positive trace | $\tau=2\,\mathrm{Sc}$, $\tau(e_t)=2$, $\tau(e)=1$ for every rank-one Hermitian idempotent |
| nontrivial projections | two orthogonal primitive idempotents at every unit axis, rank-one effects and POVMs |
| noncommutativity | $M_2(\mathbb C)$ noncommutative; noncommuting Hermitian elements |
| complex scalars | complex coefficients, relative phase, Bloch sphere |
| matrix amplifications and complete positivity | $M_k(\mathbb B)\cong M_{2k}(\mathbb C)$, Kraus/Choi/Stinespring channels |
| tensor closure | $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$ and $(\mathbb B^{\otimes_{\mathbb C}n})_\Psi=\mathbb B_\Psi^{\otimes_{\mathbb R}n}\cong\mathrm{Herm}_{2^n}(\mathbb C)$ |

Each row is a check on the sphere defined by $M_2(\mathbb C)$: the positive cone is the cone of positive semidefinite matrices at trace scale $2\,\mathrm{Sc}$; the spectral resolution is the spectral theorem for Hermitian $2\times2$ matrices, with eigenvalues $q_t\pm|\vec q'|$ and the rank-one idempotents $\tilde\Pi_{\mathrm{id},\pm}(\vec n)=\tfrac12(e_t\pm i\vec n\cdot\mathbf e)$; the trace is the matrix trace, $\tau(e_t)=2$ and $\tau(\tilde\Pi_{\mathrm{id}})=1$; the noncommutativity is $[\vec e_x,\vec e_y]=2\vec e_z\ne0$; the amplifications are block matrices; the tensor closure is $\mathbb C^2\otimes_{\mathbb C}\mathbb C^2\cong\mathbb C^4$ and $\mathbb B^{\otimes n}\cong M_{2^n}(\mathbb C)$. The complete definitions of the ten requirements are in the Part V article; this article does not restate them as independent axioms.

## Minimality Among Complex $\mathrm C^{*}$-Algebras

Among finite-dimensional unital complex $\mathrm C^{*}$-algebras, the simple algebras are the matrix algebras $M_n(\mathbb C)$. The quantum layer requires a noncommutative block, hence $n\ge2$. A complex $\mathrm C^{*}$-algebra carrying the complex information theory contains a block $M_n(\mathbb C)$ with $n\ge2$, so its complex dimension is at least $n^2\ge4$. The bound is attained only at $n=2$ and a single block:
$$
A=M_2(\mathbb C),\qquad \dim_{\mathbb C}A=4.
$$
Therefore $M_2(\mathbb C)$ is the smallest complex algebra carrying the theory, and since $\mathbb B\cong M_2(\mathbb C)$, the biquaternion algebra is exactly this minimal complex case. Its informational sector $\mathrm{Herm}_2(\mathbb C)$ has real dimension $4$, matching the three Bloch directions and the one trace direction.

**The commutative caveat.** Dimension and projections alone do not give the bound. The commutative algebra $\mathbb C\oplus\mathbb C$ has complex dimension $2$ and nontrivial projections $(1,0)$ and $(0,1)$, and a positive cone and trace, but it fails the noncommutativity requirement (and has no matrix block $M_n(\mathbb C)$ with $n\ge2$). It cannot carry the noncommutative quantum layer: its sector is a commutative real algebra and its pure state space is a finite set, not a Bloch sphere. The bound $4$ uses noncommutativity, or equivalently the presence of a block of size at least $2$. A direct sum of blocks with one block of size $n\ge2$ has complex dimension strictly larger than $4$; a direct sum of commutative blocks fails noncommutativity.

**Real dimension of the sector.** The real dimension of $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ is $4$: the identity plus the three Pauli directions. The trace direction is the identity; the three traceless directions form the Bloch vector space. The anti-Hermitian sector $\mathbb B_\Phi=\mathfrak u(2)$ has the same real dimension $4$, with the centre $i\mathbb Re_t$ and the three su(2) directions. The equality of the two sector dimensions is what allows the central exchange $J=L_{ie_t}$.

**The carrier-side reading of minimality.** The same bound has a reading on the carrier and its operator algebra, which is the sense of the phrase *the minimum space where a qubit theory with operators can be developed*.

1. A two-level system needs a two-dimensional carrier $S$ with $\dim_{\mathbb C}S=2$; a one-dimensional carrier has no nontrivial idempotent, no Bloch sphere and no noncommuting observables.
2. The full operator algebra acting on $S$ is $\operatorname{End}(S)\cong M_2(\mathbb C)$.
3. A finite-dimensional complex algebra acting faithfully on $S$ embeds into $\operatorname{End}(S)=M_2(\mathbb C)$, of complex dimension $4$ and real dimension $8$. In the full algebra a rank-one primitive idempotent $\Pi$ has the one-dimensional corner $\Pi M_2(\mathbb C)\Pi\cong\mathbb C$, and the two diagonal and two off-diagonal corners are the four matrix units. Among the algebras satisfying the ten requirements the minimal one is $M_2(\mathbb C)$, as proved above.
4. The Hermitian slice $\mathrm{Herm}_2(\mathbb C)$ has real dimension $4$: one trace direction and three traceless (Bloch) directions, the dimension budget of the Bloch ball and its sphere.
5. The tensor closure $M_2(\mathbb C)^{\otimes n}\cong M_{2^n}(\mathbb C)$ keeps the same type, so the minimal carrier generates the whole register theory.

Thus $\mathbb B\cong M_2(\mathbb C)$ is the minimum complex space in which a qubit theory with operator states, effects, channels and registers can be developed: the carrier is $\mathbb C^2$, the operator algebra is its full endomorphism algebra $M_2(\mathbb C)$, and the state space is the trace-one slice of $\mathrm{Herm}_2(\mathbb C)$.

## The Real-Type Comparison

Among the real-type algebras, the smallest with a nontrivial Hermitian sector is $M_2(\mathbb R)$ — the split-quaternion algebra with its positive involution (the reversal, which is the transpose in the matrix model). Its sector is $\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$. It is a legitimate real quantum theory, but weaker than the complex theory: its pure states form a real projective space (a circle for $n=2$, the boundary of the Bloch disc) instead of the complex Bloch sphere, and there is no complex phase in the same sense.

The quaternion algebra $\mathbb H=M_1(\mathbb H)$ with quaternion conjugation has the one-dimensional Hermitian sector $\mathbb H^{+}=\mathbb R$ and the anti-fixed sector $\mathbb H^{-}=\operatorname{Im}\mathbb H\cong\mathbb R^3$. It is a division ring, its only idempotents are $0$ and $1$, and its information theory is trivial: there are no nontrivial projections and the state space is a point. Both $\mathbb H$ and the split-quaternion algebra complexify to the same algebra:
$$
\mathbb H\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb B,
\qquad
\mathbb H_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb B.
$$
For the quaternion algebra the complexification gives
$$
\mathbb B_\Psi=\mathbb H^{+}\oplus i\mathbb H^{-}=\mathbb R\oplus i\operatorname{Im}\mathbb H\cong\mathrm{Herm}_2(\mathbb C):
$$
the scalar part of $\mathbb H$ becomes the trace direction, and the three imaginary quaternion directions become the three Bloch-vector directions after multiplication by the central $i$. The biquaternion algebra is therefore the minimal complex algebra containing the two-level complex structure; the quaternion algebra itself is not, because its Hermitian sector is only the scalars. The real-type instances are [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html), [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html) and [The Informational Sector of the Split Biquaternions](the-informational-sector-of-the-split-biquaternions.html).

## What Minimality Does Not Say

The minimality is algebraic, not physical. It says nothing about a physical state space beyond the finite-dimensional algebraic model, and it does not make $\mathbb B$ a new coefficient field: $\mathbb B$ is $M_2(\mathbb C)$, the full operator algebra on $\mathbb C^2$. The qubit state space is the Bloch ball inside $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$; it is not $\mathbb B$ and not $\mathbb C^2$. The word *minimal* refers to the complex dimension among complex $\mathrm C^{*}$-algebras satisfying the ten requirements, not to a claim that nature uses the smallest algebra. The real-type comparison exhibits weaker algebras; it does not assert that the complex case is physically more fundamental.

## Relation to the Block

The informational series works on $\mathbb B_\Psi$, the material series on $\mathbb B_\Phi$, and the common object article computes the forms, the trace and the cone on both sectors. The instance article [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) records the sector and the qubit reading; this article is the classification pointer that carries the minimality proof; the common object article [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html) carries the forms and the standing hypotheses. The biquaternion lead is [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html). The classification does not introduce a new series; it belongs to the Foundations group Classification of the Finite-Dimensional Cases.

## Limits

The article is algebraic. It does not define probability, a state, a channel, an entropy or a physical model; the positive cone and the trace are those of $\mathbb B$. The classification is over finite-dimensional complex $\mathrm C^{*}$-algebras with a positive involution; infinite-dimensional $\mathrm C^{*}$-algebras, real models, and nonassociative algebras are not classified here. The ten requirements are those of the Part V article, and no stronger or weaker list is substituted.

## Summary

The ten requirements of the complex information theory hold at $\mathbb B\cong M_2(\mathbb C)$. A complex $\mathrm C^{*}$-algebra carrying a noncommutative finite-dimensional information structure contains a block $M_n(\mathbb C)$ with $n\ge2$, has complex dimension at least $4$, and the bound is attained only at $M_2(\mathbb C)$. The commutative algebra $\mathbb C\oplus\mathbb C$ shows why noncommutativity is needed for the bound. The real-type comparison gives $M_2(\mathbb R)$ with $\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$ and $\mathbb H$ with Hermitian sector $\mathbb R$; both complexify to $\mathbb B$. The minimality is algebraic and says nothing about a physical state space.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B$ | $\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ |
| $\mathbb B_\Psi$ | Hermitian sector $\mathrm{Herm}_2(\mathbb C)$ |
| $\mathbb B_\Phi$ | anti-Hermitian sector $\mathfrak u(2)$ |
| $M_n(\mathbb C)$ | the simple finite-dimensional complex $\mathrm C^{*}$-algebras |
| $\mathbb H_{\mathrm{spl}}$ | the split quaternions $M_2(\mathbb R)$ |
| $C$ | positive cone of $\mathbb B_\Psi$ |

## Further Reading

- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The ten requirements and the classification.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The sector, the carrier and the qubit reading.
- [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html). The forms, the trace and the cone.
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html). The division algebra with Hermitian sector $\mathbb R$.
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The real form $M_2(\mathbb R)$.
- [The Informational Sector of the Split Biquaternions](the-informational-sector-of-the-split-biquaternions.html). The split companion.
- [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html). The block lead.
