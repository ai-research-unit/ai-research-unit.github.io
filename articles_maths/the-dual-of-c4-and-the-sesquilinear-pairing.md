# __The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing__

## Introduction

This article treats the dual space of the complex four-dimensional space: the dual basis, the evaluation pairing, the annihilator and the duality of subspaces, the conjugate dual, the three identifications of the space with its dual supplied by the Hermitian form, the bilinear form and an alternating form, the transpose of an operator, and the sesquilinear pairing.

The space and the element are *The Complex Four-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the general sesquilinear theory is *The Sesquilinear Forms on $\mathbb{C}^4$*; the antilinear maps and the conjugate dual are *The Antilinear Maps on $\mathbb{C}^4$*. The subspaces and the annihilator are *The Subspaces of $\mathbb{C}^4$*; the general theory of dual spaces is *The Dual Space* and *The Conjugate Dual*.

**The point of the article is the difference between the canonical pairing and the non-canonical isomorphisms.** The space and its dual are paired canonically by evaluation; **there is no canonical isomorphism between them**. An isomorphism requires a nondegenerate form, and the three forming families give three different isomorphisms: the Hermitian form gives a conjugate-linear one, the bilinear form a complex-linear symmetric one, and an alternating form a complex-linear skew one.

## The Dual Space and the Dual Basis

**The dual space has complex dimension $4$ and real dimension $8$; the coordinate functionals are the dual basis, and the evaluation is the canonical pairing.**

**Definition.** The **dual space** is
$$
V^{*}=\operatorname{Hom}_{\mathbb{C}}(\mathbb{C}^4,\mathbb{C}),
$$
with the pointwise sum and scalar multiplication. The **evaluation pairing** is
$$
\langle\cdot,\cdot\rangle:V^{*}\times V\longrightarrow\mathbb{C},\qquad \langle\ell,Q\rangle=\ell(Q),
$$
complex-bilinear in the two arguments.

**Proposition (the dual basis).** Let $e_\mu$, $\mu\in\{t,x,y,z\}$, be the complex basis. The **dual basis** is the family $\ell^{\mu}\in V^{*}$ defined by
$$
\ell^{\mu}(e_\nu)=\delta^{\mu}_{\nu},
$$
that is $\ell^{t},\ell^{x},\ell^{y},\ell^{z}$ are the coordinate functionals $Q\mapsto Q_t,Q_x,Q_y,Q_z$. The family is a basis of $V^{*}$, so $\dim_{\mathbb{C}}V^{*}=4$ and $\dim_{\mathbb{R}}V^{*}=8$.

*Proof.* Every $\ell\in V^{*}$ is $\ell=\sum_\mu\ell(e_\mu)\ell^{\mu}$, since both sides agree on the basis; the four functionals are independent because $\ell^{\mu}(e_\nu)=\delta^{\mu}_\nu$. The dimension is the same as that of $V$.

**Proposition (the coordinate expression).** Every $\ell\in V^{*}$ is
$$
\ell(Q)=\sum_\mu\ell_\mu Q_\mu,\qquad \ell_\mu=\ell(e_\mu),
$$
and $Q=\sum_\mu\langle\ell^\mu,Q\rangle e_\mu$. The evaluation pairing identifies $V^{*}$ with the space of linear forms and gives the bijection $V^{*}\cong\operatorname{Hom}_{\mathbb{C}}(V,\mathbb{C})$.

*Proof.* The first formula is the expansion of $\ell$ in the dual basis; the second is the expansion of $Q$ in the basis with the coefficients read by the coordinate functionals. The identification is the definition.

**Proposition (the dual of a map).** For a complex-linear $A:V\to V$, the **dual map** (or transpose) $A^{*}:V^{*}\to V^{*}$ is defined by
$$
\langle A^{*}\ell,Q\rangle=\langle\ell,AQ\rangle
$$
for all $\ell,Q$. In the dual basis the matrix of $A^{*}$ is the transpose of the matrix of $A$.

