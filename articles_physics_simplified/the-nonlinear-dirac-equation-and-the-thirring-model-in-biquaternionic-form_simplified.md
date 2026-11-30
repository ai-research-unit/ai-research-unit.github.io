# __The Nonlinear Dirac Equation and the Thirring Model in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-nonlinear-dirac-equation-and-the-thirring-model-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A nonlinear Dirac equation is the free biquaternion pair plus a cubic self-term, and the cubic term is what a square of a bilinear becomes in the equation — so each of the three standard models is fixed by which channel's bilinear it squares, the axial channel's coefficient is not fitted but forced by torsion at $3\kappa/8$, and in two dimensions the axial and vector channels are dual, so one coupling covers both.

**Symbols:** $\tilde\Xi$ the field, an element of $\mathbb B$ with parts $\tilde\Xi_L,\tilde\Xi_R$; the pairing $\operatorname{Sc}(\tilde\Xi^{*}iX\vec e_x)$ with $\vec e_x$ the fixed element every bilinear carries, $X$ the element read; the slot action $\tilde Q\mapsto ie_\imath\tilde Q\vec e_{\mathrm{spt}(\imath)}$ with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$; $S_{\mathrm d}=\operatorname{Sc}(\tilde\Xi^{*}i\tilde\Xi\vec e_x)$ the scalar density, $P_5$ its pseudoscalar partner, $V_\imath=\operatorname{Sc}(\tilde\Xi^{*}i(ie_\imath\tilde\Xi\vec e_{\mathrm{spt}(\imath)})\vec e_x)$ the vector bilinear, $A_\imath$ the axial one; $\varepsilon_\imath=-g_{\imath\imath}$ the index sign, $+1$ on time and $-1$ on space; $\tilde\nabla_\Phi$ the gradient, $\Box_\Phi$ the d'Alembertian; $m$ the mass, $\nu_m=\frac{mc}{h}$, $h$ the action quantum, $c$ the speed of light; $g$ the coupling, $\kappa$ the torsion coupling; $\epsilon_{\imath\jmath}$ the two-dimensional antisymmetric symbol with $\epsilon^{01}=+1$.

## The Load-Bearing Ideas

### 1. The bilinear is a pairing, and its square makes the equation cubic

Every bilinear is $\operatorname{Sc}(\tilde\Xi^{*}iX\vec e_x)$, a pairing that carries the one fixed element $i\vec e_x$ and is built from the slot action $\tilde Q\mapsto ie_\imath\tilde Q\vec e_{\mathrm{spt}(\imath)}$; it is not a product of two elements of $\mathbb B$ alone. The free equation has two writings, the one-sided chiral pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, and the two-sided action $\tilde Q\mapsto\sum_\imath e_\imath(\partial\tilde Q/\partial x_\imath)\vec e_{\mathrm{spt}(\imath)}$, and the second is the one every bilinear needs, since each carries a right slot as well as a left one. The generic nonlinear equation is $\sum_\imath e_\imath(\partial\tilde\Xi/\partial x_\imath)\vec e_{\mathrm{spt}(\imath)}-2\pi\nu_m\tilde\Xi+g\Xi(\tilde\Xi)=0$ with $\Xi$ cubic: a Lagrangian term that is a product of two bilinears is quartic in the field, varying a square gives twice the bilinear times the variation of the bilinear, and the result is cubic — which also destroys the superposability the free equation has. Squaring the two-sided action gives the d'Alembertian, $\Box_\Phi=\sum_\imath\partial^{2}/\partial x_\imath^{2}-\partial^{2}/\partial x_t^{2}=\partial^{2}/\partial R_t^{2}+\Delta_\Phi$, because the six cross compositions sum to zero, with $R_t=ix_t$ the imaginary time.

### 2. Three models, three channels

| model | the bilinear it squares | the interaction in the Lagrangian | the cubic self-term |
| --- | --- | --- | --- |
| Thirring | $V_\imath$ | $-\frac{g}{2}\sum_\imath\varepsilon_\imath V_\imath V_\imath$ | $-g\sum_\imath\varepsilon_\imath V_\imath(ie_\imath\tilde\Xi\vec e_{\mathrm{spt}(\imath)})$ |
| Soler | $S_{\mathrm d}$ | $\frac{g}{2}S_{\mathrm d}^{2}$ | $gS_{\mathrm d}\tilde\Xi$ |
| Hehl–Datta | $A_\imath$ | $+\frac{3\kappa}{16}\sum_\imath\varepsilon_\imath A_\imath A_\imath$ | $+\frac{3\kappa}{8}\sum_\imath\varepsilon_\imath A_\imath(e_\imath\tilde\Xi\vec e_{\mathrm{spt}(\imath)})$ |

