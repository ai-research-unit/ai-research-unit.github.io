# __Quantum Thermodynamics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/quantum-thermodynamics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion framework supplies an interpretation of the standard objects of quantum thermodynamics, not a new law: the Gibbs state $\tilde{Ϛ}_{\Psi,\beta}=\exp(-\beta\tilde H_{\Psi,\mathrm{ham}})/Z$ is a point in the Bloch ball, every thermodynamic quantity is a scalar part extracted from $\mathbb{B}_{\Psi}$-valued objects by $\langle\tilde H_{\Psi,1},\tilde H_{\Psi,2}\rangle_{*}=\mathrm{Sc}(\tilde H_{\Psi,1}\tilde H_{\Psi,2}^{*})$ ($\mathrm{Sc}$ the scalar part), and the temperature $\beta$ (inverse temperature) measures a displacement along the imaginary-time direction of the material sector $\mathbb{B}_{\Phi}$ — while the free energy sits in the modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}=\beta(\tilde H_{\Psi,\mathrm{ham}}-Fe_t)\in\mathbb{B}_{\Psi}$.

## The Load-Bearing Ideas

### 1. The Gibbs state, and the convergence of $Z$ as content

$$
\tilde{Ϛ}_{\Psi,\beta}=\frac{1}{Z}\exp(-\beta H),\qquad Z(\beta)=2\,\mathrm{Sc}(\exp(-\beta H)),
$$

provided the partition sum converges — and that proviso is part of the content, because when it fails the state does not exist. For a finite-level system $Z$ is a finite sum of exponentials, entire in $\beta$, so the state exists for every real $\beta$; a single biquaternion is a two-level system, and $n$ of them span $M_{2^{n}}(\mathbb{C})$ — the case in which the framework's exact computations live, and why no restriction appears on the closed formulas. For an unbounded-above spectrum with $E_n\to+\infty$, $\lvert Z(\beta)\rvert\le\sum_n\exp(-\mathrm{Re}(\beta)E_n)$ converges absolutely for $\mathrm{Re}\,\beta>0$ and diverges for $\mathrm{Re}\,\beta<0$: the physical domain is the half-plane of positive temperature. The boundary $\beta\to0^{+}$ is the infinite-temperature limit, and whether it exists is a property of the spectrum — a harmonic oscillator of frequency $\omega$ has $Z=\exp(-\beta\omega/2)/(1-\exp(-\beta\omega))$, divergent as $\beta\to0^{+}$, while a qubit has $Z\to2$, finite. So convergence decides the behaviour at infinite temperature, not merely at zero.

For the Hermitian $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_{\Psi}$ ($h_t$ real scalar, $\vec h_{\Psi}$ real 3-vector, $\vec u_{\Psi}=\vec h_{\Psi}/\lvert\vec h_{\Psi}\rvert$), the thermal operator is $\exp(-\beta H)=\exp(-\beta h_t)(\cosh(\beta\lvert\vec h_{\Psi}\rvert)e_t-i\sinh(\beta\lvert\vec h_{\Psi}\rvert)\vec u_{\Psi})\in\mathbb{B}_{\Psi}$, whence

$$
Z=2\exp(-\beta h_t)\cosh\Theta,\qquad\Theta=\beta\lvert\vec h_{\Psi}\rvert\ \text{(the thermal rapidity)},\qquad \tilde{Ϛ}_{\Psi,\beta}=\tfrac12(e_t+i\vec s_{\Psi}),\qquad \vec s_{\Psi}=-\tanh(\beta\lvert\vec h_{\Psi}\rvert)\vec u_{\Psi}.
$$

Normalisation is itself a statement about the scalar part: $\mathrm{Sc}(\tilde{Ϛ}_{\Psi,\beta})=\tfrac12$, so $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi,\beta})=1$; the state lies in the ball with $\lvert\vec s_{\Psi}\rvert=\tanh(\beta\lvert\vec h_{\Psi}\rvert)\le1$, mixed for every finite $\beta$, approaching the pure ground state $\tilde Q_{\mathrm{id}}(-\vec u_{\Psi})=\tfrac12(e_t-i\vec u_{\Psi})$ only as $\beta\to\infty$ and the maximally mixed $\tfrac12e_t$ as $\beta\to0$. The Gibbs state is a temperature-parametrised path from the ball's centre toward its boundary, and thermodynamics is the study of the scalars along that path.

### 2. The quantities as scalar extractions, with the Schottky heat capacity

