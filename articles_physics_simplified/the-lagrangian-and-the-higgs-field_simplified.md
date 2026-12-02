# __The Lagrangian and the Higgs Field (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-higgs-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar's potential is a function of one variable, $r=\sqrt{2\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}}$, so one number — the quartic coupling $\varpi_{\mathrm{cpl}}$ — fixes the mass as its curvature and both self-couplings as its third and fourth derivatives, and three measurements are therefore one parameter with no freedom left in their ratios.

**Symbols:** $\omicron_{\mathrm{hgs}}=\frac{1}{\sqrt2}\binom{\xi_{\mathrm{pot},1}+i\xi_{\mathrm{pot},2}}{\xi_{\mathrm{pot},3}+i\xi_{\mathrm{pot},4}}$ the complex doublet with four real components $\xi_{\mathrm{pot},A}$, $r$ the radial field with $\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}=r^2/2$, $\mu^2>0$ the mass-squared parameter (not a mass), $\varpi_{\mathrm{cpl}}>0$ the quartic coupling, $v$ the vacuum value with $v^2=\mu^2/\varpi_{\mathrm{cpl}}$ and $v\simeq4.3893\times10^{-25}\ \mathrm{kg}$, $h$ the physical scalar with $\omicron_{\mathrm{hgs}}=\frac{1}{\sqrt2}\binom{0}{v+h}$, and $m_h\simeq2.2328\times10^{-25}\ \mathrm{kg}$ its mass, that is $m_hc^{2}\simeq125.25\ \mathrm{GeV}$.

The scalar block of the electroweak action, with the connections removed:

$$
S=\int\mathrm{d}^4x\,\Bigl\{\partial_\imath\omicron_{\mathrm{hgs}}^{\dagger}\partial_\imath\omicron_{\mathrm{hgs}}-V(\omicron_{\mathrm{hgs}})\Bigr\}
=\int\mathrm{d}^4x\,\Bigl\{\tfrac12\partial_\imath r\,\partial_\imath r+\tfrac{r^2}{2}\partial_\imath\theta_A\partial_\imath\theta_A+\tfrac{\mu^2}{2}r^2-\tfrac{\varpi_{\mathrm{cpl}}}{4}r^4\Bigr\},
$$

with $V=-\mu^2\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}+\varpi_{\mathrm{cpl}}(\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}})^2$ and $\theta_A$ the three angular coordinates of the four-sphere $r=\mathrm{const}$.

Two warnings are carried by the article: $\mu^2$ has dimensions of mass squared and is not a mass — the curvature at the minimum is $2\mu^2$ — and the display is not the electroweak action, since three of the four derivatives are absent, and putting them back turns the three flat directions into the longitudinal polarisations of $W_\pm$ and $Z$. No loop, renormalisation, running, unitarity computation, amplitude or decay rate appears here.

## The Load-Bearing Ideas

### 1. The sign of $\mu^2$ is the whole content

With $\mu^2<0$ the potential has a single stationary point at $\omicron_{\mathrm{hgs}}=0$ and it is a minimum: the four components are degenerate and each has mass $\sqrt{-\mu^2}$. With $\mu^2>0$ the origin is a maximum and the minimum is the three-sphere $\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}=v^2/2$, so the symmetry of the potential alone is $O(4)$ — it depends on the four $\xi_{\mathrm{pot},A}$ only through $\sum_A\xi_{\mathrm{pot},A}^2$ — broken to $O(3)$ by a minimum at $r=v$, with $4-1=3$ flat directions.

The same action therefore has both phases; nothing in it changes between them.

### 2. The variation gives one equation, and it is an anharmonic oscillator

Varying the conjugate gives $\Box\omicron_{\mathrm{hgs}}=-\partial V/\partial\omicron_{\mathrm{hgs}}^{\dagger}=\mu^2\omicron_{\mathrm{hgs}}-2\varpi_{\mathrm{cpl}}(\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}})\omicron_{\mathrm{hgs}}$; in the radial variable this is $\Box r=-V'(r)=\mu^2r-\varpi_{\mathrm{cpl}}r^3$, one real field, with the sign that makes $r=v$ stable.

In the unitary chart it becomes $\Box h+m_h^2h+3\varpi_{\mathrm{cpl}}vh^2+\varpi_{\mathrm{cpl}}h^3=0$, the radial equation expanded about $r=v+h$ with the linear term removed by the minimum condition: the three terms after the mass term are the nonlinearity, and their coefficients are fixed once $\varpi_{\mathrm{cpl}}$ and $v$ are chosen.

