# __Bundles of Algebras__

## Introduction

A fibre bundle whose fibres are vector spaces is assembled from local products by transition functions valued in a general linear group, and the result carries no structure beyond the vector-space one: a product of two vectors at a point is not defined, and if one is defined fibrewise there is no reason for it to agree with the product at a neighbouring point. A **bundle of algebras** is the modification that makes the product survive the gluing. The fibres are algebras, the transition functions take values in the automorphism group of the algebra, and the product is then well defined on the total space, not merely on each fibre separately.

This article develops that object in general, with the matrix algebras $\mathsf{M}_{n}(\mathbb{C})$ as the worked case. It gives the associated-bundle construction and verifies that the fibre product descends; it computes the automorphism group and the derivation algebra of $\mathsf{M}_{n}(\mathbb{C})$ and states the Skolem–Noether theorem that makes both inner; it separates the automorphism action, which glues a bundle of algebras, from the regular action, which glues something else and needs a lift of the structure group; it states the triviality criterion and the fact that it is one-directional; and it treats subalgebra and subspace bundles — the second the case where the subspace is *chosen* pointwise — where the obstruction becomes an Euler class in the degree of the fibre's dimension.

The article exists so that the physics series can cite a construction instead of reproducing one. Its applications are to the biquaternion algebra, where $n=2$ and the automorphism group is $\mathrm{PSL}(2,\mathbb{C})\cong\mathrm{SO}^{+}(1,3)$, but nothing in the mathematics depends on that case.

## The Associated Bundle of an Algebra

**The construction.** Let $G$ be a Lie group with a smooth action on a finite-dimensional real algebra $A$ by algebra automorphisms, $\rho:G\to\mathrm{Aut}(A)$, and let $P\to M$ be a principal $G$-bundle with transition functions $g_{\alpha\beta}:U_{\alpha}\cap U_{\beta}\to G$ satisfying the cocycle condition $g_{\alpha\beta}g_{\beta\gamma}=g_{\alpha\gamma}$ on triple overlaps. The associated bundle is

$$
\mathcal{A} \;=\; P\times_{\rho}A \;=\; \Bigl(\bigsqcup_{\alpha}U_{\alpha}\times A\Bigr)\Big/\!\sim ,
\qquad
(x,a)\sim\bigl(x,\rho(g_{\alpha\beta}(x))\,a\bigr).
$$

**The product descends.** Let $\cdot$ be the product on $A$. Define, on the total space, $(x,a)\cdot(x,a')=(x,aa')$. This is independent of the representative because $\rho(g)$ is an automorphism:

$$
\rho(g)(aa')=\rho(g)(a)\,\rho(g)(a') ,
$$

so the two products computed in two charts are related by the same transition function and agree on the overlap. The cocycle condition makes the relation transitive on triple overlaps, so the quotient is a smooth manifold and the fibrewise product is smooth. **This is the entire content of the phrase "bundle of algebras": the gluing group must act by automorphisms.**

**What the construction gives.** $\mathcal{A}$ is a bundle of algebras; its sections form an algebra under the pointwise product, and a module over $C^{\infty}(M)$; it has a bundle of derivations $\mathrm{Der}(\mathcal{A})=P\times_{\mathrm{Ad}}\mathrm{Der}(A)$ when $\mathrm{Der}(A)$ is $G$-stable, which it is when $G\subset\mathrm{Aut}(A)$ acts by conjugation on derivations in the natural way, $D\mapsto\rho(g)\circ D\circ\rho(g)^{-1}$; and every connection on $P$ induces a connection on $\mathcal{A}$ by the same functor, with one-form valued in $\mathrm{Lie}(G)$ acting through $\mathrm{d}\rho$.

**Two conventions that matter later.** A bundle of algebras is not a bundle of *rings*: the multiplication is defined fibrewise and there is no multiplication of sections at different points. And it is not a vector bundle with a continuous choice of product, which would be a much stronger object: here the product varies from point to point, and what is constant is only the isomorphism class of the algebra.

## Automorphisms and Derivations

**Skolem–Noether.** For $A=\mathsf{M}_{n}(k)$ with $k=\mathbb{R}$ or $\mathbb{C}$, every automorphism is inner: $\phi(a)=gag^{-1}$ for some $g\in\mathsf{GL}(n,k)$, and two $g$'s that differ by a scalar give the same $\phi$. Hence

$$
\mathrm{Aut}\bigl(\mathsf{M}_{n}(k)\bigr)=\mathrm{PGL}(n,k),
$$

of dimension $n^{2}-1$.

**Derivations.** Every derivation of $\mathsf{M}_{n}(k)$ is inner as well: $D(a)=[X,a]$ for some $X$, and two $X$'s differing by a central element give the same derivation. Hence

$$
\mathrm{Der}\bigl(\mathsf{M}_{n}(k)\bigr)=\mathfrak{sl}(n,k)=\mathsf{M}_{n}(k)/k\cdot\mathbb{1},
$$

the traceless part, of dimension $n^{2}-1$ — the same dimension as the automorphism group, as it must be.

