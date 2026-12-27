# __The Grading, Fermion Parity and the Two Sectors in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra is the even part of the ambient algebra of Minkowski space, $\mathbb{B}\cong\mathrm{Cl}_{+,1,3}$, and that identification is the whole source of the geometric content of the series. It has a second consequence that is used throughout the physics articles but stated nowhere in one place: the ambient algebra is **$\mathbb{Z}/2$-graded**, and the grading is the fermion parity of the theory. The even slot is the bosonic sector, and it is the biquaternion algebra; the odd slot is the fermionic sector, and it is the slot that carries the Dirac generators and the anticommuting mode operators.

This article states the grading once, in the Hermitian form that the rest of the corpus uses. The operator is the **Hermitian pair**

$$
\mathrm{Sd}_x(y)=x\,y\,x^{*},
$$

with the Hermitian adjoint on the right and no second factor. The parity enters as the **sign character** $\varepsilon_x=(-1)^{\lvert x\rvert}$ of a homogeneous element, a scalar, and not as a factor of the operator. Two consequences follow at once and are used below. Every element of $\mathbb{B}$ is even, so $\varepsilon_x=+1$ on the algebra and every computation of the series is a computation with the unsigned two-sided operator. The signed operators of the maths corpus are maps on the full $\mathrm{Cl}_{1,3}$; on the even slot they reduce to $\mathrm{Sd}_x$, which is why the physics never needs them.

The generators act on the algebra on both sides, and each carries one factor $i$:

$$
Q\mapsto i e_t\,Q\,\vec e_x,\qquad Q\mapsto i\vec e_x\,Q\,\vec e_y,\qquad Q\mapsto i\vec e_y\,Q\,\vec e_y,\qquad Q\mapsto i\vec e_z\,Q\,\vec e_y,
$$

in the order $t,x,y,z$, with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$ for the three spatial indices.

Two of the five actions — the four generators and the chirality — are single multipliers, because $e_t$ is the unit of the algebra: the timelike generator is $Q\mapsto iQ\vec e_x$ and the chirality is $Q\mapsto-iQ\vec e_z$, while the three spatial generators act on both sides. **Each generator carries one factor $i$, so a product of two carries $i^2=-1$ and a product of four carries $i^4=+1$**; the collapses below use this.

Three facts organise the article. The first is that the dagger is **even**: it preserves the parity, so the grading is a symmetry of the Hermitian structure, and the two sectors $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ of the corpus are its fixed and anti-fixed loci. The second is that the parity is a **scalar sign**, $\alpha(x)=\varepsilon_x x$, and that it is invisible on the algebra, because every element of $\mathbb{B}$ is even. The third is that the twist is a conjugation, by the volume element, $\alpha(x)=\Omega x\Omega^{-1}$; it sits on the element and never on the operator, so the two-sided operator is the only operator the physics uses.

The ambient graded algebra, the two slots, the dictionary that sends $\vec e_x$ to the action $Q\mapsto\vec e_xQ$ and $i$ to $-\Omega$, and the chirality, which is the action $Q\mapsto-iQ\vec e_z$ and equals $i\Omega$, are *Biquaternion Versors and the Orthogonal Group*, which also carries the Hermitian dagger, the sectors $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, the reflection and the determinants of the versors. The two sectors themselves, and their physical reading, are developed in *The Anti-Hermitian Subspace $\mathbb{B}_{\Phi}$ as the Material Sector* and *The Hermitian Subspace $\mathbb{B}_{\Psi}$ as the Informational Sector*, built on *Introduction to the Biquaternion Universe*. The fermionic mode and $(-1)^F=i\vec u_{\mathrm r}$ are *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*; the parity of the state space, $\Gamma(-I)=(-1)^{N_{\mathrm{fop}}}$, is *The Fermionic Fock Space in Biquaternionic Form*. The graded bracket built on this parity is *The Superalgebra Reading and the Odd Extension in Biquaternionic Form*. The abstract algebra of the signed forms is the maths pair *The Grading of a Hermitian Algebra with Signed Hermitian Adjoint* and *Two-Sided Operators on a Hermitian Algebra with Signed Hermitian Adjoint*, cited for the ambient theory and not used as operators here.

## The Grading of the Ambient Algebra

