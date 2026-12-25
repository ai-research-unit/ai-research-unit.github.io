# __Coarse-Graining and the Biquaternion Entropy Functional (simplified)__

----> <a href="../articles_physics/coarse-graining-and-the-biquaternion-entropy-functional.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The entropy functional of the informational sector $\mathbb{B}_{\Psi}$, $\mathcal{S}(\tilde{Ϛ}_{\Psi})=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ (twice the scalar part of the state times its logarithm, $\tilde{Ϛ}_{\Psi}$ the density), depends on the state only through its biquaternion norm — $\mathcal{S}=h\bigl(\sqrt{1-4\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\bigr)$, with $h$ the binary entropy function — so that zero entropy and the zero-divisor cone are the same locus, and a coarse-graining, being a conditional expectation (a unital completely positive idempotent map), can only increase that entropy, never decrease it.

## The Load-Bearing Ideas

### 1. The state space, and the biquaternion norm as depth inside the cone

A state is $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})\in\mathbb{B}_{\Psi}$ with $\vec s_{\Psi}=r_1\vec e_x+r_2\vec e_y+r_3\vec e_z\in\mathbb{R}^{3}$ the Bloch vector ($e_t$ the algebra's unit); its scalar part is real, its vector part purely imaginary, and $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=1$. Positivity is exactly the closed unit ball, $\tilde{Ϛ}_{\Psi}\ge0\Leftrightarrow\lvert\vec s_{\Psi}\rvert\le1$, so the states form the Bloch ball, whose boundary sphere is the pure states, the idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t- i\vec u)$, $\lvert\vec u\rvert=1$, $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$, with $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$.

The biquaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath}Q_{\imath}^{2}$ evaluates on a state to a scalar multiple of the identity:

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14\bigl(1-\lvert\vec s_{\Psi}\rvert^{2}\bigr)e_t .
$$

This single identity carries the geometry: the norm is positive inside the ball, zero on its boundary and negative outside, so the state space is exactly the unit-weight slice of the future cone, and its boundary is the zero-divisor cone — the pure states are the elements of $\mathbb{B}_{\Psi}$ that fail to be invertible. The norm measures how far inside the cone a state lies, and its vanishing is the algebraic statement of purity. Three numbers coincide: the norm, the deviation from idempotency $\tilde{Ϛ}_{\Psi}^{2}-\tilde{Ϛ}_{\Psi}=\tfrac14(\lvert\vec s_{\Psi}\rvert^{2}-1)e_t$, and the purity $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^{2})=\tfrac12(1+\lvert\vec s_{\Psi}\rvert^{2})$, all being readings of $\lvert\vec s_{\Psi}\rvert^{2}$.

### 2. The entropy functional: built from the algebra's own logarithm, and singular exactly at purity

The logarithm exists exactly on the invertibles $\mathbb{B}^{\times}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}\neq0\}$ and on no larger set — the polar decomposition $\tilde Q=R\exp(\Theta\vec u)$, $R=\sqrt{\langle\tilde Q\rangle_{\natural}}$, failing precisely at zero norm — and it is not unique, its fibre being all $L$ with $\exp L=\tilde Q$; for a positive state the spectral branch is the one that makes the entropy real. Hence a state in the ball's interior has $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})e_t\neq0$ and a logarithm, while a pure state has zero norm, is a zero divisor, has no logarithm, and the entropy is defined there only by continuity. The locus where the functional is analytically singular is exactly the locus of purity — the geometric content of the whole subject.

In its own basis, with $\vec u_s=\vec s_{\Psi}/\lvert\vec s_{\Psi}\rvert$,

$$
\tilde{Ϛ}_{\Psi}=\eta_{+}\tilde\Pi_{\mathrm{id},++}(\vec u_s)+\eta_{-}\tilde\Pi_{\mathrm{id},--}(\vec u_s),\qquad \eta_{\pm}=\tfrac12(1\pm\lvert\vec s_{\Psi}\rvert),
$$

the classical probabilities of the two pointer outcomes, non-negative and summing to one; $\log\tilde{Ϛ}_{\Psi}=(\log\eta_{+})\tilde\Pi_{\mathrm{id},++}+(\log\eta_{-})\tilde\Pi_{\mathrm{id},--}$ is the principal branch, and with $\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++})=\tfrac12,\quad \mathrm{Sc}(\tilde\Pi_{\mathrm{id},--})=\tfrac12$,

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi})=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})=-\eta_{+}\log\eta_{+}-\eta_{-}\log\eta_{-}=h(\lvert\vec s_{\Psi}\rvert),\qquad h(r_x)=-\tfrac{1+r_x}{2}\log\tfrac{1+r_x}{2}-\tfrac{1-r_x}{2}\log\tfrac{1-r_x}{2},
$$

