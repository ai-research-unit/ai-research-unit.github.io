# __Landauer's Principle and the Material–Informational Exchange in Biquaternionic Form__

----> <a href="../articles_physics_simplified/landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Landauer's principle is the exchange rate between information and thermodynamics: the erasure of one bit of information requires the dissipation of at least

$$
\boxed{\;Q_{\min} = T\ln 2\;}
$$

of heat into an environment at temperature $T$. It is the bridge between the informational and the material descriptions of a physical process. It is also the reason the two descriptions cannot be kept apart: a memory is a physical system, its logical states are physical states, and the reset of those states has a thermodynamic price.

This article writes the exchange in the biquaternion framework. The two sides of the exchange are the framework's two sectors. The **material sector** $\mathbb{B}_{\Phi}$ is the anti-Hermitian subspace; it carries energy and momentum, and its four-vector is the natural carrier of heat. The **informational sector** $\mathbb{B}_{\Psi}$ is the Hermitian subspace; its states are $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t + i\vec s_{\Psi})$, and it carries the entropy functional of the companion article *Coarse-Graining and the Biquaternion Entropy Functional*,

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\right) = h(|\vec s_{\Psi}|),
$$

which is a function of the sector's biquaternion norm. Erasure is the reset of a state to a fixed pointer value; it is a completely positive trace-preserving map of **rank two** in the algebra, and it lowers $\mathcal{S}$ by exactly $\ln 2$ for a full bit. The second law, applied to the memory together with its environment, then forces the environment's entropy upward by the same amount, and the heat that carries that entropy is the material cost. The exchange rate is the temperature $T$, and the price is $T\ln 2$ per bit.

The biquaternion content of the article is structural. The two ledgers of the exchange are the biquaternion norms of the two sectors, and the two biquaternion norms are exchanged by the central factor $i$: for every element, $\langle i\tilde{Q}\rangle_{\natural} = -\langle\tilde{Q}\rangle_{\natural}$, so multiplication by $i$ maps the material sector to the informational sector and reverses the sign of the quadratic form. The material ledger and the informational ledger are thus mirror images under the algebra's imaginary unit, and the temperature is the thermodynamic rate at which one is converted into the other. What the framework does **not** supply is the numerical rate itself: $T\ln 2$ is a theorem of thermodynamics and statistical mechanics, transcribed here as standard, and the framework's role is to exhibit the two sectors, their entropies, and the exchange of their quadratic forms.

The treatment is classical. The memory is a classical bit: a state diagonal in a pointer basis, with no coherences, and its entropy is the Shannon entropy of its pointer distribution. The erasure map is the classical reset. Nothing quantum is used, and the standard results of quantum thermodynamics — the entropy of a thermal state, the free-energy balance of a quantum channel — are not developed; where they are cited, they are cited as the standard context.

The conventions are those of the companion articles. The algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$; $i$ is the central scalar imaginary; the sectors are $\mathbb{B}_{\Psi}$ (Hermitian states) and $\mathbb{B}_{\Phi}$ (anti-Hermitian energy-momentum); the reduction is $2\,\mathrm{Sc}(\tilde{Q}) = 2Q_t$, with $2\,\mathrm{Sc}(e_t) = 2$; the biquaternion norm is $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$; and the entropy is measured in nats, the thermodynamic entropy being the same number times it.

## Landauer's Principle

### The Statement

Let a memory have two distinguishable logical states, and let it be in thermal contact with an environment at temperature $T$. If the memory is **erased** — reset to a single standard logical state, whatever its prior logical state — then the heat delivered to the environment satisfies

$$
Q \ge T\ln 2 .
$$

The bound is tight: it is approached by a quasistatic erasure, and the deficit $Q - T\ln2$ is the entropy produced by the irreversibility of the protocol. The statement is the modern form of the observation of Landauer, made quantitative by Bennett, and placed on an axiomatic footing more recently; the references are standard.

### The Standard Derivation

The derivation uses only the second law. Before erasure the memory is maximally ignorant of its bit, so its entropy is $\ln 2$ in nats; after erasure the bit is known, so the entropy is zero. The information lost by the memory is

$$
\delta S_{\mathrm{info}} = -\ln 2 .
$$

The memory and the environment together form a closed system, whose entropy cannot decrease:

$$
\delta S_{\mathrm{info}} + \delta S_{\mathrm{env}} \ge 0 \qquad\Longrightarrow\qquad \delta S_{\mathrm{env}} \ge \ln 2 .
$$

If the environment is a heat bath at temperature $T$ and the process is reversible for the bath itself, then the heat delivered to it is $Q = T\,\delta S_{\mathrm{th},env}$ with $\delta S_{\mathrm{th},env} = \delta S_{\mathrm{env}}$ — the material and the thermodynamic entropy are the same number — so

