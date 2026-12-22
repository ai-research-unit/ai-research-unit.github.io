# __The Chain of the Bosonic Electroweak Model: The Generating Functional, the Propagators and the Tree-Level Amplitudes__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-chain-of-the-bosonic-electroweak-model-the-generating-functional-the-propagators-and-the-tree-level-amplitudes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The quantum bosonic electroweak model is defined by a path integral over four gauge connections and one scalar doublet, with gauge fixing and ghosts. The generating functional yields the five propagator types, the connected and amputated Green's functions, and the tree-level amplitudes for bosonic external states. There is no spin-half source and no colour source in the measure.

**The answer.**

$$
\boxed{\;
Z[J]
=\int\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D c\,\mathcal D\bar c\,
e^{\,i\int d^4x\,(\mathcal L_{\mathrm{BE}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+J\cdot\phi)},\qquad
W=-i\ln Z,\qquad
\Gamma=\text{Legendre transform of }W\;}
$$

The external sources are the vector sources $J_{\imath,a},J_{B,\imath}$, the scalar source $J_H$ and the ghost sources; the physical $S$-matrix is read from $\Gamma$ after amputation and LSZ reduction.

## The Path Integral

The measure contains the four connections $W_{1},W_{2},W_{3},B$, the complex doublet $H$ and the ghost fields $c_{a},\bar c_{a}$ of the gauge fixing. It does not contain spin-half fields and does not contain colour indices. The action is the density of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html) plus the gauge-fixing and ghost terms of [The Promotion of the Bosonic Electroweak System](the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators.html).

The generating functional of connected Green's functions is $W=-i\ln Z$; the effective action is the Legendre transform

$$
\Gamma[\phi]=\sup_J\left(W[J]-\int J\phi\right).
$$

At tree level $\Gamma$ is the classical action; at one loop it receives the determinant of the quadratic fluctuation operator, giving the beta functions of [The One-Loop Coefficient](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html). The Slavnov–Taylor identities of the BRST symmetry relate the Green's functions and ensure $\zeta$-independence of physical amplitudes.

## The Propagators

In the broken basis the five propagator types are

| Field | Propagator (Feynman gauge, $\zeta=1$) | Mass |
|---|---|---:|
| $W_{\pm,\imath}$ | $-i \delta_{\imath\jmath}/(q^2-M_W^2+i\epsilon)$ | $M_W$ |
| $Z_{\imath}$ | $-i \delta_{\imath\jmath}/(q^2-M_Z^2+i\epsilon)$ | $M_Z$ |
| $A_{\imath}$ | $-i \delta_{\imath\jmath}/(q^2+i\epsilon)$ | $0$ |
| $h$ | $i/(q^2-m_h^2+i\epsilon)$ | $m_h$ |
| ghost | $i/(q^2-\zeta M_{W,Z}^2+i\epsilon)$ | $\sqrt\zeta M_{W,Z}$ |
| Goldstone | $i/(q^2-\zeta M_{W,Z}^2+i\epsilon)$ | $\sqrt\zeta M_{W,Z}$ |

(The last two lines are two of the five types; the photon and massive vector are the first three; the scalar is the fourth; the ghost is the fifth. The Goldstone is the scalar longitudinal partner.) In unitary gauge the massive-vector numerators become $-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M^2)$.

No spin-half propagator appears and no colour factor multiplies any line.

## Amplitudes from Amputated Green's Functions

The $S$-matrix element for bosonic external states is obtained from the connected Green's function by amputation and LSZ reduction:

$$
\mathcal M(\{p_i\})=\text{amputated }\langle T\cdots\rangle_{p_1\cdots p_n} .
$$

The tree-level amplitudes are built from the propagators above and the vertices of [The Bosonic Electroweak Feynman Rules](the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.html). The principal tree-level processes are:

1. **$h\to W_{+}W_{-}$ and $h\to ZZ$:** the Higgs–vector couplings $2M_W^2/v$ and $2M_Z^2/v$ give the decay amplitudes; the massless photon channel is absent.
2. **$h\to hh$:** the Higgs cubic coupling gives a single vertex amplitude; the quartic coupling appears in $hh\to hh$.
3. **$W_{+}W_{-}\to W_{+}W_{-}$ and $ZZ\to ZZ$:** the contact quartic, photon/$Z$ exchange and Higgs exchange diagrams combine; their high-energy cancellations are the unitarity statement of [The Applications](the-applications-of-the-bosonic-electroweak-model-diboson-scattering-triple-gauge-couplings-and-the-electroweak-phase-transition.html).
4. **$W_{+}W_{-}\to Z\gamma$, $W_{\pm}\gamma\to W_{\pm}\gamma$:** the triple and quartic gauge vertices determine the amplitudes.
5. **$h\to \gamma\gamma$:** absent at tree level; it arises only at one loop through a virtual $W$ loop.

The amplitudes are independent of the gauge parameter $\zeta$. At one loop the ghost and Goldstone internal lines ensure the cancellation; the counterterms renormalise $g$, $g_{\mathrm Y}$, $v$ and $m_h$ (or $e$, $\theta_W$, $v$ and $m_h$).

## What the Chain Does Not Contain

There is no spin-half line in the path integral, no fermion propagator, no Yukawa vertex, no mixing matrix and no colour trace. There is no $W$ or $Z$ decay to a spin-half pair, no Higgs to spin-half decay, and no fermion-scattering amplitude. The only external states are $W_{\pm}$, $Z$, $\gamma$ and $h$.

## The Path Integral and Its Sources

The generating functional is

$$
Z[J]=\int\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D H^\dagger\,
\mathcal D c\,\mathcal D\bar c\,
\exp\left\{iS_{\mathrm{BE}}[W,B,H]+iS_{\mathrm{gf+gh}}[W,B,H,c,\bar c]
+i\int d^4x\,J\cdot\phi\right\}.
$$

The measure contains the four connections, the complex doublet and the four ghost pairs. It does not contain spin-half fields or colour indices. The sources are the vector sources $J_{\imath,a},J_{B,\imath}$, the scalar source $J_H$ and its conjugate, and the ghost sources. The gauge-fixing and ghost action is the one of the promoted model; the classical action is the bosonic electroweak density of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

The generating functional of connected Green's functions is

$$
W[J]=-i\ln Z[J],
$$

and the effective action is the Legendre transform

$$
\Gamma[\phi_{\mathrm{cl}}]=W[J]-\int d^4x\,J\cdot\phi_{\mathrm{cl}},
\qquad
\phi_{\mathrm{cl}}=\frac{\delta W}{\delta J}.
$$

At tree level, $\Gamma$ equals the classical action; at one loop it receives the determinant of the quadratic fluctuation operator,

$$
\Gamma_{\mathrm{1-loop}}=\frac{i}{2}\operatorname{Tr}\ln\left(\frac{\delta^2S}{\delta\phi^2}\right)
-i\operatorname{Tr}\ln\left(\frac{\delta^2S_{\mathrm{gh}}}{\delta c\,\delta\bar c}\right),
$$

