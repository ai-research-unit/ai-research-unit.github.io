# __The Promotion of the Coupled Maxwell–Dirac System: One Substitution, Two Statistics, and the Fock Space (simplified)__

----> <a href="../articles_physics/the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** One rule — the classical bracket replaced by $\frac{2\pi}{ih}$ times the graded commutator, $\{\,,\,\}\longrightarrow\frac{2\pi}{ih}[\,,\,]_{\pm}$ with $[A,B]_{\pm}=AB\pm BA$ — produces two statistics, because the sign of the classical bracket decides which: the antisymmetric Poisson bracket promotes to the commutator and the symmetric Grassmann bracket to the anticommutator. The photon gets the commutator and its two transverse polarisations, the fermion gets the anticommutator and the exclusion principle, and the Fock space and the vacuum are the promotion's products.

## The Load-Bearing Ideas

### 1. The substitution and the graded bracket

The canonical pair obeys $[q,p]=i/(2\pi)$, which fixes the factor $2\pi/i$: multiplying the classical bracket by $i/(2\pi)$ reproduces it. The sign is not free: the classical bracket is antisymmetric for commuting fields and symmetric for Grassmann fields, and the promotion preserves the symmetry. The two signs are one object, the graded bracket,
$$
[A,B]_{\mathrm{gr}}=AB-(-1)^{|A||B|}BA,
\qquad
|A|=\begin{cases}0,&\text{Bose},\\1,&\text{Fermi},\end{cases}
$$
so two even fields give $AB-BA$ and two odd fields give $AB+BA$. A fermion bilinear is even, so the two sectors commute and the Fock space is their tensor product. The coupling is not promoted: the interaction term is $-(2\pi e)\bar\psi\tilde A_\Phi\psi$, the promotion changes the fields in it and not its coefficient, and the $2\pi$ in the coupling and in the bracket are the same constant and are not multiplied, because a vertex is an insertion and a bracket a commutator. The promoted vertex is therefore the classical one, $-ie\mathbf{g}_{\imath}$; the promotion adds no vertex, and normal ordering is its only change to a product. The map is not an algebra homomorphism — the ordering is the ambiguity — and it preserves the relations up to terms of second order in the deformation.

### 2. What the promotion changes

| what | classical | promoted | changed? |
|---|---|---|---|
| equations of motion | Maxwell, Dirac | the same, for operators | no |
| algebra of observables | commutative c-numbers | the graded bracket | yes |
| state space | the solution space | the Fock space on $\lvert 0\rangle$ | yes |
| vacuum energy | zero or arbitrary | the zero-point sum, subtracted | yes, by the subtraction |
| ordering | irrelevant | normal ordering, a sign per transposition | yes, new |
| parameters and vertex | $2\pi e$, $m$ | the same | no |
| statistics | not defined | Bose–Einstein or Fermi–Dirac | yes, new |

Two rows are unchanged and five change, and the five are one change: the fields become operators, so their algebra is graded, their state space is built on a vacuum, and their ordering is a subtraction.

### 3. The photon