$$
Q \ge T\ln 2 .
$$

The argument isolates the three elements that any model must supply: the initial entropy of the memory, the entropy of the erased state, and a thermal environment whose entropy is tied to the heat it receives. The framework supplies the first two from the algebra; the environment is standard thermodynamics.

### Tightness and the Role of Correlation

Two refinements are worth recording because they structure the later articles. First, the bound is **tight**, and a protocol that erases quasistatically while keeping the memory in equilibrium with the bath attains it; the excess is the entropy produced by a finite-rate protocol. Second, the bound is a statement about the **marginal** memory: if the memory is correlated with another system, the bound is modified by the correlation, and the corrected statement is the subject of the companion article *Maxwell's Demon and the Informational Sector in Biquaternionic Form*. The marginal form above is the case of vanishing correlation.

## The Two Ledgers

### The Informational Ledger

A classical bit in the informational sector is a state diagonal in a pointer basis $\{\tilde\Pi_{\mathrm{id},++}(\vec u),\tilde\Pi_{\mathrm{id},--}(\vec u)\}$:

$$
\tilde{Ϛ}_{\Psi} = p_+\,\tilde\Pi_{\mathrm{id},++}(\vec u) + p_-\,\tilde\Pi_{\mathrm{id},--}(\vec u), \qquad p_\pm \ge 0, \quad p_+ + p_- = 1 .
$$

Its Bloch vector is $\vec s_{\Psi} = (p_+ - p_-)\vec u$, of length $|\vec s_{\Psi}| = |p_+ - p_-| \le 1$, and its entropy functional is

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\right) = -p_+\log p_+ - p_-\log p_- = h(|p_+ - p_-|).
$$

The state is genuinely **classical**: it is a mixture of two orthogonal idempotents with no coherence between them, so its information content is the Shannon entropy of its pointer distribution and nothing else. The maximally ignorant bit has $p_\pm = \tfrac{1}{2}$, $\vec s_{\Psi} = 0$, and $\mathcal{S} = \ln 2$; a definite bit has $|p_+ - p_-| = 1$, $\vec s_{\Psi}$ on the sphere, and $\mathcal{S} = 0$.

### The Material Ledger

The material sector carries energy and momentum. Its four-vector is

$$
\tilde{P}_{\Phi} = iE\,e_t + \vec p_\Phi, \qquad \vec p_\Phi = p_1\vec e_x + p_2\vec e_y + p_3\vec e_z ,
$$

an element of $\mathbb{B}_{\Phi}$: an imaginary scalar component $iE$ and a real vector component. The energy is the timelike component, $E = -i\,\mathrm{Sc}(\tilde{P}_{\Phi})$, and heat is a change of it. The material ledger of a thermodynamic process is the energy account

$$
\delta E_{\mathrm{env}} = Q ,
$$

with the entropy of a bath at temperature $T$ related to the heat it receives by the Clausius relation

$$
\delta S_{\mathrm{th},env} = \frac{Q}{T} .
$$

The temperature is the conversion factor between the two ledgers: it converts energy in $\mathbb{B}_{\Phi}$ into entropy in the informational currency.

### The Sector Exchange

The two sectors' quadratic forms are exchanged by the imaginary unit. Since $i$ is central and the quaternion conjugation fixes it, $(i\tilde{Q})^{\natural} = i\tilde{Q}^{\natural}$, and therefore

$$
\langle i\tilde{Q}\rangle_{\natural} = (i\tilde{Q})\,(i\tilde{Q})^{\natural}
= (i\tilde{Q})(i\tilde{Q}^{\natural})
= i^2\,\tilde{Q}\tilde{Q}^{\natural}
= -\langle\tilde{Q}\rangle_{\natural} .
$$

That is, multiplication by $i$ maps $\mathbb{B}_{\Phi}$ to $\mathbb{B}_{\Psi}$ and reverses the sign of the biquaternion norm. The energy-momentum vector of a material body, whose biquaternion norm is non-positive, is carried by $i$ to an element of the informational sector whose biquaternion norm is non-negative — the same sign convention that makes the state space of $\mathbb{B}_{\Psi}$ the future cone of $\langle\cdot\rangle_{\natural}$. The two ledgers of the exchange are mirror images under the algebra's imaginary unit.

This is a structural statement and it should not be over-read. The factor $i$ exchanges the sectors and their quadratic forms; it does not by itself produce the conversion factor $T$, and it does not produce the value $\ln 2$ per bit. Those are thermodynamic facts about the memory and its environment, and the framework expresses them rather than deriving them. What the factor $i$ does supply is the reason the exchange is natural in this algebra: the quantity that carries the entropy and the quantity that carries the heat are the two real forms of the same complexified object.

