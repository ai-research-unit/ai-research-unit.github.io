# __Temperature as a Period and Thermal Time in Biquaternionic Form__

----> <a href="../articles_physics_simplified/temperature-as-a-period-and-thermal-time-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

In ordinary quantum mechanics the inverse temperature is a parameter. In the Euclidean formulation it is a period: time is imaginary and periodic with circumference $\beta$, and finite-temperature correlation functions are the periodic ones on a circle. The modular theory identifies the same circle as the flow of the modular Hamiltonian. This article states the identification on $\mathbb{B}_{\Psi}$: the thermal circle, the Matsubara frequencies, and thermal time as modular time. The field-level thermal circle and local thermal structure belong to Material Physics's thermodynamic section and are cited.

**Statement.** At inverse temperature $\beta$ the Euclidean time coordinate $\tau$ is periodic, $\tau\sim\tau+\beta$. The Matsubara frequencies are $\omega_n=2\pi n/\beta$ for bosonic operators and $\omega_n=(2n+1)\pi/\beta$ for fermionic ones; the Matsubara sum is the Fourier decomposition of a periodic function on the circle. In the modular formulation the flow $\sigma_t(\tilde X)=\tilde\rho^{it}\tilde X\tilde\rho^{-it}$ has generator $\tilde K=-\log\tilde\rho$, and the thermal time parameter is modular time; the thermal circle is the imaginary-time period of the flow.

**Status.** Standard finite-temperature quantum theory and modular theory, transcribed. The thermal time hypothesis is a statement of interpretation, not a theorem of the algebra, and is marked as such.

## The Thermal Circle and Matsubara Frequencies

**The identification.** The Euclidean action of a system at inverse temperature $\beta$ is obtained by compactifying imaginary time on a circle of circumference $\beta$. A field propagator on the circle has Fourier modes labelled by $\omega_n$, the Matsubara frequencies; the boundary condition — periodic for bosons, antiperiodic for fermions — is the choice of periodicity. The two cases are the two periodicities of the thermal circle.

**The finite-dimensional example.** For a two-level system with Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=\tfrac{\omega}{2}i\vec e_z$ and Gibbs state $\tilde\rho_\beta$, the Euclidean two-point function of an operator $\tilde A$ is

$$
G_A(\tau)=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,\tilde A(\tau)\tilde A(0)\bigr),
\qquad \tilde A(\tau)=e^{\tau \tilde H_{\Psi,\mathrm{ham}}}\tilde A e^{-\tau \tilde H_{\Psi,\mathrm{ham}}}.
$$

Its shifted form is $G_A(\tau+\beta)=2\,\mathrm{Sc}(\tilde\rho_\beta\tilde A(0)\tilde A(\tau))$: the shift exchanges the insertions, and the fixed-order function is periodic only when they commute. The Fourier decomposition of the thermal-circle correlator has the Matsubara frequencies above; the finite-dimensional check is this twisted periodicity.

## Thermal Time and Modular Time

**The modular identification.** The modular Hamiltonian $\tilde K=-\log\tilde\rho_\beta$ generates the same one-parameter automorphism group as $\beta\tilde H_{\Psi,\mathrm{ham}}$ up to an additive scalar; in the state $\tilde\rho_\beta$ the modular flow is the thermal flow. Thermal time is therefore modular time, and the temperature is the normalisation between the two generators: $\beta$ is the inverse of the period of the imaginary modular flow in thermal units.

**The thermal time hypothesis.** The hypothesis of Connes and Rovelli states that for a generally covariant system the physical time is the modular flow of the state, not an external parameter. The algebra supplies the modular flow; whether it is physical time is a hypothesis, not a theorem of $\mathbb{B}$. The article states the hypothesis and does not adopt it as a premise.

**Nonequilibrium.** For a state that is not Gibbs, $\tilde\rho$ still has a modular Hamiltonian and a modular flow, but no temperature. The modular flow of a general state is the natural generalisation of the thermal flow; the KMS condition fails and the flow is not the flow of a Hamiltonian with a state-independent $\beta$.


## Euclidean Time and the Thermal Circle

The passage from the thermal state to a circle is the statement that the exponential $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$ may be read as an evolution operator in imaginary time. Write $\tau$ for a real parameter multiplying the Hamiltonian, and define the Euclidean evolution
$$
\tilde A(\tau)=e^{\tau\tilde H_{\Psi,\mathrm{ham}}}\tilde A e^{-\tau\tilde H_{\Psi,\mathrm{ham}}}.
$$
For a Gibbs state the two-point function is
$$
G_{\tilde A,\tilde B}(\tau)=2\,\mathrm{Sc}\!\left(\tilde\rho_\beta\,\tilde A(\tau)\tilde B\right)
=\frac{1}{Z}2\,\mathrm{Sc}\!\left(e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}e^{\tau\tilde H_{\Psi,\mathrm{ham}}}\tilde A e^{-\tau\tilde H_{\Psi,\mathrm{ham}}}\tilde B\right).
$$
Because the algebra is finite-dimensional, this is a finite sum of exponentials $e^{(\epsilon_i-\epsilon_j)\tau}$ and is entire in $\tau$. The Euclidean time is not a new coordinate of the biquaternion algebra: it is the argument of the analytic continuation of the thermal evolution. Its periodicity is a property of the correlator, not of a physical extra dimension.

