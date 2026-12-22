# __Informational-Material Synthesis: The Two Sectors and Their Comparison__

## Introduction

**Informational-Material Synthesis** is the general theory of the pair $(A^{+},A^{-})$ of sectors of a finite-dimensional unital associative real algebra with involution $(A,\sigma)$, and of the comparison between the two sectors. It is the fourth category of Part V. The material sector $A^{-}$ alone is [Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html); the synthesis adds what concerns the two sectors together: the exchange, the forms and norms on both sectors, the shared spectrum and the symmetric functions, the invariant identity, the two group actions, the null cones, the idempotents and the squaring map, and the classification of what transfers and what does not.

**Scope and division of labour.** The synthesis is the theory of the pair $(A^{+},A^{-})$, not a merge of [Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html) with Material Theory. It defines no probability space, random variable, state, channel, measurement or entropy, and no physical model, energy, mass, time, dynamics or conservation law. Its general sources are Part I (involutions, the self-adjoint and anti-Hermitian parts, the positive cone and the unitary elements), Part IV (quadratic forms, signatures, the Krein companion) and the general Material Theory articles for the sector $A^{-}$. The particular instance is the series [Informational-Material Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html) on the pair $(\mathbb B_\Psi,\mathbb B_\Phi)$; the general series does not replace it, and every biquaternion identity is quoted as an instance of a general statement or named as special to that algebra.

## The General Object

Let $A$ be a finite-dimensional unital associative real algebra and let $\sigma$ be an involution of $A$, that is, a real-linear anti-automorphism with $\sigma^{2}=\mathrm{id}$. The two sectors are the eigenspaces
$$
A^{+}=\{x\in A:\sigma(x)=x\},\qquad
A^{-}=\{x\in A:\sigma(x)=-x\}.
$$
Since $2$ is invertible in $\mathbb R$, $A=A^{+}\oplus A^{-}$ with $x=\tfrac12(x+\sigma(x))+\tfrac12(x-\sigma(x))$. The subspace $A^{+}$ is the **informational sector** and $A^{-}$ is the **material sector**; neither is in general a subalgebra. The commutator $[x,y]=xy-yx$ closes on $A^{-}$; on the other products one has $[A^{+},A^{+}]\subseteq A^{-}$, $[A^{+},A^{-}]\subseteq A^{+}$ and $[A^{-},A^{-}]\subseteq A^{-}$. The symmetrised product $x\bullet y=\tfrac12(xy+yx)$ gives the complementary inclusions, and the full product splits through the four sector products. The letters $\mathbb B_\Psi$ and $\mathbb B_\Phi$ are reserved for the biquaternion instance; a general statement writes $A^{+}$ and $A^{-}$.

The algebra carries a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$. In the principal instances $N$ is multiplicative (an algebra norm) and $H$ is a positive definite form compatible with the involution; the statements below name multiplicativity or compatibility where they are used. The restrictions of $N$ and $H$ to $A^{\pm}$ are written $N^{\pm}$ and $H^{\pm}$.

**Standing hypotheses.** Only when a statement names one of the following:

- **(H-iso)** $\sigma$ is an isometry of $H$: $H(\sigma x,\sigma y)=H(x,y)$.
- **(N-iso)** $\sigma$ is an isometry of $N$: $N(\sigma x)=N(x)$ when $N$ is real-valued; in a complex-valued instance the matching condition is $N(\sigma x)=\overline{N(x)}$.
- **(N-mult)** $N$ is multiplicative: $N(xy)=N(x)N(y)$.
- **(H-compat)** $H(xy,z)=H(y,\sigma(x)z)$ for all $x,y,z\in A$.
- **(trace)** $\tau:A\to\mathbb R$ is a cyclic linear functional, $\tau(xy)=\tau(yx)$; a normalisation such as $\tau(1)=1$ is imposed only where a statement uses it. In a complex-valued instance $\tau$ is read through its real and imaginary parts. The companion form is $P(x,y)=\tau(xy)$.
- **(fs)** $J_0\in\operatorname{End}(A)$ is a fundamental symmetry for $H$: $J_0^{2}=\mathrm{id}$ and $H(J_0x,y)=H(x,J_0y)$. The companion form is $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$.

