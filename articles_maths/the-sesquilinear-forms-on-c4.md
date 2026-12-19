# __The Sesquilinear Forms on $\mathbb{C}^4$__

## Introduction

This article treats the sesquilinear forms on the complex four-dimensional space: the forms linear in one slot and conjugate-linear in the other, their matrices, their change of basis, the Hermitian and skew-Hermitian forms, nondegeneracy, the inertia of a Hermitian form and the unitary group.

The space and the element are *The Complex Four-Dimensional Space*; the coefficient conjugation and the four involutions are *The Four Conjugations*. The standard Hermitian form and the alternating forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the adjoint and the spectral theorem are *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*; the general theory of sesquilinear forms over a sesqualgebra is *The Sesquilinear Form and the Conjugation* and *Hermitian Forms on a Sesqualgebra*.

**The article states the general theory at size four, in coordinates.** No product of two elements of the space is used.

## The Forms and their Matrices

**A sesquilinear form is linear in the first slot and conjugate-linear in the second; it is determined by a $4\times4$ complex matrix, and a change of basis transforms the matrix by congruence with the conjugate.**

**Definition.** A **sesquilinear form** on $V=\mathbb{C}^4$ is a map $S:V\times V\to\mathbb{C}$ such that
$$
S(\lambda Q_1+\mu Q_2,R)=\lambda S(Q_1,R)+\mu S(Q_2,R),\qquad
S(Q,\lambda R_1+\mu R_2)=\bar\lambda S(Q,R_1)+\bar\mu S(Q,R_2)
$$
for all $Q,Q_i,R,R_i\in V$ and $\lambda,\mu\in\mathbb{C}$. It is linear in the first slot and conjugate-linear in the second.

**Proposition (the matrix).** Let $e_\mu$ be the complex basis, $\mu\in\{t,x,y,z\}$. For every sesquilinear form $S$ there is a unique matrix $G=(G_{\mu\nu})\in\mathsf{M}_4(\mathbb{C})$ with
$$
S(Q,R)=\sum_{\mu,\nu}Q_\mu\overline{R_\nu}\,G_{\mu\nu}=Q^{\mathsf T}G\bar R,\qquad G_{\mu\nu}=S(e_\mu,e_\nu).
$$
The map $S\mapsto G$ is a complex-linear isomorphism between the sesquilinear forms and $\mathsf{M}_4(\mathbb{C})$; the space of forms has complex dimension $16$ and real dimension $32$.

*Proof.* The formula defines a sesquilinear form for every matrix $G$; conversely the values on the basis pairs determine $S$ on all pairs by the two linearity conditions. The correspondence is linear and bijective. The dimensions are the number of entries of $G$.

**Proposition (change of basis).** Let $e'_\nu=\sum_\mu P_{\mu\nu}e_\mu$ be another basis, with $P\in\mathrm{GL}_4(\mathbb{C})$. The matrix of $S$ in the new basis is
$$
G'=P^{\mathsf T}G\bar P.
$$
In particular $\det G'=\det(P)\,\overline{\det(P)}\,\det G=\lvert\det P\rvert^2\det G$, so the vanishing of $\det G$ is basis-independent.

*Proof.* $G'_{\nu\sigma}=S(e'_\nu,e'_\sigma)=\sum_{\mu,\rho}P_{\mu\nu}\overline{P_{\rho\sigma}}G_{\mu\rho}=(P^{\mathsf T}G\bar P)_{\nu\sigma}$. Taking determinants and using $\det\bar P=\overline{\det P}$ gives the second formula.

**Definition.** The **adjoint form** of $S$ is the sesquilinear form
$$
S^{*}(Q,R)=\overline{S(R,Q)}.
$$
The form is **Hermitian** when $S^{*}=S$, and **skew-Hermitian** when $S^{*}=-S$.

**Proposition (the two classes).** In the matrix, $S^{*}$ has matrix $G^{\dagger}=\bar G^{\mathsf T}$, the conjugate transpose. The form is Hermitian exactly when $G=G^{\dagger}$ and skew-Hermitian exactly when $G=-G^{\dagger}$. Every sesquilinear form splits uniquely as
$$
S=\tfrac12(S+S^{*})+\tfrac12(S-S^{*}),
$$
a Hermitian part plus a skew-Hermitian part; the Hermitian and skew-Hermitian forms are real vector spaces of real dimension $16$ each.

