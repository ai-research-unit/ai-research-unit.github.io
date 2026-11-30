# __The Feynman Rules at $g_4=0$: Two Vertex Types, Fifteen Free Ghosts and No Ward Identity to Satisfy__

----> <a href="../articles_physics_simplified/the-feynman-rules-at-g-four-zero-two-vertex-types-fifteen-free-ghosts-and-no-ward-identity_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The force-free case is the primordial Lagrangian with its one coupling set to zero. **What remains of the Feynman rules when the covariant derivative becomes an ordinary one?**

**The answer.**

$$
\boxed{\;\text{two vertex types survive, five propagator types remain, fifteen ghosts are free, and the Slavnov--Taylor identities collapse to fifteen abelian Ward identities.}\;}
$$

**Two statements.** **The vertex list is not the general list with $g_4$ erased from each entry**: five of the seven vertex types disappear because the structures that carried them were the commutator, the connection in the fermion kinetic term and the connection in the scalar kinetic term. **And the ghost sector survives as a measure but not as an interaction**: the fifteen ghosts are present, massless and decoupled, and the identities they would enforce are the identities of fifteen commuting phase rotations.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_4=0$, with fifteen abelian connections, sixteen Weyl fields, the Hermitian scalar matrix $\Xi$ and the fixing and ghosts that the census keeps outside the eleven rows. **Nothing below $M_{\mathrm{VR}}$ is used**, and the names Maxwell, Dirac and Proca are refused for the same reason they are refused in the field-equation article: the particles those names denote do not exist above the restructuring.

