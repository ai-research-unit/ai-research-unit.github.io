# __Quantum Physics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/quantum-physics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Quantum physics is already in the biquaternion algebra: the states and observables of a qubit are exactly the Hermitian elements of $\mathbb{B}_{\Psi}$, the Born rule is the normalised Hermitian form rather than a separate postulate, and the Bloch ball is the slice of the future light cone of the biquaternion norm — so the cut of the star, not an added structure, is what separates quantum physics from its symmetry generators.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra; $\mathbb{B}_{\Psi}$ the Hermitian sector (elements fixed by ${}^{*}$), $\mathbb{B}_{\Phi}$ the anti-Hermitian sector, $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$; $\tilde Q_\Psi=q_te_t+i\vec Q_\Psi$ an element of $\mathbb{B}_{\Psi}$ with real scalar part $q_t$ and real vector $\vec Q_\Psi$; $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi$; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t- i\vec u)$ the idempotents, $\vec u$ a unit pure real quaternion; $\langle\cdot,\cdot\rangle_{*}=\mathrm{Sc}(\cdot\,\cdot^{*})$ the Hermitian form; $\langle\cdot\rangle_{\natural}=\cdot\,\cdot^{\natural}$ the biquaternion norm; $\eta_\pm$ eigenvalues; $p_\pm$ outcome probabilities; $\vec u_\Psi=\vec Q_\Psi/|\vec Q_\Psi|$ the measurement direction; $\mathsf M_2$ the matrix isomorphism with $\vec e_{\imath}\mapsto-i\sigma_{\imath}$; $\mathrm{Sc}_2$ the partial scalar part; $\mathrm{U}(2)$ the $*$-unitary group, $SU(2)$ its unit-quaternion subgroup, $SO(3)$ its action on the Bloch sphere; $S\cong\mathbb{C}^2$ the state module on which the elements act, its basis the two amplitudes of the usual representation.

## The Load-Bearing Ideas

### 1. Two forms, and the states they define

On $\mathbb{B}_{\Psi}$ the four general forms pair off, leaving two:

| form | expression on $\mathbb{B}_{\Psi}$ | inertia |
| --- | --- | --- |
| Hermitian form, equal to the plain bilinear form | $\langle\tilde Q_{\Psi,1},\tilde Q_{\Psi,2}\rangle_{*}=q_{t,1}q_{t,2}+\vec Q_{\Psi,1}\cdot\vec Q_{\Psi,2}$ | $(4,0)$, Euclidean |
| biquaternion norm, and its polarisation | $\langle\tilde Q_\Psi\rangle_{\natural}=q_t^2-\lvert\vec Q_\Psi\rvert^2$ and $q_{t,1}q_{t,2}-\vec Q_{\Psi,1}\cdot\vec Q_{\Psi,2}$ | $(1,3)$, Lorentzian |

The Hermitian form is the inner product on the space of operators, the analogue of the Hilbert–Schmidt product and the form the Born rule uses; the biquaternion norm is the Lorentzian form whose future light cone carries the states, its nonzero cone elements being the zero divisors of $\mathbb{B}$ that lie in $\mathbb{B}_{\Psi}$. The norm is a quadratic form and the second line is its bilinear form, not a third object.

### 2. Pure states are idempotents, mixed states are the Bloch ball

The rank-one projections in $\mathbb{B}_{\Psi}$ are the idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t- i\vec u)$ with $|\vec u|=1$: Hermitian, idempotent, of scalar part $\frac12$, complementary ($\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ and the cross-products vanish), and zero divisors, $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$. Under $\mathsf M_2$, with $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, the idempotent becomes $\frac12(I+\vec u\cdot\vec\sigma)$, the Bloch density matrix of the spin-up state along $\vec u$, reducing to $\operatorname{diag}(1,0)$ on the axis; so the pure states are the sphere $S^2$. A general state is $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ with positivity $|\vec s_\Psi|^2\le1$, its eigenvalues $\eta_\pm=(1\pm|\vec s_\Psi|)/2$ non-negative exactly then; it is pure iff $|\vec s_\Psi|=1$ (iff it is idempotent), mixed if $|\vec s_\Psi|<1$, and maximally mixed at $\vec s_\Psi=0$. The structural observation is the boxed identity $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=\frac14(1-|\vec s_\Psi|^2)e_t$: the Bloch ball is the intersection of the affine hyperplane $\{\mathrm{Sc}=\frac12\}$ with the future light cone of the biquaternion norm, whose boundary — the pure states — is the set of zero divisors. So states are the positive cone elements of $\mathbb{B}_{\Psi}$ of unit weight, and the geometry is forced by the algebra rather than chosen.

