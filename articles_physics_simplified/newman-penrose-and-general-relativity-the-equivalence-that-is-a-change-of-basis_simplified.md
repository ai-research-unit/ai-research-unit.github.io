# __Newman–Penrose and General Relativity: The Equivalence That Is a Change of Basis (simplified)__

----> <a href="../articles_physics/newman-penrose-and-general-relativity-the-equivalence-that-is-a-change-of-basis.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Newman–Penrose formalism is exactly equivalent to tensor general relativity — the same metric, connection and curvature resolved in a null tetrad — and that equivalence is an equivalence of theories, whereas the biquaternion embedding of the null frame is only an embedding of a frame: the algebra supplies no connection, no curvature determination and no field equations, so it is not a theory of gravity.

**Symbols:** $g_{\imath\jmath}$ the metric, $\Gamma_{abc}=(\nabla_ae_b)\cdot e_c$ the connection coefficients antisymmetric in the last two indices, $\mathrm{Riem}$ the Riemann tensor, $\mathrm{Ri}$ its trace, $\mathrm{Weyl}$ the trace-free part; $l,n,m,\bar m$ the null tetrad legs; $\kappa,\sigma,\rho,\tau,\pi,\varsigma_{\mathrm{nps}},\mu,\jmath$ the twelve complex spin coefficients (the connection in the null basis); $\tilde{Ξ}_{0},\dots,\tilde{Ξ}_{4}$ the five complex Weyl scalars; $\digamma_{\mathrm{npo},00},\digamma_{\mathrm{npo},11},\digamma_{\mathrm{npo},22}$ the real and $\digamma_{\mathrm{npo},01},\digamma_{\mathrm{npo},02},\digamma_{\mathrm{npo},12}$ the complex Ricci scalars, $\Lambda$ the curvature scalar; $\mathbb B$ the biquaternion algebra, $S$ the spin space, $\sigma=\sqrt2\,i$ the shared normalisation of the two real null legs; $\mathcal M$ the manifold.

## The Load-Bearing Ideas

### 1. The equivalence with tensor general relativity is a change of basis

The local geometry is carried by $g_{\imath\jmath}$, its Levi-Civita connection and the curvature tensors built from them; the Newman–Penrose formalism resolves the same objects in a null basis and adds nothing: the connection becomes twelve complex spin coefficients $\kappa,\sigma,\rho,\tau$ (built on the gradient of $l$) and $\pi,\varsigma_{\mathrm{nps}},\mu,\jmath$ (built on the gradient of $n$), the Weyl tensor becomes five complex scalars $\tilde{Ξ}_0,\dots,\tilde{Ξ}_4$, and the Ricci tensor becomes four real and three complex scalars, $\digamma_{\mathrm{npo},00},\digamma_{\mathrm{npo},11},\digamma_{\mathrm{npo},22}$ and $\Lambda$ real, $\digamma_{\mathrm{npo},01},\digamma_{\mathrm{npo},02},\digamma_{\mathrm{npo},12}$ complex. Nothing is added and nothing taken away; the equivalence is trivial in the sense that it is a change of basis — the same tensors, the same equations, a different frame.

### 2. The two bijections, and the counting that closes

The Weyl bijection is ten real to five complex: a tensor with the Riemann symmetries has twenty independent components, trace-freeness imposes ten conditions — one for each symmetric pair of indices — leaving ten, which a fixed tetrad resolves into five complex scalars. The connection bijection is twenty-four real to twelve complex: a metric-compatible connection in a frame has coefficients antisymmetric in the last two indices, so six real numbers per tetrad direction and $6\times4=24$ real, i.e. twelve complex. The Ricci bijection is ten real to four real and three complex: the symmetric Ricci tensor has ten components, resolved into four real and three complex scalars. The three counts exhaust the twenty independent components of the Riemann tensor — $10$ Weyl, $9$ trace-free Ricci, $1$ scalar — so the bookkeeping closes, which is what a change of basis means.

### 3. The chain of two arrows: only the first is an equivalence of theories

The logic is two arrows in sequence, $(\mathcal M,g)\leftrightarrow(\text{null-tetrad components})\leftrightarrow(\mathbb B,\text{zero divisors},S)$, and almost every over-reading comes from running them together. The first arrow is an equivalence of theories: it is the bijection just counted, in either direction, at every point and for every metric — whatever tensor general relativity says, the null-tetrad components say, and conversely. The second arrow is the section's contribution and is not an equivalence of theories: it is an embedding of the formalism's kinematic data into the algebra, the four legs being the four zero divisors and the tetrad the matrix-unit basis. The second arrow is exact at the level of the frame, not at the level of the theory, and it was never claimed to be; the dynamical content of general relativity — the connection as a solution-dependent object, the Weyl tensor as determined by the metric, the field equations — is not carried by it.