*Proof.* With $A(e_\nu)=\sum_\mu A_{\mu\nu}e_\mu$, $(A^{*}\ell)(e_\nu)=\ell(Ae_\nu)=\sum_\mu A_{\mu\nu}\ell(e_\mu)$, so the matrix entries are $(A^{*})_{\nu\mu}=A_{\mu\nu}$, that is the transpose. The dual map is contravariant: $(AB)^{*}=B^{*}A^{*}$.

**Proposition (the double dual).** The evaluation map
$$
\iota:V\longrightarrow V^{**},\qquad \iota(Q)(\ell)=\ell(Q),
$$
is a canonical isomorphism, natural in $V$; under it the double dual basis is the original basis.

*Proof.* The map is linear and injective because a nonzero $Q$ is separated from zero by some coordinate functional; both spaces have dimension $4$, so it is an isomorphism. It uses only the evaluation and no form.

**Remark (no canonical isomorphism $V\cong V^{*}$).** The space and its dual have the same dimension, so they are abstractly isomorphic, **but the evaluation gives $V\cong V^{**}$ and not $V\cong V^{*}$**: identifying $V$ with $V^{*}$ requires an extra datum, a nondegenerate form. Different forms give different identifications, and they do not agree.

## The Annihilator and the Duality of Subspaces

**The annihilator of a subspace has dimension $4-\dim W$, reverses the inclusions, and is a bijection between $k$-subspaces and $(4-k)$-subspaces.**

**Definition.** For a subspace $W\subset V$, the **annihilator** is
$$
W^{\circ}=\{\ell\in V^{*}:\ell(Q)=0\text{ for all }Q\in W\}.
$$

**Theorem (the dimension formula).** For every subspace $W$,
$$
\dim_{\mathbb{C}}W+\dim_{\mathbb{C}}W^{\circ}=4,\qquad W^{\circ\circ}=W
$$
under the identification $V^{**}=V$.

*Proof.* Choose a basis of $W$ and extend it to a basis of $V$; the dual basis of the extension has exactly $4-\dim W$ elements that vanish on $W$, and they are a basis of $W^{\circ}$. The double annihilator has the same dimension as $W$ and contains it, hence equals it.

**Corollary (the duality of subspaces).** The annihilator is an inclusion-reversing bijection between the $k$-dimensional subspaces and the $(4-k)$-dimensional subspaces. In particular it bijects the complex lines with the complex hyperplanes, the planes with the planes, and preserves the lattice structure in the sense that
$$
(W_1+W_2)^{\circ}=W_1^{\circ}\cap W_2^{\circ},\qquad (W_1\cap W_2)^{\circ}=W_1^{\circ}+W_2^{\circ}.
$$

*Proof.* The dimension formula gives the reversal of dimensions; the two lattice identities follow by duality from the corresponding identities for the intersection and the sum of subspaces. The containment $W\subset W'$ implies $W'^{\circ}\subset W^{\circ}$ directly from the definition.

**Remark (the projective dual).** The lines of $\mathbb{CP}^3$ correspond to the hyperplanes, and the projective space of the dual, $\mathbb{P}(V^{*})\cong\mathbb{CP}^3$, is the space of hyperplanes. **A point of the dual space is a hyperplane in the primal space**, and the incidence is the evaluation $\ell(v)=0$. The subspace and flag theory is *The Subspaces of $\mathbb{C}^4$*.

## The Conjugate Dual and the Three Identifications

**The Hermitian form gives a conjugate-linear isomorphism $V\to V^{*}$, the bilinear form a complex-linear symmetric one, and a nondegenerate alternating form a complex-linear skew one.**

**Definition.** The **conjugate vector space** $\bar V$ is the abelian group $V$ with the scalar multiplication $\lambda\cdot Q=\bar\lambda Q$. The **conjugate dual** is
$$
\bar V^{*}=\operatorname{Hom}_{\mathbb{C}}(\bar V,\mathbb{C}),
$$
the space of conjugate-linear functionals on $V$. It has complex dimension $4$.

