# __Wilson Loops in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/wilson-loops-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection's own field strength is not an observable — in the non-abelian theory $\tilde{F}\mapsto Q\tilde{F}Q^{-1}$ under a local transformation, so only invariant combinations carry physical meaning — and the simplest such observable is the holonomy around a closed curve, the Wilson loop, the trace of the path-ordered exponential of the connection:

$$
W(C)=\mathrm{Tr}\,\mathcal{P}\exp\Bigl(2\pi\varkappa\oint_C\sum_{\imath}\varepsilon_{\imath}A_{\imath}\,dx_{\imath}\Bigr),
$$

with $\varkappa$ the charge, $h$ the action quantum, $\varepsilon=(1,-1,-1,-1)$ the plain weight of the algebra so that $\sum_{\imath}\varepsilon_{\imath}A_{\imath}dx_{\imath}=A_0dx_0-\sum_{\imath\in\{x,y,z\}}A_{\imath}dx_{\imath}$, and $\mathcal{P}$ path ordering.

Without the trace the holonomy is a group element $U(C)$; with it, an invariant number — it is the phase a charged particle acquires transported around the curve, the continuum generalisation of the Aharonov–Bohm phase, and the order parameter of confinement.

## The Load-Bearing Ideas

### 1. The abelian loop is the flux, and the non-abelian one needs a surface

For an abelian connection the holonomy is $W(C)=\exp\bigl(2\pi\varkappa\oint_C\sum_{\imath}\varepsilon_{\imath}A_{\imath}dx_{\imath}\bigr)$, the $i$ of the phase being carried by the material sector itself through $\tilde{A}_{\Phi,\imath}=iA_{\imath}e_t$, so that the line integral is a central imaginary scalar whose exponential is a phase; by Stokes' theorem it equals the enclosed flux, which is the Aharonov–Bohm statement, holding whether or not the field vanishes on the loop.

For the non-abelian theory the surface form is not the naive exponentiation of the flux: because the field strength does not commute with itself at different points, the surface integral must itself be path ordered,

$$
U(\partial S)=\mathcal{P}_S\exp\Bigl(i\int_S\mathcal{F}\Bigr),\qquad \mathcal{F}(r_x)=U(r_{0x},r_x)F_{\imath\jmath}(r_x)U(r_x,r_{0x})\,dx_{\imath}\wedge dx_{\jmath},
$$

with the field strength transported back to a common base point $r_{0x}$ before being integrated and the ordering along the surface — and the trace is independent of the choice of base point and of the transport, which is why the Wilson loop is well defined.

### 2. A small loop exponentiates the field strength

For a loop of area $\ell^2$ in the $\imath\jmath$ plane the holonomy expands as $W(C)=1+i\ell^2F_{\imath\jmath}+O(\ell^4)$, and in the non-abelian case as $W=1+i\ell^2\sum_aF_{\imath\jmath a}T_a+O(\ell^4)$; this was verified for a small abelian plaquette of side $\ell=10^{-3}$, where the ratio of the plaquette's deviation from unity to $\ell^2F$ was unity to six significant figures.

Those scalars are the biquaternion content of the Maxwell field: writing $\tilde{F}=\sum_{\imath\in\{x,y,z\}}(iE_{\imath}-H_{\imath})\vec{e}_{\imath}$, its square is central,

$$
\tilde{F}^2=\bigl(|\vec{E}|^2-|\vec{H}|^2\bigr)e_t+2i\,\vec{E}\cdot\vec{H}\,e_t,
$$

so the two Lorentz invariants of the Maxwell field are the real and imaginary scalar parts of $\tilde{F}^2$ — verified in the $2\times2$ representation $\vec{e}_{\imath}=-i\sigma_{\imath}$.

For a constant field the expansion becomes exact: $\oint_C\sum\varepsilon_{\imath}A_{\imath}dx_{\imath}=\frac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}\Sigma_{\imath\jmath}$ and $W(C)=\exp\bigl(\frac i2\sum\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}\Sigma_{\imath\jmath}\bigr)$ with $\Sigma_{\imath\jmath}$ the oriented area bivector, so a loop in the $xy$ plane of area $\mathcal{A}$ measures only the magnetic component, $W=\exp(iB_3\mathcal{A})$, a loop in the $xr'_t$ plane measures only the electric one, and a tilted loop measures a combination.

### 3. The Gaussian average is a double integral of the propagator

With the source replaced by the loop's line current $J_{\imath}(x)=\oint_Cdx_{\imath}\delta^{(4)}(x-z(\tau))$, the fixed-representative Gaussian average is

