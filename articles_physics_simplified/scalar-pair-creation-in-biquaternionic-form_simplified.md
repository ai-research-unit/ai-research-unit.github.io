# __Scalar Pair Creation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/scalar-pair-creation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A time-dependent central background shifts the mass term, $\mathcal L_{\mathrm{int}}=-g\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)\xi$, and destroys the splitting of the field into positive- and negative-frequency modes, so the in- and out-mode operators are related by a Bogoliubov transformation $a_{\mathrm{out}}=\alpha a_{\mathrm{in}}+\beta^{*}b_{-\vec\nu_\Phi,\mathrm{in}}^{*}$ with $\lvert\alpha\rvert^{2}-\lvert\beta\rvert^{2}=1$; the transformation is charge neutral, $[Ϙ_{\mathrm{fop}},G_{\vec\nu_\Phi}]=0$, so the background creates only pairs, with mean number $\langle N_{\mathrm{pairs}}\rangle=\lvert\beta\rvert^{2}$ and vacuum persistence $\lvert\langle0_{\mathrm{out}}\lvert0_{\mathrm{in}}\rangle\rvert^{2}=\frac{1}{1+\lvert\beta\rvert^{2}}$ — the framework supplying no new mechanism.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with centre $\mathbb B_C$; $\tilde Q_5=\xi e_t$ the central background with $\xi$ its coefficient, $g$ the coupling; $\tilde\Xi$ the scalar field, $\operatorname{Sc}$ the scalar part; $\mathcal L_{\mathrm{int}}$ the interaction Lagrangian; $\Box_\Phi$ the d'Alembertian, $r_t^{\prime}$ the time coordinate, $\vec r$ the position; $\nu_m=\frac{mc}{h}$ the mass wave number, $\nu_\Phi$ the wave number with $u_{\vec\nu_\Phi}$ the mode function; $\omega_{\vec\nu_\Phi}^{2}(r_t^{\prime})=4\pi^{2}(\vec\nu_\Phi^{2}+\nu_m^{2})+g\xi$ the material frequency; $\theta_{\mathrm{spa}}=2\pi\vec\nu_\Phi\cdot\vec r$ and $\theta_{\mathrm{pwt}}=\omega_{\vec\nu_\Phi}r_t^{\prime}$ the spatial and temporal angles; $\tilde\Upsilon_{\Phi,\vec\nu_\Phi}$ the four-wave-number; $\alpha$, $\beta$ the Bogoliubov coefficients; $a_{\vec\nu_\Phi}$ and $b_{-\vec\nu_\Phi}$ the particle and antiparticle annihilators; $G_{\vec\nu_\Phi}$ the mixing generator, $Ϙ_{\mathrm{fop}}$ the charge; $r_{\vec\nu_\Phi}$ the squeezing parameter; $V$ the volume, $h$ the action quantum, $c$ the speed of light; $\omega_1$, $\omega_2$ the quench frequencies; $\langle\cdot\rangle_{\natural}$ the norm.

## The Load-Bearing Ideas

### 1. The background sits in the frequency

The background couples through the invariant, so the effective equation is $(\Box_\Phi-4\pi^{2}\nu_m^{2}-g\xi)\tilde\Xi=0$; if it is homogeneous, $\xi=\xi(r_t^{\prime})$, spatial translation invariance survives and the mode functions obey $\frac{\mathrm d^{2}u}{\mathrm d r_t^{\prime\,2}}+\omega_{\vec\nu_\Phi}^{2}(r_t^{\prime})u=0$ with $\omega_{\vec\nu_\Phi}^{2}=4\pi^{2}(\vec\nu_\Phi^{2}+\nu_m^{2})+g\xi(r_t^{\prime})$. Two standard realizations fix the interpretation: a mass quench changes $\nu_m^{2}$ in time, an expanding background makes the frequency time-dependent. If the background is not homogeneous the mode equation acquires spatial dependence and the single-wave-number decomposition fails. The biquaternion reading of the frequency shift is $\langle\tilde\Upsilon_{\Phi,\vec\nu_\Phi}\rangle_{\natural}=-(\nu_m^{2}+\frac{g\xi}{4\pi^{2}})e_t$.

### 2. The Bogoliubov transformation and its charge neutrality

With the background constant in the remote past and future, the in- and out-regions have frequencies $\omega_{\mathrm{in}}=\sqrt{4\pi^{2}(\vec\nu_\Phi^{2}+\nu_m^{2})+g\xi_{\mathrm{in}}}$ and $\omega_{\mathrm{out}}$ likewise, and each region has its own mode decomposition and Fock space. The two solution sets are related by $u_{\mathrm{in}}=\alpha u_{\mathrm{out}}+\beta u_{\mathrm{out}}^{*}$, and the same transformation acts on the operators, $a_{\mathrm{out}}=\alpha a_{\mathrm{in}}+\beta^{*}b_{-\vec\nu_\Phi,\mathrm{in}}^{*}$, mixing the two charge-conjugate modes that carry the same magnitude. Unitarity gives $\lvert\alpha\rvert^{2}-\lvert\beta\rvert^{2}=1$. The transform is charge neutral: the generator $G_{\vec\nu_\Phi}=a_{\vec\nu_\Phi}^{\dagger}b_{-\vec\nu_\Phi}^{\dagger}-a_{\vec\nu_\Phi}b_{-\vec\nu_\Phi}$ satisfies $[Ϙ_{\mathrm{fop}},G_{\vec\nu_\Phi}]=0$, so the background creates only pairs — a particle of momentum $\vec\nu_\Phi$ and an antiparticle of momentum $-\vec\nu_\Phi$.

