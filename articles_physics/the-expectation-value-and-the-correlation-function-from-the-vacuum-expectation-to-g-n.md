# __The Expectation Value and the Correlation Function: From the Vacuum Expectation to $G_n$__

----> <a href="../articles_physics_simplified/the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The two objects.** The one-point function $\langle\tilde\Xi(x)\rangle$ and the $n$-point function $G_n(x_1,\ldots,x_n)$ are used by every rung of the chain after the generating functional and are introduced by none of the articles that use them. $G_n$ appears in the observables ladder of [The Leading-Order Tree Diagrams](the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables.html) and is never defined; $\langle\tilde\Xi\rangle$ appears in no article's display at all. This article writes the definitions, the two results that follow from the algebra, and the one identification that is trivial here and nowhere else.

**The four statements**, in the order the article argues them.

- **The one-point function vanishes at the expansion point, and the reason is the term list and not a frame.** For the even carriers the density admits no linear term, because the only linear term a density could carry is a source; for the odd carriers the vanishing is parity's, since an odd number of odd elements has no scalar part. Both statements are about the density, and the second is the grading's.
- **$G_n$ is the time-ordered product, and the ordering is a property of the contour and not of the algebra.** The corpus's finding on the $i\epsilon$ — that the algebra names the axis and not the orientation — is the whole of what can be said here, and it is inherited verbatim.
- **The two-point function is the propagator**, exactly, and this is the only rung at which the identification is trivial. Stated here so that every later rung can cite it instead of re-deriving it.
- **$G_n$ is module-valued**, a section of the $n$-fold tensor power, and the sector split factorises the two-point for a central kernel. The reduction from $G_n$ to the amputated amplitude is stated and not performed: that is LSZ's.

**What the article is not.** It is not the generating-functional article's. [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html) defines $G_n$ as a source-derivative and checks the definition; this article says what the object *is* independently of how it is obtained, which operators it orders, which module it lives in, and where its two-point case coincides with an object the corpus already has. The two articles are the same rung read from the two sides — the functional's and the operator's — and the equality of the two readings is the subject of §*The Time-Ordered Product and the Contour*.

## The One-Point Function, and the Two Reasons It Vanishes

**The question.** $\langle\tilde\Xi(x)\rangle$ is the vacuum expectation of a single field. It is the simplest correlator and the one whose value decides the shape of everything after it, because a nonzero value shifts the expansion point of the whole chain.

**The field is even, and the grading is silent on it.** $\mathbb{B}\cong\mathrm{Cl}^{+}_{1,3}$ is the even part of the ambient algebra, so every element of $\mathbb{B}$ is even and the parity $\varepsilon_x=(-1)^{\lvert x\rvert}$ is $+1$ on the whole algebra — [The Grading, Fermion Parity and the Two Sectors](the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html) states this as its second fact and it is worth repeating here for a reason: **the grading does not force a biquaternion field's one-point function to vanish.** The parity is invisible on $\mathbb{B}$ precisely because every element is even. An argument that vanishes $\langle\tilde\Xi\rangle$ "by fermion parity" is therefore an argument about the wrong slot, and the corpus's own statement that the parity is a scalar sign and never a factor of the operator is what forbids it.

**The first reason: no linear term.** The field is expanded about a point, and a density is a polynomial in the field about that point. A term linear in the field has one form only,
$$
S\supset\int d^{4}r\;\big\langle\tilde C,\tilde\Xi\big\rangle_{\mathbb{R}},
$$
and this is not a term of a density at all — it is the source term, the second angle of [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)'s exponent. The corpus's term list is closed at dimension four by [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html), and the closure is over *density* terms; the linear term is not among them because a density with a fixed module element in it is a theory with an external probe built in, which is the source and not the theory. **Hence the density about the expansion point has no linear term, and a functional with no linear term has a stationary point at zero**, so
$$
\Big\langle\tilde\Xi(x)\Big\rangle_{\tilde J_{\Phi}=0}=0
$$
exactly, for every even carrier, and not as an approximation or a choice of frame. The statement is about the term list, and the term list is the section's first three articles.

