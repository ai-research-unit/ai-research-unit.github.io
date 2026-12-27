# __The Effective Optical Metric of the Local Complex Structure (simplified)__

----> <a href="../articles_physics/the-effective-optical-metric-of-the-local-complex-structure.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In a static medium the framework's local metric $-c^2dt^{\prime 2}+dr_x^2+dr_y^2+dr_z^2$ is exactly Gordon's optical metric, with the refractive index equal to the inverse of the algebra's own scale, $n=1/c$ — an identity verified to $10^{-14}$ or better that holds only for the conformal half of the optical geometry, not for the drag of a moving medium and not for birefringence.

**Symbols:** $\tilde Q$ the biquaternionic position, $r_t^{\prime}=ct^{\prime}$ the temporal length, $\langle d\tilde Q\rangle_\natural=-d{r_t^{\prime}}^2+d\vec r^2$ the interval of inertia $(3,1)$; $\epsilon$, $\mu$ the medium constants, $c=1/\sqrt{\epsilon\mu}$; $n=1/c$ the refractive index; $g_{\mathrm J}$ Gordon's metric, $v_{\imath}$ the coefficient list of the material four-velocity element $\tilde V_\Phi=v_t e_t+\sum_{\imath}v_{\imath}\vec e_{\imath}$, with $\sum_{\imath} v_{\imath} v_{\imath}=-1$.

## The Load-Bearing Ideas

### 1. The framework reads a metric off the algebra

The local complex structure identifies the temporal direction with the imaginary scalar generator, $r_t^{\prime}\mapsto ir_t^{\prime}e_t$, with $c$ the local speed, and it induces at each point the quadratic form $\langle d\tilde Q\rangle_\natural=(idr_t^{\prime})^2+dr_x^2+dr_y^2+dr_z^2=-d{r_t^{\prime}}^2+dr_x^2+dr_y^2+dr_z^2$ of inertia $(3,1)$. So the framework reads a Lorentzian metric off the algebra rather than postulating it, in the unit form: in the length coordinate the temporal coefficient is $1$ and the cone is the $45^\circ$ cone. A medium with index $n$ already has an effective geometry — Gordon's optical metric — and the question is whether the two coincide.

### 2. The static case: the two metrics are the same quadratic form

For a medium at rest, $\tilde V_\Phi=i e_t$ has coefficient list $v_{\imath}=(i,0,0,0)$, so Gordon's interval is $-\frac{1}{n^2}d{r_t^{\prime}}^2+dr_x^2+dr_y^2+dr_z^2$, whose N-null cone gives coordinate speed $1/n$ — the optical metric reproduces the medium's light speed by construction. The framework's interval is $-c^2dt^{\prime 2}+dr_x^2+dr_y^2+dr_z^2$ with $c=1/\sqrt{\epsilon\mu}$ and $t^{\prime}=r_t^{\prime}/c$, while the static Gordon interval is $-\frac{1}{n^2}dt^{\prime 2}+dr_x^2+dr_y^2+dr_z^2$; with $n=1/c$, so that $1/n^2=c^2$, the two are not merely similar or conformally related but the same quadratic form in the time coordinate. The agreement was checked numerically for $n=1.00$, $1.50$, $2.00$ and $3.30$, to $10^{-14}$ or better, and it fixes the identification $n=1/c$. The reason is structural, not coincidental: Gordon's static conformal factor is $1/n^2=1/(\epsilon\mu)$ in vacuum units and the framework's $dt^{\prime 2}$ coefficient is $c^2=1/(\epsilon\mu)$ — the same expression, so they coincide once $n$ is read as the inverse of the algebra's scale. The N-null cone of the framework's form is the zero-divisor cone of the algebra at the point; in the length coordinate that cone is the fixed $45^\circ$ cone, $|d\vec r/dr_t^{\prime}|=1$, and it carries no $c$, since it is the cone of the algebra itself.

### 3. Three boundaries