The equation is second order in time, so the variation needs the field and its normal derivative fixed on the boundary — the simplest boundary condition in the family — and the surface term vanishes under it.

### 3. A stationary point is not a constraint

One real function in the radial chart, one second-order equation, and a momentum that is the velocity: the map is invertible wherever $r\neq0$, so there is no primary constraint, no Gauss law and no constraint surface.

The stationary points of $V(r)=-\frac{\mu^2}{2}r^2+\frac{\varpi_{\mathrm{cpl}}}{4}r^4$ are $r=0$ and $r^2=\mu^2/\varpi_{\mathrm{cpl}}$, and the sign of $\mu^2$ decides whether the second lies on the real branch — a statement about which configurations have lowest energy, not about which are admissible.

The two notions are routinely conflated: a constraint restricts initial data and cannot be removed by the equations, while a stationary point selects a state and is left by moving away from it — and reading the second minimum as a constraint produces the false claim that the action forbids the field from sitting elsewhere. The section does not claim the vacuum is undetermined; it claims the selection is by energy and not by admissibility, and that distinction is what lets the excitations be counted.

### 4. One variable, one number, three measurements

The potential is a function of $r$ alone, so the four real components split into one radial field with a curved potential and three angular fields with a flat one — the basic count of the Higgs mechanism.

