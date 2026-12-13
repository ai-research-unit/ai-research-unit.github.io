# __The Scalar Sector on a Frame (simplified)__

----> <a href="../articles_physics/the-scalar-sector-on-a-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar sector is the shortest test of the dictionary, and it passes: the stress is $\Theta_{\imath\jmath}=\partial_{\imath}\xi\,\partial_{\jmath}\xi+g_{\imath\jmath}\mathcal L$, verified on a non-diagonal frame to $1.3\times10^{-10}$ relative, and the equation of state $w=(\dot\xi^{2}-2V)/(\dot\xi^{2}+2V)$ ranges over $(-1,+1)$ with the radiation value $w=+1/3$ exactly where the corpus's trace collapse annihilates the source, at $\dot\xi^{2}=4V$.

**Symbols:** $\tilde E_{\Phi,\imath}$ the frame legs with $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$, inverse $G_{\imath\jmath}$, dual frame $\tilde F_{\Phi,\imath}=G_{\imath\jmath}\tilde E_{\Phi,\jmath}$; $\varepsilon_{\imath}$ signature signs, $|g|=|\det g|$, $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$; $\tilde\Xi=\xi e_t$ the real central scalar field, $V(\xi)$ its potential, $\tilde\nabla_\Phi\xi=\sum_{\imath}\tilde F_{\Phi,\imath}\partial_{\imath}\xi$ its gradient, $\mathrm{Sc}$ the scalar part; $\mathcal L=-\frac12\sum_{ab}\varepsilon_a\varepsilon_bG_{ab}\partial_a\xi\partial_b\xi-V(\xi)$ the Lagrangian density; $\Theta_{\imath\jmath}$ the stress (source) array, $\rho$ energy density, $p$ pressure, $w=p/\rho$ the equation of state; $\Box_g$ the Laplace–Beltrami operator, $\Box_\Phi$ the flat biquaternionic one, $m_\Phi$ a mass; $r'_t$ the time coordinate, $\dot\xi$ its derivative; $E$ the frame matrix, $\delta S/\delta E_{\imath a}$ the frame derivative.

## The Load-Bearing Ideas

### 1. The action, and where the frame enters

The scalar action is $S_{\mathrm{scal}}[\xi;\tilde E_\Phi]=\int d^{4}x\sqrt{|g|}[-\frac12\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} G_{\imath\jmath}\partial_{\imath}\xi\partial_{\jmath}\xi-V(\xi)]$, and in the algebra's letters the kinetic term is the norm of the gradient, $-\frac12\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} G_{\imath\jmath}\partial_{\imath}\xi\partial_{\jmath}\xi=-\frac12\mathrm{Sc}((\tilde\nabla_\Phi\xi)^{\natural}\tilde\nabla_\Phi\xi)$, because the dual frame is orthonormal to the frame and $\langle\tilde F_{\Phi,\imath},\tilde F_{\Phi,\jmath}\rangle_{\natural}=G_{\imath\jmath}$ contracts the two derivatives with the inverse metric exactly. Where the frame enters: $\sqrt{|g|}$ in the measure, $G_{\imath\jmath}$ in the contraction, and nothing else — the field has no internal index, so it does not see the legs, and no spin, so it does not see a connection.

### 2. The stress, and the equation of motion

Varying with respect to $\xi$ gives $(1/\sqrt{|g|})\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\sqrt{|g|}\sum_{\jmath}\varepsilon_{\jmath} G_{\imath\jmath}\partial_{\jmath}\xi)-V'(\xi)=0$, which is $\Box_g\xi-V'(\xi)=0$ with $\Box_g$ the Laplace–Beltrami operator of the frame's metric; on the flat frame it is the corpus's $\Box_\Phi\xi-m_\Phi^{2}\xi=0$. Varying with respect to the frame, equivalently differentiating with respect to $g_{\imath\jmath}$, gives $\Theta_{\imath\jmath}=\partial_{\imath}\xi\partial_{\jmath}\xi+G_{\imath\jmath}\mathcal L$, and with both indices lowered $\Theta_{\imath\jmath}=\partial_{\imath}\xi\partial_{\jmath}\xi+g_{\imath\jmath}\mathcal L$; the two forms are related by two contractions with the metric, which is the index-placement remark of the preceding article — the derivative with respect to the metric array is naturally twice-contravariant, the all-low tensor costs two contractions, and the two coincide only on a flat frame.

### 3. The verification

The dictionary was checked on the frame $E$ with entries $1.08,0.03,0,0;\,0.02,1.04,0.05,0;\,0,0.02,1.06,0;\,0.01,0,0.03,1.03$, the prescribed gradient $\partial_{\imath}\xi=(0.6,-0.4,0.3,0.5)$ and $V=0.7$, evaluating $\delta S/\delta E_{\imath a}$ by central differences of the pointwise density: the relative error of $\delta S/\delta E_{\imath a}=\sqrt{|g|}\sum_{\jmath}\varepsilon_{\jmath}\Theta_{\imath\jmath}(E\digamma_{\mathrm{met}})_{\jmath a}$ was $1.3\times10^{-10}$, and the antisymmetric part of the recovered $\Theta_{\imath\jmath}$ was $1.1\times10^{-10}$ as tabulated and $1.2\times10^{-10}$ as quoted in the text — zero to the accuracy of the difference quotient. The scalar's stress is symmetric because its Lagrangian depends on the frame only through the symmetric $g$, so the frame variation is automatically blind to the antisymmetric direction.

