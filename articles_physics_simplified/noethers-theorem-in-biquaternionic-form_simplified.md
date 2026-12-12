# __Noether's Theorem in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/noethers-theorem-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every continuous symmetry of the action gives a conserved current whose divergence is the field equation contracted with the symmetry variation, and the biquaternion algebra fixes only the form — which subspace the conserved object lives in — so the central phase gives $\tilde{J}_{\Phi}=i[(\tilde\nabla_{\Phi}\tilde\Xi^{*})\tilde\Xi-\tilde\Xi^{*}(\tilde\nabla_{\Phi}\tilde\Xi)]$ in the material sector, translation gives $\tilde{P}_{\Phi}=m\tilde V_{\Phi}$, and Lorentz gives a bivector.

## The Load-Bearing Ideas

| symmetry | conserved object | where it lives |
|---|---|---|
| internal: central phase $\tilde\Xi\mapsto e^{i\theta_{\mathrm{cen}}}\tilde\Xi$ | the current $\tilde{J}_{\Phi}$ | $\mathbb{B}_{\Phi}$, the material sector |
| spacetime: translation, particle | four-momentum $\tilde{P}_{\Phi}=m\tilde V_{\Phi}$ | a vector in $\mathbb{B}_{\Phi}$ |
| spacetime: translation, field | canonical $T_{\imath\jmath}$ | rank two; not one biquaternion |
| spacetime: Lorentz, particle | angular-momentum bivector $\tilde L$ | the bivector, as the field strength |
| spacetime: Lorentz, field | $L_{\imath\jmath\rho}$ | rank three; not a biquaternion |

### 1. The identity behind every display

The theorem is universal and the columns are not: for any carrier the current's divergence is the field equation contracted with the symmetry variation, and what the rung fixes is the pairing the current is read with — the Hermitian form for the complex scalar, the spinor bilinear for Dirac, the weighted vector sum for Proca, the trace for the matrix rung. For an internal symmetry there is a current biquaternion $\tilde J_{\Phi}=J_{t}e_{t}+\sum_{\imath}J_{\imath}\vec e_{\imath}$ with $\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde J_{\Phi})=0$ on shell, the framework form of $\sum_{\imath}\partial J_{\imath}/\partial R_{\imath}=0$; for a spacetime symmetry the same construction applied to a transformation that moves the point yields a current with one index per generator — the energy–momentum for translations, the angular momentum for Lorentz — and the two forms differ only in what the symmetry variation acts on. The algebra supplies the home of each object and makes the divergence identities compact; it does not supply a symmetry the action did not already have, nor a conservation law beyond those the symmetries give, nor couplings or masses.

### 2. The central-phase current

Multiplication of a complex biquaternion field by a central phase gives

$$
\tilde{J}_{\Phi}=i\Bigl[(\tilde\nabla_{\Phi}\tilde\Xi^{*})\tilde\Xi-\tilde\Xi^{*}(\tilde\nabla_{\Phi}\tilde\Xi)\Bigr],
$$

which lies in $\mathbb{B}_{\Phi}$ and satisfies $\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde J_{\Phi})=i\,\mathrm{Sc}[(\Box_{\Phi}\tilde\Xi^{*})\tilde\Xi-\tilde\Xi^{*}(\Box_{\Phi}\tilde\Xi)]$, vanishing whenever the field obeys the Klein–Gordon equation — the sign of $\tilde J_{\Phi}$ being the one for which the charge density of a positive-frequency wave is positive. The conservation was checked on three cases and not on a plane wave, which is a trap: for $\tilde\Xi=\tilde\Xi_{0}\exp(-i\theta_{\mathrm{pwp}})$ the current is constant, so its divergence vanishes whether or not the field is on shell, and the plane wave that suggests the formula cannot test it. The checks were a superposition of three on-shell plane waves with $(\lvert 2\pi\vec\nu_{\Phi}\rvert,\omega)=(0,1),(\tfrac34,\tfrac54),(\tfrac{5}{12},\tfrac{13}{12})$, all satisfying $\omega^{2}=4\pi^{2}\nu_{\Phi}^{2}+4\pi^{2}\nu_{m}^{2}$, and amplitudes $1,\tfrac12,\tfrac13$, whose non-constant cross terms cancel identically; a standing wave $\tilde\Xi=\sin(2\pi\nu_{\Phi,x}x)\cos(\omega r'_{t})+i\sin(2\pi\nu_{\Phi,x}x)\sin(\omega r'_{t})$, on shell and not a plane wave, again cancelling identically; and an off-shell field, where the difference between the two sides reduces to zero identically and the divergence is $2\,\mathrm{Im}(\tilde\Xi^{*}\Box_{\Phi}\tilde\Xi)$ — the honest statement that the current is conserved whenever the field equation holds, and that off shell its divergence *is* the field equation. Comparing with the current the parent states, $\rho=\frac{i}{2m}(\tilde\Xi^{*}\partial_{t}\tilde\Xi-\tilde\Xi\partial_{t}\tilde\Xi^{*})$ and $\vec j=-\frac{i}{4\pi\nu_{m}}(\tilde\Xi^{*}\vec\nabla_{\Phi}\tilde\Xi-\tilde\Xi\vec\nabla_{\Phi}\tilde\Xi^{*})$, that current equals $+\frac{1}{4\pi\nu_{m}}\tilde J_{\Phi}$ — the derivation reproduces it up to the constant a current may always be multiplied by, and adds *why* the combination is the conserved one: it is forced by the phase symmetry rather than chosen. The Maxwell source is the same object: $Z\,\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde J_{\Phi})=\partial_{t}\rho/\epsilon+Z\,\mathrm{div}\,\vec J$, so the integrability condition and the continuity equation are one equation, and the localized redundancy of minimal coupling is the localization of the symmetry that produces the current.