with $h(0)=\log2$ and $h(1)=0$. A real number, computed from the algebra's product, logarithm and trace — the classical Shannon entropy of the two-outcome distribution. Checked on the interior superposition $\tilde{Ϛ}_{\Psi}=\tfrac12(\tilde\Pi_{\mathrm{id},++}(\vec e_x)+\tilde\Pi_{\mathrm{id},++}(\vec e_y))$, where $\lvert\vec s_{\Psi}\rvert=1/\sqrt2$ and both routes give

$$
\mathcal{S}=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})=0.4164955307\ldots,
$$

matching $h(1/\sqrt2)$ to machine precision.

Three elemental properties: the range $0\le\mathcal{S}\le\log2$, lower bound exactly on the pure states and upper exactly at $\tilde{Ϛ}_{\Psi}=\tfrac12e_t$ ($\eta_{\pm}=\tfrac12$); symmetry under $\eta_{+}\leftrightarrow\eta_{-}$, i.e. $\vec s_{\Psi}\mapsto-\vec s_{\Psi}$, and invariance under every rotation of the ball, being a function of the radius; and concavity, $\mathcal{S}(p\tilde{Ϛ}_{\Psi,1}+(1-p)\tilde{Ϛ}_{\Psi,2})\ge p\mathcal{S}(\tilde{Ϛ}_{\Psi,1})+(1-p)\mathcal{S}(\tilde{Ϛ}_{\Psi,2})$ — a mixture is never less entropic than the average of its constituents, the elementary second law for the sector. The comparison is against the average, not each constituent: mixing the maximally mixed state equally with a pure state gives $\mathcal{S}=h(\tfrac12)=0.5623351$, below the $\log2=0.6931472$ of the maximally mixed state alone. The functional is in nats; the thermodynamic entropy is the same number, the unit a convention of thermodynamics and not of the algebra.

### 3. The central identity: entropy is a function of the biquaternion norm

Inverting the norm identity gives $\lvert\vec s_{\Psi}\rvert=\sqrt{1-4\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}$, and substituting,

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi})=h\Bigl(\sqrt{1-4\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\Bigr).
$$

The entropy of a state is a function of its biquaternion norm and of nothing else — the norm is the quantitatively meaningful invariant, the entropy a monotone reparametrisation of it. Three consequences: zero entropy is the zero-divisor cone ($\mathcal{S}=0\Leftrightarrow\lvert\vec s_{\Psi}\rvert=1\Leftrightarrow\langle\cdot\rangle_{\natural}=0$, the pure states being informationless because non-invertible); the entropy strictly increases with the norm on the positive cone, from zero at the boundary to $\log2$ at the centre where $\langle\cdot\rangle_{\natural}$ reaches $\tfrac14e_t$, with $\partial\mathcal{S}/\partial\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=2\,\mathrm{artanh}\lvert\vec s_{\Psi}\rvert/\lvert\vec s_{\Psi}\rvert>0$; and it is invariant under every operation preserving the norm, in particular rotor conjugation. The same holds for a coarse-grained state, since that is a state — which is what makes the coarse-grained entropy tractable: the second law reduces to a statement about the norm of the image.

### 4. A coarse-graining is a conditional expectation

A coarse-graining is a map $\Xi:\mathbb{B}_{\Psi}\to\mathbb{B}_{\Psi}$ with four conditions, each operational: linearity (a coarse-graining of a mixture is the mixture of coarse-grainings, the description acting on the preparation); complete positivity (positivity preserved jointly with any reference system, which distinguishes a physical operation); preservation of the scalar part, $2\,\mathrm{Sc}(\Xi(\tilde{Ϛ}_{\Psi}))=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, equivalently $\Xi^{*}(e_t)=e_t$, so a state goes to a state; and idempotency and unitality, $\Xi\circ\Xi=\Xi$ (discarding a distinction twice is discarding it once) and $\Xi(e_t)=e_t$ (the maximally mixed state is already as coarse as possible).

Such a map is a conditional expectation: it projects the state space onto the states of a commutative subalgebra — the quantities the description retains. For a single qubit the commutative subalgebras are two-dimensional, generated by a pair of orthogonal idempotents, and the expectation onto the one generated by $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$ is the fully dephasing map

$$
\Xi_{\vec u}(\tilde{Ϛ}_{\Psi})=\tilde\Pi_{\mathrm{id},++}(\vec u)\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},++}(\vec u)+\tilde\Pi_{\mathrm{id},--}(\vec u)\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},--}(\vec u),
$$

