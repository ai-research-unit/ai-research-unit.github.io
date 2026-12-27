# __Landauer's Principle and the Material–Informational Exchange in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Landauer's principle, $Q\geq T\log2$ for erasing one bit at temperature $T$, is the exchange rate between the framework's two sectors: the informational sector debits its entropy $\mathcal S(\tilde{Ϛ}_{\Psi})$ under erasure, the material sector records the compensating heat, and the temperature is the conversion factor between them.

**Symbols:** $T$ the bath temperature, $Q$ heat delivered to the bath, $W$ work; $\tilde{Ϛ}_{\Psi}$ a state of the informational sector $\mathbb B_\Psi$ (Hermitian subspace), $\vec s_{\Psi}$ its Bloch vector, $\mathcal S=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})=h(|\vec s_{\Psi}|)$ its entropy functional (nats), $\mathrm{Sc}$ the scalar part; $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$ pointer-basis projectors along axis $\vec u$, $p_\pm$ their probabilities; $\tilde P_\Phi=iEe_t+\vec p$ the energy–momentum element of the material sector $\mathbb B_\Phi$ with energy $E$ and momentum $\vec p$, the speed of light one; $\delta S_{\mathrm{info}}$, $\delta S_{\mathrm{env}}$, $\delta S_{\mathrm{th},env}$ entropy changes (nats and thermodynamic), $V$ volume, $P$ pressure, $\delta F$ free-energy change; $\mathcal E_{\vec u}$ the erasure map, $M_{\mathrm{kraus},a}$ its Kraus operators, $L$ its Bloch linear part.

## The Load-Bearing Ideas

### 1. The principle and its derivation from the second law

Before erasure the memory is maximally ignorant of its bit, entropy $\log2$ in nats; after, the bit is known, entropy zero; so the information lost is $\delta S_{\mathrm{info}}=-\log2$. Memory and environment are a closed system, $\delta S_{\mathrm{info}}+\delta S_{\mathrm{env}}\geq0$, so $\delta S_{\mathrm{env}}\geq\log2$; if the environment is a bath at $T$ and the process reversible for the bath, $Q=T\,\delta S_{\mathrm{th},env}$ with $\delta S_{\mathrm{th},env}=\,\delta S_{\mathrm{env}}$, hence $Q\geq T\log2$. The bound is tight, approached by quasistatic erasure, the deficit being the entropy produced by a finite-rate protocol; and it is a statement about the *marginal* memory — correlation with another system modifies it, and the marginal form is the case of vanishing correlation. Any model must supply three things: the initial entropy of the memory, the entropy of the erased state, and a thermal environment whose entropy is tied to the heat it receives.

### 2. The two ledgers and the sector exchange

A classical bit is a diagonal state $\tilde{Ϛ}_{\Psi}=p_+\tilde\Pi_{\mathrm{id},++}(\vec u)+p_-\tilde\Pi_{\mathrm{id},--}(\vec u)$ with $p_\pm\geq0$, $p_++p_-=1$; its Bloch vector is $\vec s_{\Psi}=(p_+-p_-)\vec u$, length $|p_+-p_-|\leq1$, and its entropy is $\mathcal S=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})=-p_+\log p_+-p_-\log p_-=h(|p_+-p_-|)$ — the Shannon entropy of the pointer distribution and nothing else, since the state is a mixture of two orthogonal idempotents with no coherence. The material ledger carries $\tilde P_\Phi=iEe_t+\vec p$, an element of $\mathbb B_\Phi$ with imaginary scalar component $iE$ and real vector part; the energy is $E=-i\,\mathrm{Sc}(\tilde P_\Phi)$, and heat is a change of it: $\delta E_{\mathrm{env}}=Q$ with the Clausius relation $\delta S_{\mathrm{th},env}=Q/T$. The temperature is the conversion factor between the ledgers. Structurally, $i$ is central and conjugation fixes it, so $(i\tilde Q)^{\natural}=i\tilde Q^{\natural}$ and $\langle i\tilde Q\rangle_{\natural}=i^{2}\tilde Q\tilde Q^{\natural}=-\langle\tilde Q\rangle_{\natural}$: multiplication by $i$ maps $\mathbb B_\Phi$ to $\mathbb B_\Psi$ and reverses the sign of the norm — but it does not by itself produce $T$ or the value $\log2$ per bit.

### 3. Erasure: a rank-two, non-unital reset

Erasure is $\mathcal E_{\vec u}:\tilde{Ϛ}_{\Psi}\mapsto\tilde\Pi_{\mathrm{id},++}(\vec u)\,2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, which discards the state and returns the fixed idempotent scaled by the doubled scalar part — on sector states $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=1$ and the image is $\tilde\Pi_{\mathrm{id},++}(\vec u)$ itself; on the Bloch vector it is the constant map $\vec s_{\Psi}\mapsto\vec u$. The reset is not the limit of the dephasing flow: dephasing preserves the axial component $\vec u\cdot\vec s_{\Psi}$ and converges to the projection, while erasure drives every state to one point of the sphere. The map is linear, completely positive, trace-preserving and idempotent but not unital — it sends the maximally mixed state to a pure state, $\mathcal E_{\vec u}(e_t/2)=\tilde\Pi_{\mathrm{id},++}(\vec u)\neq e_t/2$. It is rank two, with Kraus operators $M_{\mathrm{kraus},1}=|0\rangle_*\langle0|$ and $M_{\mathrm{kraus},2}=|0\rangle\langle1|$. Its entropy change is $\delta\mathcal S=\mathcal S(\tilde\Pi_{\mathrm{id},++}(\vec u))-\mathcal S(\tilde{Ϛ}_{\Psi})=0-\mathcal S(\tilde{Ϛ}_{\Psi})=-\mathcal S(\tilde{Ϛ}_{\Psi})$, since the erased state is pure, a zero divisor, of zero entropy. Three cases: a full bit, $p_\pm=\frac12$, gives $\delta\mathcal S=-\log2=-0.6931471806$; a biased bit gives $-h(|\vec s_{\Psi}|)$, less than a full bit; the interior superposition $\frac12(\tilde\Pi_{\mathrm{id},++}(\vec e_x)+\tilde\Pi_{\mathrm{id},++}(\vec e_y))$ with $|\vec s_{\Psi}|=1/\sqrt2$ gives $\delta\mathcal S=-0.4164955307$. The entropy removed is the state's own whether mixture or superposition; the direction is a fall, opposite to a coarse-graining's monotone rise. Erasure is irreversible with an empty spectrum: its Bloch linear part is $L=0$.