- internal energy $E[\tilde{Ϛ}_{\Psi}]=\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*})=h_t+\vec s_{\Psi}\cdot\vec h_{\Psi}$ (the star is inert on $\mathbb{B}_{\Psi}$; the scalar part is real, non-negative only when $\tilde H_{\Psi,\mathrm{ham}}\ge0$);
- entropy $S[\tilde{Ϛ}_{\Psi}]=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$;
- free energy $F=E-S/\beta$;
- heat capacity $C=\partial E/\partial T$.

The entropy's edge is kept visible rather than smoothed over: the logarithm is multivalued, $S=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ holds in the ball's interior with the principal branch, and the logarithm — hence the formula written this way — is undefined at the pure states, which are zero divisors; $S=0$ there is the continuous extension, not a value the logarithm takes.

With $r_x=\beta\lvert\vec h_{\Psi}\rvert$,

$$
E=h_t-\lvert\vec h_{\Psi}\rvert\tanh r_x,\qquad S=\log2+\log\cosh r_x-r_x\tanh r_x,\qquad F=h_t-\frac{\log2+\log\cosh r_x}{\beta},
$$

the entropy being the binary entropy of the level populations $\eta_{\pm}=\tfrac12(1\pm\tanh x)$. The heat capacity is a fluctuation, $C=\beta^{2}\,\mathrm{Var}(\tilde H_{\Psi,\mathrm{ham}})$ with $\mathrm{Var}(\tilde H_{\Psi,\mathrm{ham}})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}(\tilde H_{\Psi,\mathrm{ham}}^{2})^{*})-(2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*}))^{2}$; since $\tilde H_{\Psi,\mathrm{ham}}^{2}=(h_t^{2}+\lvert\vec h_{\Psi}\rvert^{2})e_t+2ih_t\vec h_{\Psi}\in\mathbb{B}_{\Psi}$, the same form gives $\mathrm{Var}(\tilde H_{\Psi,\mathrm{ham}})=\lvert\vec h_{\Psi}\rvert^{2}\mathrm{sech}^{2}x$, hence $C=x^{2}\mathrm{sech}^{2}x$ — the two-level Schottky heat capacity, non-negative because a variance is, vanishing at both ends of the temperature range and with maximum $C_{\max}=0.439229$ at $x=1.199679$, the root of $x\tanh x=1$. The framework adds nothing to the value; it supplies the route, both terms being scalar extractions.

The independent check: $h_t=0.4$, $\vec h_{\Psi}=(0.5,0.2,-0.6)$, $\beta=0.8$, so $\lvert\vec h_{\Psi}\rvert=0.8062258$, $x=0.6449806$, eigenvalues $1.2062258$ and $-0.4062258$; then $Z=2\exp(-0.32)\cosh(0.6449806)=1.7649944$, equal to $\exp(-0.8\cdot1.2062258)+\exp(-0.8\cdot(-0.4062258))$, and $E=-0.0581630$, $S=0.5216171$, $F=-0.7101844$, $C=0.2816555$, satisfying $F=E-S/\beta$ to machine precision. A four-level product Hamiltonian — two independent qubits $(h_{t,1},\vec h_{\Psi,1})=(0.3,(0.2,0,-0.4))$, $(h_{t,2},\vec h_{\Psi,2})=(-0.7,(0.1,0.5,0.2))$ at $\beta=1.1$ — gives $Z=8.2828313$, equal both to the product of the single-qubit partition functions and to the direct sum of the four level weights; the four levels are a product of two qubits, not a state on a four-dimensional module, so the example illustrates additivity and does not instantiate the matrix rung.

### 3. The variational characterisation — and its boundary caveat

The Gibbs state is selected by a variational principle, not merely obtained by exponentiating. On states,

$$
\mathcal{F}[\tilde{Ϛ}_{\Psi}]=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*})-\tfrac{1}{\beta}S[\tilde{Ϛ}_{\Psi}]=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*})+\tfrac{2}{\beta}\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi});
$$

extremising $\mathcal{F}[\tilde{Ϛ}_{\Psi}]-\mu(2\,\mathrm{Sc}\tilde{Ϛ}_{\Psi}-1)$ over Hermitian elements gives $\tilde H_{\Psi,\mathrm{ham}}+\tfrac1\beta(\log\tilde{Ϛ}_{\Psi}+e_t)-\mu e_t=0$, hence $\log\tilde{Ϛ}_{\Psi}=-\beta\tilde H_{\Psi,\mathrm{ham}}+(\mu\beta-1)e_t$ and $\tilde{Ϛ}_{\Psi}=\exp(-\beta H)/Z$: the stationary point is the Gibbs state and it is a minimum, $\mathcal{F}$ being convex because $-\tfrac1\beta S$ is convex ($S$ concave) while $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*})$ is linear. The minimum value is the free energy, $\min\mathcal{F}=\mathcal{F}[\tilde{Ϛ}_{\Psi,\beta}]=-\tfrac1\beta\log Z$; the same statement read as the maximum-entropy principle — at fixed energy the Gibbs state maximises $S$ — the two problems being Legendre transforms of one another, and the derivation using only framework objects.

