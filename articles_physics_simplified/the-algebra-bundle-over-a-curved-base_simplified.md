# __The Algebra Bundle over a Curved Base (simplified)__

----> <a href="../articles_physics/the-algebra-bundle-over-a-curved-base.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The bundle the gravity series records as missing is the bundle associated to the orthonormal frame bundle by the algebra's own automorphism group, $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$; its fibres are algebras because the gluing is by inner automorphisms; it needs no spin structure, because $\Lambda$ and $-\Lambda$ induce the same automorphism; and the one-sided Dirac field is a different bundle with a different gluing, which is where $w_{2}$ enters.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra, $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ its material and informational sectors; $P\to M$ the oriented orthonormal frame bundle of $g$ with structure group $\mathrm{SO}_{+}(1,3)$; $g_{\alpha\beta}$ its transition functions and $\Lambda_{\alpha\beta}$ a lift to $\mathrm{SL}(2,\mathbb{C})$; $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ the algebra bundle; $\tilde E_{\Phi,\imath}$ the frame field; $w_{2}$ the second Stiefel–Whitney class; $S_{\pm}$ the two chiral halves.

## The Load-Bearing Ideas

1. An associated bundle glues by a group that acts on the fibre. When the group acts by algebra automorphisms, the product survives the gluing fibrewise, and that — not the dimension count — is what makes the fibres algebras.

2. Every automorphism of $\mathbb{B}=\mathsf{M}_{2}(\mathbb{C})$ is inner, so $\mathrm{Aut}(\mathbb{B})=\mathrm{PGL}(2,\mathbb{C})\cong\mathrm{SO}_{+}(1,3)$, six real dimensions.

3. $\Lambda$ and $-\Lambda$ induce the same automorphism, so the structure group is $\mathrm{SO}_{+}(1,3)$ and not its double cover: no lift of the transition functions is needed, hence **no spin structure and no condition on $w_{2}$**. The algebra bundle exists over every oriented, time-oriented Lorentzian four-manifold, including $T^{2}\times S^{2}$, which admits no spin structure at all.

4. Two actions of the same group are not interchangeable. The automorphism action $Q\mapsto\Lambda Q\Lambda^{-1}$ preserves the product and descends, and is the gluing of the frame, the connection and the material sector. The left action $Q\mapsto\Lambda Q$ preserves neither and does not descend, and is the gluing of the Dirac and Weyl fields; it is two copies of the Weyl spinor, $-1$ acts as $-1$, and the bundle needs the double cover.

5. $\mathcal{B}\cong(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$: the scalar line and the bivectors, not $TM\oplus TM$. Triviality follows from a trivial $TM$ and not conversely; the criterion the article uses is the existence of a global frame, and $T^{2}\times S^{2}$ is the case where the frame and the spinor bundle both fail and the bundle of algebras exists anyway.

6. The bundle comes with no metric, no selected frame, no connection and no split into chiral halves. The Dirac field being "an element of $\mathbb{B}$" is a statement about the fibre and stays true; the gluing of the Dirac field is not the gluing of the algebra.

## One-Sentence Version

The missing bundle is the frame bundle associated to the algebra by its own automorphism group, its fibres are algebras because inner automorphisms preserve the product, and it exists without a spin structure — the double cover is needed by the one-sided field, not by the algebra.

## What This Simplification Omits

- The explicit quotient construction with its cocycle check; the discussion of the norm-preserving two-sided action and why the bundle does not need it; the section-versus-global-frame argument in full; the notation table and the further reading.

Kept: the claim; the symbol list; the five steps and their costs; the Skolem–Noether descent to $\mathrm{SO}_{+}(1,3)$; the invisible sign and why the *algebra* bundle needs no spin structure, with the scope stated: the one-sided field does; the two-action table and the reason the left action fails; $\mathcal{B}\cong(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$ and why not $TM\oplus TM$; the four-base table; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the local frame, and the projection read is the transition.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
