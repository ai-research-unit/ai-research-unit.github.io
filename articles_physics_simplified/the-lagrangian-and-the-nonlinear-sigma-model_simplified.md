# __The Lagrangian and the Nonlinear Sigma Model (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-nonlinear-sigma-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The nonlinear sigma model has an action whose Euler–Lagrange condition is exactly the conservation of its Maurer–Cartan current, so the equation and the conservation law are the same statement — and the model's only content is a derivative expansion whose successive terms are suppressed by the decay constant $f=f_\pi$:

$$
S[\tilde{U}]=-\frac{f^2}{2}\int d^4r\;\mathrm{Sc}\bigl(\bar{j}_{\imath}j_{\imath}\bigr),\qquad j_{\imath}=\tilde{U}^{\natural}\frac{\partial\tilde{U}}{\partial R_{\imath}},\qquad \frac{\partial\bar{j}_{\imath}}{\partial R_{\imath}}=0\iff\frac{\partial}{\partial R_{\imath}}\Bigl(\tilde{U}^{\natural}\frac{\partial\tilde{U}}{\partial R_{\imath}}\Bigr)=0,
$$

with $\tilde{U}$ the group-valued chiral field, $j_{\imath}$ the current, $\mathrm{Sc}(\cdot)$ the scalar part of a biquaternion and $R_{\imath}$ the corpus's four coordinates.

It is the unique term with two derivatives invariant under $\tilde{U}\mapsto g_L\tilde{U}g_R^{*}$, and $f^2$ is the only free number in it. What is not new: the model, its target, its current and its power counting are standard and the physics is imported whole — what the algebra supplies is the carrier, the target being a submanifold of $\mathbb{H}$, the metric the biquaternion norm, and the current an algebra-valued one-form whose flatness is a commutator identity.

## The Load-Bearing Ideas

### 1. The variation returns the conservation law

Write $\delta\tilde{U}=\tilde{U}\tilde{\alpha}$ with $\tilde{\alpha}\in\mathfrak{su}(2)$ vanishing at the boundary; the constraint $\tilde{U}\tilde{U}^{\natural}=e_t$ forces $\tilde{\alpha}$ anti-Hermitian, so the variation runs over three directions and not four, and $\delta j_{\imath}=\frac{\partial\tilde{\alpha}}{\partial R_{\imath}}+[j_{\imath},\tilde{\alpha}]$, the covariant derivative of $\tilde{\alpha}$ with $j_{\imath}$ as connection.

Substituting and integrating by parts gives $\delta S=f^2\int d^4r\,\mathrm{Sc}\bigl(\tilde{\alpha}\frac{\partial\bar{j}_{\imath}}{\partial R_{\imath}}\bigr)$: the commutator term drops because $\mathrm{Sc}(\bar{j}_{\imath}[j_{\imath},\tilde{\alpha}])$ is the trace of a commutator, and the boundary term drops because $\tilde{\alpha}$ vanishes there — so the bracket vanishes for every $\tilde{\alpha}$ in the three-dimensional variation space, which is the parent's equation.

That coincidence is not an accident of this model: it is what flatness buys, because a flat connection's divergence is the equation of motion of its own norm. In components the equation reads $\partial_{\imath}j_{\imath}=0$ with the corpus's sign rule, so the time component is conserved with a plus sign and each spatial one with a minus sign, a static configuration obeying $\sum_j\partial_jj_j=0$ and a spatially constant one $\partial_tj_t=0$.

### 2. The constraint is the model

The constraint $\tilde{U}\tilde{U}^{\natural}=e_t$ removes one of four components: the field lives on a three-dimensional surface inside a four-dimensional algebra, so the variation runs over three directions and the four equations a free variation would give reduce to three independent ones, the fourth being the constraint differentiated along the orbit.

Differentiating the constraint gives $\partial_{\imath}\tilde{U}\tilde{U}^{\natural}+\tilde{U}\partial_{\imath}\tilde{U}^{\natural}=0$, hence $\partial_{\imath}\tilde{U}^{\natural}=-\tilde{U}^{\natural}\partial_{\imath}\tilde{U}\tilde{U}^{\natural}$ and $j_{\imath}^{\natural}=-j_{\imath}$ automatically. Four components of $\mathbb{H}$ minus one constraint gives three fields, and three is the dimension of $\mathrm{SU}(2)$: the degree-of-freedom count, the target's dimension and the number of Goldstone bosons of the broken chiral group are the same number read three ways, which is the content of Goldstone's theorem here.

And the nonlinearity is the constraint, not an interaction added by hand: a linear sigma model would carry four fields and a Mexican-hat potential, and the nonlinear model is what remains when the radial field is removed — the two descriptions agree below the radial mass and differ above it, which is why the sigma model is an effective theory and the linear mode is not.

### 3. One term now, a series later

Every invariant of the target built from derivatives has even degree, so

$$
\mathcal{L}=\mathcal{L}_2+\mathcal{L}_4+\mathcal{L}_6+\cdots,\qquad \mathcal{L}_{2n}\sim\frac{f^2}{\Lambda^{2n-2}}\,\partial^{2n},
$$

