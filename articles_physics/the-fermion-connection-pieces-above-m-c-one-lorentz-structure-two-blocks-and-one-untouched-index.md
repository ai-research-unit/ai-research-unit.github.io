# __The Fermion–Connection Pieces Above $M_{\mathrm{VR}}$: One Lorentz Structure, Two Blocks and No Extra Index__

----> <a href="../articles_physics_simplified/the-fermion-connection-pieces-above-m-c-one-lorentz-structure-two-blocks-and-one-untouched-index_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Row $2$ is $\bar\xi\,\bigl(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\bigr)\xi$ for eight Weyl fields. What interaction does it produce, how many group components does that interaction have, and what does it leave alone?

**The answer.** One Lorentz structure, two representation blocks, and no index beyond the quartet.

$$
\boxed{\;\bar\xi A\xi:\ \text{one frame basis operator},\ 15\ \text{generators},\ \text{two blocks},\ \text{one index}.\;}
$$

The vertex is fixed by the representation and carries no free number. Its strength is $g_{4}$, which is row $1$'s constant, **and not a second coupling.**

## The Kinetic Term and Its Blocks

The covariant derivative splits by representation, and the two blocks differ by a sign and a transpose.

$$
D_{\imath}\xi_{i}=\partial_{\imath}\xi_{i}-ig_{4}\sum_{a}\sum_{j}A_{a,\imath}(t_{a})_{ij}\xi_{j},
\qquad
D_{\imath}\bar\xi_{i}=\partial_{\imath}\bar\xi_{i}+ig_{4}\sum_{a}A_{a,\imath}\sum_{j}\bar\xi_{j}(t_{a})_{ji}.
$$

One carries the index up and the other down, which is the whole of the sign difference. For $\xi\in\bar{\mathbf4}$ the generator matrices are $-t_{a}^{T}$, **the conjugate representation's matrices**, and the count of them is the same fifteen.

The same $g_{4}$ in both blocks is the statement that this is one force. A theory with different couplings for $\mathbf4$ and $\bar{\mathbf4}$ would not be a gauge theory of the connection it writes; the identity of the coupling across representations is what makes the sector a sector.

## One Lorentz Structure

At dimension four the fermion bilinear has exactly one frame-basis-operator structure.

| candidate | verdict | reason |
|---|---|---|
| $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ | admitted | vector, dimension four |
| $S_{\imath\jmath}=\tfrac{i}{2}\bigl[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr]$ | excluded | the Pauli term is dimension five |
| $L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}\vec e_z}$ | excluded | parity-odd and equivalent to the vector up to a total derivative, or axial with no partner |
| $\mathbb 1$ | excluded | would be a scalar density with a fermion bilinear and no derivative, dimension four but not a current |

So the vertex is one shape and not four. The axial current is a member of the same $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ structure for a massless field, and the corpus does not write it separately because for a Weyl field the vector and axial combinations are the same bilinear.

## The Two Blocks and One Hundred and Twenty-Eight Entries

Each block is a $4\times4$ matrix of frame-basis-operator structures times a $4\times4$ matrix of generators.

$$
\text{entries per block}=4\times4\times4\times2=128,
$$

counting the four frame components, the four-by-four generator matrix, and the two chiralities of the Weyl field. Two blocks give a doubled structure, and the doubling is the representation's and not a second vertex.

The fifteen generators act on each field and there is no second index to appear. The vertex is $\bar\xi_{\alpha}\,iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}\xi_{\alpha}$, **with $\alpha$ summed and nothing else left over**: the quartet index is the whole carrier, and [the count article](the-scalars-two-indices-and-the-count-sixteen.html) shows that a commutant would need a second label the algebra does not have.

## No Index Beyond the Quartet, and Why That Matters

**No generator sees anything but the quartet.** The gauge action is $X$ on the eight-dimensional space, so there is no label that a rotation could mix and no commutant for one to live in: the algebra is simple, and its only invariant is the identity.

Three consequences follow, and they are the article's real content.

First, the Yukawa coupling has nowhere to live but a number. It cannot carry a quartet index (invariance), it cannot carry a momentum (locality), and there is no other label. That is why the Yukawa block is a scalar and not a matrix.

Second, flavour has no gauge quantum number above $M_{\mathrm{VR}}$. The four lines are fixed by the gauge interaction, so the fermion–connection vertex is diagonal in the quartet index and the only place a line's identity enters the mass is a diagonal entry of the mass matrix in the quartet basis.

Third, no basis rotation is available. A matrix on a label would bring a $\mathrm{U}(n)$ with it and that rotation would remove parameters; a single number carries only a phase, and [the coefficients article](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html) removes exactly that one.

## The Current and Its Divergence

$$
j_{\xi,a,\imath}=\sum_{\alpha}\bar\xi_{\alpha}\,iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}\xi_{\alpha},
\qquad
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}j_{\xi,a,\imath}\neq0,
\qquad
\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{\xi,a,\imath}=0 .
$$

The ordinary divergence is not zero and the covariant one is. So no conserved charge exists in this phase: a conserved current requires a global symmetry of the full Lagrangian, and the fermion sector has none apart from the gauge symmetry itself, which the connection carries.

This is the phase's sharpest difference from the Standard Model. There, flavour currents are conserved at tree level and the charges are physical; here the gauge current is covariantly conserved and its charge is not, because the connection itself carries the charge.

## Checks

1. The blocks. $\mathbf4$ with $t_{a}$; $\bar{\mathbf4}$ with $-t_{a}^{T}$; fifteen each.
2. The Lorentz structures. One admitted, three excluded, each with a reason.
3. The entry count. $4\times4\times4\times2=128$ per block.
4. The index. One quartet label, no commutant, so nothing is inert and nothing is missing.
5. The coupling. The same $g_{4}$ in both blocks.
6. The current. Ordinary divergence nonzero, covariant divergence zero.
7. The consequence. The Yukawa coupling is one number and lives nowhere else.

## Summary

Row $2$ produces one vertex: $\bar\xi A\xi$, with one Lorentz structure, two representation blocks and the coupling $g_{4}$ in both. The fifteen generators act on the quartet index, and there is no second index for them to miss.

That single-index structure is what the rest of the category rests on. It is why the Yukawa coupling is one number, why flavour has no gauge quantum number above $M_{\mathrm{VR}}$, and why only a phase is removable from it.

The current is covariantly conserved and not ordinarily conserved, so this phase has no conserved gauge charge — the difference from the Standard Model that follows from having one connection and no residual group.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\xi_{i}$, $\bar\xi_{i}$ | the Weyl fields in $\mathbf4$ and $\bar{\mathbf4}$ |
| $t_{a}$, $-t_{a}^{T}$ | the generators in the two representations |
| $\alpha$ | the quartet index; the only index the gauge action sees |
| $j_{\xi,a,\imath}$ | the fermion current |

## Further Reading

- [The Fermion–Connection Vertex in the Quartet Basis](the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen.html). The same vertex read component by component.
- [The Lagrangian and the Sixteen](the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.html). The kinetic term and the Yukawa operator.
- [The Scalars and the Count Sixteen](the-scalars-two-indices-and-the-count-sixteen.html). The scalar content, and why no second index exists.
- [The Coefficients Above $M_{\mathrm{VR}}$](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html). The six removed entries.
- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The fields themselves.