which on the Bloch vector acts by $\vec s_{\Psi}\mapsto(\vec u\cdot\vec s_{\Psi})\vec u$, annihilating the transverse component and retaining the axial one; the image is the diameter of the ball along $\vec u$, the classical bit retained.

The binary limitation must be said plainly: a coarse-graining of a single qubit is binary, for an algebraic reason and not a shortcoming — $\mathbb{B}_{\Psi}$ has only two orthogonal idempotents at a time, so a commutative subalgebra of $\mathbb{B}$ is at most two-dimensional and an expectation retains at most one classical bit. A partition into three or more basis operators is not a conditional expectation of $\mathbb{B}$ and has no image in the sector; it requires $\mathbb{B}^{\otimes n}$. What the single-qubit framework supplies is the *mechanism* — the conditional expectation, its idempotency, its contraction of the ball — and that is what the entropy functional needs.

The coarse-grained entropy is the functional on the image, and for $\Xi_{\vec u}$ the image has eigenvalues $p_{\pm}=\tfrac12(1\pm\vec u\cdot\vec s_{\Psi})$, so

$$
\mathcal{S}_{\mathrm{cg}}[\tilde{Ϛ}_{\Psi};\Xi_{\vec u}]=-p_{+}\log p_{+}-p_{-}\log p_{-}=h(\lvert\vec u\cdot\vec s_{\Psi}\rvert),
$$

the entropy of the classical record, depending on the retained component alone.

### 5. A partial trace is not a conditional expectation

The map of item 4 is one of two kinds of coarse-graining. The second forgets a tensor factor: on a chain of $N$ modes, $\tilde{Ϛ}_{<m}=\mathrm{tr}_{>m}\tilde{Ϛ}$ with $\mathrm{tr}_{>m}(\mathrm{I}^{\otimes N})=2^{N-m}\mathrm{I}^{\otimes m}$. It differs in three of the four conditions — not idempotent, since the second application reduces a different factor; not unital, since the identity is multiplied by the discarded dimension; and not commutative in its image, which is a full matrix algebra rather than a commutative one. The consequence is a scoping of the second law, whose first step is the Kadison–Schwarz inequality and therefore needs $\Xi(e_t)=e_t$: no monotonicity follows for a reduction in either direction. The singlet goes from $\mathcal{S}=0$ to $\log 2=0.6931$; $\lvert0\rangle\langle0\rvert\otimes\tfrac12\mathrm{I}$ goes from $\log 2$ to $0$. A reduction discards the ledger along with the system, which is why a non-unital map that lowers entropy is called *refrigeration*, and why the Wilsonian step needs a second law of its own, in relative entropy.

### 6. Monotonicity: the contraction plus the monotone radius

Coarse-graining cannot decrease the entropy, and the proof has two standard steps. First, a unital completely positive map preserving the scalar part is a contraction of the Bloch ball — the Kadison–Schwarz inequality $\Xi(\tilde Q)^{2}\le\Xi(\tilde Q^{2})$ gives, on taking twice the scalar part and using the preservation,

$$
2\,\mathrm{Sc}(\Xi(\tilde Q)^{2})\le2\,\mathrm{Sc}(\Xi(\tilde Q^{2}))=2\,\mathrm{Sc}(\tilde Q^{2}),
$$

which at $\tilde Q=\tilde{Ϛ}_{\Psi}$ is the purity inequality, and by the purity formula exactly $\lvert\vec s_{\Psi,\Xi}\rvert\le\lvert\vec s_{\Psi}\rvert$: the map does not push a state outward (equivalently it is a contraction in the trace distance, half the Euclidean distance between Bloch vectors for a qubit). Second, $h$ is decreasing on $[0,1]$. Composing,

$$
\mathcal{S}(\Xi(\tilde{Ϛ}_{\Psi}))=h(\lvert\vec s_{\Psi,\Xi}\rvert)\ge h(\lvert\vec s_{\Psi}\rvert)=\mathcal{S}(\tilde{Ϛ}_{\Psi}).
$$

The inequality is strict unless the state already lies in the image of $\Xi$, so a genuine coarse-graining strictly increases the entropy of every state outside it.

Unitality matters: a completely positive map preserving the scalar part but not unital can *lower* the entropy — that is refrigeration, exporting entropy to an environment, and it is not a coarse-graining in this sense, which keeps no ledger of what it exported.

