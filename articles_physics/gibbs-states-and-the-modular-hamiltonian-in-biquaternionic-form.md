# __Gibbs States and the Modular Hamiltonian in Biquaternionic Form__

----> <a href="../articles_physics_simplified/gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The thermal state of a finite-dimensional quantum system is the Gibbs state $\tilde\rho_\beta = e^{-\beta \tilde H_{\Psi,\mathrm{ham}}}/Z$. At fixed $\beta$ it is the state of maximal entropy at fixed mean energy, equivalently the minimiser of the free-energy functional. Its negative logarithm is the modular Hamiltonian $K=-\log\tilde\rho_\beta$, which generates the modular flow. This article states the finite-dimensional objects in the biquaternion algebra; the field-level thermal state and partition function belong to the Generic Model's thermodynamic section and are cited, not repeated.

**Statement.** For a Hermitian $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ and $\beta>0$,

$$
\tilde\rho_\beta = \frac{e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}}{Z},\qquad
Z=2\,\mathrm{Sc}\!\left(e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}\right),\qquad
F=-\beta^{-1}\log Z,
$$

with $\tilde\rho_\beta$ positive of weight one. The free-energy functional $F_{\mathrm{func}}(\tilde\rho)=2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi,\mathrm{ham}})-\beta^{-1}S(\tilde\rho)$ is minimised by $\tilde\rho_\beta$ and only by it. The modular Hamiltonian is $\tilde K=-\log\tilde\rho_\beta=\beta\tilde H_{\Psi,\mathrm{ham}}+\log Z\,e_t$ and its flow is $\sigma_t(\tilde X)=\tilde\rho_\beta^{it}\tilde X\tilde\rho_\beta^{-it}$.

**Status.** Standard finite-dimensional statistical mechanics and quantum information. The framework reading is the identification of the trace with twice the scalar part and of the Hamiltonian with a Hermitian element of $\mathbb{B}_{\Psi}$.

## The Gibbs State

**Definition and normalisation.** The exponential is spectral: if $\tilde H_{\Psi,\mathrm{ham}}=\sum_a \epsilon_a \tilde Q_{\mathrm{id},a}$ with orthogonal spectral idempotents, then $\tilde\rho_\beta=Z^{-1}\sum_a e^{-\beta\epsilon_a}\tilde Q_{\mathrm{id},a}$. The weights $p_a=e^{-\beta\epsilon_a}/Z$ are positive and sum to one because $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id},a})$ sums to one over a resolution of $e_t$.

**The variational principle.** Differentiating $2\,\mathrm{Sc}(\tilde\rho(\log\tilde\rho-\log\tilde\rho_\beta))$ shows that

$$
F_{\mathrm{func}}(\tilde\rho)-F_{\mathrm{Gibbs}}=D(\tilde\rho\|\tilde\rho_\beta)\ge0,
$$

so the Gibbs state is the unique minimiser and the free-energy gap is the relative entropy from the Gibbs state. This is the finite-dimensional statement of the second-law inequality.

**The two-level example.** For $\tilde H_{\Psi,\mathrm{ham}}=\tfrac{\omega}{2}i\vec e_z$ (or its Hermitian representative) the eigenvalues are $\pm\omega/2$, $Z=2\cosh(\beta\omega/2)$, and the population ratio is $p_-/p_+=e^{-\beta\omega}$. At $\beta\to\infty$ the state tends to the lower idempotent; at $\beta\to0$ it tends to $\tfrac12 e_t$.

## The Modular Hamiltonian and the Modular Flow

**Definition.** The modular Hamiltonian is $\tilde K=-\log\tilde\rho_\beta$. It is Hermitian and defined up to an additive multiple of $e_t$; the choice above fixes $\tilde K=\beta\tilde H_{\Psi,\mathrm{ham}}+\log Z\,e_t$. The flow is the one-parameter automorphism group

$$
\sigma_t(\tilde X)=\tilde\rho_\beta^{it}\tilde X\tilde\rho_\beta^{-it}.
$$

The modular flow is inner in the finite-dimensional algebra: it is conjugation by the unitary $\tilde\rho_\beta^{it}$.

**Relation to the thermal flow.** Imaginary time is periodic with period $\beta$. The modular generator $\tilde K$ differs from $\beta\tilde H_{\Psi,\mathrm{ham}}$ only by an additive scalar, so $\tilde K$ and $\beta\tilde H_{\Psi,\mathrm{ham}}$ generate the same one-parameter group in modular time; the thermal flow and the modular flow are therefore the same flow up to normalisation.

**Bloch coordinates.** For a qubit, $\tilde\rho_\beta$ has a Bloch vector along the Hamiltonian axis; $\tilde K$ is diagonal in the same basis, and $\sigma_t$ rotates the off-diagonal idempotents by the phase $e^{it\log(p_+/p_-)}$. The angle per modular time is the log population ratio.


## Spectral Decomposition and the Partition Function

Write the Hermitian Hamiltonian in its spectral form,
$$
\tilde H_{\Psi,\mathrm{ham}}=\sum_a \epsilon_a\,\widetilde Q_{\mathrm{id}}_{\mathrm{id},a},
\qquad
\widetilde Q_{\mathrm{id}}_{\mathrm{id},a}\widetilde Q_{\mathrm{id}}_{\mathrm{id},b}=\delta_{ab}\widetilde Q_{\mathrm{id}}_{\mathrm{id},a},
\qquad
\sum_a\widetilde Q_{\mathrm{id}}_{\mathrm{id},a}=e_t,
$$
where the projectors are taken rank one; a degenerate eigenvalue is written as several equal $\epsilon_a$ and its projectors are summed. The spectral calculus defines the exponential by the same projectors,
$$
e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}=\sum_a e^{-\beta\epsilon_a}\widetilde Q_{\mathrm{id}}_{\mathrm{id},a}.
$$
The doubled scalar part is linear, and every rank-one idempotent in the informational sector has $2\,\mathrm{Sc}(\widetilde Q_{\mathrm{id}}_{\mathrm{id},a})=1$. Hence
$$
Z(\beta)=2\,\mathrm{Sc}\!\left(e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}\right)
=\sum_a e^{-\beta\epsilon_a}
$$
and, with $\tilde\rho_\beta=Z^{-1}e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$,
$$
\tilde\rho_\beta=\sum_a p_a\,\widetilde Q_{\mathrm{id}}_{\mathrm{id},a},
\qquad
p_a=\frac{e^{-\beta\epsilon_a}}{Z},\qquad
\sum_a p_a=1,\qquad p_a>0.
$$
The state is diagonal in the energy idempotent family and positive on every sector whenever $\beta$ is finite. Positivity also makes it faithful: no eigenvalue vanishes at finite $\beta$, so $\tilde\rho_\beta$ admits the logarithm used below.