### 3. The Dirac field, and the axial current

The same phase is a symmetry of the massive Dirac field and acts on both chiral parts alike — the central phase multiplies $\tilde\Xi_{L}$ and $\tilde\Xi_{R}$ by the same factor, which is why it survives the mass term — while the axial rotation multiplies them by opposite factors and does not. Hence the components $j_{\imath}=\mathrm{Sc}(\tilde\Xi^{*}e_{\imath}\tilde\Xi\,b_{\imath})$ with $b_{t}=e_{t}$ and $b_{\imath}=\vec e_{z}$ are conserved at every mass, and the axial current is conserved only at $m=0$ — a single phrase, "the phase symmetry of the Dirac field", would hide precisely the difference the axial current tests.

### 4. Translation: the four-momentum, and the defect in the naive sum

The particle action depends on $\tilde R_{\Phi}$ only through $d\tilde R_{\Phi}$, so a constant shift is a symmetry, and the Noether charges are $\vec p=\partial\,\mathrm{Lag}/\partial\vec v=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ and $E=\vec p\cdot\vec v-\mathrm{Lag}=m\cosh\theta_{\mathrm{rap}}$, combining into

$$
\tilde P_{\Phi}=m\tilde V_{\Phi}=iE e_{t}+\vec p,\qquad \tilde V_{\Phi}=\gamma(i\,e_{t}+\vec v),\qquad \gamma=\cosh\theta_{\mathrm{rap}},\quad \vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
$$

with the mass-shell relation $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-(E)^{2}+\vec p^{2}=-m^{2}$ following from $E^{2}=\vec p^{2}+m^{2}$. The boost check: with $\vec p=(0.6,0,0)$ and $E=\sqrt{1.36}$ in units of the mass $m$, and the rotor $\tilde U=\cosh(\theta_{\mathrm{rap}}/2)+i\sinh(\theta_{\mathrm{rap}}/2)\vec e_{x}$ at $\theta_{\mathrm{rap}}=1.2$ acting as $\tilde U\tilde P_{\Phi}\tilde U^{*}$, the result is $E'=1.206$ and $p'_{x}=-0.674$ — the component formulas $E'=\cosh\theta_{\mathrm{rap}}E-\sinh\theta_{\mathrm{rap}}p_{x}$ and $p'_{x}=\cosh\theta_{\mathrm{rap}}p_{x}-\sinh\theta_{\mathrm{rap}}E$ — and the biquaternion norm is $-1$ in both frames, confirming the charge transforms as a four-vector.

