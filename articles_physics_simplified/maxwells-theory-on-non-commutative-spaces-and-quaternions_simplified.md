# __Maxwell's Theory on Non-Commutative Spaces and Quaternions (simplified)__

----> <a href="../articles_physics/maxwells-theory-on-non-commutative-spaces-and-quaternions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Re-deriving Maxwell's theory on an arena whose coordinates do not commute, $[x_{\imath},x_{\jmath}]=i\kappa_{\imath\jmath}$, turns the vacuum into a non-linear medium whose corrections are quadratic in the fields — the plane wave still solves the equations exactly, but electric–magnetic duality is broken, the symmetric energy–momentum tensor is not conserved, and the classical trace no longer vanishes.

**Symbols:** $\kappa_{\imath\jmath}$ a constant antisymmetric tensor of dimension $\Lambda_{NC}^{-2}$, with $\kappa_{\imath\jmath}=\epsilon_{\imath\jmath}/\Lambda_{NC}^2$ and $\epsilon_{\imath\jmath}$ dimensionless; $\Lambda_{NC}\ge8.17\times10^{-15}$ the quoted bound; $\star$ the Moyal product; $A_{\imath}$ the potential, $F_{\imath\jmath}=\partial A_{\jmath}/\partial x_{\imath}-\partial A_{\imath}/\partial x_{\jmath}-ie[A_{\imath},A_{\jmath}]_M$ the field tensor with the Moyal bracket $[\cdot,\cdot]_M$; $\vec E$, $\vec B$ the fields, $\vec D=\vec E+\vec d$ the displacement and $\vec H=\vec B+\vec h$ the magnetic field with $\vec d$, $\vec h$ the quadratic corrections; $\kappa_i=\frac12\epsilon_{\imath\jmath\ell}\kappa_{j\imath}$ the vector background with $\kappa_{i4}=0$; $\mathcal E$ the energy density, $\vec P=\vec E\times\vec H$ the momentum density; $T_{\mathrm{can}}$ the canonical and $T_{\mathrm{sym}}$ the metric-variation tensor; $\vec v=\vec E+i\vec B$ the Riemann–Silberstein vector.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The arena, and what "non-commutative" means here

The coordinates obey $[x_{\imath},x_{\jmath}]=i\kappa_{\imath\jmath}$ with $\kappa_{\imath\jmath}$ constant and antisymmetric, normalized as $\kappa_{\imath\jmath}=\epsilon_{\imath\jmath}/\Lambda_{NC}^2$; momentum commutes in the ordinary way, and the field product is deformed by the Moyal product $A(x)\star B(x)=\exp(\frac i2\kappa_{\imath\jmath}\partial_{x_{\imath}}\partial_{y_{\jmath}})A(x)B(y)|_{y=x}$, which is associative. Two facts about the star product matter: the quadratic (kinetic) terms of an action are unchanged, because the $\kappa$-correction is a total derivative at second order, and the theories are non-local, because the shift $\tilde q_i=x_i+\pi\kappa_{ij}p_j$ that removes the coordinate commutator is derivative-dependent. This is not the non-commutativity of the quaternion algebra: here the coordinates fail to commute, and the deformation is Moyal, with $\kappa_{\imath\jmath}$ a fixed background — not the Clifford-valued-coordinate C-space programme. The Seiberg–Witten expansion at first order, $A_{\imath}\to A_{\imath}-\frac12\kappa_{\alpha\beta}A_\alpha(\partial A_{\imath}/\partial x_\beta+F_{\beta\imath})$ and $F_{\imath\jmath}\to F_{\imath\jmath}+\kappa_{\alpha\beta}F_{\imath\alpha}F_{\jmath\beta}-\kappa_{\alpha\beta}A_\alpha\partial F_{\imath\jmath}/\partial x_\beta$, is where the non-linearity is born: the quadratic term of $F_{\imath\jmath}$ is its source.

### 2. The deformed vacuum is a non-linear medium

