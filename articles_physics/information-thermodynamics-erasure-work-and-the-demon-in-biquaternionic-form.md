# __Information Thermodynamics: Erasure, Work and the Demon in Biquaternionic Form__

----> <a href="../articles_physics_simplified/information-thermodynamics-erasure-work-and-the-demon-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Information thermodynamics is the finite-dimensional accounting between entropy, work and measurement. Its two laws are Landauer's principle — erasing one bit costs at least $\beta^{-1}\ln2$ of work — and the Szilard/demon ledger, in which the work extracted by a feedback protocol is bounded by the information the record holds about the system. This article states the finite-dimensional quantum-information version on $\mathbb{B}_{\Psi}$; the companion Landauer and Maxwell articles state the material bridge in the biquaternion framework, and the Generic Model's thermodynamic section owns the field-level closure.

**Statement.** Let $\tilde H_{\Psi,\mathrm{ham}}$ be a finite-dimensional Hamiltonian and $\tilde\rho_\beta$ its Gibbs state. For a state $\tilde\rho$ with free energy $F(\tilde\rho)=2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi,\mathrm{ham}})-\beta^{-1}S(\tilde\rho)$, the work extracted in a process ending in the Gibbs state is bounded by $W\le F(\tilde\rho)-F(\tilde\rho_\beta)$. Erasing a qubit in the maximally mixed state to a pure state costs $W_{\mathrm{erase}}\ge \beta^{-1}S(\tfrac12 e_t)=\beta^{-1}\ln2$. For a measurement record $X$ correlated with the system $S$, the work extractable by feedback is bounded by $W\le \beta^{-1}I(X:S)+\Delta F$.

**Status.** Standard finite-dimensional quantum thermodynamics (Landauer, Szilard, Sagawa–Ueda information–work relation), transcribed. The biquaternion reading is the transcription of the trace and of the Gibbs state; the companion Landauer and Maxwell articles provide the material-bridge reading.

## Erasure and Landauer's Principle

**The finite-dimensional erasure map.** Erasure resets a qubit to a fixed pure state, a CPTP map $\tilde\rho\mapsto\tfrac12(e_t\pm i\vec u)$. The map is not unitary on the system alone: the entropy $S(\tilde\rho)$ must go somewhere. Coupling to a bath at inverse temperature $\beta$ and demanding the total process be unitary and the bath return to Gibbs makes the work cost at least the free-energy difference, $W\ge \beta^{-1}S(\tilde\rho)-\beta^{-1}S(\text{final})$.

**The one-bit value.** For the maximally mixed qubit $\tilde\rho=\tfrac12 e_t$, $S=\ln2$ in nats, and $W_{\mathrm{erase}}\ge \beta^{-1}\ln2$ (in units $k_B=1$). This is Landauer's bound; it is saturated by an optimal coupling to the bath. The numerical check is the qubit case; the general-d version is the standard Landauer bound.

**What the statement does not say.** It does not say that erasure is impossible without a bath; it says the entropy must be transferred and the work cost is accounted by the total entropy increase. The "information is physical" reading is a statement about the ledger, not a new force.

## Work Extraction and the Szilard Engine

**Work from a single bit.** A Szilard engine holds one particle in a box with one bit of information about its side. An isothermal expansion, conditioned on the bit, extracts $\beta^{-1}\ln2$ per cycle. In the finite-dimensional model the bit is a qubit register $X$ correlated with the system $S$; the feedback protocol is a conditional operation on $S$ controlled by $X$.

**The ledger.** The information–work relation of Sagawa–Ueda reads

$$
W_{\mathrm{ext}}\le \beta^{-1}I(X:S) - \Delta F,
$$

with $I(X:S)$ the mutual information of the record and the system. If the record is erased and not reset, its own entropy cost balances the extracted work; if the record is retained, the memory's entropy is the price. The demon is an accountant, not an exception to the second law.

**The demon in the framework.** The companion *Maxwell's Demon and the Informational Sector* states the material reading: the demon's action is a measurement and a feedback operation, both channels in the sense of the channel article; the ledger is the mutual information between the record and the system. The companion *Landauer's Principle and the Material Informational Exchange* states the erasure side in biquaternionic form.


## The Free-Energy Bound in Detail

