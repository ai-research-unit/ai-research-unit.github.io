# __The Modular Hamiltonian and the First Law of Entanglement in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-modular-hamiltonian-and-the-first-law-of-entanglement-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a faithful biquaternion state the modular Hamiltonian is a closed-form element of the informational sector, $H_{\mathrm{modular},0}=-\log\tilde{Ϛ}_{\Psi,0}=\frac12\log(4/(1-r_0^{2}))e_t-ib\gamma_0$, and the first law of entanglement follows from an exact identity, $\delta S=\delta\langle H_{\mathrm{modular},0}\rangle-S(\tilde{Ϛ}_\Psi\|\tilde{Ϛ}_{\Psi,0})$, whose deficit is precisely the relative entropy — so the law is the statement that the relative entropy has no linear term.

**Symbols:** $\sigma,\rho$ faithful states, $\mathcal M_\sigma$ the modular operator, $H_{\mathrm{modular},\sigma}=-\log\mathcal M_\sigma=-\log\sigma$ the modular Hamiltonian; $\tilde{Ϛ}_{\Psi,0}=\frac12(e_t+i\vec s_{\Psi,0}\cdot\mathbf e)$ the reference state with $\vec r_0$ its Bloch-type vector, $r_0=|\vec r_0|<1$, $\vec u_{r0}=\vec r_0/r_0$, $\gamma_0=\vec u_{r0}\cdot\mathbf e$, $b=\mathrm{artanh}(r_0)$; $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi\cdot\mathbf e)$ a general state with $r=|\vec s_\Psi|$, $\cos\gamma=\vec u_s\cdot\vec u_{r0}$; $S$ the entropy, $S(\rho\|\sigma)$ the relative entropy, $\mathrm{Sc}$ the scalar part, $\delta\rho=\rho-\sigma$; $\mathcal M_{\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}$ the relative modular operator with Hamiltonian $H_{\mathrm{modular},\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}$, $\Omega_{\tilde{Ϛ}_\Psi}$ the corresponding vector; $\varepsilon_\pm$ entanglement-Hamiltonian eigenvalues, $A$ a subsystem, $\mathrm{Tr}_{\bar A}$ the partial trace; $\mathbb B_\Psi$ the informational sector, $\mathbb B_\Phi$ the material sector, $\mathbf e$ the vector basis, $e_t$ the scalar unit.

## The Load-Bearing Ideas

### 1. The modular Hamiltonian of a biquaternion state, in closed form

With $\tilde{Ϛ}_{\Psi,0}=\frac12(e_t+i\vec s_{\Psi,0}\cdot\mathbf e)$ faithful, $r_0<1$, $\gamma_0=\vec u_{r0}\cdot\mathbf e$ and $b=\mathrm{artanh}(r_0)$, the modular Hamiltonian is $H_{\mathrm{modular},0}=-\log\tilde{Ϛ}_{\Psi,0}=\frac12\log(4/(1-r_0^{2}))e_t-ib\gamma_0\in\mathbb B_\Psi$, and each term is Hermitian — the scalar part is real and $(-ib\gamma_0)^{\dagger}=ib\gamma_0^{\dagger}=ib(-\gamma_0)=-ib\gamma_0$ using $\gamma_0^{\dagger}=-\gamma_0$ — so the whole is Hermitian. Its expectation in an arbitrary state is $\langle H_{\mathrm{modular},0}\rangle_{\tilde{Ϛ}_\Psi}=2\mathrm{Sc}(\tilde{Ϛ}_\Psi H_{\mathrm{modular},0})=-\frac12\log((1-r_0^{2})/4)-r\,\mathrm{artanh}(r_0)\cos\gamma$, identically real as the scalar part of a product of two Hermitian elements must be, and at the reference state it reduces to $S(\tilde{Ϛ}_{\Psi,0})=-\frac12\log((1-r_0^{2})/4)-r_0\,\mathrm{artanh}(r_0)$, which is that state's entropy. The expectation is linear in the state, being $2\mathrm{Sc}(\tilde{Ϛ}_\Psi H_{\mathrm{modular},0}^{*})$.

### 2. The first law, and the exact identity behind it