*Proof.* $S^{*}(Q,R)=\overline{R^{\mathsf T}G\bar Q}=Q^{\mathsf T}G^{\dagger}\bar R$, so the matrix of $S^{*}$ is $G^{\dagger}$. The conditions $G=G^{\dagger}$ and $G=-G^{\dagger}$ are the two classes. The splitting formula is the eigenspace decomposition for the involution $S\mapsto S^{*}$, whose eigenvalues are $\pm1$. A Hermitian matrix has $16$ real parameters: four real diagonal entries and six complex entries above the diagonal.

**Remark (the standard examples).** The **standard Hermitian form** is
$$
H(Q,R)=\sum_\mu Q_\mu\overline{R_\mu}=Q^{\mathsf T}\bar R,
\qquad G=I_4.
$$
The **standard bilinear form** $B(Q,R)=\sum_\mu Q_\mu R_\nu\,\delta_{\mu\nu}=Q^{\mathsf T}R$ is not sesquilinear: it is complex-linear in both slots. **The standard antisymmetric form** is likewise complex-bilinear and not sesquilinear. Both belong to *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*.

## Nondegeneracy and the Radical

**The radical is the kernel of the map to the conjugate dual; the form is nondegenerate exactly when its matrix is invertible.**

**Definition.** The **radical** of a sesquilinear form $S$ is
$$
\operatorname{rad}S=\{Q\in V:S(Q,R)=0\text{ for all }R\in V\},
$$
and $S$ is **nondegenerate** when $\operatorname{rad}S=\{0\}$.

**Proposition (the radical is the kernel).** The radical is the kernel of the complex-linear map $V\to\bar V^{*}$, $Q\mapsto S(Q,\cdot)$, where $\bar V^{*}$ is the conjugate dual of *The Antilinear Maps on $\mathbb{C}^4$*; equivalently it is $\{Q:Q^{\mathsf T}G=0\}$, of dimension equal to the nullity of $G$. **The left and right radicals**,
$$
\operatorname{rad}_L S=\{Q:S(Q,R)=0\ \forall R\},\qquad
\operatorname{rad}_R S=\{Q:S(R,Q)=0\ \forall R\},
$$
are the kernels of $G$ and of $G^{\dagger}$ respectively, so they have the same dimension; they coincide when $S$ is Hermitian or skew-Hermitian, and in general the symmetry is not assumed. The form is nondegenerate exactly when $\det G\neq0$, that is when both radicals vanish.

*Proof.* With the convention $S(Q,R)=Q^{\mathsf T}G\bar R$, the functional $R\mapsto S(Q,R)$ vanishes for all $R$ exactly when $Q^{\mathsf T}G=0$, which is the left radical; the condition $S(R,Q)=R^{\mathsf T}G\bar Q=(R^{\mathsf T}G\bar Q)=0$ for all $R$ is $\bar Q\in\ker G$, that is $Q\in\ker G^{\dagger}$, the right radical. The two kernels have equal dimension because $G$ and $G^{\dagger}$ have the same rank; for Hermitian $G=G^{\dagger}$ and for skew-Hermitian $G=-G^{\dagger}$, they coincide. The form is nondegenerate when the radical is zero, that is when $G$ is invertible.

**Proposition (the orthogonal complement).** For a nondegenerate sesquilinear form $S$ and a subspace $W\subset V$, the **orthogonal complement**
$$
W^{\perp}=\{Q\in V:S(Q,R)=0\text{ for all }R\in W\}
$$
satisfies
$$
\dim_{\mathbb{C}}W+\dim_{\mathbb{C}}W^{\perp}=4,\qquad W^{\perp\perp}=W.
$$

*Proof.* $W^{\perp}$ is the kernel of the restriction map $V\to W^{*}$ given by $S(\cdot,R)$ on $W$; the map has rank $\dim W$ by nondegeneracy, so the kernel has dimension $4-\dim W$. The double complement has the same dimension as $W$ and contains $W$, hence equals it.

**Remark (no positivity over $\mathbb{C}$).** A complex bilinear symmetric form has no inertia over $\mathbb{C}$; a Hermitian form has one, because its diagonal entries are real. **The inertias printed in the corpus are the real data of the realification**, in *The Realification of $\mathbb{C}^4$*.

## Hermitian Forms and Inertia

**A Hermitian form is equivalent under a change of basis to a diagonal matrix with entries $+1$ and $-1$; the pair $(p,q)$ of positive and negative entries is the inertia, and the form is positive definite when $q=0$.**