The caveat: $\mathcal{F}$ is defined where $\log\tilde{Ϛ}_{\Psi}$ exists, in the interior; the minimiser is interior for every finite $\beta$ ($\lvert\vec s_{\Psi}\rvert=\tanh(\beta\lvert\vec h_{\Psi}\rvert)<1$) but approaches the boundary as $\beta\to\infty$, where the functional is undefined — so the characterisation describes finite-$\beta$ states exactly and the zero-temperature state only as a limit, the same boundary as for the entropy.

### 4. Legendre structure: every member a scalar extraction

With $A(\beta):=\log Z$ and $\beta=1/(T)$ ($T$ temperature),

$$
E=-\frac{\partial A}{\partial\beta},\qquad S=A+\beta E=A-\beta\frac{\partial A}{\partial\beta},\qquad F=-\frac{A}{\beta}=E-TS,
$$

so $A$ and $S$ are Legendre conjugates in $\beta$ and $E$: from the first two, $\partial S/\partial E=\beta$, the thermodynamic identity $\mathrm{d}E=T\,\mathrm{d}S$ at fixed spectrum, and the involution returns $A=S-\beta E$; $F=E-TS$ is the Legendre transform of the energy in the entropy, with $T=\partial E/\partial S$, and $\partial F/\partial T=-S$. All four hold for the explicit qubit functions, numerically on the checked case: $S=A+\beta E$ and $F=E-S/\beta$ to $10^{-31}$, finite differences reproducing $\partial S/\partial E=\beta=0.8$ and $\partial F/\partial T=-S$ to eight digits — and for the four-level product Hamiltonian. The Legendre structure is standard thermodynamics; the framework's contribution is that every member of the chain is a scalar extraction from $\mathbb{B}_{\Psi}$, $F=-\beta^{-1}A$ with $A=\log Z=\mathrm{Sc}(H_{\mathrm{modular}}-\beta\tilde H_{\Psi,\mathrm{ham}})$.

### 5. The KMS condition describes the same state, and holds the free energy

With $\tilde Q_2,\tilde Q_1\in\mathbb{B}$ and thermal state $\omega_\beta$, the correlator $F_{\tilde Q_2\tilde Q_1}(t')=\omega_\beta(\tilde Q_2\alpha_{t'}(\tilde Q_1))$ extends analytically to the strip $0<\mathrm{Im}\,t'<\beta$ and obeys

$$
F_{\tilde Q_2\tilde Q_1}(t'+i\beta)=F_{\tilde Q_1\tilde Q_2}(-t'),
$$

which by the Haag–Hugenholtz–Winnink theorem characterises the thermal state at inverse temperature $\beta$; the Gibbs state satisfies it, so the two are the same state, not two facts that happen to agree. The framework's contribution is the location: the analytic continuation is a shift in the complexified time plane whose imaginary direction is $\mathbb{B}_{\Phi}$'s time $i t'$ and whose real direction is $\mathbb{B}_{\Psi}$'s, and

$$
H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi,\beta}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t=\beta(\tilde H_{\Psi,\mathrm{ham}}-Fe_t)\in\mathbb{B}_{\Psi},
$$

Hermitian by construction; $F$ is the real scalar by which the Hamiltonian must be shifted so that $H_{\mathrm{modular}}$ generates the modular flow of the Gibbs state, and $\mathrm{Sc}(H_{\mathrm{modular}}-\beta\tilde H_{\Psi,\mathrm{ham}})=\log Z$ — the whole Legendre chain being a scalar part of a $\mathbb{B}_{\Psi}$ element. Nothing here is additional to the KMS article's statement.

### 6. The third law in three formulations: proved, imported, refuted

The Nernst form is a substitution, best written in $N$ (the quaternionic norm of the state), $N=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})=\tfrac14\operatorname{sech}^{2}x$, which vanishes at the pure states and reaches $\tfrac14$ at the centre; inverting gives $\cosh x=1/(2\sqrt N)$, $\tanh x=\sqrt{1-4N}$, so