$$
\langle W(C)\rangle=\exp\Bigl(-\frac{i}{2}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\oint_Cdx_{\imath}\oint_Cdy_{\jmath}\,D_{\imath\jmath}(x-y)\Bigr),
$$

the double integral of the propagator $D_{\imath\jmath}$ along the loop: the quantum effect is the self-interaction of the loop's line current.

Its divergent part is $-\frac{i\kappa_{\mathrm{div}}}{2}\mathrm{perim}(C)$ with $\kappa_{\mathrm{div}}$ a real divergent coefficient, so the divergence is a phase proportional to the perimeter — the Minkowski form of the perimeter law — and it is absorbed by the mass renormalisation of the external sources the loop describes.

### 4. The area law is confinement

| Behaviour | Potential | Phase |
|---|---|---|
| $\langle W(C)\rangle\sim\exp(-\kappa\,\mathrm{perim}(C))$ | flattens at large $L$ | flux spreads |
| $\langle W(C)\rangle\sim\exp(-\sigma\,\mathrm{area}(C))$ | $V(L)=\sigma L$, linearly rising | confining flux tube, $\sigma$ the string tension |

Both laws are quoted in the Euclidean case, where the exponent is real and negative. The rectangular loop of width $L$ and temporal extent $T\gg L$ is the worldline of a pair of static sources, with $\langle W(C_{L\times T})\rangle\sim\exp(-iTV(L))$, so an area law corresponds to a linearly rising potential and a perimeter law to one that flattens.

In the framework the order parameter is the expectation of the scalar part of the holonomy of a material-sector connection, $\langle W(C)\rangle=\bigl\langle\mathrm{Tr}\,\mathcal{P}\exp\bigl(2\pi\varkappa\oint_C\sum\varepsilon_{\imath}\tilde{A}_{\Phi,\imath}dx_{\imath}\bigr)\bigr\rangle$, with the trace over the informational realisation of the symmetry group and the average over material-sector configurations — the two fixed-point sectors appearing in the two operations.

### 5. The loop is a worldline phase

Coupling a charge by the minimal prescription $D_{\imath}=\partial/\partial x_{\imath}+igA_{\imath}$, the amplitude for propagation along a worldline acquires $\exp\bigl(ig\oint_C\sum\varepsilon_{\imath}A_{\imath}dx_{\imath}\bigr)$: the Wilson loop is the closed-worldline phase, the sum of phases accumulated along it, and the closed loop is the smallest worldline on which the shift of a local transformation cancels — which is the covariance of the minimal coupling.

## Five-Sentence Summary

1. The field strength is not itself observable in the non-abelian theory, so the observable built from the connection is the traced, path-ordered holonomy around a closed curve.
2. The abelian loop equals the enclosed flux by Stokes' theorem, giving the Aharonov–Bohm phase, while the non-abelian surface form requires path ordering with transport to a common base point.
3. A small loop exponentiates the field strength, $W=1+i\ell^2F+O(\ell^4)$, verified to six significant figures at $\ell=10^{-3}$, and for a constant field it measures only the components in its own plane.
4. The free-theory average is a double propagator integral along the loop whose divergence is a perimeter phase absorbed by source mass renormalisation.
5. An area law $\exp(-\sigma\,\mathrm{area})$ with linearly rising $V(L)=\sigma L$ is confinement, a perimeter law is not, and the loop is also the phase of a charged worldline.

## One-Sentence Version

The Wilson loop is the traced holonomy of the connection — the only simple gauge-invariant observable, equal to the flux in the abelian case, exponentiating $\ell^2F$ for small loops, and diagnostic of confinement through the area law $\exp(-\sigma\,\mathrm{area})$.

## What This Simplification Omits

- The introduction's companion-article list, the detailed local-invariance computations, the loop equation, the section on spin and the loop, the algebra-supplies discussion, the open questions, the summary, the notation table and the further reading.

Kept: the claim with the non-abelian obstruction, the loop definition, and the weight convention; the abelian flux form with the material-sector phase and Aharonov–Bohm; the non-abelian Stokes form with transport to a base point and base-point independence; the small-loop expansion with $\ell=10^{-3}$ and six figures; $\tilde{F}^2$ with both invariants and the $2\times2$ check; the constant-field exact form with the three loop orientations; the line-current Gaussian average with the propagator integral; the perimeter divergence with its renormalisation reading; the perimeter/area table with $V(L)=\sigma L$; the rectangular-loop exponentiation; the order-parameter form with the two sectors; and the worldline-phase reading with minimal coupling.