**The twisted period.** Moving $\tau$ to $\tau+\beta$ gives
$$
G_{\tilde A,\tilde B}(\tau+\beta)
=\frac1Z2\,\mathrm{Sc}\!\left(e^{\tau\tilde H_{\Psi,\mathrm{ham}}}\tilde A e^{-\tau\tilde H_{\Psi,\mathrm{ham}}}e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}\tilde B\right)
=2\,\mathrm{Sc}\!\left(\tilde\rho_\beta\,\tilde B\tilde A(\tau)\right),
$$
using the cyclicity of $2\,\mathrm{Sc}$ and the commutation of $e^{\tau\tilde H_{\Psi,\mathrm{ham}}}$ with $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$. The shift does not return the same fixed-order function unless $\tilde A(\tau)$ and $\tilde B$ commute; it exchanges their order. This is the precise finite-dimensional form of the thermal-circle boundary condition. For bosonic observables, whose two-point functions are symmetric under the exchange up to the KMS relation, the correlator on the circle is periodic. For fermionic observables the spin-statistics convention gives an antiperiodic extension; the algebraic input is the same twisted KMS relation, with the sign supplied by the graded commutation in the fermionic sector. The finite-dimensional qubit examples in this series are bosonic unless a fermionic carrier is explicitly introduced.

**Why the circle appears.** A function of $\tau$ that is periodic with period $\beta$ has a Fourier series in $\omega_n=2\pi n/\beta$; an antiperiodic function has half-integer frequencies. The KMS relation is the statement that the Euclidean correlation function of a thermal state lives on this circle with the appropriate twist. The thermal circle is therefore a spectral bookkeeping device: it packages the Boltzmann factors of a finite-dimensional state into the Fourier decomposition of an analytic function. The field-level thermal circle, in which a field propagator is genuinely a function on $S^1_\beta$, is the infinite-mode version of the same statement and belongs to the thermodynamic section.

**The finite-dimensional caveat.** For a single operator insertion the fixed-order correlator $G_{\tilde A,\tilde A}(\tau)$ is not periodic: it is a sum of exponentials, and its shift by $\beta$ reverses the order of the insertions. The phrase "periodic with period $\beta$" applies to the correlation function on the circle after the operator ordering is included, or to the symmetrised bosonic combination when the operators commute. The article keeps this distinction explicit because the expression $e^{\tau\omega}$ for a corner correlator below is plainly not periodic by itself; its KMS continuation is the opposite-order correlator with the Boltzmann ratio.

## Matsubara Frequencies and the Finite-Dimensional Spectral Expansion

A periodic function on a circle of circumference $\beta$ has Fourier modes
$$
\omega_n^{(\mathrm B)}=\frac{2\pi n}{\beta},\qquad n\in\mathbb Z,
$$
and an antiperiodic function has
$$
\omega_n^{(\mathrm F)}=\frac{(2n+1)\pi}{\beta},\qquad n\in\mathbb Z.
$$
These are the Matsubara frequencies. Their spacing is $2\pi/\beta=2\pi T$, and the lowest bosonic frequency vanishes while the lowest fermionic frequency is $\pi/\beta=\pi T$. In units with $\hbar=1$ and $k_B=1$, the period $\beta$ is inverse temperature and the Matsubara spacing is $2\pi$ times temperature; restoring the units gives $\omega_n=2\pi n k_BT/\hbar$ and $\beta=\hbar/(k_BT)$.

**Finite-dimensional spectral formula.** Let $\tilde H_{\Psi,\mathrm{ham}}=\sum_a E_a\widetilde\Pi_{\mathrm{id},a}$ and let $\tilde A_{ab}=\widetilde\Pi_{\mathrm{id},a}\tilde A\widetilde\Pi_{\mathrm{id},b}$ be the energy-sector blocks. Then
$$
G_{\tilde A,\tilde B}(\tau)
=\frac{1}{Z}\sum_{a,b}e^{-\beta E_a}e^{\tau(E_a-E_b)}
\,2\,\mathrm{Sc}\!\left(\tilde A_{ab}\tilde B_{ba}\right).
$$
The only $\tau$-dependence is through $e^{\tau(E_a-E_b)}$. For the KMS boundary at $\tau=t+i\beta$, the factor $e^{(E_a-E_b)i\beta}$ combines with the Boltzmann weight to reverse the ordering; for commuting operators, this produces the ordinary periodic thermal propagator. In the infinite-mode field case the sum over energy differences becomes an integral and the Matsubara sum is the Fourier transform of the circle correlator; the finite-dimensional formula is the truncation to a finite set of modes. The thermal circle is thus not an approximation imposed on the finite-dimensional system; it is the natural Fourier language of its KMS correlators.