**Given.** The ambient algebra is graded by parity, $\mathrm{Cl}_{1,3}=\mathrm{Cl}_{0}\oplus\mathrm{Cl}^1$, with $\mathrm{Cl}_{i}\mathrm{Cl}^j\subseteq\mathrm{Cl}^{i+j}$. The even part is $\mathbb{B}$, and the odd part is the slot containing the generators; the dictionary sends the algebra to the even slot, so every element of the algebra in which the series computes is even.

The multiplication table, read physically, is the parity table,

$$
\text{even}\cdot\text{even}=\text{even},\quad
\text{even}\cdot\text{odd}=\text{odd},\quad
\text{odd}\cdot\text{even}=\text{odd},\quad
\text{odd}\cdot\text{odd}=\text{even},
$$

that is, the parity of a product is the sum of the parities. The generator of the coordinate $x_{\imath}$ is odd. A product of two generators is even: the composite multiplies on the left by $e_{\imath} e_\rho$ and on the right by the product of the two right-hand units, with the one factor $i^2=-1$ in front, so it is the action of a bivector; the volume element, the product of the four, is even as well; and the square of one generator is $\pm e_t$, a scalar, hence even. The **physical interpretation** is the whole of the grading in one sentence: a product of an odd number of fermionic objects is fermionic; a product of an even number is bosonic.

**Remark.** The identification $\mathbb{B}\cong\mathrm{Cl}_{+,1,3}$ is therefore not merely "$\mathbb{B}$ is a subalgebra"; it says *which* slot of the ambient graded algebra the biquaternion algebra is. The whole physics series computes in the bosonic sector, and this is why the parity sign of the section after next is invisible in it.

## The Dagger Is Even

The Hermitian dagger is the star of the algebra, and the first thing the grading says about it is that it is a symmetry of the grading.

**Proposition (the dagger preserves the parity).** The dagger is $\mathbb{C}$-antilinear, involutive and an anti-automorphism — it is the star of *Algebra and Element Conventions* — and it preserves the degree modulo two, $(\mathrm{Cl}^k)^{*}\subseteq\mathrm{Cl}^k$, so $\lvert x^{*}\rvert=\lvert x\rvert$ on homogeneous elements.

*Proof.* The dagger is the coefficient conjugation of the quaternion conjugation, and neither changes a count: the coefficient conjugation acts on the coefficients and not on the degree, and the quaternion conjugation reverses the order of the factors, so a product of $k$ generators is sent to a product of $k$ generators. For the odd slot this is the same statement read on the envelope, in *The Reflection Read in the Hermitian Pairing* below.

**The two sectors of the corpus, in the language of the dagger.** The fixed and anti-fixed loci of the dagger are the two remarkable subspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ of *Algebra and Element Conventions*, the informational and the material sector, and the algebra is their direct sum, $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$. This is the eigen-decomposition of the dagger, and it is **not** an algebra grading: the product of two Hermitian elements need not be Hermitian, and $(i\vec e_x)(i\vec e_y)=-\vec e_z$ is anti-Hermitian. The sector splitting is the Hermitian structure of the algebra read at its two eigenvalues, and the next section is precisely the warning that it must not be conflated with the parity.

**Proposition (the dagger and the inverse, a derived form).** For every invertible $x\in\mathbb{B}$,

$$
\boxed{\;x^{*}=\sigma(\langle x\rangle_{\natural})\,\sigma(x)^{-1}\;}.
$$

*Proof.* The norm identity $\bar x=\langle x\rangle_{\natural}\,x^{-1}$ of *Norm and Pairing Conventions*, with $\bar x$ the quaternion conjugation, gives $x^{*}=\sigma(\bar x)=\sigma(\langle x\rangle_{\natural})\,\sigma(x)^{-1}$, the coefficient conjugation being an automorphism.

**Corollary (where the dagger is the inverse).** The dagger equals the inverse exactly when $\sigma(x)=\sigma(\langle x\rangle_{\natural})\,x$. In particular, on the real-quaternion slice of norm one — real coefficients with $\langle x\rangle_{\natural}=1$, the unit quaternions $\mathrm{SU}(2)$ — the two maps coincide, which is the agreement of the dagger with the reversion on the real-quaternion slice recorded by *Biquaternion Versors and the Orthogonal Group*. Away from that condition the two differ by the scalar factor and the coefficient conjugation displayed in the boxed formula; a reader who replaces a dagger by an inverse is assuming the condition whether he says so or not.

