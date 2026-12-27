# __Energy and Information: Four Conservation Laws from One Identity (simplified)__

----> <a href="../articles_physics/energy-and-information-four-conservation-laws-from-one-identity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The biquaternion algebra attaches two numbers to an element — twice the scalar part, $2\,\mathrm{Sc}\,\tilde X=2X_t$ (with $\mathrm{Sc}$ the scalar part, the coefficient of $e_t=1$), which is the sum of the element's two eigenvalues, and the quaternionic norm $\langle\tilde X\rangle_{\natural}=\tilde X\tilde X^{\natural}$, which is their product — and conjugation by a $*$-unitary element fixes both; read on the material sector that one identity gives conservation of energy and of mass, and read on the informational sector it gives conservation of normalisation and of information.

## The Load-Bearing Ideas

### 1. Two numbers, one similarity

A general element is $\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_{\imath}\in\mathbb{C}$ and $\vec e_{\imath}^{2}=-e_t$. The scalar part is $Q_t$, twice it is the sum of the two eigenvalues; the quaternionic norm is the product with the quaternion conjugate $\tilde Q^{\natural}=Q_t e_t-\vec Q$,

$$
2\,\mathrm{Sc}\,\tilde Q=2Q_t,\qquad \langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$

In the $2\times2$ image ($e_t\mapsto I_2$, $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, with $\sigma_{\imath}$ the Pauli matrices) twice the scalar part is the matrix trace and the quaternionic norm is the determinant. Writing $B^{2}=\vec Q\cdot\vec Q$, the eigenvalues are $\eta_{\pm}=Q_t\pm iB$, and the two numbers are their sum and product: $\eta_{+}+\eta_{-}=2\,\mathrm{Sc}\,\tilde Q$ and $\eta_{+}\eta_{-}=\langle\tilde Q\rangle_{\natural}$. Both identities were checked on one hundred random elements to machine precision.

Beside these two numbers the algebra carries two norms. The **quaternionic norm** $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ is complex and multiplicative; the **Hermitian norm** $\langle\tilde Q\rangle_{*}=\mathrm{Sc}(\tilde Q\tilde Q^{*})$ is real and positive definite. The four conservation laws read the quaternionic norm; the Hermitian norm measures distance and purity. On a state $\tilde\varrho_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ they are $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$ and $\tfrac14(1+\lvert\vec s_{\Psi}\rvert^{2})$. Below, the unqualified word *norm* means the quaternionic norm.

### 2. The identity

Let $\tilde U$ be $*$-unitary, $\tilde U\tilde U^{*}=e_t$ (with ${}^{*}$ the Hermitian conjugation), and $\tilde X$ any element. Then

$$
2\,\mathrm{Sc}\bigl(\tilde U\tilde X\tilde U^{*}\bigr)=2\,\mathrm{Sc}\,\tilde X,\qquad \langle\tilde U\tilde X\tilde U^{*}\rangle_{\natural}=\langle\tilde X\rangle_{\natural}.
$$

The first is cyclicity of the scalar part, $2\,\mathrm{Sc}(AB)=2\,\mathrm{Sc}(BA)$; the second is multiplicativity of the quaternionic norm, $\langle AB\rangle_{\natural}=\langle A\rangle_{\natural}\langle B\rangle_{\natural}$, with $\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}=1$. Both were checked on one hundred random pairs to $2.7\times10^{-15}$ and $7.1\times10^{-15}$. The statement concerns a conjugation, so it applies to every element and needs no sector, no physical object and no dynamics: it is the statement that $\tilde U\tilde X\tilde U^{*}$ and $\tilde X$ are the same operator in two bases, and a similarity has the same spectrum, whose two symmetric functions are therefore fixed. That is why one identity carries four conservation laws: conservation here is never a separate postulate about a separate quantity.

### 3. The four conservations

