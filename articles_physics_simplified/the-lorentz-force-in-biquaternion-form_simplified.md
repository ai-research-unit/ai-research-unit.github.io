# __The Lorentz Force in Biquaternion Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-lorentz-force-in-biquaternion-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Lorentz four-force is, up to the constant $q/c$, the projection of the product of the four-velocity and the field strength onto the material sector: $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-\frac{q}{c}P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$ with $P_{\mathbb{B}_\Phi}(\tilde Q)=\frac12(\tilde Q-\tilde Q^*)$.

**Symbols:** $q$ the charge; $m$ the mass; $\vec v$ the velocity, $\gamma=1/\sqrt{1-\vec v^{2}}=\cosh\theta_{\mathrm{rap}}$ with $\vec v=\tanh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$; $\tilde V_\Phi=ic\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the four-velocity and $\tilde P_\Phi=m\tilde V_\Phi$ the four-momentum, both in the material sector $\mathbb{B}_\Phi$; $\tilde F=i\vec E-c\vec B$, $\tilde F^*=i\vec E+c\vec B$ and $\bar{\tilde F}$ its complex conjugate; $^{\natural}$ the quaternion conjugate; $^{*}$ the Hermitian conjugate; $I_1=\vec E^2-c^2\vec B^2$, $I_2=\vec E\cdot\vec B$; $\tau$ proper time.

## The Load-Bearing Ideas

### 1. The four-force is an anti-Hermitian four-vector

Component form: $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=i\frac{\gamma q}{c}(\vec E\cdot\vec v)e_t+\gamma q(\vec E+\vec v\times\vec B)$ — an imaginary scalar part carrying the power and a real vector part carrying the force. Because its scalar part is purely imaginary and its vector part real, $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^*=-\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$, and its Hermitian part vanishes; that is the defining property of the material sector $\mathbb{B}_\Phi$, the subspace of four-vectors. Equivalently $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde P_\Phi/d\tau$ with $\tilde P_\Phi=m\tilde V_\Phi$, and the fixed norm $\tilde P_\Phi\tilde P_\Phi^\natural=-m^2$ gives $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde P_\Phi^\natural+\tilde P_\Phi\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^\natural=0$, the biquaternion form of the Minkowski orthogonality — the force turns the four-momentum without changing its norm.

### 2. The naive product does not work

The first guess, multiply $\tilde F$ by $\tilde V_\Phi$ and take a real or imaginary part, fails for two reasons. First, with $\tilde F$ a pure vector and $\tilde V_\Phi=ic\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, one gets $\tilde F\tilde V_\Phi=i\gamma c\tilde F-\gamma(\tilde F\cdot\vec v)+\gamma(\tilde F\times\vec v)$ and $\tilde V_\Phi\tilde F=i\gamma c\tilde F-\gamma(\tilde F\cdot\vec v)-\gamma(\tilde F\times\vec v)$, so the scalar part of $\tilde F\tilde V_\Phi$ is $-\gamma\tilde F\cdot\vec v$, a complex number in general, and its real part therefore has the wrong content. Second, the field mixes $\vec E$ and $\vec B$ with fixed weights $i$ and $-c$ and opposite reality properties, while the four-force needs the two separately: the combination that extracts $\vec E$ is $\tilde F+\tilde F^*=2i\vec E$ and the one that extracts $\vec B$ is $\tilde F^*-\tilde F=2c\vec B$, so the correct formula must use both $\tilde F$ and $\tilde F^*$.

### 3. The two-term formula