## Erasure in Biquaternionic Form

### The Erasure Map

**Erasure** is the reset of the memory to one standard pointer state, independent of its prior state. In the sector it is the map

$$
\mathcal{E}_{\vec u} : \tilde{Ϛ}_{\Psi} \longmapsto \tilde\Pi_{\mathrm{id},++}(\vec u)\,2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}),
$$

which discards the state entirely and returns the fixed idempotent, scaled by the doubled scalar part; on the states of the sector, $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}) = 1$ and the image is $\tilde\Pi_{\mathrm{id},++}(\vec u)$ itself. Written with the trace factor the map is linear; on the Bloch ball it acts by

$$
\vec s_{\Psi} \longmapsto \vec u,
$$

a constant map, which drives every state to the same point of the sphere.

The reset is **not** the limit of the dephasing flow, and the distinction is worth drawing because the two are easily conflated. Dephasing preserves the axial component $\vec u\cdot\vec s_{\Psi}$ and converges only to the projection $\vec s_{\Psi}\mapsto(\vec u\cdot\vec s_{\Psi})\vec u$ onto the pointer diameter, so it never moves a state that points the other way; a state with $\vec s_{\Psi} = -\tfrac{1}{2}\vec u$, for instance, is fixed by full dephasing and is sent to $+\vec u$ by the reset. The reset is instead the $r'_t\to\infty$ limit of a **non-unital** contraction semigroup — the amplitude-damping, or thermalising, semigroup whose stationary state is $\tilde\Pi_{\mathrm{id},++}(\vec u)$ — and it is precisely the non-unitality, absent from dephasing, that lets it move the state off the diameter and change the axial component.

The map is linear, completely positive, trace-preserving and idempotent, but it is **not unital**: it sends the maximally mixed state to a pure state, $\mathcal{E}_{\vec u}(e_t/2) = \tilde\Pi_{\mathrm{id},++}(\vec u) \neq e_t/2$. It is therefore not a coarse-graining in the sense of the companion article, whose conditional expectations fix the maximally mixed state; it is the composition of the pointer coarse-graining with a reset, and the non-unital character is exactly what allows it to **lower** the entropy of the memory. The deficit is not created or destroyed by the map; it is exported to the environment, where it appears as the heat of the following section.

The map is **rank two**: it has a Kraus representation with two operators. In the pointer basis they are

$$
M_{\mathrm{kraus},1} = \tilde Q_{\mathrm{id},0}, \qquad M_{\mathrm{kraus},2} = f_0 f_1^{*} ,
$$

where $M_{\mathrm{kraus},1}$ is $\tilde\Pi_{\mathrm{id},++}(\vec u)$ itself and $M_{\mathrm{kraus},2}$ is its raising companion, the off-diagonal element that carries the second logical state into the first. They satisfy $\sum_a K_a^\dagger K_a = e_t$ and $\sum_a K_a\,\tilde{Ϛ}_{\Psi}\,K_a^\dagger = \tilde\Pi_{\mathrm{id},++}(\vec u)\,2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, which is $\tilde\Pi_{\mathrm{id},++}(\vec u)$ on every state. The completeness and the reset property are elementary matrix identities; they were checked explicitly in the $2\times2$ representation, where $\sum_a K_a^\dagger K_a = I$ and the image of an arbitrary state $\tilde{Ϛ}_{\Psi}$ is $\tilde\Pi_{\mathrm{id},++}$ independent of $\tilde{Ϛ}_{\Psi}$. The minimal Kraus rank of the reset channel is two.

### The Entropy Change

The entropy change of the memory is the difference between the entropies of the image and the state:

$$
\delta\mathcal{S} = \mathcal{S}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u)\right) - \mathcal{S}(\tilde{Ϛ}_{\Psi}) = 0 - \mathcal{S}(\tilde{Ϛ}_{\Psi}) = -\mathcal{S}(\tilde{Ϛ}_{\Psi}),
$$

because the erased state is pure, hence a zero divisor, hence of zero entropy. Erasure therefore removes exactly the state's entropy and nothing else. Three cases are worth isolating.

**A full bit.** For the maximally ignorant pointer state, $p_\pm = \tfrac{1}{2}$,

$$
\delta\mathcal{S} = -\ln 2 = -0.6931471806 ,
$$

using $h(0) = \ln 2$.