The finite-dimensional accounting rests on one inequality applied to the system, the bath and the memory together. Let the system start in $\tilde\rho$ and end in $\tilde\sigma$, let its Hamiltonian be $\tilde H_{\Psi,\mathrm{ham}}$, and let the bath be at inverse temperature $\beta$ with Gibbs state $\tilde\rho_\beta^{\mathrm{bath}}$. For a unitary process on system plus bath, the total entropy is conserved, while the entropy of the bath changes by at least the negative of the entropy change of the system:
$$
\Delta S_{\mathrm{bath}}\ge -\bigl(S(\tilde\sigma)-S(\tilde\rho)\bigr).
$$
If the bath is large and returns to its reference state up to the absorbed heat, the heat delivered to it is $\beta^{-1}\Delta S_{\mathrm{bath}}$ at leading order, and the first law identifies the work supplied to the system with the energy change minus the heat:
$$
W_{\mathrm{cost}}
\ge \bigl(\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\sigma}-\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\rho}\bigr)
-\beta^{-1}\bigl(S(\tilde\sigma)-S(\tilde\rho)\bigr)
=F_\beta(\tilde\sigma)-F_\beta(\tilde\rho).
$$
The last equality is the definition $F_\beta(\tilde\rho)=\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\tilde\rho}-\beta^{-1}S(\tilde\rho)$. The bound is tight in the quasistatic limit: a sequence of protocols that keeps the joint state close to equilibrium at each step approaches equality, while a finite-rate protocol produces extra entropy and raises the cost. The sign convention is important: $W_{\mathrm{cost}}$ is the work supplied to the system; if the system releases energy, the right-hand side may be negative and the inequality still holds.

**Why the bound is a variational statement.** The same inequality can be written as
$$
\Delta S_{\mathrm{tot}}
=D(\tilde\rho_{\mathrm{bath,final}}\|\tilde\rho_\beta^{\mathrm{bath}})
+\text{terms higher order in the deviation},
$$
so the irreversible work is the relative entropy of the final bath state against its equilibrium state. In the finite-dimensional model the bath is a reference system; the theorem is the nonnegativity of relative entropy, which is the same inequality that selects the Gibbs state in the preceding article. Landauer's principle is therefore not an independent law; it is the Gibbs variational principle applied to the system-plus-bath process and to the reset map.

**Degenerate and nondegenerate Hamiltonians.** If $\tilde H_{\Psi,\mathrm{ham}}$ is a multiple of $e_t$ on the support of the reset, the energy terms cancel and the bound reduces to
$$
W_{\mathrm{cost}}\ge \beta^{-1}\bigl(S(\tilde\rho)-S(\tilde\sigma)\bigr).
$$
For a maximally mixed qubit erased to a pure state this is $\beta^{-1}\log2$, the familiar one-bit cost. If the Hamiltonian is nondegenerate, the energy released by lowering the population must be included: erasing a thermal state to the ground state can cost less than $\beta^{-1}S(\tilde\rho)$, or even be work-extracting at the level of the lower bound, because the system's energy decrease pays part of the entropy bill. The free-energy difference, not the entropy difference alone, is the general statement.

## Erasure Channels and the Cost of Reset

An erasure to a fixed pure state $P$ is the channel
$$
\mathcal R_P(\tilde X)=2\,\mathrm{Sc}(\tilde X)\,P.
$$
In the matrix image this is the rank-two completely positive map whose Kraus operators, in a basis with $P=|0\rangle\langle0|$, are $|0\rangle\langle0|$ and $|0\rangle\langle1|$; they satisfy $\sum_a K_a^{*}K_a=e_t$ and map every input state to $P$. The map is trace-preserving, idempotent and non-unital: it sends the maximally mixed state $e_t/2$ to $P\neq e_t/2$. The non-unitality is exactly what allows the entropy to fall; a unital channel cannot lower the entropy of the maximally mixed state.

**What the map erases.** For a general state $\tilde\rho$, the output is $P$ independent of $\tilde\rho$. The information lost is the distinguishability of the input; in the finite-dimensional algebra the entropy lost is $S(\tilde\rho)$, while the coherences between $P$ and $P_\perp$ are destroyed as well. The map is not the limit of a unitary evolution on the system alone: a unitary would preserve the spectrum. The entropy deficit is exported to the bath, which is the physical content of the reset.