**Position.** The apparatus article of *Biquaternion Universe Primordial Model Force-Free*. The general rules are [the band's](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html); this article records only what the substitution changes.

## The Vertex List After the Substitution

**The covariant derivative is the whole difference.**

$$
D_{\imath}=\partial_{\imath}-ig_4\sum_{a=1}^{15}A_{a,\imath}t_{a}
\;\longrightarrow\;
\partial_{\imath}.
$$

**Three rows change at once.** The curvature loses its commutator and becomes the abelian $F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$; the fermion kinetic term loses the connection; the scalar kinetic term loses the connection. **The quartic potential and the two Yukawa structures carry no derivative and are copied character for character.**

**Two vertex types survive.**

| type | fields | origin |
| --- | --- | --- |
| scalar quartic | four scalars | the four quartic monomials of $V(\Xi)$ |
| Yukawa | two fermions and one scalar | the two structures $y\Xi$ and $y'(\operatorname{tr}\Xi)\mathbb 1$ |

**The quartic is one type with four realisations**, because the four monomials are four index contractions of one four-scalar vertex. **The Yukawa is one type with two realisations**, because $y$ and $y'$ multiply the same fermion bilinear by two different scalar combinations. **The scalar cubic is absent by declaration**, not by the substitution: $\operatorname{tr}\Xi^{3}$ is dimensionally admissible and declined by the ledger, so $V$ is even.

**Five of the seven vertex types die.**

- the three-connection vertex, because $f_{abc}=0$ identically;
- the four-connection vertex, for the same reason;
- the fermion--connection vertex, because the covariant derivative is ordinary;
- the scalar--connection two-point vertex, for the same reason;
- the scalar--connection three-point vertex, for the same reason.

**The ghost--connection vertex goes with them and is not one of the five**: it belongs to the fixing's row rather than to the seven, and at $g_4=0$ the ghost action loses the connection.

**The count is not a limit of the general count.** At $g_4\neq0$ the seven types are seven; at $g_4=0$ the two survivors are two, and the five that vanish do so identically rather than approximately. **A reader who sets $g_4=0$ inside a general vertex has already assumed what this article computes**: the general vertex is proportional to $g_4$, so setting the coupling to zero removes the vertex and does not produce a new rule.

## The Five Propagators

**The quadratic part is diagonal in the fifteen labels and in the sixteen scalar components, with one split.**

| field | count | mass | propagator |
| --- | --- | --- | --- |
| the fifteen connections | $15$ | $0$ | $\dfrac{i\delta_{ab}(-\delta_{\imath\jmath}+k_{\imath}k_{\jmath}/k^{2})}{k^{2}+i\epsilon}$ |
| the fifteen ghosts | $15$ | $0$ | $\dfrac{i\delta_{ab}}{k^{2}}$ |
| the sixteen Weyl fields | $16$ | $0$ | $\dfrac{i\sum_{\imath}\varepsilon_{\imath}\sigma_{\imath}k_{\imath}}{k^{2}}$ per field |
| the traceless scalar block | $15$ | $\mu_{\Xi}$ | $\dfrac{i}{k^{2}-\mu_{\Xi}+i\epsilon}$ |
| the scalar trace | $1$ | $\mu_{\Xi}+4\mu_{s}$ | $\dfrac{i}{k^{2}-(\mu_{\Xi}+4\mu_{s})+i\epsilon}$ |

**Five propagator types, not five fields.** The connection and the ghost are degenerate across the fifteen labels because the algebra is abelian; the fermions are massless because the vacuum is $\Xi=0$ and the mass matrix $\mathbb M(\Xi)=y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ vanishes there; the scalar splits $15+1$ because the trace direction is the one the quartic separates.

**There is no mixing matrix.** Above $M_{\mathrm{VR}}$ no direction of the adjoint is distinguished, so the fifteen connections do not rotate into one another and no mass matrix has to be inverted. **The $15+1$ split of the scalar is the only split in the table**, and it is the trace of the algebra rather than a condensate.

**The longitudinal mode is a gauge orbit, not a particle.** Each abelian connection has two transverse polarisations, so the physical count is $30$; the longitudinal part is removed by the fixing and is not a third state. **The ghost is the measure's record of that removal**, and at $g_4=0$ it costs no interaction.

## Why the Ghosts Are Free

**The Faddeev--Popov determinant at $g_4=0$ is field-independent.**

$$
\mathcal{L}_{\mathrm{gh}}=\sum_{a}\bar c_{a}\,\Box\,c_{a},
$$

**with no $A$ in the operator.** The fifteen ghosts are therefore free, massless and decoupled, and every normalised correlator can drop them. **They are still counted**, because the apparatus is the map from the gauge-fixed action to diagrams and the measure is part of that map.

**The identities are not the parent's identities at $g_4=0$.** The $\mathrm{SU}(4)$ Slavnov--Taylor identities contain the structure constants $f_{abc}$; at $g_4=0$ those constants vanish identically, so the identities degenerate to fifteen independent abelian Ward identities. **The degeneration is exact and not a limit**: there is no expansion in $g_4$ around the abelian point that recovers the non-abelian family, because the algebra at the point is not the algebra of the family.

**Each abelian identity says that one current is conserved.** With $g_4=0$ no fermion and no scalar carries a connection charge, so those currents vanish and the Ward identities impose nothing on the surviving vertices. **That is the precise sense in which there is no Ward identity to satisfy**: the identities exist, but the only charges they would constrain are zero.

**The ghost pole is at $k^{2}=0$ and is not shared with a Goldstone.** There is no Goldstone at $g_4=0$, because there is no condensate and no vector mass; the only scalar masses are $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$, and the ghost knows nothing of them. **The parent's $\zeta$-pole structure is absent**, and with it the whole apparatus of $R_\xi$ conditions that a broken phase needs.

## What the Apparatus Does Not Contain

**No three-connection or four-connection vertex.** The connection is free and abelian; its only interactions would be with a charged current, and there is none.

**No fermion--connection vertex.** The sixteen Weyl fields are free in the connection. **The general fermion--connection table vanishes identically**, and the selection rule that table carried is no longer a rule of this case.

**No scalar--connection vertex.** The scalar kinetic term is ordinary, so the scalar does not see the connection. **The two- and three-point vertices of the general scalar sector are gone, and with them the $120$ symmetric pairs of the $AA\Xi\Xi$ block**, and the scalar's only interactions are its quartic and its Yukawa.

**No ghost--connection vertex.** The ghosts are free, and the ghost--connection vertex that would cancel the longitudinal connection contributions in a loop has nothing to cancel.

**No anomaly triangle.** With no fermion--connection vertex there is no triangle of charged fermions; the abelian anomaly of the case is absent because the charges are zero.

## Checks

1. The covariant derivative becomes ordinary, so the three rows that carried it lose their interactions.
2. The quartic and the two Yukawa structures carry no derivative and survive.
3. The scalar cubic is absent by the ledger, not by the substitution.
4. The five gauge-fed vertex types vanish because $f_{abc}=0$ or because the connection is absent from the kinetic term.
5. The propagator table has five types: connection, ghost, fermion, traceless scalar, trace scalar.
6. All fifteen connections and all fifteen ghosts are massless and degenerate.
7. The fifteen ghosts are free because their operator contains no connection.
8. The Slavnov--Taylor identities collapse to fifteen abelian Ward identities, and the charges those identities would constrain are zero.
9. The $120$ nonzero $AA\Xi\Xi$ entries of the general scalar--connection sector vanish identically.

## Summary

**The force-free case has an apparatus, and it is small.** Two vertex types survive — the scalar quartic and the Yukawa — and five propagator types remain: fifteen massless connections, fifteen free ghosts, sixteen massless Weyl fields, fifteen scalars at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$. **The ghosts are present but decoupled, and the identities they enforce are the abelian ones.** The general rules are not recovered by setting $g_4=0$ in their vertices; the case is a different algebra, and its apparatus is the algebra's.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $g_4$ | the one coupling of the primordial model, set to zero here |
| $A_{a,\imath}$ | the fifteen abelian connections |
| $\Xi$ | the Hermitian $4\times4$ scalar, $15+1$ real components |
| $\mu_{\Xi},\mu_{s}$ | the two scalar mass parameters |
| $\lambda_{1},\dots,\lambda_{4}$ | the four quartic couplings |
| $y,y'$ | the two Yukawa structures |
| $c_{a},\bar c_{a}$ | the fifteen free ghosts |

## Further Reading

- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The general rules this article specialises.
- [The Particular Case With No Force](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html). The action and the vertex census.
- [The Field Equations of the Case With No Force](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html). The equations the propagators invert.
- [Biquaternion Universe Primordial Model Force-Free](../physics.html). The category.
