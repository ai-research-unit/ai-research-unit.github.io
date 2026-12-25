
# __Lie Algebra Cohomology__

## Introduction

Let $\mathfrak{g}$ be a Lie algebra over a field $k$ and let $M$ be a $\mathfrak{g}$-module, that is a module over the universal enveloping algebra $\mathrm{U}(\mathfrak{g})$ of the previous article. **Lie algebra cohomology** is the cohomology of the **Chevalley–Eilenberg complex**: the graded $k$-module

$$
C^\bullet(\mathfrak{g};M) = \operatorname{Hom}_k\bigl(\Lambda^\bullet\mathfrak{g},M\bigr), \qquad C^n(\mathfrak{g};M) = \operatorname{Hom}_k(\Lambda^n\mathfrak{g},M),
$$

with the differential $d:C^n\to C^{n+1}$ that combines the action of $\mathfrak{g}$ on $M$ with the bracket of $\mathfrak{g}$, and the cohomology $H^\bullet(\mathfrak{g};M)$ of the resulting complex. In degree zero the complex computes the invariants, in degree one the derivations modulo the inner ones, in degree two the abelian extensions of $\mathfrak{g}$ by $M$, and in all degrees the groups $\operatorname{Ext}^n_{\mathrm{U}(\mathfrak{g})}(k,M)$.

The article is the seventeenth of the corpus, in the category *Anti-symmetric Algebras*, and it follows *Universal Enveloping Algebras* immediately above it. The construction is the anti-symmetric counterpart of the Hochschild theory of an associative algebra and of the group cohomology of a discrete group; it is the cohomology theory of the objects of this category, and it uses the exterior algebra of *The Exterior Algebra* and the alternating forms of *The Determinant and Alternating Forms* for its coefficients. The article develops the complex and the differential with the vanishing of $d^2$ from the Jacobi identity, the interpretation of the low degrees, the identification with the extension groups of the module category, the two **Whitehead lemmas** for semisimple Lie algebras in characteristic zero with the Casimir element as the tool, the complete computation of $H^\bullet(\mathrm{SL}_2;k)$, the structure of the cohomology ring as an exterior algebra on generators of odd degree, and the cohomology with coefficients in the adjoint module with its interpretation through derivations and deformations.

The article is algebraic throughout and it stays inside Part I. The identification with the extension groups is made here. The enveloping algebra $\mathrm{U}(\mathfrak{g})$ is a ring and its modules are the $\mathfrak{g}$-modules; the tensor product $\mathrm{U}(\mathfrak{g})\otimes\Lambda^n\mathfrak{g}$ over $\mathrm{U}(\mathfrak{g})$ is free by the Poincaré--Birkhoff--Witt theorem, and applying $\operatorname{Hom}_{\mathrm{U}(\mathfrak{g})}(-,M)$ to that free resolution returns the complex defined below, so that $H^n(\mathfrak{g};M)\cong\operatorname{Ext}^n_{\mathrm{U}(\mathfrak{g})}(k,M)$ by the definition of Ext through a free resolution. The article also uses the Casimir element of *Universal Enveloping Algebras*, and the structure theory of *Structure of Lie Algebras* and the root data of *Root Systems and Classification*. What it is **not** is the cohomology of groups: the cohomology of a discrete group $G$ with coefficients in a $G$-module, as developed in the written *Group Cohomology*, is a different theory for a different kind of object. The two are related only through the machinery attaching a group to a Lie algebra or a Lie algebra to a group — the exponential, the algebraic groups and the comparison theorems of Van Est — and every one of those steps uses a limit, a manifold or a measure, hence belongs to Parts II and III. No such step is taken here, and the comparison is recorded only as a forward reference.

Throughout, $\mathfrak{g},\mathfrak h,\mathfrak n$ are Lie algebras over a field $k$ in the fraktur convention of the corpus, $M,N$ are $\mathfrak{g}$-modules, $\Lambda^n\mathfrak{g}$ is the $n$-th exterior power, $C^\bullet(\mathfrak{g};M)$ is the Chevalley–Eilenberg complex with cohomology $H^\bullet(\mathfrak{g};M)$, $H_\bullet(\mathfrak{g};M)$ is the homology, $k$ is the trivial module, and the characteristic is arbitrary unless a statement says otherwise. The places where the characteristic is zero, or where $\mathfrak{g}$ is finite-dimensional and semisimple, are flagged.

## The Chevalley–Eilenberg Complex

**Definition.** Let $\mathfrak{g}$ be a Lie algebra over $k$ and $M$ a $\mathfrak{g}$-module. The **Chevalley–Eilenberg differential** $d:C^n(\mathfrak{g};M)\to C^{n+1}(\mathfrak{g};M)$ is

$$
(df)(x_1,\dots,x_{n+1}) = \sum_{i=1}^{n+1}(-1)^{i+1}x_i\cdot f(x_1,\dots,\widehat{x_i},\dots,x_{n+1}) + \sum_{i<j}(-1)^{i+j}f\bigl([x_i,x_j],x_1,\dots,\widehat{x_i},\dots,\widehat{x_j},\dots,x_{n+1}\bigr),
$$

the hats marking omitted arguments, with $f$ extended to a linear combination in the second sum by the linearity of $f$ in its first argument. The complex $C^\bullet(\mathfrak{g};M)$ with this differential is the **Chevalley–Eilenberg complex**, and its cohomology is

$$
H^n(\mathfrak{g};M) = \ker\bigl(d:C^n\to C^{n+1}\bigr)\big/\operatorname{im}\bigl(d:C^{n-1}\to C^n\bigr).
$$