**The second reason: parity, for the odd carriers.** For a carrier in the odd slot — a Grassmann-valued field, the ghosts of a gauge fixing, the odd generators of the superalgebra reading — an odd number of odd elements is an odd element of the Grassmann algebra, and an odd element has no scalar part and integrates to zero. So
$$
\Big\langle\xi(x)\Big\rangle=0
$$
for odd $\xi$ identically, by the grading, and the reason here really is the parity. The two mechanisms coincide: the density admits no linear term for the even carriers because a linear term is a source, and for the odd carriers because a linear term would be odd and the scalar part of an odd element is zero. **Both are statements about the density and neither is a statement about the frame**, which is the point the introduction promised.

**Why this is worth an article.** The vanishing is used everywhere and derived nowhere, and the two wrong reasons for believing it are both available. It is *not* a consequence of a $\tilde\Xi\to-\tilde\Xi$ symmetry imposed by hand: imposing such a symmetry would be a second assumption, and the corpus does not impose it. It is *not* a consequence of the fermion parity acting on the biquaternion field: the field is even and the parity is invisible. What makes it true is the closure of the term list, which is a result of the category's first three articles, and stating it here is what connects the closure to the perturbation theory that never needs a tadpole.

**The expansion point, and what happens off it.** The vanishing is at the point about which the density is expanded, and that point is a choice of chart and not a result about the theory. A model whose potential has its minimum away from zero — the Standard Model's $\langle H\rangle=v/\sqrt{2}$, the primordial model's $\tilde\Xi=0$ above $M_{\mathrm{VR}}$ — either shifts the field so that the new variable has no linear term, in which case the statement above applies to the shifted variable, or keeps the unshifted one and has a nonzero one-point function that is the vacuum's coordinate rather than a correlation. **Both are legitimate and they must not be mixed**: a display that writes $\langle\tilde\Xi\rangle=0$ while expanding about a nonzero vacuum is wrong, and a display that writes the one-point function as a number while the expansion point has not been stated is incomplete. The general article fixes the expansion point at the stationary point of the density, which is where the vanishing holds; the packs fix it at each model's vacuum, which is where the shift is performed.

**The consequence for the chain.** Because the one-point function vanishes at $\tilde J_{\Phi}=0$, the classical field is *not* a vacuum expectation in the ordinary sense: it is
$$
\tilde\Xi_{\mathrm{cl}}(x)=\frac{\delta W}{\delta\tilde J_{\Phi}(x)}=\Big\langle\tilde\Xi(x)\Big\rangle_{\tilde J_{\Phi}},
$$
the expectation *in the presence of the source*, and its value at zero source is zero. The object that is nonzero at zero source and carries the vacuum's information is not a one-point function at all — it is the stationary point of $\Gamma$, which is the vacuum configuration and not a correlator. Keeping the two apart is what stops the article's fourth rung and its vacuum discussion from contradicting each other.

## The Time-Ordered Product and the Contour

**The definition, operator side.** With the field promoted to an operator-valued field by the six canonical quantisations, the $n$-point function is the vacuum expectation of the time-ordered product,
$$
G_n(x_1,\ldots,x_n)=\Big\langle 0\,\Big|\,T\big\{\tilde{Ξ}_{\mathrm{fop}}(x_1)\cdots\tilde{Ξ}_{\mathrm{fop}}(x_n)\big\}\,\Big|\,0\Big\rangle ,
$$
where $T$ orders the factors by the material time $r'_t$ and supplies, for each exchange of two odd factors, the sign the grading dictates. This is the object the $S$-matrix's Dyson series contracts; its contraction into propagators is [The Wick Theorem](the-wick-theorem-in-biquaternionic-form.html)'s.