**Definition.** A Hermitian form $H$ is **positive definite** when $H(Q,Q)>0$ for every $Q\neq0$, **negative definite** when $H(Q,Q)<0$ for every $Q\neq0$, and **definite** when it is one of the two; a Hermitian form is **nondegenerate** exactly when its matrix is invertible.

**Theorem (the diagonal form and the inertia).** Every Hermitian form $H$ on $\mathbb{C}^4$ is equivalent under a change of basis to
$$
H\cong \operatorname{diag}(\underbrace{1,\dots,1}_{p},\underbrace{-1,\dots,-1}_{q}),\qquad p+q=4,
$$
with $p\geq0$, $q\geq0$. The pair $(p,q)$ is uniquely determined by $H$, is independent of the basis, and is called the **inertia** (or signature) of $H$. The form is positive definite exactly when $(p,q)=(4,0)$.

*Proof.* Diagonalise the Hermitian matrix by a unitary change of basis (the spectral theorem of *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*): $G=U\Lambda U^{\dagger}$ with $U$ unitary and $\Lambda$ diagonal real. Replacing each basis vector by $\lvert\lambda_\mu\rvert^{-1/2}e_\mu$ for $\lambda_\mu\neq0$ turns the nonzero entries into $\pm1$; the entries equal to zero are removed by restricting to a complement, and a nondegenerate form has no zero entry. The inertia is the number of positive and negative eigenvalues; by Sylvester's law of inertia for Hermitian forms, two Hermitian forms are equivalent exactly when they have the same inertia.

**Corollary (the inertias in dimension four).** On $\mathbb{C}^4$ the nondegenerate Hermitian forms are classified by the five inertias $(4,0)$, $(3,1)$, $(2,2)$, $(1,3)$, $(0,4)$, the form and its negative exchanging $p$ and $q$; the positive definite one is the standard form $H$ with matrix $I_4$.

*Proof.* The possibilities for $(p,q)$ with $p+q=4$ are $(4,0),(3,1),(2,2),(1,3),(0,4)$; the form and its negative exchange $p$ and $q$. The standard form has matrix $I_4$ and inertia $(4,0)$.

**Remark (the Hermitian form defines a real metric).** The real part of a positive definite Hermitian form is a positive definite real symmetric bilinear form: $\operatorname{Re}H$ has inertia $(8,0)$ on the realification. **The complex Hermitian form is not a metric**: the metric is the real part, and the imaginary part is the Kähler form. The computation is *The Realification of $\mathbb{C}^4$*.

## The Unitary Group of a Form

**The isometries of a nondegenerate Hermitian form form the unitary group; for the standard form it is $\mathrm{U}(4)$, and for every other nondegenerate form of the same inertia it is conjugate to $\mathrm{U}(4)$.**

**Definition.** Let $H$ be a nondegenerate Hermitian form. The **unitary group** of $H$ is
$$
\mathrm{U}(H)=\{T\in\mathrm{GL}_4(\mathbb{C}):H(TQ,TR)=H(Q,R)\text{ for all }Q,R\in V\},
$$
and the **special unitary group** is $\mathrm{SU}(H)=\mathrm{U}(H)\cap\mathrm{SL}_4(\mathbb{C})$.

**Proposition (the standard groups).** For the standard Hermitian form $H$,
$$
\mathrm{U}(4)=\{U\in\mathsf{M}_4(\mathbb{C}):U^{\dagger}U=I_4\},
$$
of real dimension $16$, and
$$
\mathrm{SU}(4)=\{U\in\mathrm{U}(4):\det U=1\},
$$
of real dimension $15$, compact and connected. The centre of $\mathrm{U}(4)$ is the circle of scalar matrices; the centre of $\mathrm{SU}(4)$ is $\mu_4$, the fourth roots of unity.

*Proof.* The condition $H(UQ,UR)=H(Q,R)$ in coordinates is $(UQ)^{\mathsf T}\overline{UR}=Q^{\mathsf T}\bar R$, that is $Q^{\mathsf T}U^{\mathsf T}\bar U\bar R=Q^{\mathsf T}\bar R$ for all $Q,R$, which is $U^{\mathsf T}\bar U=I_4$, that is $U^{\dagger}U=I_4$. The group is a real algebraic group; the multiplication determines $16$ real parameters with $\dim_{\mathbb{R}}\mathrm{U}(4)=4^2=16$ (the dimension of the compact real form of $\mathrm{GL}_4(\mathbb{C})$). The condition $\det U=1$ is the vanishing of the real part of $\det U-1$ on the circle, one real equation, hence dimension $15$. Compactness holds because every unitary matrix has columns of norm one, so the group is closed and bounded in $\mathsf{M}_4(\mathbb{C})$. Connectedness follows from the spectral theorem: every unitary is $U=V\Lambda V^{\dagger}$ with $\Lambda$ diagonal of unit modulus, and the diagonal can be joined to the identity by a path of diagonal unitaries. The centre is the set of scalars that are unitary, $e^{i\theta}I$, and for special unitaries $\det(e^{i\theta}I)=e^{4i\theta}=1$, which gives the fourth roots of unity.