For a system the conserved object is the total four-momentum, $\tilde P_{\Phi,\mathrm{tot}}=\sum_{a}\tilde P_{\Phi,a}$ with $d\tilde P_{\Phi,\mathrm{tot}}/dt'=d\tilde P_{\Phi,\mathrm{tot}}/dr'_{t}=0$, a vanishing *coordinate*-time derivative. The defect: the parent defines the four-force by the *proper*-time derivative, $\tilde{\mathcal F}_{\Phi,\mathrm{frc},a}=d\tilde P_{\Phi,a}/d\tau_{a}$, and since $d\tau_{a}=dr'_{t}/(\gamma_{a})$, the sum $\sum_{a}\tilde{\mathcal F}_{\mathrm{frc},a}$ equals $d\tilde P_{\Phi,\mathrm{tot}}/dt'$ only when all the $\gamma_{a}$ agree; the correct statement is $\sum_{a}\frac{1}{\gamma_{a}}\tilde{\mathcal F}_{\mathrm{frc},a}=d\tilde P_{\Phi,\mathrm{tot}}/dr'_{t}=0$, or in integrated form $\sum_{\mathrm{in}}\tilde P_{\Phi}=\sum_{\mathrm{out}}\tilde P_{\Phi}$. The numerical witness: two bodies exchanging $d\tilde P_{\Phi,2}/dr'_{t}=-d\tilde P_{\Phi,1}/dr'_{t}=ie_{t}+\vec e_{x}$ with $\gamma_{1}=5/3$ and $\gamma_{2}=5/4$ have $d\tilde P_{\Phi,\mathrm{tot}}/dr'_{t}=0$ but $\tilde{\mathcal F}_{\mathrm{frc},1}+\tilde{\mathcal F}_{\mathrm{frc},2}=(\gamma_{2}-\gamma_{1})(ie_{t}+\vec e_{x})=-\frac{5}{12}(ie_{t}+\vec e_{x})\neq0$; and for the collision with $E_{1}=3m$ at $\theta^{*}=90^{\circ}$ the total four-momenta in and out agree component by component in the laboratory.

On a plane wave a translation acts by a central phase: with $\tilde\Xi=\tilde\Xi_{0}\exp(-i\theta_{\mathrm{pwp}})$ and $\theta_{\mathrm{pwp}}=2\pi\vec\nu_{\Phi}\cdot\vec r-\omega r'_{t}$, $\tilde\Xi|_{\tilde R_{\Phi}+\tilde R_{\Phi,0}}=\exp(i\,\mathrm{Sc}(\tilde P_{\Phi}\tilde R_{\Phi,0}^{\natural}))\tilde\Xi|_{\tilde R_{\Phi}}$, whose multiplier is central and of unit modulus because $\mathrm{Sc}(\tilde P_{\Phi}\tilde R_{\Phi,0}^{\natural})=\langle\tilde P_{\Phi},\tilde R_{\Phi,0}\rangle_{\natural}$ is real. What makes it a phase is the $i$: for $\tilde P_{\Phi}=2ie_{t}+0.7\vec e_{x}-0.3\vec e_{y}+0.5\vec e_{z}$ and $\tilde R_{\Phi,0}=0.4ie_{t}+0.25\vec e_{x}-0.35\vec e_{y}+0.15\vec e_{z}$ one has $\mathrm{Sc}(\tilde P_{\Phi}\tilde R_{\Phi,0}^{\natural})=-0.445$ and multiplier $\exp(-0.445i)$ of modulus $1$, whereas $\exp(-0.445)=0.641$ is a dilation and not a phase at all. The $\natural$ inside the pairing must be the one the wave itself carries: the unconjugated $\mathrm{Sc}(\tilde P_{\Phi}\tilde R_{\Phi,0})$ belongs to the opposite sign convention for $\vec\nu_{\Phi}$ and mixing the two flips the sign of $\vec\nu_{\Phi}\cdot\tilde R_{0}$ alone. The phase is the finite form of the translation subgroup; its infinitesimal generator is $\partial/\partial R_{\imath}$, and it is not a rotor.

### 5. The field's energy–momentum and the Lorentz currents

The same translation symmetry applied to the field gives the canonical tensor

$$
T_{\imath\jmath}=\frac{\partial\xi_{\mathrm{scl}}^{*}}{\partial x_{\imath}}\frac{\partial\xi_{\mathrm{scl}}}{\partial x_{\jmath}}+\frac{\partial\xi_{\mathrm{scl}}}{\partial x_{\imath}}\frac{\partial\xi_{\mathrm{scl}}^{*}}{\partial x_{\jmath}}+\varepsilon_{\imath}\delta_{\imath\jmath}\mathcal{L}_{\mathrm{scl},\xi},
$$

