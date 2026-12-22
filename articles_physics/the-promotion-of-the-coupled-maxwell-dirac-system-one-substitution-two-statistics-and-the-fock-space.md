# __The Promotion of the Coupled Maxwell–Dirac System: One Substitution, Two Statistics, and the Fock Space__

----> <a href="../articles_physics_simplified/the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.


## Introduction

**What this article is.** The promotion slot of *Biquaternion Universe Quantum Electrodynamics*. It states the one
substitution that turns the classical coupled system into a quantum one, and it counts what the substitution changes.

**The claim.** One rule — the bracket replaced by $2\pi/(ih)$ times the graded commutator — produces two statistics.
The sign of the bracket decides which: the antisymmetric Poisson bracket promotes to a commutator and the symmetric
one to an anticommutator. The photon gets the commutator and the two transverse polarisations; the fermion gets the
anticommutator and the exclusion principle. The Fock space and the vacuum are the promotion's products.

**The answer.**

$$
\boxed{\;\{\,,\,\}\longrightarrow\frac{2\pi}{i}[\,,\,]_{\pm},
\qquad
[A,B]_{\pm}=AB\pm BA\;}
$$

The factor is the inverse quantum, $2\pi$ in the Original Planck Units, and the corpus writes it so.

**What it does not do.** It does not derive the substitution, and it does not choose the sign for a given field. It
states the rule, applies it to the two carriers of the category, and computes the vacuum and the Fock space.

**The count it also settles, and why it belongs here.** The promotion is the one move in the category that changes the
fields' nature and no number, so the article is the natural place to say **how many numbers there are and how a reader
knows**. §*What the Promotion Leaves Alone: One Coupling, Three Appearances, and the Terms Each Appearance Forbids* counts the coupling's appearances — **three**, in the covariant
derivative, the current and the local transformation — and shows that two of them are algebra and one is physics, so
that "one constant" is a statement about a coincidence and not a tautology. It also corrects the slogan: the theory
has **two** parameters, not one, and the mass's single appearance is the fingerprint of a constant no symmetry
protects.

**Standing.** The conventions are those of *Algebra and Element Conventions*: the metric is $\delta_{\imath\jmath}$ with four
$+1$, the weight is $(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), and the quantum is $2\pi$
throughout. The coupling is $2\pi e$, so the interaction term is $-(2\pi e)\bar{\tilde{Ξ}}_{\mathrm{sp}}\tilde A_\Phi\tilde{Ξ}_{\mathrm{sp}}$ and the vertex
is $eL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ once the $2\pi$ is absorbed into the charge's definition.

## The Substitution

**Why the factor.** The canonical pair obeys $[q,p]=i/(2\pi)$ in the corpus's units. Multiplying the classical bracket
by $i/(2\pi)$ reproduces that value, so the factor is fixed by the one commutation relation every other one is
modelled on.

**Why the sign is not free.** The bracket of two classical observables is antisymmetric for commuting fields and
symmetric for Grassmann fields. The promotion must preserve the symmetry, so an antisymmetric bracket promotes to the
commutator and a symmetric one to the anticommutator. The rule is one rule with a sign that the classical bracket
already carries.

**The graded bracket.** The two signs are one object. For fields of Grassmann parity $|A|$,

$$
[A,B]_{\mathrm{gr}}=AB-(-1)^{|A||B|}BA,
\qquad
\text{with } |A|=\begin{cases}0,&\text{Bose},\\1,&\text{Fermi}.\end{cases}
$$

Two even fields give $AB-BA$, the commutator; two odd fields give $AB+BA$, the anticommutator; an even and an odd
field give the commutator again. A fermion bilinear is even, so the two sectors commute and the Fock space is their
tensor product. The statistics is the parity's, and the bracket is one bracket with the sign the parity supplies.

**The coupling is not promoted.** The interaction term is $-(2\pi e)\bar{\tilde{Ξ}}_{\mathrm{sp}}\tilde A_\Phi\tilde{Ξ}_{\mathrm{sp}}$, and the promotion
changes the fields in it, not its coefficient. The $2\pi$ in the coupling and the $2\pi$ in the bracket are the
same constant in two places, and they are not multiplied: a vertex is an operator insertion and a bracket is a
commutator. This is why the promoted vertex is the classical one, $eL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$: the promotion adds no vertex of
its own, and the ordering is its only change to the product.

