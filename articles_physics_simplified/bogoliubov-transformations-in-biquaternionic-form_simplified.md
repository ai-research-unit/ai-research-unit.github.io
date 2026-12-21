# __Bogoliubov Transformations in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/bogoliubov-transformations-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the single fermionic mode the biquaternion algebra contains, the two canonical conditions reduce to $\lvert\alpha\rvert^{2}+\lvert\beta\rvert^{2}=1$ and $\alpha\beta=0$, so the one-mode Bogoliubov group is the orthogonal group $O(2)=\mathrm{U}(1)\rtimes\mathbb{Z}_{2}$ — phases and particle–hole exchange — and there is no continuous one-mode squeezing: genuine squeezing needs a second mode and therefore lives in the module, not in the algebra.

## The Load-Bearing Ideas

### 1. The standard transformation, and where the restriction will come from

A Bogoliubov transformation replaces the ladder by $b_{\mathrm{fop},i}=\sum_{j}(u_{ij}a_{\mathrm{fop},j}+v_{ij}a_{\mathrm{fop},j}^{\dagger})$, and the transformed operators obey the same canonical anticommutation relations if and only if

$$
uu^{\dagger}+vv^{\dagger}=I,\qquad uv^{T}+vu^{T}=0,
$$

the first being $\{b_{\mathrm{fop},i},b_{\mathrm{fop},j}^{\dagger}\}=\delta_{ij}e_{t}$ and the second $\{b_{\mathrm{fop},i},b_{\mathrm{fop},j}\}=0$. Equivalently, writing the $n$ complex modes as $2n$ Hermitian Majorana operators $m_{\mathrm{fop},2i-1}=a_{\mathrm{fop},i}+a_{\mathrm{fop},i}^{\dagger}$ and $m_{\mathrm{fop},2i}=-i(a_{\mathrm{fop},i}-a_{\mathrm{fop},i}^{\dagger})$, the Bogoliubov group is the orthogonal group $O(2n)$, the Fock-preserving subgroup is $\mathrm{U}(n)$, and the squeezing directions are the coset $O(2n)/\mathrm{U}(n)$ of dimension $n(n-1)$. That dimension is the whole story: it vanishes at $n=1$ and the algebra holds exactly one mode.

### 2. The one-mode transformation inside the algebra, and the two anticommutators

The most general complex-linear transformation of the pair is $\vec b=\alpha\vec\Pi_{\mathrm{nil},+-}+\beta\vec\Pi_{\mathrm{nil},-+}$ with $\alpha,\beta\in\mathbb{C}$, whose conjugate is $\vec b^{*}=\beta^{*}\vec\Pi_{\mathrm{nil},+-}+\alpha^{*}\vec\Pi_{\mathrm{nil},-+}$ — both elements of $\mathbb{B}$ for every $\alpha,\beta$. Using $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_{t}$ and the vanishing squares, the cross terms of the first anticommutator are proportional to those squares and drop out:

$$
\{\vec b,\vec b^{*}\}=\bigl(\lvert\alpha\rvert^{2}+\lvert\beta\rvert^{2}\bigr)e_{t},
$$

so every normalised pair preserves it — nothing but normalisation is constrained. The second anticommutator is where the restriction lies: there the cross terms do *not* vanish but combine into the full anticommutator,

$$
\{\vec b,\vec b\}=2\alpha\beta\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=2\alpha\beta\,e_{t},
$$

so $\{\vec b,\vec b\}=0$ if and only if $\alpha\beta=0$. The one-mode canonical condition is therefore stricter than naive normalisation: vanishing of $\{\vec b,\vec b\}$ — the statement that $\vec b$ is a *fermionic* mode operator and not merely an operator with a normalised conjugate — is what forbids squeezing. A numerical check in the $2\times2$ representation, sampling $\alpha=\cos\vartheta_{\mathrm{par}}$, $\beta=e^{i\theta_{\mathrm{pha}}}\sin\vartheta_{\mathrm{par}}$ on $20000$ random angles, gives the first anticommutator equal to $e_{t}$ with maximum residual $4.4\times10^{-16}$; the second equals the central $2\alpha\beta e_{t}$ with magnitude $\lvert2\alpha\beta\rvert=\lvert\sin2\vartheta_{\mathrm{par}}\rvert\le1$, maximal at $\vartheta_{\mathrm{par}}=\pi/4$ where $\lvert\alpha\rvert=\lvert\beta\rvert=1/\sqrt2$ and $\lvert2\alpha\beta\rvert=1$; and the exact cases $\beta=0$ and $\alpha=0$ give zero to machine precision.

### 3. The group: two branches, and no third

Solving the pair of conditions gives exactly two branches. Phases, $\beta=0$ with $\lvert\alpha\rvert=1$: $\vec b=e^{i\vartheta_{\mathrm{par}}}\vec\Pi_{\mathrm{nil},+-}$ and $\vec b^{*}=e^{-i\vartheta_{\mathrm{par}}}\vec\Pi_{\mathrm{nil},-+}$, an inner automorphism of $\mathbb{B}$ implemented by a $*$-unitary that is not central,