**The two-level check.** For $\tilde H_{\Psi,\mathrm{ham}}=\omega\widetilde\Pi_{\mathrm{id},--}$ and a corner unit $L\in\widetilde\Pi_{\mathrm{id},++}\mathbb B\widetilde\Pi_{\mathrm{id},--}$,
$$
G_{L^*,L}(\tau)
=2\,\mathrm{Sc}\!\left(\tilde\rho_\beta e^{\tau\tilde H_{\Psi,\mathrm{ham}}}L^*e^{-\tau\tilde H_{\Psi,\mathrm{ham}}}L\right).
$$
Since $e^{\tau\tilde H}L^*e^{-\tau\tilde H}=e^{\tau\omega}L^*$ and $L^*L=\widetilde\Pi_{\mathrm{id},--}$,
$$
G_{L^*,L}(\tau)=e^{\tau\omega}p_1=\frac{e^{\tau\omega}}{1+e^{\beta\omega}}.
$$
At $\tau=0$ this is $p_1$; at $\tau=\beta$ it is $e^{\beta\omega}p_1=p_0$. The Fourier decomposition of the twisted function on the circle has a single energy-difference mode $\omega$ together with the thermal weights; the Matsubara grid $2\pi n/\beta$ is the grid on which the periodic extension is expanded, not a set of new physical excitations of the two-level system. The exact statement is the equality between the KMS-shifted correlator and the opposite-order trace, which the formula satisfies.

## Thermal Time and Modular Time

Let $\tilde\rho$ be faithful and let $\tilde K=-\log\tilde\rho$. The modular flow is
$$
\sigma_s^{\tilde\rho}(\tilde A)=e^{is\tilde K}\tilde A e^{-is\tilde K},
\qquad s\in\mathbb R,
$$
and it satisfies the KMS condition at parameter $1$ for the state $\tilde\rho$. For the Gibbs state at inverse temperature $\beta$,
$$
\tilde K=\beta\tilde H_{\Psi,\mathrm{ham}}+\log Z\,e_t,
$$
where the second term is central. Hence
$$
e^{is\tilde K}=e^{is\beta\tilde H_{\Psi,\mathrm{ham}}}e^{is\log Z\,e_t}
=e^{is\beta\tilde H_{\Psi,\mathrm{ham}}}\quad\text{in conjugation},
$$
and the modular flow is the Hamiltonian flow with rescaled parameter:
$$
\sigma_s^{\tilde\rho_\beta}(\tilde A)=\tilde A(\beta s)\equiv e^{i\beta s\tilde H_{\Psi,\mathrm{ham}}}\tilde A e^{-i\beta s\tilde H_{\Psi,\mathrm{ham}}}.
$$
The rescaled parameter is the thermal time $t=\beta s$; the Hamiltonian flow $\alpha_t(\tilde A)=e^{it\tilde H_{\Psi,\mathrm{ham}}}\tilde A e^{-it\tilde H_{\Psi,\mathrm{ham}}}$ is the modular flow of the Gibbs state expressed in thermal units. The KMS strip has width $1$ in $s$ and width $\beta$ in $t$; the rescaling is exact.

**Why the rescaling matters.** The modular parameter $s$ is dimensionless in the algebraic formulation: it is the parameter of a one-parameter automorphism group normalized by the state, with KMS period $1$. The thermal time $t$ is the parameter of the Hamiltonian flow and has the dimension of inverse energy (or time, depending on the convention). The inverse temperature $\beta$ is the conversion factor. Saying that temperature is a period is therefore saying that the same one-parameter group has two normalisations: the modular normalisation, in which the period is $1$, and the thermal normalisation, in which the period is $\beta$. The statement is not that there are two independent flows; for a Gibbs state there is one flow and two units.

**The maximally mixed and zero-temperature limits.** For $\tilde\rho=e_t/2$, $K=(\log2)e_t$ is central and $\sigma_s^{e_t/2}$ is the identity automorphism for every $s$; the modular time is defined but the flow carries no information about an energy spectrum. This is the $\beta\to0$ limit of a thermal state, with the Hamiltonian contribution disappearing from the modular generator. At $\beta\to\infty$ the Gibbs state approaches the ground projector; the modular Hamiltonian develops a divergent term proportional to the ground energy, and the state ceases to be faithful. The modular flow of the limiting pure state is not defined by the same finite-dimensional formula. The finite-$\beta$ family is the correct arena for the thermal-time identification.

**The thermal-time hypothesis.** The hypothesis of Connes and Rovelli proposes that, in a generally covariant system with no preferred external time, the physical time evolution is the modular flow of the state of the algebra of observables. The finite-dimensional algebra supplies a modular flow for every faithful state, but it does not by itself identify that flow with a time measured by a clock or with a geometric coordinate. That identification is a hypothesis about the state and the algebra of the gravitational/system-plus-clock model; it is stated in the field-level thermodynamic section and is not assumed here. The finite-dimensional article proves the algebraic identity $\sigma_s^{\tilde\rho_\beta}=\alpha_{\beta s}$ and leaves the interpretive hypothesis clearly labelled.

## Worked Values and Limiting Checks