The general theory treats the pair of sectors with the two forms $(N,H)$; the companions $P$ and $\mathrm{Kr}$ exist only when the additional structure (a cyclic trace, a fundamental symmetry) is present. In the quadratic instances the trace functional and the linear coefficient of the reduced polynomial agree up to normalisation: on the quaternion and split-quaternion algebras the coefficient is the trace $\tau(x)=\operatorname{tr}(x)$ with $\tau(1)=2$ (twice the scalar part on the quaternions), while on the biquaternion algebra it is $\tau(x)=2\,\mathrm{Sc}(x)$ with $\tau(e_t)=2$, and the cyclic functional of the companion form $P$ normalised at the identity is $\mathrm{Sc}$, with $\mathrm{Sc}(e_t)=1$.

**The reduced polynomial.** For a degree-two element $x\in A$ (an element whose reduced polynomial is quadratic) the reduced polynomial is
$$
p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x),\qquad
x^{2}=\tau(x)x-\nu(x)1,
$$
with discriminant $\Delta(x)=\tau(x)^{2}-4\nu(x)$. The coefficient $\tau(x)$ is the linear coefficient (the trace in the quadratic instances) and $\nu(x)$ is the constant coefficient (the norm in the quadratic instances). In the real standing setting the coefficients are real scalars and are fixed by $\sigma$; in a complexified centre such as $\mathbb C$ inside $\mathbb B$, the coefficients may be complex and $\sigma$ may act on them by conjugation. The parity of a central coefficient under $\sigma$ is therefore a hypothesis or an instance, not a consequence of $x\in A^{\pm}$; the general statements about it are in [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html).

## The Comparison Questions

The series answers six questions, one for each thematic group of articles.

1. **What moves the sectors linearly?** An exchange is a real-linear isomorphism $J$ with $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$ and $J\sigma=-\sigma J$. An exchange exists exactly when $\dim A^{+}=\dim A^{-}$ and can then be chosen with $J^{2}=-\mathrm{id}$. A multiplicative exchange is left multiplication $J=L_j$ by a central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$; it exists only when the centre contains such an element. The central exchange maps the non-radial set of one sector to the non-radial set of the other and scales the reduced polynomial by $j$ and $-1$; the orthogonality of the two sectors is the separate question of when $\sigma$ is an isometry of $H$ or of $N$.
2. **What are the forms and norms on the two sectors?** The restrictions $N^{\pm}$, $H^{\pm}$ with their polar forms, their inertias, the companions $P$ and $\mathrm{Kr}$, the conditions for $P=\pm H$ and $\mathrm{Kr}=\pm N$ on a sector, the positive cone of $A^{+}$ and the absence of a cone in $A^{-}$.
3. **What are the spectrum and the invariant identity?** The reduced polynomial $p_x$ on each sector, its two symmetric functions and its discriminant; the cyclic identity $\tau(ux\sigma(u))=\tau(x)$ for $u\sigma(u)=1$; the preservation of $N$ and the four sector readings of $(\tau,N)$.
4. **Which group actions act on the sectors?** Unitary similarity by $U_\sigma=\{u:u\sigma(u)=1\}$ and the unit-norm congruence by $G_N=\{g:|N(g)|=1\}$; the inclusion $U_\sigma\subseteq G_N$, the common intersection, the preservation table, and the orbits.
5. **How do null cones, idempotents and the squaring map behave?** The two null cones $\mathcal N^{\pm}$, the squaring map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$, its norm identity $N(Sx)=N(x)^{2}$ and its image in $-C_+$; the absence of non-zero idempotents in $A^{-}$ and the correspondence between degree-two elements of $A^{-}$ with $\nu=0$ and idempotents of $A^{+}$ under a central anti-fixed trace coefficient.
6. **What transfers?** The closing classification of statements true on both sectors verbatim, statements changing sign under an exchange, structures present on one side only, and statements that do not transfer.

## The Order of the Series

The series has a lead, fourteen thematic articles, a closing classification article and four instance articles.

