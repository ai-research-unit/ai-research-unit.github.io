# A Pure SU(2) Model: Two Lines, Three Generators, and the Parity That Fixes the Count

*Status of this note.* The pure $\mathrm{SU}(2)$ case of the same comparison, and not a claim of the corpus. Two lines, three generators, one coupling, no colour, no second index. The interest of this case is that it is the only one of the three pure models in which the group itself fixes how many fermions there are — and it does so through a global condition rather than a local anomaly.

## What the Model Is

| element | content |
| --- | --- |
| carrier | $\mathbb C^2$, two lines |
| group | $\mathrm{SU}(2)$, the unitary group of the carrier |
| algebra | $\mathfrak{su}(2)$, three real dimensions, rank $1$ |
| gauge fields | three, the adjoint |
| coupling | one, $g_2$ |
| fermions | four Weyl doublets, $N_f=2$ Dirac |
| factors | none |

## The Three, and Why They Are All There Is

Four cells, one trace, three.

$$
\mathfrak{su}(2)=\{K\in M_2(\mathbb C):K^{*}=-K,\ \operatorname{tr}K=0\},
\qquad \dim_{\mathbb R}=4-1=3 .
$$

The basis is $i\sigma_1,i\sigma_2,i\sigma_3$ in the anti-Hermitian convention, or the three Pauli matrices if the scalar imaginary is carried in the exponent. Rank one: a single diagonal direction.

**Two structural facts that $\mathrm{SU}(2)$ has and the higher cases do not.**

- **The adjoint is the symmetric square of the fundamental.** $\mathbf3=\operatorname{Sym}^{2}\mathbf2$, so the gauge fields and the matter are built from one module. In $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$ the adjoint is a different animal from the fundamental, and no such identification exists.
- **The fundamental is pseudo-real.** $\mathbf2\cong\bar{\mathbf2}$, so the conjugate of a doublet is a doublet and there is no separate antiparticle multiplet.

**The algebra is simple.** $\mathfrak{su}(2)$ has no proper ideal; the closure of any one generator under the brackets is all three. The three cannot be assembled from smaller groups and there is no invariant subspace to split along.

## What the Group Acts On

**The conjugation collapses, and that is the first surprise.** Because $\mathbf2\cong\bar{\mathbf2}$, particles and antiparticles occupy the *same* multiplet, related by $i\sigma_2$:

$$
\psi^{c}=i\sigma_2\psi^{*}\in\mathbf2\quad\text{whenever}\quad\psi\in\mathbf2 .
$$

There is no $\bar{\mathbf2}$ beside the $\mathbf2$ to point at: the antiparticle of a doublet is a doublet. So the model has, in the first instance, *two* states — one doublet — and not four.

**And one doublet is illegal.** Two independent conditions have to be separated here.

| condition | status in $\mathrm{SU}(2)$ |
| --- | --- |
| cubic anomaly $d^{abc}$ | vanishes identically; $\mathfrak{su}(2)$ has no symmetric invariant of rank three, so no $\mathrm{SU}(2)^3$ anomaly for any content |
| global (Witten) parity | $\pi_4(\mathrm{SU}(2))=\mathbb Z_2$; a theory with an **odd** number of doublets is inconsistent |
| mixed, $\mathrm{U}(1)$ | absent: there is one factor and nothing to mix with |

The perturbative anomaly does not constrain anything here — it vanishes for every representation of $\mathrm{SU}(2)$, which is why this group is the exception in the ledger. The constraint is the global one: the number of doublets must be **even**.

**The minimum is two doublets, and the group chose it.**

$$
2\cdot\mathbf2=4\ \text{states (two Weyl doublets)},\qquad 1\ \text{Dirac fermion}.
$$

One doublet is forbidden; two is the minimum; four states, one Dirac. This is the one case in the three where a bound on the number of fermions comes from the group rather than from a declaration about the observed spectrum — and it comes from a topological parity, not from a trace.

**The declared content doubles that minimum.** The uniform rule of this note set is $N_f=n$ Dirac fermions at every rank, and at $n=2$ that is two Dirac fermions: four Weyl doublets, eight states. Parity forbids only an odd number, so four is legal, and the multiplication is the same kind of declaration as at $n=4$, where the declared content is four times the minimum. The table below therefore separates the two rows: the **minimum** the group allows, and the **content this note uses**.

**The two that are gauged and the two that are not.** These must not be confused:

- the index *inside* the doublet is the group's own: it is gauged, and a rotation of it is a gauge transformation;
- the label *between* the two doublets is not gauged: it is a multiplicity, and the group constrains only its parity.

