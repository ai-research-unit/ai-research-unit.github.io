# __The QCD+QED Feynman Rules: Three Propagators, the Quark-Gluon and Quark-Photon Vertices and the Tree Amplitudes (simplified)__

----> <a href="../articles_physics/the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** QCD+QED has three physical propagators (gluon, photon, fermion), vertices for quark–gluon and fermion–photon coupling, cubic/quartic gluon vertices and one ghost–gluon vertex, with no photon self-vertex and no mixed photon–gluon vertex.

## The Load-Bearing Ideas

### 1. Propagators
Gluon ($\xi$ gauge):
$$
D_{ab,\imath\jmath}(k)=\frac{-i\delta_{ab}}{k^2+i0}\left(g_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^2}\right).
$$
Photon ($\zeta$ gauge):
$$
D_{\imath\jmath}(k)=\frac{-i}{k^2+i0}\left(g_{\imath\jmath}-(1-\zeta)\frac{k_{\imath} k_{\jmath}}{k^2}\right).
$$
Fermion, quark flavour $f$ colour $ij$:
$$
S_{f,ij}(p)=\frac{i(\mathbf{g}_{\imath} p_{\imath}+m_f)\delta_{ij}}{p^2-m_f^2+i0},
$$
and the same for a charged lepton without colour indices. Ghost propagator: $i\delta_{ab}/(k^2+i0)$.

### 2. Vertices
| Vertex | Rule |
|---|---|
| quark–gluon | $-i g_s\mathbf{g}_{\imath} T_{a,ij}$ |
| quark–photon | $-i e\mathbf{g}_{\imath} Q_f\delta_{ij}$ |
| charged-lepton–photon | $-i e\mathbf{g}_{\imath} Q_\alpha$ |
| three-gluon | $g_s f_{abc}\big[(p_1-p_2)_\rho\delta_{\imath\jmath}+\mathrm{cyc}\big]$ |
| four-gluon | $\propto g_s^2$ with three $ff$ pairings |
| ghost–gluon | $-g_s f_{abc}p_{\imath}$ |

**Absent vertices:** three-photon, four-photon, any mixed photon–gluon, any scalar or weak vertex, any four-fermion vertex.

### 3. Colour and charge factorisation
Every amplitude splits into a colour factor from $T_{a}$ and $f_{abc}$ times a charge factor from $Q_\psi$ and $e$. A quark loop with two gluons gives $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$; one photon plus one gluon gives $\mathrm{Tr}(T_{a})=0$, matching the absence of a mixed two-gluon–photon local vertex. Diagrams with $n_\gamma$ photons and $n_g$ gluons scale as $e^{n_\gamma}g_s^{n_g}$ times charges and colour tensors.