| Sector | Operation | Value on the standard object | Fixed by | Conserved quantity |
|---|---|---|---|---|
| $\mathbb{B}_{\Phi}$ | $2\,\mathrm{Sc}$ | $2iE$ | the $*$-unitary flow of the dynamics | energy |
| $\mathbb{B}_{\Phi}$ | quaternionic norm | $-m^{2}$ | the flow, and every unit-norm congruence | mass |
| $\mathbb{B}_{\Psi}$ | $2\,\mathrm{Sc}$ | $1$ | the flow, and every map that preserves it | normalisation |
| $\mathbb{B}_{\Psi}$ | quaternionic norm | $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$ | the reversible flow | information |

The material pair and the informational pair are the same two lines of algebra with the sectors supplying the names: twice the scalar part is $2iE$ on one side and $1$ on the other (with $E$ the energy, $m$ the mass, and $\vec s_{\Psi}$ the Bloch vector of the state), and the norm is $-m^{2}$ on one side and the impurity $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$ on the other.

The temporal reading is the reason each conserved number is a temporal coefficient. The scalar part is the coefficient of $e_t$, the temporal unit, and $e_t$ is the only unit of the base with a scalar part at all: on $\mathbb{B}_{\Phi}$ the conserved number is $2iE$, twice the temporal coefficient of the four-momentum, and on $\mathbb{B}_{\Psi}$ it is $1$, twice the scalar part $\tfrac12$ of the state. Energy is the temporal coefficient of the four-momentum and normalisation the temporal coefficient of the state; both are conserved because the temporal direction is the scalar direction, the one the flow leaves alone. The factor of $i$ then places energy on the imaginary central line and normalisation on the real one, so the same preservation reads as a phase on one side and as a probability on the other.

### 4. Conservation is not invariance

The two words are not synonyms. Conservation means fixed by the dynamics, a $*$-unitary conjugation; invariance means fixed by the change of frame, a unit-norm congruence. The groups differ — a boost is a unit element and not a $*$-unitary one — so a boost fixes the quaternionic norm and moves the doubled scalar part. Applied to a four-momentum at rest, with $\theta_{\mathrm{rap}}$ the rapidity:

| $\theta_{\mathrm{rap}}$ | $E/m$ | $\langle\tilde P_{\Phi}\rangle_{\natural}/(-m^{2})$ | $\lvert BB^{*}-e_t\rvert$ |
|---|---|---|---|
| $0$ | $1.000000$ | $1.000000$ | $0$ |
| $0.5$ | $1.127626$ | $1.000000$ | $0.649$ |
| $1.0$ | $1.543081$ | $1.000000$ | $1.718$ |
| $2.0$ | $3.762196$ | $1.000000$ | $6.389$ |

The residual in the quaternionic norm is $0$ at every rapidity. Energy is conserved and frame-dependent; mass is conserved and frame-independent. The quaternionic norm is fixed by the larger group, so mass is invariant; the doubled scalar part is fixed only by the smaller group, so energy is conserved without being invariant. The same distinction settles the informational side: a coarse-graining preserves the doubled scalar part and is not reversible, so normalisation survives it and the quaternionic norm does not, and information is conserved in the reversible regime and in no other.

### 5. Information is the quaternionic norm

A state of the informational sector is the Hermitian element $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $\lvert\vec s_{\Psi}\rvert\le1$. Twice its scalar part is one — the total probability — and the Born weight is a ratio of two such doubled scalar parts. Its quaternionic norm is $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})e_t$, running from $\tfrac14$ at the maximally mixed state to $0$ on the pure states, while the Hermitian norm $\langle\tilde{Ϛ}_{\Psi}\rangle_{*}=\tfrac14(1+\lvert\vec s_{\Psi}\rvert^{2})$ measures purity; the two are related by $P+2\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=1$ with $P$ the purity.