### 4. Three senses of "equivalent"

Three different statements share one word, and keeping them apart is most of the work of the article.

| Sense | Statement | Holds here? |
| --- | --- | --- |
| theory-level | two formulations have the same solutions and the same predictions | Newman–Penrose and tensor general relativity: yes, trivially |
| frame-level | two descriptions of the same data differ by a choice of basis | the null tetrad and the matrix-unit basis: yes, up to $\sqrt2\,i$ |
| representation-level | two structures live on the same vector space with different forms | $\mathbb C^{4}$ with the conformal group's Hermitian form of inertia $(2,2)$, and $\mathbb C^{4}$ as the algebra with its symmetric bilinear norm |

The first row is the equivalence of the formalism with general relativity; the second is what the section proves; the third is a fact about vector spaces that the section uses and does not need. No row says the biquaternion algebra is a theory of gravity: a theory needs field equations, and the algebra has none.

### 5. What "exact" means, the residual frame choice, and what a stronger claim would require

"Exact" is a statement about one object, the null frame: the four legs are the algebra's matrix-unit basis up to $\sqrt2\,i$, verified directly, and the identity is used rather than admired — the multiplication table of the legs follows and gives a physical reading to $ln=nl=0$, the two real null directions annihilating each other. But the word does not cover anything downstream of the frame: the connection is not selected by the algebra, the Weyl tensor is not determined by it, and the field equations are absent from it. Even at the frame level there is a qualification: a corner basis has three parameters and a null tetrad has six, so the identification holds in a representative — the unit-boost frame, in which the two real legs share one normalisation $\sigma=\sqrt2\,i$ — and the boost that destroys the common factor is itself an automorphism of the bilinear form. For the algebra to be a theory of gravity rather than a home for a frame, three things would have to hold and none does: the algebra would have to select a connection (it supplies only the six-real-dimensional bivector subspace and the tetrad in which the connection is read); it would have to determine the curvature (it hosts $\mathrm{sym}^{4}S$, where the self-dual Weyl spinor lives, but says nothing about which element a solution produces); and it would have to impose the field equations (there are none, so the twelve coefficients and the five scalars are tied to one another by no identity the algebra supplies). A future derivation of any one of these would change the status of the claim, and the section would then have to be rewritten rather than extended.

## What the Article Does Not Claim

It does not claim the biquaternion algebra is a theory of gravity: it has no field equations. It does not claim the embedding of the frame is an equivalence of theories: it is exact only at the frame level. It does not claim "exact" covers the connection, the Weyl tensor or the dynamics: it covers the null frame only. It does not claim the identification is basis-free: it holds in the unit-boost representative, with three parameters against the tetrad's six. It does not claim the algebra selects a connection, determines curvature, or imposes field equations.

## Five-Sentence Summary

1. Newman–Penrose is tensor general relativity in a null basis, with twelve complex spin coefficients, five complex Weyl scalars and seven Ricci scalars.
2. The counts close: twenty Riemann components split as ten Weyl, nine trace-free Ricci and one scalar, and the connection's twenty-four real components are twelve complex.
3. The chain has two arrows, and only the first — to null-tetrad components — is an equivalence of theories.
4. The second arrow embeds the frame into the algebra exactly, up to $\sqrt2\,i$ and a choice of representative, and no further.
5. A theory of gravity would need the algebra to select a connection, determine curvature and impose field equations, and it does none of the three.

## One-Sentence Version

Newman–Penrose equals tensor general relativity by a change of basis, while the biquaternion embedding of its null frame is exact only as a frame and leaves the connection, the curvature and the field equations outside the algebra.

## What This Simplification Omits

- The full multiplication table of the tetrad legs; the detailed verification of the $\sqrt2\,i$ identification; the ledger article's item-by-item account; the notation and further reading.

Kept: the claim; the symbol list; the change-of-basis equivalence; all three bijections and the closing count; the two arrows; the table of three senses; the meaning of "exact" with its representative qualification; the three requirements of a stronger claim; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null direction of the tetrad's flagpole, and the projection read is the spin weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
