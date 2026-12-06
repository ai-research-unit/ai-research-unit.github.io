# __The Free Field's Second Quantisation: The Field Operator and the Fock Space (simplified)__

----> <a href="../articles_physics/the-free-fields-second-quantisation-the-field-operator-and-the-fock-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free field is an operator-valued distribution. The smearing makes it an operator, the canonical algebra
is the equal-time bracket, and the Fock space is the algebra's irreducible representation with a vacuum.

## The Load-Bearing Ideas

### 1. The field operator

$$
\phi_{\mathrm{fop}}(x)=\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{1}{\sqrt{2\omega_k}}
\left(a_{\mathrm{fop},k} e^{ikx}+b_{\mathrm{fop},k}^\dagger e^{-ikx}\right).
$$

The operator satisfies $(\Box-m^2)\phi_{\mathrm{fop}}=0$.

### 2. The smearing

$$
\phi_{\mathrm{fop}}(f)=\int\mathrm d^4x\,f(x)\phi_{\mathrm{fop}}(x).
$$

The field is a distribution; the smeared field is an operator.

### 3. The canonical algebra

$$
[\phi_{\mathrm{fop}}(f),\pi_{\mathrm{fop}}(g)]=i\int\mathrm d^3x\,f(x)g(x).
$$

The bracket is a commutator for integer spin and an anticommutator for half-integer spin.

### 4. The Fock representation

$$
|k_1,\dots,k_n\rangle
=a_{\mathrm{fop},k_1}^\dagger\cdots\,a_{\mathrm{fop},k_n}^\dagger|0\rangle .
$$

The representation is irreducible and has a vacuum.

### 5. The vacuum

$$
a_{\mathrm{fop},k}|0\rangle=0 .
$$

The vacuum is cyclic; every state is a polynomial in the creation operators applied to it.

### 6. The Hamiltonian and the charge

$$
H=\int\frac{\mathrm d^3k}{(2\pi)^3}\,\omega_k\,a_{\mathrm{fop},k}^\dagger\,a_{\mathrm{fop},k},\qquad
Q=\int\frac{\mathrm d^3k}{(2\pi)^3}\left(a_{\mathrm{fop},k}^\dagger\,a_{\mathrm{fop},k}-b_{\mathrm{fop},k}^\dagger\,b_{\mathrm{fop},k}\right).
$$

### 7. The statistics

The commutator gives Bose–Einstein; the anticommutator gives Fermi–Dirac. The Pauli principle is the anticommutator's.

### 8. The ledger

| column | the free field |
|---|---|
| operator | distribution |
| algebra | canonical |
| representation | Fock |
| vacuum | cyclic |
| statistics | the bracket's |

### 9. The classical limit is bosonic

The classical field is a coherent state's expectation: the mean is $O(1)$ and the spread is $\sqrt{\frac{h}{2\pi}}$, so the limit is a statement about the state and not an extra axiom. For a fermion the eigenvalue must anticommute with its operator, so the label is a Grassmann number and the "classical" field is nilpotent. The fermion therefore has **no ordinary classical limit**, and the spinor that solves the Dirac equation is a one-particle object, not a field's expectation. This is the statistics being consistent, not failing.

## What the Article Does Not Do

It does not add an interaction; the algebra is the free one. It does not construct a general representation.

## The Checks

The operator check: the smearing. The algebra check: the bracket. The representation check: the cyclic vacuum. The
Hamiltonian check: positive. The statistics check: the spin.

## The Bottom Line

One field operator, one canonical algebra, one Fock space.
