# __The Quantum Apparatus of the Electroweak Particular Cases: Five Propagators, Four Ghost Pairs and One Parameter (simplified)__


----> <a href="../articles_physics/the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every worked electroweak article in this category uses one borrowed apparatus — five propagator types, four ghost pairs, and the single $R_\xi$ parameter $\zeta$ — with the Goldstone equivalence theorem as the physical statement, and the inventory is a count of the parent article's construction, not a second construction.

**Symbols:** $p^{2}\equiv-\sum_{\imath} p_{\imath} p_{\imath}$ the positive momentum invariant ($M^2$ on shell); $P_{\imath\jmath}=\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/p^{2}$ the transverse projector and $L_{\imath\jmath}=-p_{\imath} p_{\jmath}/p^{2}$ the longitudinal one; $\zeta$ the gauge parameter; $\xi_a$ ($a=1,2$) and $\xi_0$ the charged and neutral Goldstones; $c_\pm,c_{Z},c_{A}$ the ghost pairs; $M_W,M_Z,M_H$ the masses. Scope: the theory below $M_{\mathrm{VR}}$ in the basis $(W_1,W_2,W_3,B)$ rotated to $(W_{\pm},Z,A)$, with the doublet's three Goldstones and the Higgs. The fermion propagators belong to the matter sector and are not part of this gauge-and-scalar count.

## The Load-Bearing Ideas

### 1. One formula covers the whole family

$$
D_{\imath\jmath}(p)=\frac{P_{\imath\jmath}}{p^{2}-M^{2}}+\frac{\zeta\,L_{\imath\jmath}}{p^{2}-\zeta M^{2}} .
$$

The five types are simply the five fields this formula covers:

| field | propagator | pole |
|---|---|---|
| massive vector | $\dfrac{P_{\imath\jmath}}{p^{2}-M^{2}}+\dfrac{\zeta L_{\imath\jmath}}{p^{2}-\zeta M^{2}}$ | $p^{2}=M^{2}$, $p^{2}=\zeta M^{2}$ |
| photon | $\dfrac{P_{\imath\jmath}}{p^{2}}+\dfrac{\zeta_A L_{\imath\jmath}}{p^{2}}$ | $p^{2}=0$ only |
| Goldstone | $\dfrac{1}{p^{2}-\zeta M^{2}}$ | $p^{2}=\zeta M^{2}$ |
| ghost | $\dfrac{1}{p^{2}-\zeta M^{2}}$ | $p^{2}=\zeta M^{2}$ |
| physical scalar | $\dfrac{1}{p^{2}-M_H^{2}}$ | $p^{2}=M_H^{2}$ |

The massive vector type is realised three times ($W_{+}$, $W_{-}$, $Z$), the photon once, the Goldstone three times (two charged, one neutral), the ghost four times (two charged, one neutral, one photonic), the physical scalar once. The physical count is $12$: three massive vectors at three polarisations each, the photon at two, the Higgs at one — the three Goldstones and four ghosts are unphysical and contribute nothing.

The photon is the $M=0$ case of the same formula: its longitudinal term is $\zeta_A L_{\imath\jmath}/p^{2}$ and the pole at $p^{2}=0$ is the only one, because it has no mass to make a $\zeta$-pole. The transverse residue at $p^{2}=M^2$ is $P_{\imath\jmath}$ and carries no $\zeta$; the longitudinal pole at $p^{2}=\zeta M^2$ is the unphysical one.

### 2. Four functionals, four ghost pairs, and the one electroweak addition

The ghost sector is the Faddeev–Popov determinant of four functionals: $G_a=\partial\!\cdot\!W_a-\zeta M_W\xi_a$ for $a=1,2$, $G_{Z}=\partial\!\cdot\!Z-\zeta M_Z\xi_0$, and $G_{A}=\partial\!\cdot\!A$ — four functionals, hence four parameters if weighted independently, or one if a common $\zeta$ is used.

The $-\zeta M\xi$ insertion is the one addition the electroweak theory makes to the Yang–Mills functional. The ghosts are four pairs, $c_\pm$ with multiplicity two, $c_{Z}$ with multiplicity one, $c_{A}$ with multiplicity one, and their masses follow the Goldstones: $\zeta M_W^2$ for the charged pair, $\zeta M_Z^2$ for the neutral, and $0$ for the photon's ghost — that zero being the statement that $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken.

The relative minus of a closed ghost loop is the measure's, not the propagator's; ghost number is $+1$ for $c$ and $-1$ for $\bar{c}$, and the ghost fields live in the Grassmann envelope $\mathbb{B}\otimes\Lambda$, not in $\mathbb{B}$ itself.

