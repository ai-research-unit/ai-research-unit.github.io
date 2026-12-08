# __Internal Summary of the Biquaternion Universe Relativistic Quantum Thermodynamics__

**RETIRED, 2026-11-27.** The category is dissolved. Seventeen of its twenty-seven articles are the section `### From the Fluid Equations to Thermodynamics Equations` in *Biquaternion Universe Action* — the state and its functionals, the kinetic bridge, the local thermal state and the three tests, the departures from equilibrium, and the ledger. Five are in `#### Thermality` under *Biquaternion Universe Relativity*, where the inverse temperature is a rapidity, a bound and a circle; four are in *Horizons and Their Thermodynamics* under *Biquaternion Universe Gravity and Cosmology*, where the Unruh effect, the Bisognano–Wichmann theorem, the curved-spacetime KMS condition and the first law of entanglement belong to the wedge; and one, the Reeh–Schlieder theorem, sits with the state space in *The Ladder and the State Space*. The file is kept as the record of what the twenty-seven said; its layer numbering (state 1 to 8, locality 9 to 19, fluid 20 to 26, ledger 27) is the numbering of the retired category and not of the section.


## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Relativistic Quantum Thermodynamics*, twenty-two articles. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It asks whether a quantum field has a thermodynamics, and it answers by building one at three levels: the state (density operator, partition function, Wigner function), the locality (KMS, modular flow, Tolman), and the fluid at a point (entropy current, spin fluid physics, dissipation).

**The ledger, stated first.** Four of the twenty-two articles are transcriptions of standard relativistic thermodynamics; seventeen add something the algebra makes available, and the eighteenth is the ledger that sorts them. The number is not a score: a transcription is what makes the framework comparable with the literature, and the corpus says so.

**The one convention that binds the category.** The entropy inequalities are **real**. The entropy current is declared Hermitian once, and every later inequality — spin diffusion, the positivity form of causal dissipation — is read from its scalar part. An agent that writes a complex entropy production has broken the convention.

**The four menu blocks.**

| Block | Settles |
|---|---|
| Temperature and the state | Wigner function, partition function, quantum thermodynamics, Matsubara, moving frame, Schwinger–Keldysh |
| Locality and the modular structure | KMS, the temperature as the scale of imaginary time, Tomita–Takesaki, modular Hamiltonian, thermal time, curved KMS, Tolman |
| The fluid at a point, and transport | local thermal state, equation of state, entropy current, two-fluid, spin fluid physics, Frenkel, causal dissipation |
| The ledger | the status of the derivation |

**The one-sentence version.** Temperature is the period of imaginary time, and the period is fixed by the same temporal unit that fixes the cone.

## 1. Temperature and the State

**The partition function, and the trace dictionary.**

$$
\boxed{\;Z=2\,\mathrm{Sc}\bigl(e^{-\beta\tilde H_\Psi}\bigr)\;}\qquad
\tilde\varrho_\Psi=\frac{1}{Z}e^{-\beta\tilde H_\Psi},\qquad
F=-\frac{1}{\beta}\log Z,\qquad E=-\frac{\partial\log Z}{\partial\beta}.
$$

The trace is the matrix trace under the dictionary

$$
e_t\mapsto I_2,\qquad \vec e_x\mapsto-i\sigma_1,\qquad \vec e_y\mapsto-i\sigma_2,\qquad \vec e_z\mapsto-i\sigma_3,\qquad
2\,\mathrm{Sc}(\tilde Q)=\operatorname{tr}\mathsf M_2(\tilde Q).
$$

**The non-trivial claim.** The partition function is the trace of the exponential, and the trace is twice the scalar part — the same factor $2$ that appears everywhere in the corpus. The two are not different conventions: $2\,\mathrm{Sc}$ *is* the trace of the two-by-two image, and the image is faithful.

**The Gibbs state and the two-level case.** For $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ the eigenvalues are $h_t\pm|\vec h_\Psi|$, so

$$
\tilde H_\Psi\mapsto h_tI+\vec\sigma\!\cdot\!\vec h_\Psi,\qquad \lambda_\pm=h_t\pm|\vec h_\Psi|,\qquad
Z=2\cosh(\beta|\vec h_\Psi|)\,e^{-\beta h_t}.
$$

and the state is the thermal state of a two-level system with gap $2|\vec h_\Psi|$. **The non-trivial claim.** Every element of $\mathbb{B}_\Psi$ is a two-level Hamiltonian, so the algebra's thermodynamics is the thermodynamics of a qubit *by construction*; the many-body content comes from the tensor product $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$.

