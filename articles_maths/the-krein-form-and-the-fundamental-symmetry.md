# __The Krein Form and the Fundamental Symmetry__

## Introduction

A positive definite form $H$ and an involution $J$ that is self-adjoint for $H$ produce an indefinite form $\mathrm{Kr}(x,y)=H(Jx,y)$. This is the **Krein companion** of $H$; $J$ is its **fundamental symmetry**. The construction explains what the fourth form of the biquaternion algebra is, why it is canonical as an indefinite form and marginal as a form compatible with the algebra's multiplication, and which mathematical uses it has. The article is pure linear algebra and form theory; the physical readings are not hypotheses of this series. The biquaternion instance is [The Four Forms and Their Algebraic Norms](the-four-forms-and-their-algebraic-norms.html) and the internal working note is `articles_internal/Krein-development.md` (not part of the published corpus). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

## The Fundamental Symmetry

**Definition.** Let $H$ be a positive definite inner product on a real vector space $V$, and let $J\in\operatorname{End}(V)$ satisfy
$$
J^{2}=\mathrm{id},\qquad H(Jx,y)=H(x,Jy)\quad\text{for all }x,y\in V.
$$
Then $J$ is a **fundamental symmetry** (with respect to $H$). The **Krein companion** of $H$ and $J$ is the symmetric bilinear form
$$
\mathrm{Kr}_J(x,y)=H(Jx,y).
$$
Its diagonal is the quadratic form $\mathrm{Kr}_J(x)=H(Jx,x)$.

**Proposition (basic properties).** (i) $\mathrm{Kr}_J$ is symmetric. (ii) $V=V_{+}\oplus V_{-}$ with $V_{\pm}=\ker(J\mp\mathrm{id})$, the decomposition is $H$-orthogonal, and $\mathrm{Kr}_J$ is positive definite on $V_{+}$ and negative definite on $V_{-}$. (iii) The inertia of $\mathrm{Kr}_J$ is $(\dim V_{+},\dim V_{-})$. (iv) Given $H$ and $J$, the form is $\mathrm{Kr}_J(x,y)=H(Jx,y)$; conversely, given $H$ and $\mathrm{Kr}_J$, $J$ is the unique $H$-self-adjoint endomorphism with $\mathrm{Kr}_J(x,y)=H(Jx,y)$, and $H$ is recovered from $(\mathrm{Kr}_J,J)$ by $H(x,y)=\mathrm{Kr}_J(Jx,y)$. The form $\mathrm{Kr}_J$ alone does not determine a unique $H$ or $J$.

*Proof.* Symmetry: $H(Jx,y)=H(x,Jy)=H(Jy,x)$ because $J$ is $H$-self-adjoint. The eigenspace decomposition follows from $J^{2}=1$ and $H$-self-adjointness. On $V_{+}$, $\mathrm{Kr}_J(x,x)=H(x,x)>0$; on $V_{-}$, $\mathrm{Kr}_J(x,x)=-H(x,x)<0$; and $H(V_{+},V_{-})=0$ by self-adjointness. The inertia statement follows. The reconstruction is immediate. $\square$

Thus a Krein form is not an independent primitive: it is the pair $(H,J)$ in the language of forms. In particular, a positive definite $H$ and an involution $J$ with both eigenspaces non-zero give an indefinite form of signature $(p,q)$ with $p+q=\dim V$.

## The General Non-Definite Case

Conversely, let $\mathrm{Kr}$ be a non-degenerate symmetric bilinear form on a real vector space $V$, of signature $(p,q)$ with $p,q>0$. A **fundamental symmetry** of $\mathrm{Kr}$ is an involution $J$ with $\mathrm{Kr}(Jx,Jy)=\mathrm{Kr}(x,y)$ and such that $H_J(x,y)=\mathrm{Kr}(Jx,y)$ is positive definite. Every non-degenerate indefinite symmetric form admits a fundamental symmetry: choose an orthogonal decomposition $V=V_{+}\oplus V_{-}$ with $\mathrm{Kr}$ positive on $V_{+}$ and negative on $V_{-}$ and set $J=+\mathrm{id}$ on $V_{+}$, $-\mathrm{id}$ on $V_{-}$. The choice is not unique; the set of fundamental symmetries is a homogeneous space of the isometry group. In a Krein space, the fundamental symmetry is the operator that makes the indefinite form into a Hilbert-space inner product; the theory of Krein spaces is the operator theory of such pairs.