**Remark (the norm factor of the two-sided operator).** The Hermitian pair multiplies the quaternionic norm by the modulus squared of the parameter,

$$
\boxed{\;\langle x\,y\,x^{*}\rangle_{\natural}=\lvert \langle x\rangle_{\natural}\rvert^{2}\,\langle y\rangle_{\natural}\;}
$$

so the operator scales the quaternionic norm by the factor $\lvert \langle x\rangle_{\natural}\rvert^{2}$, and it preserves the norm exactly on the norm-one slice $\lvert\langle x\rangle_{\natural}\rvert=1$. The inner conjugation $x\,y\,x^{-1}$ preserves the norm exactly, with ratio $1$. The two maps differ by a multiplication on the right, $\mathrm{Sd}_x(y)=x\,y\,x^{-1}\,(xx^{*})$, the inner conjugation followed by the multiplication on the right by $xx^{*}$, which is Hermitian of norm $\lvert\langle x\rangle_{\natural}\rvert^{2}$; on the norm-one slice both preserve the norm, and as maps they coincide exactly when $x x^{*}=e_t$, that is on the $*$-unitary slice $\mathcal{U}=\{x:x^{*}x=e_t\}$ defined below.

## The Parity Sign Is the Conjugation by the Pseudoscalar

The sign $\varepsilon_x=(-1)^{\lvert x\rvert}$ is usually introduced as the abstract grade involution, equal to $+1$ on the even slot and $-1$ on the odd slot. In the ambient algebra it is an ordinary conjugation.

**Theorem (the grade involution is a conjugation).** The volume element $\Omega$ of $\mathrm{Cl}_{1,3}$ is the product of the four generators, and its action on the algebra is right multiplication by $-\vec e_z$:

$$
Q\mapsto-Q\,\vec e_z .
$$

Then $\Omega^2=-1$, $\Omega$ commutes with the even slot and anticommutes with every generator, and for every homogeneous $x$

$$
\Omega\,x\,\Omega^{-1}=(-1)^{\lvert x\rvert}\,x=\alpha(x).
$$

Under the dictionary $i\mapsto-\Omega$, the same statement reads: the grade involution is the conjugation by $-\Omega$, the image of the central scalar imaginary.

**Proof.** The four factors of $\Omega$ carry $i^4=+1$. On the left, $e_t\vec e_x\vec e_y\vec e_z=-e_t$, because $\vec e_x\vec e_y=\vec e_z$ and $\vec e_z^2=-e_t$. On the right, the right multipliers compose in the reverse order, $\vec e_y\vec e_y\vec e_y\vec e_x=\vec e_y^3\vec e_x=\vec e_z$, because $\vec e_y^3=-\vec e_y$ and $-\vec e_y\vec e_x=\vec e_z$. Hence the product carries $Q$ to $-Q\vec e_z$, and its square carries $Q$ to $Q\vec e_z\vec e_z=-Q$. Moving one generator past the four factors of $\Omega$ costs the sign $(-1)^3=-1$: it anticommutes with the three factors other than its own square and commutes with that square. Hence $\Omega$ anticommutes with every generator, and $\Omega^{-1}=-\Omega$ because $\Omega^2=-1$. A monomial of $k$ generators therefore satisfies $\Omega x=(-1)^{k}x\Omega$. Every element of $\mathbb{B}$ is a sum of monomials of even $k$, so $\Omega$ commutes with it, and the conjugation is the identity on the even slot.

**Remark (the sign is a scalar, not a factor of the operator).** The grade involution acts on the element, $\alpha(x)=\varepsilon_x x$, and $\varepsilon_x=\pm1$. It therefore never multiplies a two-sided operator: multiplying the parameter by $\varepsilon_x$ multiplies the two-sided operator with the same scalar, and on the algebra $\varepsilon_x=+1$ identically. The parity is a property of the parameter, which the operator may report as a sign, and not a second operator.

## The Parity Sign and the Composition

**Proposition (the parity sign).** For homogeneous $x$ the grade involution is the scalar sign character,

$$
\alpha(x)=\varepsilon_x\,x,\qquad \varepsilon_x=(-1)^{\lvert x\rvert}.
$$