**The Wigner function.**

$$
\boxed{\;\tilde W_\Xi(r,\vec p)=\frac{1}{h^{3}}\int d^{3}s\,e^{-i\theta_{\mathrm{spa}}}\,\tilde\Xi^{*}\bigl(r-\tfrac{\vec s}{2}\bigr)\tilde\Xi\bigl(r+\tfrac{\vec s}{2}\bigr)\;}
$$

$$
\int d^{3}p\,\tilde W_\Xi=\tilde\Xi^{*}(r)\tilde\Xi(r)=|\!|\tilde\Xi|\!|^{2},\qquad
\mathrm{Sc}\int d^{3}p\,p_k\,\tilde W_\Xi=|\!|\tilde\Xi|\!|^{2}p_k=m\,j_k,
$$

$$
\int d^{3}p\,\frac{E}{c}\,\tilde W_\Xi=-i\,m\,J_{\Phi,t}.
$$

**The non-trivial claim.** The zeroth moment is the density and the first moment is the current, exactly as in the classical case. The Wigner function is the bridge between the quantum state and the fluid reading, and the bridge is exact for the first two moments and fails beyond them (the moments are not a positive measure).

**Matsubara, moving frame, Schwinger–Keldysh.** The Matsubara formalism is the periodic continuation $r'_t\mapsto r'_t+i\beta$; the moving-frame partition function adds the boost $\beta^{\imath} u_{\imath}$; the Schwinger–Keldysh contour is the doubled algebra $\mathbb{B}\oplus\mathbb{B}$ with the two copies on the two branches.

**One member without a block.** `equilibrium-partition-function-in-a-moving-frame` is one of the four transcriptions: it writes the partition function of a moving frame in the letters and adds the boost and the frame dependence of the thermal element. It is listed here because the section's claims are the framework's and this article's are the standard theory's.

**Source.** `articles_physics/the-partition-function-in-biquaternionic-form.md`, `articles_physics/the-wigner-function-in-biquaternionic-form.md`, `articles_physics/relativistic-wigner-function-and-quantum-kinetics.md`, `articles_physics/quantum-thermodynamics-in-biquaternionic-form.md`, `articles_physics/the-matsubara-thermal-formalism-in-biquaternionic-form.md`, `articles_physics/the-schwinger-keldysh-formalism-in-biquaternionic-form.md`.

## 2. Locality and the Modular Structure

**The KMS condition.**

$$
F_{\tilde Q_1\tilde Q_2}(r'_t)=\omega_\beta\bigl(\tilde Q_1\,\alpha_{r'_t}(\tilde Q_2)\bigr),\qquad 0<\mathrm{Im}(r'_t)<\beta,
$$

$$
\boxed{\;F_{\tilde Q_1\tilde Q_2}(r'_t+i\beta)=F_{\tilde Q_2\tilde Q_1}(-r'_t)\;}
$$

**The non-trivial claim.** KMS is an analyticity statement in the *imaginary part of the temporal coordinate*, and the temporal coordinate is the one whose unit is $i$. The strip $0<\mathrm{Im}\,r'_t<\beta$ is therefore a strip in the direction the algebra already marks: $\beta$ is measured along the same axis that gives the Lorentzian sign.

**The temperature as the scale of imaginary time.**

$$
\beta=\frac{1}{2\pi TT},\qquad \boxed{\;c\beta=\frac{1}{2\pi TT}\;}
$$

**The non-trivial claim, and it is the sharpest in the category.** Since $\beta$ is a *length* along the temporal axis, and the same length appears in the light-cone condition, the temperature and the local speed of light are inversely related:

$$
\boxed{\;T\,c=\mathrm{const},\qquad\text{so}\qquad T\propto\frac{1}{c}\propto n\;}
$$

A medium that slows light raises the temperature of its thermal circle, so the local temperature tracks the local refractive index. The corpus presents this as a *reading* the algebra offers, and it is used, not proved, in the Tolman section.

**Tomita–Takesaki and the modular Hamiltonian.** The modular operator is $\Delta=e^{-\tilde H_{\Psi,\mathrm{modular}}}$ with $\tilde H_{\Psi,\mathrm{modular}}=-\log\tilde\varrho_\Psi$; the modular conjugation is the anti-linear involution of the previous category. **The non-trivial claim.** Thermal time *is* modular time: the flow generated by $-\log\varrho$ is the flow that the KMS condition says is thermal, and in the algebra it is a boost congruence.

**Tolman and curved KMS.**

$$
T\sqrt{-g_{tt}}=\mathrm{const}\qquad\text{(the Tolman relation)},
$$

which in the corpus's letters is $T\,c=\mathrm{const}$ since $c$ is the local light speed read from the norm. **The non-trivial claim.** The Tolman relation and the temperature-as-imaginary-time statement are the same equation: a gravitational redshift of the period is a redshift of the temperature.

**Two members without a block.** `the-local-thermal-structure-kb-as-the-scale-of-imaginary-time` fixes the temperature as the scale of the imaginary period, and `the-modular-hamiltonian-in-biquaternionic-form` writes the modular generator on the algebra. Both are reachable and neither is cited by name in the blocks above, so they are listed.

**Source.** `articles_physics/the-kms-condition-and-the-biquaternion-framework.md`, `articles_physics/the-local-thermal-structure-kb-as-the-scale-of-imaginary-time.md`, `articles_physics/the-hermitian-tomita-takesaki-theory-under-the-biquaternion-framework.md`, `articles_physics/thermal-time-and-the-modular-flow-in-the-biquaternion-framework.md`, `articles_physics/curved-spacetime-kms-and-modular-flow.md`, `articles_physics/covariant-local-equilibrium-and-tolman-temperature.md`.

## 3. The Fluid at a Point, and Transport

**The entropy current and its positivity.**

$$
\tilde J_{\Phi,\mathrm{ent}}=s_{\mathrm{ent}}\,\gamma\bigl(e_t+\vec\beta_{\mathrm{vel}}\bigr),\qquad
\vec\beta_{\mathrm{vel}}=\frac{\vec v}{c},
$$

$$
\boxed{\;\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{ent}}\bigr)\ge0\;}
$$