First, the moving medium. Gordon's metric for a medium in motion has off-diagonal terms: for $n=1.5$ moving at $\tanh\theta_{\mathrm{rap}}=0.3$, so $\cosh\theta_{\mathrm{rap}}=1.048$, the computed entries are $g_{\mathrm J,ti}=(-0.183150,\,0,\,0)$, and these are the terms responsible for Fresnel drag (Fizeau, 1851). The framework's local metric has $g_{\mathrm J,ti}=0$ identically, because the local complex structure is defined in the medium's rest frame and only rescales the imaginary axis. The boundary is exact: the framework's structure supplies the conformal half of the optical metric and not the drag half, and a moving medium carries one more datum than the structure does. Second, anisotropy and birefringence: a birefringent medium has two indices — the corpus's chiral medium is exactly of this kind, the Drude–Born–Fedorov relations giving two indices $n_\pm(\omega)$ for the two circular polarisations — and one conformal factor cannot carry two indices; the same loss appears for a null-free crystal whose dielectric tensor has three principal values, since a rescaling of the time axis can never reproduce a non-null spatial part. Third, the sign pattern:

| regime | $\epsilon\mu$ | $c^2$ | interval $-c^2dt^{\prime 2}+dr_x^2+dr_y^2+dr_z^2$ | inertia |
| --- | --- | --- | --- | --- |
| transparent dielectric | $>0$ | $>0$ | one minus on $t^{\prime 2}$, spatial part positive | $(3,1)$ |
| plasma or metal below cutoff | $<0$ | $<0$ | no minus, all four terms positive | $(4,0)$ |

In an ideal plasma with $\epsilon(\omega)=1-\omega_p^2/\omega^2$ the permittivity is negative below the plasma frequency, and at $\omega=\omega_p/\sqrt2$ one has $\epsilon=-1$ exactly; there $c^2<0$, the index $n=1/c$ is imaginary, and the wave is evanescent. With $c=i|c|$, the temporal coordinate of the material sector becomes $ir_t^{\prime}=ict^{\prime}=i(i|c|)t^{\prime}=-|c|t^{\prime}$, which is real: the imaginary time direction turns into a real one, exactly what a Wick rotation does — the framework's Euclidean continuation is the change of real slice from $\mathbb B_\Phi$ to the real-quaternion subspace $\mathbb B_H$.

### 4. What the reading adds, and what it does not

It adds the exact identification of the framework's local metric with Gordon's optical metric in the static case, the reading of the algebra's N-null cone as the optical-metric cone, and the three boundaries, of which the change of sign pattern is the substantial one. It adds no new prediction: the optical metric is standard, and the framework's contribution is a repackaging in which the conformal factor is the algebra's own scale. In particular the reading does not deliver gravity: for a constant medium the interval is the flat Minkowski interval in the complex time coordinate, so it carries no curvature, and for a varying one the framework's class of metrics is the class with flat spatial slices, which admits no non-flat vacuum geometry — no trace-free curvature, no gravitational waves, no black-hole exteriors; the optical metric is a causal structure, not a gravitational one. The conformal factor reads as a dilaton shape — each point carries a scale $\log c$, and a change of local complex structure is a change of that scale rather than of the algebra, so the framework's scalar partner of a metric is the logarithm of the local light speed and not a new field.

## What the Article Does Not Claim

- It does not derive the optical metric of a moving dielectric.
- It does not carry the two indices of a null-free or birefringent medium.
- It does not deliver gravity.
- It does not add a new prediction.

## Five-Sentence Summary

1. The local complex structure induces a Lorentzian metric of inertia $(3,1)$ from the algebra itself, in the unit $45^\circ$ form.
2. In a static medium that metric and Gordon's optical metric are the same quadratic form in the time coordinate, with $n=1/c$, checked for four indices to $10^{-14}$ or better.
3. The algebra's N-null cone is the optical cone, and in the length coordinate it carries no $c$.
4. Three boundaries limit the identification: no drag terms for a moving medium ($g_{\mathrm J,ti}=0$ against Gordon's $-0.183150$), no two indices for a birefringent medium, and a sign change of $c^2$ below a plasma cutoff.
5. The reading repackages a standard geometry, adds no prediction and does not deliver gravity.

## One-Sentence Version

In a static medium the framework's algebra-induced metric coincides exactly with Gordon's optical metric at $n=1/c$, but it supplies only the conformal half of the optical geometry, not the drag, the birefringence or gravity.

## What This Simplification Omits

- The derivation of Gordon's moving-medium metric, the plasma dispersion detail beyond the $\epsilon=-1$ point, the notation table and further reading.

Kept: the claim; the symbol list; the induced interval and the unit cone; both static intervals, the numerical check at four indices with $10^{-14}$, the structural reason and the null-cone reading; all three boundaries with Gordon's off-diagonal value, the two-index argument and the two-row sign table with the plasma example and the Wick reading; and the adds/does-not-add statement including gravity.