Take the shifted qubit Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=\omega\widetilde\Pi_{\mathrm{id},--}$ and $\beta\omega=\log3$. Then $x=e^{-\beta\omega}=1/3$, $Z=4/3$, $p_0=3/4$, $p_1=1/4$. The fundamental Matsubara spacing is
$$
\omega_1^{(\mathrm B)}=\frac{2\pi}{\beta}=\frac{2\pi\omega}{\log3}\approx5.719\,\omega,
$$
and the first fermionic frequency is $\pi/\beta\approx2.860\,\omega$. The thermal correlator at $\tau=0$ is $G_{L^*,L}(0)=p_1=1/4$; at $\tau=\beta$ it is $p_0=3/4$; the ratio is $3=e^{\beta\omega}$. The value of the fixed-order exponential at $\tau=\beta$ is $e^{\beta\omega}p_1=3/4$, and the KMS relation identifies it with the opposite-order trace. The "period" $\beta$ is visible here as the shift that converts the lower weight into the upper weight, not as a return of the fixed-order exponential to $1/4$.

At small $\beta\omega$ the same formulas give $p_0-p_1\approx\beta\omega/2$ and $G(\beta)-G(0)\approx \beta\omega p_1 p_0$, so the thermal-circle boundary condition becomes a small difference between the two orderings; at large $\beta\omega$ the ratio $e^{\beta\omega}$ is exponentially large and the two orderings are sharply separated. This is the analytic reason the thermal circle is a useful bookkeeping in the high-temperature expansion and why the low-temperature limit is singular: the circle of circumference $\beta$ becomes large, and the twisted boundary condition suppresses the opposite order by $e^{-\beta\omega}$.

**Matsubara vs. real-time frequencies.** The Matsubara frequencies are the Fourier labels of the Euclidean correlator; they are not the Bohr frequencies of the physical Hamiltonian. For the two-level system the physical frequency is $\omega=E_1-E_0$, while the Matsubara grid is $2\pi n/\beta$. The physical pole of the analytic correlator is at the energy difference; the thermal circle expands the Euclidean function in a different basis. The finite-dimensional formula above makes the distinction explicit: the exponential $e^{\tau\omega}$ carries the physical gap, while the Fourier sum over Matsubara frequencies reconstructs the periodic/twisted extension. In a field theory the two bases are related by the conversion of the discrete Euclidean sum into the real-time spectral representation; that conversion belongs to the field-level thermal section.

## Limits and What Is Not Claimed

The article treats the finite-dimensional algebra and a fixed Gibbs state. It does not derive the temperature of a physical bath from first principles, does not construct a metric or a clock, and does not claim that the thermal circle is a physical circle in spacetime. The Euclidean circle is an analytic representation of the KMS periodicity; the period is set by the state's inverse temperature, and the Matsubara frequencies are the Fourier labels of the corresponding thermal correlators.

The finite-dimensional algebra has no phase transition and no thermodynamic limit; the Matsubara sums in this article are finite sums of modes when the correlator is expressed in the energy basis, and the infinite Matsubara grid is the Fourier grid of a circle, not an infinite-dimensional Hilbert space. The field-level article owns the propagator on the thermal circle, the local thermal state of a fluid, the Matsubara formalism in the biquaternion field and the geometric thermal-time hypothesis. The finite-dimensional statement is the shadow of the field result on a qubit or register, and the two should be compared through the common KMS relation.

The thermal-time hypothesis is an interpretation. The algebra proves that every faithful state defines a modular flow and that a Gibbs state's modular flow is the Hamiltonian flow in rescaled units. It does not prove that modular flow is physical time, nor does it select a preferred state. Those questions belong to the field-level thermal articles and the gravitational articles; the present article records the hypothesis, keeps its status separate, and does not use it as a premise of any algebraic identity.


## The Partition Function on the Thermal Circle

The trace that defines the partition function can be read as a sum over a circle. Write $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$ as the $N$-th power of a short Euclidean evolution,
$$
e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}=\bigl(e^{-(\beta/N)\tilde H_{\Psi,\mathrm{ham}}}\bigr)^N.
$$
Insert a resolution of the identity in an idempotent basis between the factors:
$$
Z=2\,\mathrm{Sc}\!\left(\bigl(e^{-\beta\tilde H_{\Psi,\mathrm{ham}}/N}\bigr)^N\right)
=\sum_{i_1,\ldots,i_N}
2\,\mathrm{Sc}\!\left(
\widetilde\Pi_{i_1}\cdots e^{-\beta\tilde H_{\Psi,\mathrm{ham}}/N}\cdots
\widetilde\Pi_{i_N}\cdots e^{-\beta\tilde H_{\Psi,\mathrm{ham}}/N}\cdots
\right).
$$
The trace is cyclic, so the last factor closes back onto the first: the indices form a closed chain $i_1\to i_2\to\cdots\to i_N\to i_1$. In the limit $N\to\infty$ the chain becomes a continuous circle of circumference $\beta$, and each interval corresponds to an Euclidean propagation by $\beta/N$. For a finite-dimensional system this is a rewriting of the matrix trace, not an additional physical assumption; in the field limit the same expression becomes the Euclidean path integral with periodic boundary conditions on the bosonic fields. The thermal circle is therefore the geometric image of the cyclic trace.

