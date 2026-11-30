# __The Fermionic Fock Space in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fermionic-fock-space-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fermionic Fock space of the biquaternion Dirac field is the exterior algebra $\mathcal F=\Lambda S=\mathbb C\oplus S\oplus\Lambda^{2}S$ over the two-complex-dimensional one-particle space $S$ of L parts, with $\dim_\mathbb C\mathcal F=1+2+1=4$ — and this is not an extra assumption but the reflection in the state space of two facts the parents already fixed: $S$ is two-dimensional, and the bracket is the anticommutator.

**Symbols:** $\mathbb B$ the biquaternion algebra with scalar part $\operatorname{Sc}$ and trace $\operatorname{Tr}$; $S$ the space of L parts (the chirality value $L$), $\dim_\mathbb C S=2$; $S_{\mathrm c}$ the antiparticle copy; $\mathcal F$ the Fock space, $\Lambda^n$ the $n$-th exterior power; $\langle\cdot,\cdot\rangle_*$ the Hermitian form, $\langle\cdot\rangle_\natural$ the quaternionic norm; $\tilde U$ a rotor with $\langle\tilde U\rangle_\natural$ its norm; $\zeta,\varsigma_{\mathrm{lp}}$ L parts; $q_1,q_2$ homogeneous elements with degrees $|q_1|,|q_2|$; $N_{\mathrm{fop}}$ the number (degree) operator, $N_{\mathrm{mode}}$ a mode's number operator; $\rho$ the spin-$\tfrac12$ representation, $\Gamma$ the exterior-power functor; $\tilde S_{\Psi,i}=\frac{h}{4\pi}i\vec e_i$ the spin generators with $h$ the action quantum; $\mathcal A_N$ the algebra of $N$ fermionic modes; $\tilde\varpi_\Psi$ the state element with direction $\vec s_\Psi$; $H_{\mathrm{fop}}$ the Hamiltonian operator.

## The Load-Bearing Ideas

### 1. The one-particle space, and two structures on it

At one momentum on the particle branch the one-particle space is $S$, the space of L parts of $\mathbb B$; the antiparticle branch is a second copy $S_{\mathrm c}$, and the full Dirac one-particle space is $S\oplus S_{\mathrm c}$ per momentum. Two structures live on $S$ and must not be confused: the restriction of the Hermitian form $\langle\cdot,\cdot\rangle_*$ is a complex number, positive definite, and is the Hilbert-space form of the Fock construction; and the algebra's own antisymmetric product gives the invariants. The quaternionic norm $\langle\cdot\rangle_\natural$ degenerates on $S$, so it is not the Hilbert-space form. A one-particle state is therefore an element of the algebra — an L part — whose physical content is the ray in $S$ and whose algebraic content is the element itself. The Lorentz action on $S$ is the spin-$\tfrac12$ representation, a rotor acting by $Q\mapsto\tilde UQ$; it factors through the double cover, since the rotor through $2\pi$ is $-e_t$ and multiplies every element by $-1$, and it preserves the antisymmetric product up to the rotor's quaternionic norm, $(\tilde U\zeta)\wedge(\tilde U\varsigma_{\mathrm{lp}})=\langle\tilde U\rangle_\natural\,\zeta\wedge\varsigma_{\mathrm{lp}}$, which is one for a unit rotor.

### 2. The exterior algebra is the state space

| basis state | quanta $n$ | parity $(-1)^n$ |
| --- | --- | --- |
| $\lvert0\rangle$ | $0$ | $+1$ |
| $\lvert\uparrow\rangle$ | $1$ | $-1$ |
| $\lvert\downarrow\rangle$ | $1$ | $-1$ |
| $\lvert\uparrow\downarrow\rangle=\lvert\uparrow\rangle\wedge\lvert\downarrow\rangle$ | $2$ | $+1$ |