So $\mathrm{SU}(2)$ contains a two in two different senses, one of which is a symmetry and one of which is a count. Only the first is an index of the group.

**The mass the group permits.** $\mathbf2\otimes\mathbf2=\mathbf3\oplus\mathbf1$, so a gauge-invariant fermion bilinear exists and a Dirac mass term for each doublet is allowed:

$$
m\,\psi^{T}i\sigma_2\psi+\text{h.c.}
$$

Nothing in the group forbids it. The pure $\mathrm{SU}(2)$ model is therefore not chiral and has no symmetry reason for its fermions to be light; a mass has to be forbidden by something outside the group, or accepted. This is the honest cost of the case, and it is larger here than in the higher groups, because there the pairing that cancels the anomaly also leaves the content vector-like in pairs rather than admitting a mass for a single multiplet.

## There Is No Diagonal Frame

The traceless diagonal space of $\mathrm{SU}(2)$ is one-dimensional: the single direction $\operatorname{diag}(1,-1)$. A frame is a set of diagonal directions permuted by the symmetric group of the lines, and with two lines that group is $\mathbb Z_2$, acting by $D\mapsto-D$. So the "frame" is one line and its reflection.

$$
\operatorname{diag}(1,-1)\ \longleftrightarrow\ \operatorname{diag}(-1,1)=-D .
$$

There is no family of frames and no parameter in which one could degenerate: the degeneration of the higher cases is not a phenomenon at all here, because there is nothing to degenerate. Rank one is the whole of the diagonal.

## One Covariant Derivative

$$
D_{\imath}=\partial_{\imath}-ig_2\sum_{a=1}^{3}A_{a,\imath}t_a ,
$$

three fields and one coupling. The derivative multiplies the doublet index, which is the only index present.

## What a Line-Breaking Gives

With $D=\operatorname{diag}(1,-1)$ the algebra splits by the adjoint action of $D$ into the Cartan direction, which commutes with it, and the two raising and lowering directions, which do not:

$$
\mathfrak{su}(2)=\underbrace{\mathfrak u(1)}_{\text{one massless}}\oplus\underbrace{\bigl(\mathbf1_{+}\oplus\mathbf1_{-}\bigr)}_{\text{two heavy}} ,
\qquad 1+2=3 .
$$

The mass is $2v^{2}(\Delta d)^{2}$ with $\Delta d=2$:

| directions | count | $\Delta d$ | mass |
| --- | --- | --- | --- |
| the raising and lowering pair | $2$ | $2$ | $8v^{2}$ |
| the Cartan | $1$ | $0$ | $0$ |

One massless direction, two heavy. The massless set is $\mathfrak u(1)$, the stabiliser of the chosen line — the $(n-1)^{2}$ of the ledger with $n=2$, which is $1$.

### The scalars at the same scale

The same counting applies to the four real scalar components, and it is worth printing because the vectors and the scalars are usually counted apart.

| | above the breaking | at and below it |
| --- | --- | --- |
| the four components | $\mathbf3\oplus\mathbf1$: three traceless and one trace | $2$ eaten $+\,2$ surviving |
| masses above | $\mu_\Xi$ (the triplet), $\mu_\Xi+2\mu_s$ (the trace) | $2=1+1$ singlets |

The two is $(n-1)^{2}+1$ at $n=2$, and the stabiliser is $\mathrm U(1)$, whose adjoint is one real direction — the surviving "multiplet" is two singlets and nothing else. The eaten two are the raising and lowering directions of the vector sector, and Goldstone's theorem makes the two counts one count. Above the scale all four are massive: the vector's zero is forced, the scalar's mass is not. The three traceless components are equal to each other and the trace is not, and the reason is a count of invariants rather than a symmetry: two quadratic monomials exist, so the mass matrix is a combination of two projectors and has one eigenvalue per irreducible block. [The comparison](su-comparison.html) §8 gives the argument, the ratio $1+n\rho$, and why the degeneracy survives loops.

## The Ledger, and the Uniform Row