The entropy is a function of the quaternionic norm and nothing else: $S(\tilde{Ϛ}_{\Psi})=H(\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural})$, where $H(N)=h\bigl((1+\sqrt{1-4N})/2\bigr)$ and $h$ is the binary entropy. It is increasing on $[0,\tfrac14]$, vanishes on the pure states and reaches $\log2$ at the maximally mixed state. The direction is easy to get backwards: the Hermitian norm grows with $\lvert\vec s_{\Psi}\rvert$ and measures purity, the quaternionic norm falls with $\lvert\vec s_{\Psi}\rvert$ and measures the information the state fails to hold, and the entropy belongs to the second. On the state slice the two are affinely related, so no number is lost, but the names must not be exchanged.

### 6. The duality, and what "fixed" means on each side

The two sectors use the same two operations in opposite roles. On $\mathbb{B}_{\Phi}$ the quaternionic norm is fixed and the doubled scalar part varies: the particle has a definite mass and a frame-dependent energy, the orbit of the Lorentz action through a timelike element being the mass hyperboloid, whose label is the norm and whose coordinate is the doubled scalar part. On $\mathbb{B}_{\Psi}$ the doubled scalar part is fixed and the norm varies: every state has unit total probability and the information varies from state to state.

The numbers bear this out. A muon has $m=3.45\times10^{-21}$; at $E=3.27\times10^{-19}$ its rapidity is $\theta_{\mathrm{rap}}=5.24$ because $\cosh\theta_{\mathrm{rap}}=94.6$, its momentum is $3.27\times10^{-19}$, and the doubled scalar part grows by the factor $94.6$ while the norm is unchanged. An electron and a proton at $E=3.27\times10^{-20}$ share the doubled scalar part but have norms $-2.79\times10^{-46}$ and $-9.40\times10^{-40}$, a ratio of $3.4\times10^{6}$. A photon has zero norm at every energy: at $3.27\times10^{-29}$ and at $3.27\times10^{-17}$ the doubled scalar parts differ by $10^{12}$ and the norm is $0$ in both. On the informational side every state has doubled scalar part one: at $\lvert\vec s_{\Psi}\rvert=1$, $0.8$, $0.5$, $0$ the norms are $0$, $0.09$, $0.1875$, $0.25$ and the entropies $0$, $0.47$, $0.81$, $1$ bit. A Bell pair's joint state is pure (norm zero, entropy zero) while either factor is maximally mixed (norm $0.25$, entropy one bit), so the norm distinguishes part from whole and the doubled scalar part does not.

The word "fixed" therefore covers two freedoms: on $\mathbb{B}_{\Phi}$ "the doubled scalar part varies" means the frame varies, and on $\mathbb{B}_{\Psi}$ "the norm varies" means the state varies or information was lost. A second warning belongs here: a general congruence on $\mathbb{B}_{\Psi}$ can rescale the doubled scalar part and so move a state off the unit slice, and only the $*$-unitary case is a symmetry of both numbers.

## What the Identity Does Not Give

- No additive decomposition. Energy is not the sum of a mass term and an information term; the doubled scalar part is one number on each sector, one imaginary and one real.
- No sector charge. The split is a grading of the operations and not a central decomposition of the state space; the algebra carries no additive label counting material against informational content.
- No additivity of the conserved quantities. The doubled scalar part is additive for a sum and the quaternionic norm is multiplicative for a product, so the quaternionic norm of a sum carries a cross term: mass is conserved as the norm of the total, not as a sum of masses, and information as the norm of the whole, not as a share per part.
- No dynamics. It says what a $*$-unitary flow leaves fixed, not what the flow is; the Hamiltonian is an input.
- No falling probability from an anti-Hermitian element. An anti-Hermitian element generates a $*$-unitary flow and carries no rate. A survival probability can fall — measured, and irreversible over the life of a resonance — but the fall belongs to a reduced description in which a channel has been dropped, not to either sector.

## The Candidate $h_0$

The corpus contains three constants and one unit, and none of them is an information quantum: the cone scale, unity here, sets the N-null cone at $\lvert\vec p\rvert=E$; $\frac{1}{2\pi}$ enters through the phase $\exp(i\theta_{\mathrm{act}})$ and the spin generators; the thermal scale enters the thermodynamic entropy as $S_{\mathrm{th}}=S$; and the bit is $\log2$, the capacity of the two-dimensional carrier, algebraic from $\dim S=2$. Only the bit is informational, and it is independent of $\frac{1}{2\pi}$, which appears nowhere in the Born rule.