**Theorem.** The differential satisfies $d^2 = 0$; hence the Chevalley–Eilenberg groups are defined. The verification uses exactly the Jacobi identity of $\mathfrak{g}$ and the axioms of the module $M$.

*Proof.* The composition $d^2f(x_1,\dots,x_{n+2})$ expands into three kinds of terms: those in which an element of $\mathfrak{g}$ acts twice on $f$, those in which one action and one bracket occur, and those in which two brackets occur. The first group cancels in pairs, because the two orders in which the two actions can be performed are opposite in sign and the action of $\mathrm{U}(\mathfrak{g})$ on $M$ is associative, and the antisymmetry of $f$ accounts for the remaining relabelling of the arguments. In the second group the action of $\mathfrak{g}$ is turned into the bracket by the derivation property of the action, $x_i\cdot f([x_j,x_k],\dots) = f([x_i,[x_j,x_k]],\dots)+f([x_j,x_k],\dots,x_i\cdot,\dots)$, and the resulting terms cancel against the terms of the first and third groups. The third group is the signed sum of the three cyclic terms of the Jacobi identity

$$
[[x_j,x_k],x_i]+[[x_k,x_i],x_j]+[[x_i,x_j],x_k] = 0,
$$

which vanishes by the Jacobi identity. This is the standard verification, recorded in the reference, and it was also checked by explicit computation for $\mathrm{SL}_2$ with trivial coefficients, where $d^2 = 0$ holds on the one- and two-cochains.

**Remark (the sign convention).** The differential is characterised up to the standard choices of signs by the two requirements that it be $k$-linear, that it be determined by the action and the bracket, and that $d^2$ vanish. The displayed convention is the one compatible with the identification with the resolution of the next-but-one section; a change of sign convention on the exterior algebra multiplies the differential in degree $n$ by $(-1)^{n}$ and leaves the cohomology unchanged.

**Definition.** The complex $C^\bullet(\mathfrak{g};k)$ of a Lie algebra with coefficients in the trivial module is the **exterior algebra** $\Lambda^\bullet\mathfrak{g}^*$ of the dual space with the differential dual to the bracket; it is a **differential graded algebra** in the sense of *Differential Graded Algebras*: the product is the exterior product of forms and the differential is a derivation of degree one, $d(\omega\eta) = (d\omega)\eta+(-1)^{\lvert\omega\rvert}\omega\,d\eta$.

**Proposition.** The exterior product of forms induces the **cup product**

$$
H^n(\mathfrak{g};M)\otimes H^q(\mathfrak{g};N)\longrightarrow H^{n+m}(\mathfrak{g};M\otimes N),
$$

giving $H^\bullet(\mathfrak{g};k)$ the structure of a graded-commutative algebra over $k$, and giving $H^\bullet(\mathfrak{g};M)$ the structure of a graded module over $H^\bullet(\mathfrak{g};k)$; the product is associative, and graded-commutative in the sense that $\alpha\beta = (-1)^{pq}\beta\alpha$ for classes of degrees $n$ and $m$ in characteristic different from $2$.

*Proof.* The cup product of forms is the composite of the exterior product of the form parts with the pairing $M\otimes N$, and the Leibniz rule for the exterior differential on the differential graded algebra shows that the product of two cocycles is a cocycle and that the product of a cocycle with a coboundary is a coboundary; hence the product descends to cohomology. Associativity is inherited from the exterior algebra, and the graded-commutativity is the statement that the transposition of the two factors multiplies by the sign of the permutation of the two form parts, the module parts being even.

## The Low Degrees

**Proposition.** Let $\mathfrak{g}$ be a Lie algebra over $k$ and $M$ a $\mathfrak{g}$-module. Then

$$
H^0(\mathfrak{g};M) = M^{\mathfrak{g}} = \{m\in M : x\cdot m = 0 \text{ for all } x\in\mathfrak{g}\},
$$

the module of **invariants**.

*Proof.* A zero-cochain is an element $m\in M$, and $(dm)(x) = x\cdot m$; the cocycles are the elements killed by $\mathfrak{g}$.

**Definition.** A **derivation** of $\mathfrak{g}$ with values in $M$ is a $k$-linear map $\delta:\mathfrak{g}\to M$ with

$$
\delta([x,y]) = x\cdot\delta(y)-y\cdot\delta(x).
$$

The derivations form a $k$-module $\operatorname{Der}(\mathfrak{g},M)$ containing the **inner derivations** $\operatorname{ad}^M_m(x) = x\cdot m$ for $m\in M$, and one writes $\operatorname{Out}(\mathfrak{g},M) = \operatorname{Der}(\mathfrak{g},M)/\operatorname{Inn}(\mathfrak{g},M)$ for the **outer** derivations.

**Proposition.** $H^1(\mathfrak{g};M)\cong\operatorname{Out}(\mathfrak{g},M)$, the derivations modulo the inner ones. In particular $H^1(\mathfrak{g};\mathfrak{g})$ is the space of outer derivations of $\mathfrak{g}$, and $H^1(\mathfrak{g};k) = \operatorname{Hom}_{\mathsf{Lie}}(\mathfrak{g},k)$ is the space of Lie algebra homomorphisms into the one-dimensional abelian algebra, which is $\mathfrak{g}/[\mathfrak{g},\mathfrak{g}]$-dual, hence zero for a perfect Lie algebra.

