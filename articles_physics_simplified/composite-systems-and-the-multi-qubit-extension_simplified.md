# __Composite Systems and the Multi-Qubit Extension: The Module Route and the Algebra Route (simplified)__

----> <a href="../articles_physics/composite-systems-and-the-multi-qubit-extension.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus composes modules, not elements — the $n$-qubit state space is $S^{\otimes n}=\mathbb C^{2^{n}}$ — and that route is correct rather than a compromise: the element route closes only at $n=1$, while the algebra route that would keep a per-factor sector label exists only over $\mathbb R$, where $\mathbb B^{\otimes_{\mathbb R}n}$ has real dimension $2^{3n}$ and carries a central bit, because the partial star of one factor does not descend through the quotient that identifies the factors' central units over $\mathbb C$.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$; $S=\mathbb C^{2}$ the defining module with $\operatorname{End}(S)=\mathbb B$; $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ the one-qubit state, $\vec s_\Psi$ its Bloch vector, $\boldsymbol\sigma$ the Pauli matrices; $H$ the Hermitian form of $S$; $\Xi_{\mathrm{wfn}}\in S^{\otimes n}$ a pure $n$-qubit state, $\tilde A\in\operatorname{Herm}(M_{2^{n}}(\mathbb C))$ an observable; $\sigma_1,\dots,\sigma_n$ the per-factor involutions; $\mathsf J=i\otimes i$ the central involution; $\operatorname{sym}^{2s}(S)$ the spin-$s$ carrier; $\operatorname{Sc}$ the scalar part; $e_t=1$.

## The Load-Bearing Ideas

### 1. Two senses of composition, which agree only at $n=1$

In the element sense a state is a single element of $\mathbb B$ and two systems compose only if the algebra does; in the module sense a state is a ray of $S$ and the two systems have state space $S\otimes S$ — the module composes without the algebra composing. The two senses coincide at $n=1$ precisely because $\operatorname{End}(S)=\mathbb B$: the endomorphism algebra of the defining module is the algebra itself, so a one-qubit state as an element and as a module are the same data, the Hermitian element acting on $S$ as $\rho=\frac12(\mathrm I+\vec s_\Psi\cdot\boldsymbol\sigma)$.

### 2. The element route counts three parameters and then fifteen

One qubit: a positive Hermitian element of trace one, four dimensions of $\mathbb B_\Psi$ reduced to three by the trace constraint — the Bloch ball. Two qubits: a positive trace-one element of $M_4(\mathbb C)$, real dimension $16-1=15$; an element of $\mathbb B$ has four real parameters, and no element of anything has fifteen, so the count alone settles it. The dimension count, the absence of a degree-two algebra closed under composition, and the absence of a four-dimensional subspace holding the positive cone are the three supports of that verdict; what this article adds is the reading — the failure belongs to the element route and not to the framework.

### 3. The module route: tensor powers, and the joint algebra is a matrix algebra and nothing else

The $n$-qubit state space is $S^{\otimes n}=\mathbb C^{2^{n}}$, of complex dimension $2^{n}$ and real dimension $2^{n+1}$; the observables are the Hermitian operators on it, the Born weight of $\tilde A$ in the pure state is $\langle\Xi_{\mathrm{wfn}}\lvert\tilde A\lvert\Xi_{\mathrm{wfn}}\rangle=(H^{\otimes n})(\Xi_{\mathrm{wfn}},\tilde A\Xi_{\mathrm{wfn}})$, and the mixed states are the positive trace-one operators of real dimension $4^{n}-1$. The joint algebra has dimension $4^{n}$ over $\mathbb C$, centre $\mathbb C\mathrm I$, is simple and has no proper two-sided ideal: $M_2(\mathbb C)$ at $n=1$, $M_4(\mathbb C)$ at $n=2$, $M_8(\mathbb C)$ at $n=3$, and at no $n\ge2$ is it again a biquaternion algebra. This is what the corpus does: the higher-spin carriers are tensor powers of $S$, the spin-$s$ carrier being $\operatorname{sym}^{2s}(S)$, and nothing in its treatment of composite systems departs from the route. What the route does not supply is a name for what becomes of the material-informational split, since that split is a property of $\mathbb B$ and the route has replaced $\mathbb B$ by $M_{2^{n}}(\mathbb C)$.

### 4. The algebra route exists over the reals and dies over the complexes

