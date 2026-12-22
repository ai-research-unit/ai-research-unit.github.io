# __The Promotion of the Bosonic Electroweak System: The Gauge-Fixed Action, the Ghosts and the Five Propagators__


----> <a href="../articles_physics_simplified/the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** Promoting the classical bosonic electroweak model to a quantum system requires mode expansions for four gauge connections and one scalar doublet, a gauge-fixing procedure for the four connections, and the Faddeev–Popov ghosts. In the $R_\xi$ family the apparatus is five propagator types, four ghost pairs and one gauge parameter $\zeta$; there are no spin-half modes and no colour modes.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{gf}}
=-\frac{1}{2\xi_W}\bigl|\partial_{\imath} W_{\pm,\imath}\bigr|^2
-\frac{1}{2\xi_Z}(\partial_{\imath} Z_{\imath})^2
-\frac{1}{2\xi_A}(\partial_{\imath} A_{\imath})^2,
\qquad
\text{5 propagator types, 4 ghost pairs, 1 parameter } \zeta\;}
$$

The ghosts are Grassmann fields of the $\mathrm{SU}(2)_L$ factor and the abelian hypercharge factor; the abelian photon ghost decouples from the $S$-matrix. No physical state is a ghost.

## Mode Expansions

After symmetry breaking the free fields expand as:

- $W_{\pm,\imath}$: $p^2=M_W^2$, three polarisations, expansion with polarisation vectors $\epsilon_{\lambda,\imath}(p)$, $p_{\imath}\epsilon_{\imath,\lambda}=0$;
- $Z_{\imath}$: $p^2=M_Z^2$, three polarisations;
- $A_{\imath}$: $p^2=0$, two transverse polarisations;
- $h$: $p^2=m_h^2$, one real scalar mode;
- the three Goldstones $G_{\pm},G_{0}$: $p^2=\zeta M_{W,Z}^2$ in an $R_\xi$ gauge, unphysical.

There is no Dirac field and no spinor plane-wave expansion. The physical degrees of freedom count is $3+3+3+2+1=12$.

## Gauge Fixing

The gauge-fixing terms before the neutral rotation are

$$
\mathcal L_{\mathrm{gf}}^{(W,B)}
=-\frac{1}{2\xi_W}(\partial_{\imath} W_{a,\imath})^2
-\frac{1}{2\xi_B}(\partial_{\imath} B_{\imath})^2 .
$$

After the rotation to $(Z,A)$ they become the three terms displayed above, with parameters $\xi_W,\xi_Z,\xi_A$. The Goldstone masses are

$$
m_{G_{\pm}}^2=\xi_W M_W^2,\qquad m_{G_{0}}^2=\xi_Z M_Z^2,
$$

and the longitudinal poles of the massive vector propagators sit at the same values. The physical pole at $p^2=M_{W,Z}^2$ is independent of $\zeta$.

## The Five Propagator Types

With $p^{2}\equiv-\sum_i p_i p_i$ and projectors $P_{ij}=\delta_{ij}+p_ip_j/p^{2}$, $L_{ij}=-p_ip_j/p^{2}$, one formula covers the family:

$$
D_{ij}(p)=\frac{P_{ij}}{p^{2}-M^2}+\frac{\zeta L_{ij}}{p^{2}-\zeta M^2}.
$$

| Type | Propagator | Pole | Realisation |
|---|---|---|---|
| massive vector | $P/(p^{2}-M^2)+\zeta L/(p^{2}-\zeta M^2)$ | $M^2,\ \zeta M^2$ | $W_{+},W_{-},Z$ |
| photon | $P/p^{2}+\zeta_A L/p^{2}$ | $0$ | $A$ |
| Goldstone | $1/(p^{2}-\zeta M^2)$ | $\zeta M^2$ | $G_{\pm},G_{0}$ |
| ghost | $1/(p^{2}-\zeta M^2)$ | $\zeta M^2$ | four ghost pairs |
| physical scalar | $1/(p^{2}-m_h^2)$ | $m_h^2$ | $h$ |

The massive vector type is realised three times, the Goldstone three times, the ghost four times, and the scalar once. The physical count is $12$; the Goldstones and ghosts are unphysical.

## The Ghosts

The four ghost pairs come from the four gauge-fixing functionals:

$$
G_a=\partial\cdot W_a-\zeta M_W\xi_a\ (a=1,2),\qquad
G_{Z}=\partial\cdot Z-\zeta M_Z\xi_0,\qquad
G_{A}=\partial\cdot A .
$$

The charged ghost pair has multiplicity two, the neutral ghost one, the photon ghost one. Their masses follow the Goldstones:

$$
m_{c_{\pm}}^2=\zeta M_W^2,\qquad m_{c_{Z}}^2=\zeta M_Z^2,\qquad m_{c_{A}}^2=0.
$$

The photon ghost is massless because $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken. The BRST charge is nilpotent, $Q_{\mathrm{BRST}}^2=0$, and the physical Hilbert space is its cohomology; the Slavnov–Taylor identities ensure that physical amplitudes are independent of $\zeta$.

## The Three Limits

| Limit | Propagator | Goldstone/ghost | Use |
|---|---|---|---|
| $\zeta=1$ | diagonal in Lorentz indices | mass $M$ | Feynman–'t Hooft |
| $\zeta\to0$ | transverse only | massless | Landau, ultraviolet |
| $\zeta\to\infty$ | Proca form | decouple | unitary, tree-level spectrum |

The unitary limit is exact at tree level because $p_ip_j=-p^{2} L_{ij}$; the deviation at finite $\zeta$ is of order $1/\zeta$ and not a physical effect. The Goldstone equivalence theorem relates longitudinal $W,Z$ amplitudes to Goldstone amplitudes up to corrections of order $M/E$.

## What Is Absent

There is no spin-half propagator, no spinor mode expansion, no fermion ghost and no Yukawa ghost. There is no colour ghost, no colour gauge-fixing term and no colour BRST quartet. The only ghosts are the four electroweak pairs of the gauge-fixing of the four connections.

## From the Classical Action to the Quantum Generating Functional

Promotion of the classical bosonic electroweak model to a quantum field theory begins with the path integral

$$
Z[J]=\int \mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D H^\dagger\,
e^{iS_{\mathrm{BE}}[W,B,H]+i\int J\phi},
$$

where $S_{\mathrm{BE}}$ is the action of the symmetric density. The integral over the four connections is divergent because of the gauge redundancy: configurations related by a local $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ transformation are the same physical configuration and are counted infinitely many times. Gauge fixing selects one representative per orbit; the Faddeev–Popov determinant, represented by Grassmann ghost fields, compensates the Jacobian of the change of variables. The resulting gauge-fixed action is the sum of the classical action, the gauge-fixing term, the ghost term and the source terms.

The gauge-fixing is performed first in the symmetric basis with functions $G_{a}=\partial\cdot W_{a}$ and $G_{B}=\partial\cdot B$, or in the broken basis with separate conditions for $W_{\pm}$, $Z$ and $A$. In the $R_\xi$ family the gauge-fixing terms are quadratic in the connections and include a parameter $\xi$ (or $\zeta$) that interpolates between Feynman–'t Hooft, Landau and unitary gauges. In the broken basis the gauge-fixing terms for the massive vectors contain the Goldstone fields, so that the mixed propagator between the longitudinal vector and the Goldstone cancels and the quadratic action is diagonal. The gauge parameter is unphysical; physical amplitudes are independent of it by the Slavnov–Taylor identity.

The ghost fields are Grassmann-valued Lorentz scalars in the adjoint representation of the gauge group. For the four connections there are four ghost pairs: two charged ghosts $c_{\pm},\bar c_{\pm}$ from the $W_{\pm}$ gauge fixing, one neutral ghost $c_{Z},\bar c_{Z}$ from the $Z$ gauge fixing, and one photon ghost $c_{A},\bar c_{A}$ from the photon gauge fixing. The photon ghost is massless and decouples from the physical $S$-matrix because the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ is abelian; the massive ghosts have masses $\xi M_W^2$ and $\xi M_Z^2$. There are no spin-half ghosts, no Yukawa ghosts and no colour ghosts.

## Mode Expansion and the Five Propagator Types

After symmetry breaking the free fields are expanded in plane waves with the appropriate polarisation vectors. The massive vectors $W_{\pm}$ and $Z$ have three polarisations each, the photon has two transverse polarisations, and the Higgs has one real scalar mode. The Goldstone fields $G_{\pm},G_{0}$ are kept in a general $R_\xi$ gauge and have masses $\xi M_W^2$ and $\xi M_Z^2$; they are unphysical because they are the would-be Nambu–Goldstone modes of the broken gauge symmetry. The total number of physical polarisations is $3+3+3+2+1=12$, matching the symmetric-phase count.

The quadratic action in the broken basis gives five propagator types. Writing $p^{2}=-p^2=-p_0^2+\mathbf p^2$ for the positive momentum invariant and the projectors

$$
P_{ij}=\delta_{ij}+\frac{p_ip_j}{p^{2}},
\qquad
L_{ij}=-\frac{p_ip_j}{p^{2}},
$$

