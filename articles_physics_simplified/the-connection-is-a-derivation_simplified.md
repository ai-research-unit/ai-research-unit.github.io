# __The Connection Is a Derivation (simplified)__

----> <a href="../articles_physics/the-connection-is-a-derivation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A one-form defines a product-preserving connection on the algebra bundle if and only if it takes values in the derivations of $\mathbb{B}$, which are the inner ones and form the six-real-dimensional scalar-free subspace $\mathbb{C}\mathfrak{k}$; the corpus's connection already takes values there, so it is already the algebra bundle's connection, and what remains a genuine condition is metric compatibility.

**Symbols:** $\mathbb{B}=\mathsf{M}_{2}(\mathbb{C})$ the biquaternion algebra; $\mathrm{Der}(\mathbb{B})=\mathbb{B}/\mathbb{C}e_t=\mathfrak{sl}(2,\mathbb{C})$ the derivations; $\mathbb{C}\mathfrak{k}$ the scalar-free subspace, the span of $\vec e_{\imath}$ and $i\vec e_{\imath}$; $\vec\Gamma_{\imath}$ the connection one-form; $\omega_{ab\imath}$ the spin connection; $N_{\mathrm{cont},k\imath\jmath}$ the contorsion; $\mathrm{PGL}(2,\mathbb{C})$ the automorphism group.

## The Load-Bearing Ideas

1. Every derivation of $\mathsf{M}_{2}(\mathbb{C})$ is inner, $Q\mapsto[X,Q]$, with kernel the centre, so $\mathrm{Der}(\mathbb{B})=\mathbb{B}/\mathbb{C}e_t=\mathfrak{sl}(2,\mathbb{C})$: three complex dimensions, six real, the corpus's scalar-free subspace.

2. A transport $Q\mapsto Q+dt\,[X,Q]$ is multiplicative because the commutator obeys the Leibniz rule, $[X,QQ']=[X,Q]Q'+Q[X,Q']$; and differentiating any multiplicative one-parameter family gives a derivation. Hence **product-preserving if and only if derivation-valued**.

3. The scalar direction fails on purpose: transport along $e_t$ is $Q\mapsto(1+\theta\,dt)Q$, a dilation, and $(1+\theta\,dt)(QQ')\neq\bigl((1+\theta\,dt)Q\bigr)\bigl((1+\theta\,dt)Q'\bigr)$ at first order. That is why the condition is *traceless*, and why $\mathbb{B}/\mathbb{C}e_t$ and not $\mathbb{B}$.

4. Route Three writes $\vec\Gamma_{\imath}$ "in the Lie subspace", and the Lie subspace is $\mathbb{C}\mathfrak{k}=\mathrm{Der}(\mathbb{B})$. So the third clause of the debt sentence — "and its connection" — has been false since that article was written, in the opposite direction to the one assumed: the bundle was missing, the connection was not.

5. Derivation-valuedness is weaker than metric compatibility. Metric compatibility makes $\omega_{ab\imath}$ antisymmetric in the frame pair, which puts it in $\mathfrak{so}(1,3)\cong\mathrm{Der}(\mathbb{B})$; the converse fails, because a contorsion that is not totally antisymmetric gives a derivation-valued connection that is not metric compatible. Metric compatibility cuts the twenty-four contorsion components to four.

6. The holonomy of the connection lies in $\mathrm{Aut}(\mathbb{B})=\mathrm{PGL}(2,\mathbb{C})$, because the path-ordered exponential of a derivation-valued one-form is a product-preserving map. That is the precise sense of the corpus's remark that the holonomy leaves the algebra.

## One-Sentence Version

A connection preserves the fibre product exactly when its one-form is a derivation, the derivations are the scalar-free subspace, and the corpus's connection already lives there — so the connection was never missing, only the citation was.

## What This Simplification Omits

- The full converse proof by differentiating a one-parameter family; the comparison with the associated-bundle definition; the two worked checks (the flat rigid frame and a metric-compatible tetrad); the notation table and further reading.

Kept: the claim; the symbol list; the derivation space and its identification with the scalar-free subspace; the Leibniz proof in both directions; the dilation argument; the corpus sentence and its inversion; the contorsion count; the holonomy statement; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the connection's own frame, and the projection read is the derivation's value.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
