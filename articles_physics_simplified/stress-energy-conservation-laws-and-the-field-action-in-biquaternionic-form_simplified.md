# __Stress–Energy, Conservation Laws and the Field Action in Biquaternionic Form: The Canonical Tensor, Its Improvement and Its Ambiguity (simplified)__

----> <a href="../articles_physics/stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In a Lagrangian field theory the stress–energy tensor is not an independent input: it is the Noether current of translation invariance, so the same action that yields the field equations also yields the ten components of $T_{\imath\jmath}$ and the on-shell law $\sum_{\imath}\partial T_{\imath\jmath}/\partial R_{\imath}=0$ — and because the canonical tensor is not symmetric when the field carries spin, Belinfante's and Rosenfeld's superpotential symmetrises it, at the price of moving the spin into the angular-momentum current and leaving a superpotential ambiguity that only a constitutive statement can close.

## The Load-Bearing Ideas

### 1. The tensor is the current of translation

With the action $S[\tilde\Xi]=\int\mathcal{L}(\tilde\Xi,\partial\tilde\Xi/\partial R_{\imath})d^{4}r$ and $d^{4}r=c\,dr'_{t}dr_{x}dr_{y}dr_{z}$, the field equation is the stationarity condition, and the ten components of $T_{\imath\jmath}$ follow from the same action by Noether's theorem; the conservation law is the on-shell statement of that invariance. The biquaternion framework adds nothing to the logic but gives the objects a home — the stress–energy of a biquaternion-valued field is built from the algebra's bilinear form — and the construction is general across rungs, since the tensor is the translation current of whatever density the rung supplies; what is column-dependent is the improvement term, absent at the scalar rung, a polarization term at Proca, the spin term at Dirac, and the trace of the matrix stress at the matrix rung.

### 2. The scalar tensor, positive by construction

For a real scalar field with the Lagrangian $\mathcal{L}_{\xi}$, the conserved symmetric tensor with positive energy is

$$
T_{\imath\jmath}=\frac{\partial\xi}{\partial R_{\imath}}\frac{\partial\xi}{\partial R_{\jmath}}+\delta_{\imath\jmath}\mathcal{L}_{\xi},
$$

the sign being the one that makes $T_{tt}>0$ (the canonical Noether tensor is its negative, the two differing only by that overall sign), with components