$$
\tilde Q_{\mathrm{par},\vartheta}=e^{-i\vartheta_{\mathrm{par}}\tilde\Pi_{\mathrm{id},--}}=e_{t}+\bigl(e^{-i\vartheta_{\mathrm{par}}}-1\bigr)\tilde\Pi_{\mathrm{id},--},
$$

sending $\vec\Pi_{\mathrm{nil},+-}\mapsto e^{i\vartheta_{\mathrm{par}}}\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}\mapsto e^{-i\vartheta_{\mathrm{par}}}\vec\Pi_{\mathrm{nil},-+}$. Particle–hole exchange, $\alpha=0$ with $\lvert\beta\rvert=1$: $\vec b=e^{i\vartheta_{\mathrm{par}}}\vec\Pi_{\mathrm{nil},-+}$, which swaps the ladder operators and maps the vacuum idempotent to its complement, $\tilde\Pi_{\mathrm{id},++}\mapsto\tilde\Pi_{\mathrm{id},--}$ — the reflection, the $\mathbb{Z}_{2}$. Together,

$$
\text{one-mode Bogoliubov group of }\mathbb{B}=O(2),
$$

with the $\mathrm{U}(1)$ the phases and the $\mathbb{Z}_{2}$ the exchange, and no other one-mode transformations: the Fock-preserving subgroup is $\mathrm{U}(1)$, the coset $O(2)/\mathrm{U}(1)$ is the two-point set $\{$identity, particle–hole$\}$, and the formula $n(n-1)$ vanishes at $n=1$. Physically this is not a deficiency: fermionic squeezing is the pairing of two modes at $\vec\nu_{\Phi}$ and $-\vec\nu_{\Phi}$ into a BCS-like condensate, and it is that mixing which produces the Bogoliubov coefficients — a single mode has no partner, so there is nothing to pair with.

### 4. What the surviving transformations do

Phases leave the occupation and both one-mode states invariant — $\tilde Q_{\mathrm{par},\vartheta}\tilde\Pi_{\mathrm{id},--}\tilde Q_{\mathrm{par},\vartheta}^{-1}=\tilde\Pi_{\mathrm{id},--}$, the same for $\tilde Q_{\mathrm{id}}(\pm\vec u_{\mathrm r})$ and $i\vec u_{\mathrm r}$ at the mode's axis — so the phase is the $\mathrm{U}(1)$ representative symmetry of the mode, inner and non-central: it acts nontrivially on the operators and trivially on the states, which is what a symmetry is; and in the bilinear pairing the effect cancels by cyclicity, $2\,\mathrm{Sc}(\tilde Q_{\mathrm{par},\vartheta}\tilde Q\tilde Q_{\mathrm{par},\vartheta}^{-1})=2\,\mathrm{Sc}(\tilde Q)$, so no invariant observable sees it. The genuinely non-central, non-phase unitaries of $\mathbb{B}$ act on the Hermitian sector by $\tilde H_{\Psi}\mapsto\tilde U\tilde H_{\Psi}\tilde U^{*}$, the rotation of the Bloch vector; the orbit of a minimal idempotent is the vacuum manifold $S^{2}$, and the stabiliser of a point is $\mathrm{U}(1)\times\mathrm{U}(1)$ (the central phase about the axis plus the rotation about the axis), so the one-mode state space is $\mathrm{U}(2)/(\mathrm{U}(1)\times\mathrm{U}(1))\cong S^{2}$. The distinction is between the phase subgroup and the state space: the Bogoliubov transformations preserving the mode structure are the phases, while the larger $\mathrm{U}(2)$ carries the geometric content of the state space — and neither contains a continuous squeezing direction.

### 5. Many modes, the coset, and the thermal case

For two modes there are four Majorana operators transforming under $O(4)$, with Fock-preserving subgroup $\mathrm{U}(2)$ and squeezing coset

$$
O(4)/\mathrm{U}(2)\cong S^{2},\qquad \dim=2,
$$

the two directions being the two independent pairings of the modes — precisely the two ways of forming a BCS pair; the elementary symmetric case with real coefficients reduces to $\alpha^{2}+\beta^{2}=1$, checked directly at $(\alpha,\beta)=(0.6,0.8)$ and $(0.3,\sqrt{1-0.09})$, where both coefficients may now be nonzero because the two modes supply the partners the one mode lacks. In general the fermionic coset has dimension $n(n-1)$ and the bosonic $n(n+1)$: at $n=1$ the fermionic coset is zero-dimensional while the bosonic one has dimension two — the single-mode squeeze of quantum optics, available because a bosonic mode is its own partner under $a_{\mathrm{fop}}\to a_{\mathrm{fop}}^{\dagger}$. The thermal transformation has

$$
\lvert u\rvert^{2}=\frac{1}{1+e^{-\beta\omega}},\qquad \lvert v\rvert^{2}=\frac{1}{e^{\beta\omega}+1},\qquad \lvert u\rvert^{2}+\lvert v\rvert^{2}=1,
$$