*Proof.* A one-cochain is a linear map $\delta:\mathfrak{g}\to M$, and the differential is $d\delta(x,y) = x\cdot\delta(y)-y\cdot\delta(x)-\delta([x,y])$; the cocycle condition is the derivation identity, and the coboundaries are the inner derivations $\delta = \operatorname{ad}^M_m$ with $(dm)(x) = x\cdot m$. For $M = \mathfrak{g}$ the derivations are those of *Automorphisms and Derivations of Algebras*, transported to the Lie algebra, and the inner ones are the adjoint maps. For the trivial module, $x\cdot m = 0$ and the derivation identity becomes $\delta([x,y]) = 0$, so that $\delta$ factors through $\mathfrak{g}/[\mathfrak{g},\mathfrak{g}]$.

**Theorem (the second degree).** The group $H^2(\mathfrak{g};M)$ is in bijection with the equivalence classes of **abelian extensions**

$$
0\longrightarrow M\longrightarrow \mathrm{E}\longrightarrow \mathfrak{g}\longrightarrow 0
$$

of Lie algebras in which $M$ is an abelian ideal, the $\mathfrak{g}$-module structure of $M$ being the one induced by the extension; the zero class corresponds to the split extension $\mathrm{E} = \mathfrak{g}\oplus M$ with $M$ abelian and central modulo the action.

*Proof (outline).* A two-cocycle $\omega$ gives a Lie algebra structure on the $k$-module $\mathfrak{g}\oplus M$ with bracket $[(x,m),(y,n)] = ([x,y], x\cdot n-y\cdot m+\omega(x,y))$; the cocycle identity is exactly the Jacobi identity of this bracket, and two cocycles differ by a coboundary exactly when the resulting extensions are isomorphic by a map inducing the identity on the two ends. The zero class gives the split extension.

**Corollary.** $H^2(\mathfrak{g};k)$ classifies the **central** extensions $0\to k\to\mathrm{E}\to\mathfrak{g}\to0$, that is the one-dimensional central extensions; $H^3(\mathfrak{g};k)$ carries the obstruction to the existence of a Lie algebra structure on a crossed product and the obstructions to the "quantisation" of a Poisson structure, statements that belong; and for a perfect Lie algebra $H^1(\mathfrak{g};k) = 0$, so that $\mathfrak{g}$ has no non-trivial homomorphism into $k$; $H^2(\mathfrak{g};k)$ need not vanish even for a perfect $\mathfrak{g}$, so a perfect Lie algebra may still have non-trivial one-dimensional central extensions, the classical example being the central extensions of the Lie algebra of the vector fields of the line, whose construction and whose applications need the functions of a manifold and belong to Part II.

**Remark.** The exterior product of the previous section gives the **cup product** pairing $H^1(\mathfrak{g};M)\otimes H^1(\mathfrak{g};N)\to H^2(\mathfrak{g};M\otimes N)$, which on derivations is the "commutator" pairing, and $H^\bullet(\mathfrak{g};k)$ is the algebra whose structure is computed in the semisimple case in the last sections; the identification of $H^2$ with the central extensions, together with the product, is the algebraic germ of the theory of central extensions of infinite-dimensional Lie algebras, which is developed through the loop algebras and their cocycles in the articles of this Part that treat the graded and the Kac–Moody algebras, and analytically in Part III.

## The Identification with the Extension Groups

**Definition.** Let $\mathfrak{g}$ be a Lie algebra over $k$ and $M$ a $\mathfrak{g}$-module. The **standard resolution** of the trivial module is the complex of free $\mathrm{U}(\mathfrak{g})$-modules

$$
\cdots\longrightarrow \mathrm{U}(\mathfrak{g})\otimes_k\Lambda^n\mathfrak{g}\xrightarrow{\ \partial_n\ } \mathrm{U}(\mathfrak{g})\otimes_k\Lambda^{n-1}\mathfrak{g}\longrightarrow\cdots\longrightarrow \mathrm{U}(\mathfrak{g})\longrightarrow k\longrightarrow0,
$$

with $\partial_n(u\otimes x_1\wedge\cdots\wedge x_n) = \sum_i(-1)^{i+1}ux_i\otimes x_1\wedge\cdots\wedge\widehat{x_i}\wedge\cdots\wedge x_n+\sum_{i<j}(-1)^{i+j}u\otimes[x_i,x_j]\wedge\cdots$, the terms being ordered as in the differential of the complex.

**Theorem (standard).** The standard resolution is a free resolution of $k$ over $\mathrm{U}(\mathfrak{g})$, so that for every $\mathfrak{g}$-module $M$

$$
\boxed{\;H^n(\mathfrak{g};M)\cong\operatorname{Ext}^n_{\mathrm{U}(\mathfrak{g})}(k,M), \qquad H_n(\mathfrak{g};M)\cong\operatorname{Tor}_n^{\mathrm{U}(\mathfrak{g})}(k,M)\;},
$$

where the homology of the complex $\Lambda_\bullet\mathfrak{g}\otimes M$ with the boundary obtained from the same formula computes the Tor groups; the functoriality in $\mathfrak{g}$ and in $M$ matches on both sides, and every short exact sequence $0\to M'\to M\to M''\to0$ of $\mathfrak{g}$-modules gives a long exact sequence of cohomology groups.

*Proof (outline).* The resolution is the tensor product of $\mathrm{U}(\mathfrak{g})$ with the Chevalley–Eilenberg complex, and it is a free resolution because the Poincaré–Birkhoff–Witt theorem identifies $\mathrm{U}(\mathfrak{g})\otimes\Lambda^n\mathfrak{g}$ as a free $\mathrm{U}(\mathfrak{g})$-module of the appropriate rank; applying the functor $\operatorname{Hom}_{\mathrm{U}(\mathfrak{g})}(-,M)$ returns the Chevalley–Eilenberg complex, and the identification with Ext and Tor is the definition of these groups through the free resolution over the enveloping algebra recalled in the introduction. The long exact sequence is the standard long exact sequence of Ext.