**A biased bit.** For a classical bit with $|\vec s_{\Psi}| = |p_+ - p_-| \ne 0$, the removal is $\delta\mathcal{S} = -h(|\vec s_{\Psi}|)$, less than a full bit.

**A superposition.** For the interior state $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(\tilde\Pi_{\mathrm{id},++}(\vec e_x) + \tilde\Pi_{\mathrm{id},++}(\vec e_y))$, with $\vec s_{\Psi} = \tfrac{1}{2}(\vec e_x+\vec e_y)$ and $|\vec s_{\Psi}| = 1/\sqrt{2}$, the functional gives $\mathcal{S} = 0.4164955307$ and erasure to any idempotent gives

$$
\delta\mathcal{S} = -0.4164955307 .
$$

The entropy removed is the state's own, whether the state is a classical mixture or a superposition; the erasure map does not care which. Note the direction: the entropy **falls**, which is the opposite of the behavior of a coarse-graining in the companion article, where the functional is monotone increasing under the map. The difference is the non-unitality. A unital trace-preserving map cannot lower the entropy of its input; a non-unital one can, and the deficit is exported to whatever the map is coupled to. Erasure is the extreme case, in which the whole entropy of the state is removed and the whole of it must appear elsewhere.

### Erasure Is Irreversible

The erasure map is a contraction with an empty spectrum: its linear part on the Bloch vector is $L = 0$, so in the language of the companion article *The Lyapunov Exponent and Information Loss in the Biquaternion Framework* the state is contracted to a point and no distinction survives. The map is not invertible — infinitely many states share the image $\tilde\Pi_{\mathrm{id},++}$ — and it is the prototype of an **irreversible** operation. A reversible operation, by contrast, is a rotor conjugation, which preserves the biquaternion norm and increases no entropy. Erasure is where the framework's reversible and irreversible classes separate, and it is the operation that carries the entire thermodynamic cost.

## The Material Cost and the Exchange Rate

### The Combined Statement

The memory is not isolated. Its entropy change is compensated by the environment, and the second law for the pair is

$$
\delta\mathcal{S}_{\mathrm{info}} + \delta\mathcal{S}_{\mathrm{env}} \ge 0 ,
$$

both entropies measured in nats. For erasure of a full bit, $\delta\mathcal{S}_{\mathrm{info}} = -\ln 2$, so

$$
\delta\mathcal{S}_{\mathrm{env}} \ge \ln 2 .
$$

Using the Clausius relation $\delta S_{\mathrm{th},env} = Q/T$, the two entropies being the same number, gives the heat delivered to the bath,

$$
Q = T\,\delta\mathcal{S}_{\mathrm{env}} \ge T\ln 2 ,
$$

which is Landauer's principle. The **exchange rate** is therefore $T$ per nat of erased information, or $T\ln 2$ per bit; the heat is the material ledger's entry corresponding to the informational ledger's debit.

For a general state the same argument gives

$$
\boxed{\;Q \ge T\,\mathcal{S}(\tilde{Ϛ}_{\Psi})\;},
$$

so the cost is the entropy functional of the erased state, read in units of $T$. The material cost is thus controlled by the biquaternion norm that controls the entropy: a state near the null cone is cheap to erase, and the maximally mixed state is the most expensive, at $T\ln 2$.

### A Worked Model

The standard model makes the exchange explicit. Take a single particle in a box of volume $V$, and let the memory record which half of the box it occupies. Erasure resets the record to one half; the implementation is an isothermal compression of the particle from volume $V$ to volume $V/2$ in contact with a bath at temperature $T$. The work done on the gas is

$$
W = -\int_{V}^{V/2} P\,dV = -T\int_V^{V/2}\frac{dV}{V} = T\ln 2 ,
$$

using the ideal-gas equation of state $P = T/V$ for a single particle and the isothermal condition. Since the internal energy of an ideal gas at fixed temperature is unchanged, the work is delivered to the bath as heat,

$$
Q = W = T\ln 2 ,
$$

and the entropy of the gas falls by $\ln 2$ while that of the bath rises by $\ln 2$. The ledger balances exactly. The integral was checked numerically: $T\ln 2 = 0.6931471806$ and the isothermal work is the same.