**Proposition (the conjugate dual is a dual).** The space $\bar V^{*}$ is the dual of $\bar V$; the coefficient conjugation $c:V\to\bar V$ is conjugate-linear and bijective, and it identifies the complex-linear functionals on $\bar V$ with the conjugate-linear functionals on $V$. Hence $\dim_{\mathbb{C}}\bar V^{*}=4$, with basis the conjugate-linear coordinate functionals $\bar\ell^{\mu}(Q)=\bar Q_\mu$, $\mu\in\{t,x,y,z\}$.

*Proof.* A complex-linear functional on $\bar V$ composed with $c$ is conjugate-linear on $V$: $(\ell\circ c)(\lambda Q)=\ell(\bar\lambda c(Q))=\bar\lambda\ell(c(Q))$. Conversely a conjugate-linear functional $f$ on $V$ gives the complex-linear functional $f\circ c$ on $\bar V$. The correspondence is a bijection, so the dimension is $4$. The functionals $\bar\ell^\mu$ are independent: if $\sum a_\mu\bar Q_\mu=0$ for all $Q$, evaluating on $e_\nu$ gives $a_\nu=0$; and they span because every $f$ is $f=\sum_\mu f(e_\mu)\bar\ell^{\mu}$.

*Proof of the last formula.* For a conjugate-linear $f$, $f(Q)=f(\sum_\mu Q_\mu e_\mu)=\sum_\mu\bar Q_\mu f(e_\mu)$.

**Theorem (the Hermitian identification).** The standard Hermitian form $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$ gives the conjugate-linear isomorphism
$$
\Phi_H:V\longrightarrow V^{*},\qquad \Phi_H(Q)(R)=H(R,Q)=\sum_\mu R_\mu\bar Q_\mu,
$$
whose inverse sends the functional $\ell$ to the vector with coordinates $\overline{\ell_\mu}$; in the dual basis,
$$
\Phi_H(Q)=\sum_\mu\bar Q_\mu\,\ell^{\mu}.
$$
The form $H$ thus identifies $V$ with $V^{*}$ conjugate-linearly, equivalently $\bar V$ with $V^{*}$ complex-linearly.

*Proof.* The coordinates of the functional $R\mapsto H(R,Q)$ are its values on $e_\mu$, that is $H(e_\mu,Q)=\bar Q_\mu$; the map is conjugate-linear because $Q_\mu\mapsto\bar Q_\mu$ is conjugate-linear in $Q$, and it is bijective because $\bar{(\cdot)}$ is an involution. The identification $\bar V\cong V^{*}$ is the same map precomposed with $c$.

**Proposition (the bilinear identification).** The standard bilinear form $B(Q,R)=\sum_\mu Q_\mu R_\mu$ gives the complex-linear isomorphism
$$
\Phi_B:V\longrightarrow V^{*},\qquad \Phi_B(Q)(R)=B(Q,R)=\sum_\mu Q_\mu R_\mu,
$$
whose matrix in the dual basis is the identity; in coordinates $\Phi_B(Q)=\sum_\mu Q_\mu\ell^{\mu}$. The identification is symmetric: the pairing $\langle\Phi_B(Q),R\rangle=B(Q,R)$ is symmetric in $Q,R$, and $\Phi_B$ is its own transpose under the evaluation.

*Proof.* The functional $R\mapsto B(Q,R)$ has coordinates $Q_\mu$; the map is linear in $Q$ and its matrix is $I_4$, hence bijective. Symmetry is the symmetry of $B$.

**Proposition (the symplectic identification).** Let $\omega$ be a nondegenerate alternating form, with skew-symmetric matrix $\Omega$. The map
$$
\Phi_\omega:V\longrightarrow V^{*},\qquad \Phi_\omega(Q)(R)=\omega(Q,R),
$$
is a complex-linear isomorphism, and in coordinates $\Phi_\omega(Q)=Q^{\mathsf T}\Omega$. Its inverse has matrix $\Omega^{-1}$, which is skew-symmetric; the bilinear pairing $\langle\Phi_\omega(Q),R\rangle=\omega(Q,R)$ is alternating. The identifications $\Phi_\omega$ and $\Phi_{-\omega}$ differ by the sign, and $\Phi_\omega$ is the transpose of $\Phi_\omega^{-1}$ with a sign.