The curvature check: with $V'(v)=0$ by the minimum condition, $V''(v)=-\mu^2+3\varpi_{\mathrm{cpl}}v^2=2\varpi_{\mathrm{cpl}}v^2=m_h^2$, $V'''(v)=6\varpi_{\mathrm{cpl}}v$ and $V''''(v)=6\varpi_{\mathrm{cpl}}$, which reproduces the unitary display's $h^3$ and $h^4$ coefficients exactly.

In the normalisation where the cubic vertex is $\frac{g_{hhh}}{6}h^3$ and the quartic is $\frac{g_{hhhh}}{24}h^4$,

$$
g_{hhh}=6\varpi_{\mathrm{cpl}}v=\frac{3m_h^2}{v},\qquad g_{hhhh}=6\varpi_{\mathrm{cpl}}=\frac{3m_h^2}{v^2},\qquad \frac{g_{hhhh}}{g_{hhh}}=\frac1v,
$$

so with $m_h\simeq2.2328\times10^{-25}\ \mathrm{kg}$ and $v\simeq4.3893\times10^{-25}\ \mathrm{kg}$: $\varpi_{\mathrm{cpl}}=m_h^2/2v^2\simeq0.129$, $g_{hhh}\simeq3.407\times10^{-25}\ \mathrm{kg}$ and $g_{hhhh}\simeq0.78$. The ratio is a number with the dimensions of an inverse mass and no free parameter.

What the claim forbids: a quartic coupling tuned independently of the mass, since the same $\varpi_{\mathrm{cpl}}$ is both; a cubic coupling treated as a separate parameter, since the expansion of a quartic potential has no other cubic term; and a "Higgs mass" read as $\sqrt2\mu$ with $\mu$ chosen to fit.

What it does not resolve: the same display gives a vacuum energy: the natural-unit $V(v)=-\varpi_{\mathrm{cpl}}v^4/4=-m_h^2v^2/8$, restored to $V(v)=-\frac{(m_hc^2)^2(vc^2)^2}{8(h/(2\pi))^3c^3}\simeq-2.5\times10^{45}\ \mathrm{J\,m^{-3}}=-1.19\times10^{8}\ \mathrm{GeV^{4}}$, and nothing in the action makes it zero — more than fifty orders of magnitude above the observed vacuum energy density.

### 5. The current vanishes in the unitary chart and goes into the angles

The action is invariant under the global phase $\omicron_{\mathrm{hgs}}\mapsto e^{i\theta}\omicron_{\mathrm{hgs}}$, with current $J_{Y,\imath}=i(\omicron_{\mathrm{hgs}}^{\dagger}\partial_\imath\omicron_{\mathrm{hgs}}-\partial_\imath\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}})$, conserved by the equation of motion. In the unitary chart the doublet has one real non-zero component and $J_{Y,\imath}$ vanishes identically there, because $\omicron_{\mathrm{hgs}}^{\dagger}\partial_\imath\omicron_{\mathrm{hgs}}$ is real when $\omicron_{\mathrm{hgs}}$ is real and the two terms cancel.

The current has gone into the three angular directions, which carry it in proportion to their gradients; those directions are the would-be Goldstones, and the connection that eats them is the companion article's subject. The count from the potential alone agrees: $O(4)$ has six generators, $O(3)$ has three, so $6-3=3$ do not annihilate the vacuum, and one linear combination of the four electroweak generators survives — the electromagnetic one.

The stress: with the flat directions frozen, $T_{\imath\jmath}=\partial_\imath h\,\partial_\jmath h-\delta_{\imath\jmath}(\frac12\partial h^2-V(h))$ and $T_{00}=\frac12\dot{h}^2+\frac12(\nabla h)^2+V(h)-V(v)$, the constant subtracted so that the vacuum's energy is zero by definition — and read without the subtraction $T_{00}$ carries the constant $V(v)$. Kinetic and gradient terms are sums of squares and the potential is bounded below by its minimum, so the energy is positive.

### 6. What is added, relabelled, and not reached

Adds: one parameter $\varpi_{\mathrm{cpl}}$ for the whole scalar sector, with the mass as its curvature and the two self-couplings as its third and fourth derivatives; the relation $g_{hhhh}=g_{hhh}/v$; the vacuum energy as a number the potential produces; and the split into one curved and three flat directions. Relabels: the corpus's Higgs-mechanism statements — doublet, potential, circle of minima, count, masses — are all recoverable, and the action adds no number except $\varpi_{\mathrm{cpl}}$, which they already contain as $m_h^2=2\varpi_{\mathrm{cpl}}v^2$.

Not reached, and not by this family either: the loop-corrected potential, where the curvature at the minimum is not $2\varpi_{\mathrm{cpl}}v^2$ but that number plus a correction; the running of $\varpi_{\mathrm{cpl}}$ and the bounds that follow. The honest sentence: the corpus can write this action exactly, vary it exactly, and read three couplings from one number exactly — but it cannot say why $\varpi_{\mathrm{cpl}}$ has the value it has, nor compute the correction to it; the gap is quantisation.

## Five-Sentence Summary

1. The scalar action is the Klein–Gordon action for a complex doublet with a quartic potential whose sign decides whether the origin is a minimum or a maximum.
2. With $\mu^2>0$ the minimum is the three-sphere $r=v$, $O(4)$ breaks to $O(3)$, and the three flat directions are the would-be Goldstones.
3. The variation gives $\Box r=\mu^2r-\varpi_{\mathrm{cpl}}r^3$, an anharmonic oscillator whose expanded form fixes the $h^3$ and $h^4$ coefficients with no freedom.
4. One parameter gives three measurements — $m_h^2=2\varpi_{\mathrm{cpl}}v^2$, $g_{hhh}=3m_h^2/v\simeq3.407\times10^{-25}\ \mathrm{kg}$ and $g_{hhhh}=3m_h^2/v^2\simeq0.78$ — so the ratios are predictions, while the vacuum energy $V(v)\simeq-1.19\times10^{8}\ \mathrm{GeV^{4}}$ remains unexplained.
5. A stationary point is not a constraint, the hypercharge current vanishes in the unitary chart because it has moved into the angles, and the article's gap is quantisation rather than the classical action.

## One-Sentence Version

The Higgs potential depends on one radial variable, so a single quartic coupling makes the mass its curvature and both self-couplings its higher derivatives — $g_{hhh}=3m_h^2/v$ and $g_{hhhh}=3m_h^2/v^2$ — while the same potential produces a vacuum energy fifty orders of magnitude too large and nothing in the action explains either that or the coupling's value.

## What This Simplification Omits

- The introduction's framing of why the article exists apart from the sector article, the conventions section in full, the element-form remarks on reality term by term, the boundary-term paragraph, the notation table and the further reading.

Kept: the claim; the full symbol list; the action in both radial and angular forms with $V$; the $\mu^2$-is-not-a-mass warning and the "not the electroweak action" qualification with the longitudinal-polarisation remark; the no-loop statement; both signs of $\mu^2$; the $O(4)\to O(3)$ breaking and $4-1=3$; both variations and the radial equation; the expanded unitary equation; the invertibility and no-primary-constraint argument; both stationary points and the constraint-versus-stationary-point distinction; the curvature check with all three derivatives; the three couplings with all four numbers; the three prohibitions; the vacuum energy with its fifty orders; the hypercharge current and its vanishing; the $6-3=3$ count; the stress tensor with the subtraction; and the adds/relabels/not-reached ledger.