**Corollary.** Every identification in the previous section is a statement about extension groups: $H^1(\mathfrak{g};M)\cong\operatorname{Ext}^1_{\mathrm{U}(\mathfrak{g})}(k,M)$ classifies the extensions of $k$ by $M$ in the category of $\mathfrak{g}$-modules, that is the **short exact sequences** $0\to M\to E\to k\to0$ up to equivalence, which is the module-theoretic form of the definition of the derivations modulo inner ones; and $H^0(\mathfrak{g};M) = \operatorname{Hom}_{\mathrm{U}(\mathfrak{g})}(k,M)$.

**Remark (Lie algebra cohomology versus group cohomology).** For a discrete group $G$ and a $G$-module $N$, the cohomology $H^\bullet(G;N)$ is the right derived functor of the invariants $N\mapsto N^G$ in the category of $G$-modules, computed for instance by the bar resolution; the construction of the written *Group Cohomology* is therefore parallel to the present one with the group algebra $k[G]$ in place of the enveloping algebra $\mathrm{U}(\mathfrak{g})$ and with the complex of cochains $G^{n}\to N$ in place of the alternating cochains. The two theories have different interpretations — $H^2(G;N)$ classifies group extensions with non-abelian kernels, while $H^2(\mathfrak{g};M)$ classifies abelian Lie algebra extensions — and the passage between them requires the exponential and the comparison theorems of Van Est, which belong to Part III. Nothing in the present article is a statement about group cohomology, and conversely nothing in *Group Cohomology* is used here.

## The Semisimple Case: Whitehead's Lemmas