**Shift of the energy origin.** Replacing $\tilde H_{\Psi,\mathrm{ham}}$ by $\tilde H_{\Psi,\mathrm{ham}}+c\,e_t$ with real $c$ multiplies $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$ by $e^{-\beta c}$ and leaves $\tilde\rho_\beta$ unchanged. The partition function becomes $e^{-\beta c}Z$, and the free energy $F=-\beta^{-1}\log Z$ shifts by $c$. Only energy differences enter the state; the absolute energy is a bookkeeping choice. This is why the spectral data may be quoted with the ground energy set to zero, or with a symmetric spectrum, without changing any prediction.

**High-temperature expansion.** For small $t=\beta\omega$ the qubit result below has $Z=2+t^2/4+\cdots$ when the two eigenvalues are $\pm\omega/2$, and $Z\to 2$ as $\beta\to0$. Normalising by $2$ gives the maximally mixed state $e_t/2$ plus corrections of order $\beta^2$; the linear correction vanishes because the trace of $\tilde H_{\Psi,\mathrm{ham}}$ is zero in the symmetric convention. The mean energy and all populations are analytic in $\beta$ at $\beta=0$, so the finite-dimensional Gibbs family has no singularity at infinite temperature.

**Low-temperature behaviour.** Let the ground energy be $\epsilon_0$ and let $\Delta_a=\epsilon_a-\epsilon_0>0$ for the excited levels. Then
$$
p_0=\frac{1}{1+\sum_{a>0}e^{-\beta\Delta_a}},
\qquad
p_a=\frac{e^{-\beta\Delta_a}}{1+\sum_{b>0}e^{-\beta\Delta_b}},
$$
so the excited populations fall exponentially. The state approaches the ground projector as $\beta\to\infty$; it reaches it only in the limit, since every finite-$\beta$ state has strictly positive excited weights. The pure ground state is not faithful, so the modular Hamiltonian of the limit is not finite. This is the first place at which the zero-temperature endpoint should be treated as a boundary of the Gibbs family rather than as a member of it.

## Thermodynamic Identities and the Qubit Check

Differentiating $\log Z$ gives the mean energy,
$$
\frac{\partial}{\partial\beta}\log Z
=\frac{2\,\mathrm{Sc}\!\left(-\tilde H_{\Psi,\mathrm{ham}}e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}\right)}{Z}
=-\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\rho_\beta},
$$
so
$$
U_\beta:=\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\rho_\beta}
=-\partial_\beta\log Z.
$$
From $\log\tilde\rho_\beta=-\beta\tilde H_{\Psi,\mathrm{ham}}-\log Z\,e_t$, the entropy is
$$
S(\tilde\rho_\beta)
=-2\,\mathrm{Sc}\!\left(\tilde\rho_\beta\log\tilde\rho_\beta\right)
=\beta U_\beta+\log Z,
$$
and the free-energy identity reads
$$
F_\beta=-\frac1\beta\log Z
=U_\beta-\frac1\beta S(\tilde\rho_\beta).
$$
The heat capacity at fixed Hamiltonian is the derivative of mean energy with respect to temperature. Since $T=\beta^{-1}$,
$$
C_\beta=\frac{\partial U_\beta}{\partial T}
=-\beta^2\frac{\partial U_\beta}{\partial\beta}
=\beta^2\left(\langle\tilde H_{\Psi,\mathrm{ham}}^2\rangle-\langle\tilde H_{\Psi,\mathrm{ham}}\rangle^2\right),
$$
the variance of the Hamiltonian in the Gibbs state. This is the finite-dimensional fluctuation identity; it contains no thermodynamic limit and is a direct consequence of differentiating the spectral sum.

**The symmetric qubit.** Take
$$
\tilde H_{\Psi,\mathrm{ham}}=\frac{\omega}{2}\,i\vec e_z,\qquad \omega>0,
$$
with $\widetilde Q_{\mathrm{id}}_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \widetilde Q_{\mathrm{id}}_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ and eigenvalues $\pm\omega/2$. Put $t=\beta\omega$. Then
$$
Z=2\cosh\frac t2,\qquad
p_+=\frac{e^{-t/2}}{2\cosh(t/2)}=\frac{1}{1+e^t},\qquad
p_-=\frac{e^{t/2}}{2\cosh(t/2)}=\frac{1}{1+e^{-t}},
$$
and
$$
U_\beta=-\frac{\omega}{2}\tanh\frac t2,\qquad
S(\tilde\rho_\beta)=\log\!\left(2\cosh\frac t2\right)-\frac t2\tanh\frac t2,
$$
$$
F_\beta=-\frac{\omega}{t}\log\!\left(2\cosh\frac t2\right),\qquad
C_\beta=\frac{t^2}{4}\operatorname{sech}^2\frac t2 .
$$
The population ratio is $p_-/p_+=e^t=e^{\beta\omega}$: the upper state carries the Boltzmann suppression. The entropy is symmetric under $t\mapsto -t$ and is maximal at $t=0$, while the mean energy is odd in $t$ around the symmetric point.

