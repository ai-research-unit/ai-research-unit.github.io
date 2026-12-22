# __The Bosonic Electroweak Feynman Rules: Five Propagators, the Gauge Vertices and the Tree Amplitudes__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The Feynman rules of the bosonic electroweak model are the five propagators of the quantised action plus the vertices obtained from the curvatures, the scalar kinetic term and the scalar potential. Every vertex is fixed by $g$, $g_{\mathrm Y}$, $v$ and $m_h$; there are no Yukawa vertices and no colour vertices.

**The answer.** The rules come from

$$
\mathcal L_{\mathrm{BE}}=-\frac14(F_{a,\imath\jmath})^2-\frac14B_{\imath\jmath}^2+(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
$$

in the broken basis, with $W_{\pm},Z,A,h$ and the $R_\xi$ ghost/Goldstone fields.

## The Five Propagators

| Particle | Propagator in Feynman gauge | Mass |
|---|---|---:|
| $W_{\pm}$ | $-i \delta_{\imath\jmath}/(p^2-M_W^2+i\epsilon)$ | $M_W=\hat g\,v/2$ |
| $Z$ | $-i \delta_{\imath\jmath}/(p^2-M_Z^2+i\epsilon)$ | $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ |
| $\gamma$ | $-i \delta_{\imath\jmath}/(p^2+i\epsilon)$ | $0$ |
| $h$ | $i/(p^2-m_h^2+i\epsilon)$ | $m_h$ |
| ghost / Goldstone | $i/(p^2-\zeta M_{W,Z}^2+i\epsilon)$ | $\sqrt\zeta M_{W,Z}$ |

In unitary gauge the $W$ and $Z$ numerators become $-i(\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/M^2)$. The photon has only two physical polarisations, each massive vector three, the Higgs one: $12$ physical states. No spin-half propagator is present.

## The Gauge Vertices

The curvatures produce the six gauge self-vertices:

$$
\begin{aligned}
\gamma_{\imath} W_{+,\jmath} W_{-,\rho} &: \quad i e \bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+\text{cyclic}\bigr],\\
Z_{\imath} W_{+,\jmath} W_{-,\rho} &: \quad i \hat g\cos\theta_W \bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+\text{cyclic}\bigr],\\
W_{+,\imath} W_{-,\jmath} W_{+,\rho} W_{-,\sigma} &: \quad -i\hat g^2 [2\delta_{\imath\jmath}g_{\rho\sigma}-(g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho}],\\
W_{+,\imath} W_{-,\jmath} A_\rho A_\sigma &: \quad -i\hat e^2 [\cdots],\\
W_{+,\imath} W_{-,\jmath} Z_\rho Z_\sigma &: \quad -i\hat g^2\cos^2\theta_W[\cdots],\\
W_{+,\imath} W_{-,\jmath} A_\rho Z_\sigma &: \quad -i\hat e\hat g\cos\theta_W[\cdots],
\end{aligned}
$$

with all momenta incoming and the quartic bracket as in [The Gauge Self-Interactions](the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices.html). There is no $\gamma\gamma\gamma$, $\gamma\gamma Z$, $\gamma ZZ$ or $ZZZ$ tree vertex, and no three-$W$ vertex.

## The Higgs Vertices

From the broken scalar and Higgs–vector terms:

| Vertex | Coefficient from the density | Feynman rule factor |
|---|---:|---:|
| $hW_{+,\imath} W_{-,\jmath}$ | $2M_W^2/v$ | $i\,\delta_{\imath\jmath}\,2M_W^2/v$ |
| $hZ_{\imath} Z_{\jmath}$ | $M_Z^2/v$ | $i\,\delta_{\imath\jmath}\,2M_Z^2/v$ |
| $h^2W_{+,\imath} W_{-,\jmath}$ | $M_W^2/v^2$ | $i\,\delta_{\imath\jmath}\,2M_W^2/v^2$ |
| $h^2Z_{\imath} Z_{\jmath}$ | $M_Z^2/(2v^2)$ | $i\,\delta_{\imath\jmath}\,2M_Z^2/v^2$ |
| $hhh$ | $-m_h^2/(2v)$ | $-i\,3m_h^2/v$ |
| $hhhh$ | $-m_h^2/(8v^2)$ | $-i\,3m_h^2/v^2$ |

The factors of two and six come from the symmetry factors of the identical fields; the density coefficients are the entries in the second column. The $h\gamma\gamma$ and $h\gamma Z$ vertices vanish at tree level; there is no $hZZZ$ or $hWWZ$ contact term at tree level in the broken basis.

