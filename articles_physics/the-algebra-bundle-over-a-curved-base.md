# __The Algebra Bundle over a Curved Base__

----> <a href="../articles_physics_simplified/the-algebra-bundle-over-a-curved-base_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The gravity series ends a structural sentence in the same way in four articles. The copies of the algebra over the points of the base "globalise to a bundle of algebras", and that bundle is then named as missing: *Horizons Without a Global Structure* says the bundle, its structure group and its connection "are not constructed here", *The Force Content of the Primordial Model* says the series "records [them] as not constructed", *The Unit Metric in the Biquaternion Universe* and *Introduction to the Biquaternion Universe* say the same. *The Gauge Identity, the Anomaly and the Axioms of the No-Scalar Case* states it as a boundary in its own words: "the copies globalise to a bundle of algebras whose construction, structure group and connection the series records as missing."

This article writes that object. It is short, because the object is standard: it is the bundle associated to the orthonormal frame bundle by the action of the algebra's own automorphism group on the algebra. Four of its five steps are already sentences of the corpus, and the fifth is a theorem about which action is used. What the article adds is the assembly, the structure group, the answer to whether the construction needs a spin structure — it does not — and the exact place where an obstruction remains, which is not in the algebra but in the one-sided field.

The article has one boundary and states it at once. It constructs the bundle of algebras and the fields that transform by the algebra's automorphisms. It does not construct the bundle of *one-sided* fields, the Dirac and Weyl fields, because their action is not an automorphism action; that bundle is the subject of *Two Obstructions: the Spin Structure and the Idempotent*, and its obstruction is the second Stiefel–Whitney class the corpus already names. The distinction between the two actions is the single most important thing in this article, and §*The Two Actions, and What Each Preserves* is where it is made.

What the article does not do is equally sharp. It does not select a metric, a frame, a connection or an action. The base is adopted and not derived; the frame is selected and not produced; the connection is the frame's and not the algebra's. Those boundaries belong to *Curved Spacetime and the Biquaternion Framework*, *The Gram Matrix as the Only Metric* and *The Einstein Field Equations in the Biquaternion Framework*, and nothing here moves them.

## The Five Steps

**The object, and what each step costs.**