### 3. The one parameter is a coordinate, and its three limits are why the family is used

$\zeta$ is not a physical parameter, but it is renormalised: three things move with it — the Goldstone mass, the ghost mass, and the position of the longitudinal pole — and none of them appears in an $S$-matrix element, so a calculation that quotes one of them as a result has quoted a coordinate.

The three standard limits: at $\zeta=1$ the propagator is diagonal in the Lorentz indices, the Goldstone and ghost have mass $M$, and the cancellation is between fields of equal mass — the Feynman–'t Hooft condition. At $\zeta=0$ the longitudinal term is absent, the Goldstone and ghost become massless and their poles move to $p^{2}=0$ — the Landau condition, the best representative for ultraviolet questions. At $\zeta\to\infty$ the vector propagator tends to the Proca form and the Goldstone and ghost masses diverge and decouple — the unitary condition, exact for tree-level questions about the physical spectrum and wrong for loops.

The unitary limit is exact because $p_{\imath} p_{\jmath}=-p^{2} L_{\imath\jmath}$, and the deviation at finite $\zeta$ is $p^{2} L_{\imath\jmath}/(M^2(p^{2}-\zeta M^2))$, of order $1/\zeta$ and not of order of the off-shellness — so the Proca propagator is the $\zeta\to\infty$ limit and not a separate object.

### 4. The Goldstone equivalence theorem is the physical statement

At high energy an external longitudinal $W$ or $Z$ is equivalent to the corresponding Goldstone, up to corrections of order $M/E$; this is why the Goldstones can be counted as degrees of freedom without being observed.

The $\zeta$-pole is shared by the Goldstone and the ghost at $p^{2}=\zeta M^2$, and at $\zeta=1$ all three poles coincide with the physical one — the structural reason the $\zeta$-dependent parts cancel in loops, a statement about pole positions rather than about diagrams.

The theorem is not a new vertex: it is a relation between amplitudes, holding because the longitudinal polarisation vector grows with energy while the Goldstone coupling does not, and it is the reason the table's unphysical entries are allowed to exist.

### 5. What the count does not do

It does not re-derive the fixing: the Faddeev–Popov identity, the ghost action and the $R_\xi$ propagator are the parent article's, and this section counts them. It does not add a sixth propagator type: the fermions are the matter sector's and a "fermion propagator" would be a different sector's line, not a sixth gauge-and-scalar type. It does not make $\zeta$ physical: the spectrum is the same at every $\zeta$, and the $\zeta$-pole is not promoted to a particle. And the inventory is not a second derivation — it is the place the later articles cite.

## Five-Sentence Summary

1. One formula, a transverse part $P/(p^{2}-M^2)$ plus a longitudinal part $\zeta L/(p^{2}-\zeta M^2)$, covers all five propagator types: massive vector, photon, Goldstone, ghost and physical scalar.
2. The types are realised as three massive vectors, one photon, three Goldstones, four ghosts and one scalar, giving a physical count of $12$.
3. Four Faddeev–Popov functionals give four ghost pairs whose masses follow the Goldstones, $\zeta M_W^2$, $\zeta M_Z^2$ and $0$, the zero being the unbroken electromagnetic group.
4. $\zeta$ is a coordinate, not a parameter, with three limits — Feynman–'t Hooft at $\zeta=1$, Landau at $\zeta=0$, unitary at $\zeta\to\infty$, where the Proca form is recovered exactly up to corrections of order $1/\zeta$.
5. The Goldstone equivalence theorem, with corrections of order $M/E$, is the physical statement that makes the unphysical entries permissible, and the whole inventory is borrowed rather than re-derived.

## One-Sentence Version

The electroweak apparatus is five propagator types, four ghost pairs and the one coordinate $\zeta$ — the spectral content of the Goldstone equivalence theorem — and this article counts it once so the category's worked articles can cite a single place.

## What This Simplification Omits

- The introduction's two framing statements and the position note, the checks list, the summary, the notation table and the further reading.

Kept: the claim and scope with the excluded fermion lines; the symbol list; the master propagator formula; the full five-row table with poles; the multiplicity of each type and the count of $12$; the photon as the $M=0$ case with its single pole and $\zeta$-free transverse residue; the four functionals with the $-\zeta M\xi$ insertion; the four ghost pairs with their three masses and the meaning of the zero; the ghost-number and Grassmann remarks; the $\zeta$ coordinate argument; all three limits; the $1/\zeta$ deviation and $p_{\imath} p_{\jmath}=-p^{2} L_{\imath\jmath}$; the equivalence theorem with $M/E$; the shared pole and the $\zeta=1$ coincidence; the "not a new vertex" statement; and the three things the count does not do.