**Corollary (the sign is invisible on the algebra).** Every element of $\mathbb{B}$ is even, so $\varepsilon_x=+1$ on it and

$$
\mathrm{Sd}_x(y)=x\,y\,x^{*}\qquad\text{for every }x\in\mathbb{B}.
$$

There is no signed Hermitian pair on the bosonic sector: the sign multiplies the parameter and not the operator.

**Proposition (the composition).** For all $x,z$,

$$
\boxed{\;\mathrm{Sd}_x\circ\mathrm{Sd}_z=\mathrm{Sd}_{xz}\;}
$$

with no correction factor.

*Proof.* $\mathrm{Sd}_{xz}(y)=x z\,y\,z^{*}x^{*}=\mathrm{Sd}_x(\mathrm{Sd}_z(y))$, the dagger being an anti-automorphism.

**Corollary (two odd steps give an even one).** If $x$ and $z$ are both odd then $xz$ is even and the composite is the two-sided operator with a bosonic parameter. The parity of the parameter is the sum of the parities; the operator itself carries no parity, and the composition needs no sign because the sign was never in the operator.

**Remark (what the corpus can and cannot see).** The parity table has a row and a column outside the algebra: to speak of an odd parameter one needs an odd element, and the algebra has none. Every computation of the series is therefore a computation with the unsigned two-sided operator, and no observable of the framework distinguishes it from the signed variant, which is the same map up to the scalar $\varepsilon_x$. The parity remains physical on the odd sector, where the fermions are, and the sections below read it there: in the parity of the parameter and in the parity word of an isometry.

## The Odd Slot Is a Coset, Not a Second Algebra

**Proposition (the odd slot is not closed).** The odd slot satisfies $\mathrm{Cl}^1\mathrm{Cl}^1\subseteq\mathbb{B}$, so it is not a subalgebra; it is a single coset of the even slot for the multiplication. Fix an odd unit $u$, a generator; then every odd element is $u s$ with $s$ even, and the odd slot is the copy $u\mathbb{B}$ of the algebra inside the ambient one.

*Proof.* Odd $\times$ odd is even by the parity table; for the second statement, an odd $y$ is $y=u(u^{-1}y)$ and $u^{-1}y$ is even.

**Remark (the Hermitian form on the odd slot).** The odd slot is a module over the algebra and it carries the Hermitian form induced by the module structure, which is scalar-valued: writing $\langle s,t\rangle=\mathrm{Sc}(s^{*}t)$ for even $s,t$,

$$
\langle su,tu\rangle=\langle s,t\rangle,\qquad
\langle s,tu\rangle=0 ,
$$

verified exactly on all even basis pairs and for all four generators: the form on the fermionic sector is the form on the algebra, with **no scalar factor**, for a timelike and for a spatial generator alike, and the two slots are orthogonal for the form, as the parity preservation of the dagger requires. One warning belongs here, because it is easy to get wrong: the corresponding *elementwise* identity $(su)^{*}(tu)=s^{*}t$ is **false** in general — $(su)^{*}(tu)=u^{*}s^{*}tu$, and a generator need not commute with the even element $s^{*}t$; it fails on $128$ of the $256$ pairs formed by the four generators and the ordered pairs of even basis elements — so the odd slot carries a Hermitian form and not a copy of the algebra's product. The fermionic sector is not a second algebra but a single module generator with the algebra's own Hermitian form.

**Remark (why the two copies are not independent).** The two slots are isomorphic as modules over the even part but are not two subalgebras, and the multiplication between them is the graded multiplication. Two independent copies would have no rule for the product of two odd elements; the rule odd $\times$ odd $=$ even is exactly what is lost, and with it the reflection and the parity.

## The Reflection Read in the Hermitian Pairing

The odd slot is where the parity sign is visible, and the simplest odd elements are the generators, which are the vectors of Minkowski space. The Hermitian interpretation of the reflection count is therefore a statement about the action of the Hermitian pair on them.