| | $\mathrm{SU}(2)$ | $\mathrm{SU}(3)$ | $\mathrm{SU}(4)$ |
| --- | --- | --- | --- |
| lines | $2$ | $3$ | $4$ |
| generators $n^{2}-1$ | $3$ | $8$ | $15$ |
| rank $n-1$ | $1$ | $2$ | $3$ |
| conjugate distinct? | no, $\mathbf2\cong\bar{\mathbf2}$ | yes | yes |
| local anomaly | vanishes identically | cancels by pairing | cancels by pairing |
| the count is fixed by | Witten parity, even doublets | the pairing | the pairing |
| minimal legal content | $2\cdot\mathbf2=4$ | $\mathbf3\oplus\bar{\mathbf3}=6$ | $\mathbf4\oplus\bar{\mathbf4}=8$ |
| declared content, $N_f=n$ Dirac | $2$ Dirac $=4$ Weyl $=8$ states | $3$ Dirac $=6$ Weyl $=12$ states | $4$ Dirac $=8$ Weyl $=16$ states |
| Dirac fermions | $2$ | $3$ | $4$ |
| massless after a line-breaking, $(n-1)^{2}$ | $1$ | $4$ | $9$ |
| heavy, $2(n-1)$ | $2$ | $4$ | $6$ |
| real scalars, one Hermitian $n\times n$ | $4$ | $9$ | $16$ |
| scalar masses above, $\mu_\Xi$ / $\mu_\Xi+n\mu_s$ | $\mu_\Xi$ / $\mu_\Xi+2\mu_s$ | $\mu_\Xi$ / $\mu_\Xi+3\mu_s$ | $\mu_\Xi$ / $\mu_\Xi+4\mu_s$ |
| scalars eaten / surviving, $2(n-1)$ / $(n-1)^{2}+1$ | $2$ / $2$ | $4$ / $5$ | $6$ / $10$ |
| on-shell degrees of freedom | $18$ | $37$ | $62$ |
| thermal weight $g_{*}$ | $17$ | $35.5$ | $60$ |
| $b_{0}$ | $\tfrac{17}{3}$ | $\tfrac{17}{2}$ | $\tfrac{34}{3}$ |

Read the two rows that differ. In $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$ the count of fermions is set by pairing a module with its conjugate, and the minimum is one $\mathbf n\oplus\bar{\mathbf n}$ pair. In $\mathrm{SU}(2)$ the conjugate *is* the module, so pairing gives nothing, and the count is set instead by the parity of the number of multiplets — still $2n=4$ states, by a different route. The number of Dirac fermions is $n$ in all three cases: two, three, four.

## The Coefficient at Two Lines

The same three terms as at every $n\ge2$, with the content of this note — two Dirac doublets, one real adjoint scalar, one real singlet:

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s ,
\qquad C_A=2,\quad T_R=\tfrac12,\quad N_f=2,\quad T_Sn_s=2+0=2 .
$$

| contribution | the number | its term |
| --- | --- | --- |
| the three connections | $C_A=2$ | $+\tfrac{11}{3}\cdot2=+\tfrac{22}{3}=+7.333$ |
| the four Weyl doublets | $N_f=2$ Dirac | $-\tfrac43\cdot\tfrac12\cdot2=-\tfrac43=-1.333$ |
| the scalar, $\mathbf3\oplus\mathbf1$ | $T_Sn_s=2+0$ | $-\tfrac16\cdot2=-\tfrac13=-0.333$ |
| total | | $\mathbf{\tfrac{17}{3}=5.667}$ |

**Parity fixed a floor, not the count.** Witten parity forbids an odd number of doublets, so the smallest legal content is two doublets — four states, one Dirac. The coefficient uses $N_f=2$ Dirac, which is four doublets and eight states: the group's floor doubled by the same declaration that at $n=4$ multiplies the minimum by four. What parity fixes is the parity of the count; what the note fixes is the count.

**Index and dimension are different numbers.** The adjoint of $\mathrm{SU}(2)$ is three-dimensional, but its Dynkin index is $T(\mathbf3)=C_A=2$, so $T_Sn_s=2+0=2$ and the scalar term is $-\tfrac13$. The dimension three enters the count of degrees of freedom — three polarisation pairs — and never the coefficient.

## What Is Derived and What Is Declared

| item | where it comes from | status |
| --- | --- | --- |
| $\mathrm{SU}(2)$ | the unitary group of a two-dimensional carrier | derived, given the carrier |
| the three | $2\times2$ cells minus the trace | derived |
| $\mathbf2\cong\bar{\mathbf2}$ | pseudo-reality of the fundamental | derived |
| the count four | Witten parity: the number of doublets is even | derived |
| the absence of a local anomaly | $d^{abc}=0$ | derived |
| the identification of the two lines with observed states | — | declared |
| one coupling | one factor | derived |

Nothing about the *number* is declared here. The declaration is only what the two lines are.

## The Checks