| $t=\beta\omega$ | $p_+$ | $p_-$ | $S$ (nats) | $U/\omega$ | $F/\omega$ | $C$ |
|---:|---:|---:|---:|---:|---:|---:|
| $0.1$ | $0.475021$ | $0.524979$ | $0.691899$ | $-0.002498$ | $-6.943967$ | $0.002494$ |
| $1$ | $0.268941$ | $0.731059$ | $0.582203$ | $-0.231059$ | $-0.813262$ | $0.196612$ |
| $\log 3=1.098612$ | $0.250000$ | $0.750000$ | $0.562335$ | $-0.274653$ | $-0.761860$ | $0.226303$ |
| $2$ | $0.119203$ | $0.880797$ | $0.365334$ | $-0.761594$ | $-0.563464$ | $0.419974$ |
| $5$ | $0.006693$ | $0.993307$ | $0.040180$ | $-2.466536$ | $-0.501343$ | $0.166201$ |

At $t=\log 3$ the weights are $(p_+,p_-)=(1/4,3/4)$, the entropy is $0.562335$ nats $=0.811278$ bits, and the free energy is $-0.761860\,\omega$. At $t=10$ the entropy has fallen to $4.99\times10^{-4}$ nats and the heat capacity to $0.00454$, so the state is already ground-dominated at the resolution of the table.

The identities can be checked directly on this example. The derivative of $Z$ gives
$$
-\partial_\beta\log Z=\frac{\omega}{2}\tanh\frac t2=-U_\beta,
$$
and the stated entropy is $\beta U_\beta+\log Z$. The variance is
$$
\langle H^2\rangle-\langle H\rangle^2=\frac{\omega^2}{4}\operatorname{sech}^2\frac t2,
$$
which reproduces the fourth formula. No approximation has been made: for a finite-dimensional algebra the partition function is a finite sum of exponentials, its logarithm is smooth, and every thermodynamic identity is an elementary derivative.

**The partition function is not the state.** Two Hamiltonians with the same gaps but different ground energies produce the same Gibbs state and different free energies. The Gibbs state is therefore sensitive only to the energy differences, while the free energy records the chosen origin. When comparing a finite-dimensional calculation with a field-level formula, the same origin must be used on both sides; an additive scalar in $\tilde H_{\Psi,\mathrm{ham}}$ changes $F$ and $\tilde K$ by constants and leaves $\tilde\rho_\beta$ and every expectation of a traceless observable untouched.

## The Variational Principle in Operator Form

The finite-dimensional Gibbs state is selected by an inequality, not merely by a formula. For any state $\tilde\rho$ with spectral resolution $\tilde\rho=\sum_i r_i Q_i$ and any positive $\tilde\rho_\beta$, the relative entropy is
$$
D(\tilde\rho\|\tilde\rho_\beta)
=2\,\mathrm{Sc}\!\left(\tilde\rho(\log\tilde\rho-\log\tilde\rho_\beta)\right)\ge0,
$$
with equality if and only if $\tilde\rho=\tilde\rho_\beta$. This is the operator Klein inequality: if $\tilde\rho_\beta=\sum_j b_j R_j$, then
$$
D(\tilde\rho\|\tilde\rho_\beta)=\sum_{ij}\bigl(r_i\log r_i-r_i\log b_j\bigr)\operatorname{Tr}(Q_iR_j)
=\sum_{ij}\operatorname{Tr}(Q_iR_j)\left(r_i\log\frac{r_i}{b_j}-r_i+b_j\right)+\sum_i r_i-\sum_j b_j,
$$
where the last two terms vanish on normalised states. Each bracket has the form $x\log x-x+1\ge0$ with $x=r_i/b_j$, and it vanishes only at $x=1$; since the overlap weights $\operatorname{Tr}(Q_iR_j)$ are nonnegative and sum to one, the relative entropy vanishes only when every ${r_i}=b_j$ on the support, that is when the states coincide.

Substitute $\log\tilde\rho_\beta=\log Z\,e_t-\beta\tilde H_{\Psi,\mathrm{ham}}$. Then
$$
D(\tilde\rho\|\tilde\rho_\beta)
=2\,\mathrm{Sc}\!\left(\tilde\rho\log\tilde\rho\right)
-2\,\mathrm{Sc}\!\left(\tilde\rho(\log Z\,e_t-\beta\tilde H_{\Psi,\mathrm{ham}})\right)
=-S(\tilde\rho)-\log Z+\beta\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\rho}.
$$
Rearranging gives the central identity
$$
D(\tilde\rho\|\tilde\rho_\beta)
=\beta\bigl(\mathcal F_\beta(\tilde\rho)-F_\beta\bigr),
\qquad
\mathcal F_\beta(\tilde\rho)
=\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\rho}-\beta^{-1}S(\tilde\rho).
$$
Because $D\ge0$, $\mathcal F_\beta(\tilde\rho)\ge F_\beta$, with equality exactly at the Gibbs state. At fixed mean energy the same inequality is the statement that the Gibbs state maximises entropy: if $\langle H\rangle_{\tilde\rho}=U$, then $S(\tilde\rho)\le S(\tilde\rho_\beta)$. The Gibbs state is therefore both the unique free-energy minimiser and the unique entropy maximiser at fixed energy.

**Why the relative-entropy gap is the right error measure.** The difference in free energy is not just a number of order one; it measures how far a proposed state is from equilibrium in the information metric. In the qubit example at $t=\log3$, the maximally mixed state has relative entropy
$$
D\!\left(\frac{e_t}{2}\middle\|\tilde\rho_\beta\right)
=\frac12\log\frac{1/2}{1/4}+\frac12\log\frac{1/2}{3/4}
=\frac12\log\frac{2}{3},
$$
which is $0.143841$ nats. The free-energy gap divided by temperature,
$$
\beta\left(\mathcal F_\beta(e_t/2)-F_\beta\right)
=\beta\frac{\omega}{4}-\log2+h_{\mathrm{nat}}\!\left(\frac34\right)
=0.143841,
$$
agrees with it exactly. The check is useful in both directions: it tests the normalisation of $F$, the sign of the relative entropy and the convention $2\,\mathrm{Sc}(e_t)=2$ at once.