### 3. The pair number is the squeezing strength

Because the in-vacuum is not annihilated by the out-annihilators, $\langle0_{\mathrm{in}}\lvert a_{\mathrm{out}}^{*}a_{\mathrm{out}}\rvert0_{\mathrm{in}}\rangle=\lvert\beta_{\vec\nu_\Phi}\rvert^{2}h^{3}\delta^{(3)}(0)$, the delta being the volume factor, so $\frac{N_{\mathrm{pairs}}}{V}=\int\mathrm d^{3}\nu_\Phi\lvert\beta_{\vec\nu_\Phi}\rvert^{2}$. The in-vacuum is a two-mode squeezed state, $\lvert0_{\mathrm{in}}\rangle=\frac{1}{\cosh r}\sum_{n\ge0}(\tanh r)^{n}\lvert n_{\vec\nu_\Phi},n_{-\vec\nu_\Phi}\rangle_{\mathrm{out}}$ with $\tanh r=\lvert\frac{\beta}{\alpha}\rvert$, and the pair states carry equal numbers of particles and antiparticles — the charge-conservation statement. Since $\tanh^{2}r=\frac{\lvert\beta\rvert^{2}}{1+\lvert\beta\rvert^{2}}$, the geometric sum gives exactly $\langle N_{\mathrm{pairs}}\rangle=\lvert\beta_{\vec\nu_\Phi}\rvert^{2}$.

### 4. Vacuum persistence is the inverse of $\lvert\alpha\rvert^{2}$

The overlap is $\lvert\langle0_{\mathrm{out}}\lvert0_{\mathrm{in}}\rangle\rvert^{2}=\frac{1}{\cosh^{2}r}=\frac{1}{\lvert\alpha\rvert^{2}}=\frac{1}{1+\lvert\beta\rvert^{2}}$, so the probability that no pair is created in the mode is $1/(1+\lvert\beta\rvert^{2})$ and the probability that something is created is $\lvert\beta\rvert^{2}/(1+\lvert\beta\rvert^{2})$. For a continuum of modes the amplitude is $\lvert\langle0_{\mathrm{out}}\lvert0_{\mathrm{in}}\rangle\rvert^{2}=\exp(-\int\mathrm d^{3}\nu_\Phi\ln(1+\lvert\beta_{\vec\nu_\Phi}\rvert^{2}))$, the standard result and the quantity the functional integral produces as the modulus of the vacuum-to-vacuum amplitude.

### 5. The sudden quench, solved exactly

A frequency changing from $\omega_1$ to $\omega_2$ at $r_t^{\prime}=0$ is matched by continuity of $u$ and $\mathrm du/\mathrm dr_t^{\prime}$, giving $A+B=1$ and $\omega_2(A-B)=\omega_1$, hence $A=\frac12(1+\frac{\omega_1}{\omega_2})$ and $B=\frac12(1-\frac{\omega_1}{\omega_2})$. Rescaling to the canonical normalizations gives $\alpha=A\sqrt{\frac{\omega_2}{\omega_1}}$, $\beta=B\sqrt{\frac{\omega_2}{\omega_1}}$, with $\lvert\alpha\rvert^{2}-\lvert\beta\rvert^{2}=(A^{2}-B^{2})\frac{\omega_2}{\omega_1}=1$. So the mean number of created quanta per mode is $\lvert\beta\rvert^{2}=\frac{(\omega_2-\omega_1)^{2}}{4\omega_1\omega_2}$, symmetric in $\omega_1\leftrightarrow\omega_2$, zero when the frequency does not change, and unbounded as the ratio becomes extreme — a sudden mass change produces particles in proportion to the square of the fractional frequency change. Not claimed: the framework supplies no new mechanism; it contributes the central-valuedness of the background and the biquaternion-norm reading of the frequencies, and the physics is the standard scalar's. Left open: the inhomogeneous background, where the mode decomposition fails.

## Five-Sentence Summary

1. A time-dependent central background shifts the mass term and makes the frequency $\omega^{2}=4\pi^{2}(\vec\nu_\Phi^{2}+\nu_m^{2})+g\xi$ time-dependent.
2. The in- and out-modes are related by a Bogoliubov transformation with $\lvert\alpha\rvert^{2}-\lvert\beta\rvert^{2}=1$, mixing each mode with its charge conjugate.
3. The generator commutes with the charge, so only pairs are created, and the in-vacuum is a two-mode squeezed state.
4. The mean pair number is $\lvert\beta\rvert^{2}$ and the vacuum persistence amplitude is $1/(1+\lvert\beta\rvert^{2})$, with the continuum form $\exp(-\int\ln(1+\lvert\beta\rvert^{2}))$.
5. The sudden quench gives $\lvert\beta\rvert^{2}=(\omega_2-\omega_1)^{2}/(4\omega_1\omega_2)$ exactly, symmetric in the two frequencies.

## One-Sentence Version

A time-dependent central background turns the free mode structure into a charge-neutral two-mode squeezing, and the framework adds nothing to the standard result that the created pair number is $\lvert\beta\rvert^{2}$ and the survival probability $1/(1+\lvert\beta\rvert^{2})$.

## What This Simplification Omits

- The conventions restatement; the general Bogoliubov-group derivation referred to the companion; the biquaternion reading in full; the list of what is standard and what is open; the notation table and the further-reading list.

Kept: the claim; the symbol list; the background in the frequency; the Bogoliubov transformation with the charge-neutrality computation; the pair number and the squeezed-state expansion; the vacuum persistence amplitude; and the sudden quench's exact $\lvert\beta\rvert^{2}$ with the not-claimed list.