**The dagger on the odd slot.** On the ambient algebra the dagger is the coefficient conjugation of the composite of the reversion and the grade involution, $x^{*}=\sigma(\alpha(x^{r}))$ — the formula of the algebra read on the envelope, with $\sigma$ the coefficient conjugation extended to the generating space, the automorphism fixing $v_1,v_2,v_3$ and sending $v_0\mapsto-v_0$. It restricts to the algebra's Hermitian conjugation on $\mathbb{B}$, and on the frame it reads $v_0^{*}=+v_0$ and $v_{\imath}^{*}=-v_{\imath}$: on a real vector $a$ the reversion is $\mathrm{rev}(a)=a$ while $a^{*}=\sigma(\alpha(a))$ is $+a$ on the timelike generator and $-a$ on the three spatial ones, which is where the odd slot parts company with the reversion. The corpus's relation $\mathrm{rev}={}^{*}\circ\sigma$ therefore holds on the even slot and picks up the grade sign on the odd one, $\alpha\circ\mathrm{rev}={}^{*}\circ\sigma$. The star is the extension of the algebra's star described in *The Superalgebra Reading and the Odd Extension in Biquaternionic Form*, §*The Module and the Action*; it is not the Clifford conjugation $c(x)=(-1)^{\frac{k(k+1)}{2}}x$, which negates every vector and fixes the pseudoscalar.

**Proposition (the vector identity).** Let $a$ be a generator of the frame, $v$ a real vector of the Minkowski space of the envelope, with $q$ the quadratic form, $b$ its polar form, $a^2=q(a)$ and $av+va=2b(a,v)$, and let $\rho_a(v)=v-2b(a,v)a/q(a)$ be the reflection. Then

$$
\boxed{\;\mathrm{Sd}_a(v)=-\rho_a(v)\;}.
$$

*Proof.* On the timelike generator $a^{*}=+a$, so $\mathrm{Sd}_a(v)=a\,v\,a=2b(a,v)\,a-a^{2}v=-\bigl(v-2b(a,v)a\bigr)=-\rho_a(v)$, using $q(a)=+1$. On a spatial generator $a^{*}=-a$, so $\mathrm{Sd}_a(v)=-a\,v\,a=-2b(a,v)\,a+a^{2}v=-2b(a,v)\,a-v=-\bigl(v-2b(a,v)a/q(a)\bigr)=-\rho_a(v)$, using $q(a)=-1$. Both use $a^{2}=q(a)$ and $ava=2b(a,v)a-a^{2}v$.

**Corollary (the sign is uniform on the frame).** On the timelike generator and on each spatial generator the two-sided operator is minus the reflection. The sign does not depend on the inertia: it is the sign of the star on the vector, $a^{*}=\varepsilon a$ with $\varepsilon=+1$ on $v_0$ and $\varepsilon=-1$ on $v_{\imath}$, and the factor $q(a)$ of the proof above cancels it in both cases. It is not a parity factor of the operator. This is the Hermitian form of the parity word of the worked case below, where two odd steps compose to a rotation.

**Remark (the same statement on the algebra).** The algebra carries a Euclidean quadratic structure of its own on the three Hermitian elements $i\vec e_{\imath}$ of the informational sector, each of which squares to $+e_t$; there $a^{*}=a$, and the identity reads $\mathrm{Sd}_{i\vec e_k}a=-\rho_{i\vec e_k}a$, the same minus as on the frame. There is one sign in play, the plus or minus carried by the star on the vector; the parity sign $\varepsilon_x$ of the parameter is a different sign and is not a factor of the operator.

## What the Grading Does and Does Not Explain

Several distinct $\mathbb{Z}/2$'s coexist in the framework, and the parity of the grading is only one of them. They are named here to keep them apart, in the manner of the warning of *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*.

| structure | what it grades | an algebra grading? |
|---|---|---|
| parity (this article) | $\mathrm{Cl}_{1,3}=\mathrm{Cl}_{0}\oplus\mathrm{Cl}^1$, bosonic/fermionic | yes, of the ambient algebra only |
| chirality (left/right) | the side of the operator; the element carries the value $\tilde Q_L$ or $\tilde Q_R$ | no; a side is not a grading |
| sector splitting $\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ | the Hermitian dagger, informational/material | **no**; it is the eigen-decomposition of the dagger and grades the symmetrized product only |
| frame grading $\beta$ | large/small components, Foldy–Wouthuysen | no; a frame-dependent split |
| number grading $N$ | the Fock space by total particle number | a grading of the state space |