## The Maximum-Entropy Derivation

The Gibbs state can be obtained without the variational inequality, by maximising the entropy subject to the mean energy. Let $\tilde\rho=\sum_a p_a\widetilde Q_{\mathrm{id}}_{\mathrm{id},a}$ be diagonal in the energy idempotent family, or more generally let the spectral measures be varied. The constrained functional is
$$
\Phi(\tilde\rho)
=S(\tilde\rho)-\lambda\bigl(2\,\mathrm{Sc}(\tilde\rho)-1\bigr)
-\mu\bigl(2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi,\mathrm{ham}})-U\bigr),
$$
where $\lambda$ and $\mu$ are real Lagrange multipliers and the two constraints are normalisation and fixed mean energy. Varying with respect to a Hermitian variation $\delta\tilde\rho$ gives
$$
\delta\Phi
=-2\,\mathrm{Sc}\!\left(\delta\tilde\rho(\log\tilde\rho+e_t+\lambda e_t+\mu\tilde H_{\Psi,\mathrm{ham}})\right).
$$
Since the variation is arbitrary on the traceless part of the Hermitian slice, the stationary condition is
$$
\log\tilde\rho=-e_t-\lambda e_t-\mu\tilde H_{\Psi,\mathrm{ham}},
\qquad
\tilde\rho=e^{-(1+\lambda)}e^{-\mu\tilde H_{\Psi,\mathrm{ham}}}.
$$
The normalisation fixes $e^{-(1+\lambda)}=1/Z(\mu)$ with $Z(\mu)=2\,\mathrm{Sc}(e^{-\mu\tilde H_{\Psi,\mathrm{ham}}})$. The multiplier $\mu$ is identified with the inverse temperature $\beta$ by the energy constraint $U=-\partial_\mu\log Z(\mu)$; with the sign convention of this article $\tilde\rho=e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}/Z$ and $\mu=\beta$.

**Second variation and uniqueness.** The second variation is
$$
\delta^2\Phi=-2\,\mathrm{Sc}\!\left(\delta\tilde\rho\,(\log\tilde\rho)^{-1}\delta\tilde\rho\right)\le0,
$$
because for a positive operator the inverse is positive and the square is nonnegative. The functional is strictly concave on the convex set of states, so the stationary point is the unique maximum. This is the entropy-maximisation counterpart of the free-energy minimisation proved above; both select the same Gibbs state.

**A simple form of the multiplier check.** For the symmetric qubit with $t=\beta\omega$, the constraint reads
$$
U(\beta)=-\frac{\omega}{2}\tanh\frac{\beta\omega}{2},
$$
and solving for $\beta$ recovers the temperature from the mean energy. At small $\beta$ the relation is linear, $U\approx-\beta\omega^2/4$, which is the Curie-like susceptibility of a two-level system; at large $\beta$ the energy saturates at $-\omega/2$ and the inverse map is logarithmically sensitive to the excited population. No solution exists for $|U|>\omega/2$, which is the statement that no Gibbs state has mean energy outside the spectral range.

## The Interacting Two-Qubit Gibbs State

A useful non-product example is the commuting two-qubit Hamiltonian
$$
\tilde H_{\Psi,\mathrm{ham},12}
=-\frac{\omega}{2}\bigl(i\vec e_z\otimes e_t+e_t\otimes i\vec e_z\bigr)
+J\,(i\vec e_z\otimes i\vec e_z),
$$
with $\omega>0$ and coupling $J\in\mathbb R$. The two operators $i\vec e_z\otimes e_t$ and $e_t\otimes i\vec e_z$ commute, as does the coupling, so the energy idempotent family is the product of the two local eigenbases. Write $s_1,s_2\in\{+1,-1\}$ for the eigenvalues of $i\vec e_z$ on each factor; then
$$
E_{s_1s_2}=-\frac{\omega}{2}(s_1+s_2)+J s_1s_2.
$$
The four energies are
$$
E_{++}=-\omega+J,\quad E_{+-}=-J,\quad E_{-+}=-J,\quad E_{--}=\omega+J,
$$
and the partition function is
$$
Z_{12}=e^{-\beta(-\omega+J)}+e^{-\beta(\omega+J)}+2e^{\beta J}
=2e^{-\beta J}\cosh(\beta\omega)+2e^{\beta J}.
$$
At $J=0$ this factorises as $Z_{12}=(2\cosh(\beta\omega/2))^2=Z_1Z_2$, the product of two single-qubit partition functions. At $J\neq0$ it does not factorise; the exponential coupling produces the Ising interaction in the energy weights.

**Populations and marginals.** The probabilities are
$$
p_{++}=\frac{e^{\beta\omega-\beta J}}{Z_{12}},\quad
p_{--}=\frac{e^{-\beta\omega-\beta J}}{Z_{12}},\quad
p_{+-}=p_{-+}=\frac{e^{\beta J}}{Z_{12}}.
$$
The marginal probability of the first spin being $+$ is $p_+=p_{++}+p_{+-}$. It differs from the single-qubit Gibbs weight $1/(1+e^{\beta\omega})$ whenever $J\neq0$: the coupling changes the effective field seen by each spin, even though the Hamiltonian is diagonal in the product basis. The reduced state of one qubit is diagonal in its local energy basis but is not the Gibbs state of its local Hamiltonian; the modular Hamiltonian of the marginal is not proportional to the local Hamiltonian. This is the finite-dimensional version of the statement that reduced Gibbs states of interacting systems inherit mean-field and correlation effects.

