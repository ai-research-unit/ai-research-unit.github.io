# __The Modes Are the Factors: A Fermion Field as a Multi-Qubit Register (simplified)__

----> <a href="../articles_physics/the-modes-are-the-factors-of-a-multi-qubit-register.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A point label is not a tensor factor; a mode is. A thousand fermions, one per site with two values each (the grading's two values; any two-valued internal index would do), give a register of exactly $2^{1000}$ dimensions — one thousand qubits — inside a many-body space of $2^{2000}$.

**Symbols:** $\mathcal{B}$ the algebra bundle, one copy of $\mathbb{B}$ per point; $W=\bigoplus_iW_i$ the one-particle space, $N$ sites of two modes; $\Lambda W$ the antisymmetric algebra; $N_i=n_{i,0}+n_{i,1}$ the site occupation, eigenvalues $0,1,2$; $\Pi_{\mathrm{occ}}=\prod_iN_i(2-N_i)$ the projector onto one mode per site.

## The Load-Bearing Ideas

1. **The fibre is the algebra bundle, not the tangent bundle.** The identification of a fibre with $T_xM\oplus T_xM$ is a choice of frame; the frame is extra data.

2. **A sum is not a product.** $W=\bigoplus_iW_i$ has dimension $2N$ and its label selects a summand. $W=\bigotimes_iW_i$ would have dimension $2^{N}$ and its label would select a factor. A particle is somewhere, so the mode space is the sum.

3. **The product appears one level up, after the constraint.** $\Lambda W$ has dimension $4^{N}$; its single-occupancy sector is $\bigotimes_i\mathbb{C}^{2}$, dimension $2^{N}$. That sector is the register.

4. **Exclusion and the occupancy constraint are different.** Exclusion is the antisymmetry of $\Lambda W$: each *mode* is $0$ or $1$. It does not limit the *site*: two fermions in the two different modes of one site give $N_i=2$, which exclusion allows. The projector $N_i(2-N_i)$ is the extra constraint "exactly one mode occupied per site", and it — not exclusion — is what selects the register.

5. **The count at a thousand.** $2^{2000}\approx10^{602}$ for the full algebra, $2^{1000}\approx10^{301}$ for the register, $\binom{2000}{1000}\approx10^{600}$ for the fixed-particle-number space. Three questions, three numbers; the proposal asks the second.

6. **Curvature adds gluing and no count.** Transition functions are inner automorphisms; the holonomy moves each site's factor by a Möbius map, so it moves the register by the tensor product of $N$ such maps. Which register is *called* the register changes; how many factors there are does not.

7. **The isomorphism is graded.** $\Pi_{\mathrm{occ}}\Lambda W$ and $\bigotimes_i\mathbb{C}^{2}$ are isomorphic as vector spaces, both of dimension $2^{N}$; the operator algebras are not the same. Fermionic creators anticommute, so odd operators at different sites anticommute, and the Jordan–Wigner string is the nonlocal sign that turns the graded product into the plain one.

8. **The continuum needs a cutoff.** Local algebras of type $\mathrm{III}_{1}$ have no canonical tensor factorisation; the split property gives only an approximate one. Every multi-qubit count in the corpus is made after a truncation, and the truncation is physical input.

## One-Sentence Version

Points supply sites, modes supply factors, and the single-occupancy projector — not exclusion, which acts on modes and not on sites — is what turns one into the other; so a thousand fermions give exactly a thousand qubits, provided the modes are truncated.

## What This Simplification Omits

The bundle's transition functions in detail, the proof of the sector isomorphism, the graded-product table, the holonomy statement, the three-way comparison at $N=2$, and the discussion of why the site factorisation is not canonical in the continuum.