**Why the circle has circumference $\beta$.** The Euclidean propagation is the exponential of $-\Delta\tau\,\tilde H_{\Psi,\mathrm{ham}}$. To reach $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$ the total Euclidean time elapsed must be $\beta$. The trace closes the path, so the total length is identified with a period. The inverse temperature is not a parameter inserted into a circle by hand; it is the length of the Euclidean evolution that returns to the starting idempotent. This is the precise sense in which temperature is a period. The Hamiltonian spectrum sets the Boltzmann weights; the trace sets the periodic identification; the length of the period is $\beta$.

**The high-temperature limit.** As $\beta\to0$ the circle shrinks. In the finite-dimensional trace the limit is simply $Z\to 2\,\mathrm{Sc}(e_t)=2$ for a single qubit (or the dimension of the carrier), and the thermal state becomes maximally mixed. The Matsubara frequencies $2\pi n/\beta$ become arbitrarily large and the thermal correlators approach delta functions in Euclidean time, the circle degenerating to a point. The high-temperature expansion of the partition function is the expansion of the trace around the identity, with the first correction proportional to $\beta^2$ times the variance of the Hamiltonian.

**The low-temperature limit.** As $\beta\to\infty$ the circle becomes long. The trace is dominated by the lowest-energy idempotents, and the thermal state approaches the ground sector. In a finite-dimensional system the ground sector may be degenerate; the limit then is the normalized projector onto the ground eigenspace rather than a pure state. The modular Hamiltonian and the KMS flow remain finite for every finite $\beta$, but the limiting state is not faithful if the ground sector is proper, so the finite-dimensional modular formula has a boundary at zero temperature. In a field theory the long circle can cross a phase transition or develop a condensate; neither phenomenon is visible in the finite-dimensional trace, which is analytic in $\beta$ for all $\beta>0$.

## Fourier Coefficients and Boundary Conditions

For a function $G(\tau)$ on the circle of circumference $\beta$, the periodic Fourier coefficients are
$$
G_n=\frac1\beta\int_0^\beta d\tau\,e^{i\omega_n^{(\mathrm B)}\tau}G(\tau),
\qquad
G(\tau)=\frac1\beta\sum_{n\in\mathbb Z}e^{-i\omega_n^{(\mathrm B)}\tau}G_n,
$$
and for an antiperiodic function the frequencies are $\omega_n^{(\mathrm F)}=(2n+1)\pi/\beta$. The bosonic and fermionic grids differ by a shift of half a spacing: the bosonic grid contains zero, the fermionic grid does not. This is the Fourier counterpart of the spin-statistics boundary condition. In the finite-dimensional thermal algebra the bosonic correlator of commuting observables is periodic and is expanded on the bosonic grid; the fermionic correlator, when a fermionic carrier is present, is antiperiodic and is expanded on the half-integer grid.

**Spectral decomposition of the coefficients.** For the thermal two-point function
$$
G_{\tilde A,\tilde B}(\tau)=\frac1Z\sum_{a,b}e^{-\beta E_a}e^{\tau(E_a-E_b)}
\,2\,\mathrm{Sc}\!\left(\tilde A_{ab}\tilde B_{ba}\right),
$$
the Fourier integral over one period picks out the energy differences modulo $2\pi/\beta$. In the infinite-temperature limit the Boltzmann weights become uniform and the coefficients reduce to the Fourier transform of the matrix elements; in the zero-temperature limit the weight selects the ground sector and the correlator approaches a sum of oscillatory terms at the Bohr frequencies of the accessible transitions. The Matsubara grid is therefore not the spectrum of the Hamiltonian; it is the Fourier lattice of the circle on which the thermal correlator lives. A numerical check is the two-level corner correlator $G_{L^*,L}(\tau)=e^{\tau\omega}p_1$: its twisted extension is not a periodic exponential, but the periodic function obtained by including the opposite-order operator has Fourier coefficients on the bosonic grid whose analytic structure encodes the Boltzmann ratio $p_0/p_1=e^{\beta\omega}$.

**The KMS relation as a Fourier relation.** The KMS boundary $G_{\tilde A,\tilde B}(t+i\beta)=G_{\tilde B,\tilde A}(t)$ can be read as the analytic continuation that converts a function with frequencies $\omega_n$ into one with the same frequencies but reversed operator order. In the Fourier representation, the shift by $i\beta$ multiplies a term $e^{-i\omega_nt}$ by $e^{\beta\omega_n}$; the KMS relation says that this factor is exactly the ratio of the corresponding spectral weights. This is the analytic reason the thermal circle and the KMS condition are equivalent descriptions of equilibrium: the periodicity in imaginary time is the statement that the Fourier modes are populated according to the Boltzmann factor, and the boundary exchange of operators is the statement that the weights are correlated with the order of the insertions.

