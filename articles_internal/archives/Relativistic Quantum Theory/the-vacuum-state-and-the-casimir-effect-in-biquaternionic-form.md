# __The Vacuum State and the Casimir Effect in Biquaternionic Form__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-vacuum-state-and-the-casimir-effect-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The **vacuum state** $|0\rangle$ is the no-particle state of a quantized field, and the **zero-point energy** is what the field costs when it is in that state: half a quantum of energy per mode, summed over all modes. In ordinary quantum field theory that sum is quartically divergent and is discarded by normal ordering, but its **dependence on the boundary conditions** is finite, universal, and observable. Two parallel conducting plates, separated by a distance $a$ and otherwise isolating a region of the vacuum, change the permitted modes; the resulting change in the zero-point energy is the **Casimir energy**, and the force that follows is the **Casimir force**. This article asks what the biquaternion framework of this series says about the vacuum state and about that force, and it separates sharply what the algebra supplies from what the standard theory supplies.

The subject has a well-known trap, and this article is built around it. The naive mode sum for the Casimir energy **diverges** — quartically, as the fourth power of an imposed cutoff — and the familiar finite answer does not follow from the divergent sum by any rearrangement. The finite part appears only after a regularisation that must be justified rather than asserted. This article therefore does not present the number first and the justification afterwards. It exhibits the divergent sum, shows exactly where the divergence sits and how it is removed, and verifies the final force on two independent routes. Where the justification of a step is incomplete, that is said plainly.

A second trap is a factor of two. The bookkeeping of polarisations in the covariant quantisation of the Maxwell field is notoriously easy to get wrong, and the framework has something precise to say about it: the indefinite metric of the covariant treatment is the biquaternion norm of the material sector $\mathbb{B}_{\Phi}$, and the sum of its signs fixes the effective number of polarisations. The article is explicit about which modes are counted.

The division between what is established and what is interpretation is stated here and kept throughout.

- **Established, and recomputed below.** The one-mode vacuum state of the framework is an idempotent of the informational sector $\mathbb{B}_{\Psi}$, and the reduction formula $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi^{*})$ gives vacuum expectation values for one fermionic mode once $\tilde\Pi_{\mathrm{id},+}$ is defined below. The zero-point energy of the free Maxwell field is a **central scalar** — a multiple of $e_t$ — so it commutes with everything and is unobservable as a constant, exactly as the harmonic-oscillator article records for the trace part of a Hamiltonian. Its dependence on the plate separation, however, is not constant. The bare mode sum diverges; the spectral-zeta route and the heat-kernel route give, independently,
$$
\boxed{\;\frac{E_{\mathrm{EM}}}{A}=-\frac{\pi^{2}\,c}{1440\pi \,a^{3}},\qquad
\frac{F_{\mathrm{EM}}}{A}=-\frac{\pi^{2}\,c}{480\pi \,a^{4}}\;},
$$
with the force **attractive**. The factor of two between the electromagnetic result and the Dirichlet-scalar result is fixed by the two physical transverse polarisations, whose sum reproduces the biquaternion norm of $\mathbb{B}_{\Phi}$.
- **Interpretation.** Interpreting the vacuum energy as the trace part, or scalar part, of the field Hamiltonian, and reading the framework's local complex structure as a possible home for boundaries, are interpretations of algebraic facts. The first is precise and is developed below; the second is a suggestion, flagged as such.
- **Gaps, left visible.** There is no bosonic ladder in $\mathbb{B}$, so the photon's Fock vacuum is a standard construction on an imported module rather than an object of the algebra. The perfectly conducting plates and their boundary conditions have no native description in the framework. The algebra does not select a regularisation. And the framework reproduces the standard Casimir result rather than modifying it, so it supplies no empirical discriminator here.

The article is organised as follows. The next section fixes the vacuum state in the framework. The section after that treats the zero-point energy and its central-scalar character. The following section sets up the parallel-plate configuration and exhibits the divergent mode sum. Two sections then regularise it by two independent routes. A section accounts for the polarisations and the factor of two. A section states the force, its sign, and its verification. A section separates what the framework supplies from what it imports, a short section treats boundaries and the local complex structure as an open direction, and the article closes with open questions.

## The Vacuum State in the Framework

The Fock space of a field is the direct sum of the symmetric or antisymmetric tensor powers of the one-particle space, and the **vacuum** $|0\rangle$ spans its degree-zero term:
$$
\mathcal{F}=\bigoplus_{n\ge0}\Big(\mathcal{H}_1^{\otimes n}\Big)_{\pm},\qquad |0\rangle\ \text{spans the } n=0 \text{ term},
$$
annihilated by every annihilation operator, $a_{\mathrm{fop},r}|0\rangle=0$. In the covariant Maxwell case the physical vacuum is additionally annihilated by the subsidiary combination $(a_{\mathrm{fop},0}-a_{\mathrm{fop},3})$ that removes the timelike and longitudinal excitations. None of this is specific to the biquaternion framework; it is the standard second-quantised vacuum, which the companion articles transcribe.

The question that is specific to the framework is: **is the vacuum state an object of $\mathbb{B}$?** The answer has a positive part and a negative part, and they apply to different things.

