# __The QCD Feynman Rules: Four Vertices, Three Propagators, and the Tree Amplitudes (simplified)__

----> <a href="../articles_physics/the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every number this category computes comes from three propagators and four vertices. The signs matter: a reader who imports the quark–gluon vertex from the opposite convention gets every interference term wrong and every squared amplitude right.

**The convention.** Momenta incoming; $D_{\imath}=\partial_{\imath}-ig_sG_{a,\imath}T_a$; the quark–gluon vertex is $-ig_s\varepsilon_{\imath}\mathbf{g}_{\imath} T_{a,ij}$.

## The Load-Bearing Ideas

### 1. Three propagators

| Line | Factor |
|---|---|
| Gluon | $\dfrac{-i\delta_{ab}}{k^2+i\epsilon}\big[\delta_{\imath\jmath}-(1-\zeta)\dfrac{k_{\imath} k_{\jmath}}{k^2}\big]$ |
| Quark | $\dfrac{i(m_f-\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} k_{\imath})_{ij}}{k^2-m_f^2+i\epsilon}$ |
| Ghost | $\dfrac{i\delta_{ab}}{k^2+i\epsilon}$ |

### 2. Four vertices
Quark–gluon ($T_{a,ij}$); three-gluon ($g_sf_{abc}$); four-gluon ($-ig_s^2$, structure-constant combination); ghost–gluon ($-g_sf_{abc}$). The three-gluon rule carries no explicit $i$ because its single derivative supplies one in momentum space; the four-gluon rule has none to supply and keeps it. Flipping $g_s\to-g_s$ flips the odd vertices and leaves the even ones alone.

### 3. Three colour factors
$C_F=\tfrac43$, $C_A=3$, $T_R=\tfrac12$, with $\mathrm{tr}(T_aT_b)=\tfrac12\delta_{ab}$. The ratio is $C_A/C_F=2N_c^2/(N_c^2-1)=\tfrac94$ at $N_c=3$, tending to $2$ as $N_c\to\infty$, and a ratio above one is what makes antiscreening win.

### 4. Four tree processes and their crossings
$q\bar q\to q\bar q$, $qg\to qg$, $q\bar q\to gg$, $gg\to gg$ — the last with a contact term fixed by gauge invariance.

### 5. The infrared structure
Soft and collinear divergences cancel between real emission and virtual correction only for infrared-safe observables. A jet is the operational answer. A differential cross section at fixed parton number is not finite — the perturbative shadow of confinement.

### 6. The propagators, with denominators
Gluon $\Delta_{ab,\imath\jmath}$ with a transverse projector and the gauge parameter; quark $i\delta_{ij}/(\mathbf{g}_{\imath} k_{\imath}-m_f)$; ghost $i\delta_{ab}/k^2$. The colour factors are $\delta_{ab}$ and $\delta_{ij}$: the quadratic part is colour-diagonal.

### 7. The four-gluon vertex, in two colour structures
Three pairings minus one linear combination leaves two independent structures; in the trace basis they are the planar and the $1/N_c$ terms. The vertex has no derivative because the curvature's commutator has none.

### 8. The colour-flow basis
Structure constants versus traces of generators, related by Fierz. In the trace basis a planar diagram is a single trace and the non-planar ones carry $1/N_c$; the antisymmetric $gg\to gg$ channel cancels by the Jacobi identity.

### 9. Two squared amplitudes
For $q\bar q\to q'\bar q'$ the colour factor is $\tfrac49=C_F^2/4$; for $gg\to gg$ it is $\tfrac92$ from $C_A^2/2$. The ratio of about ten is why a hadron collider is a gluon collider at high energy.

### 10. Where the rules come from
Propagators from the quadratic part, four vertices from the density's four pieces plus the ghost's, colour factors from the traces. Nothing is added by hand, and the $i\epsilon$ and the $\zeta$ are the promotion's.

### 11. What the rules inherit
Three Casimirs and the trace normalisation; the ratios $C_A/C_F=9/4$ and $T_R/C_F=3/8$ are the numbers worth remembering. The spinor structure is the algebra's and is the same as the electromagnetic one.

## The One-Line Version
Three propagators, four vertices, three colour factors, four processes, and one rule: a cross section exists only for an observable that does not resolve soft or collinear radiation. And the tables are forced: three propagators from the quadratic part, four vertices from the density's pieces, and every colour factor a product of two traces.