The exactness is special to the **degenerate** memory, and the qualification matters. The two states of the box are degenerate, so the free-energy cost of the compression is exactly $\delta F = T\ln 2$. Give the two logical states an energy separation $\epsilon$ and start the memory in maximal ignorance, and the free-energy argument shows that the *work* falls to $T\ln 2 - \epsilon/2$ — the second term being the energy the memory releases as it settles into its lower state — while the *heat* delivered to the bath is unchanged at $T\ln 2$. If the memory is instead in thermal equilibrium at temperature $T$, its entropy is no longer a full bit, and both quantities fall; the minimum **work** is then the free-energy difference, $T\log(1 + \exp(-\beta\epsilon))$, while the **heat** is $T$ times the smaller entropy, $T\left(\log(1 + \exp(-\beta\epsilon)) + \beta\epsilon\,\exp(-\beta\epsilon)/(1 + \exp(-\beta\epsilon))\right)$. The two coincide only in the degenerate limit, where both return $T\ln2$ as $\epsilon\to0$. The universal statement, and the one the framework's ledger expresses, is that the cost is $T$ per nat of entropy erased; the number of nats is the memory's own entropy, and a gap reduces it. The ideal-gas compression is used above because it is the degenerate case in which the work and the heat coincide, and it exposes the mechanical work directly.

The model also shows what the framework's sectors are doing. The gas and the bath are material, carrying energy in $\mathbb{B}_{\Phi}$; the record is informational, carrying its entropy in $\mathbb{B}_{\Psi}$; and the compression converts the informational debit into a material credit at the rate $T$.

## Reversible and Irreversible Operations

The accounting separates the operations of the framework into two classes, and the separation is the content of the exchange.

| Operation | Algebra | Entropy change | Lyapunov spectrum |
|---|---|---|---|
| Reversible gate (rotor conjugation) | $\tilde{Ϛ}_{\Psi}\mapsto\tilde u\tilde{Ϛ}_{\Psi}\tilde u^{*}$, $\tilde u\tilde u^{*}=e_t$ | $0$ | $\{0,0,0\}$ |
| Coarse-graining | conditional expectation $Ξ$ | $\ge 0$ | $\le 0$ |
| Erasure | reset to $\tilde\Pi_{\mathrm{id},++}(\vec u)$ | $-\mathcal{S}(\tilde{Ϛ}_{\Psi})$ on the memory, $+\mathcal{S}(\tilde{Ϛ}_{\Psi})$ on the environment | $-\infty$ (linear part $L=0$) |

A **reversible** operation is an isometry: it preserves the biquaternion norm, produces no entropy, and has a vanishing Lyapunov spectrum. An **irreversible** operation is a contraction: it destroys distinctions, produces entropy in the combined account, and has non-positive exponents. Erasure is the extreme case of the second class. The thermodynamic cost appears **only** in the second class, and it appears as the compensating environment entropy required by the second law. This is the operational meaning of the material–informational exchange: the informational sector's reversible operations are free, and its irreversible operations are paid for in the material sector.

It is worth stating what is not claimed. The framework does not derive the Landauer bound; the bound follows from the second law and the Clausius relation, both standard. The framework's contribution is the exact expression of the informational debit — the entropy functional of the state, a function of the biquaternion norm — and the identification of the material credit with the energy component of a material-sector four-vector. The rate $T$ is thermodynamic input.


## Finite-Dimensional Quantum Form and Cross-Checks

The classical statement of this article is the diagonal, degenerate limit of a finite-dimensional quantum bound. For a system with density operator $\tilde\rho$ on a finite-dimensional carrier, Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$ and thermal reference $\tilde\rho_\beta=e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}/Z$, a reset to a specified final state $\tilde\sigma$ costs at least
$$
W_{\mathrm{cost}}\ge F_\beta(\tilde\sigma)-F_\beta(\tilde\rho),
\qquad
F_\beta(\tilde\rho)=2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi,\mathrm{ham}})
-\beta^{-1}S(\tilde\rho),
$$
with $S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$. If the Hamiltonian is degenerate on the support of the reset, the energy terms cancel and the bound reduces to
$$
W_{\mathrm{cost}}\ge \beta^{-1}\bigl(S(\tilde\rho)-S(\tilde\sigma)\bigr).
$$
For a classical bit erased to a pure pointer state this is the familiar $\beta^{-1}\log2$. The factor $2\,\mathrm{Sc}$ is the same trace convention used in the thermal articles: on a rank-one idempotent $2\,\mathrm{Sc}(\widetilde Q_{\mathrm{id}})=1$, so the maximally mixed qubit has $S=\log2$ and the entropy-only erasure cost is $\beta^{-1}\log2$. The classical Landauer price is therefore not an independent formula; it is the special case in which the state is diagonal in a degenerate pointer basis.

