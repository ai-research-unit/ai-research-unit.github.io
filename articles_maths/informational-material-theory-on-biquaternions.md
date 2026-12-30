# __Informational-Material Theory on Biquaternions: The Common Setting__

## Introduction

This is the lead of **Informational-Material Theory on Biquaternions**, the biquaternion particular case of the Part V theory at
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),
\qquad
{}^{*}=\overline{{}^{\natural}},
$$
where ${}^{\natural}$ is quaternion conjugation and the bar is coefficient conjugation. The general theory is [Foundations of Informational-Material Theory](foundations-of-informational-material-theory.html). The block is the only detailed instance of the finite-dimensional theory in the corpus, and it is the biquaternion presentation of $M_2(\mathbb C)$.

The block has three theory series: [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) and [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html). This lead states the common setting they share. It adds no structure layer, defines no channel, measurement or entropy, and uses no physical model.

**Scope.** The parent heading is the biquaternion counterpart of the Part V Foundations category. The three `####` Foundations groups below this lead — The Common Object, The Two Sectors and the Exchange, and Classification of the Finite-Dimensional Cases — are the consolidated biquaternion instances of the Part V Foundations groups. The general definitions stay in Part V; the biquaternion articles verify them at $\mathbb B$ with explicit coordinates and tables.

## The Algebra and the Carrier

The basis of $\mathbb B$ is $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb C$, with
$$
e_t^2=e_t,\qquad \vec e_k^2=-e_t,\qquad \vec e_x\vec e_y=\vec e_z
$$
cyclically. The central imaginary $i$ satisfies $i^2=-1$ and commutes with every element. An element is written
$$
\tilde Q=Q_te_t+\vec Q,\qquad Q_t=Q_t^0+iQ_t^1,\qquad \vec Q\in\mathbb C^3,
$$
or in the four real blocks
$$
\tilde Q=q_te_t+q'_t\,ie_t+\vec q+i\vec q',
\qquad q_t,q'_t\in\mathbb R,\quad \vec q,\vec q'\in\mathbb R^3.
$$
The algebra is $\mathbb B\cong M_2(\mathbb C)$; the Peirce basis at the direction $\vec e_z$ gives the matrix units and the Pauli representation, [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html).

The carrier is $S=\mathbb C^2$. For a primitive idempotent $\tilde\Pi_{\mathrm{id}}$, the left ideal $S=\mathbb B\tilde\Pi_{\mathrm{id}}$ is minimal and is the spinor module. The three layers are:

| layer | object | biquaternion notation |
|---|---|---|
| carrier module | $\mathbb C^2$, a spinor modulo phase | $S=\mathbb B\tilde\Pi_{\mathrm{id}}$ |
| operator algebra | $M_2(\mathbb C)$ | $\mathbb B$ |
| state space | positive trace-one elements of $\mathrm{Herm}_2(\mathbb C)$ | the state slice of $\mathbb B_\Psi$ |

The chain $S\to\mathbb B\to\mathbb B_\Psi$ is the carrier, the operator algebra and the informational sector; the state space is the positive trace-one slice of the third. The general definitions of the sector are [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html).

## The Sectors and the Common Object

The Hermitian conjugation ${}^{*}$ cuts $\mathbb B$ into the informational sector and the material sector:
$$
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=\tilde Q\}=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\},
$$
$$
\mathbb B_\Phi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=-\tilde Q\}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\}.
$$
Both have real dimension four, $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$, and ${}^{*}=+\mathrm{id}$ on $\mathbb B_\Psi$ and $-\mathrm{id}$ on $\mathbb B_\Phi$. The decomposition is the averaging formula
$$
\tilde Q=\tfrac12(\tilde Q+\tilde Q^{*})+\tfrac12(\tilde Q-\tilde Q^{*}).
$$
The general closure table is [The Product Split Between the Two Sectors](the-product-split-between-the-two-sectors.html).

The four forms are the positive definite $H$, the non-degenerate quaternionic norm $N$, and the companions $P(x,y)=\tau_{0}(xy)$ and $\mathrm{Kr}(x,y)=H(J_0x,y)$ with $J_0={}^{\natural}$, where $\tau_{0}=\mathrm{Sc}$ is the cyclic functional normalised at the identity, $\tau_{0}(e_t)=1$. On the two sector bases their restrictions give the following Gram data:

| form | $\mathbb B_\Psi$ | $\mathbb B_\Phi$ | whole algebra (realified) |
|---|---|---|---|
| $H$ | $(4,0)$ | $(4,0)$ | $(8,0)$ |
| $P$ | $(4,0)$ | $(0,4)$ | $(4,4)$ |
| $N$ | $(1,3)$ | $(3,1)$ | $(4,4)$ |
| $\mathrm{Kr}$ | $(1,3)$ | $(1,3)$ | $(2,6)$ |