Inverting those product identities, $\operatorname{Sc}(\tilde F\tilde V_\Phi+\tilde V_\Phi\tilde F)=-2\gamma\tilde F\cdot\vec v$ and $\tilde F\tilde V_\Phi-\tilde V_\Phi\tilde F=2\gamma\tilde F\times\vec v$, and adding the scalar and vector pieces gives $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-\frac{q}{4c}(S+S^*)+\frac{q}{4c}(A-A^\dagger)$ with $S=\tilde F\tilde V_\Phi+\tilde V_\Phi\tilde F$ and $A=\tilde F\tilde V_\Phi-\tilde V_\Phi\tilde F$. Since $S+S^*-(A-A^\dagger)=2(\tilde V_\Phi\tilde F+\tilde F^*\tilde V_\Phi)$ this collapses to $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-\frac{q}{2c}(\tilde V_\Phi\tilde F+\tilde F^*\tilde V_\Phi)$, or since $\tilde F^*=-\bar{\tilde F}$, to $-\frac{q}{2c}(\tilde V_\Phi\tilde F-\bar{\tilde F}\tilde V_\Phi)$. No relation between $c$, $\epsilon$ and $\mu$ enters: the two half-coefficients are the same constant $1/c$, so the bracket that mixes the two orderings cancels identically. And because $(\tilde V_\Phi\tilde F)^\dagger=\tilde F^*\tilde V_\Phi^*=-\tilde F^*\tilde V_\Phi$, the bracket is twice the anti-Hermitian part, giving the projection form $-\frac{q}{c}P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$ with $P_{\mathbb{B}_\Phi}(\tilde Q)=\frac12(\tilde Q-\tilde Q^*)$.

### 4. The sector reading: electric anticommutes, magnetic commutes

Splitting the field into its Hermitian and anti-Hermitian parts gives $\tilde F_{(+)}=\frac12(\tilde F+\tilde F^*)=i\vec E$ in the informational sector $\mathbb{B}_\Psi$ and $\tilde F_{(-)}=\frac12(\tilde F-\tilde F^*)=-c\vec B$ in the material sector $\mathbb{B}_\Phi$.

| field part | sector | coupling to $\tilde V_\Phi$ | term |
| --- | --- | --- | --- |
| $\tilde F_{(+)}=i\vec E$ | informational, Hermitian | anticommutator | $\{\tilde V_\Phi,\tilde F_{(+)}\}$ |
| $\tilde F_{(-)}=-c\vec B$ | material, anti-Hermitian | commutator | $[\tilde V_\Phi,\tilde F_{(-)}]$ |

So $\tilde V_\Phi\tilde F+\tilde F^*\tilde V_\Phi=\{\tilde V_\Phi,\tilde F_{(+)}\}+[\tilde V_\Phi,\tilde F_{(-)}]$, and the force is $-\frac{q}{2c}$ of that sum. This asymmetry is the algebraic origin of the different roles the two fields play: the electric field couples through the anticommutator, the magnetic through the commutator.

### 5. The checks

A particle at rest: $\vec v=0$, $\gamma=1$, $\tilde V_\Phi=ic$, so $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-\frac{q}{2c}(ic\tilde F+\tilde F^*ic)=-\frac{iq}{2}(\tilde F+\tilde F^*)=-\frac{iq}{2}(2i\vec E)=q\vec E$, with vanishing scalar part, as it must be at rest. A pure magnetic field: $\vec E=0$, $\tilde F^*=-\tilde F=c\vec B$, so $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=\frac{q}{2}(\tilde V_\Phi\vec B-\vec B\tilde V_\Phi)=q\gamma(\vec v\times\vec B)$ with vanishing scalar part — a pure magnetic field does no work. General case: for arbitrary $\vec E$, $\vec B$, $\vec v$ the projection identity was checked numerically against the component form at random configurations, with agreement to machine precision, a maximum discrepancy of order $10^{-15}$ relative to the terms.

### 6. What the force preserves, and what the field invariants say about the motion