**The thermal qubit check.** Take the shifted Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=\omega\widetilde Q_{\mathrm{id}}_{\mathrm{id},--}$ and $\beta\omega=\log3$, so $p_0=3/4$, $p_1=1/4$ and $S=0.562335$ nats. Erasing this thermal state to the ground state $\widetilde Q_{\mathrm{id}}_{\mathrm{id},++}$ has free-energy cost
$$
F_\beta(\widetilde Q_{\mathrm{id}}_{\mathrm{id},++})-F_\beta(\tilde\rho_\beta)
=0-\left(\frac{\omega}{4}-\beta^{-1}0.562335\right)
=0.26198\,\omega.
$$
This is lower than the entropy-only value $\beta^{-1}S=0.51198\,\omega$ by the energy $\omega/4$ released as the excited population is removed. The difference is not a violation of Landauer; it is the energy term in the free-energy bound. If the Hamiltonian is shifted to be degenerate, the cost becomes $0.51198\,\omega=\beta^{-1}S$, which is the one-bit entropy price for this non-maximally-mixed state. The two numbers agree with the quantum information-thermodynamics article and test the same partition function and trace convention.

**Coherence and the quantum cost.** For a qubit with Bloch vector $\vec s$, the von Neumann entropy is $S=h((1+|\vec s|)/2)$, and the reset cost in a degenerate Hamiltonian is $\beta^{-1}S$. A pure coherent state ($|\vec s|=1$) has zero entropy and zero minimum erasure cost; a maximally mixed state ($|\vec s|=0$) has the full $\beta^{-1}\log2$. The cost depends on the spectrum of $\tilde\rho$, not on the pointer basis in which the state is written. Coherences between energy levels contribute to the entropy in the same way as populations; dephasing without a change of spectrum is not an erasure, and it has a separate thermodynamic cost in the resource accounting. The classical formula in the main text assumes a diagonal density operator in the memory basis and a degenerate Hamiltonian; both assumptions should be stated whenever the one-bit value is quoted.

**The exchange rate with the material sector.** The material-informational exchange rate of this article is $\beta^{-1}=k_BT$ (in energy per nat, or $k_BT\log2$ per bit). The finite-dimensional quantum formula makes the rate explicit: the entropy change is in nats, the free energy in energy units, and the conversion factor is $\beta^{-1}$. The biquaternion material-sector energy is not redefined by the quantum formula; the same $\tilde H_{\Psi,\mathrm{ham}}$ and the same trace $2\,\mathrm{Sc}$ are used. The companion quantum article contains the derivation from the system-plus-bath relative entropy and the feedback bound; this section records the finite-dimensional result so that the classical ledger can be checked against it in the degenerate limit.

**What is not claimed.** The quantum bound is a lower bound on supplied work in the idealised model of a bath at fixed $\beta$ returned to equilibrium. It does not assert that every physical erasure attains the bound, does not include the finite-bath corrections, and does not replace the field-level entropy balance of the material sector. It also does not claim that a quantum memory can be erased at the entropy-only price when the Hamiltonian is nondegenerate; in that case the free-energy difference is the general statement. The classical Landauer formula is recovered only after taking the degenerate, diagonal limit, and the cross-check at $\beta\omega=\log3$ shows exactly how the energy term enters away from that limit.



## Composite Memories, Correlations and Additivity

For $N$ independent memories, each in a state with entropy $S_i$, erasing all of them to pure pointer states costs at least $\beta^{-1}\sum_i S_i$ in a degenerate Hamiltonian. For a uniform bit $S_i=\log2$, the cost is $N\beta^{-1}\log2$, which is the familiar additive Landauer price. The additivity follows from the additivity of the von Neumann entropy on product states and from the free-energy inequality applied to the joint memory; it does not require the memories to be physically separated after the reset if the reset is implemented jointly.

**Correlated memories.** If the memories are correlated, the cost is set by the entropy of the joint state, not by the sum of the marginals. For two perfectly correlated classical bits, the joint state is an equal mixture of $00$ and $11$; its marginals are uniform with entropy $\log2$ each, but the joint entropy is only $\log2$. Erasing both bits to $00$ therefore costs $\beta^{-1}\log2$, not $2\beta^{-1}\log2$. The missing $\log2$ is the correlation entropy: the joint state has only one bit of uncertainty, not two. If instead one bit is retained as side information, the cost of erasing the other conditioned on it is zero, as in the side-information formula of the quantum article; the total cost of erasing both, without retaining anything, is again $\beta^{-1}\log2$. This is the classical shadow of the conditional-entropy accounting.

**The two-qubit Gibbs example.** For the interacting two-qubit Gibbs state of the thermal article at $\beta\omega=\log3$ and $J=0$, the state is a product with entropy $2\times0.562335=1.124670$ nats. Erasing both qubits to a pure product pointer state in a degenerate Hamiltonian costs $\beta^{-1}\times1.124670$. At $J=\omega/4$ the joint entropy is $1.205618$ nats, which is larger than the product value because the coupling redistributes the probabilities; the marginals have entropy $S_1=S_2$ and are no longer the local Gibbs states. The cost of erasing the pair is the joint entropy, and it is not determined by the marginal costs alone. This example shows why the material-informational ledger must specify whether a memory is erased together with its correlations or one subsystem at a time.

