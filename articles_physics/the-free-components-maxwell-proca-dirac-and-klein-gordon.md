# __The Free Components: Maxwell, Proca, Dirac and Klein–Gordon__


----> <a href="../articles_physics_simplified/the-free-components-maxwell-proca-dirac-and-klein-gordon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The free layer is one case, and it has four leaves. What are the four leaves, what is each one's
density, equation, propagator and ledger, and how do the four fit together as one case tree?

**The answer.**

$$
\boxed{\;
\text{Maxwell},\quad\text{Proca},\quad\text{Dirac},\quad\text{Klein–Gordon}.\;}
$$

The four leaves are the four block types: the massless vector, the massive vector, the Dirac fermion and the real
scalar. Each is a deletion of the free layer's other three block types, and each carries its own ledger.

**Where the result sits.**
This is the sixteenth and last rung. [The Gases rung](the-free-gases-three-statistics-and-one-temperature.html)
gives the thermal face; this rung takes the four leaves and states them one by one. The components rung is the
case tree's floor.

**What the article does not do.** It does not add a new density; the four densities are the free density's four block
types. It states the four leaves and their ledgers.

## Maxwell

Maxwell is the massless vector leaf. Its density is

$$
\mathcal L_{\mathrm{Maxwell}}=-\tfrac14F_{\imath\jmath}F_{\imath\jmath}.
$$

Its equation is

$$
\partial_{\imath} F_{\imath\jmath}=0,
$$

with the gauge invariance $A_{\imath}\to A_{\imath}+\partial_{\imath}\alpha$. Its propagator is the transverse part divided by $k^2$.
Its ledger is one row, zero vertices, zero parameters.

Maxwell is the photon-kinetic part of Electrodynamics and the spin-1 leaf of the free layer. The two ledgers agree: the
photon kinetic term is one row in both.

## Proca

Proca is the massive vector leaf. Its density is

$$
\mathcal L_{\mathrm{Proca}}
=-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}+M_W^2W_{+,\imath} W_{-,\imath} .
$$

Its equation is

$$
\partial_{\imath} F_{\imath\jmath}+M_W^2W_{\jmath}=0,
$$

with the divergence condition $\partial_{\imath} W_{\imath}=0$. Its propagator is the transverse part divided by $k^2-M_W^2$.
Its ledger is two rows (the kinetic term and the mass), zero vertices, one parameter.

Proca is the massive-vector part of the electroweak sector and the spin-1 leaf with a mass. The two ledgers agree: the
$W$ kinetic term and the $W$ mass are two rows in both.

## Dirac

Dirac is the spin-1/2 leaf. Its density is

$$
\mathcal L_{\mathrm{Dirac}}
=-\sum_{\imath}\bar{\tilde{Ξ}}_e\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_e)\,\vec e_{\mathrm{spt}(\imath)} - m_e\bar{\tilde{Ξ}}_e\tilde{Ξ}_e .
$$

Its equation is

$$
(-\sum_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}-m_e)\tilde{Ξ}_e=0,
$$

with the chiral split at $m_e=0$. Its propagator is $i/(\mathbf{g}_{\imath} p_{\imath}-m_e+i\epsilon)$. Its ledger is two rows (the kinetic
term and the mass), zero vertices, one parameter.

Dirac is the fermion-kinetic part of QED and the spin-1/2 leaf of the free layer. The two ledgers agree: the electron
kinetic term and the electron mass are two rows in both. The leaf keeps one fermion; the other eleven are the other
leaves' matter, and the free layer keeps them all.

## Four Readings of One Equation, and Why a List of Components Mixes Them

**Daviau's choice of which coefficient is scalar can be made four ways, and the four readings so obtained are a single orbit of a group of order four.** The group is the quotient of the invertibles by their identity component, $D=\Gamma_{1,3}/\Gamma_{0,1,3}$: an invertible element either keeps or reverses the sense of time and either keeps or reverses the sense of space, the two signs are independent, and the action on the four readings is free and transitive. **The same group sits inside the algebra as the Klein four $\{1,\bar{\cdot},{}^{\natural},{}^{*}\}$, and the four blocks of the eight coordinates are its characters** — which is why the block decomposition is canonical.

**The consequence for the component list is structural, not stylistic.** Of the three maps that carry one reading to another, one is real-linear in the coefficients and two are the coefficient conjugation. A map preserving the complex structure is complex-linear, and a complex-linear combination — a rotation of the field, a change of basis, a plane wave — therefore **cannot** carry one reading into another. **A formalism whose field is a column of complex numbers performs exactly those operations as its ordinary ones, so it must mix readings that the algebra keeps apart.** The four separate creation and annihilation pairs of quantum electrodynamics are the physical face of this: the discreteness of the four types is already a discreteness of the algebra's conjugation group, visible before any field operator is written.

**What is not claimed.** The four readings are not four equations and not four particles; they are four displays of one equation, and the group statement says only how the displays are related.

## Klein–Gordon