**Proposition (the equivalence of the forms).** Let $H'$ be a nondegenerate Hermitian form of inertia $(p,q)$. There is $P\in\mathrm{GL}_4(\mathbb{C})$ with $H'(Q,R)=H(PQ,PR)$; hence $\mathrm{U}(H')=P^{-1}\mathrm{U}(4)P$. In particular every unitary group of a nondegenerate Hermitian form on $\mathbb{C}^4$ is isomorphic to $\mathrm{U}(4)$.

*Proof.* By the inertia theorem there is a basis in which $H'=\operatorname{diag}(I_p,-I_q)$; the same basis puts $H$ in the form $\operatorname{diag}(I_p,-I_q)$ after rescaling the basis vectors. The change of basis matrix $P$ between the two presentations carries one form to the other. Conjugation by $P$ then sends the isometries of $H$ onto the isometries of $H'$.

**Remark (the bijection with operators).** The standard Hermitian form identifies sesquilinear forms with endomorphisms: $S(Q,R)=H(AQ,R)$ for a unique $A\in\mathsf{M}_4(\mathbb{C})$, and $S$ is Hermitian exactly when $A$ is Hermitian, positive definite exactly when $A$ is positive definite, and nondegenerate exactly when $A$ is invertible. **The Hermitian forms and the Hermitian operators are the same space, of real dimension $16$**; the identification is the one used in *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*.

**Remark (the sesquilinear and the bilinear).** A sesquilinear form is not a product of elements and gives no algebra structure. **The form $H$ defines the adjoint and the unitary group; it does not define a multiplication on the space.** The products on the space belong to the biquaternion category, and the C4 category never uses them.

## Summary

- A sesquilinear form on $\mathbb{C}^4$ is linear in the first slot and conjugate-linear in the second; it has a $4\times4$ matrix $G$, the space of forms has complex dimension $16$, and a change of basis sends $G$ to $P^{\mathsf T}G\bar P$.
- The adjoint form has matrix $G^{\dagger}$; Hermitian forms satisfy $G=G^{\dagger}$, skew-Hermitian forms $G=-G^{\dagger}$, and every form splits uniquely into a Hermitian and a skew-Hermitian part.
- A form is nondegenerate exactly when $\det G\neq0$; then $\dim W+\dim W^{\perp}=4$ and $W^{\perp\perp}=W$.
- Every Hermitian form is equivalent to $\operatorname{diag}(1,\dots,1,-1,\dots,-1)$ with inertia $(p,q)$, $p+q=4$; it is positive definite exactly when the inertia is $(4,0)$.
- The unitary group of the standard form is $\mathrm{U}(4)$, of real dimension $16$, with $\mathrm{SU}(4)$ of real dimension $15$; every nondegenerate Hermitian form has a conjugate unitary group.
- Via $H$, Hermitian forms correspond to Hermitian operators; the space has real dimension $16$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S(Q,R)=Q^{\mathsf T}G\bar R$ | a sesquilinear form and its matrix |
| $G^{\dagger}=\bar G^{\mathsf T}$ | the matrix of the adjoint form |
| $S^{*}(Q,R)=\overline{S(R,Q)}$ | the adjoint form |
| $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$ | the standard Hermitian form, $G=I_4$ |
| $\operatorname{rad}S$ | the radical, the kernel of $G$ |
| $W^{\perp}$ | the orthogonal complement |
| $(p,q)$ | the inertia of a Hermitian form, $p+q=4$ |
| $\mathrm{U}(4),\mathrm{SU}(4)$ | the unitary and special unitary groups |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the standard forms and the alternating forms.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^4$](the-adjoint-and-the-spectral-theorem-on-c4.html), for the adjoint and the diagonalisation.
- [The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing](the-dual-of-c4-and-the-sesquilinear-pairing.html), for the sesquilinear pairing with the dual.
- [The Sesquilinear Form and the Conjugation](the-sesquilinear-form-and-the-conjugation.html), for the general theory over a sesqualgebra.