## Ghost and Goldstone Vertices

In a covariant $R_\xi$ gauge the ghost fields $c_{\pm},c_{Z},c_{A}$ have interactions with the gauge bosons and the Goldstones, fixed by the BRST variation of the gauge-fixing functional. The charged Goldstones $G_{\pm}$ and neutral $G_{0}$ have couplings to $h$ and to the vectors proportional to their masses; in the unitary limit they decouple. The Goldstone equivalence theorem states that external longitudinal vector amplitudes equal the corresponding Goldstone amplitudes up to $O(M/E)$.

The ghost and Goldstone rules are not new parameters; they are determined by the same $g$, $g_{\mathrm Y}$ and $\zeta$. No ghost has a physical asymptotic state.

## The Tree Amplitudes

With these rules the principal tree amplitudes are:

1. **$h\to W_{+}W_{-}$ and $h\to ZZ$:** from the $hVV$ vertices; the decay rate is proportional to $m_h^3(1-4M_V^2/m_h^2+\cdots)/v^2$ for each channel, up to identical-final-state factors.
2. **$h\to hh$:** from the $hhh$ vertex.
3. **$W_{+}W_{-}\to W_{+}W_{-}$:** contact quartic plus $\gamma,Z$ exchange plus $h$ exchange. The high-energy growth cancels; without the Higgs exchange the amplitude would violate unitarity around $\sqrt{s}\sim4\pi v$.
4. **$W_{\pm}\gamma\to W_{\pm}\gamma$ and $W_{+}W_{-}\to Z\gamma$:** from the $\gamma WW$/$ZWW$ and quartic vertices.
5. **$h\gamma\to h\gamma$** through a $W$ loop at one loop, not a tree process.

All amplitudes are independent of $\zeta$. There is no fermionic tree amplitude and no colour factor.

## Deriving the Rules from the Broken Action

The Feynman rules are read from the broken-phase density