| step | the object | cost |
|---|---|---|
| one | $P\to M$, the oriented orthonormal frame bundle of the metric $g$, structure group $\mathrm{SO}_{+}(1,3)$ | free for any Lorentzian metric |
| two | the action $Q\mapsto\Lambda Q\Lambda^{-1}$ of $\mathrm{SL}(2,\mathbb{C})$ on $\mathbb{B}$, descending to $\mathrm{SO}_{+}(1,3)$ | free, and the sign is the point: $\Lambda$ and $-\Lambda$ act identically |
| three | $\mathcal{B} = P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$, the associated bundle | free once steps one and two are fixed |
| four | $\mathcal{B}\cong(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$: the scalar line and the bivectors | free: these are the two pieces the conjugation action preserves |
| five | a connection on $\mathcal{B}$ compatible with the fibre product | a theorem, and the corpus's connection already satisfies it; *The Connection Is a Derivation* |

**What the word *bundle of algebras* actually requires.** A vector bundle glues its fibres by elements of $\mathrm{GL}(8,\mathbb{R})$ and says nothing about a product on them, so nothing prevents the product at one point from being unrelated to the product at another. An **associated** bundle glues by a group that acts on the fibre, and when that group acts by algebra automorphisms the product survives the gluing fibrewise. That is the whole content of the phrase, and it is a functor applied to a field the corpus already has.

**The assembly in one display.** With $\{U_{\alpha}\}$ a cover of $M$ over which $P$ trivialises, transition functions $g_{\alpha\beta}:U_{\alpha}\cap U_{\beta}\to\mathrm{SO}_{+}(1,3)$, and $\Lambda_{\alpha\beta}\in\mathrm{SL}(2,\mathbb{C})$ any lift, the bundle is

$$
\mathcal{B} \;=\; \Bigl(\bigsqcup_{\alpha} U_{\alpha}\times\mathbb{B}\Bigr)\Big/\!\sim ,
\qquad
(x,Q)\sim\bigl(x,\,g_{\alpha\beta}(x)\,Q\,g_{\alpha\beta}(x)^{-1}\bigr),
$$

the product on each fibre being the algebra's own. The definition is the standard one for an associated bundle; what deserves a line is that the gluing map is an automorphism, so the fibrewise product is independent of the chart, and the cocycle condition $g_{\alpha\beta}g_{\beta\gamma}=g_{\alpha\gamma}$ makes the product well defined on the quotient and not merely chart by chart.

**The dimension count, and why it is not the interesting number.** $\mathcal{B}$ has rank eight over a four-manifold, so it is a sixteen-dimensional manifold. The count says nothing about the interesting question, which is whether a *global* frame exists; that is step four's content and §*What Is Trivial and What Is Not* is about it.

## The Structure Group and the Invisible Sign

**All automorphisms of the algebra are inner.** $\mathbb{B}=\mathsf{M}_2(\mathbb{C})$, and by the Skolem–Noether theorem every automorphism of a central simple algebra over a field is inner. So

$$
\mathrm{Aut}(\mathbb{B}) \;=\; \mathrm{PGL}(2,\mathbb{C}) \;=\; \mathrm{SL}(2,\mathbb{C})/\{\pm 1\} \;=\; \mathrm{PSL}(2,\mathbb{C}) \;\cong\; \mathrm{SO}_{+}(1,3),
$$

six real dimensions, the same six as the Lie subspace the corpus uses for its connection.

**The consequence, and it is the article's sharpest sentence.** The structure group of the algebra bundle is $\mathrm{SO}_{+}(1,3)$ itself and not its double cover, because $\Lambda$ and $-\Lambda$ induce the *same* automorphism: $(-\Lambda)Q(-\Lambda)^{-1}=\Lambda Q\Lambda^{-1}$. A bundle associated to $P$ by an action of $\mathrm{SO}_{+}(1,3)$ needs no lift of the transition functions to $\mathrm{SL}(2,\mathbb{C})$, hence no spin structure, hence no condition on $w_{2}$. **The algebra bundle exists over every oriented, time-oriented Lorentzian four-manifold**, and the corpus's debt sentence has been phrased in the same breath as a topological obstruction that does not apply to this object.

**What the sign argument does not cover.** It covers the action $Q\mapsto\Lambda Q\Lambda^{-1}$ and nothing else. The corpus's Dirac field does not transform that way; it transforms by left multiplication, $\tilde\Xi\mapsto\Lambda\tilde\Xi$, and there the sign is *visible*, because $-\Lambda$ acts as $-1$. That is a different associated bundle with a different structure group, and it is where $w_{2}$ lives. §*The Two Actions, and What Each Preserves* separates the two, because a reader who takes the sign argument as covering every field would conclude that the framework is free of topological obstruction, which is false.

**The norm is not the product, and the article does not need it to be.** The action $Q\mapsto\Lambda Q\Lambda^{-1}$ preserves the multiplication. It does not in general preserve the biquaternion norm $\langle Q\rangle_{\natural}$ unless $\Lambda$ is unitary; the norm-preserving rotor action is the two-sided $Q\mapsto\Lambda Q\bar\Lambda^{-1}$ of *The Lorentz Group as Biquaternion Norm Automorphisms*, which is an automorphism exactly when $\Lambda$ is a unit. The two agree on the compact factor $\mathrm{SU}(2)\subset\mathrm{SL}(2,\mathbb{C})$ and differ on the boosts. Since the bundle's existence uses only the product, the automorphism action is the right one to glue by, and the metric is a separate structure carried by the frame — which is exactly the division the corpus already draws, and it is why this article does not touch the metric.

## The Two Actions, and What Each Preserves

**Two actions of the same group on the same eight-dimensional space, and they are not interchangeable.**

| action | the map | preserves the product | descends to $\mathrm{SO}_{+}(1,3)$ | the fields that use it |
|---|---|---|---|---|
| automorphism | $Q\mapsto\Lambda Q\Lambda^{-1}$ | yes | yes, $\pm\Lambda$ the same | the frame, the connection, the material sector, the scalar, every two-sided field |
| left regular | $Q\mapsto\Lambda Q$ | no | **no**, $-\Lambda$ acts as $-1$ | the Dirac field, the Weyl field |

**Why left multiplication is not an automorphism.** $(\Lambda Q)(\Lambda Q')=\Lambda QQ'\Lambda$, and $\Lambda QQ'\Lambda \neq \Lambda (QQ')$ unless $\Lambda$ commutes with everything, which it does not. So the left action does not preserve the product, and a bundle built with it is not a bundle of algebras; it is a bundle of *modules over nothing in particular*, which is what a spinor bundle is. The corpus draws exactly this line when it says a field equation for a half-integer field is a left multiplication and that a subspace survives an arbitrary left multiplication only when the algebra's own action keeps it fixed: the surviving subspaces are the ones the algebra multiplies into themselves, and that invariance is what a one-sided field uses.

**Why the descent fails for the left action, in one line.** The left action is two copies of the defining representation of $\mathrm{SL}(2,\mathbb{C})$ on the two columns of the matrix, that is two copies of the Weyl spinor; the defining representation sends $-1$ to $-1$, so it is not a representation of $\mathrm{SO}_{+}(1,3)$ and a bundle built on it needs the double cover. That double cover exists exactly when $w_{2}(TM)=0$.

**What this fixes about the corpus's language.** The sentence "the Dirac field is an element of $\mathbb{B}$" is a statement about the fibre and it is right. It is not a statement about the gluing, and the gluing of the Dirac field is not the gluing of the algebra. The two statements are compatible, and the corpus has not needed to separate them because it has worked pointwise; making the bundle makes the separation necessary.

## What Is Trivial and What Is Not

**The vector-bundle identity.** Under the conjugation action the algebra splits as the scalars and the traceless part, $\mathbb{B}=\mathbb{C}e_{t}\oplus\mathbb{C}\mathfrak{k}$, and the two pieces are the trivial representation and the six-real-dimensional bivector representation. Hence

$$
\mathcal{B}\;\cong\;(M\times\mathbb{R}^{2})\;\oplus\;\Lambda^{2}TM ,
$$

two trivial real lines — the scalar line $\mathbb{C}e_{t}$ read as two real dimensions — and the bivector bundle; equivalently the adjoint bundle of $P$, since $\Lambda^{2}TM\cong\mathfrak{so}(TM)$. The traceless summand is the same six-dimensional space that carries the connection, which is why the connection is a one-form of the bivector bundle and not of something added to it.

**Why not $TM\oplus TM$, which this article first said.** The dimension count — eight real dimensions against four — invites the identification $\mathcal{B}\cong TM\oplus TM$, and it is wrong: the conjugation action is $\mathbb{C}\oplus\mathrm{Sym}^{2}V$ on $\mathbb{B}=\mathsf{M}_{2}(\mathbb{C})$, the scalar and the bivectors, while $TM$ is the vector $V\otimes\bar V$. The two decompositions agree as representations of the compact $\mathrm{SU}(2)\subset\mathrm{SO}_{+}(1,3)$ and disagree as representations of the Lorentz group, which is the only place it matters. The identity to use is the one displayed.

**Triviality, in one direction only.** If $TM$ is trivial then $\Lambda^{2}TM$ is and $\mathcal{B}$ is; the converse is not a consequence, and a trivial $\mathcal{B}$ would still not give a global frame. The criterion the article uses is therefore the existence of a **global frame**, which is what the frame field is, and which is exactly the local-versus-global distinction *The Gram Matrix as the Only Metric* already makes when it calls its construction "a kinematics that admits every spacetime and selects none".

| base | global frame | $\mathcal{B}$ | why |
|---|---|---|---|
| $\mathbb{R}^{4}$ | yes | trivial | $TM$ trivial |
| $\mathbb{R}\times S^{3}$ | yes | trivial | $TS^{3}$ trivial |
| Schwarzschild exterior, $\mathbb{R}^{2}\times S^{2}$ | no | non-trivial | $\chi(S^{2})=2$, and $\Lambda^{2}(\varepsilon^{2}\oplus TS^{2})=\varepsilon^{3}\oplus 2TS^{2}$ |
| $T^{2}\times S^{2}$ | no | non-trivial | the same computation, and $TS^{2}\otimes\mathbb{C}=L^{2}\oplus L^{-2}$ with $c_{1}=\pm2$, so $2TS^{2}$ is not trivial |

**The last row separates three things the article must not run together.** $T^{2}\times S^{2}$ carries a Lorentzian metric by taking $T^{2}$ timelike and $S^{2}$ spacelike; it admits no global frame, since $TS^{2}$ is non-trivial; and $\mathcal{B}$ is non-trivial there, its bivector summand being $2TS^{2}$ with $c_{1}=\pm4[S^{2}]$. It is nevertheless **spin**, because $w_{2}(T^{2}\times S^{2})=w_{2}(TS^{2})=c_{1}\bmod 2=0$. So of the three failures a reader might expect to coincide — a non-trivial algebra bundle, no global frame, no spin structure — only the second holds here, and the third holds at $\mathbb{C}P^{2}$ minus a point and nowhere the corpus goes. Non-triviality of $\mathcal{B}$ is not an obstruction; the frame field is what the base may lack; and the spinor field is a separate question again, which is the whole subject of *Two Obstructions: the Spin Structure and the Idempotent*.

**What a section is, in this language.** A field is a map $M\to\mathcal{B}$ with $\pi\circ s=\mathrm{id}$, and locally a section is a map into $\mathbb{B}$; the transition rule is the action. For the automorphism action the rule is $s_{\beta}=g_{\alpha\beta}s_{\alpha}g_{\alpha\beta}^{-1}$, for the left action it is $s_{\beta}=\Lambda_{\alpha\beta}s_{\alpha}$, and the second requires the lift while the first does not. Every sentence of the corpus's ontology survives this reading: the field is an element of the copy, and the copy is the fibre.

## What the Construction Does Not Give

**Four things, and the first three are the corpus's existing boundaries.**

- **The metric.** The structure group is the frame's, and the frame is selected. The Gram-matrix article's own phrase — a kinematics that "admits every spacetime and selects none" — is unimproved here.
- **The frame itself.** $\mathcal{B}$ exists without a global section; the section is the physics, and whether it exists globally is a property of the base and not of the algebra.
- **The connection.** §*The Connection Is a Derivation* shows that every scalar-free connection is a connection of this bundle, which is a permission and not a selection.
- **The split.** $\mathbb{B}=S_{+}\oplus S_{-}$ is not a decomposition of $\mathcal{B}$ into subbundles until an idempotent field is chosen, because the transported idempotent depends on the point. *Two Obstructions* is about that and about the one-sided field.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the local frame, and the projection read is the transition.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The bundle the gravity series records as missing is the bundle associated to the orthonormal frame bundle by the action of the algebra's automorphism group on the algebra. Its fibres are copies of $\mathbb{B}$, they are algebras because the gluing is by inner automorphisms, and as a vector bundle it is the scalar line plus the bivectors, $\mathcal{B}\cong(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$ — not $TM\oplus TM$, which the dimension count invites and the Lorentz action forbids. Its structure group is $\mathrm{SO}_{+}(1,3)$ and not its double cover, since $\Lambda$ and $-\Lambda$ induce the same automorphism, so the construction needs no spin structure and no condition on $w_{2}$: **the algebra bundle exists over every oriented, time-oriented Lorentzian four-manifold**, including bases such as $T^{2}\times S^{2}$, where the bundle is non-trivial and no global frame exists.

The distinction that carries the article is between two actions of the same group on the same space. The automorphism action $Q\mapsto\Lambda Q\Lambda^{-1}$ preserves the product, descends to $\mathrm{SO}_{+}(1,3)$, and is the gluing of the frame, the connection, the material sector and every two-sided field. The left action $Q\mapsto\Lambda Q$ preserves neither, does not descend, and is the gluing of the Dirac and Weyl fields, which therefore need the double cover and hence $w_{2}=0$. The corpus's statement that the Dirac field is an element of $\mathbb{B}$ is a statement about the fibre and remains true; the gluing of the Dirac field is not the gluing of the algebra, and that is why the algebra bundle can exist where the spinor bundle cannot.

Boundaries are unchanged. The bundle comes with no metric, no selected frame, no connection and no split into graded halves; each of those is a separate structure with a separate owner in the corpus.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra, $\cong\mathsf{M}_{2}(\mathbb{C})$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | the material and informational sectors, each four real dimensions |
| $P\to M$ | the oriented orthonormal frame bundle of $g$, structure group $\mathrm{SO}_{+}(1,3)$ |
| $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ | the algebra bundle |
| $\mathcal{B}\cong(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$ | the algebra bundle as a vector bundle: trivial lines plus the bivectors |
| $g_{\alpha\beta}$, $\Lambda_{\alpha\beta}$ | transition functions of $P$ in $\mathrm{SO}_{+}(1,3)$ and a lift to $\mathrm{SL}(2,\mathbb{C})$ |
| $\Lambda Q\Lambda^{-1}$ | the automorphism action; the gluing of two-sided fields |
| $\Lambda Q$ | the left regular action; the gluing of one-sided fields |
| $\tilde E_{\Phi,\imath}$ | the frame field, a section of $P$ where it exists globally |
| $w_{2}$ | the second Stiefel–Whitney class of $TM$ |
| $S_{\pm}$ | the two graded halves of the fibre, the Weyl subspaces |

## Further Reading

- [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html), for the frame route, the complexified tangent space as a copy of the algebra, and the boundary list this article closes one row of.
- [The Gram Matrix as the Only Metric](the-gram-matrix-as-the-only-metric.html), for the frame field $\tilde E_{\Phi,\imath}$, the metric as its Gram matrix, and the sentence that the construction "admits every spacetime and selects none".
- [The Lorentz Group as Biquaternion Norm Automorphisms](the-lorentz-group-as-biquaternion-norm-automorphisms.html), for the automorphism characterisation at a point, the norm-preserving two-sided action, and the open question this article answers.
- [The Connection Is a Derivation](the-connection-is-a-derivation.html), for step five: why every scalar-free connection is a connection of this bundle.
- [Two Obstructions: the Spin Structure and the Idempotent](two-obstructions-the-spin-structure-and-the-idempotent.html), for the one-sided field, the double cover, $w_{2}$ and the idempotent field.
- [Bundles of Algebras](../articles_maths/bundles-of-algebras.html), for the general construction this article applies.
- [The Fibres Are Not the Qubits: Why a Bundle of Algebras Carries No Multi-Qubit Register](the-fibres-are-not-the-multi-qubit-register.html), for the register as a choice inside a fibre, the dimension $d^{2}-d$, and the reduction to the Borel.
- [The Modes Are the Factors: A Fermion Field as a Multi-Qubit Register](the-modes-are-the-factors-of-a-multi-qubit-register.html), for many copies at neighbouring points, the count at each scale, and what the gluing does to a register.
- [The Hopf Fibration and the Biquaternion Bundle](../articles_maths/the-hopf-fibration-and-the-biquaternion-bundle.html), for the principal bundle inside the algebra, its structure group and its classifying integer.