**Why the two agree in dimension, and where they differ.** The map $X\mapsto[X,\cdot\,]$ is $\mathrm{Lie}(\mathrm{Aut}(A))\to\mathrm{Der}(A)$ and it is an isomorphism of Lie algebras, because $\mathrm{Aut}(A)$ is a Lie group acting smoothly and its Lie algebra is the derivations of $A$ by definition. They differ globally and not infinitesimally: $\mathrm{PGL}(n,\mathbb{C})$ is connected but not simply connected,

$$
\pi_{1}\bigl(\mathrm{PGL}(n,\mathbb{C})\bigr)=\mathbb{Z}/n ,
$$

with universal cover $\mathrm{SL}(n,\mathbb{C})\to\mathrm{PGL}(n,\mathbb{C})$ of degree $n$. For $n=2$ this is the familiar $\mathrm{SL}(2,\mathbb{C})\to\mathrm{PSL}(2,\mathbb{C})$ double cover.

**The general statement of the lifting problem, which is the article's main technical point. [Theorem]** A principal $\mathrm{PGL}(n,\mathbb{C})$-bundle lifts to $\mathrm{SL}(n,\mathbb{C})$ if and only if a certain class in $H^{2}(M;\mathbb{Z}/n)$ vanishes, the image of the bundle under the connecting map of $1\to\mathbb{Z}/n\to\mathrm{SL}(n,\mathbb{C})\to\mathrm{PGL}(n,\mathbb{C})\to1$. For $n=2$ the coefficient group is $\mathbb{Z}/2$ and the class is the second Stiefel–Whitney class of the underlying oriented bundle. This is the single statement behind both obstructions in the physics application: the *algebra* bundle uses the automorphism action and needs no lift, while any bundle glued by a representation that does not descend needs one, and pays this class.

## Which Actions Descend

**The criterion.** A representation $\rho:\mathrm{SL}(n,\mathbb{C})\to\mathsf{GL}(V)$ descends to $\mathrm{PGL}(n,\mathbb{C})$ if and only if $\rho(-\mathbb{1})=\mathbb{1}_V$. Two actions are therefore distinguished by one sign.

| action | $\rho(-\mathbb{1})$ | descends | product preserved |
|---|---|---|---|
| automorphism, $a\mapsto gag^{-1}$ | $+\mathbb{1}$ | yes | yes |
| left regular, $a\mapsto ga$ | $-\mathbb{1}$ | **no** | no |
| right regular, $a\mapsto ag^{-1}$ | $-\mathbb{1}$ | **no** | no |

**The automorphism action qualifies twice over.** Conjugation is an automorphism, so it preserves the product, and it is blind to the sign, so it descends. That is why bundles of algebras exist over bases where no spin structure exists.