**Chirality is a label and not a grading.** The subscript of *Matrix Representations Conventions* is the whole of it: an element is $\tilde Q_L$ or $\tilde Q_R$, those are the two values, only the zero element is both, a product carries the letter of its right factor, and left multiplication keeps the letter. The element that reads the label is the chirality, the action $Q\mapsto-iQ\vec e_z$. A label with two values is a $\mathbb{Z}/2$ of the module and not a split of the algebra, which is why the entry in the third column is a no.

The sector row is the Hermitian structure of the algebra and not a grading, and the counterexample is the one already used above: $(i\vec e_x)(i\vec e_y)=-\vec e_z$ sends the product of two elements of $\mathbb{B}_{\Psi}$ into $\mathbb{B}_{\Phi}$. The dagger is even in the sense of the parity row — it preserves the parity — and that is why the Hermitian form is the orthogonal sum of the forms on the two sectors, while the sector splitting of its own eigenvalues is a different $\mathbb{Z}/2$ that the multiplication does not respect.

**What the grading does not supply.** The parity of a many-mode field is a product over the modes, $\Gamma(-I)=(-1)^{N_{\mathrm{fop}}}=\prod_{\text{modes}}(i\vec u_{\mathrm r,mode})$, with $\Gamma$ the Fock-space representation of the parity element, one factor per mode and each factor at that mode's own axis. **The subscript is doing the work, and the axis has to be written into it.** For $m\ge2$ the factors belong to distinct tensor factors, so the product lives in $M_{2^{m}}$ and not in $\mathbb{B}$: the parity of the field is external to the algebra. Read as a single product in $\mathbb{B}$ the line would be wrong in both of the ways it can be read: with one glyph, $(i\vec e_z)^2=e_t$ is the identity, which is $+1$ on every state, while the parity on the two-mode space is $\operatorname{diag}(1,-1,-1,1)$; with distinct axes it is $(i\vec u_1)(i\vec u_2)=-\vec u_1\vec u_2$, a unit pure element, which is not the parity either. What carries the physics is the tensor factor each factor is written in, and each mode supplies its own axis. For one mode, $(-1)^F=i\vec u_{\mathrm r}$ is an element of the algebra and is even, as the grading requires of a parity operator: the operator that measures the fermion parity is itself bosonic. In the Hermitian interpretation the same element is Hermitian, $(-1)^F=i\vec u_{\mathrm r}\in\mathbb{B}_{\Psi}$: the parity operator of one mode lies in the informational sector, and it is the same element that the Hilbert structure of the corpus singles out — the axis is the state's own Bloch vector, so the parity of a mode and the direction that mode is prepared on are one datum and not two.

## Worked Cases

### The Dagger on the Basis

The Hermitian conjugation of the basis elements is the basis table of *Biquaternion Versors and the Orthogonal Group*, read off the star of the algebra: the quaternion units are anti-Hermitian, the complex unit is anti-Hermitian, the boosts $i\vec e_{\imath}$ are Hermitian. That is why $\mathbb{B}_{\Psi}$ is spanned by $e_t$ and the boosts and $\mathbb{B}_{\Phi}$ by $i$ and the quaternion units, and the whole article is the interpretation of it. The parity of the basis elements — all even, since they are elements of the algebra — is untouched by the dagger, as the proposition above says.

### The Two Slices of the Algebra: $*$-Unitary and Inverse

The $*$-unitary slice $\mathcal{U}=\{x:x^{*}x=e_t\}$ of the dagger is a group: a left inverse in a finite-dimensional algebra is an inverse, so $x^{*}x=e_t$ gives $x^{-1}=x^{*}$ and the slice is closed under multiplication. It contains more than the unit quaternions: the unit quaternions (real coefficients with $\langle x\rangle_{\natural}=1$), the unit complex scalars of the centre, and the boosts $i\vec e_{\imath}$ all satisfy $x^{*}x=e_t$. Its Lie algebra, by the sector decomposition, is $\mathbb{B}_{\Phi}$: the anti-Hermitian elements are exactly those for which $\exp$ lands in $\mathcal{U}$, because $(\exp u)^{*}=\exp(u^{*})=\exp(-u)=\exp(u)^{-1}$.

