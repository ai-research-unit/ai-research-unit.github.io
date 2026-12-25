# __Invariant Forms and the Casimir of a Material Lie Algebra__

## Introduction

**An invariant symmetric bilinear form on a material Lie algebra is a bilinear form $B$ with $B([x,y],z)=B(x,[y,z])$; for the finite-dimensional reductive material algebras the space of such forms is one-dimensional on each simple ideal, arbitrary on the centre, and zero on the cross terms, so the space is two-dimensional for $\mathfrak u(2)$ and spanned by $\operatorname{tr}(XY)$ and $\operatorname{tr}X\operatorname{tr}Y$.** The Killing form is one particular element of this space, the degenerate one; the trace form is another, the nondegenerate positive one; and the Casimir element attached to a nondegenerate invariant form depends on the choice of the form exactly through the centre. This article defines the invariant forms, computes them for the classical material algebras and in detail for $\mathfrak u(2)$ and $\mathbb B_{\Phi}$, constructs the Casimir element from a nondegenerate invariant form, computes its eigenvalue on the irreducible representations labelled by spin and central charge, and compares the forms $N$ and $H$ of material theory with the invariant forms.

The Lie algebra and its Killing form are [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html) and [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html); the general Casimir is [The Casimir Operator and the Involution](the-casimir-operator-and-the-involution.html) and [Universal Enveloping Algebras](universal-enveloping-algebras.html); the material quadratic forms $N,H$ are [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html); the representations are [The Finite-Dimensional Representations of a Material Lie Algebra](the-finite-dimensional-representations-of-a-material-lie-algebra.html).

**Conventions.** $\mathfrak g^{-}=(A^{-},[\ ,\ ])$ is finite-dimensional over $k=\mathbb R$ or $\mathbb C$; a **symmetric bilinear form** is a $k$-bilinear map $B:\mathfrak g^{-}\times\mathfrak g^{-}\to k$ with $B(x,y)=B(y,x)$; it is **invariant** when $B([x,y],z)=B(x,[y,z])$ for all $x,y,z$. In the complex case the real-valued forms on a real form are the restrictions, and the trace $\operatorname{tr}$ is the matrix trace in the defining representation. The biquaternion instance is $A=\mathbb B$, ${}^{*}$, $\mathbb B_{\Phi}=A^{-}$, with coordinates $\tilde Q=iq'_te_t+\vec q$ of $A^{-}$ and the basis $(ie_t,e_x,e_y,e_z)$.

## Invariant Symmetric Bilinear Forms

**Definition.** Let $\mathfrak g$ be a finite-dimensional Lie algebra over $k$. The space of invariant symmetric bilinear forms is
$$
\operatorname{Sym}^{2}(\mathfrak g)^{*\,\mathfrak g}
=\{B:\mathfrak g\times\mathfrak g\to k:\ B(x,y)=B(y,x),\ B([x,y],z)=B(x,[y,z])\}.
$$

**Theorem (the reductive case).** Let $\mathfrak g=\mathfrak s\oplus\mathfrak z$ with $\mathfrak s$ semisimple and $\mathfrak z$ abelian, over a field of characteristic zero. Then every invariant symmetric bilinear form $B$ satisfies
$$
B(\mathfrak s,\mathfrak z)=0,\qquad
B|_{\mathfrak s}\ \text{is invariant and symmetric},\qquad
B|_{\mathfrak z}\ \text{is arbitrary symmetric}.
$$
Hence
$$
\operatorname{Sym}^{2}(\mathfrak g)^{*\,\mathfrak g}
=\left(\bigoplus_{i=1}^{r}\operatorname{Sym}^{2}(\mathfrak s_i)^{*\,\mathfrak s_i}\right)\oplus\operatorname{Sym}^{2}(\mathfrak z)^{*},
$$
of dimension $r+\frac{d(d+1)}{2}$, where $\mathfrak s=\mathfrak s_1\oplus\cdots\oplus\mathfrak s_r$ is the decomposition into simple ideals and $d=\dim\mathfrak z$. On each simple ideal the invariant symmetric forms are one-dimensional, spanned by the restriction of the Killing form.

