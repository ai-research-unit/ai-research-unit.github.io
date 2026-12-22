# __The Quantum Apparatus of the Bosonic Electroweak Model: Five Propagators, Four Ghost Pairs and One Parameter__


----> <a href="../articles_physics_simplified/the-quantum-apparatus-of-the-bosonic-electroweak-model-five-propagators-four-ghost-pairs-and-one-parameter_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The quantum apparatus of the bosonic electroweak model is a finite inventory: five propagator types, four ghost pairs and one gauge parameter. The inventory contains no spin-half line and no colour line. Its physical count is $12$, matching the classical broken-phase degrees of freedom.

**The answer.**

$$
\boxed{\;
\text{5 propagator types};\quad
\text{4 ghost pairs};\quad
\text{1 gauge parameter }\zeta;\quad
\text{12 physical states}.\;}
$$

The five types are massive vector, photon, Goldstone, ghost and physical scalar. The four ghost pairs are two charged, one neutral and one photonic. The parameter is the common $R_\xi$ parameter $\zeta$.

## The Five Propagator Types

For a field with mass $M$ and the projectors $P_{ij}=\delta_{ij}+p_ip_j/p^{2}$, $L_{ij}=-p_ip_j/p^{2}$ ($p^{2}=-p_ip_i$),

$$
D_{ij}(p)=\frac{P_{ij}}{p^{2}-M^2}+\frac{\zeta L_{ij}}{p^{2}-\zeta M^2}.
$$

| Type | Realisation | Multiplicity | Pole |
|---|---|---:|---|
| massive vector | $W_{+},W_{-},Z$ | $3$ | $M^2,\zeta M^2$ |
| photon | $A$ | $1$ | $0$ |
| Goldstone | $G_{\pm},G_{0}$ | $3$ | $\zeta M^2$ |
| ghost | charged pair, neutral, photon | $4$ pairs | $\zeta M^2$ or $0$ |
| physical scalar | $h$ | $1$ | $m_h^2$ |

The photon is the $M=0$ case of the massive-vector formula, with the $\zeta$-pole absent because there is no mass to create it. The physical residue at $p^{2}=M^2$ is $P_{ij}$ and carries no $\zeta$. The scalar pole at $p^{2}=m_h^2$ is physical.

## The Four Ghost Pairs

The gauge-fixing functionals are

$$
G_a=\partial\cdot W_a-\zeta M_W\xi_a\ (a=1,2),\qquad
G_{Z}=\partial\cdot Z-\zeta M_Z\xi_0,\qquad
G_{A}=\partial\cdot A.
$$

Each functional has its own ghost pair: $c_{\pm}$ (multiplicity two), $c_{Z}$ (one) and $c_{A}$ (one). The ghost masses are

$$
m_{c_{\pm}}^2=\zeta M_W^2,\qquad
m_{c_{Z}}^2=\zeta M_Z^2,\qquad
m_{c_{A}}^2=0.
$$

The photon ghost is massless because the residual $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken. A closed ghost loop carries the measure's minus sign, not a different propagator.

## The One Parameter

The parameter $\zeta$ appears in three places: the Goldstone mass, the ghost mass and the longitudinal pole of the massive-vector propagator. None appears in an $S$-matrix element; BRST and the Slavnov–Taylor identities cancel the $\zeta$-dependence. Three standard limits are used:

- $\zeta=1$: Feynman–'t Hooft gauge, ghost and Goldstone masses equal to the vector masses;
- $\zeta\to0$: Landau gauge, Goldstones and ghosts massless, transverse vector propagator;
- $\zeta\to\infty$: unitary gauge, ghosts and Goldstones decouple, Proca propagator.

The unitary propagator is the $\zeta\to\infty$ limit because $p_ip_j=-p^{2} L_{ij}$. The Goldstone equivalence theorem relates the longitudinal vector polarisation to the Goldstone amplitude up to $M/E$ corrections.

## The Physical Count

The physical states are the three massive vectors with three polarisations each, the photon with two and the Higgs with one:

$$
3\times3+1\times2+1=12.
$$

The same count was obtained in the classical broken phase from four massless vectors (eight polarisations) plus four scalar components: $8+4=12$. The Goldstones and ghosts are unphysical; they are the price of a local gauge-fixed propagator and appear only inside loops. No spin-half state is counted because none exists.

## What Is Absent from the Apparatus

There is no spin-half propagator, no spinor wave-function expansion, no Yukawa ghost and no fermion mixing counterterm. There is no colour ghost, no colour gauge-fixing functional and no colour BRST quartet. There is no $\theta$-angle sector in the bosonic gauge theory; the only topological structure is the sphaleron winding of [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html).

## Counting the Apparatus from the Field Content