The restriction table is $P=H$, $N=\mathrm{Kr}$ on $\mathbb B_\Psi$ and $P=-H$, $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$. The forms, their Gram matrices, the identities $H\pm N$ and the source table are in [The Common Object on the Biquaternion Algebra: Space, Star, Forms, Trace and Cone](the-common-object-on-the-biquaternion-algebra.html); the algebra source is [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html).

The canonical trace is $\tau=2\,\mathrm{Sc}=2\tau_{0}$; it is cyclic, complex-valued on $\mathbb B$ and real on $\mathbb B_\Psi$, with $\tau(e_t)=2$ and $\tau(\tilde\Pi_{\mathrm{id}})=1$ for a rank-one Hermitian idempotent, so $P=\tfrac12\tau(xy)$. The positive cone is
$$
C=\{q_te_t+i\vec q':q_t\ge|\vec q'|\}\subseteq\mathbb B_\Psi,
$$
with order unit $e_t$ and pointedness from the matrix model. The material sector $\mathbb B_\Phi$ has no positive cone. A state is an element of $C$ with $2\,\mathrm{Sc}(\tilde\rho)=1$, equivalently
$$
\tilde\rho=\tfrac12(e_t+i\vec r\cdot\mathbf e),\qquad |\vec r|\le1.
$$
States, entropy and channels are defined in the Informational series, [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html); this lead does not redefine them.

## The Exchange and the Products

