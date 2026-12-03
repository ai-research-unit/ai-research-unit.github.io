# __The QCD Feynman Rules: Four Vertices, Three Propagators, and the Tree Amplitudes (simplified)__

----> <a href="../articles_physics/the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every number this category computes comes from three propagators and four vertices. The signs matter: a reader who imports the quark–gluon vertex from the opposite convention gets every interference term wrong and every squared amplitude right.

**The convention.** Momenta incoming; $D_\imath=\partial_\imath-ig_sG_{a,\imath}T_a$; the quark–gluon vertex is $-ig_s\varepsilon_\imath\gamma_\imath T_{a,ij}$.

## The Load-Bearing Ideas

### 1. Three propagators

| Line | Factor |
|---|---|
| Gluon | $\dfrac{-i\delta_{ab}}{k^2+i\epsilon}\big[\delta_{\imath\jmath}-(1-\zeta)\dfrac{k_\imath k_\jmath}{k^2}\big]$ |
| Quark | $\dfrac{i(m_f-\sum_\imath\varepsilon_\imath\gamma_\imath k_\imath)_{ij}}{k^2-m_f^2+i\epsilon}$ |
| Ghost | $\dfrac{i\delta_{ab}}{k^2+i\epsilon}$ |

### 2. Four vertices
Quark–gluon ($T_{a,ij}$); three-gluon ($g_sf_{abc}$); four-gluon ($-ig_s^2$, structure-constant combination); ghost–gluon ($-g_sf_{abc}$). The three-gluon rule carries no explicit $i$ because its single derivative supplies one in momentum space; the four-gluon rule has none to supply and keeps it. Flipping $g_s\to-g_s$ flips the odd vertices and leaves the even ones alone.

### 3. Three colour factors
$C_F=\tfrac43$, $C_A=3$, $T_R=\tfrac12$, with $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$. The ratio is $C_A/C_F=2N_c^2/(N_c^2-1)=\tfrac94$ at $N_c=3$, tending to $2$ as $N_c\to\infty$, and a ratio above one is what makes antiscreening win.

### 4. Four tree processes and their crossings
$q\bar q\to q\bar q$, $qg\to qg$, $q\bar q\to gg$, $gg\to gg$ — the last with a contact term fixed by gauge invariance.

### 5. The infrared structure
Soft and collinear divergences cancel between real emission and virtual correction only for infrared-safe observables. A jet is the operational answer. A differential cross section at fixed parton number is not finite — the perturbative shadow of confinement.

## The One-Line Version
Three propagators, four vertices, three colour factors, four processes, and one rule: a cross section exists only for an observable that does not resolve soft or collinear radiation.
