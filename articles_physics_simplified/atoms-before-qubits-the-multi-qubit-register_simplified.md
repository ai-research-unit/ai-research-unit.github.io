# __Atoms Before Qubits: The Single-Occupancy Constraint of the Multi-Qubit Register (simplified)__

----> <a href="../articles_physics/atoms-before-qubits-the-multi-qubit-register.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The qubit register is not the tensor power of the mode space; it is one sector of the exterior algebra. With $n$ sites of two modes each, $W=\mathbb{C}^{2n}$ and $\dim\Lambda W=4^{n}$; the sector with exactly one occupied mode per site has dimension $2^{n}$ and is $S^{\otimes n}$.

## The Load-Bearing Ideas

### 1. Four dimensions, four questions

| $n$ | modes | $\dim\Lambda W=4^{n}$ | single occupancy $2^{n}$ | $\Lambda^{n}W=\binom{2n}{n}$ |
| --- | --- | --- | --- | --- |
| $1$ | $2$ | $4$ | $2$ | $2$ |
| $2$ | $4$ | $16$ | $4$ | $6$ |
| $3$ | $6$ | $64$ | $8$ | $20$ |
| $4$ | $8$ | $256$ | $16$ | $70$ |

$\Lambda^{n}W$ is *not* the register: it allows both fermions at one site and none at another. Exclusion alone does not exclude that — the two fermions sit in the two different modes of the site, $N_{i}=2$, which antisymmetry permits. The projector is the extra constraint.

### 2. The projector

The occupation number $N_{i}=\sum_{\epsilon}a_{i,\epsilon}^{\dagger}a_{i,\epsilon}$ defines the stratum $\mathcal{H}_{\mathrm{reg}}=\{\psi:N_{i}\psi=\psi\ \forall i\}$, with projector $\prod_{i}N_{i}(2-N_{i})$ — not $\prod_{i}N_{i}$, which annihilates an empty site but doubles a doubly occupied one. On the sector the creators $a_{i,0}^{\dagger},a_{i,1}^{\dagger}$ give $2^{n}$ independent vectors, so $\mathcal{H}_{\mathrm{reg}}\cong S^{\otimes n}$ as vector spaces.

### 3. The sign

Fermionic creators give the basis vectors the sign of the reordering permutation, so the isomorphism is graded; that sign is the parity carried by the chain algebra.

### 4. Why the constraint is not a restriction of the algebra

On the sector the bilinears generate $\otimes_{i}M_{2}(\mathbb{C})=M_{2^{n}}(\mathbb{C})$, exactly the register algebra: the constraint selects a module, not a smaller algebra. The same pattern as $\operatorname{Sym}^{2s}(S)\subset S^{\otimes 2s}$ and the Rarita–Schwinger constraints.

## What the Article Does Not Do

No field quantisation, no Jordan–Wigner derivation, no claim that the register *is* atoms, no bosonic case.