$$
\mathcal L_{\mathrm{BE,br}}
=-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
-\frac14Z_{\imath\jmath}Z_{\imath\jmath}
-\frac14F_{\imath\jmath}F_{\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2
$$

plus the Higgs–vector terms

$$
\frac{2M_W^2}{v}hW_{+,\imath} W_{-,\imath}+\frac{M_Z^2}{v}hZ_{\imath} Z_{\imath}
+\frac{M_W^2}{v^2}h^2W_{+,\imath} W_{-,\imath}+\frac{M_Z^2}{2v^2}h^2Z_{\imath} Z_{\imath}
$$

and the Higgs self-terms

$$
-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4,
$$

together with the gauge-fixing and ghost terms. The cubic and quartic gauge vertices are contained in the three curvature terms: expanding $W_{+,\imath\jmath}W_{-,\imath\jmath}$ gives the $\gamma W_{+}W_{-}$ and $ZW_{+}W_{-}$ triples and the four-vector contacts; expanding $Z_{\imath\jmath}Z_{\imath\jmath}$ and $F_{\imath\jmath}F_{\imath\jmath}$ gives the remaining contacts and mixed terms. The photon curvature is abelian and has no photon self-interaction.

The propagator table in Feynman gauge $\xi=1$ is:

| Field | Propagator | Mass | Physical polarisations |
|---|---|---:|---:|
| $W_{\pm,\imath}$ | $-i \delta_{\imath\jmath}/(p^2-M_W^2+i\epsilon)$ | $M_W=\hat g\,v/2$ | $3$ |
| $Z_{\imath}$ | $-i \delta_{\imath\jmath}/(p^2-M_Z^2+i\epsilon)$ | $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ | $3$ |
| $A_{\imath}$ | $-i \delta_{\imath\jmath}/(p^2+i\epsilon)$ | $0$ | $2$ |
| $h$ | $i/(p^2-m_h^2+i\epsilon)$ | $m_h$ | $1$ |
| $G_{\pm},G_{0}$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ | unphysical |
| $c_{\pm},c_{Z},c_{A}$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ or $0$ | unphysical |

The five propagator types are massive vector ($W_{\pm},Z$), photon, Goldstone, ghost and physical scalar; the table separates the field realisations for clarity. In unitary gauge $\xi\to\infty$ the massive-vector numerator becomes $-i(\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/M^2)$ and the Goldstones and ghosts decouple. The physical count is $3+3+3+2+1=12$; no spin-half propagator is present.

## The Gauge Vertices

The two triple vertices are

$$
\Gamma_{\gamma WW,\imath\jmath\rho}
=i\hat e \left[\delta_{\imath\jmath}(k_1-k_2)_{\rho}+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\right],
$$

$$
\Gamma_{ZWW,\imath\jmath\rho}
=i\hat g\cos\theta_W\left[\delta_{\imath\jmath}(k_1-k_2)_{\rho}+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\right],
$$

with all momenta incoming and the $W$ lines carrying charge signs. The ratio is $\cot\theta_W$. There is no $\gamma\gamma\gamma$, $\gamma\gamma Z$, $\gamma ZZ$ or $ZZZ$ tree vertex and no three-$W$ vertex; the neutral triple vertices vanish because the unbroken gauge algebra has no antisymmetric triple with repeated neutral generator, and the three-$W$ vertex is forbidden by electric charge conservation.

The four quartic vertices share the tensor bracket

$$
\Gamma_{4V,\imath\jmath\rho\sigma}
=-i\,c_{4V}\left[2\delta_{\imath\jmath}(g^{-1})_{\rho\sigma}-(g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho}\right],
$$

with coefficients

$$
c_{W_{+}W_{-}W_{+}W_{-}}=\hat g^2,\quad
c_{W_{+}W_{-}AA}=\hat e^2,\quad
c_{W_{+}W_{-}ZZ}=\hat g^2\cos^2\theta_W,\quad
c_{W_{+}W_{-}AZ}=\hat e\hat g\cos\theta_W .
$$

The geometric-mean relation $c_{WWAA}c_{WWZZ}=c_{WWAZ}^2$ holds identically. The four coefficients are fixed by the two gauge couplings; no independent quartic coupling exists.

## The Higgs and Higgs–Vector Vertices

The Higgs–vector and Higgs self-vertices are obtained by differentiating the broken density with respect to the fields; the symmetry factors from identical fields are included in the Feynman rule:

| Vertex | Density coefficient | Feynman rule |
|---|---:|---:|
| $hW_{+,\imath} W_{-,\jmath}$ | $2M_W^2/v$ | $i\,\delta_{\imath\jmath}\,2M_W^2/v$ |
| $hZ_{\imath} Z_{\jmath}$ | $M_Z^2/v$ | $i\,\delta_{\imath\jmath}\,2M_Z^2/v$ |
| $h^2W_{+,\imath} W_{-,\jmath}$ | $M_W^2/v^2$ | $i\,\delta_{\imath\jmath}\,2M_W^2/v^2$ |
| $h^2Z_{\imath} Z_{\jmath}$ | $M_Z^2/(2v^2)$ | $i\,\delta_{\imath\jmath}\,2M_Z^2/v^2$ |
| $hhh$ | $-m_h^2/(2v)$ | $-i\,3m_h^2/v$ |
| $hhhh$ | $-m_h^2/(8v^2)$ | $-i\,3m_h^2/v^2$ |

The factors are $2!$ for two identical $Z$ fields and for two identical $h$ fields, and $3!$ or $4!$ for the Higgs self-vertices. The $hW_{+}W_{-}$ vertex has no $2!$ because $W_{+}$ and $W_{-}$ are distinct fields. The $h\gamma\gamma$ and $h\gamma Z$ vertices vanish at tree level; there is no $hWWZ$ or $hZZZ$ contact term because the scalar kinetic term is quadratic in the gauge fields. In the unitary gauge the Goldstone vertices are absent; in a general $R_\xi$ gauge the Goldstone and ghost vertices are fixed by the gauge-fixing functional and the BRST variation, with no new parameter beyond $g,g_{\mathrm Y},\xi$.

## Ghost and Goldstone Vertices and the Equivalence Theorem

In a covariant $R_\xi$ gauge the ghost fields $c_{\pm},c_{Z},c_{A}$ have interactions with the gauge bosons and Goldstones determined by the BRST variation of the gauge-fixing functional. The charged Goldstones $G_{\pm}$ and the neutral Goldstone $G_{0}$ have derivative couplings to the gauge bosons and couplings to the Higgs proportional to their masses; in the unitary limit they decouple. The ghost–gauge and ghost–Goldstone vertices are required for the cancellation of gauge-dependent terms in loops. The photon ghost is free and decouples. The Goldstone equivalence theorem states that amplitudes with external longitudinal massive vectors equal the amplitudes with external Goldstones up to corrections of order $M_V/E$; this is a consequence of the BRST structure and provides a check on the high-energy behaviour of the gauge amplitudes.

The ghost and Goldstone rules are not new interactions of the classical model; they are the gauge-fixing sector required for a local quantum action. They carry the gauge parameter $\xi$, but physical amplitudes are independent of $\xi$ by the Slavnov–Taylor identity. No ghost or Goldstone appears as an asymptotic physical state.

## Tree Amplitudes from the Rules

The principal tree amplitudes are:

1. **$h\to W_{+}W_{-}$ and $h\to ZZ$.** The amplitude is the contraction of the $hVV$ Feynman rule with the two polarisation vectors. The partial widths are proportional to $m_h^3/v^2$ times the phase-space factors; the $h\to\gamma\gamma$ channel is absent at tree level.
2. **$h\to hh$.** The amplitude is the $hhh$ vertex $-i\,3m_h^2/v$; the partial width is proportional to $m_h^3/v^2$.
3. **$W_{+}W_{-}\to W_{+}W_{-}$ and $ZZ\to ZZ$.** The contact quartic, gauge exchange and Higgs exchange diagrams combine. The high-energy growth cancels in the physical longitudinal amplitudes; without the Higgs exchange the amplitude would grow as $E^2/v^2$ and violate unitarity around $\sqrt{s}\sim4\pi v$.
4. **$W_{\pm}\gamma\to W_{\pm}\gamma$ and $W_{+}W_{-}\to Z\gamma$.** These use the triple gauge vertices and the quartic vertices $W_{+}W_{-}AA$ and $W_{+}W_{-}AZ$.
5. **$h\to\gamma\gamma$ and $h\gamma\to h\gamma$.** These vanish at tree level and arise at one loop through a charged $W$ loop; there is no top-quark or other charged fermion loop in this category.

All amplitudes are independent of $\xi$; there is no spin-half amplitude, no Yukawa vertex and no colour factor. The decay channels into spin-half pairs that exist in the parent are absent because the corresponding fields and couplings are deleted.

## Checks on the Feynman Rules

First, five propagator types with masses $M_W$, $M_Z$, $0$, $m_h$ and $\xi$-dependent Goldstone/ghost masses. Second, six gauge self-vertices: two triples and four quartics. Third, the Higgs vertices have coefficients fixed by $M_W$, $M_Z$, $m_h$ and $v$, with the correct symmetry factors for identical fields. Fourth, no tree-level $h\gamma\gamma$, $h\gamma Z$ or neutral triple gauge vertex. Fifth, the ghost and Goldstone rules are fixed by gauge fixing and contain no new parameter. Sixth, there is no Yukawa, colour or mixing vertex. Seventh, the tree amplitudes are the bosonic Higgs decays, Higgs self-coupling, vector scattering and vector-photon processes. These checks verify that the rules are the exact expansion of the broken action and that the physical content is the twelve bosonic states.

## Checks

1. Five propagator types; $M_W$, $M_Z$, $m_h$ fixed by four parameters.
2. Six gauge self-vertices (two triple, four quartic) as in the curvatures.
3. Higgs–vector and Higgs self-vertices with coefficients fixed by $M_W$, $M_Z$, $m_h$, $v$.
4. No tree-level $h\gamma\gamma$, $h\gamma Z$ or neutral triple gauge vertex.
5. Ghost and Goldstone rules fixed by gauge fixing; no new parameter.
6. No Yukawa, colour or mixing vertex.
7. Tree amplitudes: Higgs decays, Higgs self-coupling, vector scattering and vector-photon processes.

## Summary

The bosonic electroweak Feynman rules consist of five propagator types and the vertices of the gauge curvatures, scalar kinetic term and scalar potential. The gauge vertices are the two triples and four quartics; the Higgs vertices are the two $hVV$, two $h^2VV$, $hhh$ and $hhhh$ couplings.

There are no Yukawa, colour or mixing vertices, and no tree-level $h\gamma\gamma$ or neutral triple gauge coupling. The ghost and Goldstone rules are fixed by gauge fixing and cancel in physical amplitudes.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $M_W,M_Z,m_h$ | Masses |
| $g,e,\theta_W$ | Gauge couplings |
| $h$ | Physical scalar |
| $G_{\pm},G_{0}$ | Goldstones |
| $c_{\pm},c_{Z},c_{A}$ | Ghosts |

## Further Reading

- [The Chain of the Bosonic Electroweak Model](the-chain-of-the-bosonic-electroweak-model-the-generating-functional-the-propagators-and-the-tree-level-amplitudes.html). The amplitudes built from these rules.
- [The Gauge Self-Interactions](the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices.html). The gauge vertices in detail.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The source of the rules.
- [The Electroweak Feynman Rules](the-electroweak-feynman-rules-three-propagators-the-charged-and-neutral-vertices-and-the-tree-amplitudes.html). The parent rules including spin-half lines.
