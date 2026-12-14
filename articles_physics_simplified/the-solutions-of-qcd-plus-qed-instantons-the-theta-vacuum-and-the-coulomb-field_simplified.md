# __The Solutions of QCD+QED: Instantons, the Theta Vacuum and the Coulomb Field (simplified)__

----> <a href="../articles_physics/the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The defining solutions of QCD+QED are the colour instantons of integer topological charge and action $8\pi^2/g_s^2$, the theta vacuum weighting them by $e^{i\theta_{\mathrm{QCD}}\varkappa}$, and the photon's Coulomb field $A_0=eQ/(4\pi r)$.

## The Load-Bearing Ideas

### 1. The colour instanton
In Euclidean signature the BPST instanton solves the source-free Yang–Mills equation, is localised in four dimensions, and is self-dual or anti-self-dual. Its topological charge is
$$
\varkappa=\frac{g_s^2}{32\pi^2}\int d^4x\,G_{a,\mu\nu}\tilde G_{a,\mu\nu}\in\mathbb Z,
$$
with $\varkappa=\pm1$ for one instanton/anti-instanton, and its action is
$$
S_{\mathrm{inst}}=\frac{8\pi^2}{g_s^2}|\varkappa|.
$$

### 2. Zero modes and the anomaly
In a $\varkappa=1$ background the Dirac operator has one normalisable zero mode per quark flavour, so six quark flavours give six zero modes. This ties the topological charge to the axial anomaly and makes the removal of $\theta_{\mathrm{QCD}}$ by an axial rotation change the measure.

### 3. The theta vacuum
The density's total-derivative term contributes a phase $e^{i\theta_{\mathrm{QCD}}\varkappa}$ per topological sector. The theta vacuum is
$$
|\theta_{\mathrm{QCD}}\rangle=\sum_{n\in\mathbb Z}e^{in\theta_{\mathrm{QCD}}}|n\rangle,
$$
periodic in $\theta_{\mathrm{QCD}}$ with period $2\pi$. The physical invariant is $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$; with real positive quark masses it is $\theta_{\mathrm{QCD}}$ itself, bounded by $|\bar\theta|\lesssim10^{-10}$.

### 4. The photon has no instanton
On $\mathbb R^4$ the $\mathrm{U}(1)$ bundle is trivial, so $\int F\wedge F=0$ and there is no electromagnetic theta angle. The photon's topological density is a total derivative with no nontrivial sector to weight.

### 5. The Coulomb field
For a point charge $Q_{\mathrm{tot}}$,
$$
A_0=\frac{eQ_{\mathrm{tot}}}{4\pi r},\qquad
\mathbf E=\frac{eQ_{\mathrm{tot}}}{4\pi r^2}\hat{\mathbf r}.
$$
Maxwell is linear, so Coulomb fields superpose. The colour sector is nonlinear; its perturbative one-gluon exchange gives $V_{q\bar q}(r)=-C_F\alpha_s/r$ with $C_F=\tfrac43$ in a colour singlet, and a repulsive octet potential.

### 6. What is absent
No adjoint scalar means no 't Hooft–Polyakov monopole. No magnetic charge source appears in the Maxwell equations. No weak CP phase exists because the weak sector is deleted; $\theta_{\mathrm{QCD}}$ is the only CP-odd parameter.


### 6. Additional review points
- An instanton is a finite-action Euclidean colour configuration with integer topological charge.
- The theta term weights charge-$k$ configurations by $e^{i\theta k}$, making the vacuum $2\pi$-periodic in theta.
- The abelian Coulomb field is long-range and has no instanton or theta parameter.
- In the non-abelian sector the long-distance potential is not the perturbative Coulomb form because confinement intervenes.
- The colour instanton and the electromagnetic Coulomb field belong to different gauge factors and are kept separate.

### Why this article is longer than a bare definition

The full article writes the instanton charge integral, derives the theta weight, compares the abelian Coulomb solution, and explains why the non-abelian long-distance potential is outside the perturbative solution.


### 7. Key checks and limits

**Derivation snapshot.** The instanton is a finite-action solution of the Euclidean Yang–Mills equation with the field strength proportional to its dual. Its topological charge is the integral of $g_s^2G\tilde G/(32\pi^2)$, an integer that determines the winding of the gauge transformation at infinity.

**Counting check.** The instanton has integer topological charge and action contribution $i\theta_{\mathrm{QCD}}k$; the Coulomb field has charge $Q$ and $F_{0i}=Q\hat r_i/(4\pi r^2)$, with no theta dependence.

**Limit check.** Set $g_s=0$: instantons and the theta vacuum disappear, leaving the Coulomb field of the abelian sector. Set $e=0$: the Coulomb field disappears, leaving the colour instanton and theta vacuum.


**Place in the category.** The solutions follow from The Field Equation and are used in The Classical Solutions, The Angle the Classical Limit Cannot See, and The Non-Abelian Vacuum. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The colour sector has Euclidean instantons carrying integer topological charge and action $8\pi^2/g_s^2$. Each instanton background gives one zero mode per quark flavour, linking the topological charge to the axial anomaly. The theta vacuum weights winding sectors by $e^{i\theta_{\mathrm{QCD}}\varkappa}$ and is periodic in $\theta_{\mathrm{QCD}}$. The photon sector has no instanton and no independent theta angle, and its static solution is the Coulomb field $A_0=eQ/(4\pi r)$. Maxwell superposes linearly while Yang–Mills does not, and no scalar means no monopole soliton.

## The One-Sentence Version
The solutions are colour instantons of charge $\varkappa$ and action $8\pi^2/g_s^2$ weighted by the theta vacuum, plus the photon's $1/r$ Coulomb field, with no abelian instanton and no scalar soliton.

## What This Simplification Omits
The explicit BPST profile, the multi-instanton and meron classification, the detailed Atiyah–Singer zero-mode argument, the discussion of confinement's linear term, and the full solution table are compressed. The full article gives the formulas and the classical-solution summary.