*Proof.* For $z\in\mathfrak z$ and $x,y\in\mathfrak g$, invariance gives $B([x,y],z)=B(x,[y,z])=0$, so $B$ vanishes on $[\mathfrak g,\mathfrak g]\times\mathfrak z$. Since $\mathfrak s=[\mathfrak s,\mathfrak s]\subseteq[\mathfrak g,\mathfrak g]$, the cross term $B(\mathfrak s,\mathfrak z)$ vanishes. The restriction of an invariant form to an ideal is invariant, and the restriction to the centre has no invariance constraint because the centre acts trivially. On a simple ideal the invariant symmetric forms are the multiples of the Killing form: the map $B\mapsto$ the symmetric operator $T_B$ defined by $B(x,y)=K(T_Bx,y)$ is a homomorphism of $\mathfrak s$-modules, and the module of symmetric endomorphisms of a simple Lie algebra is one-dimensional (Schur's lemma applied to the adjoint module, whose endomorphism ring is $k$).

**Corollary (the classical material algebras).** For $\mathfrak u(n)=\mathfrak{su}(n)\oplus\mathfrak u(1)$ with $n\ge2$, the invariant symmetric forms form a two-dimensional space, spanned by $\operatorname{tr}(XY)$ and $\operatorname{tr}X\operatorname{tr}Y$. For $\mathfrak{so}(n)$ with $n\ge3$, $\mathfrak{sp}(n)$, $\mathfrak{sp}(2m,\mathbb R)$ and $\mathfrak{sl}_2(\mathbb R)$ the space is one-dimensional, spanned by the Killing form. For $\mathfrak{so}(2)$ and for any abelian material sector the space is all symmetric forms on the abelian algebra.

*Proof.* The number of simple ideals and the dimension of the centre are read from [The Material Lie Algebras of the Classical Associative Algebras](the-material-lie-algebras-of-the-classical-associative-algebras.html). For $\mathfrak u(n)$ the semisimple part $\mathfrak{su}(n)$ is simple and the centre has dimension $1$, so $r=1$ and $\frac{d(d+1)}{2}=1$, total $2$; the two displayed forms are invariant because the trace is cyclic, and $B_T(x,y)=\operatorname{tr}(x)\operatorname{tr}(y)$ is invariant because $\operatorname{tr}([x,y])=0$. For the simple cases $r=1$, $d=0$.

**Proposition (invariance of the trace forms).** On any associative algebra with involution the forms
$$
T_1(x,y)=\operatorname{tr}(xy),\qquad T_2(x,y)=\operatorname{tr}(x)\operatorname{tr}(y)
$$
are symmetric and invariant under the commutator bracket.

*Proof.* Symmetry is the symmetry of the trace: $\operatorname{tr}(xy)=\operatorname{tr}(yx)$. Invariance: $\operatorname{tr}([x,y]z)=\operatorname{tr}(xyz-yxz)=\operatorname{tr}(xyz)-\operatorname{tr}(yxz)=\operatorname{tr}(xyz)-\operatorname{tr}(xzy)=\operatorname{tr}(x(yz-zy))=\operatorname{tr}(x[y,z])$, and $\operatorname{tr}([x,y])\operatorname{tr}(z)=0=\operatorname{tr}(x)\operatorname{tr}([y,z])$.

## The Forms of $\mathfrak u(2)$ and the Biquaternion Instance

**Theorem (the two-dimensional space).** On $\mathfrak u(2)$ every invariant symmetric bilinear form is
$$
B_{a,b}(X,Y)=a\operatorname{tr}(XY)+b\operatorname{tr}X\operatorname{tr}Y,
\qquad a,b\in\mathbb R,
$$
and $B_{a,b}$ is nondegenerate exactly when $a\neq0$ and $a+2b\neq0$.

*Proof.* By the reductive theorem the space is two-dimensional and spanned by the two trace forms. Evaluating on the basis $(ie_t,e_x,e_y,e_z)$: $B_{a,b}(e_x,e_x)=-2a$, $B_{a,b}(e_x,e_y)=0$, $B_{a,b}(ie_t,e_x)=0$ and $B_{a,b}(ie_t,ie_t)=a\operatorname{tr}(-I)+b(2i)^{2}=-2a-4b$. The matrix of $B_{a,b}$ in this basis is diagonal with entries $(-2a-4b,-2a,-2a,-2a)$, so it is nondegenerate exactly when $-2a\neq0$ and $-2a-4b\neq0$, that is $a\neq0$ and $a+2b\neq0$.

**Corollary (the Killing form and the trace forms).** The Killing form of $\mathfrak u(2)$ is
$$
K=B_{4,-2}=4\operatorname{tr}(XY)-2\operatorname{tr}X\operatorname{tr}Y,
$$
which is degenerate because $a+2b=4-4=0$; its radical is the centre $\mathbb R(ie_t)$. The form $B_{1,0}=\operatorname{tr}(XY)$ is negative definite, the form $B_{H}:=B_{-1/2,0}=-\tfrac12\operatorname{tr}(XY)$ is positive definite and nondegenerate, and the form $B_{N}:=B_{-1/2,1/2}=-\tfrac12\operatorname{tr}(XY)+\tfrac12\operatorname{tr}X\operatorname{tr}Y$ is indefinite and nondegenerate.

*Proof.* The formula for the Killing form of $\mathfrak u(n)$ is $K=2n\operatorname{tr}(XY)-2\operatorname{tr}X\operatorname{tr}Y$; at $n=2$ this is $B_{4,-2}$. On the basis $(ie_t,e_x,e_y,e_z)$ one computes $K(e_x,e_x)=K(e_y,e_y)=K(e_z,e_z)=4\operatorname{tr}(e_x^{2})=-8$ and $K(ie_t,\cdot)=0$, so the radical is the line $\mathbb R(ie_t)$. For $X=iH$ with $H$ Hermitian, $\operatorname{tr}(X^{2})=-\operatorname{tr}(H^{2})<0$ for $H\neq0$, so $\operatorname{tr}(XY)$ is negative definite and $B_{H}$ is positive definite. For $B_{N}$ the values on the basis are $B_{N}(ie_t,ie_t)=-1$ and $B_{N}(e_x,e_x)=B_{N}(e_y,e_y)=B_{N}(e_z,e_z)=1$, so the signature is $(3,1)$, indefinite and nondegenerate.

**Theorem (the biquaternion instance).** For $A=\mathbb B$ and $X,Y\in\mathbb B_{\Phi}\cong\mathfrak u(2)$, the biquaternion forms of [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html) have polar forms
$$
b_H(X,Y)=-\tfrac12\operatorname{tr}(XY)=B_{H}(X,Y),
\qquad
b_N(X,Y)=-\tfrac12\operatorname{tr}(XY)+\tfrac12\operatorname{tr}X\operatorname{tr}Y=B_{N}(X,Y).
$$
Both are invariant symmetric forms, and the Killing form of the sector is
$$
K=-4\,(B_{H}+B_{N}).
$$

*Proof.* Write $X=\mathsf M_2(\tilde Q)=iq'_tI-\sum_kq_k(i\sigma_k)=i(q'_tI-\vec q\cdot\vec\sigma)$ and similarly for $Y$. Since $\operatorname{tr}(\sigma_j\sigma_k)=2\delta_{jk}$ and $\operatorname{tr}(\sigma_j)=0$, one gets $\operatorname{tr}(XY)=2(q'_tr'_t-\vec q\cdot\vec r)$ and $\operatorname{tr}X\operatorname{tr}Y=-4q'_tr'_t$. Hence
$$
-\tfrac12\operatorname{tr}(XY)=-q'_tr'_t+\vec q\cdot\vec r,\qquad
\tfrac12\operatorname{tr}X\operatorname{tr}Y=-2q'_tr'_t,
$$
whose diagonal values are $H(\tilde Q)=q'_t{}^{2}+|\vec q|^{2}$ and $N(\tilde Q)=-q'_t{}^{2}+|\vec q|^{2}$; their polar forms are the displayed $B_{H}$ and $B_{N}$. The invariance is the invariance of the two trace forms. The identity $K=-4(B_{H}+B_{N})$ is checked by
$$
-4\Bigl(-\tfrac12\operatorname{tr}(XY)-\tfrac12\operatorname{tr}(XY)+\tfrac12\operatorname{tr}X\operatorname{tr}Y\Bigr)
=4\operatorname{tr}(XY)-2\operatorname{tr}X\operatorname{tr}Y=K.
$$