**The regular actions qualify in neither respect.** Left multiplication satisfies $(ga)(ga')=gaa'g\neq g(aa')$ unless $g$ is central, so it does not preserve the product, and it sees the sign. A bundle glued by it is therefore neither a bundle of algebras nor a bundle over the base's own structure group; it is a bundle of modules over the algebra, and it exists only when the structure group lifts.

**The general lesson.** "A field is a section of a bundle" is a statement that requires an action, and the action determines whether the bundle exists. Two fields in the same algebra, one two-sided and one one-sided, can live over different bases for that reason alone.

## Triviality and Stable Triviality

**The one-directional criterion.** If $P$ is trivial then $\mathcal{A}=M\times A$ is trivial. The converse fails: a nontrivial principal bundle can have a trivial associated bundle, because the action may be trivial on some summand, or may be a representation whose characteristic classes cancel. So triviality of the bundle of algebras is strictly weaker than triviality of the principal bundle, and the natural question — does a base admit a *global frame* — is a question about $P$ and not about $\mathcal{A}$.

**The stable form.** When $A\cong k^{N}$ as a vector space and $G$ acts through a sum of subrepresentations, $\mathcal{A}$ is a sum of associated vector bundles, and its stable class is computable from theirs. For $A=\mathsf{M}_{2}(\mathbb{C})$ with the conjugation action of $\mathrm{PSL}(2,\mathbb{C})$, the conjugation action leaves the scalars and the traceless part, which are the trivial representation (two real dimensions) and the bivector representation, six real dimensions; the bundle is therefore two trivial real lines plus the adjoint bundle $\Lambda^{2}TM$, and not a sum of tangent-bundle copies. Triviality of the total does not imply triviality of a summand, and a trivial algebra bundle does not give a global frame.

**A warning about the word "locally".** A bundle of algebras is always locally trivial by construction, and a "local algebra" statement is therefore weaker than it sounds: every point has a chart in which the algebra is $\mathbb{B}$, and the content of the bundle is entirely in the overlap maps.

## Subalgebra Bundles and the Sphere Bundle

**When a subspace gives a subbundle.** A subspace $A_{0}\subset A$ yields a subbundle of $\mathcal{A}$ only if it is invariant under the gluing, $\rho(g)A_{0}=A_{0}$ for all $g\in G$. Invariance is a condition on the representation and it is not automatic: the traceless part is invariant under conjugation, the two columns are not, because conjugation mixes them.

**The parameterised case, which is where the obstruction lives.** Let $A_{0}(\theta)\subset A$ be a family of subspaces indexed by a manifold $\Theta$ on which $G$ acts, with the property that only $\theta$ and not the chart matters — in the matrix algebras each $A_{0}(\theta)$ is the image of a rank-one projector and $\Theta$ is the space of those projectors. A choice of subspace at each point of the base is then a section of the associated bundle $P\times_{G}\Theta$, and the existence question for the chosen subspaces is the existence question for that section.

**The sphere bundle, in the case that occurs.** When $\Theta=S^{n-1}$ and $P\times_{G}S^{n-1}$ is the unit sphere bundle of an oriented rank-$n$ real vector bundle $E$, a section exists if and only if $E$ has a nowhere-zero section, which is the vanishing of the Euler class

$$
e(E)\in H^{n}(M;\mathbb{Z}),
$$

whose mod-two reduction is $w_{n}(E)$. For an oriented bundle of rank $n\ge2$ the Euler class is the only obstruction to a nowhere-zero section, so the criterion is exact and not merely necessary.

**Why the degree is the rank and not the dimension of the base.** $e(E)$ has degree $n$ because the sphere fibre has dimension $n-1$ and the primary obstruction to a section of a fibration with fibre $S^{n-1}$ lives in $H^{n}$ of the base. A rank-three bundle over a four-manifold is therefore obstructed in $H^{3}$, which can be non-zero, and one should not reach for the dimension of the base.

**The vanishing that follows from dimension parity.** For a closed manifold $\Sigma$ of odd dimension, $\chi(\Sigma)=0$ by Poincaré duality, so $e(T\Sigma)=0$ and the sphere bundle of $T\Sigma$ has a section. This is why a family of subspaces indexed by $S^{n-1}$ over an odd-dimensional slice always admits a global choice.

## What This Does Not Give

**Four things.** It gives no selected connection, since every connection on $P$ induces one and the construction does not rank them. It gives no metric, because the gluing group acts on the algebra and not on a metric on the base. It gives no dynamics: a bundle of algebras is a kinematic object and has no preferred section. And it gives no statement about which bases occur, which is a question about the physics and not the topology.

## Summary

A bundle of algebras is the associated bundle of a principal $G$-bundle by an action of $G$ on an algebra by automorphisms; the product descends because automorphisms are multiplicative, and the cocycle condition makes the descent global. For $A=\mathsf{M}_{n}(\mathbb{C})$, Skolem–Noether gives $\mathrm{Aut}(A)=\mathrm{PGL}(n,\mathbb{C})$ and $\mathrm{Der}(A)=\mathfrak{sl}(n,\mathbb{C})$, both inner and both of dimension $n^{2}-1$.

Two actions of the same group differ by one sign. Conjugation is multiplicative and blind to $-\mathbb{1}$, so it descends and glues a bundle of algebras. The left and right regular actions are neither, so they do not descend and their bundles exist only when the structure group lifts, the obstruction being a class in $H^{2}(M;\mathbb{Z}/n)$, which for $n=2$ is the second Stiefel–Whitney class. Triviality of the algebra bundle is weaker than triviality of the principal bundle, so a global frame is a separate question. Subalgebra bundles exist when the subspace is invariant; a *chosen* subspace at each point does not, and its obstruction is the Euler class of a complementary bundle in degree equal to its rank.

## Further Reading

- [Fibre Bundles, Connections and Curvature](fibre-bundles-connections-and-curvature.html), for the definitions of principal and associated bundles, the cocycle condition, connections and curvature.
- [Characteristic Classes](characteristic-classes.html), for the Stiefel–Whitney and Euler classes, their degrees and their relations.
- [The Hopf Fibration and the Biquaternion Bundle](the-hopf-fibration-and-the-biquaternion-bundle.html), for the principal bundle inside the biquaternion algebra and its classifying integer.
- [Automorphisms and Derivations of Algebras](automorphisms-and-derivations-of-algebras.html), for the inner-ness of automorphisms and derivations and the identification of $\mathrm{Der}(A)$ with $A$ modulo its centre.
- [Central Simple Algebras and the Brauer Group](central-simple-algebras-and-the-brauer-group.html), for the class in $H^{2}(M;\mathbb{Z}/n)$ that measures the failure of a projective bundle to lift.
- [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html), for the algebra's own subspaces whose parameter dependence gives the sphere bundle.
- [The Algebra Bundle over a Curved Base](../articles_physics/the-algebra-bundle-over-a-curved-base.html), for the application to the biquaternion algebra, $n=2$, and the frame bundle of a Lorentzian metric.
- [Two Obstructions: the Spin Structure and the Idempotent](../articles_physics/two-obstructions-the-spin-structure-and-the-idempotent.html), for the application of the lifting obstruction and the Euler class.