with the fermionic ghost loop carrying the minus sign. The divergences of this determinant are the counterterms of [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The Slavnov–Taylor identities follow from the BRST invariance of the gauge-fixed action and imply that physical $S$-matrix elements are independent of the gauge parameters.

## The Free Spectrum and the Propagators

In the broken basis the free fields are the massive vectors $W_{\pm}$ and $Z$, the massless photon $A$, and the Higgs $h$, together with the Goldstone and ghost fields of the gauge fixing. Their propagators in Feynman gauge ($\xi=1$) are

| Field | Propagator | Mass |
|---|---|---:|
| $W_{\pm,\imath}$ | $-i \delta_{\imath\jmath}/(p^2-M_W^2+i\epsilon)$ | $M_W=\hat g\,v/2$ |
| $Z_{\imath}$ | $-i \delta_{\imath\jmath}/(p^2-M_Z^2+i\epsilon)$ | $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ |
| $A_{\imath}$ | $-i \delta_{\imath\jmath}/(p^2+i\epsilon)$ | $0$ |
| $h$ | $i/(p^2-m_h^2+i\epsilon)$ | $m_h$ |
| $G_{\pm},G_{0}$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ |
| $c_{\pm},c_{Z},c_{A}$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ or $0$ |

The table lists six field entries representing five propagator types: $W_{\pm}$ and $Z$ share the massive-vector type, the Goldstone and ghost share the scalar denominator structure with different statistics, and the photon and Higgs are the remaining two types. In unitary gauge the massive-vector numerator becomes $-i(\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/M^2)$, the Goldstones and ghosts decouple, and the physical spectrum is transparent. No spin-half propagator appears and no colour factor multiplies any line.

The tree-level vertices are those of [The Bosonic Electroweak Feynman Rules](the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.html): two triple gauge vertices, four quartic gauge vertices, the $hW_{+}W_{-}$, $hZZ$, $h^2W_{+}W_{-}$, $h^2ZZ$, $h^3$ and $h^4$ vertices, and the gauge-fixing Goldstone and ghost vertices. The tree-level amplitudes are obtained by drawing all tree diagrams with these vertices and the propagators above, amputating external legs, and applying LSZ reduction.

## Tree-Level Amplitudes

The LSZ reduction formula for bosonic external states is

$$
\mathcal M(p_1,\ldots,p_n)
=\left[\prod_i Z_i^{-1/2}\right]
\langle T\cdots\rangle_{\mathrm{amputated};\,p_1,\ldots,p_n},
$$

where $Z_i$ is the wave-function renormalisation of the external field. At tree level $Z_i=1$ and the amplitude is the sum of tree Feynman diagrams with external propagators removed. The principal tree-level processes are:

1. **$h\to W_{+}W_{-}$ and $h\to ZZ$.** The $hVV$ vertex is $i\,2M_W^2/v\,\delta_{\imath\jmath}$ for $W_{+}W_{-}$ and $i\,2M_Z^2/v\,\delta_{\imath\jmath}$ for $ZZ$. The decay amplitude is the contraction with the polarisation vectors; the rate is proportional to $m_h^3/v^2$ times a phase-space factor $(1-4M_V^2/m_h^2+\cdots)$. The $h\to\gamma\gamma$ decay is absent at tree level because the photon has no $hVV$ coupling.
2. **$h\to hh$.** The $hhh$ vertex is $-i\,3m_h^2/v$; the amplitude is that vertex, and the decay rate is proportional to $m_h^3/v^2$ up to the phase-space factor. The $hhhh$ vertex $-i\,3m_h^2/v^2$ enters $hh\to hh$.
3. **Vector-boson scattering.** $W_{+}W_{-}\to W_{+}W_{-}$ receives the contact quartic vertex, photon and $Z$ exchange, and Higgs exchange. The high-energy cancellations among these diagrams are the unitarity mechanism; without the Higgs exchange the amplitude would grow as $E^2/v^2$ and violate unitarity around $\sqrt{s}\sim4\pi v$. The same structure holds for $ZZ\to ZZ$, $WZ\to WZ$ and the mixed channels.
4. **Vector–photon processes.** $W_{\pm}\gamma\to W_{\pm}\gamma$ and $W_{+}W_{-}\to Z\gamma$ are built from the triple gauge vertices and the quartic vertices $W_{+}W_{-}AA$ and $W_{+}W_{-}AZ$. There is no neutral triple gauge vertex at tree level.
5. **Higgs–photon amplitudes.** $h\to\gamma\gamma$ and $h\gamma\to h\gamma$ vanish at tree level; they arise at one loop through a charged $W$ loop. The loop amplitude is finite and fixed by $g$ and $M_W$; there is no top-quark or charged-fermion loop in this category.

All these amplitudes are independent of the gauge parameter $\xi$ after the ghost and Goldstone contributions are included in loops; at tree level in the unitary gauge the Goldstones and ghosts are absent and the amplitudes are manifestly physical. The external states are $W_{\pm},Z,\gamma,h$; there are no spin-half external states and no colour factors.

## What the Chain Does Not Contain

There is no spin-half line in the path integral, no fermion propagator, no Yukawa vertex, no mixing matrix and no colour trace. There is no $W$ or $Z$ decay to a spin-half pair, no Higgs decay to a spin-half pair, no $t\bar t$ or other fermion-pair production, and no fermion-scattering amplitude. There is no QCD correction to any amplitude, no gluon exchange and no colour-flow factor. The only external states are the four vectors and the one Higgs; the only loops are gauge, Goldstone, ghost and Higgs loops.

The renormalisation of the amplitudes involves the four physical parameters $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$). The counterterms of [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html) cancel the ultraviolet divergences of the one-loop diagrams; the remaining finite parts are the loop corrections to the bosonic amplitudes. There is no fermion-loop contribution to the gauge-boson self-energies, no top-loop correction to the Higgs couplings and no colour correction to any external leg.