$$
S=\log2-\tfrac12\log(4N)-\sqrt{1-4N}\,\operatorname{artanh}\sqrt{1-4N}.
$$

The two infinities cancel, and the cancellation is the theorem: as $N\to0$, $-\tfrac12\log(4N)\to+\infty$ and $\operatorname{artanh}\sqrt{1-4N}$ diverges with it, their difference tending to $-\log2$, which cancels the $\log2$ and leaves zero — verified from $N=\tfrac14$ down to $N=4.5\times10^{-5}$, the two expressions agreeing to $1.3\times10^{-13}$. The approach is logarithmic in $N$: $S=-N\log N+N+O(N^{2}\log N)$, $dS/dN=\log\frac1N+O(1)$, remainder confirmed across seven decades of $N$ — the entropy infinitely sensitive to the last of the distance to the boundary, while the distance is exponentially small in $x$; since $N\propto e^{-2x}$, every halving of $N$ costs the same increment of $x$, tending to $\tfrac12\log2=0.346573590$ (measured $0.347814$ at $x=3$, $0.346574$ at $x=8$). Reaching $N=0$ takes infinitely many halvings of a quantity that never reaches zero — Nernst's unattainability restated as a statement about one function.

Unattainability itself is imported, and honestly so: "in a finite number of operations" quantifies over operations, and no algebraic identity constrains how many are allowed or what they cost. What the algebra supplies is the geometric half — the boundary $N=0$ is a level set of $N$, every reversible motion preserves $N$, so no reversible process moves along the thermal curve at all (the Gibbs path lying on no orbit of the reversible group) — making unattainability here equivalent to "the thermal path is not an orbit", the resource bound that turns it into a law about engines being added from outside.

The absolute-entropy form fails, and the algebra makes the failure exact. Take $\tilde H_{\Psi,\mathrm{ham}}=h_te_t$, a pure central element with no vector part: the levels coincide, the spectrum is doubly degenerate, and

$$
Z=2e^{-\beta h_t},\quad \tilde{Ϛ}_{\Psi,\beta}=\tfrac12e_t,\quad \vec s_{\Psi}=0,\quad r=0,\quad N=\tfrac14,\quad S=\log2
$$

at every $\beta$ — the curve collapsed to the ball's centre. Verified for $h_t$ of both signs and $\beta$ from $0$ to $10^{6}$: $S=0.693147180560$, $N=0.250000000000$, unchanged, with $C=0$ and $E=h_t$ independent of temperature. Residual entropy is therefore the centre of the ball, and the third law is the statement that the centre is not where the curve ends: residual entropy $\log g$ is $N=\tfrac14$, zero residual entropy is $N=0$ — the two ideals the law conflates, no entropy at zero temperature and a pure state at zero temperature, coincide in this language, and the degenerate Hamiltonian separates both of them from the Gibbs formula, which holds in every case.

A near-degeneracy shows the scale and that the law is about the gap, not the temperature. With $\lvert\vec h_{\Psi}\rvert=10^{-3}$ the curve does reach the boundary, but only for $x\gtrsim1$, i.e. $\beta\gtrsim10^{3}$: at $\beta=10$, $N=0.2499750$, $S=0.6930972$; at $10^{2}$, $N=0.2475166$, $S=0.6881721$; at $10^{3}$, $N=0.1049936$, $S=0.3653339$; at $10^{4}$, $N=2.06\times10^{-9}$, $S=4.33\times10^{-8}$. Cooling a system whose splitting is a milli-unit into the regime where $S$ has visibly fallen requires a thousand-fold inverse temperature; the law is exact at every $\lvert\vec h_{\Psi}\rvert>0$, its crossover set by the gap, and the degenerate case is not the limit of this table but the separate exact case in which no value of $\beta$ moves the state at all. What the section establishes: on the thermal curve both entropy and heat capacity depend on $N$ alone, $C=4N\operatorname{artanh}^{2}\sqrt{1-4N}$, verified to $10^{-12}$.

## The Temperature Limits

The limits test the signs and normalisations, and show where the convergence condition bites: as $\tanh x\to1$ and $\log\cosh x-x\tanh x\to-\log2$ the state tends to the pure ground state, and as $\tanh x\to0$ to the centre.

