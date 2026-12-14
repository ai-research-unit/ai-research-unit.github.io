from pathlib import Path

FULL = {
"the-quantum-apparatus-of-the-bosonic-electroweak-model-five-propagators-four-ghost-pairs-and-one-parameter": r"""
## Counting the Apparatus from the Field Content

The quantum apparatus is determined by the field content and the gauge redundancy. The bosonic electroweak model has four real connections $W^1,W^2,W^3,B$ and one complex scalar doublet $H$. After symmetry breaking the four connections split into the photon $A$, the neutral massive vector $Z$ and the charged pair $W^\pm$; the doublet splits into the physical Higgs $h$ and the three Goldstone modes $G^\pm,G^0$. The gauge redundancy of the four connections requires one gauge-fixing condition and one ghost pair for each of the four components in the unbroken basis, or equivalently one for each of $W^+$, $W^-$, $Z$ and $A$ in the broken basis.

The five propagator types are not five independent fields in addition to the classical content; they are the five Lorentz/statistical structures that appear in the quadratic gauge-fixed action. The massive vector type is shared by $W^+$, $W^-$ and $Z$, so it has multiplicity three. The photon type is the massless vector type and has multiplicity one. The Goldstone type is the scalar propagator with mass $\xi M_{W,Z}^2$ and has multiplicity three. The ghost type is the Grassmann scalar propagator with the same $\xi$-dependent masses and has multiplicity four pairs. The physical scalar type is the Higgs propagator with mass $m_h$ and multiplicity one. Counting realisations rather than types gives $3+1+3+4+1=12$ field entries, of which the physical entries are the three massive vectors, the photon and the Higgs, with $3\times3+2+1=12$ polarisations.

The ghost count is one pair for each gauge-fixing functional. In the broken basis the functionals are

$$
G^\pm=\partial\cdot W^\pm-\xi_W M_W G^\pm,\qquad
G^Z=\partial\cdot Z-\xi_Z M_Z G^0,\qquad
G^A=\partial\cdot A.
$$

The charged pair has multiplicity two (the complex conjugate pair $c^+,c^-$ and their antighosts), the neutral one multiplicity one, and the photon one multiplicity one; total four ghost pairs. The photon ghost is massless because the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ is abelian and its gauge-fixing functional is $G^A=\partial\cdot A$ with no mass term. The massive ghosts have masses $\xi_W M_W^2$ and $\xi_Z M_Z^2$, the same as the corresponding Goldstones.

## The Propagators and the Gauge Parameter

The quadratic gauge-fixed action for a massive vector of mass $M$ can be written in momentum space with the inverse propagator

$$
D^{-1}_{\mu\nu}(p)
=-(p^2-M^2)g_{\mu\nu}
+p_\mu p_\nu\left(1-\frac{1}{\xi}\right)
$$

in a convention where the free action is $-\tfrac14F^2+\tfrac12M^2V^2$. Inverting gives

$$
D_{\mu\nu}(p)
=\frac{-i}{p^2-M^2+i\varepsilon}
\left(g_{\mu\nu}-\frac{p_\mu p_\nu}{p^2}\right)
+\frac{-i}{p^2-\xi M^2+i\varepsilon}
\frac{p_\mu p_\nu}{p^2}\left(1-\xi\right).
$$

The first term is transverse and has the physical pole at $p^2=M^2$; the second term is longitudinal and has the gauge-dependent pole at $p^2=\xi M^2$. The Residue of the physical pole is independent of $\xi$; the longitudinal pole is cancelled by the Goldstone and ghost propagators in loops and is absent from physical amplitudes. In the spatial-transverse/longitudinal projector notation with $\Pi=-p^2$ and $P_{ij}=\delta_{ij}+p_ip_j/\Pi$, $L_{ij}=-p_ip_j/\Pi$, the same formula reads

$$
D_{ij}(p)=\frac{P_{ij}}{\Pi-M^2}+\frac{\xi L_{ij}}{\Pi-\xi M^2}.
$$

The Goldstone propagator is $i/(p^2-\xi M^2+i\varepsilon)$ for each of the three Goldstones; the ghost propagator is $i/(p^2-\xi M^2+i\varepsilon)$ with the Grassmann minus sign at loops; the photon propagator is the $M=0$ limit of the vector formula,

$$
D^{AA}_{\mu\nu}(p)=\frac{-i}{p^2+i\varepsilon}
\left(g_{\mu\nu}-(1-\xi_A)\frac{p_\mu p_\nu}{p^2}\right),
$$

and the Higgs propagator is $i/(p^2-m_h^2+i\varepsilon)$. The gauge parameters $\xi_W,\xi_Z,\xi_A$ can be chosen equal in the symmetric basis ($\xi$), which is why the inventory often speaks of one $R_\xi$ parameter $\xi$ or $\zeta$. They are not physical parameters of the theory; they parameterise a family of gauge-fixed actions.

The three standard limits are:

- $\xi=1$: Feynman–'t Hooft gauge. The vector propagator is diagonal $g_{\mu\nu}$ with pole $M^2$; the Goldstone and ghost masses equal the vector masses; the mixed longitudinal–Goldstone terms vanish.
- $\xi\to0$: Landau gauge. The vector propagator is transverse; the Goldstones and ghosts are massless; the gauge-fixing is strict.
- $\xi\to\infty$: unitary gauge. The Goldstones and ghosts decouple; the vector propagator becomes the Proca form
$$
D_{\mu\nu}(p)=\frac{-i}{p^2-M^2+i\varepsilon}
\left(g_{\mu\nu}-\frac{p_\mu p_\nu}{M^2}\right)
$$
with three physical polarisations.

The physical spectrum is $\xi$-independent because of the BRST symmetry. The physical Hilbert space is the ghost-number-zero cohomology of the nilpotent BRST charge $Q_{\mathrm{BRST}}$; the ghosts, antighosts and unphysical longitudinal components are BRST-exact and do not appear in the cohomology. The Slavnov–Taylor identities imply that the $S$-matrix is independent of $\xi$; the Goldstone equivalence theorem relates amplitudes with external longitudinal vectors to amplitudes with external Goldstones up to corrections of order $M/E$.

## What the Inventory Does Not Contain

There is no spin-half propagator, no spinor mode expansion, no fermion ghost and no Yukawa ghost. There is no colour ghost, no colour gauge-fixing functional and no colour BRST quartet. There is no theta-angle sector; in the bosonic gauge theory the topological structure is the sphaleron winding of the broken phase, not a local theta term. The only ghosts are the four electroweak pairs of the gauge fixing, and the only gauge parameter is the electroweak $\xi$ family. The inventory is finite and closed under the classical field content and the gauge symmetry; no further propagator type or ghost pair is required.

The physical count $3\times3+2+1=12$ agrees with the classical count $4\times2+4=12$ in the symmetric phase. The agreement is a consistency check on the field content and the Higgs mechanism: three Goldstones were eaten, giving three additional polarisations to the three massive vectors, while the photon remains massless with two and the Higgs remains physical with one. The ghosts do not add physical states; they are the Jacobian of the gauge fixing and appear only as internal lines in loops.

## Checks on the Apparatus

First, the five types are massive vector, photon, Goldstone, ghost and physical scalar. Second, their realisations are $W^\pm,Z$; $A$; $G^\pm,G^0$; four ghost pairs; and $h$. Third, there are four ghost pairs: two charged, one neutral and one photonic. Fourth, the Goldstone and massive ghost masses are $\xi M_W^2$ and $\xi M_Z^2$; the photon ghost is massless. Fifth, the physical residue at $p^2=M^2$ is independent of $\xi$; the physical count is $12$. Sixth, the limits $\xi=1$, $\xi=0$ and $\xi\to\infty$ reproduce the Feynman–'t Hooft, Landau and unitary gauges. Seventh, there is no spin-half, colour or theta entry in the apparatus. These checks verify that the apparatus is the minimal gauge-fixed description of the bosonic electroweak model and that its physical content is exactly the twelve broken-phase states.
""",

"the-chain-of-the-bosonic-electroweak-model-the-generating-functional-the-propagators-and-the-tree-level-amplitudes": r"""
## The Path Integral and Its Sources

The generating functional is

$$
Z[J]=\int\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D H^\dagger\,
\mathcal D c\,\mathcal D\bar c\,
\exp\left\{iS_{\mathrm{BE}}[W,B,H]+iS_{\mathrm{gf+gh}}[W,B,H,c,\bar c]
+i\int d^4x\,J\cdot\phi\right\}.
$$

The measure contains the four connections, the complex doublet and the four ghost pairs. It does not contain spin-half fields or colour indices. The sources are the vector sources $J_\mu^a,J_\mu^B$, the scalar source $J_H$ and its conjugate, and the ghost sources. The gauge-fixing and ghost action is the one of the promoted model; the classical action is the bosonic electroweak density of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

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

In the broken basis the free fields are the massive vectors $W^\pm$ and $Z$, the massless photon $A$, and the Higgs $h$, together with the Goldstone and ghost fields of the gauge fixing. Their propagators in Feynman gauge ($\xi=1$) are

| Field | Propagator | Mass |
|---|---|---:|
| $W^\pm_\mu$ | $-i g_{\mu\nu}/(p^2-M_W^2+i\epsilon)$ | $M_W=gv/2$ |
| $Z_\mu$ | $-i g_{\mu\nu}/(p^2-M_Z^2+i\epsilon)$ | $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ |
| $A_\mu$ | $-i g_{\mu\nu}/(p^2+i\epsilon)$ | $0$ |
| $h$ | $i/(p^2-m_h^2+i\epsilon)$ | $m_h$ |
| $G^\pm,G^0$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ |
| $c^\pm,c^Z,c^A$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ or $0$ |

The table lists six field entries representing five propagator types: $W^\pm$ and $Z$ share the massive-vector type, the Goldstone and ghost share the scalar denominator structure with different statistics, and the photon and Higgs are the remaining two types. In unitary gauge the massive-vector numerator becomes $-i(g_{\mu\nu}-p_\mu p_\nu/M^2)$, the Goldstones and ghosts decouple, and the physical spectrum is transparent. No spin-half propagator appears and no colour factor multiplies any line.

The tree-level vertices are those of [The Bosonic Electroweak Feynman Rules](the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.html): two triple gauge vertices, four quartic gauge vertices, the $hW^+W^-$, $hZZ$, $h^2W^+W^-$, $h^2ZZ$, $h^3$ and $h^4$ vertices, and the gauge-fixing Goldstone and ghost vertices. The tree-level amplitudes are obtained by drawing all tree diagrams with these vertices and the propagators above, amputating external legs, and applying LSZ reduction.

## Tree-Level Amplitudes

The LSZ reduction formula for bosonic external states is

$$
\mathcal M(p_1,\ldots,p_n)
=\left[\prod_i Z_i^{-1/2}\right]
\langle p_1,\ldots,p_n|T\cdots|0\rangle_{\mathrm{amputated}},
$$

where $Z_i$ is the wave-function renormalisation of the external field. At tree level $Z_i=1$ and the amplitude is the sum of tree Feynman diagrams with external propagators removed. The principal tree-level processes are:

1. **$h\to W^+W^-$ and $h\to ZZ$.** The $hVV$ vertex is $i\,2M_W^2/v\,g_{\mu\nu}$ for $W^+W^-$ and $i\,2M_Z^2/v\,g_{\mu\nu}$ for $ZZ$. The decay amplitude is the contraction with the polarisation vectors; the rate is proportional to $m_h^3/v^2$ times a phase-space factor $(1-4M_V^2/m_h^2+\cdots)$. The $h\to\gamma\gamma$ decay is absent at tree level because the photon has no $hVV$ coupling.
2. **$h\to hh$.** The $hhh$ vertex is $-i\,3m_h^2/v$; the amplitude is that vertex, and the decay rate is proportional to $m_h^3/v^2$ up to the phase-space factor. The $hhhh$ vertex $-i\,3m_h^2/v^2$ enters $hh\to hh$.
3. **Vector-boson scattering.** $W^+W^-\to W^+W^-$ receives the contact quartic vertex, photon and $Z$ exchange, and Higgs exchange. The high-energy cancellations among these diagrams are the unitarity mechanism; without the Higgs exchange the amplitude would grow as $E^2/v^2$ and violate unitarity around $\sqrt{s}\sim4\pi v$. The same structure holds for $ZZ\to ZZ$, $WZ\to WZ$ and the mixed channels.
4. **Vector–photon processes.** $W^\pm\gamma\to W^\pm\gamma$ and $W^+W^-\to Z\gamma$ are built from the triple gauge vertices and the quartic vertices $W^+W^-AA$ and $W^+W^-AZ$. There is no neutral triple gauge vertex at tree level.
5. **Higgs–photon amplitudes.** $h\to\gamma\gamma$ and $h\gamma\to h\gamma$ vanish at tree level; they arise at one loop through a charged $W$ loop. The loop amplitude is finite and fixed by $g$ and $M_W$; there is no top-quark or charged-fermion loop in this category.

All these amplitudes are independent of the gauge parameter $\xi$ after the ghost and Goldstone contributions are included in loops; at tree level in the unitary gauge the Goldstones and ghosts are absent and the amplitudes are manifestly physical. The external states are $W^\pm,Z,\gamma,h$; there are no spin-half external states and no colour factors.

## What the Chain Does Not Contain

There is no spin-half line in the path integral, no fermion propagator, no Yukawa vertex, no mixing matrix and no colour trace. There is no $W$ or $Z$ decay to a spin-half pair, no Higgs decay to a spin-half pair, no $t\bar t$ or other fermion-pair production, and no fermion-scattering amplitude. There is no QCD correction to any amplitude, no gluon exchange and no colour-flow factor. The only external states are the four vectors and the one Higgs; the only loops are gauge, Goldstone, ghost and Higgs loops.

The renormalisation of the amplitudes involves the four physical parameters $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$). The counterterms of [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html) cancel the ultraviolet divergences of the one-loop diagrams; the remaining finite parts are the loop corrections to the bosonic amplitudes. There is no fermion-loop contribution to the gauge-boson self-energies, no top-loop correction to the Higgs couplings and no colour correction to any external leg.

## Checks on the Chain

First, the path integral is over four connections, one doublet and four ghost pairs; no spin-half or colour field appears. Second, the five propagator types are present with the correct masses; the photon is massless and the ghost and Goldstone masses are $\xi M^2$. Third, the connected functional $W=-i\ln Z$ and the effective action $\Gamma$ are the standard Legendre pair. Fourth, the tree amplitudes include $h\to W^+W^-$, $h\to ZZ$, $h\to hh$, vector scattering and vector–photon processes; there is no tree-level $h\gamma\gamma$ or neutral triple gauge coupling. Fifth, no spin-half or colour amplitude exists. Sixth, the Slavnov–Taylor identities and BRST cohomology ensure $\xi$-independence of physical amplitudes. These checks confirm that the chain from the path integral to the tree amplitudes is closed and consistent with the four-parameter bosonic electroweak model.
""",

"the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes": r"""
## Deriving the Rules from the Broken Action

The Feynman rules are read from the broken-phase density

$$
\mathcal L_{\mathrm{BE,br}}
=-\frac12W^+_{\mu\nu}W^{-\mu\nu}
-\frac14Z_{\mu\nu}Z^{\mu\nu}
-\frac14F_{\mu\nu}F^{\mu\nu}
+M_W^2W^+_\mu W^{-\mu}
+\frac12M_Z^2Z_\mu Z^\mu
+\frac12\partial_\mu h\,\partial^\mu h-\frac12m_h^2h^2
$$

plus the Higgs–vector terms

$$
\frac{2M_W^2}{v}hW^+_\mu W^{-\mu}+\frac{M_Z^2}{v}hZ_\mu Z^\mu
+\frac{M_W^2}{v^2}h^2W^+_\mu W^{-\mu}+\frac{M_Z^2}{2v^2}h^2Z_\mu Z^\mu
$$

and the Higgs self-terms

$$
-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4,
$$

together with the gauge-fixing and ghost terms. The cubic and quartic gauge vertices are contained in the three curvature terms: expanding $W^+_{\mu\nu}W^{-\mu\nu}$ gives the $\gamma W^+W^-$ and $ZW^+W^-$ triples and the four-vector contacts; expanding $Z_{\mu\nu}Z^{\mu\nu}$ and $F_{\mu\nu}F^{\mu\nu}$ gives the remaining contacts and mixed terms. The photon curvature is abelian and has no photon self-interaction.

The propagator table in Feynman gauge $\xi=1$ is:

| Field | Propagator | Mass | Physical polarisations |
|---|---|---:|---:|
| $W^\pm_\mu$ | $-i g_{\mu\nu}/(p^2-M_W^2+i\epsilon)$ | $M_W=gv/2$ | $3$ |
| $Z_\mu$ | $-i g_{\mu\nu}/(p^2-M_Z^2+i\epsilon)$ | $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ | $3$ |
| $A_\mu$ | $-i g_{\mu\nu}/(p^2+i\epsilon)$ | $0$ | $2$ |
| $h$ | $i/(p^2-m_h^2+i\epsilon)$ | $m_h$ | $1$ |
| $G^\pm,G^0$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ | unphysical |
| $c^\pm,c^Z,c^A$ | $i/(p^2-\xi M_{W,Z}^2+i\epsilon)$ | $\sqrt{\xi}M_{W,Z}$ or $0$ | unphysical |

The five propagator types are massive vector ($W^\pm,Z$), photon, Goldstone, ghost and physical scalar; the table separates the field realisations for clarity. In unitary gauge $\xi\to\infty$ the massive-vector numerator becomes $-i(g_{\mu\nu}-p_\mu p_\nu/M^2)$ and the Goldstones and ghosts decouple. The physical count is $3+3+3+2+1=12$; no spin-half propagator is present.

## The Gauge Vertices

The two triple vertices are

$$
\Gamma_{\gamma WW}^{\mu\nu\rho}
=ie\left[g^{\mu\nu}(k_1-k_2)^\rho+g^{\nu\rho}(k_2-k_3)^\mu+g^{\rho\mu}(k_3-k_1)^\nu\right],
$$

$$
\Gamma_{ZWW}^{\mu\nu\rho}
=ig\cos\theta_W\left[g^{\mu\nu}(k_1-k_2)^\rho+g^{\nu\rho}(k_2-k_3)^\mu+g^{\rho\mu}(k_3-k_1)^\nu\right],
$$

with all momenta incoming and the $W$ lines carrying charge signs. The ratio is $\cot\theta_W$. There is no $\gamma\gamma\gamma$, $\gamma\gamma Z$, $\gamma ZZ$ or $ZZZ$ tree vertex and no three-$W$ vertex; the neutral triple vertices vanish because the unbroken gauge algebra has no antisymmetric triple with repeated neutral generator, and the three-$W$ vertex is forbidden by electric charge conservation.

The four quartic vertices share the tensor bracket

$$
\Gamma_{4V}^{\mu\nu\rho\sigma}
=-i\,c_{4V}\left[2g^{\mu\nu}g^{\rho\sigma}-g^{\mu\rho}g^{\nu\sigma}-g^{\mu\sigma}g^{\nu\rho}\right],
$$

with coefficients

$$
c_{W^+W^-W^+W^-}=g^2,\quad
c_{W^+W^-AA}=e^2,\quad
c_{W^+W^-ZZ}=g^2\cos^2\theta_W,\quad
c_{W^+W^-AZ}=eg\cos\theta_W .
$$

The geometric-mean relation $c_{WWAA}c_{WWZZ}=c_{WWAZ}^2$ holds identically. The four coefficients are fixed by the two gauge couplings; no independent quartic coupling exists.

## The Higgs and Higgs–Vector Vertices

The Higgs–vector and Higgs self-vertices are obtained by differentiating the broken density with respect to the fields; the symmetry factors from identical fields are included in the Feynman rule:

| Vertex | Density coefficient | Feynman rule |
|---|---:|---:|
| $hW^+_\mu W^-_\nu$ | $2M_W^2/v$ | $i\,\delta_{\mu\nu}\,2M_W^2/v$ |
| $hZ_\mu Z_\nu$ | $M_Z^2/v$ | $i\,\delta_{\mu\nu}\,2M_Z^2/v$ |
| $h^2W^+_\mu W^-_\nu$ | $M_W^2/v^2$ | $i\,\delta_{\mu\nu}\,2M_W^2/v^2$ |
| $h^2Z_\mu Z_\nu$ | $M_Z^2/(2v^2)$ | $i\,\delta_{\mu\nu}\,2M_Z^2/v^2$ |
| $hhh$ | $-m_h^2/(2v)$ | $-i\,3m_h^2/v$ |
| $hhhh$ | $-m_h^2/(8v^2)$ | $-i\,3m_h^2/v^2$ |

The factors are $2!$ for two identical $Z$ fields and for two identical $h$ fields, and $3!$ or $4!$ for the Higgs self-vertices. The $hW^+W^-$ vertex has no $2!$ because $W^+$ and $W^-$ are distinct fields. The $h\gamma\gamma$ and $h\gamma Z$ vertices vanish at tree level; there is no $hWWZ$ or $hZZZ$ contact term because the scalar kinetic term is quadratic in the gauge fields. In the unitary gauge the Goldstone vertices are absent; in a general $R_\xi$ gauge the Goldstone and ghost vertices are fixed by the gauge-fixing functional and the BRST variation, with no new parameter beyond $g,g_{\mathrm Y},\xi$.

## Ghost and Goldstone Vertices and the Equivalence Theorem

In a covariant $R_\xi$ gauge the ghost fields $c^\pm,c^Z,c^A$ have interactions with the gauge bosons and Goldstones determined by the BRST variation of the gauge-fixing functional. The charged Goldstones $G^\pm$ and the neutral Goldstone $G^0$ have derivative couplings to the gauge bosons and couplings to the Higgs proportional to their masses; in the unitary limit they decouple. The ghost–gauge and ghost–Goldstone vertices are required for the cancellation of gauge-dependent terms in loops. The photon ghost is free and decouples. The Goldstone equivalence theorem states that amplitudes with external longitudinal massive vectors equal the amplitudes with external Goldstones up to corrections of order $M_V/E$; this is a consequence of the BRST structure and provides a check on the high-energy behaviour of the gauge amplitudes.

The ghost and Goldstone rules are not new interactions of the classical model; they are the gauge-fixing sector required for a local quantum action. They carry the gauge parameter $\xi$, but physical amplitudes are independent of $\xi$ by the Slavnov–Taylor identity. No ghost or Goldstone appears as an asymptotic physical state.

## Tree Amplitudes from the Rules

The principal tree amplitudes are:

1. **$h\to W^+W^-$ and $h\to ZZ$.** The amplitude is the contraction of the $hVV$ Feynman rule with the two polarisation vectors. The partial widths are proportional to $m_h^3/v^2$ times the phase-space factors; the $h\to\gamma\gamma$ channel is absent at tree level.
2. **$h\to hh$.** The amplitude is the $hhh$ vertex $-i\,3m_h^2/v$; the partial width is proportional to $m_h^3/v^2$.
3. **$W^+W^-\to W^+W^-$ and $ZZ\to ZZ$.** The contact quartic, gauge exchange and Higgs exchange diagrams combine. The high-energy growth cancels in the physical longitudinal amplitudes; without the Higgs exchange the amplitude would grow as $E^2/v^2$ and violate unitarity around $\sqrt{s}\sim4\pi v$.
4. **$W^\pm\gamma\to W^\pm\gamma$ and $W^+W^-\to Z\gamma$.** These use the triple gauge vertices and the quartic vertices $W^+W^-AA$ and $W^+W^-AZ$.
5. **$h\to\gamma\gamma$ and $h\gamma\to h\gamma$.** These vanish at tree level and arise at one loop through a charged $W$ loop; there is no top-quark or other charged fermion loop in this category.

All amplitudes are independent of $\xi$; there is no spin-half amplitude, no Yukawa vertex and no colour factor. The decay channels into spin-half pairs that exist in the parent are absent because the corresponding fields and couplings are deleted.

## Checks on the Feynman Rules

First, five propagator types with masses $M_W$, $M_Z$, $0$, $m_h$ and $\xi$-dependent Goldstone/ghost masses. Second, six gauge self-vertices: two triples and four quartics. Third, the Higgs vertices have coefficients fixed by $M_W$, $M_Z$, $m_h$ and $v$, with the correct symmetry factors for identical fields. Fourth, no tree-level $h\gamma\gamma$, $h\gamma Z$ or neutral triple gauge vertex. Fifth, the ghost and Goldstone rules are fixed by gauge fixing and contain no new parameter. Sixth, there is no Yukawa, colour or mixing vertex. Seventh, the tree amplitudes are the bosonic Higgs decays, Higgs self-coupling, vector scattering and vector-photon processes. These checks verify that the rules are the exact expansion of the broken action and that the physical content is the twelve bosonic states.
""",

"the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms": r"""
## Power Counting and Renormalisability

The bosonic electroweak model is renormalisable by power counting. The gauge connections have mass dimension one, the scalar has dimension one, and the couplings $g,g_{\mathrm Y}$ are dimensionless. The curvature squares, the scalar kinetic term and the scalar quartic are dimension four; the scalar mass operator $\mu^2H^\dagger H$ has dimension two with $\mu^2$ of dimension two. Every interaction vertex has dimension at most four, so the superficial degree of divergence of a diagram with $E$ external bosonic legs and $L$ loops is bounded by $D=4-E$ (or better with gauge invariance), independent of the number of loops for the renormalisable couplings. The theory is therefore renormalisable in four dimensions; the only possible divergent structures are local operators of dimension four or less with the symmetries of the action.

Gauge invariance and the BRST symmetry constrain the divergent operators further. The Slavnov–Taylor identity of the gauge-fixed action requires that the counterterms be invariant under the BRST transformation up to the renormalisation of the gauge-fixing and ghost sectors. The gauge-invariant dimension-four operators are precisely the five of the classical density:

$$
F^a_{\mu\nu}F^{a\mu\nu},\quad
B_{\mu\nu}B^{\mu\nu},\quad
(D_\mu H)^\dagger D^\mu H,\quad
H^\dagger H,\quad
(H^\dagger H)^2 .
$$

There is no gauge-invariant dimension-four operator with a colour index, a spin-half field, a Yukawa structure or a theta angle because those fields and indices are absent. The counterterm Lagrangian is therefore a linear combination of these five operators plus the wave-function and gauge-fixing renormalisations:

$$
\mathcal L_{\mathrm{ct}}
=-\frac14\delta Z_W F^a_{\mu\nu}F^{a\mu\nu}
-\frac14\delta Z_B B_{\mu\nu}B^{\mu\nu}
+\delta Z_H(D_\mu H)^\dagger D^\mu H
-\delta\mu^2 H^\dagger H+\delta\lambda(H^\dagger H)^2 .
$$

The five coefficients are related to the renormalisation of the two gauge couplings, the scalar wave function, the scalar mass and the quartic. After the field redefinitions, the physical counterterms renormalise four parameters: $g,g_{\mathrm Y}$ (or $e,\theta_W$), $v$ and $m_h$.

## Gauge Fixing, Ghosts and the Slavnov–Taylor Identity

The gauge-fixing and ghost terms in the symmetric basis are

$$
\mathcal L_{\mathrm{gf+gh}}
=-\frac{1}{2\xi}\sum_a(\partial^\mu W^a_\mu)^2
-\frac{1}{2\xi}(\partial^\mu B_\mu)^2
+\bar c^a\left(-\partial^\mu D_\mu^{ac}\right)c^c
+\bar c^B(-\partial^2)c^B,
$$

with the covariant derivative in the adjoint representation for the $\mathrm{SU}(2)_L$ ghosts. The BRST transformations are nilpotent and leave the total action invariant; the Slavnov–Taylor identity

$$
\mathcal S(\Gamma)=0
$$

is the quantum statement of this invariance. It relates the divergent parts of the Green's functions and forces the counterterms to be gauge-invariant combinations. In particular, it relates the longitudinal vector self-energies to the Goldstone and ghost self-energies and ensures that the gauge parameter $\xi$ drops out of physical amplitudes. The identity is the renormalised version of the Ward–Takahashi identities of the unbroken gauge symmetry; in the broken phase the residual $\mathrm{U}(1)_{\mathrm{em}}$ Ward identity holds for the photon, and the full $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ Slavnov–Taylor identities hold for the massive and massless sectors together.

The perturbative gauge anomaly is the possible breaking of the Slavnov–Taylor identity by the regularised measure. It is computed from triangle diagrams with one external gauge field at each vertex and a chiral spin-half field in the loop. In the bosonic model there are no chiral spin-half fields, so all anomaly coefficients are empty sums and vanish identically. The gauge symmetry is anomaly-free without any cancellation condition between species. This is why the renormalisation programme closes with only the five counterterm operators and no anomalous counterterm for a gauge anomaly. The global $\mathrm{SU}(2)_L$ anomaly is absent; the topological winding sectors of the gauge field remain, giving the sphaleron, but no local anomaly term.

## The Counterterms and Their Parameter Count

A gauge-invariant regulator preserves the Slavnov–Taylor identity. Dimensional regularisation in $d=4-2\varepsilon$ dimensions preserves the gauge symmetry and the BRST identity order by order, and the divergences appear as poles in $1/\varepsilon$. A symmetry-preserving Pauli–Villars regulator can also be used for the bosonic sector, with regulator masses sent to infinity after the subtraction. In either scheme the one-loop divergences are local dimension-four polynomials, and the poles are absorbed into the counterterms listed above.

The physical content of the counterterms is:

| Counterterm combination | Physical parameter(s) | Number |
|---|---|---:|
| gauge kinetic and coupling renormalisation for $W^a$ and $B$ | $g$, $g_{\mathrm Y}$ (or $e$, $\theta_W$) | $2$ |
| scalar kinetic, mass and quartic | $v$, $m_h$ | $2$ |
| field wave-function renormalisation | absorbed into field normalisation | not physical |
| gauge-fixing and ghost | $\xi$, ghost wave function | not physical |

The total number of physical combinations is $2+2=4$, matching the parameter count of the model. The two gauge couplings are independent because the gauge group is a product of two factors; the scalar vacuum value and the Higgs mass are the two scalar parameters. The relation $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ and $\tan\theta_W=g_{\mathrm Y}/g$ is preserved by the counterterms: there is no independent counterterm for $\theta_W$ beyond the two gauge-coupling counterterms. The tadpole counterterm is fixed by the condition that the vacuum is at $h=0$ in the renormalised theory; in the on-shell scheme $v$ and $m_h$ are inputs, while in $\overline{\mathrm{MS}}$ the renormalised parameters run according to the beta functions.

The fact that the number of physical counterterms equals the number of parameters is a nontrivial consistency check. It means the model is renormalisable with the same field content and no new interactions; the counterterms do not introduce a new coupling, a new mass or a new mixing angle. In the parent Standard Model the additional Yukawa, colour and theta counterterms enlarge the parameter set; here those entries are absent because the fields that would generate them are absent.

## Scheme Dependence and Finite Parts

The four physical parameters may be defined on shell, in $\overline{\mathrm{MS}}$, in the Thomson limit for $e$, or in any other scheme. The difference between schemes is a finite redefinition of $g,g_{\mathrm Y},v,m_h$; the beta functions of [The One-Loop Coefficient](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html) depend on the scheme through the definition of the couplings, while the one-loop pole coefficients are universal. The finite parts of the counterterms are chosen to satisfy the renormalisation conditions; they do not affect the ultraviolet structure. The Slavnov–Taylor identity holds in every scheme that preserves the BRST symmetry; a scheme that breaks gauge invariance would require non-invariant counterterms and would obscure the cancellation of $\xi$-dependent terms, but the physical amplitudes would still be the same after the finite redefinition.

There is no spin-half kinetic counterterm, no Yukawa counterterm, no fermion-mass counterterm, no CKM or PMNS counterterm and no neutrino counterterm. There is no colour field-strength counterterm, no strong-coupling counterterm, no gluon wave-function counterterm and no $\theta_{\mathrm{QCD}}$ counterterm. There is no vacuum-angle counterterm because the theta term is a total derivative in the bosonic theory and is removed with the vacuum-angle block. The only counterterms are the five displayed operators, which reduce after field redefinitions to the four physical parameter renormalisations.

## Checks on the Regulator and Subtraction

First, the gauge-fixing terms fix the four connections and introduce four ghost pairs, with the photon ghost decoupled. Second, the Slavnov–Taylor identity constrains the counterterms to gauge-invariant dimension-four operators. Third, the anomaly sums are empty because there are no chiral spin-half fields; the gauge symmetry is anomaly-free trivially. Fourth, the counterterms renormalise $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$), four physical combinations. Fifth, wave-function, gauge-parameter and ghost renormalisations are unphysical and cancel from the $S$-matrix. Sixth, there is no Yukawa, fermion-mass, colour, gluon or theta counterterm. Seventh, scheme dependence is a finite redefinition of the four parameters, while the pole coefficients are universal. These checks confirm that the bosonic electroweak model is renormalisable with the same four parameters as its classical action and with no spin-half or colour counterterm.
"""
}