**Theorem (Whitehead's first and second lemmas, standard).** Let $\mathfrak{g}$ be a finite-dimensional semisimple Lie algebra over a field $k$ of characteristic zero and let $M$ be a finite-dimensional $\mathfrak{g}$-module. Then

$$
\boxed{\;H^1(\mathfrak{g};M) = 0, \qquad H^2(\mathfrak{g};M) = 0\;} .
$$

Consequently every derivation of $\mathfrak{g}$ with values in $M$ is inner, every extension of Lie algebras with finite-dimensional kernel splits — this is the theorem of Levi — and every finite-dimensional representation of $\mathfrak{g}$ is completely reducible from the cohomological point of view: $\operatorname{Ext}^1_{\mathrm{U}(\mathfrak{g})}(k,M) = 0$.

*Proof (outline).* The Casimir element $\Omega = \sum_ix_iy_i$ of *Universal Enveloping Algebras*, built from dual bases for the Killing form, is central and acts on $M$ as a $\mathrm{U}(\mathfrak{g})$-endomorphism. Define the **homotopy operator** $\digamma_{\mathrm{htp}}:C^n(\mathfrak{g};M)\to C^{n-1}(\mathfrak{g};M)$ by

$$
(\digamma_{\mathrm{htp}} f)(x_1,\dots,x_{n-1}) = \sum_i y_i\cdot f(x_i,x_1,\dots,x_{n-1}),
$$

for $n\geq1$. The identity $\Omega\cdot f = d\digamma_{\mathrm{htp}} f+\digamma_{\mathrm{htp}} df$ — computed by writing out the two sums and using the invariance of the form $\langle[x,y_i],y_j\rangle+\langle y_i,[x,y_j]\rangle = 0$ and the cocycle identity — show that a cocycle $f$ killed by $\Omega$ is a coboundary; and on the part of $M$ on which $\Omega$ acts by a non-zero scalar, every cochain can be scaled by the inverse. For $\mathfrak{g}$ semisimple and $M$ finite-dimensional, the Casimir acts on $H^1$ and $H^2$ through the invariants, where it acts by the eigenvalue $\langle\lambda,\lambda+2\rho\rangle$ of the constituent of highest weight $\lambda$, which vanishes only for the trivial constituent; the trivial constituent contributes nothing because $\mathfrak{g} = [\mathfrak{g},\mathfrak{g}]$ kills the one-dimensional invariants in degree one and because an invariant alternating two-form on a semisimple Lie algebra is zero. The two lemmas follow.

**Corollary.** For $\mathfrak{g}$ semisimple of characteristic zero, every finite-dimensional $\mathfrak{g}$-module is semisimple as a module over $\mathrm{U}(\mathfrak{g})$: the vanishing of $\operatorname{Ext}^1_{\mathrm{U}(\mathfrak{g})}(M,N)$ for finite-dimensional $M,N$ is the cohomological form of complete reducibility, and it is the argument by which the representation theory of *Representations of Lie Algebras* obtains the decomposition of every finite-dimensional representation into irreducibles.

**Remark (the trivial module and the higher degrees).** The argument above does not show that $H^n(\mathfrak{g};M) = 0$ for all $n\geq1$ with nontrivial finite-dimensional coefficients: the Casimir vanishes on the trivial constituents, and the higher cohomology $H^n(\mathfrak{g};k)$ for $n\ge3$ does not vanish in general. For a finite-dimensional semisimple $\mathfrak{g}$ of characteristic zero one has

$$
H^\bullet(\mathfrak{g};k)\cong\bigl(\Lambda^\bullet\mathfrak{g}^*\bigr)^{\mathfrak{g}},
$$

the **invariant alternating forms**; every invariant form is closed because the differential of an invariant form is again invariant and the contraction argument of the Whitehead lemma applies in degrees $\le2$, and no non-zero invariant form of positive degree is exact because $\mathfrak{g} = [\mathfrak{g},\mathfrak{g}]$ acts trivially on the trivial module so that an exact invariant form would have a primitive invariant form, which the structure theory excludes. The identification reduces the cohomology of a semisimple Lie algebra with trivial coefficients to a problem in invariant theory.

## The Cohomology of $\mathrm{SL}_2$ and the Invariant Forms

**Theorem (Koszul, standard).** Let $\mathfrak{g}$ be a finite-dimensional semisimple Lie algebra over a field of characteristic zero. Then the graded algebra $H^\bullet(\mathfrak{g};k)$ is an exterior algebra

$$
H^\bullet(\mathfrak{g};k)\cong\Lambda(\eta_1,\dots,\eta_r)
$$

on $r = \operatorname{rank}\mathfrak{g}$ generators, each of odd degree $2m_i+1$, where $m_1,\dots,m_r$ are the exponents of the Weyl group, that is the degrees $\deg P_i = m_i+1$ of a set of homogeneous generators of the ring of invariants $\operatorname{sym}(\mathfrak h)^W$ of the Harish-Chandra theorem; the generators are the primitive invariant forms. In particular $H^n(\mathfrak{g};k) = 0$ for even $n>0$, and $\dim H^{2m_i+1}\geq1$ for each exponent.

*Proof (outline).* By the previous remark the cohomology is the algebra of invariant forms, which is a graded-commutative algebra with a coproduct inherited from that of the exterior algebra and is connected; the theorem of Hopf–Borel on connected graded-commutative Hopf algebras of finite type over a field of characteristic zero states that such an algebra is a polynomial algebra on even generators or an exterior algebra on odd generators, and in the present case the algebra is finite-dimensional in each degree and vanishes in high degrees, so it is an exterior algebra; the number and the degrees of the generators are read off from the Poincaré series, which is $\prod_i(1+t^{2m_i+1})$ by the theorem of Chevalley on the invariants of the Weyl group, so that there are $r$ generators of degrees $2m_i+1$.

**Example (the computation for $\mathrm{SL}_2$).** Let $\mathfrak{g} = \mathrm{SL}_2(k)$ with the basis $e,f,h$ and the relations $[h,e] = 2e$, $[h,f] = -2f$, $[e,f] = h$, over a field of characteristic zero. The chain of the Chevalley–Eilenberg complex with trivial coefficients has dimensions $1,3,3,1$ in degrees $0,1,2,3$. The differential in degree one is injective — indeed

$$
(d\alpha)(e,f) = -\alpha([e,f]) = -\alpha(h), \qquad (d\alpha)(e,h) = -\alpha([e,h]) = 2\alpha(e), \qquad (d\alpha)(f,h) = -\alpha([f,h]) = 2\alpha(f),
$$

so that $d\alpha = 0$ forces $\alpha = 0$ — and the differential in degree two is zero, as a computation on the three basis two-forms shows using the Jacobi identity, while $d$ has no terms in degree three. Hence

$$
\dim H^0 = 1, \qquad H^1 = 0, \qquad H^2 = 0, \qquad \dim H^3 = 1,
$$

so that $H^\bullet(\mathrm{SL}_2;k) = k$ in degrees $0$ and $3$ and vanishes otherwise. These dimensions were confirmed by an explicit computation of the ranks of the three differentials on the basis of alternating cochains, with the exact arithmetic of the structure constants displayed above. The single generator in degree three is the class of the invariant three-form

$$
\omega(x,y,z) = \langle[x,y],z\rangle,
$$

the **Killing form three-cocycle**: it is alternating, it satisfies $(d\omega)(x,y,z,w) = 0$ by the invariance $\langle[x,y],z\rangle = \langle x,[y,z]\rangle$ of the form and the Jacobi identity, and it is not a coboundary because the cohomology vanishes in degree two. For $\mathrm{SL}_2$ the rank is one and the Weyl group of type $A_1$ has the single exponent $m_1 = 1$, giving the single generator in degree $2\cdot1+1 = 3$ in agreement with the computation.

**Remark (the general linear algebra).** The same computation for $\mathrm{SL}_n$ gives generators of degrees $3,5,7,\dots,2n-1$, matching the exponents $1,2,\dots,n-1$ of the symmetric group, and for $\mathrm{SO}_{2m}$ it gives the generators of degrees $3,7,\dots,4m-5$ together with the two "half-spin" generators of degrees $2m-1$; the degrees of the primitive invariants are the degrees that appear in the theory of the characteristic classes of the compact groups, a statement whose geometric development belongs to Part II. The Lie algebra cohomology computed here is the algebraic source of those degrees.

## Cohomology with Coefficients in the Adjoint Module

**Proposition.** Let $\mathfrak{g}$ be a Lie algebra over $k$. Then

$$
\boxed{\;H^1(\mathfrak{g};\mathfrak{g})\cong\operatorname{Der}(\mathfrak{g})/\operatorname{Inn}(\mathfrak{g})\;},
$$

the **outer derivations** of $\mathfrak{g}$, which is zero when $\mathfrak{g}$ is semisimple of characteristic zero, and is the space of the "infinitesimal automorphisms modulo the inner ones" in general; the group $H^2(\mathfrak{g};\mathfrak{g})$ is the space of the **infinitesimal deformations** of $\mathfrak{g}$ up to equivalence.

*Proof.* The first statement is the special case $M = \mathfrak{g}$ of the description of $H^1$; the derivations of the Lie algebra are the derivations of *Automorphisms and Derivations of Algebras* restricted to the Lie structure, and the inner ones are $\operatorname{ad}_x$. For the second, a two-cochain with values in $\mathfrak{g}$ defines a bracket $[x,y]_t = [x,y]+t\digamma_{\mathrm{map}}(x,y)$ on the $k[t]/(t^2)$-module $\mathfrak{g}\otimes k[t]/(t^2)$, and the Jacobi identity of the deformed bracket is exactly the cocycle identity for $\digamma_{\mathrm{map}}$; two deformations are equivalent when the corresponding cocycles differ by a coboundary, the coboundary being the change of the bracket produced by a linear change of the basis.

**Corollary.** For a semisimple Lie algebra of characteristic zero, $H^1(\mathfrak{g};\mathfrak{g}) = H^2(\mathfrak{g};\mathfrak{g}) = 0$: every derivation is inner and every infinitesimal deformation is trivial, so that $\mathfrak{g}$ is **rigid** in the sense of deformation theory; the first non-trivial deformation classes occur for the nonsemisimple algebras, the classical example being the deformation of the two-dimensional non-abelian Lie algebra into the family of its "quantised" variants, whose cohomological description is the subject of *Deformation Quantization*, written in the category *Higher Algebra* below and applied to the Poisson structure of the symmetric algebra of the dual.

**Remark (the adjoint cohomology and the Casimir).** The vanishing of $H^1(\mathfrak{g};\mathfrak{g})$ for semisimple $\mathfrak{g}$ is the statement that the adjoint representation is rigid; the Casimir element supplies the cohomological proof in the same way as for the Whitehead lemmas, and the same element computes the second cohomology of $\mathfrak{g}$ with coefficients in $\mathfrak{g}$ in the modular case, where the vanishing fails and the "outer" derivations and the deformations of the algebra measure the failure of complete reducibility.

## The Cohomology of the Material Lie Algebra $\mathfrak u(2)$

**Theorem (the cohomology of $\mathfrak u(2)$).** Let $\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$ over $\mathbb R$. Then
$$
H^{\bullet}(\mathfrak u(2);\mathbb R)=\Lambda(\eta_1)\otimes\Lambda(\omega_3)\cong\Lambda(\eta_1,\omega_3),
$$
an exterior algebra on two generators of degrees $1$ and $3$. The dimensions are
$$
\dim H^{0}=1,\quad \dim H^{1}=1,\quad \dim H^{2}=0,\quad \dim H^{3}=1,\quad \dim H^{4}=1,
$$
and $H^{n}=0$ for $n\ge5$.

*Proof.* For a direct sum $\mathfrak g_1\oplus\mathfrak g_2$ the exterior algebra splits, $\Lambda^{n}(\mathfrak g_1\oplus\mathfrak g_2)^{*}\cong\bigoplus_{p+q=n}\Lambda^{p}\mathfrak g_1^{*}\otimes\Lambda^{q}\mathfrak g_2^{*}$, and the Chevalley–Eilenberg differential of the direct sum is the sum of the two differentials; over a field the Künneth theorem gives
$$
H^{\bullet}(\mathfrak g_1\oplus\mathfrak g_2;\mathbb R)\cong H^{\bullet}(\mathfrak g_1;\mathbb R)\otimes H^{\bullet}(\mathfrak g_2;\mathbb R).
$$
For the one-dimensional abelian algebra $\mathfrak u(1)$ the complex is $\Lambda^\bullet\mathfrak u(1)^{*}$ with zero differential, so $H^{\bullet}(\mathfrak u(1);\mathbb R)=\Lambda(\eta_1)$ with $\eta_1$ of degree $1$. For $\mathfrak{su}(2)$ the computation of the exterior algebra on the invariants with the Koszul theorem gives $H^{\bullet}(\mathfrak{su}(2);\mathbb R)=\Lambda(\omega_3)$ with $\omega_3$ of degree $3$, the class of the Killing-form three-cocycle $\omega(x,y,z)=K(x,[y,z])$; the rank is one and the exponent of the Weyl group of $A_1$ is $m_1=1$, so the generator has degree $2m_1+1=3$, as in the computation for $\mathfrak{sl}_2$ in the previous section. The tensor product is the displayed exterior algebra; the fourth degree is $\eta_1\wedge\omega_3$ and there is no higher degree.

**Corollary (no nontrivial central extension by $\mathbb R$).** Since $H^{2}(\mathfrak u(2);\mathbb R)=0$, every central extension of $\mathfrak u(2)$ by the trivial module $\mathbb R$ splits. The same vanishing holds for $\mathfrak u(1,1)$ and $\mathfrak{gl}_2(\mathbb R)$, whose complexification is $\mathfrak{gl}_2(\mathbb C)$ and whose derived algebra is $\mathfrak{sl}_2(\mathbb R)$, and more generally for a finite-dimensional reductive material Lie algebra with a centre of dimension at most one.

*Proof.* For a finite-dimensional reductive algebra $\mathfrak g=\mathfrak s\oplus\mathfrak z$ in characteristic zero, the Künneth formula and the Whitehead lemmas give
$$
H^{2}(\mathfrak g;\mathbb R)=H^{2}(\mathfrak s;\mathbb R)\oplus H^{1}(\mathfrak s;\mathbb R)\otimes H^{1}(\mathfrak z;\mathbb R)\oplus H^{2}(\mathfrak z;\mathbb R).
$$
The first summand vanishes by Whitehead and the second because $H^{1}(\mathfrak s;\mathbb R)=0$; the third is $\Lambda^{2}\mathfrak z^{*}$, which vanishes when $\dim\mathfrak z\le1$. For $\mathfrak u(1,1)$ and $\mathfrak{gl}_2(\mathbb R)$ the derived algebra is $\mathfrak{sl}_2(\mathbb R)$ and the centre has dimension one, so the three summands vanish. The identification of $H^{2}$ with equivalence classes of central extensions of $\mathfrak g$ by $\mathbb R$ with trivial $\mathfrak g$-module structure is the low-degree statement of the present article.

**Remark (a centre of dimension two).** For a material Lie algebra with a centre of dimension $r\ge2$ the summand $H^{2}(\mathfrak z;\mathbb R)=\Lambda^{2}\mathfrak z^{*}$ is nonzero. An example is $A=\mathbb C^{n}$ with the coordinatewise conjugation: then $A^{-}=i\mathbb R^{n}$ is abelian of dimension $n$, $H^{2}(A^{-};\mathbb R)=\Lambda^{2}(\mathbb R^{n})^{*}$ has dimension $n(n-1)/2$, and there are nontrivial central extensions by $\mathbb R$ for $n\ge2$. The vanishing for $\mathfrak u(2)$ is therefore a consequence of the one-dimensional centre, not of the semisimplicity of the derived algebra alone.

**Theorem (the general reductive material case).** Let $\mathfrak g^{-}=\mathfrak s\oplus\mathfrak z$ be finite-dimensional reductive over $\mathbb R$ with $\mathfrak s$ semisimple of rank $r_{s}$ and $\mathfrak z$ abelian of dimension $d$. Then
$$
H^{\bullet}(\mathfrak g^{-};\mathbb R)\cong \Lambda(\eta_1,\dots,\eta_d)\otimes\Lambda(\omega_{2m_1+1},\dots,\omega_{2m_{r_s}+1}),
$$
the first $d$ generators of degree $1$ from the centre and the last $r_s$ of odd degrees $2m_i+1$ from the semisimple part, with $m_i$ the exponents of the Weyl group of $\mathfrak s$. In particular $H^{2}(\mathfrak g^{-};\mathbb R)\cong\Lambda^{2}\mathfrak z^{*}$, of dimension $d(d-1)/2$.

*Proof.* The Künneth formula of the first theorem, the Koszul theorem for the semisimple part over $\mathbb R$ (the same proof as over $\mathbb C$, with the field of characteristic zero), and the zero differential on the abelian part. The degree-two part is the tensor product of degree-two classes: there are none from the semisimple part, none from a semisimple degree-one class times a central degree-one class, and the central two-forms $\Lambda^{2}\mathfrak z^{*}$ remain. For $\mathfrak u(n)$ the semisimple part is $\mathfrak{su}(n)$ of rank $n-1$ and exponent set $\{1,2,\dots,n-1\}$, so the cohomology is the exterior algebra on generators of degrees $1,3,5,\dots,2n-1$ and the total dimension is $2^{n}$.

**Remark (the cohomology and the gauge anomaly).** The cohomology $H^{\bullet}(\mathfrak g;\mathbb R)$ with trivial coefficients is a representation-independent invariant of the Lie algebra: its degree-two part classifies central extensions, its degree-three semisimple part is generated by the Killing-form three-cocycle, and all of it is built from the bracket and an invariant form. The gauge-anomaly coefficient of a chiral gauge theory is a different object: it is the invariant symmetric trilinear form on the gauge Lie algebra obtained by evaluating the trace in the representation of the chiral fermions,
$$
\mathop{\mathrm{tr}}\nolimits_{\mathrm{rep}}\bigl(T^{a}\{T^{b},T^{c}\}\bigr),
$$
which depends on the representation and on the chiral content, is symmetric in $a,b,c$ for a single irreducible representation, and enters the anomaly as the contraction of that tensor with the gauge fields. It is not a class in $H^{2}(\mathfrak g;\mathbb R)$ with trivial coefficients and it is not determined by the Lie algebra structure; the physics treatment is the physics-owned [Anomalies and Anomaly Cancellation](../articles_physics/anomalies-and-anomaly-cancellation.html), and the BRST differential of the gauge theory is the physics-owned [BRST Symmetry in Biquaternionic Form](../articles_physics/brst-symmetry-in-biquaternionic-form.html). The present cohomology is the algebraic background: it says that the central extension of the gauge Lie algebra is trivial for the classical material sectors, and it says nothing about the representation-dependent anomaly coefficient.


## Summary

Let $\mathfrak{g}$ be a Lie algebra over a field $k$ and $M$ a $\mathfrak{g}$-module. The **Chevalley–Eilenberg complex** has $C^n(\mathfrak{g};M) = \operatorname{Hom}_k(\Lambda^n\mathfrak{g},M)$ with the differential combining the action on $M$ with the bracket, and $d^2 = 0$ by the Jacobi identity, the associativity of the action, and the antisymmetry of the cochains; the cohomology is $H^\bullet(\mathfrak{g};M)$. The exterior product of forms makes $C^\bullet(\mathfrak{g};k) = \Lambda^\bullet\mathfrak{g}^*$ a differential graded algebra and gives the cup product on cohomology with coefficients in tensor products. In low degrees, $H^0$ is the invariants, $H^1$ is the derivations modulo the inner ones, $H^2$ classifies the abelian extensions of $\mathfrak{g}$ by $M$ , with trivial coefficients, the central extensions, while $H^3$ carries obstructions. The standard free resolution $\mathrm{U}(\mathfrak{g})\otimes\Lambda^\bullet\mathfrak{g}\to k$ identifies $H^n(\mathfrak{g};M)$ with $\operatorname{Ext}^n_{\mathrm{U}(\mathfrak{g})}(k,M)$ and the homology with $\operatorname{Tor}$, connecting the theory to the module category and— and this is a different theory from the group cohomology of the *Group Cohomology*, which is computed from a group algebra and related to the present theory only by the exponential and the comparison theorems of Part III. For finite-dimensional semisimple $\mathfrak{g}$ of characteristic zero the **Whitehead lemmas** give $H^1(\mathfrak{g};M) = H^2(\mathfrak{g};M) = 0$ for finite-dimensional $M$, with the Casimir element and its homotopy operator as the tool, hence the complete reducibility of the finite-dimensional representations; the cohomology with trivial coefficients is the algebra of invariant forms, $H^\bullet(\mathfrak{g};k)\cong(\Lambda^\bullet\mathfrak{g}^*)^{\mathfrak{g}}$, which by the theorem of Koszul is an exterior algebra on generators of degrees $2m_i+1$ given by the exponents $m_i$ of the Weyl group, vanishing in even degrees. For $\mathrm{SL}_2$ the complex has dimensions $1,3,3,1$ and the cohomology is $k$ in degrees $0$ and $3$, generated by the Killing form three-cocycle, a computation confirmed by explicit rank computation on the alternating cochains. With coefficients in the adjoint module, $H^1(\mathfrak{g};\mathfrak{g})$ is the outer derivations and $H^2(\mathfrak{g};\mathfrak{g})$ the infinitesimal deformations, both zero for semisimple $\mathfrak{g}$ of characteristic zero, so that such an algebra is rigid.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathfrak{g},\mathfrak h,\mathfrak n$ | Lie algebras |
| $M,N$ | $\mathfrak{g}$-modules |
| $\Lambda^n\mathfrak{g}$ | $n$-th exterior power |
| $C^n(\mathfrak{g};M) = \operatorname{Hom}_k(\Lambda^n\mathfrak{g},M)$ | Chevalley–Eilenberg cochains |
| $d$, $d^2 = 0$ | differential, Jacobi identity |
| $H^n(\mathfrak{g};M)$ | Lie algebra cohomology |
| $H_\bullet(\mathfrak{g};M)$ | Lie algebra homology |
| $M^{\mathfrak{g}}$ | invariants, $H^0$ |
| $\operatorname{Der}(\mathfrak{g},M)$, $\operatorname{Inn}$, $\operatorname{Out}$ | derivations, inner, outer |
| $\mathrm{U}(\mathfrak{g})\otimes\Lambda^\bullet\mathfrak{g}$ | standard resolution of $k$ |
| $\operatorname{Ext}^n_{\mathrm{U}(\mathfrak{g})}(k,M)$, $\operatorname{Tor}$ | extension and torsion groups |
| $(\Lambda^\bullet\mathfrak{g}^*)^{\mathfrak{g}}$ | invariant forms |
| $\Omega = \sum_ix_iy_i$ | Casimir element, tool of the Whitehead lemmas |
| $\rho$, $m_i$, $W$ | half-sum of positive roots, exponents, Weyl group |
| $\omega(x,y,z) = \langle[x,y],z\rangle$ | Killing form three-cocycle |


## Further Reading

- Claude Chevalley and Samuel Eilenberg, "Cohomology theory of Lie groups and Lie algebras", *Transactions of the American Mathematical Society* **63** (1948), 85–124, for the complex, the differential and the identification with the extension groups.
- Jean-Louis Koszul, "Sur les opérateurs de dérivation dans un anneau", *Comptes Rendus de l'Académie des Sciences de Paris* **225** (1947), 217–219, and "Homologie et cohomologie des algèbres de Lie", *Bulletin de la Société Mathématique de France* **78** (1950), 65–127, for the invariant forms and the structure of the cohomology ring.
- J. H. C. Whitehead, "Certain equations in the algebra of a semi-simple infinitesimal group", *Quarterly Journal of Mathematics* **8** (1937), 220–237, for the two lemmas bearing his name; and Jean-Pierre Serre, *Lie Algebras and Lie Groups* (Springer, 1992), for the Casimir proof.
- Jacques Dixmier, *Enveloping Algebras* (North-Holland, 1977), for cohomology of Lie algebras with coefficients, the standard resolution and the proof of the identification with Ext.
- [Central Extensions of the Material Lie Algebra: $H^2(\mathfrak{u}(2);\mathbb{R})=0$ and the Parity Lock Outside It](../articles_physics/central-extensions-of-the-material-lie-algebra-and-the-parity-lock.html), the physics companion for the material sector, the parity lock and the anomaly coefficient.
- Armand Borel, "Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts", *Annals of Mathematics* **57** (1953), 115–207, for the Hopf–Borel structure theorem used in the exterior-algebra description.
- Jean-Pierre Serre, *Cohomologie galoisienne* (Springer, 1965), and the standard source for the comparison of the cohomology of a group with that of its Lie algebra: W. T. van Est, "Group cohomology and Lie algebra cohomology in Lie groups", *Indagationes Mathematicae* **15** (1953), 484–504, for the comparison theorem deferred to Part III.
- Nathan Jacobson, *Lie Algebras* (Dover, 1979), for the structure theory, the Killing form and the derivations used in the last sections.