with $\Lambda$ the mass of the sector integrated out; in four spacetime dimensions a term with $2n\ge4$ derivatives has dimension greater than four and is non-renormalizable in the power-counting sense, so the series is an expansion in $p/\Lambda$ and not a definition — which is why the model is predictive below $4\pi f$ and silent above it.

That is a consequence of the action and not an assumption: a renormalizable action in four dimensions needs terms of dimension at most four, and the target admits no dimension-two or dimension-zero invariant except a constant, so the only action the target permits is non-renormalizable and the model's status as an effective theory follows from the geometry.

### 4. Two chiral currents, one broken

Invariance under $\tilde{U}\mapsto g_L\tilde{U}g_R^{*}$ with constant $g_L,g_R$ gives a left and a right current, $j^{(L)}_{\imath}=\frac{\partial\tilde{U}}{\partial R_{\imath}}\tilde{U}^{\natural}$ and $j^{(R)}_{\imath}=\tilde{U}^{\natural}\frac{\partial\tilde{U}}{\partial R_{\imath}}$ — the second being the $j_{\imath}$ of the action — and both are conserved on shell, their sum and difference being the vector and axial currents.

The vector current is the unbroken one: the diagonal $g_L=g_R=g_V$ leaves the vacuum invariant and gives a conserved current with no Goldstone boson, while the axial combination is the one whose conservation fails in the presence of a mass and whose would-be Goldstone is the $\vec{\pi}$ itself — the distinction being a statement about which symmetry is realised linearly.

Translation invariance gives $T_{\imath\jmath}=f^2\mathrm{Sc}(\bar{j}_{\imath}j_{\jmath})-g_{\imath\jmath}\mathcal{L}$, whose trace in four dimensions vanishes for the two-derivative action, which is the statement that the classical sigma model is conformally invariant — a mass term or a four-derivative term would break it. And no current carries a central phase, because the carrier has none: there is no $\mathrm{U}(1)$ current to compare with the Dirac one, and the model's currents are all chiral.

### 5. What the action adds and what it relabels

| Item | Status |
|---|---|
| current conservation | given a variational origin — flatness is why the equation and the conservation law coincide |
| the coefficient $f^2$ | explained — it multiplies an action that does not depend on $f$, visible only when the action is written |
| the constraint | given a single place to enter — the restricted variation, from which the degree-of-freedom count follows |
| the word "nonlinear" | relabelled — it is the constraint, not a nonlinearity added to a linear theory |
| the derivative expansion | relabelled — it is the complete list of terms the target admits, ordered by dimension |
| the decay constant | relabelled — it is not a coupling but the coefficient of the only term, and it cancels from the classical equation |

The distinction that matters: the action is local in content and integral in form — the integrand is a function of the field and its first derivative at a point, the equation a differential identity at each point — and what the integral adds is the selection principle, the constraint on the variation, which is what makes the difference between a current that happens to be conserved and one that is conserved because the functional is stationary.

## Five-Sentence Summary

1. The sigma model's action, built from the Maurer–Cartan current with the single coefficient $f^2$, has current conservation as its Euler–Lagrange condition.
2. That equation and that conservation law coincide because the current is flat, and the commutator term in the variation vanishes as a trace.
3. The unit-norm constraint removes one of four components, leaving three fields — the dimension of $\mathrm{SU}(2)$ and the number of Goldstone bosons — and that constraint is the model's nonlinearity.
4. The action can only be the first term of a derivative expansion, $\mathcal{L}_{2n}\sim f^2\partial^{2n}/\Lambda^{2n-2}$, because the target admits no lower-dimension invariant, so the model is predictive below $4\pi f$ only.
5. Its two chiral currents split into a conserved vector and a broken axial one, its stress tensor is traceless at two derivatives, and $f$ is a coefficient that cancels from the equation rather than a coupling.

## One-Sentence Version

The nonlinear sigma model is the unique two-derivative action on a group-valued field, whose stationarity is current conservation by flatness, whose nonlinearity is the unit-norm constraint, and whose only content is a derivative expansion valid below $4\pi f$.

## What This Simplification Omits

- The introduction's framing of the parent article, the conventions section, the element-form derivation of the field and its expansion, the spatial-component checks, the open questions, the summary, the notation table and the further reading.

Kept: the claim with the action, the current and the equivalence; the uniqueness and the single free coefficient; the imported-physics caveat with the algebra's three contributions; the full variation with the anti-Hermitian parameter, the commutator dropping and the boundary term; the flatness explanation; the component form with the sign rule; the constraint's component count and $\mathrm{SU}(2)$ dimension; $j^{\natural}=-j$; the linear-versus-nonlinear comparison; the derivative series with $f^2/\Lambda^{2n-2}$ and $4\pi f$; the renormalizability argument from geometry; both chiral currents with the vector/axial split and the $\vec{\pi}$; the traceless stress tensor and the absent central phase; and the adds/relabels table with the local-versus-integral closing distinction.