**Remark (what the comparison does and does not say).** In general the forms $N$ and $H$ are quadratic forms carried by the algebra and its product, not forms constructed from the commutator bracket; they are not invariant by definition, and whether their polar forms are invariant is a question about the instance. In the biquaternion instance both polar forms are invariant, because the invariant-form space of $\mathfrak u(2)$ is two-dimensional and the two polar forms are explicit linear combinations of $B_{H}$ and $B_{N}$ displayed above; the comparison is an instance check, not a general identity. The general theory of $N$ and $H$ is [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html).

## The Casimir Element of a Material Lie Algebra

**Definition.** Let $\mathfrak g$ be a finite-dimensional Lie algebra and $B$ a nondegenerate invariant symmetric bilinear form. Choose bases $(X_i)$ and $(X^{j})$ of $\mathfrak g$ with $B(X_i,X^{j})=\delta_i^{j}$. The **Casimir element** is
$$
C_{B}=\sum_{i=1}^{n}X_iX^{i}\in \mathrm{U}(\mathfrak g),
$$
where $\mathrm{U}(\mathfrak g)$ is the universal enveloping algebra.

**Theorem (basicity and centrality).** The element $C_{B}$ is independent of the choice of dual bases and lies in the centre of $\mathrm{U}(\mathfrak g)$.