SIMP = {
"the-quantum-apparatus-of-the-bosonic-electroweak-model-five-propagators-four-ghost-pairs-and-one-parameter": r"""
The five propagator types are massive vector (realised by $W^\pm,Z$), photon ($A$), Goldstone ($G^\pm,G^0$), ghost (four pairs) and physical scalar ($h$). The four ghost pairs are two charged, one neutral and one photonic; the photon ghost is massless and decouples because $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken. The $R_\xi$ gauge-fixing functionals give Goldstone and ghost masses $\xi M_W^2$ and $\xi M_Z^2$; the physical vector pole at $p^2=M^2$ is independent of $\xi$. The vector propagator is $\frac{-i}{p^2-M^2}(g_{\mu\nu}-p_\mu p_\nu/p^2)$ plus $\xi$-dependent longitudinal part; in the unitary limit it becomes the Proca form $-i(g_{\mu\nu}-p_\mu p_\nu/M^2)/(p^2-M^2)$ with three polarisations. The physical count is $3\times3+2+1=12$, matching the symmetric-phase count $4\times2+4=12$; ghosts and Goldstones are unphysical. The parameter $\xi$ is not physical: the BRST charge is nilpotent and physical amplitudes are $\xi$-independent by the Slavnov–Taylor identity. There is no spin-half propagator, no Yukawa ghost, no colour ghost and no theta sector; the only topological object is the sphaleron.
""",
"the-chain-of-the-bosonic-electroweak-model-the-generating-functional-the-propagators-and-the-tree-level-amplitudes": r"""
The path integral is over four connections, one complex doublet and four ghost pairs, with sources for the gauge fields, scalar and ghosts; the connected functional is $W=-i\ln Z$ and the effective action is its Legendre transform $\Gamma$. The five propagator types are massive vector ($W^\pm,Z$), photon, Goldstone, ghost and scalar ($h$), with the photon massless, $W$ and $Z$ masses $gv/2$ and $\sqrt{g^2+g_{\mathrm Y}^2}v/2$, and the Goldstone/ghost masses $\xi M_{W,Z}^2$. Tree amplitudes come from the two triple and four quartic gauge vertices plus the $hVV$, $h^2VV$, $hhh$ and $hhhh$ vertices, with LSZ amputation. The principal amplitudes are $h\to W^+W^-$, $h\to ZZ$, $h\to hh$, $W^+W^-\to W^+W^-$, $ZZ\to ZZ$, $W^\pm\gamma\to W^\pm\gamma$ and $W^+W^-\to Z\gamma$; $h\to\gamma\gamma$ vanishes at tree level and arises only through a charged $W$ loop. The high-energy cancellation in vector scattering requires the Higgs exchange. All amplitudes are independent of the gauge parameter $\xi$ by BRST and Slavnov–Taylor. There is no spin-half line, no Yukawa vertex, no colour trace, no fermion-pair decay and no QCD correction in the path integral or the amplitudes.
""",
"the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes": r"""
The broken action gives five propagator types: massive vector ($W^\pm,Z$ with $M_W=gv/2$, $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$), photon (massless), Goldstone, ghost and physical Higgs ($m_h$). The six gauge vertices are two triples, $\gamma W^+W^-$ with $e$ and $ZW^+W^-$ with $g\cos\theta_W$ (ratio $\cot\theta_W$), and four quartics with coefficients $g^2$ for $W^+W^-W^+W^-$, $e^2$ for $W^+W^-AA$, $g^2\cos^2\theta_W$ for $W^+W^-ZZ$, and $eg\cos\theta_W$ for $W^+W^-AZ$, satisfying $c_{WWAA}c_{WWZZ}=c_{WWAZ}^2$. There is no three-$W$ vertex (charge conservation) and no neutral triple gauge vertex at tree level. The Higgs vertices have density coefficients $2M_W^2/v$ ($hW^+W^-$), $M_Z^2/v$ ($hZZ$), $M_W^2/v^2$ ($h^2W^+W^-$), $M_Z^2/(2v^2)$ ($h^2ZZ$), $-m_h^2/(2v)$ ($hhh$) and $-m_h^2/(8v^2)$ ($hhhh$), with the corresponding symmetry factors in the Feynman rules. The $h\gamma\gamma$ and $h\gamma Z$ vertices vanish at tree level. Ghost and Goldstone rules are determined by the gauge fixing and carry no new parameter. The tree amplitudes are the Higgs decays, Higgs self-couplings, vector scattering with the required unitarity cancellations, and vector–photon processes; there are no Yukawa, colour or mixing vertices.
""",
"the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms": r"""
The bosonic electroweak model is power-counting renormalisable: the connections and scalar have dimension one, the couplings $g,g_{\mathrm Y}$ are dimensionless, and the only divergent local operators are the five gauge-invariant dimension-four forms (two curvature squares, scalar kinetic, scalar mass, scalar quartic). After gauge fixing there are three $\mathrm{SU}(2)_L$ ghosts and one decoupled abelian ghost; the BRST charge is nilpotent and the Slavnov–Taylor identity $\mathcal S(\Gamma)=0$ constrains the counterterms to gauge-invariant dimension-four operators. The gauge anomaly sums are empty because there are no chiral spin-half fields, so the gauge symmetry is anomaly-free without a cancellation condition. The five counterterm coefficients reduce after field redefinitions to four physical parameter renormalisations: $g,g_{\mathrm Y}$ (or $e,\theta_W$) and $v,m_h$; wave-function, gauge-parameter and ghost renormalisations are unphysical and cancel from the $S$-matrix. There is no spin-half kinetic, Yukawa, fermion-mass, CKM, neutrino, colour, gluon or $\theta_{\mathrm{QCD}}$ counterterm. Scheme dependence is a finite redefinition of the four parameters; the one-loop pole coefficients are universal. The relation $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ and $\tan\theta_W=g_{\mathrm Y}/g$ is preserved by the counterterms.
"""
}