**Numerical illustration.** Take $\beta\omega=\log3=1.098612$ and $J=\omega/4$. The energies in units of $\omega$ are $E_{++}=-3/4$, $E_{+-}=-1/4$, $E_{-+}=-1/4$, $E_{--}=5/4$. The partition function is $Z=5.164934$, and the populations are $0.441343$, $0.254809$, $0.254809$, $0.049038$ in the order $++,+-,-+,--$. The marginal $p_+$ is $0.696152$, the entropy is $1.205618$ nats, and the correlation $\langle s_1s_2\rangle=2(p_{++}+p_{--})-1=-0.019238$. For comparison, at $J=0$ the populations are $(0.5625,0.1875,0.1875,0.0625)$, the marginal is $0.75$, the entropy is $1.124670$ nats and the correlation is $0.25$ from the independent biases alone. The mutual information of the two spins is $0.022561$ nats, so the state is correlated even though it is diagonal and therefore not entangled. The sign of the coupling changes the correlation: with $J=-\omega/4$, the correlation rises to $0.485431$ and the entropy falls to $0.989977$ nats, because the ferromagnetic coupling aligns the spins and makes the distribution more concentrated.

**What this example tests.** It tests the factorisation rule at $J=0$, the exactness of the spectral sum at $J\neq0$, the distinction between a reduced state and a local Gibbs state, and the fact that classical (diagonal) correlations are not entanglement. The modular flow of the joint state is diagonal in the product basis; it rotates the off-diagonal matrix units by the phase determined by the energy differences, while the diagonal populations are fixed by the modular Hamiltonian. The example can be extended to a chain by adding nearest-neighbour terms of the same form; the partition function is then the trace of the corresponding diagonal transfer matrix, and the product limit is recovered when all couplings vanish.

## Purity, Rényi Entropies and Other Cross-Checks

For a Gibbs state, the purity is not a free parameter; it is the ratio of partition functions at doubled inverse temperature:
$$
\mathcal P_\beta:=2\,\mathrm{Sc}(\tilde\rho_\beta^2)
=\frac{2\,\mathrm{Sc}(e^{-2\beta\tilde H_{\Psi,\mathrm{ham}}})}{Z(\beta)^2}
=\frac{Z(2\beta)}{Z(\beta)^2}.
$$
For the single symmetric qubit, $Z(t)=2\cosh(t/2)$ with $t=\beta\omega$, so
$$
\mathcal P_\beta=\frac{2\cosh t}{4\cosh^2(t/2)}
=\frac12\left(1+\tanh^2\frac t2\right)
=\frac12\left(1+\langle i\vec e_z\rangle_{\tilde\rho_\beta}^2\right).
$$
At $t=\log3$, $\tanh(t/2)=1/2$ and $\mathcal P=1/2(1+1/4)=5/8=0.625$, which agrees with $p_+^2+p_-^2=(1/16+9/16)=10/16$. At $t\to0$, $\mathcal P\to1/2$ (the maximally mixed purity); at $t\to\infty$, $\mathcal P\to1$ (the pure ground state).

The Rényi entropy of order two is
$$
S_2(\tilde\rho_\beta)=-\log\mathcal P_\beta
=-\log\frac{Z(2\beta)}{Z(\beta)^2},
$$
and is a lower bound on the von Neumann entropy. At $t=\log3$, $S_2=-\log(0.625)=0.470004$ nats, below the von Neumann value $0.562335$ nats. The general Rényi family $S_\alpha=(1-\alpha)^{-1}\log 2\,\mathrm{Sc}(\tilde\rho^\alpha)$ is finite-dimensional and analytic in $\alpha$; the Gibbs state gives
$$
S_\alpha(\tilde\rho_\beta)=\frac{1}{1-\alpha}\log\frac{Z(\alpha\beta)}{Z(\beta)^\alpha},
$$
which reduces to the von Neumann result as $\alpha\to1$ by differentiation. These are useful cross-checks because they test the same partition function with rescaled $\beta$ and the same trace convention; they are not additional thermodynamic laws.

**The von Neumann limit.** The Rényi identity
$$
S_\alpha=\frac{1}{1-\alpha}\log\frac{Z(\alpha\beta)}{Z(\beta)^\alpha}
\quad\longrightarrow\quad
-\partial_\alpha\log Z(\alpha\beta)\big|_{\alpha=1}+\log Z(\beta)
=S(\tilde\rho_\beta)
$$
as $\alpha\to1$ recovers the von Neumann entropy, a reminder that the free energy is a Legendre transform of the log partition function. A numerical mismatch in $Z$ at $2\beta$ would show up equally in the purity, the Rényi entropy and the high-temperature expansion; the qubit checks at $t=\log3$ are therefore a compact test of the normalisation.


## Composition, Correlations and Reduced States

**Non-interacting composition.** Let two biquaternion qubits carry Hermitian Hamiltonians $\tilde H_{\Psi,\mathrm{ham},1}$ and $\tilde H_{\Psi,\mathrm{ham},2}$. The joint Hamiltonian on the tensor product is
$$
\tilde H_{\Psi,\mathrm{ham},12}=\tilde H_{\Psi,\mathrm{ham},1}\otimes e_t+e_t\otimes\tilde H_{\Psi,\mathrm{ham},2}.
$$
The spectral projectors of the two terms factor, and the exponential of a sum of commuting terms factorises:
$$
e^{-\beta\tilde H_{\Psi,\mathrm{ham},12}}=e^{-\beta\tilde H_{\Psi,\mathrm{ham},1}}\otimes e^{-\beta\tilde H_{\Psi,\mathrm{ham},2}}.
$$
Consequently
$$
Z_{12}=Z_1Z_2,\qquad
\tilde\rho_{\beta,12}=\tilde\rho_{\beta,1}\otimes\tilde\rho_{\beta,2},\qquad
\tilde K_{\beta,12}=\tilde K_{\beta,1}\otimes e_t+e_t\otimes\tilde K_{\beta,2}.
$$
The partition function is multiplicative, the Gibbs state is a product, and the modular Hamiltonian is additive up to the central terms. These are the finite-dimensional content of extensivity; no thermodynamic limit is needed to write them.

