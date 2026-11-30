# __The Feynman Rules at $g_4=0$: Two Vertex Types, Fifteen Free Ghosts and No Ward Identity to Satisfy (simplified)__

----> <a href="../articles_physics/the-feynman-rules-at-g-four-zero-two-vertex-types-fifteen-free-ghosts-and-no-ward-identity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** When the coupling is set to zero, two vertex types survive, five propagator types remain, fifteen ghosts are free, and the Slavnov–Taylor identities collapse to fifteen abelian Ward identities — and the vertex list is not the general list with $g_4$ erased from each entry, because five of the seven types disappear identically rather than approximately.

## The Load-Bearing Ideas

### 1. The covariant derivative is the whole difference

$$
D_{\imath}=\partial_{\imath}-ig_4\sum_{a=1}^{15}A_{a,\imath}t_a\ \longrightarrow\ \partial_{\imath}.
$$

Three rows change at once: the curvature loses its commutator and becomes the abelian $F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$; the fermion kinetic term loses the connection; the scalar kinetic term loses the connection. The quartic potential and the two Yukawa structures carry no derivative and are copied character for character.

### 2. Two vertex types survive, and five of the seven die

| type | fields | origin |
|---|---|---|
| scalar quartic | four scalars | the four quartic monomials of $V(\Xi)$ |
| Yukawa | two fermions and one scalar | the two structures $y\Xi$ and $y'(\operatorname{tr}\Xi)\mathbb{1}$ |

The quartic is one type with four realisations, since the four monomials are four index contractions of one four-scalar vertex; the Yukawa is one type with two realisations, since $y$ and $y'$ multiply the same fermion bilinear by two different scalar combinations; and the scalar cubic is absent by declaration and not by the substitution, since $\operatorname{tr}\Xi^3$ is dimensionally admissible and declined by the ledger, so $V$ is even.

The five that die: the three-connection vertex and the four-connection vertex, because $f_{abc}=0$ identically; the fermion–connection vertex, because the covariant derivative is ordinary; and the scalar–connection two-point and three-point vertices, for the same reason. The ghost–connection vertex goes with them but is not one of the five: it belongs to the fixing's row rather than to the seven, and at $g_4=0$ the ghost action loses the connection.

The count is not a limit of the general count: at $g_4\ne0$ the seven types are seven, at $g_4=0$ the two survivors are two, and the five vanish identically. A reader who sets $g_4=0$ inside a general vertex has already assumed what this article computes — the general vertex is proportional to $g_4$, so setting the coupling to zero removes the vertex and does not produce a new rule.

### 3. Five propagator types, not five fields

| field | count | mass | propagator |
|---|---|---|---|
| the fifteen connections | $15$ | $0$ | $\dfrac{i\delta_{ab}(-\delta_{\imath\jmath}+k_{\imath}k_{\jmath}/k^2)}{k^2+i\epsilon}$ |
| the fifteen ghosts | $15$ | $0$ | $\dfrac{i\delta_{ab}}{k^2}$ |
| the sixteen Weyl fields | $16$ | $0$ | $\dfrac{i\sum_{\imath}\varepsilon_{\imath}\sigma_{\imath}k_{\imath}}{k^2}$ per field |
| the traceless scalar block | $15$ | $\mu_{\Xi}$ | $\dfrac{i}{k^2-\mu_{\Xi}+i\epsilon}$ |
| the scalar trace | $1$ | $\mu_{\Xi}+4\mu_s$ | $\dfrac{i}{k^2-(\mu_{\Xi}+4\mu_s)+i\epsilon}$ |

The connection and the ghost are degenerate across the fifteen labels because the algebra is abelian; the fermions are massless because the vacuum is $\Xi=0$ and $\mathbb{M}(\Xi)=y\Xi+y'(\operatorname{tr}\Xi)\mathbb{1}$ vanishes there; the scalar splits $15+1$ because the trace direction is the one the quartic separates. There is no mixing matrix: no direction of the adjoint is distinguished, so the fifteen do not rotate into one another and no mass matrix has to be inverted, and the $15+1$ scalar split is the only split in the table — the trace of the algebra rather than a condensate. The longitudinal mode is a gauge orbit and not a particle: each abelian connection has two transverse polarisations, so the physical count is $30$, the longitudinal part removed by the fixing, and the ghost is the measure's record of that removal and costs no interaction.

