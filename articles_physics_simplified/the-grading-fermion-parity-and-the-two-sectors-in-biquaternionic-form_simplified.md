# __The Grading, Fermion Parity and the Two Sectors in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra is the even part of the ambient Minkowski Clifford algebra, $\mathbb{B}\cong\mathrm{Cl}_{+,1,3}$, and that ambient algebra is $\mathbb{Z}/2$-graded — the even slot is the bosonic sector and is the algebra itself, the odd slot is the fermionic sector carrying the Dirac generators and the anticommuting modes — so fermion parity is a scalar sign on the parameter, never a factor of the operator, and is invisible on $\mathbb{B}$ because every element of it is even.

## The Load-Bearing Ideas

### 1. The grading is the parity table, and $\mathbb{B}$ is its even slot

$\mathrm{Cl}_{1,3}=\mathrm{Cl}_{0}\oplus\mathrm{Cl}^{1}$ with $\mathrm{Cl}_{i}\mathrm{Cl}^{j}\subseteq\mathrm{Cl}^{i+j}$; the even part $\mathrm{Cl}_{0}$ is $\mathbb{B}$ and the odd part is the slot containing the generators, so every element the series computes with is even. The multiplication table read physically is the parity table — even·even = even, even·odd = odd, odd·even = odd, odd·odd = even, the parity of a product being the sum of the parities — and the single sentence holding it: a product of an odd number of fermionic objects is fermionic, a product of an even number is bosonic. The generator of a coordinate $x_{\imath}$ is odd; a product of two generators is even because it acts by a bivector with one factor $i^{2}=-1$ in front; the volume element, the product of the four, is even; and one generator squared is $\pm e_{t}$, a scalar. So the identification $\mathbb{B}\cong\mathrm{Cl}_{+,1,3}$ is not merely "$\mathbb{B}$ is a subalgebra" but says *which* slot it is — which is why the parity sign is invisible in the whole physics series.

### 2. The operator is the Hermitian pair, and the sign sits on the parameter

The operator is $\mathrm{Sd}_{x}(y)=x\,y\,x^{*}$ — the Hermitian adjoint on the right and no second factor — and the parity enters as the sign character $\varepsilon_{x}=(-1)^{\lvert x\rvert}$ of a homogeneous element, a scalar, not a factor of the operator. The grade involution acts on the element, $\alpha(x)=\varepsilon_{x}x$; multiplying a parameter by $\varepsilon_{x}$ multiplies the two-sided operator by the same scalar, and on the algebra $\varepsilon_{x}=+1$ identically, so the parity is a property of the parameter that the operator may report as a sign and not a second operator. Two consequences are used throughout: every computation of the series is a computation with the unsigned two-sided operator, and the signed operators of the maths corpus, which are maps on the full $\mathrm{Cl}_{1,3}$, reduce on the even slot to $\mathrm{Sd}_{x}$. The composition is exact with no correction factor,

$$
\mathrm{Sd}_{x}\circ\mathrm{Sd}_{z}=\mathrm{Sd}_{xz},
$$

since $\mathrm{Sd}_{xz}(y)=xz\,y\,z^{*}x^{*}$ and the dagger is an anti-automorphism — so two odd steps compose to an even one, the parity of the parameter being the sum of the parities while the operator carries none. And the generators each carry one factor $i$ — $Q\mapsto ie_{t}Q\vec e_{x}$, $Q\mapsto i\vec e_{x}Q\vec e_{y}$, $Q\mapsto i\vec e_{y}Q\vec e_{y}$, $Q\mapsto i\vec e_{z}Q\vec e_{y}$ for $t,x,y,z$ — so a product of two carries $i^{2}=-1$ and of four carries $i^{4}=+1$.

### 3. The dagger is even, and the two sectors are *not* the grading

The dagger is $\mathbb{C}$-antilinear, involutive and an anti-automorphism, and it preserves the degree modulo two, $(\mathrm{Cl}^{k})^{*}\subseteq\mathrm{Cl}^{k}$, so $\lvert x^{*}\rvert=\lvert x\rvert$: coefficient conjugation acts on coefficients and not on degree, and quaternion conjugation reverses the order of factors, so a product of $k$ generators stays a product of $k$. Its fixed and anti-fixed loci are the two remarkable subspaces — the informational $\mathbb{B}_{\Psi}$ and the material $\mathbb{B}_{\Phi}$ — with $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$, and this eigen-decomposition is *not* an algebra grading: $(i\vec e_{x})(i\vec e_{y})=-\vec e_{z}$ is anti-Hermitian, so the product of two Hermitian elements need not be Hermitian, and the splitting grades only the symmetrized product. Two derived facts matter: for every invertible $x$,

$$
x^{*}=\sigma(\langle x\rangle_{\natural})\,\sigma(x)^{-1}
$$