**The one-mode vacuum is native.** For a single fermionic mode the algebra contains the whole ladder, as *Fock Space and Creation/Annihilation Operators in Biquaternionic Form* establishes. With
$$
\vec\Pi_{\mathrm{nil},x}=\tfrac12\big(i\vec e_x-\vec e_y\big),\qquad
\vec\Pi_{\mathrm{nil},y}=\tfrac12\big(i\vec e_x+\vec e_y\big),\qquad
\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t,
$$
the number operator is the idempotent
$$
\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},y}\vec\Pi_{\mathrm{nil},x}=\tfrac12\big(e_t-i\vec e_z\big)\in\mathbb{B}_{\Psi},
$$
so the **vacuum idempotent** is the complementary one
$$
\boxed{\;\vert 0\rangle\langle 0\vert=e_t-\tilde\Pi_{\mathrm{id},-}=\tfrac12\big(e_t+i\vec e_z\big)=\tilde\Pi_{\mathrm{id},+}\in\mathbb{B}_{\Psi}\;}.
$$
Here $i\vec e_z$ is a root of $+1$, $(i\vec e_z)^2=e_t$, and $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$ are its two associated idempotents. The vacuum state is therefore realized, for one mode, as a pure-state idempotent of the informational sector, and the fermion parity is the Hermitian element $(-1)^F=e_t-2\tilde\Pi_{\mathrm{id},-}=i\vec e_z$. A vacuum expectation value of an observable $\tilde H_\Psi\in\mathbb{B}_{\Psi}$ is then the pairing formula
$$
\langle\tilde H_\Psi\rangle_{0}=2\,\mathrm{Sc}\big(|0\rangle_{*}\langle 0|\,\tilde H_\Psi\big)=2\,\mathrm{Sc}\big(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi\big),
$$
which is the Born rule of the informational sector specialized to the vacuum. This is the one place where the framework's vacuum is genuinely algebraic rather than transcribed.

**The field vacuum is not.** For a field, the vacuum is the $n=0$ term of a Fock space built from a module, and the companion article's finding applies unchanged: the Fock space is not a subalgebra of $\mathbb{B}$, and beyond one mode not even the operator algebra is. In particular the **photon vacuum is not an element of $\mathbb{B}$**, because there is no bosonic mode in the algebra at all: no pair $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\in\mathbb{B}$ satisfies $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$, since a commutator has vanishing scalar part while $2\,\mathrm{Sc}(e_t)=2$. The electromagnetic vacuum is therefore the standard Fock vacuum of the mode algebra of *Canonical Quantization of the Biquaternion Maxwell Field*; the framework contributes the module on which it is built (the transverse polarization plane in the vector part of $\mathbb{B}_{\Phi}$) and the notation, but no native ladder.

The honest summary is this: "the biquaternion vacuum" is not a biquaternion. For one fermionic mode it is an idempotent of $\mathbb{B}_{\Psi}$; for a field it is a state in a module, and the algebra supplies neither the bosonic ladder that creates the photons nor, as the next section shows, a reason to prefer one regularisation of its energy over another.

## The Zero-Point Energy and the Trace Part

**From the mode expansion.** The free Maxwell potential expands in four covariant polarisations,
$$
A_{\imath}(x)=\int\!d^{3}\nu_{\Phi}A_{\mathrm{mode},m}\sum_{r=0}^{3}
\Big(a_{\mathrm{fop},r}(2\pi\vec\nu_\Phi)\,\epsilon_{r,\imath}(2\pi\vec\nu_\Phi)\,\exp(-ik\cdot x)
+a_{\mathrm{fop},r}^{\dagger}(2\pi\vec\nu_\Phi)\,\epsilon^{(r)*}_{\imath}(2\pi\vec\nu_\Phi)\,\exp(+ik\cdot x)\Big),
\qquad
\big[a_{\mathrm{fop},r}(2\pi\vec\nu_\Phi),a_{\mathrm{fop},s}^{\dagger}(\vec\nu_2)\big]=\sigma_{\mathrm{met},r}\,\delta_{rs}\,\delta^{(3)}(\vec\nu_\Phi-\vec\nu_2),
$$

where $A_{\mathrm{mode},m}^{2}=\frac{c}{2\omega_{\mathrm{mode},m}}$, a length: the mode amplitude is named through its square, because a root of a frequency is a half power of the base units, and $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$, $\omega_{\mathrm{mode},m}=c\lvert2\pi\vec\nu_\Phi\rvert$ an angular frequency for the massless field, and $k\cdot x=2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\omega_{\mathrm{mode},m} r'_t/c$. The normal-ordered Hamiltonian is
$$
:\!H\!:\,=\sum_{r=0}^{3}\int\!d^{3}\nu_{\Phi}\,\sigma_{\mathrm{met},r}\,f_{\mathrm{frq},k}\,a_{\mathrm{fop},r}^{\dagger}(2\pi\vec\nu_\Phi)a_{\mathrm{fop},r}(2\pi\vec\nu_\Phi),
$$
and the constant discarded in passing to the normal-ordered form is the zero-point energy.

**Its value.** Reordering the modes produces, per mode, the contribution $\sum_r\sigma_{\mathrm{met},r}\,\tfrac12f_{\mathrm{frq},k}$. Since
$$
\boxed{\;\sum_{r=0}^{3}\sigma_{\mathrm{met},r}=-1+1+1+1=2\;},
$$
the zero-point constant of the covariant field is that of **two** transverse modes, $f_{\mathrm{frq},k}$ per mode, and the free vacuum energy is the quartically divergent integral
$$
E_0=\sum_{r=0}^{3}\sigma_{\mathrm{met},r}\sum_{\text{modes}}\tfrac12f_{\mathrm{frq},k}=2\,V\!\int\!d^{3}\nu_{\Phi}\,\tfrac12\frac{1}{2\pi}\,c\lvert2\pi\vec\nu_\Phi\rvert
\;\xrightarrow[\ \Lambda\ ]{}\;\frac{c\,\Lambda^{4}}{16\pi \,\pi^{2}}\,V .
$$
The coefficient is the free-space density for two polarisations; the divergence is quartic and proportional to the volume $V$. This is the biquaternion transcription of the standard fact that the electromagnetic zero-point energy diverges as the fourth power of the cutoff. The Dirac parent is the mirror case: there the normal-ordering constant is *negative*,
$$
E_{\mathrm{D},0}=-\,2V\!\int\!\frac{d^{3}p}{h^{3}}\,E_{\vec p},
$$
also quartically divergent, as that article records. The sign difference (positive for bosons, negative for the two fermion branches) is the standard one and is not removed by the framework.