**Rank and implementation.** The channel has Kraus rank two in the qubit algebra: one Kraus operator prepares the target pointer state from the pointer state itself, and one transfers the orthogonal pointer state into the target. More complicated resets to a fixed mixed state have a larger Kraus representation but the same thermodynamic bound, with the final entropy $S(\tilde\sigma)$ replacing zero. The implementation may be a coupling to a bath followed by a projective reset, or a feedback protocol; the bound depends only on the initial and final states, not on the microscopic circuit, provided the bath is returned to equilibrium.

**The thermodynamic price of a reset.** For a reset to a fixed pure state in a degenerate Hamiltonian, the price is $\beta^{-1}S(\tilde\rho)$. For a reset to a fixed mixed state $\tilde\sigma$, it is $\beta^{-1}(S(\tilde\rho)-S(\tilde\sigma))$. For the biquaternion qubit with $\tilde\rho=\tfrac12(e_t+i\vec s\cdot\vec e)$ and $S(\tilde\rho)=h(|\vec s|)$, the entropy is a function of the Bloch radius and the minimum reset cost is $\beta^{-1}h(|\vec s|)$. At $|\vec s|=0$ this is $\beta^{-1}\log2$; at $|\vec s|=1$ it is zero. The formula is checked numerically in the table below.

## The Szilard Cycle and the Information Ledger