The slice is compact, and the algebra says so without a matrix: on it the scalar part of $x^{*}x$ is fixed, and $\mathrm{Sc}(x^{*}x)=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$, so $x^{*}x=e_t$ forces $\sum_{\imath}\lvert Q_{\imath}\rvert^{2}=1$ and the four complex coefficients lie on the unit sphere of $\mathbb{C}^{4}$; a closed subset of a compact set is compact. Its real dimension is four — the eight real coordinates less the four real conditions of $x^{*}x=e_t$, which are independent at a regular point of the slice. The **inverse** slice is the other one, the group of invertibles of the algebra, and it is non-compact: this is the difference between the adjoint interpretation and the inverse interpretation in one line — the dagger selects the compact group, the inverse the group of invertibles, and the Lorentz group of the corpus is reached by the inverse.

### The Norm Factor on a Boost

Let $x=i\vec e_x$, a boost, with $\langle x\rangle_{\natural}=-1$ and $x^{*}=x$. The dagger is the inverse here, $x^{-1}=i\vec e_x$ as well since $x^{2}=1$ — the boost of this normalisation is its own inverse — and the two-sided operator multiplies the norm by $\lvert \langle x\rangle_{\natural}\rvert^{2}=1$: the boost is on the norm-one slice. The unit quaternion $R=\vec e_x$, by contrast, has $\langle R\rangle_{\natural}=+1$ and $R^{*}=-\vec e_x=-R=R^{-1}$: on the real-quaternion slice the dagger is the inverse, and the two-sided operator is the rotor conjugation. The two examples are the two rows of the corpus's dictionary, and the difference between them is exactly the coefficient conjugation $\sigma$, which is the identity on one and not on the other.

### Two Fermionic Steps Compose to a Bosonic One

The generators for the coordinates $x_x$ and $x_y$ — the actions $Q\mapsto i\vec e_xQ\vec e_y$ and $Q\mapsto i\vec e_yQ\vec e_y$ — are both odd. Their Hermitian pairs are minus the reflections of the previous section, as on every generator of the frame; the two minus signs multiply to $+1$ in the composite. The composite of the two actions reduces by $i^2=-1$,

$$
Q\mapsto i\vec e_x\bigl(i\vec e_y\,Q\,\vec e_y\bigr)\vec e_y
=-(\vec e_x\vec e_y)\,Q\,(\vec e_y\vec e_y)
=-\vec e_z\,Q\,(-e_t)
=\vec e_z\,Q ,
$$

so the two odd parameters have multiplied to the even element $\vec e_z$, and the two-sided operators compose by the rule of the section above: the composite of the two is the two-sided operator by $\vec e_z$. Two fermionic steps have composed to a bosonic one, the reflection signs have cancelled in the product, and no correction factor is needed because the sign was never in the operator. The composite is a rotation by a quaternion unit, and the parity of the number of factors is the $\mathbb{Z}/2$ behind the split of $O(1,3)$ from $SO(1,3)$.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

The ambient algebra is $\mathbb{Z}/2$-graded, $\mathrm{Cl}_{1,3}=\mathrm{Cl}_{0}\oplus\mathrm{Cl}^1$, with even part the biquaternion algebra $\mathbb{B}\cong\mathrm{Cl}_{+,1,3}$ and odd part the slot that carries the Dirac generators. The operator of the article is the **Hermitian pair** $\mathrm{Sd}_x(y)=x\,y\,x^{*}$: the Hermitian adjoint on the right, one parameter, and no second factor. The dagger is **even**, so it preserves the parity, and the two sectors $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ of the corpus are its fixed and anti-fixed loci, the eigen-decomposition of the Hermitian structure of the algebra and not an algebra grading.

The dagger is not the inverse: for invertible $x$ one has $x^{*}=\sigma(\langle x\rangle_{\natural})\sigma(x)^{-1}$, so the condition for equality is $\sigma(x)=\sigma(\langle x\rangle_{\natural})x$. In particular the two coincide on the real-quaternion slice of norm one, and the two-sided operator multiplies the quaternionic norm by $\lvert \langle x\rangle_{\natural}\rvert^{2}$, being norm-preserving exactly on the norm-one slice. The $*$-unitary slice is a compact group of real dimension four, while the inverse slice is the group of invertibles and the route to the Lorentz group.