**The zero-point energy is a central scalar.** In the framework the zero-point coefficient multiplies the identity $e_t$: it is a real number, hence an element of the **centre** $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ of $\mathbb{B}$. A central scalar commutes with every biquaternion and, in the evolution $\tilde{Ϛ}_{\Psi}\mapsto\tilde U\tilde{Ϛ}_{\Psi}\tilde U^{*}$ with $\tilde U=\exp(-i\theta_{\mathrm{evo}})$, contributes only a phase that cancels. This is exactly the statement of *The Harmonic Oscillator in Biquaternionic Form*: the trace part $h_t$ of a Hamiltonian is a central scalar, and "the zero-point energy is unobservable and the trace part of the Hamiltonian is a central scalar are the same statement". The reduction formula makes "trace part" literal, $2\,\mathrm{Sc}(\tilde H_\Psi)$.

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_\Psi$ times the interval over $\frac{1}{2\pi}\,c$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

This gives the framework's interpretation of the vacuum energy, and it is the reason the Casimir effect is the right place to look for it. A **constant** central scalar is unobservable; but if the constant depends on an external parameter — here the plate separation $a$ — its gradient is a force. The Casimir force is precisely the gradient of a central scalar, and it is observable for that reason. The algebra does not make the zero-point energy observable; it makes the *variation* of a central scalar observable, and that is all the Casimir effect requires.

## The Parallel-Plate Configuration and the Divergent Sum

**The configuration.** Two perfectly conducting parallel plates of area $A$, separated by a distance $a$ along $\vec e_z$, bound a region of the vacuum. The plates are idealised: they impose $E_\parallel=0$ and $B_\perp=0$ on their surfaces, which is a boundary condition on the field, not a property of the algebra. It should be said at the outset that **the framework has no native description of a boundary**: the free-field algebra of the companion articles is formulated on the whole of spacetime, and the conductors are external structure. What the framework does supply is the space in which the mode structure is counted, as the next section makes precise.

**The modes.** Between the plates the longitudinal wavevector is quantized, $k_3=n\pi/a$, and the transverse wavevector $\vec\nu_\perp$ is continuous. The electromagnetic modes separate into
$$
\text{TE}_n:\ n=1,2,\dots,\qquad
\text{TM}_n:\ n=1,2,\dots,\qquad
\text{TEM}:\ n=0,
$$
each with frequency $\omega=c\sqrt{\vec\nu_\perp^{2}+(\pi n/a)^{2}}$. The TE and TM families each carry **one** polarization for every $n\ge1$; the single $n=0$ mode is the transverse electromagnetic (TEM) mode with $\omega=c|\vec\nu_\perp|$, independent of $a$. The bare zero-point energy per unit area of the plates is therefore
$$
\frac{E(a)}{A}=\frac{c}{4\pi}\int\!\frac{d^{2}k_\perp}{(2\pi)^2}
\Bigg[\,2\sum_{n=1}^{\infty}\sqrt{\vec\nu_\perp^{2}+\Big(\frac{\pi n}{a}\Big)^{2}}
\;+\;|\vec\nu_\perp|\,\Bigg].
$$

**Why it diverges, and where.** The factor $2$ multiplies the two polarization families; the last term is the $a$-independent TEM mode. The sum $\sum_{n\ge1}$ and the integral over $\vec\nu_\perp$ both diverge at large arguments, and the divergence is not a defect of the notation: a momentum cutoff $\Lambda$ on the free vacuum gives, as in the previous section, an energy density $\frac{c\,\Lambda^{4}}{16\pi \,\pi^{2}}$ per unit volume, so the bare zero-point energy of any region of volume $V$ diverges as $\frac{c\,\Lambda^{4}\,V}{16\pi \,\pi^{2}}$, together with surface terms of order $\Lambda^{2}$ and a possible logarithm. The quantity in the bare zero-point sum above is not a number; it is a cutoff-dependent expression.

**The physical subtraction.** The Casimir energy is not the bare sum but the *change* in the zero-point energy produced by the plates. In the mode-density formulation this is
$$
\frac{E_{\mathrm{cas}}(a)}{A}
=\frac{c}{4\pi}\int\!\frac{d^{2}k_\perp}{(2\pi)^2}
\Bigg[\,2\sum_{n=1}^{\infty}\sqrt{\vec\nu_\perp^{2}+\Big(\frac{\pi n}{a}\Big)^{2}}
\;-\;2\,\frac{a}{\pi}\int_{0}^{\infty} dq\,\sqrt{\vec\nu_\perp^{2}+q^{2}}\,\Bigg],
$$
in which the continuum integral $2\,\frac{a}{\pi}\int_0^\infty dq\,(\cdots)$ is the free-space zero-point energy per unit length at the same transverse momentum — the factor $a/\pi$ is the mode density of the discrete $k_3=\pi n/a$, and without it the two terms are not commensurable — and the TEM term has been dropped because it is $a$-independent and its contribution to the force vanishes. The subtraction is what the physical statement "the energy of the vacuum in the bounded region minus the energy of the same vacuum without the plates" means, and it is the subtraction that removes the volume divergence: the leading $\Lambda^{4}$ term is identical in the two configurations and cancels. What survives of the surface terms is an $a$-independent plate self-energy — a constant in $a$ — and, beyond it, a finite remainder that depends on $a$.

It has to be said clearly that this subtracted expression is still not an evaluable expression term by term. The two terms separately diverge; only their difference is finite, and it must be defined by a regularisation. The rest of the article evaluates that difference by two routes, and this is where the well-known trap lies.