**What the map is not.** It is not an algebra homomorphism: the ordering of a product is the ambiguity, and normal
ordering is how the corpus records it. It is linear on the bracket as a bilinear operation, and it preserves the
algebraic relations up to terms of second order in the deformation. The factor is there so that the classical bracket is recovered as
$\varepsilon_{\mathrm{cls}}\to0$.

**What it does not change.** The equation of motion. The promoted field obeys the same Maxwell and Dirac equations,
now for operators. The promotion changes what the fields are, not what they are of. The one exception is the
ordering: the Hamiltonian is normal-ordered, and the ordering is where the vacuum energy is set to zero.

| what | classical | promoted | changed? |
|---|---|---|---|
| equations of motion | Maxwell, Dirac | the same, for operators | no |
| algebra of observables | commutative c-numbers | the graded bracket | yes |
| state space | the solution space | the Fock space on $v_0$ | yes |
| vacuum energy | zero, or an arbitrary constant | the zero-point sum, subtracted | yes, by the subtraction |
| ordering | irrelevant | normal ordering, a sign per fermion transposition | yes, new |
| parameters and vertex | $2\pi e$, $m$ | the same | no |
| statistics | not defined | Bose–Einstein or Fermi–Dirac | yes, new |

**Reading the table.** Two rows are unchanged and five change, and the five are one change: the fields become
operators, so their algebra is graded, their state space is built on a vacuum, and their ordering is a subtraction. A
promotion that altered the equations of motion would not be a promotion of the same system.

## The Photon

The potential is expanded in plane-wave modes,

$$
A_{\imath}(x)=\int\!\mathrm d^{3}k\sum_{r=0}^{3}
\left[\epsilon_{r\imath}(\vec k)\,a_r(\vec k)\,e^{ik\cdot x}
+\epsilon^{*}_{r\imath}(\vec k)\,a_r^{\dagger}(\vec k)\,e^{-ik\cdot x}\right],
$$

and the coefficients become operators with the mode commutator