The space is $\mathcal F=\Lambda S=\mathbb C\oplus S\oplus\Lambda^{2}S$ with $\dim_\mathbb C\mathcal F=1+2+1=4$, which is the Fock space of the two spin states of one momentum — two modes in the parent's counting. The top power is read inside the algebra: for L parts $\zeta\wedge\varsigma_{\mathrm{lp}}=\frac12(\zeta\varsigma_{\mathrm{lp}}-\varsigma_{\mathrm{lp}}\zeta)$, again an L part because a product takes the letter of its right factor, and pure because the scalar part of a product is symmetric. The wedge is graded-commutative, $q_1\wedge q_2=(-1)^{|q_1||q_2|}q_2\wedge q_1$, so odd elements anticommute; that sign is the whole fermionic content of the state space and is the same sign as in the mode anticommutator. Hence $a_{\mathrm{fop}}\lvert0\rangle=0$ and $(a_{\mathrm{fop}}^{\dagger})^{2}=0$, and no state can be occupied twice: Pauli exclusion is not a dynamical accident of the Dirac field but the statement that the state space is the exterior algebra. The degree operator $N_{\mathrm{fop}}$ gives $\mathcal F=\mathcal F_{\mathrm{even}}\oplus\mathcal F_{\mathrm{odd}}$ with $\mathcal F_{\mathrm{even}}=\mathbb C\oplus\Lambda^{2}S$ and $\mathcal F_{\mathrm{odd}}=S$: the field operators are odd, the observables even. The choice of the antisymmetric algebra over the symmetric one is fixed by the bracket, and the algebra's one-mode coincidence — a pair of elements whose symmetric product is the unit and whose squares vanish — mirrors the fermionic case without deriving the bracket, which is the spin–statistics theorem's job.

### 3. The Lorentz content is $0\oplus\tfrac12\oplus0$

The Lorentz group acts on $\mathcal F$ through $\Gamma(\rho)=\bigoplus_{n=0}^{2}\Lambda^{n}\rho$, the exterior algebra being a functor that converts each one-particle representation into a state-space representation. The spin generators $\tilde S_{\Psi,i}=\frac{h}{4\pi}i\vec e_i$ act by $\zeta\mapsto\tilde S_{\Psi,i}\zeta$, and diagonalising $\tilde S_{\Psi,\mathrm{fop}}^{2}$ returns the spectrum $\{0,\tfrac34,\tfrac34,0\}$, the decomposition $\Lambda S=\mathbb C\oplus S\oplus\mathbb C$, i.e. $0\oplus\tfrac12\oplus0$. The top power must be a singlet, and the same decomposition follows without diagonalising. Three consequences: the covering element $-e_t$ acts on $\Lambda^{n}S$ as $(-1)^{n}$ times the identity, so the nontrivial element of the double cover is precisely the degree parity; for the field $\mathcal F_{\mathrm{field}}=\Lambda(\bigoplus_{\vec p}S_{\vec p})=\bigotimes_{\vec p}\Lambda S_{\vec p}$ with the Koszul sign across momenta, each factor four-dimensional and the vacuum the empty wedge; and the mode algebra fills the matrix algebra, $\mathcal A_N\cong M_{2^{N}}(\mathbb C)$, checked by dimension, $4$ for $N=1$ and $16$ for $N=2$.

### 4. The functor, the grading and the parity

$\Gamma$ carries direct sums to graded tensor products and duals to duals: $\Gamma(V\oplus W)=\Gamma(V)\otimes_{\mathrm{gr}}\Gamma(W)$. The scalar $-1$ acts on $S$ as $-\mathrm{id}$ and on $\Lambda^{n}S$ as $(-1)^{n}$, so on the whole space $\Gamma(-I)=(-1)^{N_{\mathrm{fop}}}=\prod_{\mathrm{modes}}(I-2N_{\mathrm{mode}})$; for one mode the same operator on the module is the parent's one-mode parity, multiplication by the element $i\vec u$ at the direction that mode declares. The field operator, being a sum of one-mode operators, is odd under $\Gamma(-I)$ and a bilinear is even, so the observable algebra of the field is the even part of the full algebra.

### 5. The inner product, states and the Born rule