It would need three items in increasing strength: a joint algebra into which $\mathbb B$ maps $n$ times; a family of commuting involutions $\sigma_j$ acting as the star on the $j$-th factor and as the identity on the others, so that the $2^{n}$ corners are joint eigenspaces; and a product respecting the labels, so that a corner is an algebra and not only a subspace. Over $\mathbb R$ the route exists: $\mathbb B^{\otimes_{\mathbb R}n}\cong(\mathbb C^{\otimes_{\mathbb R}n})\otimes_{\mathbb R}M_{2^{n}}(\mathbb C)\cong\bigoplus_{k=1}^{2^{n-1}}M_{2^{n}}(\mathbb C)$, of real dimension $2^{3n}$ — $64$ at $n=2$ and $512$ at $n=3$ — and there the two imaginary units of different factors remain distinct, so the partial star is well defined. Over $\mathbb C$ the route dies at the second item: the complex tensor product is the quotient identifying the central units of the factors, $i\otimes e_t=e_t\otimes i$ for a pair and the corresponding relations for $n$ factors, and the partial star does not respect those relations, so it does not descend and there is no label. A reader who wants the route must take the real tensor product, accept an algebra of twice the size, and accept the central bit that comes with it.

### 5. The routes agree on observables, and what the algebra route would buy

Over $\mathbb C$, the decomposable tensors all of whose factors lie in $\mathbb B_\Psi$ number $4^{n}$ and their real span is exactly $\operatorname{Herm}(M_{2^{n}}(\mathbb C))$, of real dimension $4^{n}$ — the whole Hermitian part — and the anticorner with an odd number of material factors spans the anti-Hermitian part. So the observables of the joint system are generated by the informational observables of the factors with no remainder, and the module route's observable space and the algebra route's are the same space; the difference is not in what can be measured but in whether a measurement can be labelled as informational on one factor and material on another. The label is what the algebra route would add, and it would pay with the central bit: $\mathsf J=i\otimes i$ with its two central idempotents, discarded as a structure when passing from $\mathbb R$ to $\mathbb C$, which keeps only its value $-1$. The cost is not a cost in physics — doubling the algebra doubles every operator's parameter count, and the extra parameters are not observable, being the two summands of which one is selected, and nothing in the framework selects it. Not claimed: no physics changes, the predictions at one system being untouched and at $n$ systems already those of the tensor product; the module route is not a retreat; the algebra route is not refuted in general, only the claim that it can be had over $\mathbb C$ with labels intact; and the central bit is not identified with a physical charge. The module route keeps the states, observables, weights, dynamics and entanglement measures at every $n$ — concurrence, reductions, Bell basis, teleportation, entropy — and loses the element reading of a state and the per-factor label; there is no $n$-qubit state that is a single biquaternion at any $n\ge2$, since a pair holds four complex amplitudes, two biquaternions' worth of data with a different product.

## Five-Sentence Summary

1. Composition has two senses — element and module — which coincide only at $n=1$ because $\operatorname{End}(S)=\mathbb B$.
2. The element route gives three parameters at one qubit and fifteen at two, and no element has fifteen.
3. The module route gives $S^{\otimes n}=\mathbb C^{2^{n}}$, whose joint algebra is $M_{2^{n}}(\mathbb C)$ and never again a biquaternion algebra.
4. The algebra route keeps per-factor labels only over $\mathbb R$, where the real tensor product has dimension $2^{3n}$ and carries a central bit, and fails over $\mathbb C$ at the label step.
5. Both routes share the same observables, $\operatorname{Herm}(M_{2^{n}}(\mathbb C))=\operatorname{span}_{\mathbb R}(\mathbb B_\Psi^{\otimes n})$, so what is lost is the label and the element reading, not the physics.

## One-Sentence Version

Composition is done on modules because the element route closes at one qubit and the sector-labelled algebra route survives only over the reals, while the observables of the two routes coincide exactly, so the difference is a matter of labels and not of predictions.

## What This Simplification Omits

- The introduction's framing and section map; the proof that the Hermitian span is the whole Hermitian part; the "names" section's discussion of the duo-complex bridge; the notation table and the further-reading list.

Kept: the claim; the symbol list; the two senses; the element-route count; the module route with its dimensions and joint algebra; the algebra route over $\mathbb R$ and its failure over $\mathbb C$; the observable agreement; and the not-claimed scope.