(with $\langle x\rangle_{\natural}$ the quaternionic norm and $\sigma$ the coefficient conjugation), so the dagger equals the inverse exactly when $\sigma(x)=\sigma(\langle x\rangle_{\natural})x$ — in particular on the unit real quaternions $\mathrm{SU}(2)$, which is why the two maps agree there and differ elsewhere by a scalar; and the Hermitian pair scales the norm by the modulus squared,

$$
\langle x\,y\,x^{*}\rangle_{\natural}=\lvert\langle x\rangle_{\natural}\rvert^{2}\,\langle y\rangle_{\natural},
$$

preserving it exactly on the norm-one slice, whereas the inner conjugation $xyx^{-1}$ preserves it exactly and the two maps differ by right multiplication by $xx^{*}$, coinciding precisely on the $*$-unitary slice $x^{*}x=e_{t}$.

### 4. The parity sign is conjugation by the pseudoscalar

The volume element $\Omega$ (the product of the four generators) acts on the algebra as right multiplication by $-\vec e_{z}$, $Q\mapsto-Q\vec e_{z}$; $\Omega^{2}=-1$; $\Omega$ commutes with the even slot and anticommutes with every generator; and for homogeneous $x$

$$
\Omega\,x\,\Omega^{-1}=(-1)^{\lvert x\rvert}x=\alpha(x).
$$

The proof's content is arithmetic: the four factors carry $i^{4}=+1$; on the left $e_{t}\vec e_{x}\vec e_{y}\vec e_{z}=-e_{t}$ because $\vec e_{x}\vec e_{y}=\vec e_{z}$ and $\vec e_{z}^{2}=-e_{t}$; on the right the multipliers compose in reverse, giving $\vec e_{z}$; moving one generator past the four factors costs $(-1)^{3}=-1$, so $\Omega$ anticommutes with each generator; and $\Omega^{-1}=-\Omega$. Under the dictionary $i\mapsto-\Omega$ the same statement reads that the grade involution is conjugation by $-\Omega$, the image of the central scalar imaginary. The sign is a scalar and not a factor of the operator, and it is a property of the parameter — which is why no observable of the framework distinguishes the unsigned operator from the signed variant, the two being the same map up to the scalar $\varepsilon_{x}$.

### 5. The odd slot is a coset, not a second algebra

$\mathrm{Cl}^{1}\mathrm{Cl}^{1}\subseteq\mathbb{B}$, so the odd slot is not a subalgebra but a single coset of the even slot: fixing an odd unit $u$, every odd element is $us$ with $s$ even, and the odd slot is the copy $u\mathbb{B}$. It is a module over the algebra with the scalar-valued Hermitian form $\langle s,t\rangle=\mathrm{Sc}(s^{*}t)$, for which

$$
\langle su,tu\rangle=\langle s,t\rangle,\qquad \langle s,tu\rangle=0
$$

— the form on the fermionic sector is the algebra's form, with no scalar factor, verified exactly for all four generators, and the two slots are orthogonal, as the dagger's parity preservation requires. One warning: the elementwise identity $(su)^{*}(tu)=s^{*}t$ is false in general — $(su)^{*}(tu)=u^{*}s^{*}tu$, and a generator need not commute with an even element — the odd slot carries a Hermitian form, not a copy of the algebra's product. And the two slots are not two independent subalgebras: two independent copies would have no rule for the product of two odd elements, and the rule odd·odd = even is exactly what would be lost, with the reflection and the parity along with it.

### 6. The reflection, and the sign of the star on the frame

On the odd slot the dagger of a real vector is $v_{0}^{*}=+v_{0}$ and $v_{\imath}^{*}=-v_{\imath}$ — the extension of the algebra's star, not minus every generator — which is where the odd slot parts company with the reversion: the corpus's $\mathrm{rev}={}^{*}\circ\sigma$ holds on the even slot and picks up the grade sign on the odd one, $\alpha\circ\mathrm{rev}={}^{*}\circ\sigma$. Hence, for a generator $a$ of the frame and the reflection $\rho_{a}(v)=v-2b(a,v)a/q(a)$ (with $b$ the polar form of $q$),

$$
\mathrm{Sd}_{a}(v)=-\rho_{a}(v),
$$

the computation being $a\,v\,a^{*}$: on the timelike generator $a^{*}=+a$ it is $a\,v\,a=2b(a,v)a-q(a)v=-\rho_{a}(v)$ with $q(a)=+1$, and on a spatial generator $a^{*}=-a$ it is $-a\,v\,a=-\rho_{a}(v)$ with $q(a)=-1$; the sign is the same, minus, on every generator. It is the sign of the star on the vector ($+$ on $v_{0}$, $-$ on $v_{\imath}$) and not a parity factor of the operator; and on the algebra's own Euclidean structure (the three Hermitian units $i\vec e_{\imath}$, each squaring to $+e_{t}$) the same formula gives minus the reflection. The parity sign $\varepsilon_{x}$ of the parameter and the sign of the star on the frame vector are two signs a reader must not conflate.

### 7. Five $\mathbb{Z}/2$'s, and what the grading does not supply