the propagator for a massive vector of mass $M$ is

$$
D_{ij}(p)=\frac{P_{ij}}{p^{2}-M^2}+\frac{\zeta L_{ij}}{p^{2}-\zeta M^2}
$$

in the spatial-components notation; the covariant form is

$$
D_{\imath\jmath}(p)=\frac{-i}{p^2-M^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{p_{\imath} p_{\jmath}}{p^2}\right)
+\frac{-i}{p^2-\zeta M^2+i\varepsilon}
\frac{p_{\imath} p_{\jmath}}{p^2}\left(1-\zeta\right)
$$

up to conventions. The first term has the physical pole at $p^2=M^2$; the second term has the gauge-dependent pole at $p^2=\zeta M^2$. At $\zeta=1$ the propagator is diagonal in Lorentz indices with denominator $p^2-M^2$; at $\zeta=0$ it is transverse; at $\zeta\to\infty$ it reduces to the Proca form $(-i)(\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/M^2)/(p^2-M^2)$.

The photon propagator is the $\zeta_A$ family

$$
D_{AA,\imath\jmath}(p)=\frac{-i}{p^2+i\varepsilon}
\left(\delta_{\imath\jmath}-(1-\zeta_A)\frac{p_{\imath} p_{\jmath}}{p^2}\right),
$$

with the physical pole at $p^2=0$ and the gauge-dependent longitudinal part. The Goldstone propagator is $i/(p^2-\zeta M^2+i\varepsilon)$ for the charged and neutral Goldstones; the ghost propagator is $i/(p^2-\zeta M^2+i\varepsilon)$ with the opposite sign for Grassmann loops; the Higgs propagator is $i/(p^2-m_h^2+i\varepsilon)$. These are the five types: massive vector, photon, Goldstone, ghost and physical scalar. The massive vector type is realised by $W_{+},W_{-},Z$; the Goldstone type by $G_{\pm},G_{0}$; the ghost type by the four ghost pairs; the photon type by $A$; the scalar type by $h$.

## Gauge Fixing, BRST and Independence of the Gauge Parameter

The gauge-fixed action is invariant under BRST transformations, which replace the gauge parameters by Grassmann ghost fields. The BRST charge $Q_{\mathrm{BRST}}$ is nilpotent, $Q_{\mathrm{BRST}}^2=0$, and acts on the gauge fields as a gauge transformation with parameter $\epsilon c$, on the ghost fields as the adjoint action plus the gauge-fixing term, and on the antighosts as the gauge-fixing function. The physical Hilbert space is the cohomology of $Q_{\mathrm{BRST}}$ at ghost number zero; the ghosts and the unphysical longitudinal and temporal polarisations are not in the cohomology. The Slavnov–Taylor identities are the Ward identities associated with the BRST symmetry; they imply that physical $S$-matrix elements are independent of the gauge parameters $\xi_W,\xi_Z,\xi_A$ and of the choice of gauge.

The four ghost pairs are associated with the four gauge-fixing conditions. In the symmetric basis the ghost fields are in the adjoint of $\mathrm{SU}(2)_L$ for the three $W_{a}$ and a singlet for $B$; after the neutral rotation they mix in the same way as the gauge fields, giving the charged, neutral and photon ghost pairs. The ghost–ghost–gauge vertices and the ghost–Goldstone vertices are part of the gauge-fixing sector and are required for the cancellation of gauge-dependent terms in loops. The photon ghost has no interaction with the photon because $\mathrm{U}(1)_{\mathrm{em}}$ is abelian; it is a free massless Grassmann field and decouples from physical amplitudes. The massive ghosts have interactions with the massive vectors and with the Goldstones; their masses are $\xi M_W^2$ and $\xi M_Z^2$ in the $R_\xi$ gauge.

The gauge-fixing terms for the massive vectors contain the Goldstone fields. In the broken basis a convenient choice is

$$
\mathcal L_{\mathrm{gf}}
=-\frac{1}{2\xi_W}\left|\partial_{\imath} W_{\pm,\imath}-\xi_W M_W G_{\pm}\right|^2
-\frac{1}{2\xi_Z}\left(\partial_{\imath} Z_{\imath}-\xi_Z M_Z G_{0}\right)^2
-\frac{1}{2\xi_A}(\partial_{\imath} A_{\imath})^2.
$$