$$
\sigma_{\mathrm{ent}}=\frac{1}{T}\Bigl(\zeta\,\theta^{2}+2\eta_{\mathrm{sh}}\,\sigma^{\mathrm{sh}}_{{\imath}{\jmath}}\sigma^{\mathrm{sh}}_{{\imath}{\jmath}}+\kappa_{\mathrm{th}}\frac{(\partial_k T)^{2}}{T}\Bigr).
$$

**The non-trivial claim.** The second law is the *vanishing of the vector part*: the divergence of the entropy current must have no vector part, and its scalar part must be non-negative. Equality holds exactly when the three dissipative coefficients vanish.

**The two-fluid model.**

$$
\rho_{\mathrm{num}}=\rho_{\mathrm{num,sup}}+\rho_{\mathrm{num,nrm}},\qquad
s_{\mathrm{ent,sup}}=0,\qquad s_{\mathrm{ent,nrm}}=s_{\mathrm{ent}},
$$

$$
\tilde W_\Phi=\tilde V_{\Phi,\mathrm{nrm}}-\tilde V_{\Phi,\mathrm{sup}},\qquad
\tilde F_{\Phi,\mathrm{fr}}=\frac{\rho_{\mathrm{num,sup}}\rho_{\mathrm{num,nrm}}}{\rho_{\mathrm{num}}}\,B_{\mathrm{frc}}\,\tilde W_\Phi,
$$

$$
\sigma_{\mathrm{ent}}=-\frac{1}{T}\mathrm{Sc}\bigl(\tilde F_{\Phi,\mathrm{fr}}\tilde W_\Phi\bigr).
$$

**The non-trivial claim.** The superfluid component carries no entropy, and the entropy production is proportional to the norm of the relative velocity — the mutual friction term. The two-fluid model is therefore a statement about *which* of the two velocity fields is the thermal one, and the algebra makes the answer a scalar part rather than a choice.

**Spin fluid physics and the Frenkel condition.**

$$
\mathcal F:\quad S_{\Psi,k,\lambda{\jmath}}\,v_{\Phi,{\jmath}}=0,\qquad
\partial_k\tilde u_{\mathrm r}=\tfrac12\vec\Omega_k\,\tilde u_{\mathrm r},\qquad
\partial_k S_{\Psi,k,\lambda{\jmath}}=\tau_{\lambda{\jmath}}.
$$

**The non-trivial claim.** The Frenkel condition is the statement that the spin has no component along the velocity, i.e. that the spin bivector is orthogonal to the flow. In the algebra it is automatic: the spin lives in the informational sector and the velocity in the material one, so their pairing vanishes. The corpus states this as an algebraic *reason* for a condition standard theory imposes.

**Causal dissipation.**