The action $S=-\frac14\int d^4r\,F_{\imath\jmath}\star F_{\imath\jmath}$, expanded to first order in $\kappa$, gives $\mathcal L=-\frac14F_{\imath\jmath}^2+\frac18\kappa_{\alpha\beta}F_{\alpha\beta}F_{\imath\jmath}^2-\frac12\kappa_{\alpha\beta}F_{\imath\alpha}F_{\jmath\beta}F_{\imath\jmath}+O(\kappa^2)+\sum_{\imath} A_{\imath} J_{\imath}$, equivalently $\mathcal L=\frac12(\vec E^2-\vec B^2)[1+\vec\kappa\cdot\vec B]-(\vec\kappa\cdot\vec E)(\vec E\cdot\vec B)+O(\kappa^2)+\sum_{\imath} A_{\imath} J_{\imath}$ with $E_i=iF_{i4}$ and $B_i=\epsilon_{\imath\jmath\ell}F_{j\imath}$. The two forms are the same quantity — the $\kappa$-part of the four-index expression reproduces the three-vector expression identically. The field equations keep the familiar matter form $\partial\vec D/\partial r_t^{\prime}-\operatorname{rot}\vec H=-\vec J$, $\operatorname{div}\vec D=\rho$, with the source-free pair $\partial\vec B/\partial r_t^{\prime}+\operatorname{rot}\vec E=0$, $\operatorname{div}\vec B=0$, but the constitutive relations are no longer linear: $\vec D=\vec E+\vec d$ with $\vec d=(\vec\kappa\cdot\vec B)\vec E-(\vec\kappa\cdot\vec E)\vec B-(\vec E\cdot\vec B)\vec\kappa$, and $\vec H=\vec B+\vec h$ with $\vec h=(\vec\kappa\cdot\vec B)\vec B+(\vec\kappa\cdot\vec E)\vec E-\frac12(\vec E^2-\vec B^2)\vec\kappa$. This is the paper's central structural result: at small $\vec\kappa$ the displacement and the magnetic field are "$(\text{linear})+\kappa\,(\text{quadratic in the fields})$", so the deformed vacuum is a medium whose response is quadratic — to be contrasted with the corpus's linear medium, where $D=\epsilon E$ and $B=\mu H$ with only $c=1/\sqrt{\epsilon\mu}$ and $Z=\sqrt{\mu/\epsilon}$.

### 3. Plane waves survive the non-linearity

Eliminating $\vec D$ and $\vec H$ gives the second-order equations $\Delta_\Phi\vec B-\partial^2\vec B/\partial{r_t^{\prime}}^2+\Delta_\Phi\vec h-\operatorname{grad}\operatorname{div}\vec h+\partial\operatorname{rot}\vec d/\partial r_t^{\prime}=-\operatorname{rot}\vec J$ and the companion for $\vec E$; the time derivative in front of the two rotation terms is what makes the deformed terms cancel for a plane wave and is easily lost. With $\vec E=\vec E_0\exp(2\pi i\nu_{\Phi,\imath}x_{\imath})$ and $\vec B=(\vec u\times\vec E_0)\exp(2\pi i\nu_{\Phi,\imath}x_{\imath})$, $\vec u=2\pi\vec\nu_\Phi/|2\pi\vec\nu_\Phi|$, the non-linear terms cancel and the plane wave solves the deformed equations exactly as it solves the linear ones. The honest reading is that the plane-wave solution is exact and any deviation from $c$ is a computable consequence of a specified deformation, not a new free parameter — and "plane wave" therefore does not imply a linear theory.

### 4. Duality is broken

In the commutative theory the free equations are invariant under $\vec E\mapsto\vec E\cos\alpha+\vec B\sin\alpha$, $\vec B\mapsto\vec B\cos\alpha-\vec E\sin\alpha$, equivalently $\vec N\mapsto\exp(-i\theta_{\mathrm{dua}})\vec N$ with $\vec N=\vec E+ic\vec B$. On the deformed arena this fails: the deformation enters the Lagrangian only through the two scalars $\vec\kappa\cdot\vec B$ and $\vec\kappa\cdot\vec E$ multiplying the two invariants, and under the rotation those scalars do not transform into one another, so the rotated Lagrangian is not the original one. The $\vec\kappa$-terms are odd under $CP$ — the source's first structural remark — and the breaking of duality is immediate from the invariants.

### 5. Two stress tensors, only one of them conserved

| tensor | conserved | symmetric | trace |
| --- | --- | --- | --- |
| canonical, $T_{\mathrm{can},\imath\jmath}=(\partial A_\alpha/\partial x_{\jmath})\partial\mathcal L/\partial(\partial A_\alpha/\partial x_{\imath})-\delta_{\imath\jmath}\mathcal L$ | yes, $\partial T_{\mathrm{can},\imath\jmath}/\partial x_{\imath}=0$ | no, in spatial and in mixed components | $(\vec\kappa\cdot\vec B)(\vec E^2-\vec B^2)-2(\vec\kappa\cdot\vec E)(\vec E\cdot\vec B)$ |
| symmetric, from varying the action with respect to the metric | no, because the action is not a Lorentz scalar | yes by construction | exactly twice the canonical trace |