**The Euler–Maclaurin route does not close the problem by itself.** A natural attempt is to expand the sum in this subtracted expression by the Euler–Maclaurin formula. That expansion correctly exhibits the divergence structure — the cutoff powers $\Lambda^{4},\Lambda^{2}$ and the surface terms. But for the summand
$$
g(x)=\sqrt{\vec\nu_\perp^{2}+\Big(\frac{\pi x}{a}\Big)^{2}},
$$
which is **even** in $x$ and **linearly growing**, the finite part produced by the naive form of Euler–Maclaurin is not the physical one. The reason is exact and worth stating: the finite remainder is sensitive to (i) the branch cut of $g$ in the complex plane and (ii) the discreteness (the floor) hidden in the mode count, neither of which the derivative-at-zero terms see. Applied naively, the odd-derivative terms all vanish and the formula returns an $a$-independent finite part — a spurious zero for the force. This is recorded here as a **finding, not smoothed over**: the divergence bookkeeping by Euler–Maclaurin is valid, but the finite Casimir term must be obtained from a regularisation whose continuation is controlled, which is what the next two sections do. The two routes that follow are independent of each other and agree.

## First Route: the Spectral Zeta Function

The spectral zeta function of the Dirichlet-type problem is
$$
\zeta_3(s)=\sum_{n=1}^{\infty}\int\!\frac{d^{2}k_\perp}{(2\pi)^2}\,
\Big(\vec\nu_\perp^{2}+\Big(\frac{\pi n}{a}\Big)^{2}\Big)^{-s},
$$
defined for $\mathrm{Re}\,s>\tfrac32$ and continued from there. The transverse integral is elementary,
$$
\int\!\frac{d^{2}k_\perp}{(2\pi)^2}\,\big(\vec\nu_\perp^{2}+m^{2}\big)^{-s}
=\frac{1}{4\pi}\,\frac{\Gamma(s-1)}{\Gamma(s)}\,m^{2-2s},
$$
so with $m=\pi n/a$,
$$
\zeta_3(s)=\frac{1}{4\pi}\frac{\Gamma(s-1)}{\Gamma(s)}\Big(\frac{\pi}{a}\Big)^{2-2s}\zeta(2s-2),
$$
where $\zeta$ on the right is the Riemann zeta function. The bare zero-point energy per unit area of the Dirichlet-type problem is recovered by continuing to $s=-\tfrac12$,
$$
\frac{E_{\mathrm{Dir}}}{A}=\frac{c}{4\pi}\,\zeta_3\!\left(-\tfrac12\right),
$$
because the exponent $s$ is conjugate to the frequency, and this is the sense in which the "sum of half-quantum-per-mode" is the zeta function at $s=-\tfrac12$.

**Where the divergence went.** The continued zeta function has a pole where $\zeta(2s-2)$ has its pole, at $2s-2=1$, that is $s=\tfrac32$; this is the quartic volume divergence in disguise, and it sits exactly at the lower edge of the domain of convergence of the defining series, the boundary line $\mathrm{Re}\,s=\tfrac32$ of the half-plane $\mathrm{Re}\,s>\tfrac32$ in which the series converges. The continuation past the pole is unique given the functional equation of $\zeta$, and it is that uniqueness which makes the finite value at $s=-\tfrac12$ meaningful. In the language of the previous section: the pole is the cutoff divergence, and the analytic continuation is the statement that the divergence is a **local** term (a volume term, plus lower local terms) which is subtracted by the physical mode-density subtraction; the remaining finite part is universal. This is the justification of the regularisation, and it is the standard one.

**The value.** Evaluating the continued zeta function at $s=-\tfrac12$ uses
$$
\frac{\Gamma(-3/2)}{\Gamma(-1/2)}=-\frac23,\qquad \zeta(-3)=\frac{1}{120},
$$
giving
$$
\boxed{\;\frac{E_{\mathrm{Dir}}}{A}
=\frac{c}{4\pi}\cdot\frac{1}{4\pi}\Big(-\frac23\Big)\Big(\frac{\pi}{a}\Big)^{3}\frac{1}{120}
=-\frac{\pi^{2}\,c}{2880\pi \,a^{3}}\;}.
$$
This is the Casimir energy per unit area of a **single** massless scalar degree of freedom with Dirichlet-type boundary conditions. Every factor has been recomputed; in particular $\zeta(-3)=1/120$ and the gamma ratio $-2/3$ were checked independently.

## Second Route: the Heat Kernel and the Modular Relation

The second route uses the heat kernel rather than the mode sum directly, and it is independent of the first: it evaluates a convergent integral and uses $\zeta(4)=\pi^{4}/90$, not $\zeta(-3)$.