**A sum rule.** Evaluating the spectral formula at $\tau=0$ gives
$$
\sum_{a,b}p_a\,2\,\mathrm{Sc}\!\left(\tilde A_{ab}\tilde B_{ba}\right)
=2\,\mathrm{Sc}\!\left(\tilde\rho_\beta\tilde A\tilde B\right),
$$
and at $\tau=\beta$ gives the opposite-order trace. The difference of the two orderings is the commutator expectation,
$$
G_{\tilde A,\tilde B}(\beta)-G_{\tilde A,\tilde B}(0)
=2\,\mathrm{Sc}\!\left(\tilde\rho_\beta(\tilde B\tilde A-\tilde A\tilde B)\right)
=2\,\mathrm{Sc}\!\left(\tilde\rho_\beta[\tilde B,\tilde A]\right),
$$
which is the finite-dimensional form of the fluctuation-dissipation relation in the Euclidean language. For Hermitian $\tilde A,\tilde B$ the commutator expectation is purely imaginary in the matrix representation, while the correlator values are real for Hermitian operators; the relation should be read after multiplying by the central $i$ or after using the antisymmetric imaginary part. The exact statement is the analytic continuation of the KMS relation, and the finite-dimensional algebra makes the sum rule an identity of finite sums.

## Thermal Time, Clock Time and the Relativity Category

The thermal time $t=\beta s$ is the parameter of the Hamiltonian flow of a Gibbs state. It is not automatically the proper time of a clock or the coordinate time of a frame. In the biquaternion relativity articles, time is a component of the four-vector and a parameter of Lorentz transformations; a clock carries a worldline and measures the interval along it. The thermal-time hypothesis proposes a relation between the modular flow of an algebra of observables and physical time in a generally covariant setting, but the relation is an interpretive hypothesis, not an identity supplied by the finite-dimensional Gibbs formula. The present article therefore distinguishes three notions.

- **The Euclidean period $\beta$.** A property of the KMS correlator: the imaginary-time shift that exchanges the order of two operators. It is measured in inverse energy (or time, with $\hbar=1$), and it is the circumference of the thermal circle.
- **The modular parameter $s$.** The dimensionless parameter of the modular automorphism group $\sigma_s^{\tilde\rho}$ of a faithful state. It is normalized so that the KMS condition holds at parameter $1$.
- **The thermal time $t=\beta s$.** The parameter of the Hamiltonian flow of a Gibbs state, with the dimensions of time. It coincides with the modular flow only after the state is Gibbs and the Hamiltonian is fixed.

In a relativistic setting the local thermal state of a fluid has a temperature measured by a local observer, and the Tolman relation relates the temperature at different positions to the redshift factor. Those are field-level and geometric statements; the finite-dimensional thermal circle is the algebraic shadow of the local KMS condition. The biquaternion relativity category carries the Lorentz and spatial structure in which such a local state is defined; the present category supplies the finite-dimensional statistical mechanics and the modular identification. The two should be read together through the KMS condition, not by treating the Euclidean circle as a literal spatial circle or the modular parameter as a proper time.

**The Unruh-type comparison.** In the field-level articles an accelerated observer sees a thermal state with temperature proportional to acceleration, and the thermal circle is related to the Euclidean continuation of the near-horizon geometry. The finite-dimensional analogue is the statement that a restriction of a state to a subsystem can have a modular flow that looks thermal even when the global state is pure; the reduced state's modular Hamiltonian is the entanglement Hamiltonian, not the original Hamiltonian. This phenomenon is visible in the biquaternion algebra for a bipartite pure state: the reduced state is mixed and has a nontrivial modular flow, while the global state is pure and its modular flow is trivial in the full algebra. The finite-dimensional article does not derive the Unruh temperature or the geometry; it supplies the algebraic mechanism (restriction, reduced state, modular flow) that the field-level discussion uses.

## What the Thermal Circle Is Not

The thermal circle is an analytic device. It is not a compact spatial dimension, not a physical loop in spacetime, and not a claim that time is periodic in the Lorentzian regime. The periodic identification is in Euclidean time, which is the imaginary-time continuation of the thermal evolution. In the Lorentzian theory the thermal state is a mixed state on a noncompact time axis; the Euclidean circle is the tool that computes its trace and its correlators. Confusing the two would amount to claiming that a thermal system repeats in real time, which is not what the KMS condition says. The KMS condition is a statement about the analytic continuation of correlation functions, and the finite-dimensional formula makes that statement exact.

The thermal-time hypothesis is likewise not a theorem of the finite-dimensional algebra. The algebra proves that every faithful state has a modular flow and that the Gibbs state's modular flow is the Hamiltonian flow in rescaled units. It does not prove that the modular flow is the physical time measured by a clock in a generally covariant theory. The hypothesis is stated in the field-level thermal and relativity discussions where the geometric and clock structure is available; this article records it as an interpretation and keeps the algebraic identities separate. The distinction is the same one that separates the thermal circle (a property of a KMS correlator) from a physical compactification (a property of a spacetime model).



## Units and the Restoration of $\hbar$ and $k_B$