*Proof.* Independence: if $\widetilde X^{j}$ is another dual basis, then $X^{j}-\widetilde X^{j}=\sum_k B(X^{j}-\widetilde X^{j},X_k)X^{k}=\sum_k(B(X^{j},X_k)-B(\widetilde X^{j},X_k))X^{k}=\sum_k(\delta^{j}{}_{k}-\delta^{j}{}_{k})X^{k}=0$, so the dual basis is unique. Centrality: expand $[x,\sum_iX_iX^{i}]=\sum_i([x,X_i]X^{i}+X_i[x,X^{i}])$. The operator $\operatorname{ad}_x$ is skew for $B$ because $B([x,u],v)=B(x,[u,v])=-B(u,[x,v])$. Expanding $[x,X_i]$ and $[x,X^{i}]$ in the dual bases with the coefficients $B([x,X_i],X_k)$ and $B([x,X^{i}],X^k)$, and using the skew-adjointness to move $\operatorname{ad}_x$ from one dual basis to the other, the two sums cancel term by term. The computation is the one of [The Casimir Operator and the Involution](the-casimir-operator-and-the-involution.html).

**Proposition (the eigenvalue on an irreducible module).** Let $V$ be a finite-dimensional irreducible $\mathfrak g$-module. Then the central element $C_{B}$ acts on $V$ by a scalar $\lambda_{B}(V)$.

*Proof.* By the centrality, $C_{B}$ is a $\mathfrak g$-module endomorphism of $V$; by Schur's lemma over an algebraically closed field it acts by a scalar.