**The heat kernel.** The integration variable is the heat-kernel proper time $\tau_{\mathrm{hk}}$, a squared length with $[\tau_{\mathrm{hk}}]=\mathrm{m^{2}}$ and not the temporal coordinate $r'_t$ of the rest of the corpus; the exponent $\tau_{\mathrm{hk}}(4\pi^{2}\vec\nu_\perp^{2}+(\pi n/a)^{2})$ must be a number, and with a length in that slot it is not. For the Dirichlet-type problem the heat kernel per unit area is
$$
G_{\mathrm{prop}}(\tau_{\mathrm{hk}})=\sum_{n=1}^{\infty}\int\!d^{2}\nu_\perp\,
\exp(-\tau_{\mathrm{hk}}(4\pi^{2}\vec\nu_\perp^{2}+(\pi n/a)^{2}))
=\frac{1}{4\pi \tau_{\mathrm{hk}}}\sum_{n=1}^{\infty}\exp(-(\pi n/a)^{2}\tau_{\mathrm{hk}}),
$$
and the free-space heat kernel, which is its $a\to\infty$ limit, is
$$
G_{\mathrm{prop},\infty}(\tau_{\mathrm{hk}})=\frac{1}{4\pi \tau_{\mathrm{hk}}}\cdot\frac{a}{2\sqrt{\pi \tau_{\mathrm{hk}}}}=\frac{a}{8\pi^{3/2}\tau_{\mathrm{hk}}^{3/2}} .
$$
The **Jacobi modular relation** for the theta function,
$$
\sum_{n=-\infty}^{\infty}\exp(-\alpha n^{2})=\sqrt{\frac{\pi}{\alpha}}\sum_{n_{\mathrm{sum}}=-\infty}^{\infty}\exp(-\pi^{2}n_{\mathrm{sum}}^{2}/\alpha),
$$
with $\alpha=\pi^{2}\tau_{\mathrm{hk}}/a^{2}$, gives the exact difference
$$
G_{\mathrm{prop}}(\tau_{\mathrm{hk}})-G_{\mathrm{prop},\infty}(\tau_{\mathrm{hk}})=-\frac{1}{8\pi \tau_{\mathrm{hk}}}
+\frac{a}{4\pi^{3/2}\tau_{\mathrm{hk}}^{3/2}}\sum_{n_{\mathrm{sum}}=1}^{\infty}\exp(-a^{2}n_{\mathrm{sum}}^{2}/\tau_{\mathrm{hk}}).
$$
The first term is $a$-independent: it is a constant energy, contributes nothing to the force, and is the vestige of the surface divergence. The second term is the **Casimir part**: it is exponentially small as $\tau_{\mathrm{hk}}\to0$, so its zeta integral converges without any subtraction, and it vanishes as $a\to\infty$, which is what a Casimir energy must do. Its appearance from a modular transformation is the precise sense in which the finite part comes from the "winding" of the free modes around the compact direction of size $a$, not from the divergent mode count.

**The value.** The Casimir energy per unit area is
$$
\frac{E_{\mathrm{cas}}}{A}=\frac{c}{4\pi}\,\frac{1}{\Gamma(-1/2)}\int_{0}^{\infty}\tau_{\mathrm{hk}}^{-3/2}\big[G_{\mathrm{prop}}(\tau_{\mathrm{hk}})-G_{\mathrm{prop},\infty}(\tau_{\mathrm{hk}})\big]_{\mathrm{cas}}d\tau_{\mathrm{hk}},
$$
and with the Casimir part of the exact heat-kernel difference the $\tau_{\mathrm{hk}}$-integral is elementary,
$$
\int_{0}^{\infty}\tau_{\mathrm{hk}}^{-3}\,\exp(-a^{2}n_{\mathrm{sum}}^{2}/\tau_{\mathrm{hk}})\,d\tau_{\mathrm{hk}}=\frac{1}{a^{4}n_{\mathrm{sum}}^{4}} .
$$
Therefore
$$
\frac{E_{\mathrm{cas}}}{A}
=-\frac{c}{32\pi \,\pi^{2}\,a^{3}}\sum_{n_{\mathrm{sum}}=1}^{\infty}\frac{1}{n_{\mathrm{sum}}^{4}}
=-\frac{c}{32\pi \,\pi^{2}\,a^{3}}\cdot\frac{\pi^{4}}{90}
=-\frac{\pi^{2}\,c}{2880\pi \,a^{3}},
$$
in agreement with the Dirichlet-scalar result. The agreement of two routes that use different special values ($\zeta(-3)$ versus $\zeta(4)$) and different manipulations (analytic continuation of a divergent sum versus a modular identity on a convergent difference) is the verification the subject requires. The modular route also makes the location of the divergence explicit: it is the $a$-independent term $-(8\pi \tau_{\mathrm{hk}})^{-1}$, which is removed by the physical subtraction and carries no force.

**A different case, checked.** The same machinery on the one-dimensional problem — a massless scalar between two Dirichlet points — gives
$$
E_{1\mathrm{D}}=-\frac{\pi\,c}{48\pi \,a},
$$
which the zeta route reproduces from $\zeta(-1)=-\tfrac1{12}$ and the heat-kernel route from $\zeta(2)$. Both the three-dimensional and the one-dimensional results were recomputed from the definitions, and the numerical value of the three-dimensional sum was confirmed against the closed form (details in the companion). The reason to check two cases is the discipline of the corpus: a formula that agrees with the case that suggested it is not thereby verified.

## The Polarizations and the Factor of Two

The two routes above computed the **Dirichlet-scalar** energy for a single massless scalar degree of freedom. The electromagnetic Casimir energy is **twice** it, and this factor is where the classic error lives. It has three equivalent descriptions, and they must be kept distinct.

**From the mode count.** In the bare zero-point sum above the factor $2$ multiplies $\sum_{n\ge1}$ and stands for the TE and TM families, one polarization each, both with $n\ge1$. The single remaining mode, the $n=0$ TEM mode, has frequency $c|\vec\nu_\perp|$ independent of $a$ and contributes nothing to the force. The $a$-dependent part of the electromagnetic zero-point sum is therefore exactly **two** Dirichlet-type sums, hence
$$
\frac{E_{\mathrm{EM}}}{A}=2\cdot\Big(-\frac{\pi^{2}\,c}{2880\pi \,a^{3}}\Big)=-\frac{\pi^{2}\,c}{1440\pi \,a^{3}} .
$$

**From the indefinite metric.** In the covariant mode algebra the four polarisations carry the metric $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$, and the zero-point constant is $\sum_r\sigma_{\mathrm{met},r}\,\tfrac12f_{\mathrm{frq}}=2\cdot\tfrac12f_{\mathrm{frq}}$. The timelike mode's negative sign is essential: summing four polarisations with a positive sign would give $4\cdot\tfrac12f_{\mathrm{frq}}$, **double** the correct zero-point energy. The indefinite metric is not a technicality of the covariant fixing condition; it is what makes the mode count come out right.

