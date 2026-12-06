# __The Free Field's Second Quantisation: The Field Operator and the Fock Space__

----> <a href="../articles_physics_simplified/the-free-fields-second-quantisation-the-field-operator-and-the-fock-space_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Promotion article states the mode expansion and the bracket. What is the free field as an
operator, how is it smeared, what algebra does it satisfy, and how is the Fock space built from that algebra? The
questions are the details the Promotion article states and this one derives.

**The answer.**

$$
\boxed{\;
h_{\mathrm{fop}}(f)=\int\mathrm d^4x\,f(x)h_{\mathrm{fop}}(x),\qquad
[h_{\mathrm{fop}}(f),\pi_{\mathrm{fop}}(g)]=i\int\mathrm d^3x\,f(x)g(x),\qquad
\mathcal F=\text{the Fock representation}.\;}
$$

The free field is an operator-valued distribution; the smearing makes it an operator; the algebra is the canonical
algebra smeared; the Fock space is its representation. The bracket is the canonical one, between the field and its
conjugate momentum, and not between two fields.

**Where the result sits.**
This is the second band of [the Promotion
rung](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The rung's first
article states the quantisation; this one derives the operator, the smearing and the representation that the
quantisation assumes.

**What the article does not do.** It does not add an interaction; the algebra is the free one. It does not construct a
general representation; the Fock representation is the free one. It states the field operator, the algebra and the
Fock space.

## The Field Operator

The classical free field is a function. The quantum free field is an operator-valued distribution:

$$
h_{\mathrm{fop}}(x)=\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{1}{\sqrt{2\omega_k}}
\left(a_{\mathrm{fop},k} e^{ikx}+a_{\mathrm{fop},k}^\dagger e^{-ikx}\right).
$$

The single operator is the real scalar's: the free layer's $h$ is real, so the negative-frequency term creates the same
quantum the positive-frequency term annihilates. The operator is not a function of $x$ in the ordinary sense; it is a
distribution that becomes an operator only after smearing with a test function. The distinction is the first thing
the article establishes.

The field operator satisfies the free equation:

$$
(\Box-m^2)h_{\mathrm{fop}}(x)=0,
$$

because each mode satisfies it. The operator is therefore a solution of the free equation, with operator
coefficients.

## The Smearing

The smearing is the integral against a test function:

$$
h_{\mathrm{fop}}(f)=\int\mathrm d^4x\,f(x)h_{\mathrm{fop}}(x).
$$

The test function is a smooth function of compact support. The smeared field is an operator, and the algebra is the
algebra of the smeared fields.

The smearing is not a technicality. It is the statement that the field is a distribution, and the distributions are the
objects that have commutation relations. The smeared field's algebra is the canonical algebra.

## The Canonical Algebra

The canonical algebra is

$$
[h_{\mathrm{fop}}(f),\pi_{\mathrm{fop}}(g)]=i\int\mathrm d^3x\,f(x)g(x),
$$

with the conjugate momentum $\pi_{\mathrm{fop}}$. For the scalar, $\pi_{\mathrm{fop}}=\dot{h_{\mathrm{fop}}}$, and the algebra is the equal-time
commutator.

The algebra is the free one. It is the algebra of the free field, and it is the input to the Fock representation. The
interaction would change the algebra; the free layer has none.

The algebra is also the statement of the spin-statistics theorem: the bracket is a commutator for integer spin and an
anticommutator for half-integer spin. The choice is forced by the positivity of the energy.

## The Fock Representation

The Fock representation is built from a vacuum vector $|0\rangle$ and the creation operators:

$$
|k_1,\dots,k_n\rangle
=a_{\mathrm{fop},k_1}^\dagger\cdots\,a_{\mathrm{fop},k_n}^\dagger|0\rangle .
$$

The states are the $n$-particle states. The representation is irreducible, and it is the free field's.

The representation is the algebra's. The canonical algebra has many representations; the Fock representation is the one
with a vacuum and a positive energy. The choice is the free layer's, and it is unique.

## The Vacuum

The vacuum is the no-particle state:

$$
a_{\mathrm{fop},k}|0\rangle=0
$$

for every $k$. The state is cyclic: every state is a polynomial in the creation operators applied to the vacuum.

The vacuum is the representation's base point. The normal ordering is the choice of the vacuum as the zero of energy,
and the choice is the free layer's.

## The Hamiltonian and the Charge

The Hamiltonian is

$$
H=\int\frac{\mathrm d^3k}{(2\pi)^3}\,\omega_k\,a_{\mathrm{fop},k}^\dagger\,a_{\mathrm{fop},k},
$$

after normal ordering. The charge is

$$
Q=\int\frac{\mathrm d^3k}{(2\pi)^3}\left(a_{\mathrm{fop},k}^\dagger\,a_{\mathrm{fop},k}-b_{\mathrm{fop},k}^\dagger\,b_{\mathrm{fop},k}\right),
$$

for a complex field; the free layer's real scalar has no charge, and the second operator $b_{\mathrm{fop},k}$ appears only when
the scalar is complexified. The number operator is the integral of the creation-annihilation product.

The Hamiltonian and the charge are the free layer's two conserved operators. The Hamiltonian generates the time
translation; the charge generates the phase rotation.

## The Statistics

The statistics is the bracket's:

$$
[a_{\mathrm{fop},k},a_{\mathrm{fop},k'}^\dagger]=\delta(k-k')
\quad\text{or}\quad
\{a_{\mathrm{fop},k},a_{\mathrm{fop},k'}^\dagger\}=\delta(k-k').
$$

The commutator gives Bose–Einstein and the anticommutator gives Fermi–Dirac. The Pauli principle is the
anticommutator's: two fermions cannot occupy the same state. The Bose enhancement is the commutator's: two bosons can.

The statistics is the free layer's, and it is forced by the spin. The field operator's algebra is the free one, and
the algebra's representation is the Fock space.

## The Classical Limit Is Bosonic

**The claim.** The classical field is the expectation of the quantised field in a **coherent state**, and for a fermion that construction does not produce a commuting classical field at all. The correspondence principle holds for the photon and the scalar and fails *in kind* for the electron.

**The bosonic case.** For $a\lvert\alpha\rangle=\alpha\lvert\alpha\rangle$ the expectation of the field is the classical amplitude, the spread is $\sqrt{\frac{h}{2\pi}}$, and the limit $\varepsilon_{\mathrm{cls}}\to0$ is the statement that the mean is $O(1)$ while the spread vanishes. No separate axiom is needed: the coherent state *is* the bridge between the operator field and the classical one, and the limit reproduces the classical functional from which the quantisation started.

**The fermionic exception.** The annihilation operators anticommute, so a coherent state's eigenvalue must anticommute with the operator that produces it. The eigenvalue is therefore **Grassmann-valued**, and the "classical" fermion field is a nilpotent object with no numerical values.

**What the exception means.** The fermion has no ordinary classical limit. What is usually called the classical Dirac field — a spinor solving the Dirac equation — is a **one-particle** object, not a field's expectation value. The distinction matters because the two are routinely conflated: the one-particle picture is not the field's classical limit, and a limit that varies the constant at fixed particle number is a different operation from the one that takes the occupation numbers to infinity, which is $\varepsilon_{\mathrm{cls}}\to0$.

**Why it is not a defect.** It is the statistics' consequence. A commuting classical limit for a fermion would violate the anticommutator, so the Grassmann limit is the consistent one; the exception is the theory's consistency rather than its failure.

**What it changes for the framework.** The two sectors do not behave alike under the limit either: whatever carries the bosonic classical limit is the sector whose algebra element can be read as a field, and the fermionic sector's "classical" reading is restricted to the one-particle module.

## Five Checks

**The operator check.** The field is an operator-valued distribution. The check is the smearing.

**The algebra check.** The canonical algebra is the equal-time bracket. The check is the commutator.

**The representation check.** The Fock representation is irreducible and has a vacuum. The check is the cyclic vector.

**The Hamiltonian check.** The normal-ordered Hamiltonian is positive. The check is the spectrum.

**The statistics check.** The bracket gives the statistics. The check is the spin.

## The Field Operator's Modes

The field operator's modes are the free solutions. The positive-frequency modes multiply the annihilation operators
and the negative-frequency modes multiply the creation operators. The split is the vacuum's:

$$
h_{\mathrm{fop}}(x)=h_{\mathrm{fop}}^{(+)}(x)+h_{\mathrm{fop}}^{(-)}(x),
\qquad
h_{\mathrm{fop}}^{(+)}|0\rangle=0 .
$$

The split is the representation's, not the equation's. The equation has both frequencies; the vacuum chooses which is
annihilation and which is creation.

## The Algebra's Radius

The radius is the interaction. Inside are the free algebra, the Fock representation and the normal-ordered
Hamiltonian; outside are the interacting algebra, the Haag–Ruelle scattering and the interacting vacuum. The boundary
is the vertex.

## Summary

The free field is an operator-valued distribution; the smearing makes it an operator; the canonical algebra is the
equal-time bracket; the Fock representation is the algebra's irreducible representation with a vacuum. The Hamiltonian
and the charge are the free layer's conserved operators, and the statistics is the bracket's.

## Summary of Notation

| symbol | meaning |
|---|---|
| $h_{\mathrm{fop}}(x)$ | the field operator |
| $f$ | the test function |
| $a_{\mathrm{fop},k}$ | the annihilation operator |
| $b_{\mathrm{fop},k}$ | the second annihilation operator, for a complex scalar |
| $|0\rangle$ | the vacuum |
| $\mathcal F$ | the Fock space |

## Further Reading

- Rudolf Haag, *Local Quantum Physics* (Springer, 2nd ed. 1996), for the field as an operator-valued distribution and the algebra of observables.
- James Glimm and Arthur Jaffe, *Quantum Physics: A Functional Integral Point of View* (Springer, 2nd ed. 1987), for the smearing and the canonical algebra.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the mode expansion and the Fock space.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer quantisation.