$$
\tau_\Pi\frac{d\Pi}{d\tau}+\Pi=-\zeta\,\theta,\qquad
\tau_\pi\frac{d\pi_{\lambda{\jmath}}}{d\tau}+\pi_{\lambda{\jmath}}=-2\eta_{\mathrm{sh}}\,\sigma^{\mathrm{sh}}_{\lambda{\jmath}},
$$

$$
\omega^{2}+\frac{i}{\tau_q}\omega-\frac{D_{\mathrm{th}}}{\tau_q}k^{2}=0,\qquad
v_{\mathrm{frt}}=\sqrt{\frac{D_{\mathrm{th}}}{\tau_q}},\qquad
\boxed{\;D_{\mathrm{th}}\le\tau_qc^{2}\;}
$$

**The non-trivial claim.** The relaxation time turns the parabolic diffusion equation into a damped wave equation, and causality is the condition that the front velocity not exceed $c$. In the algebra the condition is the statement that the retarded Green's function vanishes outside the cone, which is the causality barrier of the previous category read in the dissipative sector.

**Source.** `articles_physics/the-local-thermal-state-of-a-fluid.md`, `articles_physics/the-equation-of-state-in-biquaternion-form.md`, `articles_physics/the-local-entropy-current.md`, `articles_physics/the-two-fluid-model-in-biquaternionic-form.md`, `articles_physics/spin-fluid-physics-in-biquaternionic-form.md`, `articles_physics/spin-conservation-and-the-frenkel-condition.md`, `articles_physics/causal-dissipative-fluid-physics-in-biquaternionic-form.md`.

## 4. The Ledger

**What the ledger can do.** It states, article by article, which claims are established within the category, which are quoted from standard theory, and which are interpretations the category offers and does not prove.

**What the ledger cannot do.** It cannot state that the framework is right, because no article in the category makes that claim either.

**The division.**

$$
\text{category}=\underbrace{\text{framework content}}_{17\ \text{articles}}\ \cup\ \underbrace{\text{transcription}}_{6,\ 13,\ 14,\ 21}\ \cup\ \underbrace{\text{ledger}}_{22}.
$$

**The non-trivial claim about the division.** A transcription is not a weaker article: it is what makes the framework's claims comparable with the literature. A category of eighteen non-transcriptions would be unreadable to anyone who wanted to check it, and a category of eighteen transcriptions would add nothing. The four are 6, 13, 14 and 21; the arithmetic is $4+17+1=22$.

**Source.** `articles_physics/the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md`.

## Summary

**The category in six formulas.**

$$
Z=2\,\mathrm{Sc}\,e^{-\beta\tilde H_\Psi},\qquad
F_{AB}(r'_t+i\beta)=F_{BA}(-r'_t),\qquad \beta=\frac{1}{2\pi TT},\qquad c\beta=\frac{1}{2\pi TT},
$$

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_{\mathrm{ent}}\bigr)\ge0,\qquad
S_{\Psi,k,\lambda{\jmath}}v_{\Phi,{\jmath}}=0,\qquad D_{\mathrm{th}}\le\tau_qc^{2}.
$$

**Five results to keep.** The partition function is twice the scalar part of the exponential, i.e. the matrix trace. KMS is analyticity in the imaginary temporal coordinate, the same coordinate that carries the Lorentzian sign. $T\,c=\mathrm{const}$, so the local temperature tracks the local light speed. The second law is the vanishing of the vector part of the entropy divergence. The Frenkel condition is automatic because spin and velocity live in different sectors.

**Three refusals.** The category does not prove that the framework is right. It does not claim that $T\,c=\mathrm{const}$ is a prediction: it is a reading. It does not derive the two-fluid model from a microscopic theory; it fixes which velocity carries the entropy.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\beta$ | inverse temperature, imaginary temporal length |
| $\tilde\varrho_\Psi$ | thermal state |
| $\tilde J_{\mathrm{ent}}$ | entropy current |
| $s_{\mathrm{ent}}$ | entropy density |
| $S_{\Psi,k,\lambda{\jmath}}$ | spin tensor |
| $\tau_q$, $\tau_\Pi$, $\tau_\pi$ | relaxation times |
| $v_{\mathrm{frt}}$ | front velocity |

## Further Reading

Core: `the-partition-function-in-biquaternionic-form`, `the-kms-condition-and-the-biquaternion-framework`, `the-local-thermal-structure-k-b-as-the-scale-of-imaginary-time`, `the-local-entropy-current`. Traps: `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation`, `the-two-fluid-model-in-biquaternionic-form`, `causal-dissipative-fluid-physics-in-biquaternionic-form`.