The Poynting theorem keeps its shape, $\partial\mathcal E/\partial r_t^{\prime}=-(\vec J\cdot\vec E)-\operatorname{div}\vec P$ with $\vec P=\vec E\times\vec H$, so with $\vec J=0$ the four-vector $(\vec P,i\mathcal E)$ is conserved, but the densities are deformed: $\mathcal E=\frac{\vec E^2+\vec B^2}{2}[1+\vec\kappa\cdot\vec B]-(\vec E\cdot\vec B)(\vec\kappa\cdot\vec E)$ and $\vec P=[1+\vec\kappa\cdot\vec B](\vec E\times\vec B)+\frac12(\vec B^2-\vec E^2)(\vec E\times\vec\kappa)$. The canonical tensor is made invariant by adding $\Lambda_{\imath\jmath}=-(\partial A_{\jmath}/\partial x_\alpha)\partial\mathcal L/\partial(\partial A_\alpha/\partial x_{\imath})$, which is conserved because the derivative tensor is antisymmetric; the symmetric tensor fails because $\kappa_{\imath\jmath}$ is a fixed background, so the expression only looks covariant and the metric variation does not preserve the conservation law. The mixed components are also non-symmetric: $T_{44}=\mathcal E$, $T_{m4}=-iP_m$, but $T_{4m}=-i\epsilon_{mn\imath}\{E_nB_{\imath}[1+\vec\kappa\cdot\vec B]+(\vec E\cdot\vec B)B_n\kappa_{\imath}\}$, and $T_{4m}-T_{m4}=-i[(\vec E\cdot\vec B)(\vec B\times\vec\kappa)+\frac12(\vec E^2-\vec B^2)(\vec E\times\vec\kappa)]$, proportional to the two invariants contracted with the background and hence vanishing at $\vec\kappa=0$ and on null fields. The energy density exists at all only because $\vec E\cdot\delta\vec D+\vec H\cdot\delta\vec B$ is exact — an integrability condition holding because $\vec D$ and $\vec H$ are field-derivatives of a Lagrangian, a statement about variational non-linear media generally and not about non-commutativity.

### 6. The classical trace, and the boundary rules

Both tensors have non-zero trace, built from the corpus's two invariants contracted with $\vec\kappa$, so the trace vanishes whenever both invariants vanish — as it does for any null field — and the source reads the non-zero trace as a classical trace anomaly reflecting the breaking of conformal and Lorentz invariance by the constant $\vec\kappa$. This must not be conflated with the corpus's own conformal anomaly, which is the quantum one generated by regularisation of a determinant. Four boundaries bound the programme: the quaternion form is notation — the single equation $\vec\nabla_\Phi F+\frac12(\vec\nabla_\Phi G+(\vec\nabla_\Phi^\natural\bar G)^\natural)=-J$, with $F=f_{\imath}\tau_{\imath}$, $f_{\imath}=D_{\imath}+iB_{\imath}$, $f_4=0$, $G=g_m\tau_m$, $g_m=d_m+ih_m$, and $\vec g=i(\vec\kappa\cdot\vec v^*)\vec v-\frac i2\vec\kappa(\vec v^*)^2$, displays the non-linearity in one line but the results are properties of the Moyal deformation, not of quaternions; non-commutative spacetime is neither the quaternion algebra nor C-space; the deformation breaks Lorentz invariance by construction, since $\vec\kappa$ is fixed; and all effects are $\kappa$-suppressed, with $\Lambda_{NC}\ge8.17\times10^{-15}$ far below the Planck scale, so nothing here is an observable. The algebraic results — Lagrangian, equations, $\vec d$ and $\vec h$, plane waves, the trace expressions and their factor two — were verified, the $O(\kappa)$ agreement of the two energy forms checked to $3.6\times10^{-9}$ on random fields, and the superstring motivation, the medium interpretation and the cosmological suggestion are the author's framing, not results.

## What the Article Does Not Claim

- It does not derive the deformation from the biquaternion algebra.
- It does not make the quaternion algebra the cause of the results.
- It does not identify non-commutative spacetime with the quaternion algebra or with C-space.
- It does not preserve Lorentz invariance.
- It does not supply an observable sign.

## Five-Sentence Summary

1. On an arena with $[x_{\imath},x_{\jmath}]=i\kappa_{\imath\jmath}$ and a Moyal star product, the quadratic kinetic terms are unchanged and the theory becomes non-local.
2. The first-order Lagrangian makes the vacuum a medium with quadratic constitutive corrections $\vec d$ and $\vec h$.
3. A plane electromagnetic wave still solves the deformed equations exactly, so non-linearity does not forbid plane waves.
4. Duality is broken because the two $\vec\kappa$-scalars do not rotate into each other, and only the canonical stress tensor remains conserved.
5. The classical trace is non-zero and vanishes on null fields, while the quaternion form is notation and the effects are $\kappa$-suppressed far below observability.

## One-Sentence Version

Kruglov's Moyal-deformed Maxwell theory turns the vacuum into a non-linear medium whose quadratic constitutive corrections leave plane waves exact but break duality, conserve only the canonical stress tensor, and give the classical trace a non-zero value built from the two invariants.

## What This Simplification Omits

- The derivation of the star-product properties and the Seiberg–Witten expansion, the Pauli-matrix construction of the spin-tensor form and its $SL(2,\mathbb C)$ transformation properties, the cosmological-constant suggestion, and the notation table.

Kept: the claim; the symbol list; the commutator and deformation with the $\Lambda_{NC}$ bound and the three convention warnings; the Lagrangian in both forms, the constitutive corrections and the linear-medium contrast; the second-order equations and the exact plane wave; the duality-breaking argument and $CP$ oddness; the two-tensor table, the deformed densities, the $\Lambda_{\imath\jmath}$ term, the mixed antisymmetry and the integrability condition; the trace expressions, the quantum-anomaly distinction, and all four boundaries with the verification figures.