The quantum apparatus is determined by the field content and the gauge redundancy. The bosonic electroweak model has four real connections $W_{1},W_{2},W_{3},B$ and one complex scalar doublet $H$. After symmetry breaking the four connections split into the photon $A$, the neutral massive vector $Z$ and the charged pair $W_{\pm}$; the doublet splits into the physical Higgs $h$ and the three Goldstone modes $G_{\pm},G_{0}$. The gauge redundancy of the four connections requires one gauge-fixing condition and one ghost pair for each of the four components in the unbroken basis, or equivalently one for each of $W_{+}$, $W_{-}$, $Z$ and $A$ in the broken basis.

The five propagator types are not five independent fields in addition to the classical content; they are the five Lorentz/statistical structures that appear in the quadratic gauge-fixed action. The massive vector type is shared by $W_{+}$, $W_{-}$ and $Z$, so it has multiplicity three. The photon type is the massless vector type and has multiplicity one. The Goldstone type is the scalar propagator with mass $\xi M_{W,Z}^2$ and has multiplicity three. The ghost type is the Grassmann scalar propagator with the same $\xi$-dependent masses and has multiplicity four pairs. The physical scalar type is the Higgs propagator with mass $m_h$ and multiplicity one. Counting realisations rather than types gives $3+1+3+4+1=12$ field entries, of which the physical entries are the three massive vectors, the photon and the Higgs, with $3\times3+2+1=12$ polarisations.

The ghost count is one pair for each gauge-fixing functional. In the broken basis the functionals are

$$
G_{\pm}=\partial\cdot W_{\pm}-\xi_W M_W G_{\pm},\qquad
G_{Z}=\partial\cdot Z-\xi_Z M_Z G_{0},\qquad
G_{A}=\partial\cdot A.
$$

The charged pair has multiplicity two (the complex conjugate pair $c_{+},c_{-}$ and their antighosts), the neutral one multiplicity one, and the photon one multiplicity one; total four ghost pairs. The photon ghost is massless because the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ is abelian and its gauge-fixing functional is $G_{A}=\partial\cdot A$ with no mass term. The massive ghosts have masses $\xi_W M_W^2$ and $\xi_Z M_Z^2$, the same as the corresponding Goldstones.

## The Propagators and the Gauge Parameter

The quadratic gauge-fixed action for a massive vector of mass $M$ can be written in momentum space with the inverse propagator

$$
D^{-1}_{\imath\jmath}(p)
=-(p^2-M^2)\delta_{\imath\jmath}
+p_{\imath} p_{\jmath}\left(1-\frac{1}{\xi}\right)
$$

in a convention where the free action is $-\tfrac14F^2+\tfrac12M^2V^2$. Inverting gives

$$
D_{\imath\jmath}(p)
=\frac{-i}{p^2-M^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{p_{\imath} p_{\jmath}}{p^2}\right)
+\frac{-i}{p^2-\xi M^2+i\varepsilon}
\frac{p_{\imath} p_{\jmath}}{p^2}\left(1-\xi\right).
$$

The first term is transverse and has the physical pole at $p^2=M^2$; the second term is longitudinal and has the gauge-dependent pole at $p^2=\xi M^2$. The Residue of the physical pole is independent of $\xi$; the longitudinal pole is cancelled by the Goldstone and ghost propagators in loops and is absent from physical amplitudes. In the spatial-transverse/longitudinal projector notation with $p^{2}=-p^2$ and $P_{ij}=\delta_{ij}+p_ip_j/p^{2}$, $L_{ij}=-p_ip_j/p^{2}$, the same formula reads

$$
D_{ij}(p)=\frac{P_{ij}}{p^{2}-M^2}+\frac{\xi L_{ij}}{p^{2}-\xi M^2}.
$$

The Goldstone propagator is $i/(p^2-\xi M^2+i\varepsilon)$ for each of the three Goldstones; the ghost propagator is $i/(p^2-\xi M^2+i\varepsilon)$ with the Grassmann minus sign at loops; the photon propagator is the $M=0$ limit of the vector formula,

$$
D_{AA,\imath\jmath}(p)=\frac{-i}{p^2+i\varepsilon}
\left(\delta_{\imath\jmath}-(1-\xi_A)\frac{p_{\imath} p_{\jmath}}{p^2}\right),
$$

and the Higgs propagator is $i/(p^2-m_h^2+i\varepsilon)$. The gauge parameters $\xi_W,\xi_Z,\xi_A$ can be chosen equal in the symmetric basis ($\xi$), which is why the inventory often speaks of one $R_\xi$ parameter $\xi$ or $\zeta$. They are not physical parameters of the theory; they parameterise a family of gauge-fixed actions.

The three standard limits are:

- $\xi=1$: Feynman–'t Hooft gauge. The vector propagator is diagonal $\delta_{\imath\jmath}$ with pole $M^2$; the Goldstone and ghost masses equal the vector masses; the mixed longitudinal–Goldstone terms vanish.
- $\xi\to0$: Landau gauge. The vector propagator is transverse; the Goldstones and ghosts are massless; the gauge-fixing is strict.
- $\xi\to\infty$: unitary gauge. The Goldstones and ghosts decouple; the vector propagator becomes the Proca form
$$
D_{\imath\jmath}(p)=\frac{-i}{p^2-M^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{p_{\imath} p_{\jmath}}{M^2}\right)
$$
with three physical polarisations.

The physical spectrum is $\xi$-independent because of the BRST symmetry. The physical Hilbert space is the ghost-number-zero cohomology of the nilpotent BRST charge $Q_{\mathrm{BRST}}$; the ghosts, antighosts and unphysical longitudinal components are BRST-exact and do not appear in the cohomology. The Slavnov–Taylor identities imply that the $S$-matrix is independent of $\xi$; the Goldstone equivalence theorem relates amplitudes with external longitudinal vectors to amplitudes with external Goldstones up to corrections of order $M/E$.

## What the Inventory Does Not Contain

There is no spin-half propagator, no spinor mode expansion, no fermion ghost and no Yukawa ghost. There is no colour ghost, no colour gauge-fixing functional and no colour BRST quartet. There is no theta-angle sector; in the bosonic gauge theory the topological structure is the sphaleron winding of the broken phase, not a local theta term. The only ghosts are the four electroweak pairs of the gauge fixing, and the only gauge parameter is the electroweak $\xi$ family. The inventory is finite and closed under the classical field content and the gauge symmetry; no further propagator type or ghost pair is required.

The physical count $3\times3+2+1=12$ agrees with the classical count $4\times2+4=12$ in the symmetric phase. The agreement is a consistency check on the field content and the Higgs mechanism: three Goldstones were eaten, giving three additional polarisations to the three massive vectors, while the photon remains massless with two and the Higgs remains physical with one. The ghosts do not add physical states; they are the Jacobian of the gauge fixing and appear only as internal lines in loops.

## Checks on the Apparatus

First, the five types are massive vector, photon, Goldstone, ghost and physical scalar. Second, their realisations are $W_{\pm},Z$; $A$; $G_{\pm},G_{0}$; four ghost pairs; and $h$. Third, there are four ghost pairs: two charged, one neutral and one photonic. Fourth, the Goldstone and massive ghost masses are $\xi M_W^2$ and $\xi M_Z^2$; the photon ghost is massless. Fifth, the physical residue at $p^2=M^2$ is independent of $\xi$; the physical count is $12$. Sixth, the limits $\xi=1$, $\xi=0$ and $\xi\to\infty$ reproduce the Feynman–'t Hooft, Landau and unitary gauges. Seventh, there is no spin-half, colour or theta entry in the apparatus. These checks verify that the apparatus is the minimal gauge-fixed description of the bosonic electroweak model and that its physical content is exactly the twelve broken-phase states.

## Standing

The derivation is the parent [The Quantum Apparatus of the Electroweak Particular Cases](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html). The gauge fixing is [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html). The action is [The Promotion of the Bosonic Electroweak System](the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators.html).

## Checks

1. Five propagator types and their realisations.
2. Four ghost pairs: two charged, one neutral, one photonic.
3. Ghost and Goldstone masses $\zeta M_W^2$, $\zeta M_Z^2$; photon ghost massless.
4. Physical count $3\times3+2+1=12$.
5. One parameter $\zeta$, unphysical.
6. No spin-half, colour or theta sector in the apparatus.

## Summary

The quantum apparatus of the bosonic electroweak model is five propagator types (massive vector, photon, Goldstone, ghost, physical scalar), four ghost pairs and one $R_\xi$ parameter. The physical spectrum has $12$ states and is independent of $\zeta$.

The apparatus contains no spin-half propagator, no Yukawa ghost, no colour ghost and no theta sector. The only topological object is the bosonic sphaleron.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $p^{2}$ | Positive momentum invariant |
| $P,L$ | Transverse and longitudinal projectors |
| $\zeta$ | $R_\xi$ gauge parameter |
| $G_{\pm},G_{0}$ | Goldstones |
| $c_{\pm},c_{Z},c_{A}$ | Ghosts |

## Further Reading

- [The Quantum Apparatus of the Electroweak Particular Cases](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html). The parent count.
- [The Promotion of the Bosonic Electroweak System](the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators.html). The derivation of the fixed action.
- [The Chain of the Bosonic Electroweak Model](the-chain-of-the-bosonic-electroweak-model-the-generating-functional-the-propagators-and-the-tree-level-amplitudes.html). The generating functional built from this apparatus.