$$
[a_r(\vec k),a_s^{\dagger}(\vec k')]
=\sigma_{\mathrm{met},r}\,\delta_{rs}\,\delta^{(3)}(\vec k-\vec k'),
\qquad
\sigma_{\mathrm{met}}=(-1,+1,+1,+1).
$$

**The equal-time bracket.** The promotion's input is the canonical relation, with $\Pi_j=\partial_0A_j$ in the gauge
$A_0=0$,

$$
[A_i(x,t),\Pi_j(y,t)]=i\frac{1}{2\pi}\,\delta_{ij}\,\delta^{(3)}(x-y).
$$

The coefficient is the inverse quantum. The substitution replaces the classical bracket by $2\pi/(ih)$ times the
commutator; solving for the commutator multiplies the classical bracket by $i/(2\pi)$, and
$\{A_i,\Pi_j\}=\delta_{ij}\delta^{(3)}$ gives the relation above. The factor appears once per canonical pair.

**The expansion reproduces it.** The mode expansion carries one factor $\sqrt{\frac{1}{2\pi}}$ per mode, the time derivative
brings $-i\omega$ and cancels the $1/(2\omega)$ of the measure, the polarisation sum is
$\sum_r\sigma_{\mathrm{met},r}\epsilon_{ri}\epsilon_{rj}=\delta_{ij}$, and the momentum integral is
$\int\mathrm d^3k\,e^{i\vec k\cdot(\vec x-\vec y)}/(2\pi)^3=\delta^{(3)}(\vec x-\vec y)$. The product is the bracket
above. On the physical subspace the $\delta_{ij}$ becomes $\delta_{ij}-k_ik_j/k^2$, the two transverse
polarisations, and the factor is untouched.

| mode $r$ | polarisation | $\sigma_{\mathrm{met}}$ | norm | in the physical subspace |
|---|---|---|---|---|
| 0 | timelike | $-1$ | negative | removed |
| 1, 2 | transverse | $+1$ | positive | kept |
| 3 | longitudinal | $+1$ | positive | removed with the timelike combination |

**The negative norm.** The timelike mode has $\sigma_{\mathrm{met},0}=-1$, so its norm is negative and the naive
Fock space has no positive-definite inner product. The covariant quantisation is Gupta–Bleuler: the subsidiary
condition

$$
\bigl(a_0(\vec k)-a_3(\vec k)\bigr)v_\Psi=0
$$

leaves the zero-norm combination $a_0^{\dagger}-a_3^{\dagger}$, which decouples. On the quotient by the zero-norm
states the physical subspace is positive definite and carries exactly the two transverse polarisations.

**Why two and not four.** Four components, one condition and its conjugate remove two, and the quotient removes the
remaining longitudinal-timelike pair. The count is the same count the field-equation slot makes with Gauss's law, read
in the mode basis. [The Fock Space of Electrodynamics](the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations.html)
states the construction in full.

## The Fermion

The Dirac field is promoted with equal-time anticommutators,

$$
\{\tilde\Xi_{\mathrm{fop},i}(X,t),\tilde\Xi_{\mathrm{fop},j}^{\dagger}(Y,t)\}
=\delta_{ij}\delta^{(3)}(X-Y),
$$

and the mode operators obey

$$
\{a_r(\vec p),a_s^{\dagger}(\vec p')\}=\delta_{rs}\delta^{(3)}(\vec p-\vec p'),
\qquad
\{b_r(\vec p),b_s^{\dagger}(\vec p')\}=\delta_{rs}\delta^{(3)}(\vec p-\vec p'),
$$

with all other anticommutators vanishing.

**The field's normalisation and the cell.** The mode operators carry $\delta^{(3)}$, so the field carries
a unit per mode and the product is the bare $\delta_{ij}\delta^{(3)}$ of the equal-time relation. The cell is the
phase-space cell: one mode per unit volume of $(\vec x,\vec p)$, which is the density the classical counting already
uses — the number of modes in a box of volume $V$ and momentum range $\mathrm d^3p$ is $V\,\mathrm d^3p$.

**The Grassmann sign.** The classical Dirac field is Grassmann-valued, so its bracket is symmetric under exchange.
Promoting it with the anticommutator preserves that symmetry, and the same sign is what gives the exclusion, which the
mode algebra below states. It is also the energy's sign:

$$
H_{\text{commutator}}=\sum_r\int\mathrm d^3p\,E_{\vec p}\,(a_r^{\dagger}a_r-b_r^{\dagger}b_r),
\qquad
H_{\text{anticommutator}}=\sum_r\int\mathrm d^3p\,E_{\vec p}\,(a_r^{\dagger}a_r+b_r^{\dagger}b_r).
$$

The commutator's antifermion term enters with the wrong sign, so adding antifermions lowers the energy without bound;
the anticommutator's two terms add, and the spectrum is bounded below.

**Why the anticommutator is forced.** Three requirements select it. The energy is bounded below only with the
anticommutator, because the commutator gives a spectrum unbounded in both directions. The commutator of two spinor
fields does not vanish at spacelike separation while the anticommutator does, which is microcausality. And the Fock
inner product is positive definite only with the anticommutator. The three are independent and all three point the
same way; the theorem is [The Spin–Statistics Theorem](the-spin-statistics-theorem-in-biquaternionic-form.html)'s.

**The exclusion principle.** $\{a_r^{\dagger},a_s^{\dagger}\}=0$ gives $(a_r^{\dagger})^{2}=0$: no two quanta occupy
one mode. The principle is an algebraic identity and not an extra rule.

## The Fock Space

The vacuum is annihilated by every annihilation operator,

$$
a_r(\vec k)v_0=0,\qquad b_r(\vec p)v_0=0,
$$

and the states are built by the creation operators. Positivity makes the vacuum exist; irreducibility makes it
unique. The two statistics are the bracket's: the commutator gives Bose–Einstein and the anticommutator Fermi–Dirac,
and the counts follow from the algebra and not from a separate postulate.

| statistics | bracket | occupation $n_r$ | many-particle sign |
|---|---|---|---|
| Bose–Einstein | commutator | $0,1,2,\dots$ | symmetric |
| Fermi–Dirac | anticommutator | $0,1$ | antisymmetric |

The table is the bracket's two signs read as two counting rules. The boson's $n_r$ is unbounded because
$[a^{\dagger},a^{\dagger}]=0$ imposes nothing; the fermion's is bounded by $(a_r^{\dagger})^2=0$. Both counts follow
from the algebra, and neither is an extra postulate.

**The two sectors are one space.** The photon's and the fermion's modes act on one Fock space, the tensor product of
the two. The category's later slots — the chain, the diagram, the thermodynamics — are written on that space, and
none of them adds a field: the promotion is the last place the content changes.

## The Equation of Motion

The photon obeys

$$
\tilde\nabla_\Phi\tilde F_{\mathrm{fop}}=-\tilde Z\,\tilde J_{\mathrm{fop}},
$$

and the fermion obeys the Dirac equation, now for the operator field. The Hamiltonian is the Legendre transform of the
same density, normal-ordered, and it generates the promoted time evolution:

$$
H=\int\mathrm d^{3}r\;\bigl(\Pi_{\imath}\partial_0A_{\imath}+\pi_{\tilde{Ξ}_{\mathrm{sp}}}\partial_0\tilde{Ξ}_{\mathrm{sp}}-\mathcal L\bigr)_{\text{normal-ordered}} .
$$

**The normal ordering.** It moves the annihilation operators to the right and sets the vacuum energy to zero. It is
the promotion's only subtraction, and it is exact because the promoted system is still the free one plus one vertex.

**The vacuum energy, counted.** Before ordering the photon's zero-point sum is $\sum_{\text{modes}}\tfrac12\nu$,
quartically divergent, and the fermion's is negative because the filled sea contributes with the opposite sign,
$E_0=-\sum_r\int\mathrm d^3p\,E_{\vec p}$ with $\delta^{(3)}(0)=V$. Normal ordering moves every $a^{\dagger}$ to
the left of every $a$, with a sign per fermion transposition, and sets the constant to zero. The subtraction is a
choice of the zero and not a cancellation: a change of boundary conditions changes the mode count and leaves the
finite residual, the Casimir energy $-\pi/(1440L^3)$ per unit area at separation $L$.

**What the ordering does not do.** It does not change the equations of motion, because a c-number commutes with every
operator, and it does not change the algebra. It changes only the constant, which is why the promotion's one
subtraction is exact.

## What the Promotion Leaves Alone: One Coupling, Three Appearances, and the Terms Each Appearance Forbids

The promotion changes what the fields **are** and leaves every number where it was. That raises a question the phrase "unchanged" hides: how many numbers were there, and how would a reader know? For the coupling the answer is a count of **appearances**, and the count is a consistency test rather than bookkeeping.

**The count, stated once.** The constant $e$ appears in exactly three displays.

$$
\underbrace{\tilde\nabla_\Phi+2\pi i\,e\tilde A_\Phi}_{\text{the covariant derivative}},
\qquad
\underbrace{J_{t}=e\,\rho_{\mathrm{chg}},\quad \rho_{\mathrm{chg}}=\varrho^{2}\cosh\theta_{\mathrm{rap}}}_{\text{the current}},
\qquad
\underbrace{\tilde A_\Phi\mapsto\tilde A_\Phi-\tfrac{1}{2\pi e}\tilde\nabla_\Phi\Gamma}_{\text{the local transformation}} .
$$

**The three appearances are two, plus one that is forced.** The derivative carries $e$ **once upward** and the transformation carries it **once downward**, and the two powers are reciprocal because the transformation must undo the derivative's shift: the derivative's $+ 2\pi i\,e\tilde A_\Phi$ meets the shift $-\frac{1}{2\pi e}\tilde\nabla_\Phi\Gamma$ and their product is $-i\tilde\nabla_\Phi\Gamma$, cancelling the field's phase rotation **with no $e$ left over**. A theory in which the two powers were not reciprocal would not have a group action, and the invariance would fail at second order in $\Gamma$. So the transformation's appearance is not independent evidence: **it is the derivative's appearance read backwards**, and the over-determination is what makes the count checkable by reading three lines.

**The current's appearance is the independent one, and it is a physical statement.** Nothing in the local phase forces the connection to multiply $\varrho^{2}\cosh\theta_{\mathrm{rap}}$; a different source would give a different theory with the same symmetry algebra. So of the three, **two are algebra and one is physics**, and "one constant" means that the physics one and the algebra two are the same symbol. That coincidence is the content of the claim, and it is why the claim is falsifiable rather than tautological.

**What the count forbids, one term at a time.** Each candidate addition is a candidate for a **second symbol**, and the test is which appearance it breaks:

| Addition | The symbol it introduces | The appearance it breaks |
|---|---|---|
| a second coupling $e'$ on a second current | $e'$ | none of the three, which is the point: it is a *second* constant and the count goes to two |
| an axial admixture $e_A\bar\Xi\,e_{\imath}\Xi\vec e_{\mathrm{spt}(\imath)}\vec e_z A_{\imath}$ | $e_A$ | the current's: $J_{t}$ becomes $e\rho_{\mathrm{chg}}$ **plus** an axial piece that survives at $\nu_m=0$ and not for $\nu_m\neq0$, so one $e$ no longer sources the field |
| a contact term between the two fields | a length, or a second $e$ | the transformation's: no local phase relates it, so it is a constant with no appearance in the symmetry |
| a Pauli term $\bar\Xi\bigl[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr]\Xi F_{\imath\jmath}$ | a second magnetic coupling | the derivative's: it is not produced by localising the phase, and its coefficient is free |

**The rule this yields is worth stating, because it generalises past QED.** *The number of appearances of a constant is fixed by the symmetry the constant serves, and a term that no symmetry forces is a free constant.* A gauge coupling must appear wherever the gauge symmetry acts — in the derivative, in the transformation, and in the source — because those are the three places the symmetry reaches. A mass has no symmetry to serve, so it appears **once**, in the mass term, and that single appearance is not a deficiency of the bookkeeping: it is the statement that nothing protects it.

**And the contrast is the sharpest thing here.** $e$ appears three times because it must; $m$ appears once because it must. **A constant's multiplicity is a fingerprint of what it is.** The framework's own account of this is the minimal-coupling article's, which says the coupling is one entry in the diagonal slot of the array and that of all the elements that fit there it is the only one a measurement requires — the potential being tested by two Aharonov–Bohm phases, the Josephson frequency, the Landau degeneracy and the Coulomb spectrum.

**One correction to the classical slogan.** "Classical QED has one parameter" is true of the **coupling** and false of the theory, which has two — $e$ and $m$, or in the framework's letters $e$ and $\nu_m$. The promotion changes neither, and its check on the parameters is therefore a check on **two** numbers and not one. The slogan is worth keeping only in the form that carries its own reason: **one gauge coupling, three appearances; one mass, one appearance.**

## What the Promotion Adds

**Structure, not number.** No parameter is multiplied by a new number: the content is the same before and after, and
the charge is the same charge. The promotion adds no field, no symmetry and no dynamics. It changes what the fields are
— operators instead of functions — and adds the statistics.

**The one new object.** The vacuum. It has no classical counterpart, it is what the normal ordering is defined
against, and it is the object the thermodynamics traces over. [The Thermodynamics of Electrodynamics](the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html)
takes it as its starting point.

**The classical limit.** Send $\varepsilon_{\mathrm{cls}}\to0$. The substitution's factor $2\pi/(ih)$ diverges, so the commutator must vanish
faster: the promoted fields commute to leading order, and the Poisson bracket is recovered from
$[A,B]/(i/(2\pi))$. The promotion is a deformation with $h$ the parameter, and the classical theory is its $\varepsilon_{\mathrm{cls}}\to0$
end.

## Checks

1. The factor. $2\pi/i$, the inverse quantum, written directly.
2. The sign. Antisymmetric bracket to commutator; symmetric to anticommutator.
3. The canonical pair. $[q,p]=i/(2\pi)$ reproduced.
4. The photon's modes. Four, with $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$.
5. The photon's bracket. $[A_i,\Pi_j]=i\frac{1}{2\pi}\delta_{ij}\delta^{(3)}$ at equal times.
6. The physical subspace. Two transverse polarisations after Gupta–Bleuler.
7. The fermion's modes. Anticommutators with $\delta^{(3)}$.
8. The cell. one mode per unit cell; $V\,\mathrm d^3p$ modes in the box.
9. The energy sign. $a^\dagger a-b^\dagger b$ for the commutator; $a^\dagger a+b^\dagger b$ for the anticommutator.
10. The three requirements. Energy bounded, microcausality, positivity.
11. The exclusion. $(a_r^{\dagger})^{2}=0$ from the algebra.
12. The vacuum. Annihilated by every $a$ and every $b$; unique.
13. The ordering. Zero-point sum subtracted; Casimir $-\pi/(1440L^3)$.
14. The parameters. Unchanged by the promotion — two of them, $e$ and $\nu_m$, and not one.
15. The appearances of the coupling. Three — the covariant derivative, the current, the local transformation — with the derivative's power and the transformation's reciprocal, so the third is forced by the first.
16. The independent appearance. The current's: the source is not fixed by the phase symmetry, so "one constant" is a statement of physics and not of algebra.
17. The multiplicity rule. A gauge coupling appears wherever the symmetry reaches; a mass appears once because no symmetry protects it.

## Summary

The promotion is one substitution: the classical bracket becomes $2\pi/(ih)$ times the graded commutator, with the
sign carried over from the bracket's symmetry. The photon's antisymmetric bracket gives the commutator, the
Gupta–Bleuler condition and two transverse polarisations; the fermion's symmetric bracket gives the anticommutator,
Fermi–Dirac statistics and the exclusion principle.

The vacuum and the Fock space are the promotion's products, and they are the objects every later slot is written on.
The promotion adds no parameter, no field and no dynamics: it changes what the fields are, and the statistics is the
only new content.

**What the two computations show.** The photon's bracket carries $\frac{1}{2\pi}$ per pair and its mode sum reproduces the
equal-time delta; the fermion's carries one mode per unit cell, the cell, and its anticommutator gives the exclusion. The
graded bracket's two signs are the two statistics, the normal ordering is the one subtraction, and the equations of
motion, the parameters and the vertex are unchanged.

**What "the parameters are unchanged" means, counted.** There are two of them, not one: the coupling $e$ and the mass frequency $\nu_m$. The coupling appears **three times** — in the covariant derivative, in the current and in the local transformation — and of those, two are algebra and one is physics, since nothing in the phase symmetry forces the connection to multiply $\varrho^{2}\cosh\theta_{\mathrm{rap}}$. The mass appears **once**, in the mass term, because no symmetry protects it. **A constant's multiplicity is the fingerprint of what it is**, and each forbidden addition to the theory is a candidate for a second symbol, named by the appearance it would break.

## Summary of Notation

| symbol | meaning |
|---|---|
| $[\,,\,]_{\pm}$ | commutator ($-$) or anticommutator ($+$) |
| $2\pi$ | the inverse quantum |
| $a_r,a_r^{\dagger}$ | photon annihilation and creation operators, mode $r$ |
| $b_r,b_r^{\dagger}$ | antifermion annihilation and creation operators |
| $\sigma_{\mathrm{met}}$ | the metric sign of the four photon modes, $(-1,+1,+1,+1)$ |
| $\Pi_{\imath}$ | the conjugate momentum, $\partial_0A_{\imath}$ in the gauge $A_0=0$ |
| $[\,,\,]_{\mathrm{gr}}$ | the graded bracket, $AB-(-1)^{\lvert A\rvert\lvert B\rvert}BA$ |
| $\lvert A\rvert$ | Grassmann parity: $0$ Bose, $1$ Fermi |
| $L$ | plate separation in the Casimir energy |
| $v_0$ | the vacuum, annihilated by every $a_r$ and $b_r$ |
| $\tilde\Xi_{\mathrm{fop}}$ | the promoted Dirac field |
| $e$ | the coupling, appearing in the covariant derivative, the current and the local transformation |
| $\nu_m$ | the mass frequency, the mass's single appearance in the equation |

## Further Reading

- [The Fock Space of Electrodynamics](the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations.html). The space, the vacuum and the two polarisations.
- [The Lagrangian and the Second Quantisation](the-lagrangian-and-the-second-quantisation.html). The same substitution stated for a general density.
- [The Promotion of the Free Fields](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The four canonical quantisations of the free layer.
- [Canonical Quantisation of the Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The photon's quantisation in the algebra.
- [Canonical Quantisation of the Dirac Field](the-spin-statistics-theorem-in-biquaternionic-form.html). The fermion's quantisation in the algebra.
- [Fock Space and Creation/Annihilation Operators](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html). The general construction.
- [The Spin–Statistics Theorem](the-spin-statistics-theorem-in-biquaternionic-form.html). Why the sign is forced.
- [The Photon in Biquaternionic Form](the-photon-in-biquaternionic-form.html). The quantised photon read as a particle.
- [The Thermodynamics of Electrodynamics](the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html). The vacuum the promotion builds, traced over.

