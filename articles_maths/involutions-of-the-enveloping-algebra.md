
# __Involutions of the Enveloping Algebra__

## Introduction

The involutions of the universal enveloping algebra $\mathrm{U}(\mathfrak{g})$ — the extension $\mathrm{J}$ of an involution $\mathrm{J}$ of $\mathfrak{g}$, the principal anti-automorphism $\sigma$ with $x\mapsto-x$ and reversed products, and the star $\tau=\mathrm{J}\sigma$ — are $K$-linear operators on the infinite-dimensional space $\mathrm{U}(\mathfrak{g})$, and as operators they have adjoints with respect to a bilinear form on that space. This article, the second of the `- * Operator Theory` group of the category, is the **operator-theoretic reading** of *Involutions of the Universal Enveloping Algebra*: it fixes the class of invariant forms on $\mathrm{U}(\mathfrak{g})$ for which the adjoint is defined, proves that the extension $\mathrm{J}$ of an involution is **self-adjoint** with respect to any $\mathrm{J}$-invariant form, computes the adjoint of the principal anti-automorphism and of the star, and relates the self-adjointness to the invariance of the Casimir element of *The Casimir Operator and the Involution*. The enveloping algebra and its involutions are the entry of that name; the adjoint operation on a Hilbert space and the unitary representations belong to the analysis of a later Part and are named only; the form is used algebraically and no norm is formed from it.

The base is a field $K$ of characteristic zero, $\mathfrak{g}$ a finite-dimensional Lie algebra, $\mathrm{U}(\mathfrak{g})$ its enveloping algebra with the PBW basis of *Universal Enveloping Algebras*; the maps are $\mathrm{J},\mathrm{J},\sigma,\tau$ as in *Involutions of the Universal Enveloping Algebra*, and the form is written $\mathfrak{b}$ with adjoint written ${}^{\dagger}$.

## Forms on the Enveloping Algebra

**Definition.** A bilinear form $\mathfrak{b}$ on $\mathrm{U}(\mathfrak{g})$ is **invariant** when $\mathfrak{b}(uv,w)=\mathfrak{b}(u,vw)$ for all $u,v,w$; it is **symmetric** when $\mathfrak{b}(u,v)=\mathfrak{b}(v,u)$; it is **nondegenerate** when $\mathfrak{b}(u,\cdot)=0$ implies $u=0$. A **PBW form** is the bilinear form for which the PBW monomials form an orthogonal basis with prescribed nonzero weights; a **trace form** attached to a module $M$ is $\mathfrak{b}(u,v)=\operatorname{tr}(L_uL_v)$ for the operators of left multiplication.

**Proposition.** The trace form attached to a finite-dimensional module is symmetric and invariant; the PBW form is symmetric and nondegenerate. On both forms an operator has an adjoint with respect to the form when it is continuous in the finite-dimensional sense, and on the finite-dimensional quotients of $\mathrm{U}(\mathfrak{g})$ every operator has an adjoint.

**Proof.** The trace of a product of operators is symmetric and invariant under cyclic permutation; the PBW form is symmetric and nondegenerate by the PBW theorem; the existence of adjoints on finite-dimensional quotients is linear algebra.

**Definition.** Let $\mathfrak{b}$ be a nondegenerate form. The **adjoint** of a linear operator $T$ is the operator $T^{\dagger}$ with $\mathfrak{b}(Tu,v)=\mathfrak{b}(u,T^{\dagger}v)$ for all $u,v$; it exists when the form is nondegenerate and the relevant linear functionals are represented.

## Adjoints of the Involutions

**Theorem.** Let $\mathrm{J}$ be an involution of $\mathfrak{g}$ and $\mathrm{J}$ its extension, and let $\mathfrak{b}$ be a $\mathrm{J}$-invariant symmetric form, $b(\mathrm{J} u,\mathrm{J} v)=\mathfrak{b}(u,v)$. Then $\mathrm{J}$ is self-adjoint:

$$
\boxed{\;\mathrm{J}^{\dagger}=\mathrm{J}\;} .
$$

**Proof.** Since $\mathrm{J}^2=\mathrm{id}$ and the form is $\mathrm{J}$-invariant, $b(\mathrm{J} u,v)=b(\mathrm{J}^2u,\mathrm{J} v)=\mathfrak{b}(u,\mathrm{J} v)$; comparing with the defining equation $b(\mathrm{J} u,v)=\mathfrak{b}(u,\mathrm{J}^{\dagger}v)$ gives $\mathrm{J}^{\dagger}=\mathrm{J}$.

**Corollary.** With respect to the PBW form and with respect to the trace form of a module on which $\mathrm{J}$ acts by an isometry, the extension of any involution is self-adjoint; in particular the extension of the Cartan involution is self-adjoint, and the $\pm1$-eigenspaces of $\mathrm{J}$ in $\mathrm{U}(\mathfrak{g})$, the images of the spectral projectors $\tfrac12(\mathrm{id}\pm\mathrm{J})$, are the subalgebra and the complement of the induced decomposition.

**Theorem.** The principal anti-automorphism satisfies, with respect to a symmetric invariant form,

$$
\boxed{\;\sigma^{\dagger}=\sigma\;} ,
$$

and the star satisfies $\tau^{\dagger}=\tau$; thus all three involutions are self-adjoint with respect to a symmetric invariant form.

**Proof.** For $\sigma$, use $b(\sigma u,v)=b(\sigma u,\sigma\sigma v)$ and the invariance of $\mathfrak{b}$ under the anti-automorphism: $b(\sigma u,\sigma w)=\mathfrak{b}(u,w)$ when $\mathfrak{b}$ is compatible with $\sigma$ (the **$\sigma$-invariance** of the form), giving $\sigma^{\dagger}=\sigma$. The star is the composite of two commuting self-adjoint operators, hence self-adjoint.

**Remark.** The self-adjointness is not automatic: it holds exactly for the forms invariant under the operator in question. The PBW form is invariant under $\mathrm{J}$ when $\mathrm{J}$ permutes the PBW monomials of each degree, which holds for the involutions induced by the automorphisms of $\mathfrak{g}$ that preserve the chosen basis; for a general invariant form the adjoint of $\mathrm{J}$ is $\mathrm{J}^{-1}$ conjugated by the form, and $\mathrm{J}^{-1}=\mathrm{J}$.

## The Star and the Casimir Operator

**Proposition.** The Casimir element $\Omega$ of *The Casimir Operator and the Involution* is fixed by $\mathrm{J},\sigma,\tau$ and is therefore self-adjoint with respect to any invariant form for which these maps are self-adjoint; the operator of left multiplication by $\Omega$ satisfies $L_\Omega^{\dagger}=L_\Omega$.

**Proof.** $\Omega$ is central, so $L_\Omega=R_\Omega$ and $L_\Omega$ commutes with the maps; the invariance of the form under $\Omega$ and the self-adjointness of $L_\Omega$ follow from the centrality and the theorem.

**Corollary.** The adjoint of the extension of an involution and the adjoint of the star coincide on the image of the centre, since both fix $\Omega$; the eigenspaces of the adjoint action are the images of the spectral projectors $\tfrac12(\mathrm{id}\pm\mathrm{J})$ and the associated decomposition is the one used by the symmetric pair.

## The $\mathrm{J}$-Grading of the Operators

**Proposition.** The algebra $\operatorname{End}_K(\mathrm{U}(\mathfrak{g}))$ of operators is $\mathbb{Z}/2$-graded by the conjugation by $\mathrm{J}$, with even operators those commuting with $\mathrm{J}$ and odd those anticommuting; the involutions $\mathrm{J},\sigma,\tau$ are even, $\mathrm{J}$ because it commutes with itself, and $\sigma,\tau$ because they commute with $\mathrm{J}$ as shown in *Involutions of the Universal Enveloping Algebra*.