### 4. Why the ghosts are free, and what happens to the identities

$$
\mathcal{L}_{\mathrm{gh}}=\sum_a\bar c_a\,\Box\,c_a,
$$

with no $A$ in the operator: the Faddeev–Popov determinant is field-independent, so the fifteen ghosts are free, massless and decoupled, and every normalised correlator can drop them — but they are still counted, because the apparatus is the map from the gauge-fixed action to diagrams and the measure is part of that map.

The identities are not the parent's identities at $g_4=0$: the $\mathrm{SU}(4)$ Slavnov–Taylor identities contain the structure constants $f_{abc}$, and at $g_4=0$ those vanish identically, so the identities degenerate to fifteen independent abelian Ward identities. The degeneration is exact and not a limit: there is no expansion in $g_4$ around the abelian point that recovers the non-abelian family, because the algebra at the point is not the algebra of the family. Each abelian identity says one current is conserved, and with $g_4=0$ no fermion and no scalar carries a connection charge, so those currents vanish and the Ward identities impose nothing on the surviving vertices — that is the precise sense in which there is no Ward identity to satisfy: the identities exist, but the only charges they would constrain are zero.

And the ghost pole is at $k^2=0$ and is not shared with a Goldstone: there is no Goldstone at $g_4=0$, because there is no condensate and no vector mass, the only scalar masses being $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_s$, and the ghost knows nothing of them — the parent's $\zeta$-pole structure is absent, and with it the whole $R_\xi$ apparatus that a broken phase needs.

### 5. What the apparatus does not contain

No three-connection or four-connection vertex: the connection is free and abelian, and its only interactions would be with a charged current, and there is none. No fermion–connection vertex: the sixteen Weyl fields are free in the connection, the general fermion–connection table vanishes identically, and the selection rule that table carried is no longer a rule of this case. No scalar–connection vertex: the scalar kinetic term is ordinary, so the two- and three-point vertices of the general scalar sector are gone, and with them the $120$ symmetric pairs of the $AA\Xi\Xi$ block, leaving the scalar with only its quartic and its Yukawa. No ghost–connection vertex: the ghosts are free, and the vertex that would cancel longitudinal connection contributions in a loop has nothing to cancel. And no anomaly triangle: with no fermion–connection vertex there is no triangle of charged fermions, and the abelian anomaly of the case is absent because the charges are zero.

### 6. Scope, and the names that are refused

Above $M_{\mathrm{VR}}$, at $g_4=0$, with fifteen abelian connections, sixteen Weyl fields, the Hermitian scalar matrix $\Xi$ and the fixing and ghosts that the census keeps outside the eleven rows; nothing below $M_{\mathrm{VR}}$ is used, and the names Maxwell, Dirac and Proca are refused for the same reason they are refused in the field-equation article — the particles those names denote do not exist above the restructuring.

## Five-Sentence Summary

1. Setting $g_4=0$ makes the covariant derivative ordinary, which kills the curvature's commutator and removes the connection from both kinetic terms.
2. Two vertex types survive — a quartic with four realisations and a Yukawa with two — while five of the seven die identically because $f_{abc}=0$ or because the connection is absent.
3. Five propagator types remain, with the connections and ghosts degenerate and massless, the fermions massless through $\mathbb{M}(0)=0$, and the scalar split $15+1$ at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_s$.
4. The ghosts are free because their operator contains no connection, and the Slavnov–Taylor identities collapse exactly to fifteen abelian Ward identities whose charges are all zero.
5. There is no three- or four-connection, fermion–connection, scalar–connection or ghost–connection vertex, and no anomaly triangle, because the charges are zero.

## One-Sentence Version

At $g_4=0$ only a scalar quartic and a Yukawa vertex survive, five propagator types remain with all fifteen connections and ghosts free and massless, and the gauge identities degenerate exactly to fifteen abelian Ward identities that constrain nothing.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the prose justification of each refused name.

Kept: the covariant-derivative substitution and its three consequences; the two surviving types with their realisation counts; the ledger's refusal of the cubic; all five dying vertices plus the ghost's separate status; the not-a-limit warning; the full propagator table; the no-mixing and $30$-polarisation arguments; the free-ghost Lagrangian and the measure remark; the exact degeneration with the no-expansion statement; the zero-charge reading; the absent Goldstone and $R_\xi$; and all five absences including the $120$ entry count.