$$
T_{tt}=\frac{1}{2c^{2}}\Bigl(\frac{\partial\xi}{\partial r'_{t}}\Bigr)^{2}+\frac12(\vec\nabla_{\Phi}\xi)^{2}+\frac12(2\pi\nu_{m})^{2}\xi^{2}>0,
$$

$$
T_{tk}=T_{kt}=-\frac1c\frac{\partial\xi}{\partial r'_{t}}\frac{\partial\xi}{\partial R_{\imath}},\qquad
T_{j\imath}=\frac{\partial\xi}{\partial R_{j}}\frac{\partial\xi}{\partial R_{\imath}}+\delta_{j\imath}\Bigl(\frac{1}{2c^{2}}\Bigl(\frac{\partial\xi}{\partial r'_{t}}\Bigr)^{2}-\frac12(\vec\nabla_{\Phi}\xi)^{2}-\frac12(2\pi\nu_{m})^{2}\xi^{2}\Bigr),
$$

and for a right-moving massless wave $\xi=f(x-r'_{t})$ these reduce to $T_{tt}=T_{xx}=(\partial\xi/\partial r_{x})^{2}$ and $T_{tx}=T_{tt}$ — the null-field pattern of a single traveling wave. The energy density is manifestly positive, a sum of three squares; the conservation law makes $P_{\jmath}=\frac1c\int T_{t\jmath}\,d^{3}r$ time-independent, by integrating over a spatial volume and using the vanishing of the flux at infinity. The check used the superposition $\xi=\cos(2\pi\nu_{\Phi x}r_{x}-\omega_{1}r'_{t}/c)+0.6\cos(2\pi\nu_{\Phi y}r_{y}-\omega_{2}r'_{t}/c)$ with $\vec\nu_{1}=(1.1,0,0)$, $\vec\nu_{2}=(0,0.9,0)$, $2\pi\nu_{m}=1.3$ in inverse length and each $\omega_{i}^{2}=4\pi^{2}\vec\nu_{i}^{2}+(2\pi\nu_{m})^{2}$, so both modes are on shell: second-order finite differences with step $10^{-3}$ at $r'_{t}=0.7$, $(r_{x},r_{y},r_{z})=(0.3,-0.5,0.2)$ gave residuals of order $10^{-6}$ for all four $\jmath$ — the $O(h^{2})$ discretisation error — and $T_{tt}=3.37>0$ at that event, with the cross terms between the two modes, the content of the check, cancelling as they must for a conserved bilinear of on-shell fields.

### 3. Why the canonical tensor fails when there is spin

A scalar field has no spin, so its canonical tensor is already symmetric — the two derivative terms are symmetric under $\imath\leftrightarrow\jmath$ and the last is diagonal — and the improvement's work starts where the spin does. Let the field carry an index and the density a first derivative of it: the derivative terms now come with a matrix between them, which need not be symmetric in its pair of derivative slots, and the result is sixteen independent entries before the improvement, not ten. The asymmetry is not a defect: for the angular-momentum current $L_{\imath\jmath\rho}=x_{\jmath}T_{\imath\rho}-x_{\rho}T_{\imath\jmath}+S_{\imath\jmath\rho}$, the vanishing of $\sum_{\imath}\partial_{\imath}L_{\imath\jmath\rho}$, using $\sum_{\imath}\partial_{\imath}T_{\imath\jmath}=0$, gives

$$
T_{\jmath\rho}-T_{\rho\jmath}=-\sum_{\imath}\partial_{\imath}S_{\imath\jmath\rho}:
$$

the antisymmetric part of the canonical tensor is minus the divergence of the spin density — orbital angular momentum $x\wedge T$ is conserved only if $T$ is symmetric, and when it is not the shortfall is exactly the torque the spin density exerts as it flows, which is why the asymmetry is a torque density and why the fluid block cares.

### 4. The improvement, and the three readers who force it

Add the divergence of a three-index object $X$, $T_{\mathrm{B},\imath\jmath}=T_{\imath\jmath}+\sum_{\rho}\partial_{\rho}X_{\imath\rho\jmath}$ with $X_{\imath\rho\jmath}=-X_{\rho\imath\jmath}$ built linearly from the spin density: conservation is preserved, because the added divergence is a double divergence of an object antisymmetric in $(\imath,\rho)$ and the two derivatives are symmetric, and the total four-momentum is preserved because the added term is a total divergence. Requiring symmetry fixes the coefficient: one algebraic equation for $X$ in terms of $S$, whose solution is the Belinfante–Rosenfeld expression with coefficient $\tfrac12$ and index symmetrisations, unique once terms with more derivatives are forbidden. After it the antisymmetric part is zero, so $\sum_{\imath}\partial_{\imath}S_{\imath\jmath\rho}=0$: the spin current is conserved by itself, the exchange with orbital angular momentum having been absorbed into a redefinition of the stress — the physics unchanged, the bookkeeping changed.

| reader | what it requires | why the canonical tensor fails it |
|---|---|---|
| gravity | the source of the Einstein equation is symmetric, because the Einstein tensor is | an asymmetric source makes the field equations inconsistent; the antisymmetric part has nowhere to go |
| the fluid | the stress across a surface is symmetric, its isotropic part being the pressure | an antisymmetric stress is a couple stress, felt as a torque on a volume element, not a pressure |
| the algebra | a symmetric rank-two tensor has ten components; the biquaternion carries eight | only the time row — four components, one biquaternion in $\mathbb{B}_{\Psi}$ — can be displayed, and that row is well defined only for the symmetric tensor |

The third reader is the corpus's own reason for packaging as it does: $\tilde\Sigma_{\Psi}=\mathcal{H}e_{t}+\frac{i}{c}\vec S$ is the time row of the symmetric tensor, with $T_{00}=\mathcal{H}$ and $T_{0\imath}=S_{\imath}/c$ — a single biquaternion suffices because the row has four independent entries, and the row is the right object because the tensor is symmetric.

### 5. The ambiguity that survives

Symmetry and conservation do not fix the stress: any further superpotential with the right antisymmetries can be added, $T_{\imath\jmath}\mapsto T_{\imath\jmath}+\sum_{\rho}\partial_{\rho}(X_{\imath\rho\jmath}+\sum_{\sigma}\partial_{\sigma}Y_{\imath\rho\sigma\jmath})$, preserving the total momentum, the conservation law and the symmetry — so the stress at a point is not an observable of the field alone; only its divergence and its integral are. The standard illustration is the conformal improvement, $\frac16(\partial_{\imath}\partial_{\jmath}-\varepsilon_{\imath}\delta_{\imath\jmath}\Box_{\Phi})(\xi^{*}\xi)$, which is symmetric and makes the trace vanish for a massless field — what a conformal theory requires and the canonical tensor does not deliver — so even the symmetric tensor has a physically meaningful ambiguity, fixed by the symmetry one wants the stress to manifest and not by the field equations. Hence the three positions: the total four-momentum of a localised field is unambiguous; the local energy density and flux are ambiguous up to a superpotential; and the fluid's pressure at a point is unambiguous only relative to a constitutive statement — which is not a defect but the reason the fluid block has a constitutive section, since a stress fixed by the field alone would need no equation of state.

### 6. What a surface element feels, and what is not a superpotential

The force a small surface with normal $\vec n$ transmits per unit area is $\sum_{\jmath}T_{\imath\jmath}n_{\jmath}$: the symmetric part is a pressure and a shear, the antisymmetric part a torque per unit area, which an ordinary fluid does not transmit — so an ordinary fluid's stress is symmetric, and the canonical tensor of a spinning field is not the ordinary fluid's stress. A fluid that does transmit the torque has a spin density and a couple stress, and the two fluid classes are distinguished by whether the antisymmetric part is kept — exactly the distinction between the canonical and the improved tensor; and the Frenkel condition $\sum_{\rho}S_{\imath\jmath\rho}u_{\rho}=0$ plays the role the superpotential choice plays in the field, both removing a redundancy in where the angular momentum is booked and neither changing the total. The Korteweg stress and the quantum potential's pressure are *not* superpotential ambiguities: they come from a gradient energy in the density and change the total energy, not merely its distribution — telling the two apart is the article's practical use, since a term that changes the energy is constitutive and a term that does not is a choice of bookkeeping.

### 7. The electromagnetic tensor as one algebraic bilinear

With the material basis $\mathcal{E}_{\imath}\in\{ie_{t},\vec e_{x},\vec e_{y},\vec e_{z}\}$, the improved electromagnetic stress has the closed form $\mathsf{T}_{\imath\jmath}=\frac12\mathrm{Sc}(\tilde F\mathcal{E}_{\imath}\tilde F^{*}\mathcal{E}_{\jmath})$, a bigeneral quaternionic bilinear in the field strength $\tilde F=i\vec E-c\vec B$ with the basis elements supplying the two vector directions of the two indices — symmetric, traceless, conserved, with the source term coupling it to matter. The sign warning: in the $ir'_{t}$ convention the mixed component $\mathsf{T}_{00}$ carries a sign, $\mathsf{T}_{00}=-W$ while the physical energy density is $T_{tt}=W=\frac12(\epsilon\vec E^{2}+\mu\vec H^{2})$, and the article keeps the same convention for the scalar field and states it at each tensor so the two fields compare without a sign discrepancy.

### 8. The element carries eight of the ten, and three readings extract it

A symmetric rank-two tensor has ten independent components; an element of $\mathbb{B}$ has eight real ones. So the element is **the time row**, the density plus the three flux components; the three momentum densities are the same numbers by symmetry, and the pressure is the trace of the spatial block, read in the fluid frame. Two factors in $\tilde\Sigma_\Psi=\mathcal H e_t+(i/c)\vec S$ are forced and not conventional: the $i$ gives Hermiticity and a real energy law, the $1/c$ gives the dimension. The element is therefore Hermitian, so a material field's stress lives in the **informational** sector.

Three readings exhaust it:

| reading | what it returns |
|---|---|
| $\mathrm{Sc}(\tilde\Sigma_\Psi)$ | the energy density $\mathcal H$; basis-fixed, because a change of basis mixes the four coefficients |
| $\langle\tilde\Sigma_\Psi\rangle_{\natural}=\mathcal H^{2}-\lvert\vec S\rvert^{2}/c^{2}$ | the dominant-energy condition: non-negative norm says no energy flows faster than $c$ relative to the density carrying it |
| the same norm set to zero | the zero-divisor cone: a massless mode has $\mathcal H=\lvert\vec S\rvert/c$ identically, and no massive mode reaches it |

The spinor's asymmetry is none of the three: it is minus the divergence of the spin density, a total divergence, and it contributes nothing to the total energy and momentum — so the spin gets **no second slot**.

## What the Article Does Not Claim

- It does not give a unique local stress: the improvement fixes it only up to a superpotential, and physics fixes the rest only through a constitutive statement.
- It does not derive the equation of state: the improved tensor supplies the flux, while the relation between pressure and density is a separate functional.
- It does not claim the Korteweg and quantum-pressure terms are bookkeeping ambiguities — they change the energy.
- It does not claim a scalar display transposes to another rung: a reader who does so gets the symmetric tensor right and the improvement term wrong.

## Five-Sentence Summary

1. The stress–energy tensor is the Noether current of translation invariance, so the action gives both the field equations and $T_{\imath\jmath}$ with $\sum_{\imath}\partial_{\imath}T_{\imath\jmath}=0$ on shell.
2. The scalar tensor is a sum of three squares with $T_{tt}>0$, verified on a two-mode on-shell superposition with residuals of order $10^{-6}$ and $T_{tt}=3.37$.
3. A field carrying an index has a sixteen-entry canonical tensor whose antisymmetric part is minus the divergence of the spin density, so orbital angular momentum alone is not conserved.
4. The Belinfante–Rosenfeld superpotential symmetrises it while preserving conservation and total momentum, after which the spin current is conserved by itself — forced by gravity, the fluid and the algebra's four-component row.
5. A superpotential ambiguity survives, including the conformal improvement $\frac16(\partial\partial-\varepsilon\delta\Box_{\Phi})(\xi^{*}\xi)$, so only the total momentum and divergence are unambiguous and the pressure needs a constitutive statement.

## One-Sentence Version

The stress–energy tensor follows from translation invariance as a Noether current, is symmetric only after the Belinfante–Rosenfeld improvement moves the spin into the angular-momentum current, and remains ambiguous at a point up to a superpotential — which is why a fluid's pressure requires a constitutive statement.

## What This Simplification Omits

- The introduction's framing of the subcategory, the Euler–Lagrange derivations for both actions, the full component table and proof for the electromagnetic bilinear including its source term, the field-and-matter conservation law section, the open questions, the "what the algebra supplies and what is transcribed" section, the summary of notation, the summary, and the further reading.

Kept: the Noether origin with the conservation law and the column-dependence of the improvement term; the scalar tensor with all components, the null-wave reduction, the positivity, the four-momentum integral and the full numerical check with its wave numbers, step, residuals and $T_{tt}$; the sixteen-versus-ten count and the spin-divergence identity with the torque reading; the improvement with its two preserved properties, the $\tfrac12$ coefficient, the spin-current consequence and the three-reader table with the $\tilde\Sigma_{\Psi}$ row reading; the surviving ambiguity with the conformal improvement and the three positions; the surface-element reading with the spin-fluid and Frenkel comparison and the Korteweg distinction; and the electromagnetic bilinear with the $\mathsf{T}_{00}=-W$ warning.