The motion's own invariant is the mass shell $\tilde P_\Phi\tilde P_\Phi^\natural=-m^2$, independent of the field: every charged particle keeps its rest mass whatever the field. The force's own biquaternion norm is a Lorentz scalar but is not conserved: substituting the component form gives $\gamma^2q^2[|\vec E+\vec v\times\vec B|^2-(\vec E\cdot\vec v)^2/c^2]$, which in the instantaneous rest frame is $q^2\vec E_{\text{rest}}^2$, hence $\langle\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\rangle_\natural=q^2\vec E_{\text{rest}}^2$ in every frame — it measures the electric field in the particle's rest frame, so it is not determined by the field alone, since the rest frame depends on the velocity. The field invariants fix the type of the force: a null field ($I_1=I_2=0$) gives $\vec E\perp\vec B$ with $|\vec E|=c|\vec B|$ and no frame removes either; an electric type ($I_2=0$, $I_1>0$) has a frame with $\vec B=0$ and $\vec E^2=I_1$, where the force is $i\gamma q(\vec E\cdot\vec v)/c\,e_t+\gamma q\vec E$; a magnetic type ($I_2=0$, $I_1<0$) has a frame with $\vec E=0$ and $c^2\vec B^2=-I_1$, where the force is $\gamma q(\vec v\times\vec B)$; a generic field ($I_2\neq0$) has a frame with $\vec E\parallel\vec B$, $E_0^2=\frac12(I_1+\sqrt{I_1^2+4c^2I_2^2})$ and $B_0=I_2/E_0$. The sharpest statement is about rates: in a uniform field $dP_{\imath}/d\tau=\frac{q}{m}\sum_{\jmath} F_{\imath\jmath}P_{\jmath}$, so the motion is a sum of exponentials at $(q/m)$ times the eigenvalues of $F_{\imath\jmath}$, whose characteristic polynomial is $\eta^4-(I_1)\eta^2-I_2^{2}$ with $\eta_\pm^2=(I_1\pm\sqrt{I_1^2+4c^2I_2^2})/2c^2$ — reducing to $\eta=\pm E_0/c$ and $\eta=\pm iB_0$ in the parallel frame. In the null case there is one extra invariant, because the field matrix has a null eigenvector $\vec\nu_\Phi$ and $d(k\cdot P)/d\tau=0$, so $k\cdot P$ is constant along the worldline precisely when $I_1=I_2=0$.

## What the Article Does Not Claim

- It does not derive the force law from the Lamb-vector correspondence.
- It does not act at the level of densities.
- It does not identify the per-particle force with the force density.
- It does not let the field invariants determine the force.

## Five-Sentence Summary

1. The Lorentz four-force is an anti-Hermitian four-vector, so it lives in the material sector and is orthogonal to the four-momentum.
2. The naive product of field and four-velocity fails, because its scalar part is complex and the field cannot separate its electric and magnetic halves without using the conjugate as well.
3. The correct law is the anti-Hermitian part of $\tilde V_\Phi\tilde F$, that is $-\frac{q}{c}P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$, which reduces to $q\vec E$ at rest and to $q\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\times\vec B$ for a pure magnetic field.
4. In that law the electric field couples through an anticommutator and the magnetic field through a commutator.
5. The force preserves the mass shell, its own norm equals $q^2\vec E_{\text{rest}}^2$, and the field invariants fix the type of the motion and the rates $\eta_\pm$.

## One-Sentence Version

The Lorentz four-force is the projection of $\tilde V_\Phi\tilde F$ onto the material sector, which is why it is anti-Hermitian, orthogonal to the four-momentum, and why electricity enters through an anticommutator and magnetism through a commutator.

## What This Simplification Omits

- The boost transformation of the four-force, the power–force density biquaternion and its four-term split, the Lamb-vector reading, the eigenspinor route, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the component form, anti-Hermiticity and the orthogonality identity; the two obstructions to the naive product with both products displayed; the inversion, the one-bracket form, the $-\bar{\tilde F}$ form, the constant-coefficient remark and the projection; the Hermitian/anti-Hermitian split with the two-row table and the anticommutator/commutator asymmetry; the three checks including $10^{-15}$; and the mass shell, the force norm, the four field types with their frames, the eigenvalues and $\eta_\pm$, and the null-case $k\cdot P$.