### 4. The equation of state as a ratio of leg norms

Take the field homogeneous in the frame's time, $\xi=\xi(r'_t)$, and read the stress in an orthonormal frame, $g_{\imath\jmath}=(\digamma_{\mathrm{met}})_{\imath\jmath}$; then $\mathcal L=\frac12\dot\xi^{2}-V$, $\Theta_{00}=\dot\xi^{2}+(-1)\mathcal L=\frac12\dot\xi^{2}+V\equiv\rho$, and $\Theta_{\imath\jmath}=(1)\mathcal L\delta_{\imath\jmath}=(\frac12\dot\xi^{2}-V)\delta_{\imath\jmath}\equiv p\,\delta_{\imath\jmath}$. So the two independent functions of a perfect fluid are the field's kinetic and potential energies, and the equation of state is their ratio, $w=p/\rho=(\dot\xi^{2}-2V)/(\dot\xi^{2}+2V)$ — a function of one variable, $\dot\xi^{2}/V$, ranging over $(-1,+1)$.

| Regime | $w$ | What it is |
| --- | --- | --- |
| potential-dominated, $\dot\xi^{2}\ll V$ | $-1$ | a cosmological-constant-like source: tension equal to energy density |
| kinetic-dominated, $V\ll\dot\xi^{2}$ | $+1$ | a stiff fluid: pressure equal to energy density |
| $\dot\xi^{2}=4V$ | $+1/3$ | the radiation value |

The range is exhaustive and not a list: no scalar equation of state lies outside $(-1,+1)$, because $w$ is a ratio of $(\dot\xi^{2}-2V)$ to $(\dot\xi^{2}+2V)$ with both terms non-negative. The orthonormal frame is the one to read it in because $\rho$ and $p$ are functions, and in an orthonormal frame they are the two diagonal entries of $\Theta$.

### 5. Why $w=+1/3$ is the interesting entry, and what is left open

The corpus records that the natural single-biquaternion packaging of a symmetric stress collapses to its trace and annihilates a radiation fluid entirely; the scalar sector locates that point exactly, since $-\rho+3p=(\frac12\dot\xi^{2}+V)-3(\frac12\dot\xi^{2}-V)=\dot\xi^{2}-4V$, which vanishes at $\dot\xi^{2}=4V$ and only there, and at that point $w=p/\rho=V/3V=1/3$. So the trace collapse is not a defect of the scalar sector: it bites at one point of the trajectory, and at that point the sector is a radiation fluid; stated plainly, the trace carries $-\rho+3p$, and a source is invisible to the trace exactly when its equation of state is the radiation one. Left open: the potential $V$ is a free function and the algebra does not select it, being unable to build a self-interaction from structure constants the central operator does not have; the coupling of the scalar to the frame is transcription; and the scalar's own action contains no term the algebra generates.

## What the Article Does Not Claim

It does not claim the algebra generates the scalar action: it is transcribed consistently and checked by the frame derivative. It does not claim the potential is selected: $V$ is a free function the algebra cannot build. It does not claim the stress can be antisymmetric: it is symmetric because the Lagrangian sees only $g$. It does not claim the trace collapse is a defect: it bites only at $w=1/3$. It does not claim an equation of state outside $(-1,+1)$ is possible for a scalar: the range is exhaustive. It does not claim a coupling to the frame is derived: it is transcription.

## Five-Sentence Summary

1. The scalar action on a frame enters only through the measure and the inverse metric, its kinetic term being the norm of the gradient.
2. Its stress is the gradient product plus the Lagrangian times the metric, verified to $1.3\times10^{-10}$ relative on a non-diagonal frame.
3. Read in an orthonormal frame, the stress's two diagonal entries are the kinetic and potential energies, giving $w=(\dot\xi^{2}-2V)/(\dot\xi^{2}+2V)$ over the range $(-1,+1)$.
4. The extremes are tension-like and stiff, and the radiation value $w=1/3$ occurs exactly at $\dot\xi^{2}=4V$.
5. That point is precisely where the trace $-\rho+3p=\dot\xi^{2}-4V$ vanishes, so the corpus's trace collapse is located rather than repaired, and the potential and coupling remain free.

## One-Sentence Version

The scalar's frame stress is exact, its equation of state is a ratio of kinetic to potential energy over $(-1,+1)$, and the corpus's trace collapse happens at exactly one point of the trajectory, the radiation value $w=1/3$.

## What This Simplification Omits

- The index-placement derivation in full; the sector's relation to the fluid frame construction of the action problem; the notation table and further reading.

Kept: the claim; the symbol list; the action and the three entry points; the Euler–Lagrange equation and the two stress forms; the verification frame, gradient, potential and both antisymmetric figures; the equation of state, the three-row table, the range argument; the trace computation, $w=1/3$; what is left open; every non-claim.