| Quantity | $\beta\to\infty$ ($T\to0$) | $\beta\to0$ ($T\to\infty$) |
|---|---|---|
| $\tilde{Ϛ}_{\Psi}$ | $\tilde Q_{\mathrm{id}}(-\vec u_{\Psi})$ (pure) | $\tfrac12e_t$ (maximally mixed) |
| $E$ | $h_t-\lvert\vec h_{\Psi}\rvert$ | $h_t$ |
| $S$ | $0$ | $\log2$ |
| $F$ | $h_t-\lvert\vec h_{\Psi}\rvert$ | $-\infty$ |
| $C$ | $0$ | $0$ |

The high-temperature limit is exactly where the convergence condition acts: the qubit's $Z\to2$ is finite, so the limit exists and $S\to\log2$ — $\log d$ with $d$ the module's dimension in general, so this ceiling is the $d=2$ case and not a claim about the matrix rung — while for the oscillator $Z\to\infty$ as $\beta\to0^{+}$, so no state at $\beta=0$ exists and the entropy has no finite high-temperature limit. That difference is invisible in the finite-level formulas alone; it is a property of the spectrum. The free energy diverges as $-(\log2)/\beta$: when $Z$ tends to the finite degeneracy $2$, $-T\log Z$ diverges in $T$, not in the state.

## What the Article Does Not Claim

- It does not claim a new thermodynamic law: the Gibbs state, the Legendre relations, the variational principle, the KMS characterisation, the Schottky heat capacity, both temperature limits and the Nernst form are standard and reproduced.
- It does not treat the matrix rung's state space: that, with its four partial densities and off-diagonal correlations, is not a qubit; only the two-dimensional case $2\,\mathrm{Sc}$ is worked.
- It does not claim $\log2$ is a universal entropy ceiling: it is the $d=2$ case.
- It does not derive unattainability: only its geometric half is algebraic, the resource half imported.
- Whether the interpretation has consequences beyond the standard account is open, and no such consequence is claimed.

## Five-Sentence Summary

1. The Gibbs state exists only where $Z=2\,\mathrm{Sc}\exp(-\beta H)$ converges — the half-plane $\mathrm{Re}\,\beta>0$ in the unbounded case, every real $\beta$ at finite level — and the convergence decides the infinite-temperature limit, the qubit's $Z\to2$ against the oscillator's divergence.
2. Its energy, entropy, free energy and heat capacity are all scalar extractions from $\mathbb{B}_{\Psi}$, the heat capacity the Schottky $C=x^{2}\mathrm{sech}^{2}x$ with maximum $0.439229$ at $x=1.199679$, checked at $h_t=0.4$, $\vec h_{\Psi}=(0.5,0.2,-0.6)$, $\beta=0.8$.
3. The Gibbs state is the minimiser of the free-energy functional, interior for every finite $\beta$ and reaching the boundary only in the limit, equivalently the maximum-entropy state at fixed energy.
4. The Legendre chain $A=\log Z$, $E=-\partial_\beta A$, $S=A+\beta E$, $F=E-TS$ holds to $10^{-31}$, with the free energy the shift in $H_{\mathrm{modular}}=\beta(\tilde H_{\Psi,\mathrm{ham}}-Fe_t)\in\mathbb{B}_{\Psi}$ that makes it Hermitian.
5. Of the third law's three forms the Nernst version is reproduced as a statement about $N$ (agreeing to $1.3\times10^{-13}$), unattainability is imported with only its geometric half proved, and absolute entropy is refuted exactly by the degenerate $\tilde H_{\Psi,\mathrm{ham}}=h_te_t$ with $S=\log2$ at every $\beta$.

## One-Sentence Version

The framework reproduces quantum thermodynamics exactly — Gibbs state, Schottky heat capacity, Legendre chain, KMS characterisation and Nernst theorem — while relocating its objects: the potentials become scalar extractions from the informational sector, the temperature an imaginary-time displacement in the material sector, and the free energy the shift carried by the modular Hamiltonian.

## What This Simplification Omits

- The introduction's organisation, the discussion of the Haag–Hugenholtz–Winnink theorem's proof, the full third-law subsection's supporting calculations, and the summary, notation table and further reading.

Kept: the Gibbs state with the convergence analysis and the oscillator/qubit contrast; all four functionals with the Schottky maximum and both numerical checks; the variational characterisation with its convexity and boundary caveat; the Legendre identities with their $10^{-31}$ and eight-digit checks; the KMS statement with the modular Hamiltonian; the three third-law formulations with the $1.3\times10^{-13}$, logarithmic-approach and degenerate-case results and the near-degeneracy numbers; the temperature-limit table; and every "does not claim".

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the Hamiltonian's eigenbasis, and the projection read is the Gibbs weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