**Interaction and the failure of the product rule.** Add a coupling term $\tilde V_{12}$ to the Hamiltonian. The exponential of a sum no longer factorises unless the coupling commutes with the local parts; the joint Gibbs state is not a product, and its marginals are in general not Gibbs states of the reduced Hamiltonians. The reduced state of subsystem $1$ is
$$
\tilde\rho_{\beta,1}=2\,\mathrm{Sc}_2\,\tilde\rho_{\beta,12},
$$
and it retains the effect of the coupling through the reduced partition sum. The distinction is important for the interpretation of the modular flow: the modular Hamiltonian of the reduced state is not simply $\beta$ times the local Hamiltonian whenever the coupling is present. The finite-dimensional statement is exact; the product formula is a special case, not a definition.

**Classical correlations and the Gibbs state.** A Gibbs state can be diagonal in a product pointer basis without being a product state. For a commuting Hamiltonian whose energy is a sum of two-valued terms, the joint probabilities are a Boltzmann distribution on the four configurations; the marginals are Gibbs-like for the effective local energies induced by the interaction, while the joint state carries mutual information. The modular Hamiltonian of such a state is diagonal in the same configurations and its modular flow is trivial up to phases; entropy, mutual information and the variational principle are still defined by the same formulas. The finite-dimensional thermal formalism thus covers both product and correlated equilibrium states without a separate classical sector.


## Thermal Channels, Detailed Balance and Relaxation

The Gibbs state is the fixed point of a natural class of quantum channels. A channel $\mathcal T$ is **Gibbs-preserving** with respect to $\tilde H_{\Psi,\mathrm{ham}}$ and $\beta$ if
$$
\mathcal T(\tilde\rho_\beta)=\tilde\rho_\beta.
$$
A thermal operation (a unitary on the system plus a bath at inverse temperature $\beta$, with the bath returned to its Gibbs state) is Gibbs-preserving. The converse is not true in general, but the stationary-point condition is a useful finite-dimensional test: any candidate thermalisation channel must fix the Gibbs state, and any deviation from this condition shows that the channel is heating or cooling the system relative to the chosen reference.

**The qubit semigroup.** For the symmetric qubit Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=\tfrac{\omega}{2}i\vec e_z$, the Gibbs state has Bloch vector
$$
\vec s_\beta=\left(0,0,-\tanh\frac{\beta\omega}{2}\right)
$$
in the convention where $\vec e_z$ is the Hamiltonian axis and the sign records the lower-energy alignment. A simple Gibbs-preserving semigroup has the Bloch action
$$
\dot s_z=-\gamma_z\left(s_z-s_{\beta,z}\right),\qquad
\dot s_x=-\gamma_x s_x,\qquad
\dot s_y=-\gamma_y s_y,
$$
with $\gamma_x,\gamma_y>0$. The fixed point is $\vec s_\beta$; the populations relax to the Gibbs weights and the coherences decay. The ratio of the upward and downward transition rates is fixed by the Boltzmann factor,
$$
\frac{\Gamma_{\uparrow}}{\Gamma_{\downarrow}}=e^{-\beta\omega},
$$
which is the detailed-balance condition. In terms of the Bloch vector the population difference $s_z$ has the stationary value $s_{\beta,z}$, and the relaxation rate $\gamma_z$ is the sum of the two rates for this simple model. The semigroup is not the most general Gibbs-preserving channel, but it shows that the Gibbs state is a dynamical attractor, not only a variational minimiser.

**Coherence and the modular flow.** The thermal flow $\sigma_t(\tilde X)=e^{it\tilde H_{\Psi,\mathrm{ham}}}\tilde Xe^{-it\tilde H_{\Psi,\mathrm{ham}}}$ rotates the $x,y$ Bloch components at frequency $\omega$ and leaves $s_z$ fixed. A Gibbs-preserving semigroup need not commute with this flow: the rates $\gamma_x,\gamma_y$ may differ from $\gamma_z$. If the semigroup commutes with the modular flow, the decay rates are constrained by that covariance; this is the finite-dimensional form of the KMS detailed-balance condition. The Gibbs state is invariant under the flow, and the semigroup's stationarity is the statement that it does not pump energy or coherence into the equilibrium state.

**A non-Gibbs fixed point.** If the rates violate detailed balance, the channel has a different fixed point; if it is unital, the fixed point is the maximally mixed state and the equilibrium temperature is infinite. A cooling channel with a fixed point at the ground projector is possible as a limit of a non-unital semigroup, but the ground projector is not faithful and the finite-dimensional modular Hamiltonian diverges at the fixed point. The existence of a faithful Gibbs fixed point is therefore a condition on the balance of upward and downward rates, not a consequence of the mere existence of a stationary state.

## The Biquaternion Conventions at Work

It is useful to record exactly which parts of the notation carry content and which are conventions. The algebra is $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, with basis $e_t=1$ and $\vec e_{\imath}$ satisfying $\vec e_{\imath}^2=-e_t$. The informational sector $\mathbb B_{\Psi}$ is the Hermitian slice; a state is written
$$
\tilde\rho=\frac12\bigl(e_t+i\vec s\cdot\vec e\bigr),
\qquad |\vec s|\le1,
$$
with $\vec s$ real. The trace on the two-by-two matrix image is $2\,\mathrm{Sc}$; for the identity $2\,\mathrm{Sc}(e_t)=2$, and for a rank-one idempotent $2\,\mathrm{Sc}(\widetilde Q_{\mathrm{id}})=1$. The Gibbs state of a two-level Hamiltonian is diagonal in the energy idempotents; its Bloch vector points along the Hamiltonian axis with length $\tanh(\beta\omega/2)$ in the symmetric convention. The scalar factor $2$ is not a physical coupling; it is the trace of the identity in the matrix image, and it must be used consistently in the partition function, the entropy and the relative entropy.