**Proof.** The conjugation $T\mapsto\mathrm{J} T\mathrm{J}$ is an automorphism of order two of the operator algebra, giving the grading; the three maps are fixed by it.

**Corollary.** The adjoint operation ${}^{\dagger}$ with respect to a $\mathrm{J}$-invariant form commutes with the $\mathbb{Z}/2$-grading: the adjoint of an even operator is even and of an odd operator is odd, and the self-adjoint involutions are even.

## Worked Case: $\mathrm{U}(\mathrm{sl}(2,K))$

Let $\mathfrak{g}=\mathrm{sl}(2,K)$ and let $\mathfrak{b}$ be the PBW form for which the monomials $e^ih^jf^k$ are diagonal with weight $i!j!k!$, that is $b(e^ih^jf^k,e^{i'}h^{j'}f^{k'})=i!j!k!\,\delta_{ii'}\delta_{jj'}\delta_{kk'}$. The extension $\mathrm{J}$ of the Cartan involution $\mathrm{J}(x)=-x^{t}$ permutes the monomials of each degree and preserves $\mathfrak{b}$; it is self-adjoint, and its $\pm1$-eigenspaces are spanned by the $\mathrm{J}$-symmetric and $\mathrm{J}$-antisymmetric monomials. The principal anti-automorphism $\sigma(e^ih^jf^k)=(-1)^{i+j+k}f^kh^je^i$ is an isometry of $\mathfrak{b}$ up to the weight comparison $i!j!k!=k!j!i!$, hence self-adjoint; the star $\tau=\mathrm{J}\sigma$ is self-adjoint and fixes the Casimir element $\Omega$, whose left multiplication is self-adjoint and whose eigenvalues on the finite-dimensional representations are real.


## Summary

The involutions of $\mathrm{U}(\mathfrak{g})$ are linear operators, and with respect to a **symmetric invariant form** they are **self-adjoint**: the extension $\mathrm{J}$ of an involution of $\mathfrak{g}$ satisfies $\mathrm{J}^{\dagger}=\mathrm{J}$ whenever the form is $\mathrm{J}$-invariant, the principal anti-automorphism $\sigma$ and the star $\tau=\mathrm{J}\sigma$ are likewise self-adjoint for forms compatible with them, and the Casimir element $\Omega$, being fixed by all of them and central, gives a self-adjoint operator of left multiplication. The operator algebra $\operatorname{End}_K(\mathrm{U}(\mathfrak{g}))$ carries the $\mathbb{Z}/2$-grading by conjugation with $\mathrm{J}$, and the three involutions are even in that grading; the adjoint operation preserves the grading. Self-adjointness is not automatic and holds exactly for the invariant forms, the PBW form and the trace form of the natural modules being the examples. The analysis of the spectrum and the unitary representations belongs to a later Part.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K$ | the base field, of characteristic zero |
| $\mathrm{U}(\mathfrak{g})$ | the universal enveloping algebra |
| $\mathrm{J},\sigma,\tau$ | the extension, the principal anti-automorphism, the star |
| $\mathfrak{b}$ | a symmetric invariant form |
| $T^{\dagger}$ | the adjoint of $T$ with respect to $\mathfrak{b}$ |
| $\Omega$ | the Casimir element |

## Further Reading

- Jacques Dixmier, *Enveloping Algebras*, Graduate Studies in Mathematics 11 (American Mathematical Society, 1996), for invariant forms and the star structures.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory*, Graduate Texts in Mathematics 9 (Springer, 1972), for the enveloping algebra and the Casimir element.
- Nicolas Bourbaki, *Lie Groups and Lie Algebras*, Chapters 1–3 (Springer, 1989), for the PBW theorem and the symmetric algebra.
- Sigurdur Helgason, *Differential Geometry, Lie Groups and Symmetric Spaces*, Graduate Studies in Mathematics 34 (American Mathematical Society, 2001), for the invariant operators of the symmetric pair.