**Proposition (the reductive decomposition).** For $\mathfrak g=\mathfrak s\oplus\mathfrak z$ with $\mathfrak s$ semisimple and $\mathfrak z$ abelian, and a nondegenerate invariant form $B=B_{\mathfrak s}\oplus B_{\mathfrak z}$, one has
$$
C_{B}=C_{B_{\mathfrak s}}+C_{B_{\mathfrak z}},\qquad
C_{B_{\mathfrak s}}=\sum_i X_iX^{i},\qquad
C_{B_{\mathfrak z}}=\sum_a Z_aZ^{a},
$$
and on an irreducible module with highest weight $\lambda$ and central character $\mu\in\mathfrak z^{*}$,
$$
\lambda_{B}(V)=\langle\lambda,\lambda+2\rho\rangle_{B_{\mathfrak s}}+\langle\mu,\mu\rangle_{B_{\mathfrak z}},
$$
where $\langle\ ,\ \rangle_{B_{\mathfrak s}}$ is the inner product induced by $B_{\mathfrak s}$ on $\mathfrak s^{*}$ and $\langle\ ,\ \rangle_{B_{\mathfrak z}}$ the inner product induced by $B_{\mathfrak z}$ on $\mathfrak z^{*}$.

*Proof.* The dual basis of a direct sum orthogonal for $B$ is the union of the dual bases, so $C_{B}=C_{B_{\mathfrak s}}+C_{B_{\mathfrak z}}$. On the semisimple part the eigenvalue is the standard formula of [Representations of Lie Algebras](representations-of-lie-algebras.html), §*The Casimir Element*; on the abelian centre the element $\sum_aZ_aZ^a$ acts by the quadratic form $B_{\mathfrak z}^{-1}(\mu,\mu)$ because $Z_a$ acts by $\mu(Z_a)$.

**Theorem (the Casimir of $\mathfrak u(2)$).** Let $B_{H}=-\tfrac12\operatorname{tr}(XY)$. The basis $(ie_t,e_x,e_y,e_z)$ is orthonormal for $B_{H}$, so the dual basis is itself and
$$
C_{H}=(ie_t)^{2}+e_x^{2}+e_y^{2}+e_z^{2}.
$$
On the irreducible representation of $\mathfrak u(2)$ with spin $j\in\tfrac12\mathbb Z_{\ge0}$ and central charge $q$ (the generator $ie_t$ acts by $iq$), the element $C_{H}$ acts by
$$
-4j(j+1)-q^{2}.
$$
On the defining representation $(j,q)=(\tfrac12,1)$ it acts by $-4$. For the form $-\operatorname{tr}(XY)=2B_{H}$ the element $C_{-\operatorname{tr}}$ is half of $C_{H}$ and acts by $-2j(j+1)-q^{2}/2$, that is by $-2$ on the defining representation.

*Proof.* The values $B_{H}(ie_t,ie_t)=\tfrac12\operatorname{tr}(I)=1$ and $B_{H}(e_x,e_x)=-\tfrac12\operatorname{tr}(e_x^{2})=1$ show that the basis is orthonormal. In the spin-$j$ representation the three elements $e_x,e_y,e_z$ act by $-2iJ_x,-2iJ_y,-2iJ_z$ with $J$ the standard angular momentum satisfying $[J_x,J_y]=iJ_z$ and $\sum J_k^{2}=j(j+1)$; hence
$$
e_x^{2}+e_y^{2}+e_z^{2}\ \text{acts by}\ -4\sum_kJ_k^{2}=-4j(j+1).
$$
The central element $ie_t$ acts by $iq$, so $(ie_t)^{2}$ acts by $(iq)^{2}=-q^{2}$. The sum is $-4j(j+1)-q^{2}$; at $(\tfrac12,1)$ it is $-4\cdot\tfrac34-1=-4$. Scaling $B$ by $2$ divides the dual-basis element by $2$ and hence divides the Casimir by $2$.

**Remark (the meaning of the normalisation).** The invariant forms on the semisimple part $\mathfrak{su}(2)$ are one-dimensional, so the Casimir of $\mathfrak{su}(2)$ is canonical up to a scalar; the scalar is fixed only by a choice of invariant form, and the trace form of a chosen representation supplies the standard choice. On the centre $\mathfrak u(1)$ every symmetric form is invariant, so the central part of the Casimir is not canonical: the form $B_{H}$ gives the central contribution $-q^{2}$, the form $-\operatorname{tr}$ gives $-q^{2}/2$, and a rescaling of the central generator changes it again. The Killing form cannot serve, because it vanishes on the centre and is degenerate; the nondegenerate forms are the trace forms.