### 4. The material cost and the exchange rate

The second law for the pair, $\delta\mathcal S_{\mathrm{info}}+\delta\mathcal S_{\mathrm{env}}\geq0$ in nats, gives for a full bit $\delta\mathcal S_{\mathrm{env}}\geq\log2$; using $\delta S_{\mathrm{th},env}=Q/T$, the two entropies being the same number, gives $Q=T\,\delta\mathcal S_{\mathrm{env}}\geq T\log2$. So the exchange rate is $T$ per nat erased, or $T\log2$ per bit; the heat is the material ledger's entry for the informational ledger's debit, and for a general state $Q\geq T\,\mathcal S(\tilde{Ϛ}_{\Psi})$ — a state near the N-null cone is cheap to erase. The worked model: a single particle in a box of volume $V$ whose memory records which half it occupies; erasure is an isothermal compression, $W=-\int_V^{V/2}P\,\mathrm{d}V=-T\int_V^{V/2}\frac{\mathrm{d}V}{V}=T\log2$ with the ideal-gas law $P=T/V$; at fixed temperature the internal energy is unchanged, so $Q=W=T\log2$ and the gas's entropy falls by $\log2$ while the bath's rises by the same — the ledger balances exactly, checked numerically as $T\log2=0.6931471806$. The exactness is special to the degenerate memory: the two states are degenerate, so the free-energy cost is exactly $\delta F=T\log2$; an energy splitting would add to it.

### 5. Reversible and irreversible operations

| Operation | Algebra | Entropy change | Lyapunov spectrum |
| --- | --- | --- | --- |
| Reversible gate (rotor conjugation) | $\tilde{Ϛ}_{\Psi}\mapsto\tilde u\tilde{Ϛ}_{\Psi}\tilde u^{*}$, $\tilde u\tilde u^{*}=e_t$ | $0$ | $\{0,0,0\}$ |
| Coarse-graining | conditional expectation $Ξ$ | $\geq0$ | $\leq0$ |
| Erasure | reset to $\tilde\Pi_{\mathrm{id},++}(\vec u)$ | $-\mathcal S(\tilde{Ϛ}_{\Psi})$ on the memory, $+\mathcal S(\tilde{Ϛ}_{\Psi})$ on the environment | $-\infty$ (linear part $L=0$) |

A reversible operation is an isometry: it preserves the norm, produces no entropy and has a vanishing Lyapunov spectrum. An irreversible operation is a contraction: it destroys distinctions, produces entropy in the environment, and carries a non-positive or infinite Lyapunov rate. The separation of the two classes is the content of the exchange.

## What the Article Does Not Claim

It does not derive the Landauer bound: the bound follows from the second law and the Clausius relation, both standard. It does not produce the value $T\log2$, select a physical implementation of erasure, or derive the environment's temperature. It predicts no departure from the standard Landauer accounting, which it reorganises into the two sectors. It does not claim the factor $i$ performs the exchange: it swaps the sectors and reverses their quadratic forms, but supplies neither $T$ nor $\log2$. It does not claim the bound holds unchanged under correlation: the stated bound is the marginal one, where correlation vanishes. It does not claim the exact isothermal work is general: it is special to a degenerate memory.

## Five-Sentence Summary

1. Erasing a bit lowers the memory's entropy by $\log2$ and forces the bath's to rise by at least as much, giving $Q\geq T\log2$.
2. A classical bit is a diagonal sector state whose entropy is the Shannon entropy of its pointer distribution, while the material sector carries energy and heat.
3. Erasure is a rank-two, non-unital, idempotent reset that removes exactly the state's entropy and is not the limit of dephasing.
4. The heat delivered is $T$ per nat, $T\log2$ per bit, exhibited exactly by the isothermal compression of a single particle in a box.
5. Reversible gates are isometries with no entropy change, and irreversible operations are contractions, with erasure the extreme case.

## One-Sentence Version

Landauer's principle is the exchange rate between the framework's informational and material ledgers — erasure debits $\mathcal S(\tilde{Ϛ}_{\Psi})$, the bath credits $Q\geq T\mathcal S(\tilde{Ϛ}_{\Psi})$, and the temperature is the conversion factor.

## What This Simplification Omits

- The Kraus completeness algebra; the dephasing-versus-erasure comparison in full; the correlation refinements; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the second-law derivation with tightness; the two ledgers and the $i$ exchange; the erasure map with its rank, non-unitality and all three $\delta\mathcal S$ values; the exchange rate and the box model with $T\log2=0.6931471806$; the three-row table; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