The cross terms between $\partial\cdot W$ and $G$ cancel the mixed kinetic term between the longitudinal vector and the Goldstone in the quadratic action. The Goldstone masses become $\xi_W M_W^2$ and $\xi_Z M_Z^2$, and the vector propagators have the second pole at the same values. In the unitary gauge $\xi\to\infty$ the Goldstones and ghosts decouple and the vector propagator becomes the Proca form; in the Feynman–'t Hooft gauge $\xi=1$ the propagators are diagonal and the Goldstone masses equal the vector masses.

## What Is Absent and What the Promotion Does Not Add

There is no spin-half propagator, no spinor mode expansion, no fermion ghost and no Yukawa ghost. There is no colour ghost, no colour gauge-fixing term and no colour BRST quartet. The only ghosts are the four electroweak pairs from the gauge fixing of the four connections; the only gauge parameters are the electroweak $\xi_W,\xi_Z,\xi_A$ (often collected into one parameter $\zeta$ in the symmetric $R_\xi$ family). The promotion does not add new physical particles: the spectrum is still $W_{\pm},Z,A,h$, with twelve physical polarisations. The ghosts and Goldstones are unphysical and cancel in the cohomology.

The promotion also does not add a theta term, a fermion mass or a colour interaction. The gauge-fixing and ghost sector is a technical necessity of the path integral, not a new sector of the classical model. In the parent Standard Model the promotion includes the same electroweak gauge-fixing and ghosts plus the QCD gauge-fixing and ghosts, the spin-half mode expansions and the Yukawa ghost vertices; here only the electroweak bosonic part is retained.

## Checks on the Promotion

First, the mode expansion has four connections and one doublet, with twelve physical polarisations and no spin-half modes. Second, there are five propagator types: massive vector, photon, Goldstone, ghost and physical scalar. Third, there are four ghost pairs: two charged, one neutral and one photon; the photon ghost is massless and decouples. Fourth, the Goldstone and massive ghost masses are $\xi M_W^2$ and $\xi M_Z^2$; the physical pole at $p^2=M^2$ is independent of $\xi$. Fifth, the BRST charge is nilpotent and the physical cohomology contains the twelve physical states. Sixth, the three limits $\xi=1$, $\xi=0$ and $\xi\to\infty$ reproduce the Feynman–'t Hooft, Landau and unitary forms. Seventh, there is no colour ghost, no spin-half propagator and no Yukawa ghost. These checks verify that the promoted theory is the standard gauge-fixed electroweak bosonic sector, with the spin-half and colour sectors absent.

## Standing

The parent promotion is [The Promotion of the Electroweak System: Mode Expansions, Gauge Fixing and the Ghosts](the-promotion-of-the-electroweak-system-mode-expansions-gauge-fixing-and-the-ghosts.html). The apparatus inventory is [The Quantum Apparatus of the Electroweak Particular Cases: Five Propagators, Four Ghost Pairs and One Parameter](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html). The fixed action is [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html).

## Checks

1. Four gauge connections and one doublet expanded; no spin-half fields.
2. Five propagator types: massive vector, photon, Goldstone, ghost, physical scalar.
3. Four ghost pairs: two charged, one neutral, one photon; photon ghost massless.
4. Goldstone and ghost masses $\zeta M_{W,Z}^2$; physical residue independent of $\zeta$.
5. Physical count $12$.
6. Three limits: Feynman–'t Hooft, Landau, unitary.
7. No colour ghost or colour mode.

## Summary

The promotion of the bosonic electroweak model has five propagator types — massive vector, photon, Goldstone, ghost and physical scalar — four ghost pairs and one gauge parameter $\zeta$. The ghosts and Goldstones have $\zeta$-dependent masses and cancel from physical amplitudes by BRST and Slavnov–Taylor.

The physical spectrum is $12$ degrees of freedom, the same as in the classical broken phase. There is no spin-half propagator, no Yukawa ghost and no colour ghost.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\zeta$ | $R_\xi$ gauge parameter |
| $G_{\pm},G_{0}$ | Goldstone fields |
| $c_{\pm},c_{Z},c_{A}$ | Ghost fields |
| $p^{2}$ | Positive momentum invariant |
| $P,L$ | Transverse and longitudinal projectors |

## Further Reading

- [The Promotion of the Electroweak System](the-promotion-of-the-electroweak-system-mode-expansions-gauge-fixing-and-the-ghosts.html). The parent promotion.
- [The Quantum Apparatus of the Electroweak Particular Cases](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html). The apparatus count.
- [The Chain of the Bosonic Electroweak Model](the-chain-of-the-bosonic-electroweak-model-the-generating-functional-the-propagators-and-the-tree-level-amplitudes.html). The generating functional.
- [The Bosonic Electroweak Feynman Rules](the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.html). The vertices.