For a reference $\sigma$ with $H_{\mathrm{modular},\sigma}=-\log\sigma$ and a nearby $\rho$, the first law of entanglement is $\delta S=\delta\langle H_{\mathrm{modular},\sigma}\rangle+O(\delta\rho^{2})$, where $\delta S=S(\rho)-S(\sigma)$ and $\delta\langle H_{\mathrm{modular},\sigma}\rangle=2\mathrm{Sc}(\delta\rho\,H_{\mathrm{modular},\sigma})$. It is the first-order shadow of an identity that is exact: since $S(\rho\|\sigma)=2\mathrm{Sc}(\rho\log\rho)-2\mathrm{Sc}(\rho\log\sigma)=-S(\rho)+2\mathrm{Sc}(\rho H_{\mathrm{modular},\sigma})$, subtracting the same quantity in the reference state gives $S(\rho\|\sigma)=-[\delta S]+2\mathrm{Sc}((\rho-\sigma)H_{\mathrm{modular},\sigma})$, hence $\delta S=\delta\langle H_{\mathrm{modular},\sigma}\rangle-S(\rho\|\sigma)$ for all faithful $\rho,\sigma$. Since the relative entropy is non-negative and vanishes only at $\rho=\sigma$, this yields $\delta S\le\delta\langle H_{\mathrm{modular},\sigma}\rangle$ with equality exactly at the reference state, and the first law is the statement that the gap has no linear term, so the inequality is saturated to first order. The proof is two lines and uses only $H_{\mathrm{modular},\sigma}=-\log\sigma$ and the definition of relative entropy; in the framework every quantity in it is a biquaternion element.

### 3. Verification on a perturbation, and the relative modular Hamiltonian

Take $\vec r_0=(0.3,-0.2,0.4)$, with $r_0=0.538516$, and displace along $\vec v=(0.12,0.18,-0.07)$ so that $\vec r_s=\vec r_0+s\vec v$; all quantities are in nats.

| $s$ | $\delta S$ | $\delta\langle H_{\mathrm{modular},0}\rangle$ | $\delta S-\delta\langle H_{\mathrm{modular},0}\rangle$ | $-S(\tilde{Ϛ}_{\Psi,s}\lVert\tilde{Ϛ}_{\Psi,0})$ |
| --- | --- | --- | --- | --- |
| $0.05$ | $0.0014920634$ | $0.0015652061$ | $-0.0000731427$ | $-0.0000731427$ |
| $0.30$ | $0.0067718504$ | $0.0093912368$ | $-0.0026193864$ | $-0.0026193864$ |

The last two columns agree to machine precision in both rows, the discrepancy being below $2\times10^{-15}$; the agreement is limited only by the cancellation in forming the deficit. At a step of $10^{-4}$ the deficit is $-2.93\times10^{-10}$, consistent with a quadratic coefficient of order $0.03$, and the first law holds to first order as claimed. The deficit has its own operator: the relative modular operator is $\mathcal M_{\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}\tilde Q_1=e^{-\tilde H_{\Psi,\mathrm{modular}}}\tilde Q_1e^{\tilde H_{\Psi,\mathrm{modular},0}}$ with $\log\mathcal M_{\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}\tilde Q_1=\log\tilde{Ϛ}_\Psi\tilde Q_1-\tilde Q_1\log\tilde{Ϛ}_{\Psi,0}$, and $S(\tilde{Ϛ}_\Psi\|\tilde{Ϛ}_{\Psi,0})=\langle\Omega_{\tilde{Ϛ}_\Psi},\log\mathcal M_{\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}\Omega_{\tilde{Ϛ}_\Psi}\rangle=\langle H_{\mathrm{modular},\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}\rangle_{\tilde{Ϛ}_\Psi}$ with a minus sign, so the exact first law reads $\delta S=\delta\langle H_{\mathrm{modular},0}\rangle+\langle H_{\mathrm{modular},\tilde{Ϛ}_\Psi,\tilde{Ϛ}_{\Psi,0}}\rangle_{\tilde{Ϛ}_\Psi}$ and its deficit is exactly minus the expectation of the relative modular Hamiltonian. When the two states commute — in the framework, when their Bloch vectors are collinear — the relative entropy vanishes and the law is exact, not merely first-order.

### 4. The entanglement Hamiltonian of a qubit, and why the law is universal