**The definition, functional side.** The same object is the source-derivative of the generating functional,
$$
G_n(x_1,\ldots,x_n)=\Big(-i\frac{1}{2\pi}\Big)^{n}\frac{1}{Z[0]}\,
\frac{\delta^{n}Z[\tilde J_{\Phi}]}{\delta\tilde J_{\Phi}(x_1)\cdots\delta\tilde J_{\Phi}(x_n)}\Bigg|_{\tilde J_{\Phi}=0},
$$
which is [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)'s definition. **The equality of the two is the content of the functional-integral representation**, and the corpus does not derive it: it is the standard equivalence of the operator and the sum-over-histories formulations, transcribed. What the corpus does contribute is the statement that both sides live on the same module, so the equality is an equality of module-valued sections and not of scalar functions.

**The ordering is the contour's.** $T$ is not defined by the algebra. It is defined by an ordering along a direction of the material time, and the direction carries the $i\epsilon$: the deformed mass shell $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+m^{2}c^{4}-i\epsilon$ places the deformation along the $i r'_t$ axis of $\mathbb{B}_{\Phi}$, and it is that placement which makes the ordered product a distribution rather than a formal symbol. **The algebra supplies the complex plane and the axis; it does not supply the orientation**, which is the finding of [The Feynman Propagator](the-feynman-propagator-in-biquaternionic-form.html) and of [The S-Matrix](the-s-matrix-in-biquaternionic-form.html) and is inherited here without change. Three orderings differ only in their boundary conditions — Feynman, retarded, advanced — and no algebraic property of $\mathbb{B}$ selects among them.

**The sign for odd factors.** The exchange of two odd factors multiplies the ordered product by the parity sign, and the parity sign is a scalar by the grading. The corpus records that the graded *Koszul* sign of the general theory is not the sign it uses — [The Superalgebra Reading and the Odd Extension](the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form.html) says so — and the time-ordering sign is imported with the canonical quantisation rather than derived from the algebra. The article states the import because a reader who expects the algebra to produce the fermionic minus sign will not find it, and the absence is a stated limit and not an oversight.

**What follows for the later rungs.** Because the ordering is a boundary condition, every object built from it inherits the choice: the propagator is a distribution with a prescription, the Dyson series is an ordered exponential with a deformation, and the amplitude is a boundary value of an analytic function. The chain's rungs 6 to 8 are therefore not algebra's but analysis's, and the algebra's share in them is the numerator of each propagator — the sum of two-sided multipliers — and not the prescription.

## The Two-Point Function Is the Propagator

**The identification.** At $\tilde J_{\Phi}=0$ the second derivative of $\log Z$ is the inverse of the quadratic part, so
$$
G_2(x,y)=\frac{\delta^{2}W}{\delta\tilde J_{\Phi}(x)\,\delta\tilde J_{\Phi}(y)}\Bigg|_{\tilde J_{\Phi}=0}=W_{\mathrm{kinetic}}^{-1}(x,y),
$$
which is the propagator. The identification is exact for the free theory and trivial at this rung, because there is nothing between the second derivative and the inverse. It stops being trivial at the first interaction, where $G_2$ is the *full* propagator — the free one with the self-energy inserted to all orders — and the inverse of the quadratic part is only its first term. **The article states both**: $G_2$ is the propagator, and after the first interaction it is the dressed propagator and not the free one.

**The finite-dimensional check.** On the $3\times3$ instance of [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html), with
$$
K=\begin{pmatrix}2&0.3&0\\0.3&1.4&0.2\\0&0.2&1.1\end{pmatrix},
$$
the two-point function is $K^{-1}$, whose entries are
$$
K^{-1}=\begin{pmatrix}0.517063&-0.113754&0.020683\\-0.113754&0.758359&-0.137883\\0.020683&-0.137883&0.934161\end{pmatrix},
$$
symmetric, with eigenvalues $2.13018$, $1.39023$, $0.979593$ — all positive, which is the same positivity that makes $W$ convex and the Legendre transform finite. The diagonal is the propagator of one component and the off-diagonal entries are the mixing a non-diagonal kinetic matrix produces; a central kinetic operator would make the matrix diagonal, and that is the sector statement of the next section in finite dimension.