The Fock space is a Hilbert space under the Hermitian form induced from $S$, extended to $\Lambda S$ by the rule that distinct occupation numbers are orthogonal and the norm of a wedge is the product of norms. The biquaternion content enters mode by mode through the description of states: a pure state of the one-mode Fock space is a ray whose state element is the Hermitian idempotent $\tilde\varpi_\Psi$ with $\tilde\varpi_\Psi^{2}=\tilde\varpi_\Psi$, $\tilde\varpi_\Psi^{*}=\tilde\varpi_\Psi$ and $2\operatorname{Sc}\tilde\varpi_\Psi=1$ — the Bloch element $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ at $|\vec s_\Psi|=1$, where the direction is the one the state itself supplies — an element of $\mathbb B_\Psi$. Expectations are the ratio $\langle H_{\mathrm{fop}}\rangle_{\tilde\varpi_\Psi}=\frac{\langle\tilde\varpi_\Psi,H_{\mathrm{fop}}\rangle_*}{\langle\tilde\varpi_\Psi,e_t\rangle_*}$, whose trace reading is the same number since the scalar part and the trace are one reading of the form, and the number is a probability by the positivity of the form. State and observable are both in $\mathbb B_\Psi$, while the material sector $\mathbb B_\Phi$ carries the anti-Hermitian generators; and the trace reading is the algebraic trace on $\mathbb B$, which for the one-mode space is the Hilbert-space trace of the two-dimensional space and for the four-dimensional $\Lambda S$ is that of the four-dimensional one.

### 6. What is transcribed, what is the algebra's, what is open

Transcribed: the exterior-algebra construction, the occupation-number basis and Pauli exclusion, the functoriality of $\Lambda$, the Lorentz content $0\oplus\tfrac12\oplus0$, the parity $\Gamma(-I)$ and the external grading of the field's algebra. The algebra's own: the one-particle space as the space of L parts with its two structures, the quaternionic norm's degeneration being the reason the Hermitian form is the one used; the one-mode identification of the state space with the algebra's spin structure; and the sector assignment of states and observables with the normalised Hermitian form read through the trace as the Born rule. Open: the infinite-mode grading, which is external to $\mathbb B$ for the field; the extension of the scalar-part Born rule to the field's Fock space, left to the GNS and KMS companions; and the decomposition of the field's tensor tower into irreducible massive representations of the full Poincaré group.

## Five-Sentence Summary

1. The one-particle space is the two-complex-dimensional space of L parts, carrying a positive-definite Hermitian form for probabilities and the antisymmetric product for invariants, while the quaternionic norm degenerates there.
2. The Fock space is $\Lambda S=\mathbb C\oplus S\oplus\Lambda^{2}S$, four-dimensional, with graded-commutative wedge and Pauli exclusion as the algebraic identity $(a^{\dagger})^{2}=0$.
3. The antisymmetric algebra is fixed by the fermionic bracket, and the algebra's one-mode coincidence mirrors it without deriving it.
4. The Lorentz content is $0\oplus\tfrac12\oplus0$ from the spectrum $\{0,\tfrac34,\tfrac34,0\}$, the covering element acts as the degree parity, and the field's space is a graded tensor product over momenta with $\mathcal A_N\cong M_{2^{N}}(\mathbb C)$.
5. States are Hermitian idempotent Bloch elements with expectations given by a scalar-part ratio, standard exterior-algebra material transcribed with the algebra adding the sector and state-element reading.

## One-Sentence Version

The fermionic Fock space is the four-dimensional exterior algebra over the two-dimensional space of L parts, fixed by the anticommutator rather than assumed, with Lorentz content $0\oplus\tfrac12\oplus0$, parity equal to degree parity, and pure states read as Hermitian idempotents of the algebra.

## What This Simplification Omits

- The detailed proofs of the top-power singlet, the legacy Pauli gamma formulation, the companion-article list, the open-questions detail and the notation table.

Kept: the claim; the symbol list; the one-particle space with both structures and the covering sign; the basis table with the wedge, exclusion and degree grading; the Lorentz decomposition with both routes and the three consequences; the functor and parity identities; the state element and Born-rule ratio; and the transcribed/algebra's-own/open ledger.