| structure | what it grades | an algebra grading? |
|---|---|---|
| parity (this article) | $\mathrm{Cl}_{1,3}=\mathrm{Cl}_{0}\oplus\mathrm{Cl}^{1}$, bosonic/fermionic | yes, of the ambient algebra only |
| chirality (left/right) | the side of the operator; the element carries $\tilde Q_{L}$ or $\tilde Q_{R}$ | no; a side is not a grading |
| sector splitting $\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ | the Hermitian dagger, informational/material | no; it grades the symmetrized product only |
| frame grading $\beta$ | large/small components, Foldy–Wouthuysen | no; a frame-dependent split |
| number grading $N$ | the Fock space by total particle number | a grading of the state space |

Chirality is a label with two values — a $\mathbb{Z}/2$ of the module and not a split of the algebra, since a product carries the letter of its right factor and left multiplication keeps the letter — and the element that reads the label is the action $Q\mapsto-iQ\vec e_{z}$. What the grading does not supply is the parity of a many-mode field: it is a product over the modes, $\Gamma(-I)=(-1)^{N_{\mathrm{fop}}}=\prod_{\text{modes}}(i\vec u_{\mathrm r,mode})$, one factor per mode at that mode's own axis, and for $m\ge2$ the factors sit in distinct tensor factors, so the product is not an element of $\mathbb{B}$ — the field's parity is external to the algebra. The subscript is what carries that, and a single glyph would not: read in $\mathbb{B}$, $(i\vec e_{z})^{2}=e_{t}$ is the identity, while the two-mode parity is $\operatorname{diag}(1,-1,-1,1)$, and with distinct axes $(i\vec u_{1})(i\vec u_{2})=-\vec u_{1}\vec u_{2}$ is a unit pure element, not the parity either. For one mode $(-1)^{F}=i\vec u_{\mathrm r}$ is an element of the algebra and is even, as the grading requires of a parity operator: the operator measuring fermion parity is itself bosonic — and in the Hermitian reading it is Hermitian, $(-1)^{F}\in\mathbb{B}_{\Psi}$, the parity operator of one mode lying in the informational sector, its axis being the state's own Bloch vector.

## What the Article Does Not Claim

- It does not claim the sector splitting is a grading, nor that the parity multiplies a two-sided operator.
- It does not claim the dagger is the inverse: the two coincide only where $\sigma(x)=\sigma(\langle x\rangle_{\natural})x$, in particular on the unit real quaternions.
- It does not claim the elementwise identity $(su)^{*}(tu)=s^{*}t$, which is false in general.
- It does not claim the odd slot is a second algebra: it is a single coset $u\mathbb{B}$ with a Hermitian form.
- It does not claim the framework can see a parity difference on the even sector; and it does not claim the many-mode parity is an algebra element.

## Five-Sentence Summary

1. The ambient Minkowski Clifford algebra is $\mathbb{Z}/2$-graded, and the biquaternion algebra is exactly its even slot, the bosonic sector.
2. The operator is the unsigned Hermitian pair, and the parity is a scalar sign on the parameter, invisible on the algebra and composing without correction.
3. The parity sign is a genuine conjugation by the pseudoscalar, which anticommutes with each generator and squares to minus the identity.
4. The two Hermitian sectors are the dagger's eigen-loci and not a grading, while the odd slot is a coset with a scalar Hermitian form and no product of its own.
5. On the frame the two-sided operator is minus the reflection on every generator, the sign being that of the star on the vector, and the several $\mathbb{Z}/2$'s of the framework — parity, chirality, sectors, frame, number — must be kept apart.

## One-Sentence Version

Fermion parity is the $\mathbb{Z}/2$-grading of the ambient Clifford algebra, realized on the biquaternion algebra as a scalar sign on the parameter — hence a conjugation by the pseudoscalar that is invisible on the even slot where all the physics computes.

## What This Simplification Omits

- The introduction's map of the companion articles, the proof texts of the parity-preservation and conjugation propositions, the worked cases (the dagger on the basis, the two slices of the algebra, the norm factor on a boost, two fermionic steps composing to a bosonic one), the summary, the summary of notation, and the further reading.

Kept: the parity table and the $\mathbb{B}=\mathrm{Cl}_{0}$ identification; the two-sided operator with the scalar sign, its composition, the generator display and the $i$ counting; the dagger's parity preservation, the counterexample $(i\vec e_{x})(i\vec e_{y})$, the $x^{*}$ formula with its corollary, and the norm scaling with the $*$-unitary slice; the pseudoscalar conjugation with its proof arithmetic and the dictionary $i\mapsto-\Omega$; the odd slot as coset with the form $\langle su,tu\rangle=\langle s,t\rangle$ and the false elementwise identity; the vector identity $\mathrm{Sd}_{a}(v)=-\rho_{a}(v)$ with the sign of the star on the frame; the five-structure table; and the many-mode parity with $\Gamma(-I)$ and the one-mode element.