**Reset to a mixed reference.** If the target of the erasure is a fixed mixed state $\tilde\sigma$ rather than a pure state, the entropy change is $S(\tilde\rho)-S(\tilde\sigma)$ in the degenerate case, and the free-energy difference in the general case. For two correlated bits reset to the maximally mixed product state, the entropy change is $\log2-2\log2=-\log2$; the free-energy bound is negative, which means the reset can extract work at the level of the bound rather than costing the full one-bit price. The physical interpretation is that the correlation was a resource; destroying it while leaving the marginals maximally mixed releases free energy. The classical one-bit formula is thus a special case both of the state and of the target.

**Composition across the material sector.** The material sector can absorb the entropy exported by several resets; the total heat delivered is the sum of the individual entropy decreases, weighted by $\beta^{-1}$. If the resets are correlated, the heat delivered is the joint entropy decrease, and the material ledger must use the joint entropy rather than summing the single-memory costs. This is the finite-dimensional statement of extensivity and subadditivity: $S(\tilde\rho_{12})\le S(\tilde\rho_1)+S(\tilde\rho_2)$, with equality for product states. The classical Ledger in the main text assumes independent bits; the correlated case is the quantum-information refinement and is treated in the companion article.


## What Is Derived and What Is Imported

**Derived from the algebra.** The representation of a classical bit as a diagonal state $\tilde{Ϛ}_{\Psi} = p_+\tilde\Pi_{\mathrm{id},++} + p_-\tilde\Pi_{\mathrm{id},--}$ and the identification of its entropy with the Shannon entropy of the pointer distribution; the erasure map, its idempotent and non-unital character, and its minimal Kraus rank two, with the completeness and reset identities checked in the $2\times2$ representation; the entropy debit $\delta\mathcal{S} = -\mathcal{S}(\tilde{Ϛ}_{\Psi})$ and its contrast with the monotonicity of a unital coarse-graining; the value $-\ln 2$ for a full bit and the superposition value $-0.4164955307$ for the interior state $\tfrac{1}{2}(\tilde\Pi_{\mathrm{id},++}(\vec e_x)+\tilde\Pi_{\mathrm{id},++}(\vec e_y))$; the energy-carrying role of the material sector; and the sector exchange $\langle i\tilde{Q}\rangle_{\natural} = -\langle\tilde{Q}\rangle_{\natural}$.

**Imported from standard thermodynamics.** Landauer's principle and its derivation from the second law; the tightness of the bound and the refinements for correlated memories; the Clausius relation and the ideal-gas isothermal work; and the ideal-gas equation of state. These are copied from the standard literature.

**Not supplied.** The framework does not produce the value $T\ln2$, does not select a physical implementation of erasure, and does not derive the temperature of the environment. It predicts no departure from the standard Landauer accounting; it reorganises that accounting into the two sectors of the algebra.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the erasure, and the projection read is the bit erased.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The informational and material sectors of the framework are the two ledgers of Landauer's principle. A classical bit is a state $\tilde{Ϛ}_{\Psi} = p_+\tilde\Pi_{\mathrm{id},++}(\vec u) + p_-\tilde\Pi_{\mathrm{id},--}(\vec u)$ of the informational sector, with entropy $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = h(|p_+ - p_-|)$ equal to the Shannon entropy of its pointer distribution. Energy and heat are carried by the material sector as the four-vector $\tilde{P}_{\Phi} = iEe_t + \vec p_\Phi$.

**Erasure** is the reset $\tilde{Ϛ}_{\Psi}\mapsto\tilde\Pi_{\mathrm{id},++}(\vec u)$, a rank-two completely positive trace-preserving map and the extreme case of the irreversible class. Its entropy debit is

$$
\delta\mathcal{S} = -\mathcal{S}(\tilde{Ϛ}_{\Psi}) \qquad (\text{a full bit: } -\ln 2),
$$

and the second law forces a compensating environment entropy $\delta\mathcal{S}_{\mathrm{env}}\ge\mathcal{S}(\tilde{Ϛ}_{\Psi})$, hence a heat

$$
\boxed{\;Q \ge T\,\mathcal{S}(\tilde{Ϛ}_{\Psi}) \qquad (\text{a full bit: } T\ln 2)\;}.
$$