The Szilard engine is the finite-dimensional demonstration that information can be converted into work without violating the second law. A particle occupies one of two cells; the cell label is a classical bit, represented in the informational sector by a diagonal state in a pointer basis,
$$
\tilde\rho_G=p_+\widetilde\Pi_{\mathrm{id},++}+p_-\widetilde\Pi_{\mathrm{id},--}.
$$
A measurement correlates the particle's cell with a memory $X$. In the ideal case the joint state is classically correlated with one bit of mutual information,
$$
I(G:X)=S(\tilde\rho_G)+S(\tilde\rho_X)-S(\tilde\rho_{GX})=\log2.
$$
The feedback step uses the record to choose which half-box is opened to the piston. In the isothermal expansion from volume $V/2$ to $V$ the extractable work is
$$
W_{\mathrm{ext}}=\int_{V/2}^{V}\frac{T}{V'}\,dV'=T\log2=\beta^{-1}\log2,
$$
provided the gas is ideal and the expansion is quasistatic. The gas returns to its initial macrostate at the end of the feedback step, so its state and free energy are unchanged; the work comes from heat drawn from the bath, and the bath entropy falls by $\log2$.

**The erasure step closes the ledger.** The record is left with one bit of entropy. To reset it for the next cycle, the memory must be erased at cost at least $\beta^{-1}\log2$. Thus the net work of the full cycle is bounded by
$$
W_{\mathrm{net}}\le W_{\mathrm{ext}}-W_{\mathrm{erase}}\le \beta^{-1}\log2-\beta^{-1}\log2=0.
$$
The second law is recovered exactly, with no residual gain. If the record is retained instead of erased, the memory's entropy remains as a resource and the cycle is not closed; the apparent work gain is paid for by the memory's continuing entropy, which must be accounted somewhere in the full system. The demon is an accountant, not an exception.

**Imperfect records and noisy measurement.** Suppose the record agrees with the cell with probability $1-e$ and is wrong with probability $e$. The mutual information is
$$
I(G:X)=\log2-H_2(e),\qquad H_2(e)=-e\log e-(1-e)\log(1-e),
$$
and the extractable work is bounded by $\beta^{-1}I(G:X)$. Numerically, for $e=0.1$, $I=\log2-H_2(0.1)=0.368064$ nats $=0.531004$ bits, so the demon can extract at most $0.531$ of the ideal one-bit work; for $e=0.5$ the record is independent and no work can be extracted. The erasure cost of the record also falls with its entropy: $H_2(e)$ is the entropy of a binary record with error $e$, and the net of the imperfect cycle is again nonpositive.

**The general information–work inequality.** More generally, if the system is not cyclic and its free energy changes by $\Delta F_S=F_\beta(\tilde\sigma)-F_\beta(\tilde\rho)$ between the beginning and end of the feedback step, the standard Sagawa–Ueda bound reads
$$
W_{\mathrm{ext}}\le \beta^{-1}I(G:X)-\Delta F_S.
$$
For a cyclic engine $\Delta F_S=0$ and the bound is $\beta^{-1}I(G:X)$. For an engine that also extracts work from the system's free-energy decrease, the two terms add. The bound is an upper bound on the extractable work for a fixed measurement record; equality is approached by an optimal feedback protocol that uses all the correlation and operates quasistatically.

**The demon in the biquaternion language.** The measurement is a channel that copies a pointer observable into a memory; the record is a state of the informational sector; the feedback is a conditional operation controlled by the record; the erasure is the non-unital reset channel. The material side is the heat exchanged with the bath, carried by the material sector; the informational side is the entropy and mutual information of the record. The exchange rate between the two is the temperature. The companion articles state the classical two-sector ledger and the material bridge; this article supplies the finite-dimensional quantum-information form of the same accounting and the numerical checks.


## Erasure with Side Information

The zero-cost impression of the ideal demon relies on a correlation between the record and the system. Erasure in the presence of side information makes the accounting precise. Let $M$ be the memory to be reset and let $X$ be a classical system that is correlated with $M$ and is available to the reset apparatus. If the reset acts on $M$ conditioned on the value of $X$, the entropy that must be removed from $M$ is not $S(\tilde\rho_M)$ but the conditional entropy
$$
S(M|X)=S(\tilde\rho_{MX})-S(\tilde\rho_X)
=\sum_x p_x S(\tilde\rho_{M|x}),
$$
where $\tilde\rho_{M|x}$ is the conditional state of the memory given the record value $x$. The conditional entropy is the average of the entropies of the conditional states, and it is the classical conditional entropy when the joint state is diagonal in a product pointer basis. The erasure bound with side information is
$$
W_{\mathrm{cost}}\ge \beta^{-1}\bigl(S(M|X)-S(M'|X)\bigr),
$$
where $M'$ is the final memory state; for a reset to a pure pointer state the final conditional entropy is zero and the cost is $\beta^{-1}S(M|X)$.

**The perfectly correlated record.** Suppose $X$ and $M$ are perfectly correlated classical bits: with probability $1/2$, $X=M=0$, and with probability $1/2$, $X=M=1$. The marginals are uniform, $S(M)=S(X)=\log2$, and the joint entropy is $\log2$, so
$$
S(M|X)=S(MX)-S(X)=\log2-\log2=0.
$$
Erasing $M$ with $X$ retained costs zero: for each value of $X$ the memory is already in a known pure state, and the conditional reset is a reversible relabeling on the conditioned ensemble. The correlation is not free: the joint state still contains one bit of entropy in $X$, and erasing $X$ later costs $\log2$. If the joint ledger is closed, the total cost is the same one-bit Landauer value; the side information only changes which subsystem is charged.

**The partially correlated case.** Let the record $X$ agree with the memory with probability $1-e$ and be uniform otherwise, and let the memory be uniform. Then $S(M)=\log2$, $S(X)=\log2$, and the mutual information is $I(M:X)=\log2-H_2(e)$; hence
$$
S(M|X)=S(M)-I(M:X)=H_2(e).
$$
At $e=0$ the conditional entropy is zero; at $e=0.5$ it is $\log2$; at $e=0.1$ it is $H_2(0.1)=0.325083$ nats, so the erasure cost of the memory is reduced from $\beta^{-1}\log2$ to $\beta^{-1}0.325083$. The conditional entropy is nonnegative for classical states and is bounded above by $\log2$; it is the exact reduction of the memory's erasure cost produced by the side information. The mutual information is the amount by which the joint entropy falls below the sum of marginals, and the side-information formula is the statement that this correlation can be used to lower the reset cost of the memory without lowering the total entropy of the joint system.

**Side information in the demon's cycle.** In the ideal cycle the record and the gas are correlated, but the record is the system being erased and the gas is not retained in a form that can serve as free side information after the feedback. The feedback step uses the correlation to extract work and leaves the gas in its initial macrostate with no remaining correlation with the record (in the ideal protocol the record can be reset to a standard value as the gas returns). The record's conditional entropy given the gas is therefore not the resource that pays for its erasure; the record's marginal entropy is. The side-information formula applies when an external observer keeps a correlated reference untouched, for example a memory that is entangled with a reference system or a classical record that is copied to a second register before erasure. Then the cost of erasing the memory is the conditional entropy, and the cost of erasing the reference later restores the full Landauer price for the joint system. The distinction is the same as the one between the marginal entropy and the conditional entropy in the coarse-graining articles; the biquaternion state formulation has both quantities, and the thermodynamic accounting must specify which subsystem is being reset and what is retained.

## The Closed Cycle and Variational Accounting

A complete feedback cycle can be accounted for by applying the free-energy inequality to the system, the bath and the memory together. Let the cycle consist of:

1. a correlating interaction that copies a pointer observable of the gas into the memory;
2. a feedback protocol that uses the memory to extract work from the gas and bath;
3. a reset of the memory to a standard pure state;
4. a return of the gas and bath to their initial macrostate.

Steps 1 and 2 can be arranged reversibly on the joint system plus bath; step 3 is the non-unital reset; step 4 closes the material cycle. The entropy change of the memory in step 3 is $-S(\tilde\rho_M)$ (if the memory is reset to a pure state), and the heat exported to the bath is at least $\beta^{-1}S(\tilde\rho_M)$ minus the free-energy change of the memory. The work extracted in step 2 is bounded by $\beta^{-1}I(G:M)$ minus the free-energy change of the gas. Adding the two inequalities and using $I(G:M)\le S(M)$ (for a classical memory correlated with the gas) gives
$$
W_{\mathrm{net}}
\le \beta^{-1}I(G:M)-\beta^{-1}S(\tilde\rho_M)
\le 0.
$$
The first inequality is the sum of the feedback and erasure bounds; the second is the data-processing/subadditivity inequality $I(G:M)\le S(M)$. Equality requires a perfect record and an optimal protocol, and even then the net work is zero. This is the finite-dimensional form of the second law for the demon cycle. It does not rely on the gas being large, on the memory being classical in a fundamental sense, or on a thermodynamic limit; it uses only the finite-dimensional Gibbs variational principle and the definition of mutual information.

**Where the entropy goes.** In the ideal cycle with a perfect record, the measurement creates one bit of correlation at no work cost, the feedback converts that bit into $\beta^{-1}\log2$ of work, the gas returns to its initial state, and the erasure of the memory returns $\beta^{-1}\log2$ of heat to the bath. The net changes are zero for the gas, zero for the memory, and zero net work after the erasure; the intermediate work extraction is paid back by the entropy clearing. In a real cycle the finite-rate feedback and imperfect correlation make each bound strict, so the net work is negative: the demon dissipates free energy rather than creating it. The ledger is the same whether the record is classical or quantum, provided the mutual information and the erasure cost are computed for the same joint state.

**The role of the reference bath.** The finite-dimensional derivation treats the bath as a reference system at inverse temperature $\beta$ and assumes it returns to its equilibrium state after the process. If the bath is finite, its temperature changes during the cycle and the bound must be applied to the joint system-plus-bath state; the finite-bath corrections are of order one over the bath heat capacity. The infinite-bath bound is the leading term and is the one used in the standard Landauer and Szilard statements. The biquaternion thermodynamic section owns the field-level bath and the local thermal state; this article uses the reference-bath idealisation only to isolate the informational accounting.

## Resource Theory and the Scope of the Statements

The finite-dimensional inequalities can be read as the monotonicity of free energy under thermal operations. A thermal operation is a unitary on the system plus a bath at inverse temperature $\beta$, with the bath returning to its Gibbs state; the free-energy functional $F_\beta$ cannot increase on average under such an operation, and the relative entropy to the Gibbs state is a monotone. The Landauer reset and the feedback protocol are special thermal operations, and the bounds above are the monotonicity statements for the particular resource (work or correlation) that each process converts. The resource-theory language makes clear why the demon cannot win: the memory's correlation is a resource, but the erasure of the memory consumes a resource at least as large as the correlation it carries, and the sum of the resources is nonincreasing.

**Coherence is a separate resource.** A state with coherences in the energy basis has an additional resource beyond its diagonal populations. The free-energy bound above uses only the diagonal entropy and energy, or the full von Neumann entropy in the general statement; a coherence can be converted into work by a thermal operation if the Hamiltonian is nondegenerate, and it can also be destroyed by a dephasing operation. The biquaternion algebra distinguishes the dephasing conditional expectation (a unital coarse-graining) from the non-unital reset; the resource accounting for coherence uses the former, while the Landauer accounting for the memory's entropy uses the latter. This article treats the memory as classical in the pointer basis for the Landauer bound; the general quantum resource theory of coherence is a separate layer.

**What is assumed.** The derivation assumes a definite inverse temperature $\beta$, a Gibbs reference state, a unitary joint evolution with the bath, and a reset channel whose output is a specified state. It assumes the measurement record is classical for the mutual-information bounds, or uses the conditional-entropy formula with the appropriate quantum caveat. It does not assume that the system is large, that the spectrum is continuous, that the bath is infinite, or that the memory is a qubit; those are special cases. It also does not derive the second law from the algebra. The second law enters as the nonnegativity of relative entropy (or, equivalently, the existence of the Gibbs variational principle), which is a theorem of finite-dimensional statistical mechanics. The biquaternion formulation transcribes the theorem into the algebra of the informational sector and checks the normalisation; it does not replace the statistical-mechanics input.


## Quantum Records, Coherence and the Limits of the Classical Formula

The derivation above uses a measurement record that is classical and diagonal in a pointer basis. A fully quantum memory can be entangled with the system, and then the classical mutual information $I(G:X)$ is not the only resource. The general conditional-entropy form of the feedback bound uses the conditional entropy of the system given the memory,
$$
W_{\mathrm{ext}}\le \beta^{-1}\bigl(S(\tilde\rho_S)-S(\tilde\rho_{SM})+S(\tilde\rho_M)\bigr)-\Delta F_S,
$$
where the bracket is the mutual information $I(S:M)$ for a classical memory and can be replaced by a coherent information in the quantum case. For a pure entangled memory-system state the conditional entropy can be negative, and the work bound can exceed the classical mutual-information bound; this is the quantum advantage of side information. The present article does not develop that general quantum-memory theorem; it records the boundary so that the classical formula is not mistaken for the most general statement.

Coherence in the record is a second boundary. A record that is a superposition in the pointer basis is not a definite classical record; a demon that uses it must first decohere or project it, and the projection is an irreversible coarse-graining whose entropy cost belongs to the record's environmental interaction. The biquaternion algebra has the dephasing conditional expectation and the idempotent projection; the companion articles on decoherence and coarse-graining state that accounting. The classical formula in this article is the case in which the record is already diagonal; the quantum extensions replace the Shannon mutual information by the appropriate quantum relative entropy.

The finite-dimensional statement is exact in its own domain and should not be over-read. It assumes a fixed Hamiltonian, a bath at a definite inverse temperature $\beta$, a reset channel that returns the system to a specified state, and a record whose measurement statistics are classical. It does not derive the second law, does not construct a dynamical bath, and does not claim that every physical memory is a qubit. The field-level thermodynamic section owns the bath dynamics, the thermal state of a field and the gravitational/thermal-time interpretation; the finite-dimensional formulas are the quantum-information core that any such model must reproduce on a finite register.

## Numerical Checks and Limiting Cases

For a qubit with degenerate Hamiltonian, an erasure to a pure pointer state costs $\beta^{-1}S(\tilde\rho)$. With Bloch radius $r=|\vec s|$, the entropy is $S=h((1+r)/2)$ in nats. The following values are useful as checks:

| $r$ | $S$ (nats) | $S/\log2$ (bits) | minimum reset work $/\beta$ |
|---:|---:|---:|---:|
| $0$ | $0.693147$ | $1.000000$ | $0.693147$ |
| $0.2$ | $0.673012$ | $0.970951$ | $0.673012$ |
| $0.5$ | $0.562335$ | $0.811278$ | $0.562335$ |
| $0.8$ | $0.325083$ | $0.468996$ | $0.325083$ |
| $1$ | $0$ | $0$ | $0$ |

At $r=0$ the state is maximally mixed and the cost is the full one-bit value; at $r=1$ the state is pure and no reset cost is required. The values are symmetric under $r\mapsto-r$ and match the Shannon expression; the table is the direct numerical check of $S(\tilde\rho)=h((1+r)/2)$.

**Erasure of a thermal qubit.** Take $\tilde H_{\Psi,\mathrm{ham}}=\omega\widetilde\Pi_{\mathrm{id},--}$ and $\beta\omega=\log3$, so $p_0=3/4$, $p_1=1/4$, $S=0.562335$ nats. Erasing to the ground state $\widetilde\Pi_{\mathrm{id},++}$ has free-energy cost
$$
F_\beta(\widetilde\Pi_{\mathrm{id},++})-F_\beta(\tilde\rho_\beta)
=0-\bigl(\omega/4-\beta^{-1}0.562335\bigr)
=0.26198\,\omega.
$$
The cost is lower than the entropy-only value $\beta^{-1}S=0.51198\,\omega$ because the thermal state has positive energy and releases heat as its excited population is removed; the free-energy difference is the general supplied-work bound, and it stays positive here. The bound can be negative when a system does work on the reset apparatus, but that is not the case for this thermal-to-ground reset. This is a useful check that the free-energy bound, not the degenerate one-bit formula, is the general statement.

**Error probabilities.** For a binary record with error $e$, the mutual information and the extractable work (in bits, relative to the ideal $\log2$) are:

| $e$ | $I(G:X)$ (nats) | $I/\log2$ (bits) |
|---:|---:|---:|
| $0$ | $0.693147$ | $1.000000$ |
| $0.05$ | $0.494632$ | $0.713603$ |
| $0.1$ | $0.368064$ | $0.531004$ |
| $0.25$ | $0.130812$ | $0.188722$ |
| $0.5$ | $0$ | $0$ |

The ideal demon and the ideal erasure cancel exactly; the noisy demon has both smaller extractable work and smaller memory entropy, and the full cycle remains nonpositive. The numbers are the finite-dimensional content of the statement that information is a resource with a thermodynamic price, not a separate physical substance.


## Irreversible Entropy Production and the Reversible Limit

For a finite-dimensional process on system plus bath, the entropy production is the relative entropy between the final joint state and the reference equilibrium state,
$$
\Sigma
=2\,\mathrm{Sc}\!\left(\tilde\rho_{\mathrm{fin}}\bigl(\log\tilde\rho_{\mathrm{fin}}-\log\tilde\sigma_{\mathrm{ref}}\bigr)\right)
\ge0,
$$
where $\tilde\sigma_{\mathrm{ref}}$ is the product of the final system state and the bath Gibbs state at inverse temperature $\beta$ when the final system macrostate is specified. Equivalently, for an isothermal process with work cost $W_{\mathrm{cost}}$,
$$
\Sigma=\beta\bigl(W_{\mathrm{cost}}-W_{\mathrm{rev}}\bigr),
$$
where $W_{\mathrm{rev}}=F_\beta(\tilde\sigma)-F_\beta(\tilde\rho)$ is the reversible free-energy difference. The inequality $W_{\mathrm{cost}}\ge W_{\mathrm{rev}}$ is the Landauer/free-energy bound; the excess is the entropy production. The reversible limit is approached by a quasistatic sequence of equilibrium states, not by a single finite-rate channel.

**The erasure channel in this language.** For the reset channel $\mathcal R_P$ of the earlier section, the final system state is $P$ and the minimum work is the free-energy difference. The relative entropy of the final bath state against its Gibbs state is the entropy produced by the finite-rate implementation; for the ideal quasistatic implementation it vanishes, and the heat delivered to the bath is $\beta^{-1}(S(\tilde\rho)-S(\tilde\sigma))$. For a sudden reset, the bath is driven away from equilibrium and the relative entropy is positive; the work cost exceeds the bound. The finite-dimensional algebra does not fix the dynamics of the bath, so the formula is an accounting identity once the final bath state is known; the second law is the nonnegativity of that relative entropy.

**Feedback and the reversible extraction.** In the feedback step, the reversible work is the change of system free energy minus the correlation used, and the actual work extracted is bounded by the mutual information. The entropy produced by a finite-rate feedback is again the relative entropy of the final joint state against the equilibrium reference; the ideal quasistatic protocol saturates the bound and produces zero entropy. The demon's cycle is thus a reversible conversion of correlation into work followed by a reversible conversion of work into bath entropy during erasure; any departure from reversibility adds positive entropy production and reduces the net work.

**The role of the reference state.** In the quantum feedback bound the reference state includes the memory, so the entropy production formula must be applied to the joint system $G+M$ and not to the gas alone. If one applies the gas-only formula, the correlation with the memory appears as an apparent entropy deficit; the joint formula restores nonnegativity. This is the finite-dimensional reason the demon's accounting requires the informational sector: the reference state of the material sector alone is not the whole equilibrium reference once a record is retained. The two-sector ledger of the companion articles is the statement that the material and informational reference states must be combined before applying the relative-entropy inequality.

**Numerical comparison.** For a uniform bit erased to $0$ in a degenerate Hamiltonian, the reversible work is $\beta^{-1}\log2=0.693147\,\beta^{-1}$. If the actual reset produces $0.10\,\beta^{-1}$ of entropy production, the cost is $0.793147\,\beta^{-1}$; the extra $0.10\,\beta^{-1}$ is the irreversible heat. In the ideal demon cycle, the feedback extracts $\beta^{-1}\log2$ and the erasure absorbs it reversibly, giving net zero; a finite-rate cycle with the same entropy production per step gives net negative work of at least $-0.10\,\beta^{-1}$ (and more if both steps are irreversible). The numbers are consistent with the closed-cycle ledger and illustrate that the second law is an exact accounting identity, not an approximation.

**What the entropy production does not determine.** The relative entropy gives the minimal total entropy production for a given initial and final state; it does not determine how the production is distributed among the system, the bath and the measurement apparatus. The biquaternion state has sectors for the material and informational components, and the distribution of entropy among them is a dynamical question, not a state-function question. The field-level thermodynamic articles treat the local heat and entropy currents; the finite-dimensional formula fixes the total and leaves the split to the model. This is the correct division: the state-function inequality is universal, while the dynamics that realises it is model-dependent.


## Summary of Finite-Dimensional Checks

- Two-level system: $\tilde\rho_\beta$ populations $(1+e^{-\beta\omega})^{-1}$ and $e^{-\beta\omega}(1+e^{-\beta\omega})^{-1}$; the erasure cost from $\tilde\rho_\beta$ to the ground state is the free-energy difference $F_\beta(\widetilde\Pi_{\mathrm{id},++})-F_\beta(\tilde\rho_\beta)$. At $\beta\omega=\log3$ this is $0.26198\,\omega$; in a degenerate Hamiltonian it reduces to the entropy-only value $\beta^{-1}S(\tilde\rho_\beta)=0.51198\,\omega$.
- Maximally mixed qubit in a degenerate Hamiltonian: $W_{\mathrm{erase}}=\beta^{-1}\ln2$.
- Szilard with a maximally correlated bit and a classical reset: $I(X:S)=\ln2$ and the extractable work is $\beta^{-1}\ln2$, saturated by the ideal protocol; the subsequent ideal erasure costs the same and gives zero net work.
- A noisy record with error $e$ yields $I=\ln2-H_2(e)$ and a strictly negative net-work bound whenever $e>0$.

## Status Ledger

| Statement | Status |
|---|---|
| Landauer erasure bound $\beta^{-1}\ln2$ | standard |
| Work extraction bounded by free-energy difference | standard |
| Szilard engine and information–work relation | standard (Sagawa–Ueda) |
| Absorbed Landauer and Maxwell articles | material-bridge readings, cited |
| Framework claim | transcription and check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde H_{\Psi,\mathrm{ham}}$ | finite-dimensional Hamiltonian |
| $\tilde\rho_\beta$ | Gibbs state |
| $F(\tilde\rho)$ | free energy, $U-\beta^{-1}S$ |
| $W$ | work |
| $I(X:S)$ | mutual information of record and system |

## Further Reading

- [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](../articles_maths/biquaternion-information-thermodynamics-erasure-work-and-the-demon.html), the proof primary.
- [Landauer's Principle and the Material Informational Exchange in Biquaternionic Form](landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.html), the absorbed bridge article.
- [Maxwell's Demon and the Informational Sector in Biquaternionic Form](maxwells-demon-and-the-informational-sector-in-biquaternionic-form.html), the absorbed bridge article.
- [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html), the finite-dimensional thermal state.