with $x_{\imath}=(r'_{t},r_{x},r_{y},r_{z})$ the real coordinates (the $i$ of $Q_{t}=iq'_{t}$ removed), both indices low, and the coefficient $\mathrm{Sc}(e_{\imath}e_{\jmath})=\varepsilon_{\imath}\delta_{\imath\jmath}$ plus on the time entry and minus on the three space entries. The identity behind it is the chain rule for $\partial_{\jmath}\mathcal{L}_{\mathrm{scl},\xi}$, which holds with no remainder because the Lagrangian has no explicit $x$-dependence — that absence *is* the translation invariance — the second-derivative terms cancelling against the first two terms of $T_{\imath\jmath}$ and the remainder of the divergence being the field equation contracted with the variation. The tensor is rank two and is not written as one biquaternion; for Maxwell its time row occupies $\mathbb{B}_{\Psi}$. For Lorentz invariance the particle's conserved quantity is $L_{\imath\jmath}=x_{\imath}p_{\jmath}-x_{\jmath}p_{\imath}$ with $dL_{\imath\jmath}/d\tau=0$, packaged as the bivector $\tilde L=\frac12\sum_{\imath,\jmath}L_{\imath\jmath}e_{\imath}^{\natural}e_{\jmath}$ — the same construction that packages the field strength, the six independent components being the angular momentum and the boost charges; the field's Lorentz current is rank three, $L_{\imath\jmath\rho}=x_{\jmath}T_{\imath\rho}-x_{\rho}T_{\imath\jmath}+S_{\imath\jmath\rho}$, and being rank three it is neither a biquaternion nor a single bilinear, with the spin term vanishing for the classical scalar field.

## What the Article Does Not Claim

- It does not claim the algebra adds physics: the theorem is standard, and the packaging is a representation-theoretic statement about which subspace carries which object — the physical reading of the currents is the standard interpretation, not an extra postulate.
- It does not claim a scalar display is general: two columns are worked, the scalar and the Dirac, and at a rung whose values do not commute the order of the factors in the bilinear changes the current.
- It does not claim the four-force sum is conserved unless all the Lorentz factors agree, and it does not claim the unconjugated pairing is equivalent to the conjugated one.

## Five-Sentence Summary

1. The divergence of a Noether current is the field equation contracted with the symmetry variation, and the rung fixes only the pairing the current is read with.
2. The central phase gives $\tilde J_{\Phi}=i[(\tilde\nabla_{\Phi}\tilde\Xi^{*})\tilde\Xi-\tilde\Xi^{*}\tilde\nabla_{\Phi}\tilde\Xi]$ in the material sector, conserved on shell and verified on a superposition, a standing wave and an off-shell field.
3. For Dirac the vector current is conserved at every mass while the axial one only at $m=0$, because the phase acts on both chiral parts alike.
4. Translation gives $\tilde P_{\Phi}=m\tilde V_{\Phi}$ with $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2}$, conserved as a total over a system, and acting on a plane wave by the central phase $\exp(i\,\mathrm{Sc}(\tilde P_{\Phi}\tilde R_{\Phi,0}^{\natural}))$.
5. The field's translation current is the rank-two canonical tensor and its Lorentz current rank three, with the particle's angular momentum a bivector.

## One-Sentence Version

Noether's theorem transcribes into the algebra with each conserved object assigned its subspace — current in $\mathbb{B}_{\Phi}$, four-momentum a vector, angular momentum a bivector, energy–momentum rank two — while the physics and the symmetries remain exactly those of the standard theorem.

## What This Simplification Omits

- The full conventions section (the four conjugations, the sectors, the pairings' inertia $(4,4)$ and $(8,0)$, the imaginary temporal derivative and the units), the derivation of the phase variation in full, the current's sector proof, the Dirac chiral-pair derivation, the Maxwell packaging details, the caution on the $ir'_{t}$ convention, the Pauli gamma appendix, the open questions, the summary of notation, the summary, and the further reading.

Kept: the identity behind every display with the pairing list and the subspace table; the central-phase current with its conservation identity, the plane-wave trap, all three checks with their wave numbers and amplitudes, the comparison with the parent current at $\frac{1}{4\pi\nu_{m}}$ and the Maxwell source identity; the Dirac vector and axial statements; the particle charge with $\vec p$, $E$, the mass-shell relation, the boost check at $\theta_{\mathrm{rap}}=1.2$ giving $1.206$ and $-0.674$, the corrected total-momentum law with the $\gamma_{1}=5/3$, $\gamma_{2}=5/4$ witness and the $3m$, $90^{\circ}$ collision; the plane-wave phase with the $-0.445$ and $0.641$ values and the pairing warning; the canonical tensor with its coefficient and chain-rule identity; and the bivector and rank-three Lorentz currents.