Klein–Gordon is the scalar leaf. Its density is

$$
\mathcal L_{\mathrm{KG}}
=\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2 .
$$

Its equation is

$$
(\Box-m_h^2)h=0,
$$

with the two frequency branches. Its propagator is $i/(k^2-m_h^2+i\epsilon)$. Its ledger is two rows (the kinetic term
and the mass), zero vertices, one parameter.

Klein–Gordon is the scalar-kinetic part of the scalar sector and the spin-0 leaf of the free layer. The two ledgers
agree: the $h$ kinetic term and the $h$ mass are two rows in both.

## The Case Tree

The four leaves are the four block types, and the tree is

$$
\text{free layer}\longrightarrow
\begin{cases}
\text{Maxwell}\\
\text{Proca}\\
\text{Dirac}\\
\text{Klein–Gordon}
\end{cases}
$$

Each leaf deletes the other three block types. The deletion is exact, and the leaf's ledger is the free ledger with the
other three rows removed.

The tree's root is the free layer, and the free layer's root is the display. The chain of deletions is

$$
\text{display}\longrightarrow\text{free layer}\longrightarrow\text{leaf}.
$$

The chain is the case tree's spine, and the four leaves are its floor.

## The Ledger

| leaf | the density | the equation | the propagator | rows | parameters |
|---|---|---|---|---|---|
| Maxwell | $-\tfrac14F^2$ | $\partial_{\imath} F_{\imath\jmath}=0$ | transverse $/k^2$ | 1 | 0 |
| Proca | $-\tfrac12W^2+M_W^2W^2$ | $\partial_{\imath} F_{\imath\jmath}+M_W^2W_{\jmath}=0$ | transverse $/(k^2-M_W^2)$ | 2 | 1 |
| Dirac | $\bar{\tilde{Ξ}}(\mathbf{D}_{\partial}-m)\tilde{Ξ}$ | $(\mathbf{D}_{\partial}-m)\tilde{Ξ}=0$ | $i/(\mathbf{g}_{\imath} p_{\imath}-m)$ | 2 | 1 |
| Klein–Gordon | $\tfrac12(\partial h)^2-\tfrac12m_h^2h^2$ | $(\Box-m_h^2)h=0$ | $i/(k^2-m_h^2)$ | 2 | 1 |

The ledger is the case tree's floor. Every leaf has zero vertices; only Maxwell has zero parameters.

## Five Checks

**The density check.** Each leaf's density is one term of the free density. The check is the term.

**The equation check.** Each leaf's equation is the variation of its density. The check is the Euler–Lagrange equation.

**The propagator check.** Each leaf's propagator is the inverse of its kinetic operator. The check is the pole.

**The ledger check.** Each leaf's rows and parameters are the free ledger's rows and parameters restricted to the
leaf. The check is the count.

**The tree check.** The four leaves are the four block types; the tree's root is the free layer. The check is the
deletion.

## The Components' Consistency

The components are consistent with the free layer's ledger. The four leaves' rows sum to

$$
1+2+2+2=7,
$$

and the free layer's twenty-nine are the same kinds with the rest restored: two more curvatures (the gluon and the
$Z$), eleven more fermion kinetic rows, eight more fermion masses and the $Z$ mass. The parameters are consistent in
the same way: $m_e$ and $m_h$ are among the free layer's ten, the other eight fermion masses are the rest, and the
Proca mass $M_W$ is the one leaf parameter the ten does not count, because the ten are the nine masses and $m_h$.

The consistency is the check that the components rung is a restriction of the free layer and not a separate list.

## The Components' Radius

The radius is the other three block types. Inside a leaf is its own density, equation and propagator; outside are the
other three leaves. The boundary is the deletion that produced the leaf.

The radius is the last one of the category. The free layer's radius is the interaction; the leaf's radius is the other
leaves. The two radii are the same statement at two levels of the tree.

## Summary

The free layer has four leaves: Maxwell, Proca, Dirac and Klein–Gordon. Each is one block type, with its density,
equation, propagator and ledger. The four leaves are the case tree's floor, and the tree's root is the free layer,
whose root is the display.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L_{\mathrm{Maxwell}}$ | the massless vector density |
| $\mathcal L_{\mathrm{Proca}}$ | the massive vector density |
| $\mathcal L_{\mathrm{Dirac}}$ | the fermion density |
| $\mathcal L_{\mathrm{KG}}$ | the scalar density |
| $M_W,m_e,m_h$ | the leaf masses |

## Further Reading

- Alexandre Proca, “Sur la théorie ondulatoire des électrons positifs et négatifs,” *Journal de Physique et le Radium* 7 (1936), for the massive vector.
- Paul A. M. Dirac, “The Quantum Theory of the Electron,” *Proceedings of the Royal Society A* 117 (1928), for the fermion equation.
- Oskar Klein and Walter Gordon, “Über die relativistische Quantentheorie,” *Annalen der Physik* 394 (1926), for the scalar equation.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the case tree and the four leaves.