*Proof.* The map is linear in $Q$ because $\omega$ is bilinear; it is bijective because $\omega$ is nondegenerate. The matrix of the form is skew-symmetric, and the inverse of a skew-symmetric invertible matrix is skew-symmetric. The alternating property is $\omega(Q,Q)=0$.

**Remark (the adjoint is the dual map transported by $H$).** The Hermitian adjoint $A^{\dagger}$ of *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$* is the dual map transported by the Hermitian identification:
$$
A^{\dagger}=\Phi_H^{-1}\circ A^{*}\circ\Phi_H,
$$
which gives $A^{\dagger}=\bar A^{\mathsf T}$ in the basis. **The transpose $A^{\mathsf T}$ is the matrix of the dual map $A^{*}$, and the adjoint is the conjugate transpose**; the two are distinct, and the dagger is the adjoint of an operator and never of an element.

*Proof.* For all $Q,R$, the adjoint identity is $H(AQ,R)=H(Q,A^{\dagger}R)$. Conjugating and exchanging the two slots in the Hermitian form gives $H(R,AQ)=H(A^{\dagger}R,Q)$; that is, $\Phi_H(Q)(AR)=\Phi_H(A^{\dagger}Q)(R)$ for all $R$, so $A^{*}\Phi_H(Q)=\Phi_H(A^{\dagger}Q)$. Hence $A^{\dagger}=\Phi_H^{-1}\circ A^{*}\circ\Phi_H$. In matrices, $\Phi_H$ is the componentwise conjugation and $A^{*}$ is the transpose, so the composite is the conjugate transpose $\bar A^{\mathsf T}$.

**Remark (the B-transpose).** The bilinear form gives a second transpose: $A^{t}$ defined by $B(AQ,R)=B(Q,A^{t}R)$. In the standard basis this is the usual transpose $A^{\mathsf T}$, because $B$ has matrix $I_4$. For a general nondegenerate bilinear form with matrix $G$ the transpose is $G^{-1}A^{\mathsf T}G$. The Hermitian and the bilinear transposes agree with the conjugate transpose and the transpose in the standard basis.

## The Sesquilinear Pairing

**A sesquilinear form is a pairing with the dual: the map $V\to V^{*}$ that it defines is conjugate-linear, and nondegeneracy is bijectivity.**

**Theorem (the sesquilinear pairing).** Let $S$ be a sesquilinear form, linear in the first slot and conjugate-linear in the second. The map
$$
\Phi_S:V\longrightarrow V^{*},\qquad \Phi_S(Q)(R)=S(R,Q),
$$
is conjugate-linear, and $S\mapsto\Phi_S$ is a bijection between the sesquilinear forms and the conjugate-linear maps $V\to V^{*}$. The form is nondegenerate exactly when $\Phi_S$ is bijective. In matrices, if $S(R,Q)=R^{\mathsf T}G\bar Q$, then the coordinates of $\Phi_S(Q)$ in the dual basis are $(G\bar Q)_\mu=\sum_\nu G_{\mu\nu}\bar Q_\nu$, that is $\Phi_S(Q)=\sum_{\mu,\nu}G_{\mu\nu}\bar Q_\nu\,\ell^{\mu}$.

*Proof.* For fixed $Q$, the map $R\mapsto S(R,Q)$ is linear in $R$, so it is an element of $V^{*}$; in $Q$, $S(R,\lambda Q)=\bar\lambda S(R,Q)$, so $\Phi_S$ is conjugate-linear. The inverse sends a conjugate-linear $\Phi:V\to V^{*}$ to the form $S(R,Q)=\Phi(Q)(R)$, which is linear in $R$ and conjugate-linear in $Q$. Nondegeneracy is the vanishing of the radical; the kernel of $\Phi_S$ is the right radical $\{Q:S(R,Q)=0\ \forall R\}$, and the left radical is the kernel of the complex-linear map $Q\mapsto S(Q,\cdot)$ into $\bar V^{*}$. The radicals have equal dimension, so the form is nondegenerate exactly when $\Phi_S$ is injective, hence bijective. The matrix formula is the coefficient computation $S(R,Q)=\sum_{\mu,\nu}R_\mu G_{\mu\nu}\bar Q_\nu$, whose coefficient of $R_\mu$ is $\sum_\nu G_{\mu\nu}\bar Q_\nu$.