The exchange rate between the sectors is $T$ per nat. The two ledgers are related by the central factor $i$, which exchanges the sectors and reverses the sign of the biquaternion norm, $\langle i\tilde{Q}\rangle_{\natural} = -\langle\tilde{Q}\rangle_{\natural}$.

Reversible operations — rotor conjugations — preserve the biquaternion norm, produce no entropy and have a vanishing Lyapunov spectrum; irreversible operations — coarse-grainings, and erasure above all — contract, produce entropy in the combined account, and are paid for in the material sector. This is the material–informational exchange: the reversible part of the informational sector is free, and the irreversible part costs $T$ per nat, at the exchange rate set by the temperature.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) subspaces |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary; exchanges the sectors |
| $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t+i\vec s_{\Psi})$ | State of the informational sector |
| $\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac{1}{2}(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac{1}{2}(e_t- i\vec u)$ | Pointer idempotents (logical states) |
| $\tilde{Ϛ}_{\Psi} = p_+\tilde\Pi_{\mathrm{id},++} + p_-\tilde\Pi_{\mathrm{id},--}$ | Classical bit (diagonal state) |
| $2\,\mathrm{Sc}(\tilde{Q}) = 2Q_t$ | Doubled scalar part, $2\,\mathrm{Sc}(e_t)=2$ |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm |
| $\langle i\tilde{Q}\rangle_{\natural} = -\langle\tilde{Q}\rangle_{\natural}$ | Sector exchange of the quadratic form |
| $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}) = h(\lvert\vec s_{\Psi}\rvert)$ | Entropy functional (nats) |
| $h(x) = -\tfrac{1+x}{2}\log\tfrac{1+x}{2} - \tfrac{1-x}{2}\log\tfrac{1-x}{2}$ | Binary entropy, bias argument: $h(0)=\ln 2$, $h(1)=0$ |
| $\mathcal{E}_{\vec u}(\tilde{Ϛ}_{\Psi}) = \tilde\Pi_{\mathrm{id},++}(\vec u)\,2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$ | Erasure map (non-unital reset) |
| $M_{\mathrm{kraus},1}, M_{\mathrm{kraus},2}$ | Kraus operators of erasure, $\sum_a K_a^\dagger K_a = e_t$ |
| $\delta\mathcal{S} = -\mathcal{S}(\tilde{Ϛ}_{\Psi})$ | Entropy debit of erasure |
| $\tilde{P}_{\Phi} = iEe_t + \vec p_\Phi$ | Material four-momentum (energy-momentum) |
| $E = -i\,\mathrm{Sc}(\tilde{P}_{\Phi})$ | Energy (timelike component) |
| $Q$, $T$ | Heat and temperature; the Boltzmann constant is one |
| $\delta S_{\mathrm{th},env} = Q/T$ | Clausius relation |
| $Q_{\min} = T\ln 2$ | Landauer cost of erasing one bit |
| $Q \ge T\,\mathcal{S}(\tilde{Ϛ}_{\Psi})$ | Landauer bound for a general state |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- R. Landauer, "Irreversibility and heat generation in the computing process," *IBM Journal of Research and Development* **5** (1961) 183–191, for the original statement of the erasure cost.
- C. H. Bennett, "The thermodynamics of computation — a review," *International Journal of Theoretical Physics* **21** (1982) 905–940, for the derivation and the logical-reversibility programme.
- C. H. Bennett, "Notes on the history of reversible computation," *IBM Journal of Research and Development* **32** (1988) 16–23, for the history of the reversible/irreversible distinction.
- D. Reeb and M. M. Wolf, "An improved Landauer principle with finite-size corrections," *New Journal of Physics* **16** (2014) 103011, for the tightness of the bound and its finite-size corrections.
- C. H. Bennett, "Demons, engines and the second law," *Scientific American* **257** (1987) 108–116, for the erasure resolution of the paradox and the physical interpretation of the bound.
- L. Szilard, "On the decrease of entropy in a thermodynamic system by the intervention of intelligent beings," *Zeitschrift für Physik* **53** (1929) 840–856, for the single-particle model of the exchange.
- H. B. Callen, *Thermodynamics and an Introduction to Thermostatistics* (Wiley, 1985), for the Clausius relation, the ideal-gas isothermal work, and the free-energy balance.
- K. Maruyama, F. Nori, and V. Vedral, "Colloquium: The physics of Maxwell's demon and information," *Reviews of Modern Physics* **81** (2009) 1–23, for the modern synthesis of erasure, measurement and feedback.
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the Kraus representation and the rank of a completely positive map.
- [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](../articles_maths/biquaternion-information-thermodynamics-erasure-work-and-the-demon.html). The proof-level algebraic statement in Part VI; this physics article is its adaptation and numerical check.
