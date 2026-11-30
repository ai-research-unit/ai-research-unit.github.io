# __The Lagrangian and the Topologically Massive Connection (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-topologically-massive-connection.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The topologically massive connection is one elimination of a single parent action that is linear in one field and quadratic in the other, so the two reduced theories — the Dirac one and the second-order one whose mass carries a single derivative and no metric — are two exact Gaussian reductions of one functional rather than two theories matched by hand, and the mass so carried cannot be tuned to zero without changing the degree-of-freedom count.

**Symbols:** $G_\imath$ the s-vector (a complex four-vector, the Dirac field in the vector representation), $H_\imath$ its dual potential, $B_\imath$ the three-dimensional potential, $\xi$ the scalar of the three-dimensional pair $(G_\imath;\xi)$, $(B_\imath;\xi)$; $m$ the mass, $a$ the $a$-term's coupling, $\check c_{\jmath\imath k}$ the structure-constant array, $\check\varepsilon_{\imath\jmath k}$ the slice's Levi-Civita symbol, $\epsilon=(1,-1,-1,-1)$ the sign vector; $\tilde\nabla_\Phi$ the gradient, $G^{*}$ conjugation; $F_{\jmath\imath}$ the field strength, $F^{*}$ its dual, $F\tilde F$ the pseudoscalar; $J_{\mathrm{CS},\imath}=\varepsilon_{\imath\jmath k\rho}F_{\jmath k}B_\rho$ the Chern–Simons current, $T_{\imath\jmath}$ the energy–momentum; $\Lambda$ the gauge function, $Z_0$ the total divergence the corpus removes.

## The Load-Bearing Ideas

### 1. One parent action, two exact eliminations

With $G_\imath$ the complex four-vector and $H_\imath$ its dual potential, the parent action $S_{GH}=\int\mathrm{d}^{4}r[(G_\jmath+\frac12H_\jmath)^{*}i\check c_{\jmath\imath k}\tilde\nabla_{\Phi,\imath}H_\imath-(\tilde\nabla_{\Phi,\imath}H_\jmath)^{*}i\check c_{\jmath\imath k}(G_\imath+\frac12H_\imath)]$ has the two stationarity conditions $\sum\epsilon\epsilon\check c\tilde\nabla_{\Phi,\jmath}G_\imath=\sum\epsilon\epsilon\check c\tilde\nabla_{\Phi,\jmath}H_\imath$ and $(m-a)G_\imath=\sum\epsilon\epsilon(\tilde\nabla_{\Phi,\imath}H_\jmath)^{*}i\check c_{\jmath\imath k}$, one linear in $H$ and one linear in $G$. Eliminating $H$ leaves the Dirac Lagrangian in the vector representation, where the mass couples $G$ to $G^{*}$ — the two chiral halves — which is why the s-vector is not two independent complex vectors; eliminating $G$ leaves the second-order Lagrangian for $H$. The two eliminations cannot both be applied: each uses the other field's equation, and applying both imposes both equations simultaneously, which is consistent only on shell. The eliminations are Gaussian and exact because the action is linear in one field and quadratic in the other.

### 2. The two settings differ in the mass's character, not in the method

| setting | parent | reduction | the mass's character |
| --- | --- | --- | --- |
| four-dimensional | $G_\imath,H_\imath$ four-vectors | Dirac theory; the mass couples the two chiral halves | a coupling of the two halves |
| three-dimensional | the pairs $(G_\imath;\xi)$ and $(B_\imath;\xi)$ with the same $\xi$ | Maxwell plus Chern–Simons | first order in the derivative, one power of the mass, one Levi-Civita symbol |

In four dimensions the antisymmetric symbol has four indices and the one-derivative term $H^{*}\check c\,\partial H$ reduces differently than in three; the duality is a statement about the parent and not about the dimension, and the same parent structure read in four or three dimensions gives two theories whose masses differ in kind. The three-dimensional topological equation $\sum_\jmath\epsilon_\jmath\partial F_{\jmath\imath}/\partial x_\jmath+\frac{m}{2}\sum_{\jmath,k}\epsilon_\jmath\epsilon_\imath\check\varepsilon_{\imath\jmath k}F^{*}_{\jmath k}=0$ must be invariant under the local transformation of $B_\imath$, and it is, because the variation of the Chern–Simons term is a total derivative; were the factor $\frac{m}{2}$ written $\frac{m}{4}$, the invariance would fail.