**From the algebra.** Both descriptions have the same home in the framework. The four polarization directions of the covariant treatment are the four directions $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ of the material sector, and the metric $\sigma_{\mathrm{met}}$ is the biquaternion norm $\langle\tilde{Q}\rangle_{\natural}=|\vec q|^{2}-q_t^{2}$ of $\mathbb{B}_{\Phi}$, as *The Photon in Biquaternionic Form* establishes. The **two physical polarisations** are the plane in the vector part of $\mathbb{B}_{\Phi}$ orthogonal to the propagation direction $\vec u_\Phi$, with projector $P_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$. The factor of two is thus native: it is the dimension of the transverse plane fixed by the algebra's own biquaternion norm. What is **not** native is the **removal** of the timelike and longitudinal directions: the algebra supplies the indefinite metric and the transverse plane, but the subsidiary condition that discards the unphysical directions is imported, exactly as the canonical-quantisation article records.

The three descriptions agree, and the agreement is the check on the factor of two: the mode count gives $2$; the indefinite metric gives $\sum_r\sigma_{\mathrm{met},r}=2$; the algebra gives the two-dimensional transverse plane. A reader who counts four polarisations with positive weight, or who forgets that the TEM mode is $a$-independent, will be wrong by a factor of two or by an additive constant, and neither error is visible in the final number without this bookkeeping.

## The Casimir Force: Sign Convention and Two Verifications

**Sign convention.** Let $E(a)$ be the vacuum energy of the bounded region at separation $a$, per unit area. The force per unit area on a plate is
$$
\frac{F}{A}=-\frac{\partial}{\partial a}\frac{E(a)}{A},
$$
so a **negative** $F$ is a force that pulls the plates together (attractive), and the corresponding pressure between the plates is a tension. This is the convention used throughout.

**Route one.** Differentiating the electromagnetic energy, which is twice the Dirichlet-scalar result,
$$
\boxed{\;\frac{E_{\mathrm{EM}}}{A}=-\frac{\pi^{2}\,c}{1440\pi \,a^{3}}
\quad\Longrightarrow\quad
\frac{F_{\mathrm{EM}}}{A}
=-\frac{\partial}{\partial a}\Big(-\frac{\pi^{2}\,c}{1440\pi \,a^{3}}\Big)
=-\frac{\pi^{2}\,c}{480\pi \,a^{4}}<0\;}.
$$
The force is **attractive**. Note the sign chain: $E$ is negative and *increases* with $a$ (it goes to zero from below), so its derivative is positive and the force is negative.

**Route two.** The heat-kernel expression gives the same energy as a function of $a$ before any differentiation: the Casimir part of the exact heat-kernel difference scales as $a^{-3}$, so $E_{\mathrm{EM}}/A\propto a^{-3}$ and the force is $3$ times the energy per unit area divided by $a$,
$$
\frac{F_{\mathrm{EM}}}{A}=\frac{3}{a}\cdot\Big(-\frac{\pi^{2}\,c}{1440\pi \,a^{3}}\Big)=-\frac{\pi^{2}\,c}{480\pi \,a^{4}} .
$$
The scaling argument uses only the $a^{-3}$ dependence that the modular relation exhibits term by term; it is genuinely independent of the differentiation of the zeta result.

Both routes give $-\frac{\pi^{2}\,c}{480\pi \,a^{4}}$, and both were recomputed symbolically along with the energies. The one-dimensional case gives the same structure, $E_{1\mathrm{D}}=-\frac{\pi\,c}{48\pi \,a}$ and $F_{1\mathrm{D}}=-\frac{\pi\,c}{48\pi \,a^{2}}$, attractive, as a second case on which the sign convention was checked. The force is **attractive** in both. It is worth restating that this is the standard electromagnetic Casimir result, reproduced and not modified: the framework's contribution here is the polarisation bookkeeping and the central-scalar interpretation, not a new force.

## What the Framework Supplies and What It Imports

| Feature | Status in the framework | Where it comes from |
|---|---|---|
| Vacuum state (one fermionic mode) | Native | idempotent $\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z)\in\mathbb{B}_{\Psi}$; pairing formula |
| Vacuum expectation values (one mode) | Native | $\langle\tilde H_\Psi\rangle_0=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi^{*})$ |
| Fermion parity of the vacuum | Native | $(-1)^F=i\vec e_z$ |
| Zero-point energy as a central scalar | Native (interpretation) | trace part of $\tilde H_\Psi$; commutes |
| Two physical transverse polarisations | Native | $\vec u_\Phi$-orthogonal plane in $\mathrm{Vect}(\mathbb{B}_{\Phi})$ |
| Indefinite metric $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ | Native | biquaternion norm of $\mathbb{B}_{\Phi}$ |
| Factor of two (EM vs Dirichlet scalar) | Native | $\sum_r\sigma_{\mathrm{met},r}=2$; two transverse polarisations |
| Photon Fock vacuum | Imported | no bosonic ladder in $\mathbb{B}$ |
| Field mode algebra and Fock space | Imported | standard quantisation on a module |
| Conducting plates and boundary conditions | Imported | no native description of a boundary |
| Removal of timelike/longitudinal | Imported | subsidiary condition; no algebraic principle |
| Regularisation / analytic continuation | Imported | algebra selects no regularisation |
| The numerical Casimir coefficient | Standard | reproduced, not derived from $\mathbb{B}$ |

**What the algebra supplies.** The one-mode vacuum and its expectation values; the central-scalar character of the zero-point energy; the transverse plane and the indefinite metric that fix the polarisation count. These are genuine and are the framework's specific content for this problem.

**What the algebra does not supply.** The bosonic ladder (so the photon vacuum is not an algebra element); the boundary conditions imposed by the conductors; the regularisation that extracts the finite part of the divergent sum; and the removal of the unphysical polarisations. It also supplies no modification of the numerical result: the Casimir force is reproduced.

## Boundaries, the Local Complex Structure, and the Lifshitz Direction