**Why it is worth stating separately.** Three later rungs cite the identification and would otherwise have to re-derive it: the diagram expansion substitutes $G_2$ for every internal line, the LSZ reduction divides the external lines by it, and the effective action's one-loop term is a logarithm of its inverse. Each of the three needs the *same* object under a different operation, and the identification is what guarantees that the object is one.

## The Module-Valued Correlator

**The type.** $G_n$ is not a function of $n$ points; it is a section of the $n$-fold tensor power of the module,
$$
G_n(x_1,\ldots,x_n)\in\tilde\Xi^{\otimes n},
$$
because each source-derivative brings down one module element and the derivatives do not commute with the module structure. For the central scalar column, whose module has eight real dimensions, $G_n$ has $8^{n}$ real components at each $n$-tuple of points; the scalar part, $\mathrm{Sc}\,G_n$, is the number a detector's formula uses, and the other components are the ones that carry the algebra's content.

**The sector split of the two-point.** For a central kinetic operator the propagator is block-diagonal in the sectors,
$$
G_2=G_{2,-}\oplus G_{2,+},
$$
with the cross-sector entries zero by the orthogonality of the sectors under the real form — the same orthogonality that factorises the free functional. The statement is the two-point case of [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)'s §*The Sector Split*, and it carries the same condition: for an interaction that couples a leg of one sector to a leg of the other, the *free* two-point is block-diagonal and the dressed one is not.

**The higher correlators.** $G_3$ and above do not factorise even in the free theory in the naive sense: a free $G_4$ is a sum of products of two-point functions, one term for each pairing, and a pairing that joins a $\mathbb{B}_{\Phi}$ leg to a $\mathbb{B}_{\Psi}$ leg is zero by orthogonality. So the factorisation of the free correlators is the statement that the nonzero pairings are the sector-preserving ones, and the count of pairings reduces accordingly. This is Wick's theorem read through the split, and it is the reason the free theory's combinatorial content is smaller than the module's dimension suggests.

**The reduction, stated and not performed.** $G_n$ is not the amplitude. The amplitude is obtained from it by amputating the external legs and putting them on the mass shell, and the two operations do not commute at every rung. **The article states the reduction and stops**, because the reduction is [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html)'s and the non-commutation at the matrix rung is the primordial pack's. Stating it here is what makes the boundary between the two articles explicit: this one produces $G_n$, and LSZ consumes it.

## Consistency: the Schwinger–Dyson Recursion at $n=1$

**The identity.** [The Schwinger–Dyson Equations and the Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html) states the recursion that the correlators satisfy, and its first member is the one that ties this article to the two beside it. In the source language it reads
$$
\Big\langle\frac{\delta S}{\delta\tilde\Xi(x)}\Big\rangle_{\tilde J_{\Phi}}=\tilde J_{\Phi}(x),
$$
and in the effective-action language it is
$$
\frac{\delta\Gamma}{\delta\tilde\Xi_{\mathrm{cl}}(x)}=\tilde J_{\Phi}(x),
$$
which is the Legendre relation of [The Generating Functional and the Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html). **The two are one equation**: the $n=1$ Schwinger–Dyson identity is the statement that the classical field satisfies the sourced equation of motion, and the Legendre relation is the same statement written as a derivative of $\Gamma$.

**The check.** On the finite-dimensional instance the sourced equation of motion is $K\xi=J$, and its solution is the classical field $\xi=K^{-1}J=(0.322647,-0.484316,0.906239)$ of [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html). The residual $K\xi-J$ is zero to machine precision in exact arithmetic, which is what the identity says it must be: the one-point function in the presence of the source is the solution of the sourced equation, and at zero source it is the solution of the unsourced one, which is zero by §*The One-Point Function, and the Two Reasons It Vanishes* and by the invertibility of $K$. **The two facts are one fact**, and the check is what makes the article's first and third sections consistent rather than merely adjacent.

## Three Objects It Is Not

**It is not the classical field.** The classical field is a functional of the source and is defined only once a source is present; $G_n$ is a correlator at a stated value of the source, and at zero source it is a property of the theory rather than of a probe. The two coincide at $n=1$, where the one-point function in the presence of the source *is* the classical field — that coincidence is §*Consistency*'s content — and they separate at $n=2$ and above, where the classical field has no counterpart at all.