**What the algebra does not add.** Replacing $M_2(\mathbb C)$ by $\mathbb B_{\Psi}$ does not change the finite-dimensional statistical mechanics. The exponential, the logarithm and the trace are the same operations under the isomorphism; the Peirce idempotents are the spectral projectors; the tensor product of two factors is the matrix tensor product. The biquaternion notation makes the Hermitian/anti-Hermitian sector split explicit and aligns the thermal formulas with the material-sector conventions of the companion articles, but it does not introduce a new invariant or a new prediction for the Gibbs state. This is why the status ledger marks the finite-dimensional statements as standard and the framework reading as the identification of the trace with twice the scalar part.

**Where the factor $2\,\mathrm{Sc}$ enters.** In the partition function $Z=2\,\mathrm{Sc}(e^{-\beta\tilde H_{\Psi,\mathrm{ham}}})$, in the mean energy $2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi,\mathrm{ham}})$, in the entropy $-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ and in the relative entropy $2\,\mathrm{Sc}(\tilde\rho(\log\tilde\rho-\log\tilde\sigma))$. If one instead uses the matrix trace $\operatorname{Tr}$ in the named matrix image, $2\,\mathrm{Sc}$ equals $\operatorname{Tr}$ on that image; the two notations are interchangeable. The only common error is to mix them: using $2\,\mathrm{Sc}$ for the state normalisation and $\operatorname{Tr}$ for the entropy without the corresponding factor changes the entropy by an additive constant and breaks the free-energy identity. The numerical checks at $t=\log3$ are included to catch exactly this kind of convention error.

**Tensor products and the doubled trace.** For two qubits the trace on the joint matrix image is the product of the factor traces, so the state normalisation is $2\,\mathrm{Sc}(\tilde\rho_{12})=1$ with the joint $2\,\mathrm{Sc}$ defined as the product trace. The tensor product state of two normalized factors is normalized by multiplicativity, and the product Gibbs state has $Z_{12}=Z_1Z_2$. The joint modular Hamiltonian is additive, and the joint entropy is additive for the product state. For an interacting Hamiltonian the partition function does not factorise, but the joint trace convention does; the formulas above remain valid with the same $2\,\mathrm{Sc}$. This is the operator-algebraic content of extensivity in the finite-dimensional setting.



## A General Finite-Dimensional Remark

The formulas do not depend on the qubit carrier. For a tensor power of the biquaternion algebra, or more generally for a finite-dimensional complex matrix algebra $M_n(\mathbb C)$ in the named image, a Hamiltonian is a Hermitian $n\times n$ matrix with spectral decomposition $\tilde H=\sum_{a=1}^n E_a\widetilde Q_{\mathrm{id}}_a$ (with repeated energies allowed). The Gibbs state is
$$
\tilde\rho_\beta=\frac{1}{Z}\sum_{a=1}^n e^{-\beta E_a}\widetilde Q_{\mathrm{id}}_a,
\qquad
Z=\sum_{a=1}^n e^{-\beta E_a},
$$
with the trace normalisation $2\,\mathrm{Sc}$ equal to the ordinary matrix trace on the named image. The mean energy, entropy and free energy are
$$
U=\frac1Z\sum_a E_ae^{-\beta E_a},\quad
S=\log Z+\beta U,\quad
F=-\beta^{-1}\log Z.
$$
These are the same identities as in the two-level case; the only change is the size of the spectral sum. The maximum-entropy derivation, the free-energy variational principle, the KMS theorem and the detailed-balance condition all carry over with the same proofs. For a degenerate energy $E$, the Gibbs state assigns the same weight $e^{-\beta E}/Z$ to every idempotent in the eigenspace; the KMS condition alone does not distinguish a mixture inside that eigenspace, and the commutant-invariance condition selects the scalar-on-degeneracy Gibbs representative.

**Tensor powers and the biquaternion carrier.** The informational sector of a register of $N$ qubits is the tensor power of the two-dimensional carrier, whose matrix image is $M_{2^N}(\mathbb C)$. The formulas above apply with $n=2^N$; the partition function is the trace of $e^{-\beta\tilde H}$ on the register, and the Gibbs state is the exponential divided by that trace. If the Hamiltonian is a sum of local terms, the perturbation expansion of $\log Z$ is the cumulant expansion of the free energy, and its connected diagrams are the finite-dimensional version of the linked-cluster expansion. The biquaternion carrier does not restrict the register size: the twofold tensor product already reaches the four-dimensional algebra, and repeated tensor products reach all powers of two. The general-$n$ statement is therefore not a different model; it is the same matrix statistical mechanics on a larger carrier.

**What changes at infinite dimension.** The passage to a field or an infinite-volume limit introduces new issues: the trace of the identity is infinite, the partition function requires renormalisation, the Gibbs density operator may not exist as a trace-class operator, and the KMS condition is formulated on a von Neumann algebra rather than on a matrix algebra. None of these issues is visible in the finite-dimensional formula, and the finite-dimensional formula is not a substitute for them. It is the exact mode-truncated shadow: every finite set of modes of a field gives an $M_n(\mathbb C)$ algebra with the formulas above, and any field-level statement must reduce to these identities on every such truncation. The general-$n$ remark records the precise domain of the finite-dimensional theorem and prevents the qubit examples from being mistaken for the whole theory.



## A Three-State Check of the General Formulas

A single numerical example beyond the qubit tests the spectral sum and the free-energy identities. Take a three-state system with energies $E_0=0$, $E_1=\omega$, $E_2=2\omega$ and inverse temperature $\beta\omega=\log2$. The partition function is
$$
Z=1+e^{-\log2}+e^{-2\log2}=1+\frac12+\frac14=\frac74,
$$
and the probabilities are $p_0=4/7$, $p_1=2/7$, $p_2=1/7$. The mean energy is
$$
U=\frac{0\cdot4+\omega\cdot2+2\omega\cdot1}{7}=\frac{4}{7}\omega,
$$
and the entropy is
$$
S=\log Z+\beta U=\log\frac74+\frac{4\log2}{7}=0.955700\ \text{nats}.
$$
The free energy is
$$
F=-\beta^{-1}\log Z=-\frac{\omega}{\log2}\log\frac74=-0.807355\,\omega.
$$
These are direct evaluations of the three formulas introduced for the general finite-dimensional algebra. The check is useful because the unequal level spacing and the three distinct weights exercise the sum; a convention error in the factor $2\,\mathrm{Sc}$ or in the trace would change $Z$ by a constant factor and would break the relation $S=\log Z+\beta U$.