1. [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html)
2. [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html)
3. [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html)
4. [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html)
5. [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html)
6. [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html)
7. [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html)
8. [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html)
9. [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html)
10. [The Orbits of the Two Actions on the Two Sectors](the-orbits-of-the-two-actions-on-the-two-sectors.html)
11. [The Null Cones, the Idempotents and the Squaring Map](the-null-cones-idempotents-and-the-squaring-map.html)
12. [The Null Cones of the Two Sectors](the-null-cones-of-the-two-sectors.html)
13. [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html)
14. [The Idempotents of the Informational Sector and the Material Null Cone](the-idempotents-of-the-informational-sector-and-the-material-null-cone.html)
15. [What Transfers Between the Two Sector Theories](what-transfers-between-the-two-sector-theories.html)
16. [The Two Sectors of the Quaternion and Split-Quaternion Algebras](the-two-sectors-of-the-quaternion-and-split-quaternion-algebras.html)
17. [The Two Sectors of the Matrix Algebras](the-two-sectors-of-the-matrix-algebras.html)
18. [The Biquaternion Sectors as an Instance of the Synthesis](the-biquaternion-sectors-as-an-instance-of-the-synthesis.html)
19. [Examples and Computed Tables for the Two Sectors](examples-and-computed-tables-for-the-two-sectors.html)

The biquaternion series [Informational-Material Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html) is the instance at $A=\mathbb B$ and $\sigma={}^{*}$.

## Limits

The theory is pure algebra: the algebra, the involution, the product and its sector split, the quadratic forms and their restrictions, the reduced polynomial and its coefficients, the subsets and the group actions. No physical energy, mass, momentum, time, units, spacetime metric, dynamics, Hamiltonian, conservation theorem or Noether theorem is defined. The word *conservation* is used only as the name of invariance under a named group action. No probability space, state, channel, measurement, POVM, register, entropy, relative entropy or trace-one normalisation is defined; the state and entropy content belongs to the informational series and the physics corpus. The positive cone of $A^{+}$ is treated as the algebraic cone of sums $a\sigma(a)$, not as a state space.

## Summary

Informational-Material Synthesis is the general theory of the pair $(A^{+},A^{-})$ of sectors of a finite-dimensional unital associative real algebra with involution $(A,\sigma)$ and of the comparison between them. It treats the exchange between the sectors, their orthogonality, the restrictions of the quadratic forms $N$ and $H$ and the companions $P$ and $\mathrm{Kr}$, the reduced polynomial and the invariant identity, unitary similarity and unit-norm congruence, the two null cones, the idempotents and the squaring map, and the classification of what transfers. Its particular instance is the biquaternion synthesis series on $(\mathbb B_\Psi,\mathbb B_\Phi)$. It is placed in Part V after Material Theory, and it defines no physical model, state, probability or entropy.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,\sigma)$ | finite-dimensional unital associative real algebra with involution |
| $A^{+},A^{-}$ | informational and material sectors |
| $N,H$ | non-degenerate and positive definite quadratic forms on $A$ |
| $N^{\pm},H^{\pm}$ | restrictions to the two sectors |
| $\tau,\nu,\Delta$ | linear and constant coefficients of the reduced polynomial and its discriminant |
| (H-iso), (N-iso), (N-mult), (H-compat) | the standing hypotheses |
| (trace), $\tau$, $P(x,y)=\tau(xy)$ | cyclic functional and its companion form |
| (fs), $J_0$, $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$ | fundamental symmetry and its companion form |
| $U_\sigma,G_N$ | unitary and unit-norm groups |
| $S(x)=x^{2}$ | squaring map $A^{-}\to A^{+}$ |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | the biquaternion instance of the two sectors |

## Further Reading

- [Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The lead of the material sector, the general theory of $A^{-}$.
- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The eigenspace decomposition and the product split.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html). The involution, the commutator and the graded structure.
- [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The Jordan structure of $A^{+}$.
- [Informational-Material Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html). The biquaternion instance.
- [Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The general informational category of Part V, adjacent to the synthesis and not merged with it.
