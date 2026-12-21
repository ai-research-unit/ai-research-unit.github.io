
# __Split-Biquaternion Null Quadric and Projective Geometry__

## Introduction

The split biquaternion algebra carries a split complex valued norm, a real Euclidean form as its real part, and a Hermitian form of inertia $(4,4)$; the projectivisation of the last is a smooth quadric of Kleinian type in $\mathbb{P}^7$, and the zero divisor set of the algebra projects to a pair of maximal linear subspaces of that quadric. This article treats the zero divisor locus and its rank-one description, the Segre structure and its degeneration, the projective null quadric of the Hermitian form, and the relations to the projective geometry of the biquaternions and to the Lorentzian geometry. The algebra and the forms are used from *Split-Biquaternion Algebra*, *Split-Biquaternion Norm and Invertibility* and *Split-Biquaternion Rotations and the Lorentz Group*, where the split-biquaternion norm, its polarisation and the real forms with their inertias are established; the geometric picture of a single algebra is in *Split-Biquaternion Geometry*.

The treatment is purely mathematical. No physics is invoked; the projective and quadric language is that of *Quadratic Forms and Polarisation* and of *Pseudo-Riemannian and Lorentzian Geometry*, cited rather than reproduced.

## The Null Cone of the Split-Biquaternion Norm

**Theorem.** The split-biquaternion norm $\langle\cdot\rangle_{\natural}$ is **anisotropic**: $\langle\tilde{Q}\rangle_{\natural} = 0$ if and only if $\tilde{Q} = 0$. Consequently the null cone of $\langle\cdot\rangle_{\natural}$ is the single point $\{0\}$.

This is established in *Split-Biquaternion Norm and Invertibility*; the reason is that $\mathrm{Re}\,\langle\tilde{Q}\rangle_{\natural} = R(\tilde{Q})$ is a sum of squares of the eight real coordinates, vanishing only at the origin.

The set of elements that are not units is nevertheless large, and it is cut out by $\langle\cdot\rangle_{\natural}$ taking a zero divisor value rather than the value zero. This is the essential difference from the biquaternion case, where the zero divisors are exactly the null cone of an isotropic form over $\mathbb{C}$; here the split-biquaternion norm is anisotropic and the non-invertible elements are described by the vanishing of one split complex component.

## The Rank-One Description and the Zero Divisor Locus

**Definition.** An element $\tilde Q_1 \neq 0$ is a **zero divisor** if there is a nonzero $\tilde Q_2$ with $\tilde Q_1\tilde Q_2 = 0$ or $\tilde Q_2\tilde Q_1 = 0$. The **zero divisor locus** is the set $Z \subset \mathbb{B}_{\mathrm{spl}}$ of zero divisors together with $0$.

**Theorem.** $\tilde{Q}$ is a zero divisor if and only if $\langle\tilde{Q}\rangle_{\natural}$ is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$, equivalently if and only if one of the two idempotent components vanishes:

$$
\boxed{\;
Z = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \cup \mathbb{H} \tilde\Pi_{\mathrm{id},--} = \{\tilde{Q}_+ = 0\} \cup \{\tilde{Q}_- = 0\}
\;}.
$$

Each of the two sets is a four-dimensional real subspace, and they meet only at the origin.

**Proof.** The split-biquaternion norm is multiplicative and the inverse formula $\tilde{Q}^{-1} = \tilde{Q}^{\natural}\langle\tilde{Q}\rangle_{\natural}^{-1}$ holds, so $\tilde{Q}$ is invertible exactly when $\langle\tilde{Q}\rangle_{\natural}$ is invertible in $\mathbb{C}_{\mathrm{spl}}$; the non-invertibles are the elements whose split-biquaternion norm is $0$ or a nonzero zero divisor of $\mathbb{C}_{\mathrm{spl}}$. Since $\langle\tilde{Q}\rangle_{\natural} = N_+(\tilde{Q})\tilde\Pi_{\mathrm{id},++} + N_-(\tilde{Q})\tilde\Pi_{\mathrm{id},--}$ with $N_\pm(\tilde{Q}) = \sum_\mu (q_\mu\pm q'_\mu)^2$, the split-biquaternion norm is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$ exactly when one of $N_\pm$ vanishes, and a sum of squares vanishes exactly when all its terms do, that is when $\tilde{Q}_\pm = 0$.

**Definition.** An element is of **rank one** if it generates a minimal left ideal, that is if the left ideal $\mathbb{B}_{\mathrm{spl}}\tilde{Q}$ is one of the two minimal left ideals.

**Theorem.** The nonzero zero divisors are exactly the elements of rank one. Explicitly, every nonzero zero divisor is $\tilde{Q} = u \tilde\Pi_{\mathrm{id},++}$ or $\tilde{Q} = u \tilde\Pi_{\mathrm{id},--}$ with $u \in \mathbb{H} \setminus \{0\}$, and the two families are the two minimal left ideals.

**Proof.** $\mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},++} = \mathbb{H} \tilde\Pi_{\mathrm{id},++}$ is minimal, since its annihilator contains $\tilde\Pi_{\mathrm{id},--}$; and $\mathbb{B}_{\mathrm{spl}}\tilde{Q}$ is minimal exactly when $\tilde{Q}$ is a zero divisor, because writing $\tilde{Q} = (\tilde{Q}_+,\tilde{Q}_-)$ the ideal is the pair of ideals $(\mathbb{H}\tilde{Q}_+,\mathbb{H}\tilde{Q}_-)$, which is minimal precisely when one component vanishes, each factor $\mathbb{H}$ being a division algebra so that a single nonzero component generates all of it.

