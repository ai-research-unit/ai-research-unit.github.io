# __The Field Equations of the Standard Model: Yang–Mills, Dirac and Klein–Gordon on Its Own Fields (simplified)__

----> <a href="../articles_physics/the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Standard Model adds no new field equation. Its twelve connections obey the Yang–Mills equation with the fermion and scalar currents, its twelve fermion species obey the Dirac equation with the Yukawa mass matrix, and its one Higgs doublet obeys the Klein–Gordon equation with the potential. The general derivations are the Generic Model's; the strong and electroweak articles are the instances.

**Symbols:** $A_{\imath}$ a connection; $G_{a},W_{a},B$ the three factors; $F_{\imath\jmath}$ the curvature; $D_{\imath}=\partial_{\imath}+i\kappa A_{\imath}$ the covariant derivative; $J_{\jmath}$ the total current; $\psi_{f}$ a fermion of species $f$; $M_{f}=y_{f}v/\sqrt2$ the Yukawa mass matrix at the vacuum; $H$ the Higgs doublet; $V=-\mu^{2}H^{\dagger}H+\lambda(H^{\dagger}H)^{2}$; $v$ the vacuum value; $m_{h}$ the Higgs mass.

Standing: a synthesis of the Generic Model's derivations and the Standard Model's content. It derives no equation and solves none; it states the three equations, the currents and the count.

## The Load-Bearing Ideas

### 1. Twelve connections, one Yang–Mills equation

The connection sector is $8+3+1=12$ fields. The four electroweak connections $W_{1},W_{2},W_{3},B$ are the ones that mix at the vacuum; the eight gluons $G_{a}$ are the ones that do not. Both obey

$$
\sum_{\imath}D_{\imath}F_{\imath\jmath}=J_{\jmath},
\qquad
F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}+i\kappa[A_{\imath},A_{\jmath}],
$$

with the coupling and the generator normalisation of the factor. The current is the fermion current plus the scalar current. For the strong factor it is $J_{\jmath,a}=g_{s}\bar q\mathbf{g}_{\jmath}T_{a}q$; for the electroweak factor it is the chiral fermion current plus $g(H^{\dagger}T_{a}D_{\jmath}H-(D_{\jmath}H)^{\dagger}T_{a}H)$ and the hypercharge analogue.

The scalar current is the part a pure gauge theory does not have. It is why the electroweak equation is not QCD with another group: the Higgs carries the quantum numbers, the vacuum gives it a background, and the connection acquires a mass. Acting on the equation with $D_{\jmath}$ and using the Bianchi identity gives $D_{\jmath}J_{\jmath}=0$; the conservation is the compatibility of the equation with the curvature identity, not a separate law.

### 2. Twelve fermions, one Dirac equation

There are six quarks and six leptons, twelve species in twenty-four fields once colour and the value are counted. Each species obeys

$$
(i\mathbf{g}_{\imath}D_{\imath}-M_{f})\psi_{f}=0,
$$

with $D_{\imath}$ carrying the gluon, weak and hypercharge connections in the representation of the field, and $M_{f}$ the Yukawa mass matrix at the vacuum, $M_{f}=y_{f}v/\sqrt2$. For the quarks the matrix is the one the CKM rotation diagonalises; for the leptons the one the PMNS rotation diagonalises.

The mass matrix is not an independent input. It is the Yukawa matrix evaluated at the vacuum, and the same object gives the $h\bar ff$ coupling. The chiral structure sits in the covariant derivative: the left-handed fields are $\mathrm{SU}(2)_L$ doublets, the right-handed fields singlets, and the mass term is the only place the two meet.

### 3. One doublet, one Klein–Gordon equation

The scalar sector is one complex doublet, four real components, obeying

$$
D_{\imath}D_{\imath}H+\frac{\partial V}{\partial H^{\dagger}}=0,
\qquad
V(H)=-\mu^{2}H^{\dagger}H+\lambda(H^{\dagger}H)^{2}.
$$

In the unbroken phase the minimum is at the origin and the four components are degenerate. In the broken phase the minimum is at $H^{\dagger}H=v^{2}/2$, three components are eaten by the $W$ and $Z$, and the fourth is the physical Higgs with $m_{h}^{2}=2\lambda v^{2}$. The scalar equation is the only one with a background: it determines the vacuum, which is why the Standard Model's scale enters here.

### 4. The coupled system and the count

The three equations are one system. The connection equation has the fermion and scalar currents; the fermion equation has the connections in $D_{\imath}$ and the scalar in $M_{f}$; the scalar equation has the connections in $D_{\imath}$ and its own potential. No equation closes on its own.

The count is twelve connections, twelve fermion species and one doublet. After the Gauss law the connections have two polarisations each; the fermions have two spin states each; the scalar has one physical state after the three Goldstones are eaten. The connection equation is degenerate along the gauge orbit, so a gauge fixing and ghosts are required before the propagator exists. The field equations are gauge invariant; the propagators are not.

### 5. The sector instances add content, not equations

The strong and electroweak field equations are the same equation read on different factors and currents. The strong instances add confinement, the topological solutions and the axion; the electroweak instances add mass generation, mixing and the Goldstone equivalence theorem. Neither adds a new field equation.

## Five-Sentence Summary

1. The Standard Model's field equations are the Generic Model's equations applied to its own fields: twelve connections, twelve fermions and one scalar doublet.
2. The connections obey the Yang–Mills equation with the fermion and scalar currents; the scalar current is the term a pure gauge theory lacks and the reason the electroweak connections acquire mass.
3. The fermions obey the Dirac equation with the Yukawa mass matrix $M_{f}=y_{f}v/\sqrt2$, so the masses and the $h\bar ff$ couplings are one object.
4. The Higgs doublet obeys the Klein–Gordon equation with $V=-\mu^{2}H^{\dagger}H+\lambda(H^{\dagger}H)^{2}$; the broken minimum gives three eaten Goldstones and $m_{h}^{2}=2\lambda v^{2}$.
5. The equations are coupled, gauge invariant and degenerate along the gauge orbit; the strong and electroweak articles are instances, not new equations.

## One-Sentence Version

The Standard Model is one Yang–Mills equation on twelve connections, one Dirac equation on twelve fermions with the Yukawa mass matrix, and one Klein–Gordon equation on the Higgs doublet — the Generic Model's equations read on the Standard Model's content.

## What This Simplification Omits

- The introduction's count and reading order, the full current displays, the covariant-conservation derivation, the chiral-structure details, the tadpole condition, the gauge-fixing discussion, the checks, the notation table and the further reading.