# Fix h^2ZZ Feynman rule factor
p = Path("articles_physics/the-bosonic-electroweak-feynman-rules-five-propagators-the-gauge-vertices-and-the-tree-amplitudes.md")
t = p.read_text()
old = r"| $h^2Z_\mu Z_\nu$ | $M_Z^2/(2v^2)$ | $i\,\delta_{\mu\nu}\,M_Z^2/v^2$ |"
new = r"| $h^2Z_\mu Z_\nu$ | $M_Z^2/(2v^2)$ | $i\,\delta_{\mu\nu}\,2M_Z^2/v^2$ |"
assert old in t
t = t.replace(old, new)
p.write_text(t)

for slug, extra in FULL.items():
    p = Path("articles_physics") / f"{slug}.md"
    t = p.read_text()
    marker = "## Standing" if "## Standing" in t else ("## Checks" if "## Checks" in t else "## Summary")
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    p.write_text(t)

for slug, extra in SIMP.items():
    p = Path("articles_physics_simplified") / f"{slug}_simplified.md"
    t = p.read_text()
    marker = "## Five-Sentence Summary"
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    t = t.rstrip() + "\n\n" + "The expanded full article also records the detailed field-by-field and operator-by-operator checks."
    p.write_text(t + "\n")
print("batch5 done")