The formulas above use $\hbar=1$ and $k_B=1$, so inverse temperature $\beta$ has the dimension of inverse energy and the Euclidean parameter $\tau$ has the same dimension. Restoring the constants makes the identification of the circle precise. The Gibbs operator is
$$
\tilde\rho_\beta=\frac{e^{-\tilde H_{\Psi,\mathrm{ham}}/(k_BT)}}{Z},
\qquad
\beta=\frac{1}{k_BT},
$$
and the Euclidean evolution that produces it is
$$
\tilde A(\tau_E)=e^{-\tilde H_{\Psi,\mathrm{ham}}\tau_E/\hbar}\tilde A e^{\tilde H_{\Psi,\mathrm{ham}}\tau_E/\hbar}.
$$
The thermal circle has circumference
$$
\tau_E=\frac{\hbar}{k_BT}=\hbar\beta.
$$
The exponent $-\tilde H_{\Psi,\mathrm{ham}}\tau_E/\hbar$ is dimensionless; at $\tau_E=\hbar\beta$ it is $-\beta\tilde H_{\Psi,\mathrm{ham}}$, which is the Boltzmann weight. In the imaginary-time parameter $\tau=\tau_E/\hbar$ used in the body of the article, the circumference is $\beta$; in physical time units it is $\hbar\beta$. Both statements say that the inverse temperature sets the period, with the conversion $\hbar$ between energy and time.

**Matsubara frequencies with units.** For a function periodic on the circle of circumference $\hbar\beta$, the Fourier frequencies are
$$
\omega_n^{(\mathrm B)}=\frac{2\pi n}{\hbar\beta}
=\frac{2\pi n k_BT}{\hbar},
\qquad
\omega_n^{(\mathrm F)}=\frac{(2n+1)\pi k_BT}{\hbar}.
$$
The spacing $2\pi k_BT/\hbar$ is the angular frequency associated with the thermal energy $k_BT$. In units with $\hbar=1$ this is $2\pi T$; in units with $\hbar$ and $k_B$ restored it is the frequency at which a quantum of energy $2\pi k_BT$ would oscillate. The Matsubara frequency is not the physical Bohr frequency $\omega=(E_m-E_n)/\hbar$ of the two-level system; the two coincide only at a special value of $\beta$, and their ratio is a dimensionless function of $\beta\hbar\omega$.

**The modular parameter with units.** The modular Hamiltonian $\tilde K=-\log\tilde\rho$ is dimensionless, so the modular parameter $s$ in $\sigma_s^{\tilde\rho}$ is dimensionless. The Hamiltonian flow parameter $t$ has dimensions of time, with $\alpha_t(\tilde A)=e^{i\tilde H_{\Psi,\mathrm{ham}}t/\hbar}\tilde A e^{-i\tilde H_{\Psi,\mathrm{ham}}t/\hbar}$. Comparing $\tilde K=\beta\tilde H_{\Psi,\mathrm{ham}}+\log Ze_t$ with the exponent gives
$$
s\tilde K=\frac{t}{\hbar}\tilde H_{\Psi,\mathrm{ham}}+\text{central},
\qquad
t=\hbar\beta s.
$$
Thus the thermal time is $t=\hbar\beta s=\hbar s/(k_BT)$; the modular parameter is the thermal time measured in units of $\hbar\beta$. The statement “temperature is a period” is the statement $\tau_E=\hbar\beta$; the statement “modular flow is thermal flow” is the rescaling $t=\hbar\beta s$. The two are related by the same $\hbar$ and $k_B$ conversion.

**A numerical conversion.** At $T=300\,\mathrm K$, $k_BT\approx 2.585\times10^{-2}\,\mathrm{eV}$, so $\beta\approx 38.68\,\mathrm{eV}^{-1}$ and the thermal period is $\hbar\beta\approx 2.55\times10^{-14}\,\mathrm s$. The Matsubara spacing in energy is $2\pi k_BT\approx0.1624\,\mathrm{eV}$. These numbers are not used in the finite-dimensional algebra, but they show the scale of the period in a physical qubit-like system and help compare with the field-level thermal articles, which work in energy units and set $\hbar=1$ by convention.

## Thermal Time and the Other Articles in the Category

Three nearby articles sharpen the present discussion. The article on the thermal circle states that the inverse temperature is an inverse time; it is the field-level/statistical version of the identification $\tau_E=\hbar\beta$. The article on thermal time and modular flow in the biquaternion framework develops the Connes–Rovelli hypothesis and its relation to the material and informational sectors; the present article supplies the finite-dimensional algebraic identity that the hypothesis presupposes. The article on the local thermal structure interprets temperature as the scale of imaginary time; the present article supplies the finite-dimensional version of the Matsubara decomposition and the two-level checks.

**Where the finite-dimensional article is primary.** The normalisation $2\,\mathrm{Sc}(e_t)=2$, the trace formula for $Z$, the finite sum in the Matsubara decomposition and the exact two-level numbers are primary here. The general thermal-circle path integral, the local KMS state of a fluid, the geometric modular Hamiltonian of a wedge and the Unruh temperature are owned by the field-level and relativity articles. The reader should use the present article for the algebraic conventions and the exact finite-dimensional identities, and the field-level articles for the geometric and analytic statements in infinite volume.

**Where the articles meet.** They meet at the KMS relation:
$$
\omega_\beta\bigl(A\,\sigma_{t+i\beta}(B)\bigr)
=\omega_\beta\bigl(\sigma_t(B)A\bigr),
$$
with the flow normalised by the Hamiltonian in the finite-dimensional case and by the modular operator in the general case. The thermal circle is the Euclidean continuation of this relation; the thermal time is the real parameter of the modular flow; the Gibbs state is the density operator at the normalisation that makes the circle circumference $\beta$. A change of convention in any of the three must be reflected in the others, which is why the cross-article checks at $t=\log3$ are useful: they test the same numbers in the partition function, the KMS ratio, the two-point function and the modular rescaling.