The potential is expanded in plane-wave modes with four polarisations, and the coefficients become operators obeying $[a_r(\vec k),a_s^{\dagger}(\vec k')]=\sigma_{\mathrm{met},r}\,\delta_{rs}\,\delta^{(3)}(\vec k-\vec k')$ with $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$. The input is the equal-time relation, with $\Pi_j=\partial_0A_j$ in the gauge $A_0=0$,
$$
[A_i(x,t),\Pi_j(y,t)]=i\frac{1}{2\pi}\,\delta_{ij}\,\delta^{(3)}(x-y),
$$
whose coefficient is the inverse quantum: multiplying the classical bracket by $i/(2\pi)$ gives the relation, once per canonical pair. The expansion reproduces it from $\sqrt{\frac{1}{2\pi}}$ per mode, the polarisation sum $\sum_r\sigma_{\mathrm{met},r}\epsilon_{ri}\epsilon_{rj}=\delta_{ij}$ and the momentum integral, and on the physical subspace the $\delta_{ij}$ becomes $\delta_{ij}-k_ik_j/k^2$. The timelike mode has $\sigma_{\mathrm{met},0}=-1$, so its norm is negative and the naive Fock space is not positive-definite; the Gupta–Bleuler condition $\bigl(a_0(\vec k)-a_3(\vec k)\bigr)|\Psi\rangle=0$ leaves the zero-norm combination $a_0^{\dagger}-a_3^{\dagger}$ to decouple, and the quotient is positive definite. One condition and its conjugate remove two of the four components, and the quotient removes the longitudinal-timelike pair: two transverse states survive.

### 4. The fermion

The Dirac field is promoted with equal-time anticommutators, and the mode operators obey $\{a_r(\vec p),a_s^{\dagger}(\vec p')\}=\{b_r(\vec p),b_s^{\dagger}(\vec p')\}=\delta_{rs}\delta^{(3)}(\vec p-\vec p')$, all others vanishing. The cell is the phase-space cell — one mode per unit volume of $(\vec x,\vec p)$, so a box of volume $V$ and momentum range $\mathrm d^3p$ holds $V\,\mathrm d^3p$ modes — and the field carries a unit per mode. The field is Grassmann-valued, so its bracket is symmetric and the anticommutator preserves it; the same sign is the energy's:
$$
H_{\text{commutator}}=\sum_r\int\mathrm d^3p\,E_{\vec p}\,(a_r^{\dagger}a_r-b_r^{\dagger}b_r),
\qquad
H_{\text{anticommutator}}=\sum_r\int\mathrm d^3p\,E_{\vec p}\,(a_r^{\dagger}a_r+b_r^{\dagger}b_r).
$$
The commutator's antifermion term enters with the wrong sign, so adding antifermions lowers the energy without bound; the anticommutator's two terms add and the spectrum is bounded below. Three independent requirements select it: bounded energy, microcausality (the anticommutator, not the commutator, vanishes at spacelike separation), and a positive-definite inner product. The exclusion is then algebraic: $\{a_r^{\dagger},a_s^{\dagger}\}=0$ gives $(a_r^{\dagger})^{2}=0$, so no two quanta occupy one mode.

### 5. The Fock space, the vacuum, and the one subtraction

The vacuum is annihilated by every annihilation operator, $a_r(\vec k)|0\rangle=b_r(\vec p)|0\rangle=0$, and the states are built by the creation operators; positivity makes it exist and irreducibility makes it unique. The two statistics are the bracket's signs read as two counting rules: the commutator gives Bose–Einstein with $n_r=0,1,2,\dots$ and symmetric many-particle signs, the anticommutator Fermi–Dirac with $n_r=0,1$ and antisymmetric ones, the boson's unbounded, the fermion's bounded by $(a_r^{\dagger})^2=0$. The two sectors act on one Fock space, their tensor product. The equations of motion are untouched, and the Hamiltonian is the normal-ordered Legendre transform; before ordering the photon's zero-point sum is $\sum_{\text{modes}}\tfrac12\nu$, quartically divergent, and the fermion's is negative because the filled sea contributes with the opposite sign, $E_0=-\sum_r\int\mathrm d^3p\,E_{\vec p}$ with $\delta^{(3)}(0)=V$. Normal ordering moves every $a^{\dagger}$ left of every $a$, with a sign per fermion transposition, and sets the constant to zero; the subtraction is a choice of the zero and not a cancellation, since a change of boundary conditions changes the mode count and leaves the Casimir energy $-\pi/(1440L^3)$ per unit area at separation $L$. It changes neither the equations of motion nor the algebra, only the constant. Sending $\varepsilon_{\mathrm{cls}}\to0$ makes $2\pi/i$ diverge, so the commutator must vanish faster and the Poisson bracket returns as $2\pi[A,B]/i$: the promotion is a deformation with the action quantum as its parameter.

### 6. The numbers the promotion leaves alone, counted

The "no" in the parameters row hides a question: how many numbers are there, and how would you know? **Two**, and only one of them is a coupling. The coupling $e$ appears **three times** — in the covariant derivative $\tilde\nabla_\Phi+2\pi ie\tilde A_\Phi$, in the current $J_{t}=e\rho_{\mathrm{chg}}$, and in the local transformation $\tilde A_\Phi\mapsto\tilde A_\Phi-\tfrac{1}{2\pi e}\tilde\nabla_\Phi\Gamma$.

**Of those three, two are algebra and one is physics.** The derivative carries $e$ upward and the transformation carries it downward with the reciprocal power, because the transformation must undo the derivative's shift — the product of the two is $-i\tilde\nabla_\Phi\Gamma$ with no $e$ left. So the transformation's appearance is the derivative's read backwards, and only the **current's** appearance is independent: nothing in the phase symmetry forces the connection to multiply $\varrho^{2}\cosh\theta_{\mathrm{rap}}$. **That is why "one constant" is falsifiable and not tautological** — the two algebraic appearances and the one physical appearance must turn out to be the same symbol.

**The mass is the contrast.** It appears **once**, in the mass term, because no symmetry protects it. So $e$ appears three times because it must and $m$ once because it must: **a constant's multiplicity is the fingerprint of what it is.**

**Each forbidden addition is a second symbol, named by the appearance it breaks.** A second coupling $e'$ takes the count to two; an axial admixture $e_A$ gives a piece that is conserved at $\nu_m=0$ and not for $\nu_m\neq0$, so one $e$ no longer sources the field; a contact term has no appearance in the local phase at all; a Pauli term is not produced by localising the phase, so its coefficient is free. **The slogan, corrected: one gauge coupling with three appearances, one mass with one — and two parameters, not one.**

## What the Article Does Not Claim

- It does not derive the substitution or choose the sign for a given field; it states the rule and applies it to the two carriers.
- It does not add a field, a symmetry or a dynamics: the statistics is the only new content, and the vacuum the only new object.
- It does not give the photon a positive-definite naive Fock space; Gupta–Bleuler and the quotient do that.

## Five-Sentence Summary

1. The promotion is one substitution, $\{\,,\,\}\to\frac{2\pi}{ih}[\,,\,]_{\pm}$, with the sign from the bracket's symmetry.
2. The graded bracket gives the commutator to two even fields and the anticommutator to two odd ones, so the sectors tensor together.
3. The photon's antisymmetric bracket gives the mode commutator, Gupta–Bleuler, and two transverse polarisations.
4. The fermion's symmetric bracket gives anticommutators carrying a unit, a spectrum bounded below and $(a_r^{\dagger})^2=0$, which is the exclusion principle.
5. The vacuum and the Fock space are the products, the normal ordering is the one subtraction with the Casimir $-\pi/(1440L^3)$ left behind, and no parameter, field or equation changes.

## One-Sentence Version

Replacing the classical bracket by $2\pi/i$ times the graded commutator turns the antisymmetric bracket into the photon's commutator with two transverse states and the symmetric one into the fermion's anticommutator with exclusion, and the vacuum and Fock space follow without a change of field, parameter or equation.

## What This Simplification Omits

- The conventions preamble, the checks list, the notation table and the further reading.

Kept: the substitution with its factor and sign; the count of the coupling's three appearances and the reason two are algebra and one is physics; the mass's single appearance as the fingerprint of an unprotected constant; the two-parameter correction to the "one parameter" slogan; the graded bracket; the table of what changes; the photon's mode commutator, equal-time bracket and Gupta–Bleuler count; the fermion's unit cell, energy sign and three requirements; and the vacuum, the normal ordering and the Casimir number.