Four readings of an $h_0$ are available and mean different things: action per nat, $h_0=\frac{1}{2\pi}$ (a convention, $1$ nat $=1$ radian); action per bit, $h_0=\frac{\log2}{2\pi}$ (a convention joining two units); the Landauer quantum $h_0=T\log2$ (an energy, temperature-dependent, not a constant of nature); and $h_0=1$ as a phase-space basis operator (semiclassical, imported). The verdict: the corpus has no $h_0$. The slot a naive $h_0$ would occupy is already occupied twice, by two different rates — unity in mechanics, exact, with $E=m\cosh\theta_{\mathrm{rap}}$; and $T$ in thermodynamics, a state variable, with $Q_{\min}=T\log2$ per bit erased. What would fix $h_0$ is a derivation of $\frac{1}{2\pi}$ from the algebra, and the corpus does not have one.

## Established and Proposed

Established: the sum-and-product identities; $2\,\mathrm{Sc}\,\tilde P_{\Phi}=2iE$; $\langle\tilde P_{\Phi}\rangle_{\natural}=-m^{2}$ with the central modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=im$; $E=m\cosh\theta_{\mathrm{rap}}$; the preservation of the quaternionic norm by unit-norm congruence and of both numbers by $*$-unitary conjugation; that an anti-Hermitian element generates a $*$-unitary flow. Corpus results: the entropy as a function of the quaternionic norm, its increase under coarse-graining, the diabolic meeting of the two sectors with the discriminant locus, and the falling survival probability (band model, 2000 levels: $P_0$ falls $1\to0.135$ while the total Hermitian norm stays $1.000000000$). Hypothesis: the informational reading of the quaternionic norm. Proposal: $h_0$.

## Five-Sentence Summary

1. The algebra attaches two numbers to an element, twice the scalar part (the sum of the eigenvalues) and the quaternionic norm (their product), and a similarity fixes both because a similarity fixes the spectrum.
2. Conjugation by a $*$-unitary element therefore preserves both numbers, and that single identity, checked to $2.7\times10^{-15}$ and $7.1\times10^{-15}$, is the whole warrant of the four conservation laws.
3. On the material sector the doubled scalar part is $2iE$ and the quaternionic norm is $-m^{2}$, so energy is conserved but frame-dependent and mass is conserved and frame-independent.
4. On the informational sector the doubled scalar part is the normalisation, fixed at $1$, and the quaternionic norm is the information, $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$, which fixes the entropy and falls under coarse-graining.
5. The identity gives no additive decomposition, no sector charge, no additivity of the conserved quantities and no dynamics, and the corpus has no constant $h_0$ converting energy into information.

## One-Sentence Version

One algebraic identity — that a $*$-unitary conjugation fixes the sum and the product of an element's eigenvalues — is read on the material sector as the conservation of energy and mass and on the informational sector as the conservation of normalisation and information, a duality of two readings rather than a sum of two contributions.

## What This Simplification Omits

- The detailed proofs of cyclicity, multiplicativity and the eigenvalue identities beyond their statements.
- The full treatment of anti-Hermiticity, decay and the factor of $i$: the survival-probability law, the power-law tail, the width as the imaginary part of the central self-energy, the Lindblad flow and the Kraus bookkeeping.
- The factorisation of the four-momentum, $\tilde P_{\Phi}=\varrho e^{i\theta_{\mathrm{pha}}}e^{\vec U\Theta}$ with $\Theta=-i\theta_{\mathrm{rap}}$, beyond its result $E=m\cosh\theta_{\mathrm{rap}}$.
- The two discriminants, the full ledger table, the five objections with their answers, the Summary of Notation and the Further Reading.

All numbers, tolerances and qualifications that bear on the retained argument are kept above, including the table of rapidities and the statement that the exponential description of decay is an intermediate-time fit and not the law.