**It is not the amplitude.** An amplitude is a boundary value of $G_n$'s Fourier transform after amputation, on the mass shell, with the external states labelled by spin. Every one of those four qualifications is an operation $G_n$ does not include, and the chain's rows 6 to 8 are exactly the operations. A reader who treats $G_4$ as "the four-point amplitude" has skipped three rungs, and the error is not formal: $G_4$ is off shell, unamputated, and a module element rather than a number.

**It is not the wavefunction renormalisation.** The residue of $G_2$'s pole at the physical mass is the field's normalisation, $\sqrt{\mathcal Z}$ per leg, and it is what LSZ divides out. The residue is a property of $G_2$'s analytic structure and not of $G_2$ itself; the article states it because the subtraction of *The Regulator and the Subtraction* changes it and the amplitude does not depend on it.

**Where the corpus already used it.** [The Leading-Order Tree Diagrams](the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables.html) writes the observables ladder in terms of $G_n$ without defining it, and the ladder's entries are the tree-level values of the objects above: $G_2$ contracted into lines, $G_n$'s amputated boundary values, the residue at the pole. The definitions of this article are what the ladder silently assumes, and the three qualifications above are what makes the ladder's "tree-level" a statement about the order in $\frac{1}{2\pi}$ and not about the objects.

## What Is Established and What Is Interpretation

**Established.** The vanishing of the one-point function at the expansion point, with its two reasons; the identification of the two-point function with the propagator at zero source and with the dressed propagator otherwise; the block-diagonal form of the free two-point for a central kernel and the count of nonzero pairings; the equality of the $n=1$ Schwinger–Dyson identity with the Legendre relation, checked exactly.

**Standard, transcribed.** The operator definition of $G_n$ as a time-ordered expectation, its equality with the source-derivative definition, the reduction of $G_4$ to pairings, and the amputation that LSZ performs. The corpus imports all four and says so.

**Interpretation.** The reading of the one-point function's vanishing as "the vacuum has no preferred direction", and the reading of the module-valued correlator's non-scalar components as the ones carrying the algebra's content. Both are readings of results, not results.

## Summary

The one-point function vanishes at the expansion point for two reasons that are both about the density: no linear term survives the closure of the term list, and for the odd carriers the parity removes the scalar part of an odd product. The consequence is that the classical field is a source-dependent object and that the vacuum's information sits in $\Gamma$'s stationary point and not in a correlator. $G_n$ is the time-ordered product on the operator side and the source-derivative on the functional side, and the equality is imported; the ordering is a property of the contour, the algebra naming the axis and not the orientation. The two-point function is the propagator — exactly, and trivially, which is why every later rung cites it here. And $G_n$ is module-valued, block-diagonal in the sectors for a central kernel, with the amputation that turns it into an amplitude stated here and performed in the article that owns it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle\tilde\Xi(x)\rangle$ | the one-point function; zero at the expansion point |
| $G_n$ | the $n$-point function, a section of $\tilde\Xi^{\otimes n}$ |
| $T\{\cdot\}$ | time ordering along the material time, with the $i\epsilon$ on the $i r'_t$ axis |
| $G_2$ | the propagator at zero source; the dressed propagator otherwise |
| $\tilde\Xi_{\mathrm{cl}}$ | the one-point function in the presence of the source |
| $\mathrm{Sc}$ | the scalar part, the component a detector's formula uses |

## Further Reading

- [The Generating Functional: The Source, the Vacuum Subtraction and the Taylor Expansion](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html), for the functional side of the same rung.
- [The Wick Theorem in Biquaternionic Form](the-wick-theorem-in-biquaternionic-form.html), for the contraction of $G_n$ into propagators.
- [The LSZ Reduction Formula in Biquaternionic Form](the-lsz-reduction-formula-in-biquaternionic-form.html), for the amputation this article states and does not perform.