The one structural feature of the framework that bears on boundaries is the **local complex structure**. In the framework the speed of light in a medium, $c=1/\sqrt{\epsilon\mu}$, is local, and the material sector's complex structure is a local structure that changes from point to point; this is developed in *Electromagnetism in Media: The Local Complex Structure at Work*. An interface at which $\epsilon$ and $\mu$ jump is the framework's natural generalisation of a "plate": a boundary is a place where the local complex structure is discontinuous.

This suggests, but does not establish, a genuinely biquaternionic route to the finite-temperature and dielectric Casimir effect of **Lifshitz**: the force between two media characterised by reflection coefficients is obtained from the vacuum mode structure of a locally complex medium, and the framework's local $c$ is the parameter in which those interfaces are written. It is recorded here as a **direction, not a result**: no reflection coefficient has been computed from the algebra, no dielectric Casimir force has been derived, and the perfectly conducting plate used above is recovered only in the limit of an infinite-contrast interface. The suggestion is that the framework's local complex structure may be the natural home for the boundaries that the free-field algebra does not describe; whether it is remains open.

## Open Questions

1. **The regularisation principle.** The algebra contains no criterion selecting a regularisation; both routes above imported the standard analytic continuation. Is there any biquaternion structure — for instance, the uniqueness of the continuation of a sector-valued zeta function — that could select one, or is the choice irreducibly extrinsic? The parents record the same openness for the zero-point energy.

2. **The central-scalar interpretation.** The zero-point energy is a central scalar and its *variation* is observable. Is the identification of "vacuum energy" with "the scalar part of $\tilde H_\Psi$" more than an interpretation, or does it have content — for example, a statement about which quantities can appear in a force?

3. **Native boundaries.** Can the conducting plate be described as an interface of the local complex structure, so that the boundary condition is derived rather than imposed? This is the most concrete route by which the framework might add something to the standard Casimir calculation, and it is not taken here.

4. **The sector straddle and the vacuum.** The canonical-quantisation article leaves undecided whether $\tilde A_{\Phi}\in\mathbb{B}_{\Phi}$ and $\tilde\pi\in\mathbb{B}_{\Psi}$ has algebraic content. The vacuum is neutral under the sector structure in the sense that its idempotent lies in $\mathbb{B}_{\Psi}$ while the potential lies in $\mathbb{B}_{\Phi}$; whether the vacuum state straddles the sectors in a meaningful way is open.

5. **Fermionic vacuum energy and the sign.** The Dirac parent's normal-ordering constant is negative and quartically divergent. The framework gives the bosonic and fermionic constants opposite signs by transcription. Whether the algebra relates the two signs — supersymmetric cancellation, or a sector statement — is not addressed here.

6. **Thermal connection.** The vacuum is the zero-temperature endpoint of the thermal state of *The Partition Function in Biquaternionic Form*, whose imaginary time is the KMS direction of *The KMS Condition and the Biquaternion Framework*. Whether the Casimir energy is the $T\to0$ limit of a biquaternionic free energy, with the plate separation entering the modular parameter, is a natural question this article does not settle.

7. **Empirical content.** The Casimir force is reproduced, not modified, so this subject supplies no discriminator between the framework and standard quantum electrodynamics. As everywhere in the series, the framework-level question of empirical contact remains open.

## Summary

The **vacuum state** of the biquaternion framework is not a biquaternion. For a **single fermionic mode** it is genuinely algebraic: the vacuum idempotent is $|0\rangle_{*}\langle 0|=\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z)\in\mathbb{B}_{\Psi}$, and vacuum expectation values are given by the reduction formula $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi^{*})$. For a **field** it is the standard Fock vacuum of a module, because the algebra contains no bosonic ladder: no pair in $\mathbb{B}$ satisfies $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$, since a commutator has vanishing scalar part while $2\,\mathrm{Sc}(e_t)=2$.

The **zero-point energy** of the free Maxwell field is a central scalar — the trace part of the Hamiltonian, a multiple of $e_t$ — and is therefore unobservable as a constant, in the same sense as the harmonic oscillator's trace part. Its dependence on the plate separation is what is observable. The bare Casimir mode sum diverges quartically, with cutoff powers $\Lambda^{4}$ and $\Lambda^{2}$ and surface terms; the physical mode-density subtraction cancels the volume divergence and leaves behind only $a$-independent plate self-energies and a finite, $a$-dependent remainder.

That remainder was obtained by two independent regularisations. The **spectral zeta function** route continues $\zeta_3(s)$ from $s>\tfrac32$ through the pole of $\zeta(2s-2)$ at $s=\tfrac32$ to $s=-\tfrac12$, and gives, for one Dirichlet-type scalar degree of freedom, $-{\pi^{2}\,\frac{1}{2\pi}\,c}/({1440\,a^{3}})$. The **heat-kernel** route uses the Jacobi modular relation to write the exact difference between the bounded and free heat kernels, isolates the Casimir part as the exponentially small "winding" sum, and integrates it to the same value using $\zeta(4)=\pi^{4}/90$. The two routes use different special values and different manipulations; they agree.

The **electromagnetic** result is twice the Dirichlet-scalar result, $E_{\mathrm{EM}}/A=-{\pi^{2}\,\frac{1}{2\pi}\,c}/({720\,a^{3}})$, because the $a$-dependent mode count is the TE and TM families with one polarization each. Equivalently, the indefinite metric $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ of the covariant quantisation sums to $2$; and the framework identifies $\sigma_{\mathrm{met}}$ with the biquaternion norm of the material sector $\mathbb{B}_{\Phi}$ and the two physical polarisations with the transverse plane in its vector part. The factor of two is native; the removal of the timelike and longitudinal directions is imported.

The **force** per unit area, with the convention $F/A=-\partial/\partial a(E/A)$, is
$$
\frac{F_{\mathrm{EM}}}{A}=-\frac{\pi^{2}\,c}{480\pi \,a^{4}},
$$
**attractive**; the one-dimensional scalar check gives the same sign. The result is the standard Casimir force, reproduced rather than modified.