**The same data via the variational identity.** For the same state, $F=U-\beta^{-1}S$ gives
$$
\frac47\omega-\frac{\omega}{\log2}(0.955700)
=0.571429\,\omega-1.378782\,\omega
=-0.807353\,\omega,
$$
in agreement with $-\beta^{-1}\log Z$ up to rounding. If a non-Gibbs distribution is used at the same $\beta$, its free energy is larger by $\beta^{-1}D(\tilde\rho_{\mathrm{test}}\|\tilde\rho_\beta)$; for example, the uniform distribution on the three states has $U=\omega$ and $S=\log3$, giving $F=1.0\,\omega-1.584963\,\omega=-0.584963\,\omega$, which is larger than the Gibbs value $-0.807355\,\omega$ as required. The difference in free energy is positive and equals $\beta^{-1}D$, so the variational inequality is visible in a two-line computation.

**What the check covers.** It verifies the general-$n$ spectral sum, the trace normalisation and the Legendre relation for a case with three distinct energies. It does not add a physical model; the three-state system is a generic finite-dimensional carrier. Its purpose is to confirm that the qubit formulas are not accidentally tied to a two-dimensional spectrum and that the free-energy comparison with a non-Gibbs state has the correct sign.


## What the Finite-Dimensional Statement Does Not Cover

The article treats a finite-dimensional algebra with a fixed Hamiltonian and a finite inverse temperature. Several statements that belong to the thermodynamic limit are deliberately absent.

- **Phase transitions.** A finite sum $Z=\sum_a e^{-\beta\epsilon_a}$ is a real-analytic function of $\beta$ for $\beta>0$. It cannot develop the non-analytic free energy of a phase transition. Any finite-dimensional model that appears to have a transition has either a parameter-dependent Hamiltonian with a limiting degeneracy or a limit in which the number of factors tends to infinity.
- **The thermodynamic limit and extensive entropy.** For a register of $n$ non-interacting factors the partition function is $Z^n$ and the entropy is additive, but the limit $n\to\infty$ with a density of states, the saddle point and the Legendre transform are not taken here. The finite-dimensional formulas are the input to that limit, not a replacement for it.
- **Field-level thermal states and local algebras.** The generic-model thermodynamic section owns the Gibbs state of a field, the partition function of a field, the KMS state on a local algebra and the modular Hamiltonian of a region. A qubit factor has a finite-dimensional Hilbert space and a trace $2\,\mathrm{Sc}$; a local field algebra has infinitely many modes and requires the Tomita–Takesaki machinery. The present article is the finite-dimensional shadow, not a derivation of the field result.
- **Gravity and thermal time.** The identification of modular flow with a physical thermal time in a generally covariant system is a hypothesis about the algebra of observables and the state, not a theorem of the finite-dimensional Gibbs formula. The companion article on temperature as a period states that hypothesis and keeps it separate from the algebraic identities.
- **Nonequilibrium.** A general state has a modular Hamiltonian $K=-\log\tilde\rho$ whenever it is faithful, but it is not of the form $\beta H$ for a state-independent Hamiltonian and fixed $\beta$. The variational inequality still compares it with a chosen Gibbs reference, but the modular flow is not the thermal flow of that reference.

These exclusions are not defects of the biquaternion formulation. They are the boundary between the finite-dimensional quantum-information statement and the field-level thermodynamic closure; the two are related by the carrier (a qubit or register versus a field mode) and by the trace convention, and they should be cited to each other rather than conflated.

## Boundary with the Thermodynamic Section

The Generic Model's thermodynamic section owns the field-level Gibbs state, the partition function of a field, the free-energy functional at finite temperature and the KMS structure of the thermal state on the full algebra. This article owns the finite-dimensional quantum-information statement: the finite-dimensional Gibbs state, the variational principle, the modular Hamiltonian and the modular flow on $\mathbb{B}_{\Psi}$. The two are connected by the level of the carrier: the finite-dimensional article is what a band's state or a qubit register obeys; the field-level article is the closure of the fluid.

## Status Ledger

| Statement | Status |
|---|---|
| Gibbs state and partition function | standard finite-dimensional statistical mechanics |
| Variational principle; free-energy gap equals relative entropy | standard |
| Modular Hamiltonian $K=-\log\rho$; modular flow | standard finite-dimensional modular theory |
| Two-level population ratio | standard; the numerical check |
| Framework reading | identification of trace with twice the scalar part |
| Field-level thermodynamics | owned by the Generic Model, cited |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde H_{\Psi,\mathrm{ham}}$ | finite-dimensional Hamiltonian, Hermitian |
| $\beta$ | inverse temperature |
| $Z$ | partition function, $2\,\mathrm{Sc}(e^{-\beta\tilde H_{\Psi,\mathrm{ham}}})$ |
| $\tilde\rho_\beta$ | Gibbs state |
| $\tilde K=-\log\tilde\rho_\beta$ | modular Hamiltonian |
| $\sigma_t(X)=\tilde\rho_\beta^{it}X\tilde\rho_\beta^{-it}$ | modular flow |

## Further Reading

- [Biquaternion Gibbs States and the Modular Hamiltonian](../articles_maths/biquaternion-gibbs-states-and-the-modular-hamiltonian.html), the proof primary.
- [Gibbs States and the Modular Hamiltonian](../articles_maths/gibbs-states-and-the-modular-hamiltonian.html), the Part III primary.
- [Thermality: KMS States and the Modular Flow in Biquaternionic Form](thermality-kms-states-and-the-modular-flow-in-biquaternionic-form.html), the KMS property.
- Generic Model's [Coarse-Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html), the field-level thermodynamic input.