**What remains open in the literature.** The identification of modular flow with physical time in a generally covariant quantum theory is not a theorem of the finite-dimensional algebra or of the KMS formalism; it is a hypothesis that requires a preferred state and a preferred algebra, and its justification in quantum gravity is an open problem. The present article does not claim to settle it. It records the exact algebraic statement, separates the hypothesis from the theorem, and gives the finite-dimensional checks that any proposed identification must satisfy in the mode-truncated limit.



## The Equivalent Statements of the Thermal Period

The article has used the phrase “temperature is a period” in three related senses. It is worth stating them together so that the equivalence and the differences are explicit.

1. **The Euclidean period.** The Gibbs operator $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$ is the Euclidean evolution over a parameter length $\beta$ (or $\hbar\beta$ in physical time units). The trace closes the Euclidean path, so the thermal partition function is a circle partition function of circumference $\beta$. This is the statement about the trace and the KMS boundary condition.
2. **The KMS boundary.** For all observables in the finite-dimensional algebra, the two-point function satisfies $G_{A,B}(t+i\beta)=G_{B,A}(t)$. The imaginary-time shift by $\beta$ exchanges the operator order; the thermal circle is the geometric image of this exchange.
3. **The Matsubara lattice.** A function on a circle of circumference $\beta$ has Fourier modes $2\pi n/\beta$ (bosonic) or $(2n+1)\pi/\beta$ (fermionic). The spacing is $2\pi T$ in units with $\hbar=k_B=1$. The Matsubara frequencies are the Fourier labels of the thermal correlator, not the Bohr frequencies of the Hamiltonian.

**The modular normalisation.** The modular flow $\sigma_s^{\tilde\rho}$ of a faithful state has KMS parameter $1$; for the Gibbs state the modular Hamiltonian is $\tilde K=\beta\tilde H_{\Psi,\mathrm{ham}}+\log Ze_t$, and the Hamiltonian flow in thermal units is $\sigma_s^{\tilde\rho}=\alpha_{\beta s}$. Restoring $\hbar$, the thermal time is $t=\hbar\beta s$. The modular parameter is dimensionless; the thermal time has dimensions of time; their ratio is the period.

**The two-level numerical anchor.** At $\beta\omega=\log3$, the Gibbs weights are $3/4$ and $1/4$, the KMS ratio is $3$, the Matsubara spacing is $2\pi\omega/\log3\approx5.719\omega$, and the modular frequency is $\log3$ per unit $s$. These four numbers test the Euclidean period, the KMS boundary, the Matsubara grid and the modular rescaling in the same two-level model. The exact entries are collected in the earlier table; the reader can use them to check any convention change in the field-level articles.

**What the equivalence does not say.** It does not say that the physical Lorentzian time is periodic, that the thermal circle is a spatial dimension, or that the Matsubara frequencies are physical particles. It says that the Gibbs trace, the KMS analytic continuation and the Fourier decomposition of the thermal correlator are three descriptions of the same finite-temperature state. The modular-time hypothesis is a further interpretive step, stated separately; it is not one of the three equivalent statements.


## The Boundary with the Thermodynamic Section

Material Physics's thermodynamic section owns the field-level thermal circle, the local thermal state of a fluid, the Matsubara formalism in the biquaternion field and the thermal-time hypothesis in the presence of a metric. This article owns the finite-dimensional statement on $\mathbb{B}_{\Psi}$: the circle, the frequencies, the finite-dimensional two-point check and the identification of thermal with modular time.

## Status Ledger

| Statement | Status |
|---|---|
| Euclidean periodicity with circumference $\beta$ | standard finite-temperature theory |
| Matsubara frequencies; boson/fermion boundary conditions | standard |
| Modular flow equals thermal flow up to normalisation | standard finite-dimensional modular theory |
| Thermal time hypothesis | interpretation; not an algebraic theorem |
| Two-level periodicity check | standard; numerical check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\beta$ | inverse temperature, circumference of the thermal circle |
| $\tau$ | Euclidean time coordinate |
| $\omega_n$ | Matsubara frequencies |
| $\tilde H_{\Psi,\mathrm{ham}}$ | finite-dimensional Hamiltonian |
| $\tilde K=-\log\tilde\rho$ | modular Hamiltonian, thermal-time generator |

## Further Reading

- [Biquaternion Thermality: Gibbs States, KMS and Thermal Time](../articles_maths/biquaternion-gibbs-states-and-the-modular-hamiltonian.html), the proof primary.
- [Temperature as a Period and Thermal Time](../articles_maths/temperature-as-a-period-and-thermal-time.html), the Part V primary.
- [Thermality: KMS States and the Modular Flow in Biquaternionic Form](thermality-kms-states-and-the-modular-flow-in-biquaternionic-form.html), the KMS condition.
- [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html), the Gibbs state.