The three channels are the three Lorentz types: the scalar one the mass already uses, the vector one the electromagnetic current uses, and the axial one the mass breaks. The Thirring model (Thirring 1958) is the $1+1$-dimensional current–current theory, exactly solvable in the massless case (Hagen 1964, Klaiber 1968) with a free-boson spectrum and explicit Green functions, and with a mass term it corresponds to sine-Gordon. The Soler model (Soler 1970) is the $3+1$-dimensional scalar–scalar theory, and it is the mean-field approximation of the Nambu–Jona-Lasinio four-fermion interaction. Its pseudoscalar variant replaces $S_{\mathrm d}$ by $P_5$, and the two are not independent: under $S_{\mathrm d}\mapsto\cos2\alpha\,S_{\mathrm d}+\sin2\alpha\,P_5$ and $P_5\mapsto\cos2\alpha\,P_5-\sin2\alpha\,S_{\mathrm d}$ the combination $S_{\mathrm d}^{2}+P_5^{2}$ is invariant while $S_{\mathrm d}^{2}$ alone is not. The square of the density is not the square of the element: $S_{\mathrm d}$ is a real number and the interaction squares it, whereas the element $S_{\mathrm d}\vec e_z$ is a quaternion of the algebra. The Hehl–Datta term comes from Einstein–Cartan–Sciama–Kibble theory, where the torsion is eliminated and leaves an axial–axial interaction; its coefficient is $3\kappa/8$ in the equation, twice the $3\kappa/16$ of the Lagrangian, the factor of two being the one that varying produces — and it is the one model of the three whose coefficient is not fitted but fixed.

### 3. What the biquaternion reading places

A bilinear is even in the field and carries zero fermion number, so a product of two bilinears is even as well and every interaction term is invariant under the central phase; the axial rotation is the one that does not pass, since under $Q\mapsto Q\exp(\alpha\vec e_z)$ the scalar and pseudoscalar densities rotate into one another while the mass term, a single density, does not survive. The three channels then sit in three places: the scalar channel is the mass channel, where $\tilde\Xi_L$ pairs with $\tilde\Xi_R$ through a coefficient; the vector channel is the material-sector current that minimal coupling differentiates against; and the axial channel is the one the mass breaks, the axial–axial interaction being the coupling conjugate to that breaking. The identification is a placement and not a derivation.

### 4. The two-dimensional duality is why one coupling suffices

In two dimensions the axial current inserts the plane's own value element, $\vec e_x$ on the left and $\vec e_z$ on the right: $A_\imath=\operatorname{Sc}(\tilde\Xi^{*}i(ie_\imath\vec e_x\tilde\Xi\vec e_z\vec e_{\mathrm{spt}(\imath)})\vec e_x)$, which differs from the four-dimensional axial bilinear by one factor $i$. The two-dimensional identities were checked in exact arithmetic on the algebra over the Gaussian integers, so their residuals are exact, and they give $A_0=V_1$, $A_1=V_0$, that is $A_\imath=\sum_\jmath\epsilon_{\imath\jmath}\varepsilon_\jmath V_\jmath$ with $\epsilon^{01}=+1$ and hence $\epsilon_{01}=-1$ — the sign on the summed index being part of the statement. Consequently $\sum_\imath\varepsilon_\imath A_\imath A_\imath=\varepsilon_0A_0^{2}+\varepsilon_1A_1^{2}=V_1^{2}-V_0^{2}=-(V_0^{2}-V_1^{2})=-\sum_\imath\varepsilon_\imath V_\imath V_\imath$, so the vector–vector and axial–axial quartic terms differ only by sign and a single coupling covers the current–current interactions; the plain sums of squares are equal instead, $A_0^{2}+A_1^{2}=V_0^{2}+V_1^{2}$. The duality is a property of the dimension and the metric, not of the framework.

### 5. What the framework does not supply

The framework supplies the placement, the pairing, the channel table and the exact two-dimensional duality; it does not derive the models. The Einstein–Cartan route needs a torsionful connection with a field equation of its own, and the companion article on curved spacetime records the corresponding limitation. A bilinear here is a pairing carrying the fixed element $i\vec e_x$, so what the algebra gives is the object each model's interaction is built from, not a reason for one model over another.

## Five-Sentence Summary

1. Every bilinear is a pairing carrying the fixed element $i\vec e_x$, built from the slot action, and squaring one gives a quartic Lagrangian and a cubic term in the equation.
2. The three standard models differ only in which channel's bilinear they square — vector for Thirring, scalar for Soler, axial for Hehl–Datta — and the axial coefficient $3\kappa/8$ comes from eliminating torsion rather than from fitting.
3. The scalar and pseudoscalar channels rotate into one another by $2\alpha$, so $S_{\mathrm d}^{2}$ alone is not invariant while $S_{\mathrm d}^{2}+P_5^{2}$ is.
4. Every interaction is even in the field, so the central phase passes through it, and the three channels sit in the mass channel, the material-sector current and the channel the mass breaks — a placement, not a derivation.
5. In two dimensions $A_0=V_1$ and $A_1=V_0$, so the axial and vector quartic terms differ only by sign and one coupling serves both, a property of the dimension and the metric.

## One-Sentence Version

The nonlinear Dirac equation's cubic self-term is the equation-level shadow of a squared bilinear, so the three standard models are the three Lorentz channels, the axial one's coefficient is forced by torsion at $3\kappa/8$, and in two dimensions the axial–vector duality makes one coupling cover both.

## What This Simplification Omits

- The full bilinear catalogue and sector section, the Einstein–Cartan derivation's details, the spacelike separation, the Pauli–gamma comparison, the cited identities, the open questions and the notation table.

Kept: the claim; the symbol list; the pairing and cubic-form argument with the d'Alembertian; the three-model table with each coefficient, the pseudoscalar rotation and the density-versus-element caution; the central-phase and three-channel placement with its not-a-derivation status; and the two-dimensional duality with both equalities.