**Remark (algebraic and representation-theoretic Casimirs).** In $\mathrm{U}(\mathfrak g)$ the element $C_{B}$ is central; in a finite-dimensional representation it acts by the scalar computed above; on the centre of the enveloping algebra the Casimir generates the quadratic part, and the higher central elements are built from the higher invariant symmetric tensors. The representation-theoretic reading of the label $(j,q)$ and of the Casimir eigenvalue is developed in [The Finite-Dimensional Representations of a Material Lie Algebra](the-finite-dimensional-representations-of-a-material-lie-algebra.html).

## Summary

An invariant symmetric bilinear form on a finite-dimensional reductive Lie algebra $\mathfrak g=\mathfrak s\oplus\mathfrak z$ vanishes on $\mathfrak s\times\mathfrak z$, is invariant on $\mathfrak s$ and arbitrary symmetric on $\mathfrak z$; the space has dimension $r+\frac{d(d+1)}{2}$ with $r$ the number of simple ideals and $d=\dim\mathfrak z$. For $\mathfrak u(n)$ with $n\ge2$ the space is two-dimensional, spanned by $\operatorname{tr}(XY)$ and $\operatorname{tr}X\operatorname{tr}Y$; $B_{a,b}$ is nondegenerate exactly when $a\neq0$ and $a+2b\neq0$. The Killing form is $B_{4,-2}$, degenerate with radical the centre; $B_{H}=-\tfrac12\operatorname{tr}(XY)$ is positive definite; the biquaternion forms $H$ and $N$ have polar forms $B_{H}$ and $B_{N}=-\tfrac12\operatorname{tr}(XY)+\tfrac12\operatorname{tr}X\operatorname{tr}Y$, both invariant in this instance, and $K=-4(B_{H}+B_{N})$. The Casimir element $C_{B}=\sum_iX_iX^{i}$ is independent of the dual bases and central; it acts on the irreducible $\mathfrak u(2)$-module of spin $j$ and central charge $q$ by $-4j(j+1)-q^{2}$ for $B_{H}$, and by half that for $-\operatorname{tr}$. The semisimple part fixes the Casimir up to a scalar; the centre leaves it arbitrary, and the Killing form cannot define it because it is degenerate.

## Summary of Notation

| symbol | meaning |
|---|---|
| $B_{a,b}=a\operatorname{tr}(XY)+b\operatorname{tr}X\operatorname{tr}Y$ | general invariant form on $\mathfrak u(2)$ |
| $B_{H}=-\tfrac12\operatorname{tr}(XY)$ | positive definite form, polar form of $H^{-}$ |
| $B_{N}=-\tfrac12\operatorname{tr}(XY)+\tfrac12\operatorname{tr}X\operatorname{tr}Y$ | indefinite form, polar form of $N^{-}$ |
| $K$ | Killing form $B_{4,-2}$ |
| $C_{B}=\sum_iX_iX^{i}$ | Casimir element of a nondegenerate invariant $B$ |
| $(j,q)$ | spin and central charge of an irreducible representation |
| $\mathfrak h$ | Cartan subalgebra |

## Further Reading

- [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html). The bracket, the centre and the Killing form.
- [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html). The reductive case and the Killing radical.
- [The Casimir Operator and the Involution](the-casimir-operator-and-the-involution.html). The Casimir, duality and the involution.
- [Universal Enveloping Algebras](universal-enveloping-algebras.html). The enveloping algebra and its centre.
- [Representations of Lie Algebras](representations-of-lie-algebras.html). Highest weights, the Weyl character formula and the Casimir eigenvalue.
- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). The forms $N$ and $H$ and their restrictions.
- [The Finite-Dimensional Representations of a Material Lie Algebra](the-finite-dimensional-representations-of-a-material-lie-algebra.html). The labels $(j,q)$ and the branching.
- [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html). The Cartan, roots and real forms of the same sector.