with $\lvert v\rvert^{2}$ the Fermi occupation of the mode; it is a two-mode (or many-mode) transformation, in the nontrivial coset, not an element of $O(2)$ and not an inner automorphism of $\mathbb{B}$, and in the field limit the two vacua it relates need not be unitarily equivalent — which is what the Unruh and Hawking articles record: the thermal character is the manifest coset. A structural consequence: no single biquaternion mode can be thermally excited by a Bogoliubov transformation, since thermality requires a pair and the pair lives in the module.

### 6. Quadratic Hamiltonians: the gap term vanishes on one mode

The general quadratic fermionic Hamiltonian on one mode is

$$
\tilde H_{\Psi,\mathrm{ham}}=A\,\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}+\tfrac12\bigl(\mathcal{G}_{\mathrm{gap}}^{*}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}+\mathcal{G}_{\mathrm{gap}}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\bigr)+B\,e_{t},
$$

with $\mathcal{G}_{\mathrm{gap}}$ the BCS gap; but the pairing terms are proportional to the vanishing squares, so on one mode the gap term is identically zero and the Hamiltonian is automatically diagonal,

$$
\tilde H_{\Psi,\mathrm{ham}}=A\,\tilde\Pi_{\mathrm{id},--}+B\,e_{t}.
$$

A single biquaternion mode is therefore always its own eigenmode: there is no one-mode rotation to perform and no gap to open, and since $\tilde\Pi_{\mathrm{id},--}$ is a projector its eigenvalues are $0$ and $1$, so the Hamiltonian has the two levels $B$ and $A+B$ and no room for a squeezed ground state. The ground state is $\tilde\Pi_{\mathrm{id},++}$ or $\tilde\Pi_{\mathrm{id},--}$ according to the sign of $A$ — a minimal idempotent in either case, chosen by the sign of the one-mode energy, the finite-dimensional instance of the statement that the dynamics selects the vacuum. On two modes the pairing term is nonzero and the diagonalisation is the standard BCS transformation with $\lvert u\rvert^{2}+\lvert v\rvert^{2}=1$ — exactly the many-mode coset element.

## What the Article Does Not Claim

- It does not claim a continuous one-mode squeezing exists; the coset is discrete, and no element with $\alpha,\beta\neq0$ is a Bogoliubov transformation, since it gives $\{\vec b,\vec b\}=2\alpha\beta e_{t}\neq0$.
- It does not claim the absence of squeezing is a deficiency of the framework: it is the group theory of $O(2)$, a mode having no partner to pair with.
- It does not claim the thermal transformation is an element of $\mathbb{B}$: it is many-mode, outside the algebra, and the vacua it relates need not be unitarily equivalent.
- It does not claim a gap can open on one mode, nor that the one-mode Hamiltonian can have a squeezed ground state.

## Five-Sentence Summary

1. A Bogoliubov transformation is canonical when $uu^{\dagger}+vv^{\dagger}=I$ and $uv^{T}+vu^{T}=0$, which for $n$ modes gives the coset $O(2n)/\mathrm{U}(n)$ of dimension $n(n-1)$.
2. Inside the biquaternion algebra the general one-mode transformation gives $\{\vec b,\vec b^{*}\}=(\lvert\alpha\rvert^{2}+\lvert\beta\rvert^{2})e_{t}$ and $\{\vec b,\vec b\}=2\alpha\beta e_{t}$, so canonicality forces $\alpha\beta=0$ alongside normalisation.
3. The resulting group is $O(2)$ — phases, which are inner and trivial on the states, and particle–hole exchange, which swaps the vacuum for its complement.
4. Two modes restore a two-dimensional squeezing coset $O(4)/\mathrm{U}(2)\cong S^{2}$, and the thermal Bogoliubov coefficients live there, outside the algebra.
5. The one-mode quadratic Hamiltonian has no gap term, because the pairing elements square to zero, so it is always diagonal with two bare levels.

## One-Sentence Version

Because the biquaternion algebra holds exactly one fermionic mode, its Bogoliubov group is the discrete-coset group $O(2)$ and squeezing, thermality and the BCS gap all require a second mode — that is, the module.

## What This Simplification Omits

- The introduction's pre-list, the detailed statement of the Majorana rewriting, the section distinguishing what is established from what is interpretation, the open questions, the summary, the summary of notation, and the further reading.

Kept: the standard transformation with both canonical conditions and the Majorana count; the one-mode parametrisation with both anticommutators computed and the numerical check ($20000$ samples, $4.4\times10^{-16}$, $\lvert\sin2\vartheta\rvert\le1$, $\pi/4$, $1/\sqrt2$); the two branches with the explicit $*$-unitary and the vacuum-to-complement map, $O(2)$, and the two-point coset; what the phases fix and the $\mathrm{U}(2)$ Bloch-sphere action with stabiliser; the two-mode $S^{2}$ coset with the numerical coefficient pairs, $n(n-1)$ versus $n(n+1)$; the thermal coefficients and the Unruh–Hawking reading; and the quadratic Hamiltonian with the vanishing gap and the two levels.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis that separates the two modes of the transformation, and the projection read is the particle number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