## Checks on the Chain

First, the path integral is over four connections, one doublet and four ghost pairs; no spin-half or colour field appears. Second, the five propagator types are present with the correct masses; the photon is massless and the ghost and Goldstone masses are $\xi M^2$. Third, the connected functional $W=-i\ln Z$ and the effective action $\Gamma$ are the standard Legendre pair. Fourth, the tree amplitudes include $h\to W_{+}W_{-}$, $h\to ZZ$, $h\to hh$, vector scattering and vector–photon processes; there is no tree-level $h\gamma\gamma$ or neutral triple gauge coupling. Fifth, no spin-half or colour amplitude exists. Sixth, the Slavnov–Taylor identities and BRST cohomology ensure $\xi$-independence of physical amplitudes. These checks confirm that the chain from the path integral to the tree amplitudes is closed and consistent with the four-parameter bosonic electroweak model.

## Standing

The parent chain is [The Chain of the Electroweak Model](the-chain-of-the-electroweak-model-the-propagators-the-generating-functional-and-the-amplitudes.html). The apparatus is [The Quantum Apparatus of the Bosonic Electroweak Model](the-quantum-apparatus-of-the-bosonic-electroweak-model-five-propagators-four-ghost-pairs-and-one-parameter.html). The next article is [The Bosonic Electroweak Feynman Rules](the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.html).

## Checks

1. Path integral over four connections, one doublet and ghosts; no spin-half or colour fields.
2. Five propagator types; photon massless, $W$ and $Z$ massive, ghost and Goldstone $\zeta$-dependent.
3. Connected $W=-i\ln Z$ and effective action $\Gamma$ as Legendre transform.
4. Tree amplitudes: $h\to W_{+}W_{-},ZZ$, $h\to hh$, vector scattering, vector+photon amplitudes; no tree-level $h\gamma\gamma$.
5. No spin-half or colour amplitude.
6. Slavnov–Taylor identities ensure $\zeta$-independence.

## Summary

The bosonic electroweak path integral is over four gauge connections, one scalar doublet and ghosts. It yields five propagator types and connected Green's functions; after amputation and LSZ reduction these give the bosonic tree amplitudes.

The principal amplitudes are the Higgs decays to $W_{+}W_{-}$ and $ZZ$, the Higgs self-interactions, and vector/vector and vector/photon scattering built from the gauge self-vertices. There is no spin-half or colour amplitude, and no tree-level $h\gamma\gamma$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Z[J]$ | Generating functional |
| $W$ | Connected generating functional |
| $\Gamma$ | Effective action |
| $\zeta$ | Gauge parameter |
| $\mathcal M$ | Invariant amplitude |

## Further Reading

- [The Chain of the Electroweak Model](the-chain-of-the-electroweak-model-the-propagators-the-generating-functional-and-the-amplitudes.html). The parent chain.
- [The Bosonic Electroweak Feynman Rules](the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.html). The vertices used.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The action.