Two gaps are left visible. The algebra has no native bosonic ladder, so the photon vacuum and its mode algebra are imported; and it has no native description of a boundary or of a regularisation, so the plates, the boundary conditions, and the analytic continuation are all external. The framework's own contribution is the one-mode vacuum, the central-scalar interpretation of the zero-point energy, and the polarisation bookkeeping — and the suggestion, left open, that the local complex structure is the natural home for boundaries.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{C}=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$ | Centre of the algebra; home of the zero-point scalar |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Scalar-part reading of the plain form; $2\,\mathrm{Sc}(e_t)=2$ |
| $\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}$ | One-mode ladder, $\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t$ |
| $\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec e_z)$ | One-mode number operator (idempotent) |
| $\vert 0\rangle\langle 0\vert=\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z)$ | One-mode vacuum idempotent (in $\mathbb{B}_{\Psi}$) |
| $(-1)^F=i\vec e_z$ | Fermion parity (single mode) |
| $\vert 0\rangle_{*}$ | Field vacuum, degree-zero term of the Fock space |
| $a_{\mathrm{fop},r},a_{\mathrm{fop},r}^{\dagger}$, $\epsilon_{r,\imath}$ | Covariant mode operators and polarization vectors |
| $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ | Indefinite metric; biquaternion norm $\langle\tilde{Q}\rangle_{\natural}=\lvert\vec q\rvert^2-q_t^2$ of $\mathbb{B}_{\Phi}$ |
| $\vec u_\Phi$ | Propagation direction; transverse plane $P_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ |
| $a$, $A$ | Plate separation and area |
| $a,n,k_3=\pi n/a$ | Plate separation; mode index; quantized longitudinal wavevector |
| $\vec\nu_\perp$ | Continuous transverse wavevector |
| $\omega=c\sqrt{\vec\nu_\perp^2+(\pi n/a)^2}$ | Mode frequency; $\omega=c\lvert\vec\nu_\perp\rvert$ for the $n=0$ TEM mode |
| $E(a)$, $E_{\mathrm{cas}}$ | Zero-point energy of the bounded region; Casimir energy |
| $F/A=-\partial/\partial a(E/A)$ | Force per unit area; negative $=$ attractive |
| $\Lambda$ | Momentum cutoff (bare divergence) |
| $\zeta_3(s)$ | Spectral zeta function of the Dirichlet-type problem |
| $\zeta(s)$ | Riemann zeta; $\zeta(-3)=1/120$, $\zeta(-1)=-1/12$, $\zeta(4)=\pi^4/90$ |
| $G_{\mathrm{prop}}(\tau_{\mathrm{hk}})$, $G_{\mathrm{prop},\infty}(\tau_{\mathrm{hk}})$ | Heat kernel of the bounded and free problems; $\tau_{\mathrm{hk}}$ the proper time, a squared length |
| $E_{\mathrm{EM}}/A=-\frac{\pi^{2}\,c}{1440\pi \,a^{3}}$ | Electromagnetic Casimir energy per unit area (attractive) |
| $F_{\mathrm{EM}}/A=-\frac{\pi^{2}\,c}{480\pi \,a^{4}}$ | Electromagnetic Casimir force per unit area (attractive) |
| $c=1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |

## Further Reading

- H. B. G. Casimir, "On the attraction between two perfectly conducting plates," *Proc. K. Ned. Akad. Wet.* **51** (1948) 793–795, for the original prediction.
- H. B. G. Casimir and D. Polder, "The influence of retardation on the London–van der Waals forces," *Physical Review* **73** (1948) 360–372, for the retarded van der Waals force and its relation to the plate result.
- E. M. Lifshitz, "The theory of molecular attractive forces between solids," *Soviet Physics JETP* **2** (1956) 73–83, for the general dielectric formulation and the reflection-coefficient route to boundaries.
- M. Bordag, U. Mohideen, and V. M. Mostepanenko, "New developments in the Casimir effect," *Physics Reports* **353** (2001) 1–205, for the modern review, the mode-density subtraction, and the zeta and heat-kernel regularisations used here.
- K. A. Milton, *The Casimir Effect: Physical Manifestations of Zero-Point Energy* (World Scientific, 2001), for the zero-point-energy derivation and its regularisation.
- S. K. Blau, M. Visser, and A. Wipf, "Zeta functions and the Casimir energy," *Nuclear Physics B* **310** (1988) 163–180, for the spectral-zeta treatment of Casimir energies.
- J. S. Dowker and R. Critchley, "Effective Lagrangian and energy–momentum tensor in de Sitter space," *Physical Review D* **13** (1976) 3224–3232, for the proper-time and heat-kernel method used in the second route.
- L. H. Ford, "Casimir force between a dielectric and a perfectly conducting wall," *Physical Review A* **48** (1993) 2962–2968, for the material dependence that a native boundary description would have to reproduce.
- P. W. Milonni, *The Quantum Vacuum: An Introduction to Quantum Electrodynamics* (Academic Press, 1994), for the zero-point energy, normal ordering, and the vacuum-energy interpretation.
- Companion articles: [Canonical Quantization of the Biquaternion Maxwell Field](canonical-quantization-of-the-biquaternion-maxwell-field.html); [Canonical Quantization of the Biquaternion Dirac Field](canonical-quantization-of-the-biquaternion-dirac-field.html); [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](../../../articles_physics/fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html); [The Photon in Biquaternionic Form](../../../articles_physics/the-photon-in-biquaternionic-form.html); [The Harmonic Oscillator in Biquaternionic Form](../../../articles_physics/the-harmonic-oscillator-in-biquaternionic-form.html); [The Partition Function in Biquaternionic Form](../../../articles_physics/the-partition-function-in-biquaternionic-form.html); [Four-Vectors and the Interval](../../../articles_physics/four-vectors-and-the-interval.html); [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html).