The central element $ie_t$ gives the exchange
$$
J=L_{ie_t},\qquad J(\tilde Q)=i\tilde Q,\qquad
J(\mathbb B_\Phi)=\mathbb B_\Psi,\quad J(\mathbb B_\Psi)=\mathbb B_\Phi,\quad J^2=-\mathrm{id}.
$$
It is central, so $J(\tilde Q_1\tilde Q_2)=(J\tilde Q_1)\tilde Q_2=\tilde Q_1(J\tilde Q_2)$, and it anticommutes with the star: $(J\tilde Q)^{*}=-J(\tilde Q^{*})$. On the coordinates it sends $(q_t,q'_t,\vec q,\vec q')\mapsto(-q'_t,q_t,-\vec q',\vec q)$, so a material element with coordinates $(q'_t,\vec q)$ has image with informational coordinates $(q_t,\vec q')=(-q'_t,\vec q)$. On the forms, $H$ and $\mathrm{Kr}$ are preserved while $P$ and $N$ are negated.

The product of two material elements splits as
$$
\tilde Q_1\tilde Q_2=\tilde Q_1\bullet\tilde Q_2+\tfrac12[\tilde Q_1,\tilde Q_2],
\qquad \tilde Q_1\bullet\tilde Q_2\in\mathbb B_\Psi,\quad [\tilde Q_1,\tilde Q_2]\in\mathbb B_\Phi,
$$
with $[\tilde Q_1,\tilde Q_2]=2\vec q_1\times\vec q_2\in\mathbb B_\Phi$ and the symmetrized part in $\mathbb B_\Psi$. Consequently $\mathbb B_\Phi\cong\mathfrak u(2)$ is a Lie algebra under the commutator and not a Jordan algebra under the symmetrized product; $\mathbb B_\Psi$ is a Jordan algebra under the symmetrized product and not a Lie algebra under the commutator. Neither sector is closed under the plain product. The full statement is [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html) and, in general, [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html).

## The Standing Hypotheses

The six standing hypotheses are stated once in [The Standing Hypotheses](the-standing-hypotheses.html). At $\mathbb B$ they hold as follows:

| label | biquaternion verification |
|---|---|
| (H-iso) | $H(\tilde Q^{*},\tilde R^{*})=H(\tilde Q,\tilde R)$ |
| (N-iso) | $N(\tilde Q^{*})=\overline{N(\tilde Q)}$ |
| (N-mult) | $N(\tilde Q\tilde R)=N(\tilde Q)N(\tilde R)$ |
| (H-compat) | $H(\tilde Q\tilde R,\tilde S)=H(\tilde R,\tilde Q^{*}\tilde S)$ |
| (trace) | $\tau=2\,\mathrm{Sc}$ cyclic and real on $\mathbb B_\Psi$ |
| (fs) | $J_0={}^{\natural}$ is a fundamental symmetry for $H$; $\mathrm{Kr}(x,y)=H(J_0x,y)$ |

The verifications are in [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html). A hypothesis is in force only when a statement names it; no implication among them is used.

## The Classification

The finite-dimensional classification is [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). Its minimal complex case is $M_2(\mathbb C)$: a complex $\mathrm C^{*}$-algebra carrying noncommutativity and the finite-dimensional information structure contains a block $M_n(\mathbb C)$ with $n\ge2$, so its complex dimension is at least $4$, and the bound is attained at $n=2$ with one block. Since $\mathbb B\cong M_2(\mathbb C)$, $\mathbb B$ is that minimal complex case. The commutative algebra $\mathbb C\oplus\mathbb C$ has complex dimension $2$ and nontrivial projections, but fails noncommutativity; dimension and projections alone do not give the bound. The real-type comparison places $M_2(\mathbb R)$ below the complex case and $\mathbb H$ at a trivial Hermitian sector $\mathbb R$. The biquaternion verification is [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

## The Three Series

The block has the following target tree:

| `####` group | `#####` groups | entries |
|---|---|---:|
| The Common Object | — | 1 |
| The Two Sectors and the Exchange | — | 1 |
| Classification of the Finite-Dimensional Cases | — | 1 |
| Informational Theory on Biquaternions | The Informational Sector; Channels and Measurements; Composite Systems and Registers; Entropy and Information; Protocols; Thermality and Information Thermodynamics; Asymptotics and Tensor Powers | 23 |
| Material Theory on Biquaternions | The Material Sector; Forms and Signatures; N-Regularity and Radiality; Congruence and Orbits; Analysis on a Material Sector | 14 |
| The Two Sectors and Informational-Material Relations on Biquaternions | Forms and Norms Compared; Spectrum, Invariants and the One Identity; Similarity and Congruence; Cones, Idempotents and Squaring; Transfer and Limits; The Sign of the Norm; Instances and Examples | 9 |

The informational series has no `Instances` group: its single instance article, [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), sits in `The Informational Sector`, where the Part V group of that name lives. The material series has no `Instances` group either: the whole series is the biquaternion instance, and the Part V Material `Instances` group already lists [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The synthesis series keeps `Instances and Examples`.

There is no biquaternion Probability and Ergodic Theory series. Part V's probability wing is a general classical and operator theory; the biquaternion block has no probability content, and the classical asymptotic theorems are already represented by the lifts in the informational series.

## Limits

This lead is algebraic. It defines the algebra, the sectors, the forms, the trace, the cone, the exchange and the standing hypotheses, and it points to the series. It does not define a channel, a measurement or an entropy (those are in the Informational series), does not develop the material sector (that is the Material series), and does not compare the sectors (that is The Two Sectors series). The words *informational*, *material* and *sector* are algebraic names. Nothing here asserts a physical model, a spacetime, a dynamics or that one sector is more fundamental than the other.

## Summary

The block is the biquaternion instance of Part V at $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ with ${}^{*}=\bar{\cdot}\circ{}^{\natural}$. The sectors $\mathbb B_\Psi$ and $\mathbb B_\Phi$ are the $\pm1$-eigenspaces of the star, of real dimension four each. The four forms $H,P,N,\mathrm{Kr}$ restrict to the two sectors with the inertias of the table above; the trace is $2\,\mathrm{Sc}$; the positive cone lies in $\mathbb B_\Psi$. The central exchange $J=L_{ie_t}$ satisfies $J^2=-\mathrm{id}$ and anticommutes with the star. The six hypotheses hold at $\mathbb B$. The minimal complex case is $M_2(\mathbb C)$. The block has three series of 23, 14 and 9 entries beneath the three Foundations groups.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B$ | $\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ |
| ${}^{*}$ | Hermitian conjugation $\bar{\cdot}\circ{}^{\natural}$ |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | informational and material sectors |
| $S=\mathbb B\tilde\Pi_{\mathrm{id}}$ | carrier $\mathbb C^2$ |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | algebra basis |
| $H,P,N,\mathrm{Kr}$ | the four forms |
| $J=L_{ie_t}$ | the central exchange |
| $J_0={}^{\natural}$ | quaternion conjugation, fundamental symmetry |
| $C$ | positive cone in $\mathbb B_\Psi$ |

## Further Reading

- [Foundations of Informational-Material Theory](foundations-of-informational-material-theory.html). The Part V lead of the general theory.
- [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html). The Part V informational category.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html). The Part V material category.
- [The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html). The Part V comparison category.
- [The Common Object on the Biquaternion Algebra: Space, Star, Forms, Trace and Cone](the-common-object-on-the-biquaternion-algebra.html). The consolidated biquaternion common object.
- [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html). The consolidated biquaternion sectors and exchange.
- [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html). The minimality and real-type comparison.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The algebra source for the two sectors.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The algebra source for the forms.