### 3. The Born rule is the normalised Hermitian form

For $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ and $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ the expectation value is $\langle\tilde H_\Psi\rangle_{\tilde{Ϛ}_\Psi,*}=\frac{\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde H_\Psi^{*})}{\mathrm{Sc}(\tilde{Ϛ}_\Psi)}=h_t+\vec s_\Psi\cdot\vec h_\Psi$, the cross term contributing only its scalar part. The two outcomes of a projective measurement are $\eta_\pm=h_t\pm|\vec h_\Psi|$ with $p_\pm=\frac12(1\pm\vec u_\Psi\cdot\vec s_\Psi)$, depending only on the angle between measurement direction and Bloch vector. After outcome $+$ the von Neumann–Lüders update $\tilde{Ϛ}_{\Psi,\mathrm{out}}=\frac{\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}}{2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_\Psi^{*})}$ collapses to $\tilde\Pi_{\mathrm{id},++}(\vec u_\Psi)$, because a rank-one projection satisfies $PRP=(\operatorname{tr}PR)P$ in $M_2(\mathbb{C})$. The weight $\frac12$ is forced, not conventional: writing $\tilde Q_{\mathrm{id}}=\alpha(e_t+i\vec u)$ gives $\tilde Q_{\mathrm{id}}^2=2\alpha^2\tilde Q_{\mathrm{id}}$, so idempotency forces $\alpha=\frac12$, while $\alpha=1$ gives twice a projection and not a projection. The Born weight is a ratio of two scalar parts, $p=\frac{\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde H_\Psi^{*})}{\mathrm{Sc}(\tilde{Ϛ}_\Psi)}$, the star being inert on Hermitian arguments, and what the algebra does not supply is the reading of that number as a frequency: the structure is forced, the empirical link is the postulate, as in the standard formalism; the factor $2$ the matrix image carries cancels in the ratio, since the trace belongs to the image alone.

### 4. Dynamics is rotor conjugation, and symmetries split the algebra

A pure state $\tilde Q_{\mathrm{id}}=\frac12(e_t+i\vec u)$ evolves by conjugation with a one-parameter group of $*$-unitary elements, which is the Schrödinger picture for the rotor and the von Neumann equation for a general state. The $*$-unitary group $\mathrm U(2)$ acts by $\tilde{Ϛ}_\Psi\mapsto\tilde Q\tilde{Ϛ}_\Psi\tilde Q^{*}$, preserving the Hermitian property and the scalar part, hence mapping states to states and observables to observables; the unit quaternions form $SU(2)\subset\mathrm U(2)$, whose action rotates the Bloch vector, giving $SO(3)$ on the sphere. The Lie algebra of the group is $\mathbb{B}_{\Phi}$ — the anti-Hermitian sector — under the commutator, so the exponential map sends generators to $*$-unitary biquaternions; $\mathbb{B}_{\Phi}$ is a Lie algebra but not a subalgebra of $\mathbb{B}$. This is the division of labour: $\mathbb{B}_{\Psi}$ carries states and observables, $\mathbb{B}_{\Phi}$ carries the generators of symmetry.

### 5. The ten-item checklist is met, with one open question

State space (positive elements with $2\mathrm{Sc}=1$), observables (Hermitian elements with idempotents as eigenprojectors), Born rule (the normalised Hermitian form, a consequence rather than a postulate), dynamics (rotor conjugation), measurement rule (form for probability, two-sided operation for update, the reversible–irreversible distinction being $*$-unitary against idempotent), symmetry group ($\mathrm U(2)$ with $SU(2)$ spins and $SO(3)$ on the sphere), relativistic extension (the Lorentz group through $SL(2,\mathbb{C})$, with $\mathbb{B}_{\Phi}$ carrying four-vectors), classical limit (the classical spin vector for the qubit), and interpretation (algebraic: the quantum structure follows from the algebra). Composition is the one item the algebra answers in two parts: two qubits give $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$, the total star descends and its fixed space is the Hermitian part of $M_4(\mathbb{C})$, so observables compose; the reduction over one factor is the doubled partial scalar part, $\tilde{Ϛ}_{\Psi,A}=2\mathrm{Sc}_2(\tilde{Ϛ}_{\Psi,AB})$, which is the partial trace on the image, $\operatorname{tr}_2(a\otimes b)=2a\mathrm{Sc}(b)$; and the partial star does not descend, so a factor carries no sector label and $\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$ is a symbol, not a product of two sectors.

### 6. The dictionary from the usual representation