### 3. Three components, one degree of freedom

In three dimensions a vector has three components; the local symmetry removes one, and the Chern–Simons term makes the remaining two into one massive mode, so the count is one. A plain mass term $m^{2}B_\imath B_\imath$ would make the temporal component propagate and would give a second degree of freedom; the Chern–Simons term does not, and that is why the constraint survives the mass. The parent's kernel in $G$ is $(m-a)I$ plus derivative terms and is invertible for $m\neq a$, and the reduced kinetic operator's invertibility is the condition for the reduction to be legitimate.

### 4. A mass with one derivative cannot be removed

The topological mass is fixed by the structure and not by a parameter in the potential: it cannot be tuned to zero without the theory changing its degree-of-freedom count. It is called topological because the Chern–Simons term is the integral of a three-form built from the connection, its variation is a boundary term, and its value on a closed manifold is quantised. In the corpus's classification it is the third kind of mass: the family's other masses come from a scalar's expectation or from a Dirac bilinear, while this one comes from a term with no metric. What the structure does not give: no four-dimensional topological mass, since the Chern–Simons term exists only in odd dimensions, and no explanation of why a theory would have one — it describes one.

### 5. Two currents, one of them identically conserved

The reduced action is invariant under $B_\imath\mapsto B_\imath+\partial_\imath\Lambda$ up to a boundary term, and the conserved current is the field strength's divergence. The topological term defines $J_{\mathrm{CS},\imath}=\varepsilon_{\imath\jmath k\rho}F_{\jmath k}B_\rho$, whose divergence is $F\tilde F$; it is conserved identically in three dimensions because the term is a total derivative, and it is the three-dimensional analogue of the QCD Chern–Simons current. Translation invariance gives $T_{\imath\jmath}$ with a contribution from each term, the static energy is positive for one sign of $m$, and the trace is nonzero because of the Chern–Simons term. What there is not: no central phase, no second connection current, and no topological charge of the winding kind — the sector's current content is one connection current and one identically conserved Chern–Simons current.

### 6. What the principle adds and what it relabels

It adds one functional behind two theories, which is stronger than a matching of equations; the exactness of both eliminations, visible in the linearity in one field and quadraticity in the other; and the derivative count as the definition of "topological", readable from the action's terms rather than from a name. It relabels three things: the "dual" is not a strong–weak duality but an exact change of variable in one functional; the topological mass is not a mass added with a special name but a mass carried by a one-derivative term; and the auxiliary field is not a physical field but the variable whose elimination defines which theory one is describing. The parent is exact and the descriptions are partial: each reduced theory is the parent with one field solved for, and neither reduction is privileged except by which field one keeps. The Dirac and topologically massive theories are not the same theory in two notations — they have different fields, different dimensions and different masses — they are the same parent read two ways; and where the family's Proca articles write a plain mass and count three modes in four dimensions, this theory writes a first-order mass and counts one.

## Five-Sentence Summary

1. A single parent action, linear in the auxiliary field and quadratic in the s-vector, has two stationarity conditions, and eliminating either field gives the Dirac or the second-order theory exactly.
2. Both eliminations cannot hold at once, since each uses the other's equation, and they are exact because of the action's linearity in one field and quadraticity in the other.
3. Read in three dimensions the parent gives Maxwell plus Chern–Simons, with the mass first order in the derivative, and the $m/2$ coefficient is fixed by the invariance of the equation.
4. Three components lose one to the local symmetry and the Chern–Simons term turns the remaining two into one massive mode, so the mass cannot be removed without changing the count.
5. The sector has one connection current and one identically conserved Chern–Simons current, and the duality is relabelled an exact change of variable rather than a strong–weak duality.

## One-Sentence Version

One parent action with two Gaussian eliminations produces both the Dirac theory and the Maxwell-plus-Chern–Simons theory, whose one-derivative mass is structural rather than tunable, so the "duality" is an exact change of variable in a single functional and not a strong–weak pairing.

## What This Simplification Omits

- The conventions section, the full Lagrangian expansions and total divergences, the comparisons with other formulations, the open questions and the notation table.

Kept: the claim; the symbol list; the parent action with both conditions and the two eliminations plus the cannot-both rule; the settings table with the $m/2$ invariance check; the degree-of-freedom count with the plain-mass contrast; the topological mass's structural status with the third-kind classification and the no-4D statement; the two currents with $F\tilde F$ and the energy positivity; and the adds/relabels list.