For a complex Hermitian form the same construction uses a complex-linear involution $J$ and the Krein form $\mathrm{Kr}(x,y)=H(Jx,y)$ with complex signature $(p,q)$ and realified inertia $(2p,2q)$.

## The Biquaternion Instance

Let $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with the Euclidean Hermitian form $H$. Let $J={}^{\natural}$ be quaternionic conjugation (the sign flip of the vector part and the identity on the scalar part). Then $J^{2}=\mathrm{id}$, $J$ is $H$-self-adjoint, and
$$
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=H(J\tilde Q_1,\tilde Q_2)=H(\tilde Q_1^\natural,\tilde Q_2),\qquad
\mathrm{Kr}(\tilde Q)=|Q_t|^{2}-|\vec Q|^{2}.
$$
Its complex signature is $(1,3)$ and its realified inertia is $(2,6)$; the fundamental symmetry $J={}^{\natural}$ has a positive one-dimensional complex eigenspace (the scalar line) and a negative three-dimensional complex eigenspace (the vector part). On the material sector $\mathbb B_\Phi=\{iq'_te_t+\vec q\}$, the Krein form becomes
$$
\mathrm{Kr}(\tilde Q)=q'_t{}^2-|\vec q|^{2}=-N(\tilde Q),
$$
while on the informational sector $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$ it becomes $\mathrm{Kr}=N$. Thus the fourth form collapses to $\pm N$ on the two real slices; it is only on the full complex algebra that it is independent of $N$ and $H$ in the sense of having its own isometry group and null cone.

**An important distinction.** The involution ${}^{*}$ defining the sectors is Hermitian conjugation; the fundamental symmetry of the Krein form is the quaternionic conjugation ${}^{\natural}$. The two commute and both are involutions, but they are different: ${}^{*}$ has $\pm1$ eigenspaces $\mathbb B_\Psi,\mathbb B_\Phi$ of real dimensions $4,4$, while ${}^{\natural}$ has complex eigenspaces of complex dimensions $1,3$ (real dimensions $2,6$). The sector involution is the involution of the algebra with respect to which the material/informational split is taken; the fundamental symmetry is the symmetry of the indefinite form. The general theory keeps them separate.

## Why It Is Not Routine

The Krein form has a canonical linear-algebraic life and an obstructed algebraic life.

1. **It is not multiplicative.** In the biquaternion instance $\mathrm{Kr}$ is not multiplicative; its zero set contains both units and zero divisors. It does not decide invertibility; that role belongs to $N$. In the general pair $(H,J)$ no multiplicativity is assumed or implied.
2. **It is not a size or a probability.** It is indefinite and has a null cone; its positive region is not convex or pointed, and it does not carry the norm topology or a state space. The positive definite form $H$ carries those. The general series therefore does not define a positive cone or a state space from Kr.
3. **Its product is not the algebra's multiplication.** In the biquaternion algebra the form $\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=H(\tilde Q_1^\natural,\tilde Q_2)$ uses the quaternionic conjugation in the first slot. That conjugation is an anti-automorphism, not an automorphism, and the compatibility identity $\mathrm{Kr}(xy,z)=\mathrm{Kr}(y,x^{*}z)$ fails; the adjoint of the left multiplication is a right multiplication. Indefiniteness alone is not the obstruction: indefinite Hermitian forms compatible with the multiplication exist in the biquaternion algebra (the trace forms with a Hermitian $G$). The obstruction is the anti-automorphism slot.
4. **Its isometry group is larger than the algebraic group.** In the biquaternion instance the isometry group of $\mathrm{Kr}$ is $\mathrm{U}(1,3)$ of real dimension $16$, while the algebraic multiplications supply only the phases and the two-sided Lorentz group $\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3)$ of real dimension $6$. The algebra is not a Krein–von Neumann algebra for this form, and the smallest adjoint-closed envelope is $M_4(\mathbb C)$.
5. **It collapses on the sectors.** On $\mathbb B_\Phi$ one has $\mathrm{Kr}=-N$ and on $\mathbb B_\Psi$ one has $\mathrm{Kr}=N$. The vector-space geometry of the Krein form remains meaningful on the full complex algebra; on the four-real-dimensional sectors it is a sign of the norm already in use.

## Potential Uses

The form has a substantial mathematical life in the theory of Krein spaces and indefinite inner products, and it is the natural object for the following questions.