The dephasing family interpolates between the identity and the coarse-graining: at strength $p\in[0,1]$ along $\vec u$, $\vec s_{\Psi}\mapsto(1-p)\vec s_{\Psi}+p(\vec u\cdot\vec s_{\Psi})\vec u$, so $\lvert\vec s_{\Psi,\mathrm{cg}}\rvert^{2}=(\vec u\cdot\vec s_{\Psi})^{2}+(1-p)^{2}(\lvert\vec s_{\Psi}\rvert^{2}-(\vec u\cdot\vec s_{\Psi})^{2})\le\lvert\vec s_{\Psi}\rvert^{2}$, with equality only at $p=0$ or for states already on the axis; the entropy increases monotonically with $p$, from $\mathcal{S}(\tilde{Ϛ}_{\Psi})$ to $h(\lvert\vec u\cdot\vec s_{\Psi}\rvert)$, maximised over the axis by $\vec u\perp\vec s_{\Psi}$, which returns $\log2$. In continuous time, with $\Gamma$ a decay per unit material length $r'_t=t'$ ($t'$ the time, so that $\Gamma$ is a decay per unit length), $s(r'_t)=\sqrt{s_\parallel^{2}+s_\perp(r'_t)^{2}}$, $s_\perp(r'_t)=\exp(-\Gamma r'_t)s_\perp(0)$,

$$
\frac{d}{dr'_t}\mathcal{S}(\tilde{Ϛ}_{\Psi}(r'_t))=-\frac{ds}{dr'_t}\mathrm{artanh}\,s=\Gamma\frac{s_\perp(r'_t)^{2}}{s(r'_t)}\mathrm{artanh}\,s(r'_t)\ge0,
$$

supported by the instantaneous transverse component — the initial component alone overstates the rate at every $r'_t>0$. The decisive check uses $\vec s_{\Psi}=(0.3,0.4,0.5)$, $\vec u=\vec e_z$, $\Gamma=0.7$, so $s_\parallel=0.5$, $s_\perp(0)=0.5$: at $r'_t=1$ the finite-difference derivative is $0.0487233141$, matching $\Gamma s_\perp(r'_t)^{2}\mathrm{artanh}\,s(r'_t)/s(r'_t)=0.0487233141$, whereas using $s_\perp(0)$ gives $0.1975827817$. On the earlier superposition with $\vec u=\vec e_z$ the axial part vanishes, $s_\perp=s$, and at $r'_t=0$ the rate is $\Gamma r\,\mathrm{artanh}\,r=0.4362576681$ — that case cannot separate the two interpretations, which is why the state with $s_\parallel\neq0$ is decisive. The rate vanishes when the transverse component vanishes and at the maximally mixed state, and diverges on the boundary sphere off the pointer axis — where $\mathrm{artanh}\,s$ blows up while the transverse component stays positive: a nearly pure state nearly orthogonal to the axis has the most information left to lose and loses it fastest, so the rate is unbounded above over the ball with no finite maximum.

### 7. Fine and coarse: Liouville, and why the pair is needed

Reversible flow preserves the fine-grained entropy. A reversible evolution is a rotor conjugation $\tilde{Ϛ}_{\Psi}(r'_t)=\tilde Q(r'_t)\tilde{Ϛ}_{\Psi}(0)\tilde Q(r'_t)^{*}$ with $\tilde Q\tilde Q^{*}=e_t$; it rotates the Bloch vector without changing its length, so $\mathcal{S}$ and the biquaternion norm are invariant — the biquaternion form of Liouville's theorem, the fine-grained description carrying a constant amount of information that the flow merely permutes.

Coarse-graining produces the increase. Applying a fixed $\Xi$ to the reversible flow gives $\mathcal{S}_{\mathrm{cg}}(r'_t)\ge\mathcal{S}(\tilde{Ϛ}_{\Psi}(0))$ at every instant, but it need not grow: the rotor can carry the transverse component onto the axis and back, so the coarse-grained entropy oscillates with no trend, and a single application raises it once and then leaves it fixed ($\Xi$ idempotent). Neither a reversible flow nor a fixed coarse-graining produces a monotone increase alone; what does is a one-parameter family of contractions applied along the flow — the dephasing semigroup being the canonical example, and for it the entropy rises monotonically. Both are needed for the inequality to bite, and the second law of the sector is a statement about the pair, exactly the classical structure of the Gibbs and Boltzmann entropies in the algebra's own instruments. Quantitatively, the fine-grained value is the conserved reference, the rate is as above, and the total production over infinite time is $h(\lvert\vec u\cdot\vec s_{\Psi}(0)\rvert)-h(\lvert\vec s_{\Psi}(0)\rvert)$, the retained bit's entropy less the state's.

Why the fine-grained value is the right reference: for a preparation $\tilde{Ϛ}_{\Psi}=\sum_a w_a\tilde Q_{\mathrm{id}}(\vec u_a)$ with weights $w_a$, the standard theorem gives $\mathcal{S}(\tilde{Ϛ}_{\Psi})\le H(w)=-\sum_a w_a\log w_a$, with equality exactly for the spectral ensemble — so the fine-grained entropy is the minimum over preparations, the least coarse description the state admits. Verified on the three-point ensemble $w=(0.5,0.3,0.2)$, $\vec u=(\vec e_x,\vec e_y,-\vec e_z)$: $\lvert\vec s_{\Psi}\rvert=0.6164414$, $\mathcal{S}=0.4887927$, $H=1.0296530$. Merging the first two into one basis operator of weight $0.8$ gives the ensemble $\{\vec e_x,\vec e_y\}\mid\{-\vec e_z\}$ assembling a *different* state, radius $\sqrt{0.68}=0.8246211$ and entropy $0.2971592$, against which the merged $H=0.5004024>0.2971592$ — merging lowers $H$ (from $1.0296530$ to $0.5004024$) and moves the assembled state outward, so both ends change; the bound holds at either level, and what it does not license is reading the merged $H$ against the entropy of the unmerged state.

## What the Article Does Not Claim

- It does not claim a quantum entropy: the treatment is classical, the entropy the Shannon entropy of a coarse description; $\mathcal{S}$ coincides numerically on the matrix representative with the von Neumann entropy of that $2\times2$ density matrix, and the reader should not be misled by the coincidence — that entropy and the entropies of POVMs and entanglement belong elsewhere in the corpus.
- It does not select which coarse-graining is physically realised: the pointer axis $\vec u$ is an input to the conditional expectation, not an output of it.
- It does not derive a dynamics for the environment, and therefore does not derive the rate $\Gamma$.
- It does not support a partition into more than two basis operators on a single qubit.
- It predicts no departure from the classical entropy accounting it reformulates.

## Five-Sentence Summary

1. The states of $\mathbb{B}_{\Psi}$ are the Bloch ball, and the biquaternion norm $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})e_t$ measures depth inside its future cone, vanishing exactly on the zero divisors.
2. The entropy functional $-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ equals $h(\lvert\vec s_{\Psi}\rvert)$, the binary entropy of the two pointer probabilities, exists only in the ball's interior and is singular exactly at purity.
3. It is a function of the biquaternion norm and nothing else, so zero entropy and the zero-divisor cone coincide and the entropy increases strictly with depth.
4. A coarse-graining is a conditional expectation — the dephasing map retaining one classical bit, binary because a commutative subalgebra of $\mathbb{B}$ is at most two-dimensional — and its entropy $h(\lvert\vec u\cdot\vec s_{\Psi}\rvert)$ never falls below the state's, while a partial trace over a tensor factor is the other kind of forgetting, not unital and therefore covered by no such law: it takes the singlet from $0$ to $\log 2$ and $\lvert0\rangle\langle0\rvert\otimes\tfrac12\mathrm{I}$ from $\log 2$ to $0$.
5. Reversible flow conserves the fine-grained entropy while a family of contractions along it produces the monotone increase, with rate $\Gamma s_\perp^{2}\mathrm{artanh}\,s/s$ and total production $h(\lvert\vec u\cdot\vec s_{\Psi}(0)\rvert)-h(\lvert\vec s_{\Psi}(0)\rvert)$.

## One-Sentence Version

The biquaternion entropy functional is a monotone reparametrisation of the state's biquaternion norm — vanishing on the zero-divisor cone and maximal at the centre — and coarse-graining, being a conditional expectation that contracts the Bloch ball, can only increase it.

## What This Simplification Omits

- The introduction's conventions and its warnings about quantum entropy, the derivation of the spectral logarithm's branch, the detailed contraction-in-trace-distance argument, the full preparations section beyond its theorem and check, and the summary, notation table and further reading.

Kept: the state space and norm identity; the logarithm's domain and the purity singularity; the spectral evaluation with its $0.4164955307$ check and the range, symmetry and concavity with the $0.5623351$/$0.6931472$ comparison; the central identity and its three consequences; the four conditions, the dephasing map and the binary limitation; the reduction against the conditional expectation with its two counterexamples and the unitality premise of the second law; the Kadison–Schwarz contraction, the dephasing rate with all its numbers, and its divergence; the Liouville stricture and the pair-needed-for-the-second-law point; the minimum-ensemble theorem with both ensemble checks; and every "not supplied" qualification.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