The rank-one description here is thus a **single-quaternion** parametrisation, $\tilde{Q} = u \tilde\Pi_{\mathrm{id},++},\quad \tilde{Q} = u \tilde\Pi_{\mathrm{id},--}$, in which only one quaternion parameter occurs — the degenerate counterpart of the outer product $uv^{T}$ of the biquaternion case, in which two independent spinor parameters occur. The reason is structural: $\mathbb{H}$ is a division algebra, so no nonzero element of a single factor is a zero divisor, and the rank-one elements are exactly those killed by one of the two central idempotents.

## The Projective Null Quadric

**Definition.** The **projective null quadric** of the algebra is the projectivisation of the null cone of the Hermitian form $g$:

$$
\mathcal{Q}(g) = \left\{ [\tilde{Q}] \in \mathbb{P}(\mathbb{B}_{\mathrm{spl}}) : g(\tilde{Q}) = 0 \right\} \subset \mathbb{P}^7 , \qquad g(\tilde{Q}) = \sum_\mu (q_\mu^2 - q'{}^2_\mu) .
$$

**Theorem.** $\mathcal{Q}(g)$ is a smooth non-degenerate quadric of dimension $6$ and of Kleinian inertia $(4,4)$. It contains two families of maximal isotropic projective three-spaces, and through each point of $\mathcal{Q}(g)$ there passes exactly one member of each family. The two zero divisor ideals project to two anti-Hermitian maximal isotropic three-spaces, and these two lie in the same family.

**Proof.** The null cone of $g$ is a smooth irreducible hypersurface away from the origin because the gradient of $g$ is nonzero there; projectivising gives a smooth quadric of dimension $6$. The maximal totally isotropic subspaces of a non-degenerate form of inertia $(4,4)$ have dimension $4$, so their projectivisations are three-spaces; the two families and the incidence properties are the standard description of the maximal isotropic subspaces of a neutral form. The ideals are totally isotropic of dimension $4$ by *Split-Biquaternion Geometry*, so each projects to a maximal isotropic three-space.

The zero divisor locus thus has a projective description: it is not a hypersurface but the union of two anti-Hermitian linear three-spaces on the quadric, and the quadric is the unique smooth quadric of inertia $(4,4)$ up to projective equivalence.

## The Segre Embedding and Its Degeneration

In the biquaternion case the norm is the determinant and the nonzero null elements are the rank-one matrices $uv^{T}$; projectivising gives the **Segre embedding** $\mathbb{P}^1\times\mathbb{P}^1 \to \mathbb{P}^3$, whose image is the null quadric $Q^2$, and the two rulings are the two families of spinor lines. The split biquaternion case does not admit this description, and the reason is exact.

**Theorem.** There is no Segre embedding whose image is the projective zero divisor locus. Instead, the projectivised zero divisor locus splits as a disjoint union of two projective three-spaces,

$$
\boxed{\;
\mathbb{P}(Z) = \mathbb{P}(\mathbb{H}\tilde\Pi_{\mathrm{id},++}) \sqcup \mathbb{P}(\mathbb{H}\tilde\Pi_{\mathrm{id},--}) = \mathbb{P}^3 \sqcup \mathbb{P}^3
\;},
$$

with no incidence between them; the analogue of the rank-one outer product is the single-factor parametrisation $\tilde{Q} = u \tilde\Pi_{\mathrm{id},++},\quad \tilde{Q} = u \tilde\Pi_{\mathrm{id},--}$, and the analogue of the tensor product of two spinor spaces is absent.

**Proof.** The rank-one elements are parametrised by a single nonzero quaternion $u$, up to a real scalar, giving $\mathbb{P}(\mathbb{H}\tilde\Pi_{\mathrm{id},++}) \cong \mathbb{P}^3,\quad \mathbb{P}(\mathbb{H}\tilde\Pi_{\mathrm{id},--}) \cong \mathbb{P}^3$; two such projective points never coincide because the two ideals meet only at the origin, and no projectively invariant two-parameter factorisation exists, because $\mathbb{H}$ is a division algebra and its projective line $\mathbb{P}^1(\mathbb{H}) \cong S^4$ is not the $\mathbb{P}^1$ of the biquaternion spinors.

The Segre-type object that does appear is the biquaternion one transported through the idempotent decomposition: the biquaternion quadric $Q^2 = \mathbb{P}^1\times\mathbb{P}^1$ corresponds, under the Peirce decomposition, to a pair of quaternionic rank-one conditions, each of which is vacuous because $\mathbb{H}$ is a division algebra. In this sense the Segre structure does not degenerate into a different Segre structure; it vanishes, and the smooth quadric $\mathcal{Q}(g)$ of the previous section is the genuinely new object.

## The Relation to the Biquaternion Case

The biquaternion norm is $\sum Q_\mu^2$ with $Q_\mu \in \mathbb{C}$; over $\mathbb{C}$ it is the determinant of $M_2(\mathbb{C})$, its null cone is the zero divisor set, and its projectivisation is the Segre quadric $\mathbb{P}^1\times\mathbb{P}^1$. The realification $\mathrm{Re}\,N$ has split inertia $(4,4)$ and the Lorentzian slice is $\mathbb{B}_{\Psi}$ or $\mathbb{B}_{\Phi}$ up to sign. The split biquaternion norm is $\sum Q_\mu^2$ with $Q_\mu \in \mathbb{C}_{\mathrm{spl}}$; its real part is now positive definite rather than split, and the indefinite structure lives entirely in the Hermitian form $g$ and in the imaginary part $I$. The projective translations are: the Segre quadric $\mathbb{P}^1\times\mathbb{P}^1$ of the biquaternion case is replaced by the disjoint union $\mathbb{P}^3 \sqcup \mathbb{P}^3$; the Clifford algebra $\mathrm{Cl}(\mathbb{B},N)\cong M_4(\mathbb{C})$ of the biquaternion case is replaced by the Clifford algebra of the split complex form, whose real part is definite; and the Weyl spinor lines of the biquaternion case have no counterpart, because the two minimal left ideals contain quaternions rather than two-component spinors.

## The Relation to the Lorentzian Geometry

On the Lorentzian four-plane $\mathbb{B}_{\Phi}$ the Hermitian form restricts to $-q'{}^2_0+\sum_k q_k^2$ of inertia $(3,1)$, with null cone $q'{}^2_0 = \sum_k q_k^2$, while the split-biquaternion norm restricts to the positive definite form $q'{}^2_0+\sum_k q_k^2$ and has no null cone but the origin. Projectivising inside $\mathbb{P}(\mathbb{B}_{\Phi}) = \mathbb{P}^3$ gives a real quadric surface of inertia $(3,1)$, whose real points form a two-sphere $S^2$; the two-sphere is the boundary at infinity of the hyperbolic three-space carried by the timelike hyperboloid of $\mathbb{B}_{\Phi}$, as in *Split-Biquaternions and Hyperbolic Geometry*. The neutral planes $\mathbb{C}_{\mathrm{spl}}e_\mu \oplus \mathbb{C}_{\mathrm{spl}}e_\nu$ have inertia $(2,2)$, and their projective null quadrics contain real lines, the two rulings of the neutral case; the two inertias $(3,1)$ and $(2,2)$ are the two real forms of the same complex quadric, as recorded in *Split-Biquaternion Rotations and the Lorentz Group*.

**Theorem.** The projective null quadric of the Lorentzian slice $\mathbb{B}_{\Phi}$ is a smooth real quadric surface in $\mathbb{P}^3$ whose real points form $S^2$ and which contains no real line; the projective null quadric of a neutral plane is a smooth real quadric surface whose real points form a torus $S^1\times S^1$ and which contains two families of real lines.

**Proof.** In coordinates the Lorentzian form is $q'{}^2_0 - \sum_k q_k^2$, whose projectivised real zero set is the image of the unit sphere $S^2$ of the spacelike three-space; a non-degenerate quadratic form on $\mathbb{R}^4$ of inertia $(3,1)$ has no isotropic line, so no real line lies on its quadric. For inertia $(2,2)$ the form is $a_1^2 + a_2^2 - a_3^2 - a_4^2$, whose real isotropic lines separate into the two families $a_1 = \pm a_3$-type and, after the standard change of coordinates, form two copies of $S^1$; the real points form $S^1\times S^1$.

## Summary

The split biquaternion algebra carries the quaternionic norm $\langle\tilde Q\rangle_{\natural} = \sum_\mu Q_\mu^2$ with polarisation the $\mathbb{C}_{\mathrm{spl}}$-valued quaternionic form $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural} = \sum_\mu Q_{1\mu} Q_{2\mu}$, orthonormal on the unit basis; these, with the real part $R$ of inertia $(8,0)$, the imaginary part $I$ of inertia $(4,4)$ and the Hermitian form $g=\langle\cdot,\cdot\rangle_{*}$ of inertia $(4,4)$, are established in *Split-Biquaternion Norm and Invertibility*. The fourth form of the layer, the Krein form $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}$, has the same inertia $(4,4)$ and is not used here. The split-biquaternion norm is anisotropic, so its null cone is the origin; the non-invertible elements are instead those whose split-biquaternion norm is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$, and they form the union $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++} \cup \mathbb{H}\tilde\Pi_{\mathrm{id},--}$ of the two minimal left ideals, each a four-dimensional subspace, meeting only at the origin. These are exactly the elements of rank one, parametrised by a single quaternion as $\tilde{Q} = u \tilde\Pi_{\mathrm{id},++},\quad \tilde{Q} = u \tilde\Pi_{\mathrm{id},--}$, the degenerate counterpart of the biquaternion outer product $uv^{T}$. The projective null quadric of the Hermitian form is a smooth six-dimensional quadric of Kleinian inertia $(4,4)$ in $\mathbb{P}^7$, containing two families of maximal isotropic three-spaces, the ideals projecting to one member of each. The biquaternion Segre quadric $\mathbb{P}^1\times\mathbb{P}^1$ does not degenerate into another Segre structure but vanishes, and the projectivised zero divisor locus is the disjoint union $\mathbb{P}^3\sqcup\mathbb{P}^3$. On the Lorentzian four-plane $\mathbb{B}_{\Phi}$ the Hermitian form is Lorentzian of inertia $(3,1)$, its projectivised null cone has real points forming $S^2$ and contains no real line, and the split-biquaternion norm is positive definite there; on a neutral plane the quadric is a torus containing two families of real lines. The projective geometry of the split biquaternion system is thus affine and incidence-theoretic on the Lorentzian slices and disjoint-linear on the zero divisor locus, in contrast to the Segre and spinor geometry of the biquaternion case.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_\mu Q_\mu^2$ | Split-Biquaternion norm, the quaternionic norm |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural} = \sum_\mu Q_{1\mu}Q_{2\mu}$ | Quaternionic form, the polarisation of the norm |
| $R(\tilde{Q}), I(\tilde{Q})$ | Real part (Euclidean, $(8,0)$) and imaginary part ($(4,4)$) of $\langle\cdot\rangle_{\natural}$ |
| $g(\tilde Q_1,\tilde Q_2) = \langle\tilde Q_1,\tilde Q_2\rangle_{*} = \mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | Hermitian form, written $g$, inertia $(4,4)$ |
| $\langle\tilde Q\rangle_{*} = \sum_\mu(q_\mu^2 - q'{}^2_\mu)$ | Hermitian norm, inertia $(4,4)$ |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*} = Q_{1t}\bar Q_{2t} - \sum_k Q_{1k}\bar Q_{2k}$ | Krein form, inertia $(4,4)$, not used here |
| $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++}\cup\mathbb{H}\tilde\Pi_{\mathrm{id},--}$ | Zero divisor locus, union of two ideals |
| $Q_\mu, q_\mu, q'_\mu$ | Split complex coefficient and its two real parts |
| $\mathcal{Q}(g) \subset \mathbb{P}^7$ | Projective null quadric of $g$, dimension $6$ |
| $\mathbb{P}^1(\mathbb{H}) \cong S^4$ | The projective line over the quaternion division algebra, the analogue of the biquaternion spinor line |
| $\mathbb{P}(Z) = \mathbb{P}^3\sqcup\mathbb{P}^3$ | Projectivised zero divisor locus |
| $\tilde{Q} = u\tilde\Pi_{\mathrm{id},++},\quad \tilde{Q} = u\tilde\Pi_{\mathrm{id},--}$ | Rank-one (zero divisor) parametrisation |
| $\mathbb{B}_{\Psi}, \mathbb{B}_{\Phi}$ | Hermitian and anti-Hermitian subspaces, inertias $(1,3)$ and $(3,1)$ |
| $Q^2 = \mathbb{P}^1\times\mathbb{P}^1$ | The biquaternion Segre quadric, absent here |

## Further Reading

- Igor R. Shafarevich, *Basic Algebraic Geometry 1*, 3rd edition (Springer, 2013), for quadrics, their rulings and the Segre embedding.
- F. Reese Harvey, *Spinors and Calibrations* (Academic Press, 1990), for the null cones of the classical forms, their links and their rank-one descriptions.
- Max-Albert Knus, *Quadratic and Hermitian Forms over Rings*, Grundlehren der mathematischen Wissenschaften 294 (Springer, 1991), for quadratic and Hermitian forms over a ring with zero divisors and the associated Clifford algebras.
- Sigurdur Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (Academic Press, 1978), for quadrics of inertia $(n,m)$, their compact duals and the associated symmetric spaces.