- **Indefinite geometry and signature.** The pair $(H,J)$ organises the signature, the fundamental decomposition $V=V_{+}\oplus V_{-}$, the hyperbolic planes, the Witt index, the isotropic cone and the causal side of the indefinite form. It is the linear-algebraic owner of the indefinite geometry of the biquaternion algebra; the definite form $H$ alone loses the signature.
- **Krein spaces and operator theory.** A Krein space is a Hilbert space with a fundamental symmetry $J$ and the indefinite form $H(J\cdot,\cdot)$. The theory of $J$-self-adjoint operators, $J$-unitary groups, Pontryagin spaces and indefinite spectral theory is the operator-theoretic development of the pair $(H,J)$. The biquaternion algebra with $\mathrm{Kr}$ is a finite-dimensional model in which the obstruction to the Krein–von Neumann property can be computed explicitly.
- **Indefinite adjoints and anti-automorphisms.** The failure of $\mathrm{Kr}$ to be compatible with the algebra's multiplication is the failure of ${}^{\natural}$ to be an automorphism. It gives a concrete witness that definiteness and compatibility are independent hypotheses, and it produces the anti-automorphism adjoint $(L_X)^{\dagger}=R_{\bar X}$, whose closure is the envelope $M_4(\mathbb C)$. This is a useful example in the theory of sesqualgebras with a form.
- **The fourth product and the four-form table.** The four choices of conjugation slots on the biquaternion algebra give four forms and four products with different unit and associativity properties; the Krein form is the scalar part of the one with no unit on either side. The table of the four forms is the natural classification of which scalar product has which algebraic role (multiplication, determinant, positivity, indefinite geometry).
- **Real slices and sign conventions.** The collapse $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$ and $\mathrm{Kr}=N$ on $\mathbb B_\Psi$ makes the relation between the indefinite four-dimensional geometry and the quaternionic norm explicit. It is the algebraic reason the same indefinite form can be read with opposite signs on the two sectors, and it is a caution against treating the sector equalities as identities of products.

The general Material Theory does not adopt any physical interpretation of these uses; the applications are mathematical (indefinite geometry, Krein spaces, sesqualgebras, the four-form table). The physics corpus may use the Krein form as the squared interval on the material sector and as the quaternionic norm on the informational sector; those are readings of the same algebraic form, not additional hypotheses of this series.

## Summary

For a positive definite form $H$ and an $H$-self-adjoint involution $J$, the Krein companion is $\mathrm{Kr}_J(x,y)=H(Jx,y)$; its inertia is $(\dim V_{+},\dim V_{-})$ and it reconstructs $H$ by $H(x,y)=\mathrm{Kr}_J(Jx,y)$. In the biquaternion instance the fundamental symmetry is quaternionic conjugation ${}^{\natural}$ (not the sector involution ${}^{*}$); $\mathrm{Kr}$ has complex signature $(1,3)$ and realified inertia $(2,6)$, and on the sectors it collapses to $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$ and $\mathrm{Kr}=N$ on $\mathbb B_\Psi$. The form is canonical as an indefinite form but not routine as an algebraic form: it is not multiplicative, not a size or probability, not compatible with the algebra's multiplication because of the anti-automorphism slot, and its isometry group is larger than the algebraic group. Its mathematical uses are indefinite geometry, Krein spaces and indefinite operator theory, the four-form table of the biquaternion algebra, and the theory of anti-automorphism adjoints.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H$ | positive definite form |
| $J$ | fundamental symmetry: $J^{2}=1$, $H$-self-adjoint |
| $\mathrm{Kr}_J$ | Krein companion $\mathrm{Kr}_J(x,y)=H(Jx,y)$ |
| $V_{\pm}$ | $\pm1$ eigenspaces of $J$ |
| ${}^{\natural}$ | quaternionic conjugation, fundamental symmetry of the biquaternion instance |
| ${}^{*}$ | Hermitian conjugation, sector involution |

## Further Reading

- [The Four Forms and Their Algebraic Norms](the-four-forms-and-their-algebraic-norms.html). The biquaternion four products, forms and norms.
- [The Indefinite Case and the Signature](the-indefinite-case-and-the-signature.html). Indefinite forms and the biquaternion caution.
- [The Fundamental Symmetry of the Form](the-fundamental-symmetry-of-the-form.html). Fundamental symmetries in the general form theory.
- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Inertia, hyperbolic planes and Witt index.
- [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html). The two forms restricted to the material sector.