**Remark (the pairing and the form are the same datum).** **A sesquilinear form is not a product and does not multiply two elements**; it is a pairing $V\times V\to\mathbb{C}$, and through the dual it is the same thing as a conjugate-linear map $V\to V^{*}$. The three identifications $\Phi_H$, $\Phi_B$, $\Phi_\omega$ are the three special cases in which the form is Hermitian, symmetric or alternating.

**Remark (the conjugate dual and the pairing).** The evaluation pairing $V^{*}\times V\to\mathbb{C}$ is complex-bilinear; the conjugate dual $\bar V^{*}$ pairs with $V$ by a sesquilinear pairing $\bar\ell^{\mu}$ against $e_\nu$ with $\bar\ell^{\mu}(e_\nu)=\delta^\mu_\nu$ but conjugate-linear in the vector. The standard Hermitian form identifies $V$ with $V^{*}$ and $\bar V$ with $V^{*}$; both readings are the same map and differ only in which scalar structure is kept.

## Summary

- $V^{*}$ has complex dimension $4$, with dual basis $\ell^\mu$; the evaluation pairing is canonical and bilinear; $V\cong V^{**}$ canonically.
- The annihilator satisfies $\dim W+\dim W^{\circ}=4$, $W^{\circ\circ}=W$, and reverses inclusions; it bijects $k$-subspaces with $(4-k)$-subspaces.
- There is no canonical isomorphism $V\cong V^{*}$: the evaluation gives $V\cong V^{**}$; a nondegenerate form is needed for $V\cong V^{*}$.
- The Hermitian form $H$ gives a conjugate-linear isomorphism $\Phi_H:V\to V^{*}$, $Q\mapsto(R\mapsto H(R,Q))$; the bilinear form $B$ gives a complex-linear symmetric one; a nondegenerate alternating form gives a complex-linear skew one.
- The dual map $A^{*}$ has matrix $A^{\mathsf T}$; the Hermitian adjoint is $A^{\dagger}=\Phi_H^{-1}A^{*}\Phi_H=\bar A^{\mathsf T}$; the bilinear transpose is $A^{\mathsf T}$ in the standard basis.
- A sesquilinear form is a conjugate-linear map $V\to V^{*}$; it is nondegenerate exactly when the map is bijective.

## Summary of Notation

| symbol | meaning |
|---|---|
| $V^{*}=\operatorname{Hom}_{\mathbb{C}}(V,\mathbb{C})$ | the dual space |
| $\ell^{\mu}$ | the dual basis, $\ell^{\mu}(e_\nu)=\delta^{\mu}_{\nu}$ |
| $\langle\ell,Q\rangle=\ell(Q)$ | the evaluation pairing |
| $W^{\circ}$ | the annihilator |
| $\bar V^{*}$ | the conjugate dual |
| $\Phi_H(Q)(R)=H(R,Q)$ | the conjugate-linear Hermitian identification |
| $\Phi_B(Q)(R)=B(Q,R)$ | the complex-linear bilinear identification |
| $\Phi_\omega(Q)(R)=\omega(Q,R)$ | the symplectic identification |
| $A^{*}$, $A^{\mathsf T}$, $A^{\dagger}$ | the dual map, the transpose, the adjoint |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Subspaces of $\mathbb{C}^4$](the-subspaces-of-c4.html), for the annihilator and the duality of subspaces.
- [The Sesquilinear Forms on $\mathbb{C}^4$](the-sesquilinear-forms-on-c4.html), for the forms and the inertia.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the three coordinate forms.
- [The Antilinear Maps on $\mathbb{C}^4$](the-antilinear-maps-on-c4.html), for the conjugate dual.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^4$](the-adjoint-and-the-spectral-theorem-on-c4.html), for the adjoint and the transpose.