| claim | check | result |
| --- | --- | --- |
| the dimension | $4$ cells minus the trace | $3$ |
| the rank | maximal torus of $\mathfrak{su}(2)$ | $1$ |
| the algebra is simple | Lie closure of each single generator | $3$ of $3$ |
| the local anomaly | $d^{abc}$ for $\mathfrak{su}(2)$ | $0$ identically |
| the global anomaly | $\pi_4(\mathrm{SU}(2))$ | $\mathbb Z_2$; odd doublet count forbidden |
| the minimal content | even number of doublets | $2\cdot\mathbf2=4$; the declared content is $4\cdot\mathbf2=8$ |
| the counted degrees of freedom | $2\cdot3$ gauge $+8$ fermion $+4$ scalar | $18$ |
| the thermal weight | $6+4+\tfrac78\cdot8$ | $17$ |
| the adjoint | $\operatorname{Sym}^{2}\mathbf2$ | $\mathbf3$ |
| the mass term | $\mathbf2\otimes\mathbf2=\mathbf3\oplus\mathbf1$ | a singlet exists, so allowed |
| the diagonal frame | traceless diagonal dimension | $1$; no frame |
| the heavy count | $\Delta d=2$ | $2$ at $8v^{2}$ |
| the massless count | the Cartan | $1$ |

## Distinctions That Are Easy to Lose

**Pseudo-real is not real.** $\mathbf2\cong\bar{\mathbf2}$ means the conjugate is equivalent, not identical: the equivalence is $i\sigma_2$, which is antisymmetric, and that antisymmetry is what makes the mass term possible and what makes the Witten parity a parity rather than a count of multiplets.

**Two instructions, one word.** "Two" names the doublet index, which is gauged, and it names the multiplicity of doublets, which is not. Only the first is a symmetry. Collapsing the two is the error that makes an ungauged label look like a factor.

**A vanishing local anomaly is not the absence of conditions.** $d^{abc}=0$ kills the perturbative constraint and leaves the global one, which is stronger: it fixes the parity of the content. The case that looks freest is the one where the group says most.

**A mass the group permits is not a mass the model needs.** The bilinear exists; whether it is present is a separate question about the scalar sector, and this note does not answer it.

## Summary

**One group.** $\mathrm{SU}(2)$, three real dimensions, rank one, one coupling, two lines. No product, no factor.

The three are the whole gauge sector: four cells less the trace. The algebra is simple and the adjoint is the symmetric square of the fundamental, so gauge fields and matter come from one module.

The matter is four Weyl doublets: eight fermion states, two Dirac fermions (the group's minimum is two doublets, and the content doubles it). One doublet is illegal because $\pi_4(\mathrm{SU}(2))=\mathbb Z_2$, and the local anomaly vanishes identically, so the count is fixed by a global parity and not by a trace. This is the only one of the three pure models whose fermion number the group decides.

The conjugate collapses: $\mathbf2\cong\bar{\mathbf2}$, so particles and antiparticles share a multiplet and the index inside the doublet is the group's own index, while the label between doublets is a multiplicity.

There is no diagonal frame — the traceless diagonal space is one-dimensional — and breaking by a line leaves one massless direction, the Cartan, and two at $8v^{2}$.

**The row in the ledger.** Two Dirac fermions, three gauge fields, rank one, and a count the group fixes.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $G=\mathrm{SU}(2)$ | the group, acting on the two-dimensional complex carrier |
| $\mathbf2$ | the fundamental, pseudo-real, self-conjugate |
| $D$ | the vacuum direction, $\operatorname{diag}(1,-1)$ |
| $g_2$ | the one coupling |
| $\Delta d$ | the difference of diagonal entries a generator moves |

## Further Reading

- [A Pure SU(3) Model: Three Lines, Eight Generators](su3.html). The $n=3$ row, where the pairing does the work.
- [The Primordial Model: Four Lines, Fifteen Generators, One Declaration](../../articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.html). The $n=4$ row, where the count is declared and not derived.
- [The Eight Weyl Fields Above $M_C$](../../articles_physics/the-eight-weyl-fields-above-m-c.html). The content question at four lines, with the anomaly bookkeeping this note's ledger compares against.
- [The Model Comparison](su-comparison.html). All seven rows of the same construction, with the count tables.
- [A Pure SU(4) Model](su4.html). The $n=4$ row, where the count is declared and not derived.
- [Internal Note: The Strong Interaction in the Biquaternion Corpus](../internal-note-on-the-strong-interaction-in-the-corpus.html). On what the algebra reaches and what it does not.