The parity is the scalar sign $\varepsilon_x=(-1)^{\lvert x\rvert}$, and the grade involution is its conjugation by the volume element, $\alpha(x)=\varepsilon_x x=\Omega x\Omega^{-1}$. It is **invisible on the algebra**, $\varepsilon_x=+1$ for $x\in\mathbb{B}$, so there is no signed two-sided operator on the bosonic sector and the composition $\mathrm{Sd}_x\mathrm{Sd}_z=\mathrm{Sd}_{xz}$ is exact. On the odd slot $\mathrm{Sd}_a=-\rho_a$ on every generator of the frame, the timelike one and the three spatial ones alike; the minus is the sign of the star on the vector, $v_0^{*}=+v_0$ and $v_{\imath}^{*}=-v_{\imath}$, and not a parity factor of the operator.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathrm{Cl}_{1,3}=\mathrm{Cl}_{0}\oplus\mathrm{Cl}^1$ | The graded ambient algebra; $\mathrm{Cl}_{0}=\mathbb{B}$ |
| $Q\mapsto ie_{\imath} Q\vec e_{\mathrm{spt}(\imath)}$ | The generator of the coordinate $x_{\imath}$, odd; two of them compose to a bivector, even |
| $x^{*}=\sigma(\alpha(x^{r}))$ | The Hermitian dagger; even, anti-involution |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | Fixed and anti-fixed loci of the dagger; informational and material sectors |
| $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ | The eigen-decomposition of the dagger; not an algebra grading |
| $\langle\tilde{Q}\rangle_{\natural}=\sum_{\imath} Q_{\imath}^2$ | The quaternionic norm; $x^{*}=\sigma(\langle x\rangle_{\natural})\sigma(x)^{-1}$ |
| $\mathcal{U}=\{x:x^{*}x=e_t\}$ | The $*$-unitary slice; compact, real dimension four, Lie algebra $\mathbb{B}_{\Phi}$ |
| $\alpha(x)=\varepsilon_x x=\Omega x\Omega^{-1}$, $\varepsilon_x=(-1)^{\lvert x\rvert}$ | The grade involution as a scalar sign |
| $\mathrm{Sd}_x(y)=x\,y\,x^{*}$ | The Hermitian pair, the only operator used |
| $\mathrm{Sd}_x\mathrm{Sd}_z=\mathrm{Sd}_{xz}$ | Exact composition; no sign correction |
| $\mathrm{Sd}_a=-\rho_a$ ($a\in V$, a generator of the frame) | Minus the reflection, read in the Hermitian pairing |
| $\mathrm{Cl}^1=u\mathbb{B}$, $\langle su,tu\rangle=\langle s,t\rangle$ | The odd slot as a coset, with the induced form |
| $(-1)^F=i\vec u_{\mathrm r}\in\mathbb{B}_{\Psi}$ | Parity of one mode at its declared axis, an even Hermitian element |

## Further Reading

- [The Superalgebra Reading and the Odd Extension in Biquaternionic Form](the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form.html), which takes this grading, adds the odd slot as a superalgebra with the graded bracket, and states the sign the adjoint puts on it.
- [Jordan Superalgebras](../articles_maths/jordan-superalgebras.html), §*The Graded Hermitian Form*, for the form $\langle x,y\rangle=\mathrm{Sc}(x^{*}y)$ on the whole $\mathrm{Cl}(1,3)$: its positive definiteness, parity orthogonality, the isometry of the two slots with no scalar factor, and its relation to the Tits–Kantor–Koecher form.
- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge University Press, 2nd ed. 2001), for the parity grading, the volume element and the two conjugations.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups*, Cambridge Studies in Advanced Mathematics 50 (Cambridge University Press, 1995), for the grade involution, the reflection count and the split of the orthogonal group.
- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions*, Colloquium Publications 44 (American Mathematical Society, 1998), for the involutions of a Clifford algebra, the $*$-unitary groups they define and the norm factor.
- H. Blaine Lawson and Marie-Louise Michelsohn, *Spin Geometry* (Princeton University Press, 1989), for the chirality element, the bosonic/fermionic grading and its use in field theory.
- Nathan Jacobson, *Structure of Rings*, American Mathematical Society Colloquium Publications 37 (American Mathematical Society, 1956), for the adjoint of an anti-automorphism and the $*$-unitary group of an algebra with involution.