The eigenvalues of $\tilde{Ϛ}_{\Psi,0}$ give $\varepsilon_\pm=-\log\frac12(1\pm r_0)$, so the level splitting of the entanglement Hamiltonian is $\varepsilon_--\varepsilon_+=\log((1+r_0)/(1-r_0))=2b=2\,\mathrm{artanh}(r_0)$: it vanishes at the tracial state, where the entanglement Hamiltonian is trivial up to a constant, and diverges on the pure boundary, where the state is a zero divisor and $H_{\mathrm{modular},0}$ ceases to be an algebra element. And $\tilde{Ϛ}_{\Psi,0}=\exp(-H_{\mathrm{modular},0})$ holds exactly, so the state is the thermal state of its own entanglement Hamiltonian at unit modular temperature, with the normalisation $2\mathrm{Sc}\,\tilde{Ϛ}_{\Psi,0}=1$ being that thermal state's. Why the law is exact to first order: the modular energy is linear in the state, being the Hermitian form of the perturbation with a fixed algebra element; the relative entropy has no linear term, its second-order term near the reference being the Kubo–Mori–Bogoliubov metric; and the deficit is a metric distance, so the gap is the squared distance of the perturbation from the reference state. For a subsystem $A$, with $\sigma_A=\mathrm{Tr}_{\bar A}\tilde\Xi$ and $H_{\mathrm{modular},A}=-\log\tilde{Ϛ}_{\Psi,A}\in\mathbb B_\Psi^{\otimes n_A}$, the reduced state is $\sigma_A=\exp(-H_{\mathrm{modular},A})/(2\mathrm{Sc}\exp(-H_{\mathrm{modular},A}))$, its own thermal state; but the finite framework cannot supply the field-theoretic entanglement Hamiltonian of a region, since the local algebra is type III, its reduced state is not a density matrix, and $H_{\mathrm{modular},A}$ is only a formal operator.

### 5. The applications, imported

The first law is used in three standard ways, none derived here: demanding it for the vacuum entanglement of all small balls in a perturbed geometry yields the linearized Einstein equations about a maximally symmetric background; the variation of the entanglement entropy outside a horizon, weighted by the horizon algebra's modular Hamiltonian, reproduces the first law of black-hole mechanics; and requiring the vacuum to extremise the entanglement entropy of a small region at fixed volume reproduces the Einstein equations with a cosmological constant. The framework's role is to make the finite-dimensional prototype of the law exact and closed-form; it does not supply the geometric modular Hamiltonians those applications need.

## What the Article Does Not Claim

It does not claim the first law is derived from dynamics: it is an identity following from $H_{\mathrm{modular}}=-\log\sigma$. It does not claim the deficit vanishes: it is exactly the relative entropy, non-negative and zero only at the reference state. It does not claim exactness beyond first order for non-commuting states. It does not claim a field-theoretic entanglement Hamiltonian for a region: the algebra is type III. It does not claim the three applications are derived here. It does not claim the modular Hamiltonian is bounded on the pure boundary: it ceases to be an algebra element there.

## Five-Sentence Summary

1. The modular Hamiltonian of a faithful biquaternion state has the closed form $\frac12\log(4/(1-r_0^{2}))e_t-ib\gamma_0$ and its expectation at the reference state is that state's entropy.
2. The first law of entanglement is $\delta S=\delta\langle H_{\mathrm{modular},\sigma}\rangle$ to first order.
3. The exact identity $\delta S=\delta\langle H_{\mathrm{modular},\sigma}\rangle-S(\rho\|\sigma)$ makes the law the statement that relative entropy has no linear term.
4. The identity was verified at $s=0.05$ and $s=0.30$, with the deficit matching $-S(\rho\|\sigma)$ below $2\times10^{-15}$, and at $10^{-4}$ the deficit is $-2.93\times10^{-10}$.
5. The qubit splitting is $2\,\mathrm{artanh}(r_0)$, the law is exact because the modular energy is linear and the relative entropy quadratic, and the three applications remain imported.

## One-Sentence Version

The modular Hamiltonian of a biquaternion state is closed-form and the first law of entanglement is the exact statement that $\delta S$ equals the modular-energy change minus the relative entropy, hence first-order equality with a metric-squared deficit.

## What This Simplification Omits

- The product-formula derivation of the expectation; the strong-subadditivity tensor-power discussion; open questions, notation and further reading.

Kept: the claim; the symbol list; the closed form, its hermiticity and expectation; the first law and the exact identity with the inequality; the verification table and both extra checks; the relative modular operator; the qubit spectrum and the three reasons for exactness; the subsystem and type III limit; the applications; every non-claim.