### 4. Tree amplitudes
- $q\bar q\to\gamma$: $\mathcal M=i(-ieQ_f)\sum_{\imath}\varepsilon_{\imath}\bar v\mathbf{g}_{\imath} u\,\epsilon_{\imath}$, colour $\delta_{ij}$.
- $q\bar q\to g$: $\mathcal M=-ig_sT_{a,ij}\sum_{\imath}\varepsilon_{\imath}\bar v\mathbf{g}_{\imath} u\,\epsilon_{a,\imath}^{*}$.
- $q\bar q\to g\gamma$: two quark-exchange diagrams in $t,u$ channels, amplitude $\propto g_s eQ_fT_{a,ij}$, colour-summed squared coefficient $\mathrm{Tr}(T_{a}T_{a})/N_c=C_F=\tfrac43$.
- $q_fq_{f'}\to q_fq_{f'}$: $t$-channel gluon and photon exchanges add coherently; gluon term has $T_{a,i'i}T_{a,j'j}$, photon term has $\delta_{i'i}\delta_{j'j}Q_fQ_{f'}$.
- $e_{-}\mu_{-}\to e_{-}\mu_{-}$: photon exchange only, since leptons are colour singlets.
- $qg\to qg$ and $q\gamma\to q\gamma$: $s$ and $u$ quark-exchange diagrams, with colour factors $(T_{a}T_{b})_{ij}$ and $(T_{b}T_{a})_{ij}$ in the QCD case.

No tree amplitude contains weak, scalar, neutrino or CKM content.

### 5. Loop signs and bookkeeping
Closed fermion loops get a factor $-1$ and a colour trace; ghost loops also get $-1$ and an adjoint trace. Each vertex carries momentum conservation; external indices are kept, internal colour/flavour summed.


### 6. Additional review points
- There are three propagator types: gluon, photon, and Dirac for each of the nine species.
- Vertices are quark–gluon with $g_sT_{a}$, quark–photon with $eQ_f$, lepton–photon with $eQ_\alpha$, three-gluon with $g_s f_{abc}$, four-gluon with $g_s^2$, and ghost–gluon.
- There is no photon self-vertex, no mixed photon–gluon vertex, and no lepton–gluon vertex.
- Relative signs in gauge amplitudes are fixed by ghost contributions and in fermion amplitudes by Fermi statistics.
- Setting one coupling to zero reduces the rules to the corresponding QCD or QED parent.

### Why this article is longer than a bare definition

The full article writes the propagators, all vertex factors, the colour and momentum tensors, and the sign rules, and explains how the tree amplitudes are assembled and how they reduce to the parent limits.


### 7. Key checks and limits

**Derivation snapshot.** The gluon propagator is $(-i)\delta_{ab}[g_{\imath\jmath}-(1-\zeta)k_{\imath} k_{\jmath}/k^2]/(k^2+i\epsilon)$ in a covariant gauge; the photon propagator is $(-i)\delta_{\imath\jmath}[g_{\imath\jmath}-(1-\xi)k_{\imath} k_{\jmath}/k^2]/(k^2+i\epsilon)$; the fermion propagator is $i\bigl(i\sum_{\imath} p_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m\bigr)/(p^2-m^2+i\epsilon)$ for each of the nine species. The quark–gluon vertex is $ig_s\mathbf{g}_{\imath} T_{a}$ (sign fixed by $D_{\imath}=\partial_{\imath}-ig_sG$), the quark–photon vertex is $ieQ_f\mathbf{g}_{\imath}$, and the lepton–photon vertex is $ieQ_\alpha\mathbf{g}_{\imath}$.

**Counting check.** The propagator list has one gluon, one photon, and one Dirac propagator per species. The interaction list has quark–gluon, quark–photon, lepton–photon, three-gluon, four-gluon, and ghost–gluon vertices; no photon self-vertex or mixed gauge vertex appears.

**Limit check.** Set the photon coupling to zero: the photon propagator and photon vertices decouple, leaving the QCD rules. Set the colour coupling to zero: the gluon propagator and coloured vertices decouple, leaving the QED rules; ghost vertices vanish.


**Place in the category.** The rules derive from The Complete Lagrangian Density and are used in The Tree Amplitudes, The One-Loop Coefficient, and The Mixed One-Loop Contributions. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The QCD+QED Feynman rules have three physical propagators: gluon, photon and fermion, plus the colour ghost propagator. The interaction vertices are the quark–gluon, quark–photon and lepton–photon vertices, the cubic and quartic gluon vertices, and the ghost–gluon vertex. Photon self-vertices and mixed photon–gluon vertices are absent. Tree amplitudes factorise into colour factors from the Gell-Mann algebra and charge factors from the fermion charges and couplings. No weak, scalar, neutrino or CKM content enters any rule.

## The One-Sentence Version
The rules are three propagators, the quark–gluon and fermion–photon vertices, the cubic and quartic gluon vertices, and one ghost–gluon vertex, with no photon self- or mixed vertex.

## What This Simplification Omits
The derivation of each rule from the action, the explicit four-gluon contraction, the detailed amplitude algebra and the symmetry-factor discussion are compressed. The full article states the complete vertex list, the tree amplitudes and the check inventory.
