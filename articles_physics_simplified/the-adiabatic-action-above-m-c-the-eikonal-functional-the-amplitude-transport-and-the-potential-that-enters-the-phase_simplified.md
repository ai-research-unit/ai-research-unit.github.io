# __The Adiabatic Action Above $M_{\mathrm{VR}}$: The Eikonal Functional, the Amplitude Transport and the Potential That Enters the Phase (simplified)__

----> <a href="../articles_physics/the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The adiabatic corner replaces one field equation by two — the eikonal equation, in which the potential enters as an effective mass, and the transport of the amplitude squared, which is current conservation — and it does so by substituting one fast phase and one slow amplitude into the action and counting gradient orders; it is not a limit on the momentum and not a statement about any particular solution.

$$
\mathcal{L}\bigl[Ae^{2\pi iS/h}\bigr]\ \longrightarrow\ \underbrace{(\partial S)^2=\frac{V'(A)}{A}}_{\text{one equation for }S}+\underbrace{\partial\!\cdot\!\bigl(A^2\partial S\bigr)=0}_{\text{one equation for }A^2}
$$

## The Load-Bearing Ideas

### 1. The ansatz, and the two orders it produces

$$
\Xi(x)=A(x)\,e^{2\pi iS(x)/h},\qquad A=A^{\dagger},\qquad S\ \text{real},
$$

where $A$ (the slow amplitude, a Hermitian matrix), $S$ (the fast phase) and $h$ (the constant setting the phase's scale) are the corner's three objects, and $A$ varies on a scale long compared with $1/|\partial S|$, so $\partial_{\imath}S$ is the momentum. For one real scalar with $\mathcal{L}=\tfrac12(\partial\Xi_{\mathrm{mdl}})^2-V(\Xi_{\mathrm{mdl}})$, the substitution gives

$$
\tfrac12(\partial\Xi_{\mathrm{mdl}})^2=\tfrac12\Bigl[(\partial A)^2-A^2(\partial S)^2+2iA\,\partial A\!\cdot\!\partial S-iA^2\partial^2S\Bigr],
$$

and the counting is the whole method: the term quadratic in $\partial S$ is the mass shell, the terms linear in $\partial S$ give the current, and the terms with no $\partial S$ at all are the amplitude's own kinetic energy and the potential.

The substitution is made one mode at a time, and that is a fact about this phase rather than about the method: $\Xi$ is Hermitian and its frame is quotiented by the four diagonal phases, so the matrix has no phase coordinate, and what the corner approximates is each of the sixteen real modes separately. The complex form is then a bookkeeping device for a real mode's two quadratures, the real solution being the real part — a reader who reads the substitution as a decomposition of $\Xi$ has read it as a chart, and this is not a chart.

The exact rearrangement states the approximation honestly: with the field equation holding,

$$
(\partial S)^2=\frac{V'(A)}{A}+\frac{\partial^2A}{A},
$$

so the corner is precisely the neglect of the amplitude's second derivative measured against the phase's — an identity, not an assumption, until the second term is dropped.

### 2. The eikonal functional: the phase carries the potential

$$
(\partial S)^2=m^2_{\mathrm{eff}}(A),\qquad m^2_{\mathrm{eff}}(A)=\frac{V'(A)}{A},
$$

the Hamilton–Jacobi equation of the mode, where $m_{\mathrm{eff}}$ (the effective mass) is the potential's slope divided by the amplitude. For the six-term potential the division is exact and gives, on the trace direction,

$$
m^2_{\mathrm{eff}}(A)=\mu_{\Xi}+4\mu_s+2\Lambda_4A^2+\cdots,
$$

the ellipsis being the traceless block's own gradients and $\Lambda_4$ the quartic combination of the tree action — so the phase's local mass shell moves with the amplitude, in the way a quartic supplies: the phase is faster where the field is larger.

Three consequences, each the corner's own. The eikonal equation is a Hamilton–Jacobi equation, so the rays are characteristics of a first-order equation and not trajectories of the field: the ray velocity is $\partial S/|\partial S|$ in the massless case and $\partial S/\sqrt{(\partial S)^2}$ in general, so the corner has rays and no worldlines. The potential enters the phase, and the entrance is additive along the ray, $\chi=-\frac{2\pi}{hv}\int V\,dz$ with $v$ the velocity along the ray — the $h$ being the one factor a normalisation cannot drop, since $\int V\,dz/v$ is an action and a phase is a number; a potential therefore does not bend the ray in this approximation, it shifts the phase, and the bending is the next order. And above $M_{\mathrm{VR}}$ the potential is the scalar's own, so the phase shift is the field's self-interaction and it vanishes where the amplitude does, while below $M_{\mathrm{VR}}$ the same formula would carry the condensate's potential — which is why the corner is written above $M_{\mathrm{VR}}$.

The objection that an eikonal equation with $V'(A)/A$ is not linear, so phases do not superimpose, is correct and is the corner's content rather than its defect: it is the classical Hamilton–Jacobi equation of a nonlinear theory, and the superposition principle returns only in the linearised corner where $V'(A)/A\to m^2$ is a constant.

### 3. The transport equation is current conservation

$$
\partial\!\cdot\!\bigl(A^2\partial S\bigr)=0\qquad\Longleftrightarrow\qquad \partial\!\cdot\!j=0,\qquad j^{\imath}=A^2\partial^{\imath}S,
$$

which is exactly the current of a complex scalar in the polar chart, so the transport equation is not a new equation but the conservation law the phase's redefinition makes available: the corner has one equation for the phase and one for the density, and the second is a conservation law rather than a dynamics — which is why the corner's amplitude is a density in the fluid reading.

For the matrix the same statement holds label by label,

$$
\partial\!\cdot\!\bigl(\rho_k^2\,\partial S\bigr)=0,\qquad k=1,\dots,4,
$$

because the label kinetic term is diagonal in the chart at the vacuum, the cross terms being weighted by $(\rho_k-\rho_l)^2$ — so the corner's transport is four conservation laws and not one, and they coincide only where the four labels coincide, which is the symmetric vacuum itself. The one-phase assumption is a choice and the article labels it: the corner assumes one $S$ for the whole matrix, hence one phase and one frequency, whereas a general $\Xi$ has four label phases, so the reduction from sixteen to two is a consequence of the assumption and not of the algebra.

### 4. The gauge sector: exact, and empty for the same reason

$$
A_{a,\imath}=\varepsilon_{\imath}\,e^{ik\cdot x}t_a,\qquad k\!\cdot\!\varepsilon=0,\qquad k^2=0,
$$

with $\varepsilon_{\imath}$ the polarisation and $t_a$ the generator, and this is exact at any amplitude when the wave lies along a single generator, because then $[A_{\imath},A_{\jmath}]\propto[t_a,t_a]=0$ and the curvature is the abelian one; the same holds for a wave spanning the Cartan, whose generators commute pairwise. So "the gauge sector is a free wave and exact" is true, and its truth has a condition: exactness is the commutator's vanishing and not the coupling's.

Where the wave spans non-commuting directions the corner is leading order only: the exchange term $-g_4f_{abc}A_bX_c$ is quadratic in the amplitude and therefore of the same order as the zeroth-order terms, so it is not a correction to the eikonal equation but a correction to the amplitude's equation. That is why the corner's gauge sector is exact and empty: what it can describe exactly is the commuting wave, and the commuting wave has no self-interaction to describe. The count is preserved — two polarisations per label at $k^2=0$, thirty in all — because the corner changes no kinematics; what it drops is the amplitude's back-reaction, which is where the thirty's interactions live.

### 5. What the corner cannot supply

No caustic: at one, $\partial^2A/A$ is not small and the second-derivative term is comparable to the eikonal term, so the two equations fail together — the failure is the corner's and not the theory's, since the field equation still holds and the parametrisation stops being useful. No interference between rays: the corner propagates one phase along one ray, two rays meeting require the amplitude to be a sum, and a sum of two WKB solutions is not a WKB solution of the same form. No statement below $M_{\mathrm{VR}}$: the corner's small parameter is the amplitude's variation, and at a condensate the amplitude is constant by definition, so the corner is exact there and trivial — the interesting regime is the phase's. And no loop: the gradient count is not a loop count, so the corner is not a weak-coupling approximation and composes with the loop cut instead of replacing it. The objection that an error $\partial^2A/A$ is unquantified is answered by the error being a derivative count and not a number — the ratio of the amplitude's scale to the phase's, small exactly when the rays are well defined; a corner is allowed a conditional error, and this one's condition is stated.

## Five-Sentence Summary

1. One substitution — a slow Hermitian amplitude times a fast phase — turns one field equation into an eikonal equation and a transport equation, the first carrying the mass shell and the second the current.
2. The eikonal equation is Hamilton–Jacobi with $m^2_{\mathrm{eff}}=V'(A)/A=\mu_{\Xi}+4\mu_s+2\Lambda_4A^2+\cdots$ on the trace direction, so the phase is faster where the field is larger, and the corner has rays but no worldlines.
3. The potential enters the phase additively as $\chi=-\frac{2\pi}{hv}\int V\,dz$ and does not bend the ray, and phases do not superimpose because the equation is nonlinear.
4. The transport is current conservation, four label laws that coincide only at the vacuum, the one-phase assumption being a choice.
5. The gauge sector is exact only for commuting waves, so it is exact and empty, and the corner has no caustic, no interference, nothing to say below $M_{\mathrm{VR}}$ and no loop.

## One-Sentence Version

Substituting one fast phase and one slow amplitude into the action yields an eikonal equation whose effective mass is the potential's slope over the amplitude and a transport equation that is current conservation, with an error that is the amplitude's second derivative and a validity that is conditional.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph; the corpus-convention remark on $h$ in the corner's phase shift beyond the one display.

Kept: both boxed equations; the ansatz with all three symbols glossed; the expanded kinetic term; the gradient counting; the one-mode-at-a-time and not-a-chart arguments; the exact rearrangement; $m^2_{\mathrm{eff}}$ and its trace-direction expansion; both ray-velocity forms; the phase shift $\chi$ and the no-bending statement; the no-superposition objection; the current identity; the four label laws and the one-phase choice; the plane-wave ansatz with its commuting condition; the exchange-order remark; the thirty-polarisation count; all four refusals; and the conditional-error reply.