| usual | biquaternion | what moves in the translation |
| --- | --- | --- |
| $\rho\in M_2(\mathbb{C})$, $\rho\ge0$, $\mathrm{tr}\rho=1$ | $\tilde{Ϛ}_\Psi\in\mathbb{B}_\Psi$, positive, $2\mathrm{Sc}=1$ | the object is an element, the matrix is a display of it |
| $A=A^{\dagger}$ | $\tilde H_\Psi\in\mathbb{B}_\Psi$ | states and observables share one subspace |
| the $i$ of the Schrödinger equation | the scalar imaginary $i$, in the centre | unchanged |
| $\sigma_{\imath}$ | $i\vec e_{\imath}$, with $\vec e_{\imath}\mapsto-i\sigma_{\imath}$ | the directions become elements |
| $\mathrm{tr}$ | $2\mathrm{Sc}$ | the factor $2$ sits on the trace |
| $U\rho U^{\dagger}$, $UU^{\dagger}=I$ | $\tilde Q\tilde{Ϛ}_\Psi\tilde Q^{*}$, $\tilde Q\tilde Q^{*}=e_t$ | on this group the congruence is a similarity |
| spinor column $\varpi_{\mathrm{twz}}\in S\cong\mathbb{C}^2$, with its index | a basis vector of $S$ | the column is a choice of representative |
| $\varpi_{\mathrm{twz}}^{\dagger}A\,\varpi_{\mathrm{twz}}=\mathrm{tr}(\rho A)$ | $\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde H_\Psi^{*})/\mathrm{Sc}(\tilde{Ϛ}_\Psi)$ | the Born weight is a ratio of scalar parts |

Three warnings. The matrix image is a display, so the column, the basis and the index are choices, and the $\tfrac12$ of an idempotent is where $\operatorname{diag}(1,0)$ becomes a statement about the algebra. The coefficient $i$ and the units $\vec e_{\imath}$ cannot be exchanged: $\sigma_{\imath}\mapsto i\vec e_{\imath}$, $\vec e_{\imath}^{2}=-e_t$, and a formula that holds both a $\sigma$ and a $\vec e$ has been translated twice. The congruence is a similarity only on the $*$-unitary group, because a boost rotor is normalised by the biquaternion norm, $\tilde U\tilde U^{\natural}=e_t$, and inverts by the reversion and not by the star. The test is that the translated formula is an element of $\mathbb{B}_\Psi$ of the right kind — a state of scalar part $\tfrac12$, an observable of any scalar part, a dynamics element $*$-unitary, idempotent or a generator — with no leftover factor of $2$ (a trace under the wrong name) and no stray $\sqrt{-1}$ (a unit read as a coefficient).

## Five-Sentence Summary

1. The Hermitian sector $\mathbb{B}_{\Psi}$ carries two forms, a Euclidean Hermitian form and the Lorentzian biquaternion norm, and states are its positive cone elements of scalar part $\frac12$.
2. Pure states are the idempotents on the sphere $S^2$ and mixed states fill the Bloch ball, which is exactly the slice of the future light cone by $\{\mathrm{Sc}=\frac12\}$.
3. The Born rule is the normalised Hermitian form, giving $p_\pm=\frac12(1\pm\vec u_\Psi\cdot\vec s_\Psi)$, with the $\frac12$ forced by idempotency and collapse to the idempotent.
4. Dynamics is conjugation by $*$-unitary biquaternions, with $\mathrm U(2)$ acting on states and $\mathbb{B}_{\Phi}$ as its Lie algebra.
5. The ten-item checklist is met from the algebra, composition included: the total star descends on the tensor product and the partial star does not.

## One-Sentence Version

Quantum physics in biquaternionic form identifies states with the positive elements of $\mathbb{B}_{\Psi}$ of unit scalar part and observables with its Hermitian elements, so that the Born rule, the Bloch ball, unitary dynamics and projective collapse all follow from the algebra's forms rather than being postulated.

## What This Simplification Omits

- The compatibility conditions for general observables, the explicit Schrödinger-picture rotor solutions, the purity, entropy and fidelity section, the detailed relativistic-extension and structural-versus-new discussion, the open-questions list, and the notation table.

Kept: the claim; the symbol list; the dictionary from the usual representation with its three warnings and its test; both forms with their inertia; the idempotents with all five properties, the matrix image, the positivity bound, the eigenvalues and the boxed cone identity; the Born rule with the expectation value, both probabilities, the Lüders update, the forced $\frac12$ and the ratio argument; the symmetry section's group, covering and Lie algebra; and the checklist with all ten items and the two halves of the composition rule.
