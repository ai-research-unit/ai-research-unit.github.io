# __The Chain Algebra Is the Multi-Qubit Algebra: $\otimes_{j}\mathbb{B}_{j}\cong M_{2^{N}}(\mathbb{C})$ and the String as the Central Bit (simplified)__

----> <a href="../articles_physics/the-chain-algebra-is-the-multi-qubit-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A chain of $N$ sites each carrying $\mathbb{B}$ has algebra $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$, complex dimension $4^{N}$ and real dimension $8^{N}$. The centre of the real form is $\mathbb{C}^{\,2^{N-1}}$, a product of $2^{N-1}$ copies of $\mathbb{C}$: the one central bit of the two-site case is the first of a family.

**Symbols:** $N$ sites; $i_{S}$ subset products of central scalars with $i_{S}^{2}=(-1)^{|S|}$; $J_{N}=i^{\otimes N}$; $p_{j}=i\vec u_{j}$ the one-site parity; $P=\prod_{j}p_{j}$ the string.

## The Load-Bearing Ideas

### 1. The dimensions

| $N$ | $\dim_{\mathbb{C}}$ | $\dim_{\mathbb{R}}$ | $\dim_{\mathbb{R}}Z$ | central idempotents |
| --- | --- | --- | --- | --- |
| $1$ | $4$ | $8$ | $2$ | $1$ |
| $2$ | $16$ | $64$ | $4$ | $2$ |
| $3$ | $64$ | $512$ | $8$ | $4$ |
| $4$ | $256$ | $4096$ | $16$ | $8$ |

### 2. The central bits

The centre is spanned by the $2^{N}$ subset products $i_{S}$; the even ones are involutions and there are $2^{N-1}$ of them. Their atoms $\tfrac12(1\pm i_{S})$ are minimal central idempotents, hence superselection sectors: $N-1$ independent bits, not one. At $N=2$ the idempotents are $\tfrac12(1\pm J)$ with $J=i\otimes i$, splitting $\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}\cong M_{4}\oplus M_{4}$.

### 3. The string is not the central bit

$p_{j}=i\vec u_{j}$ is an involution at each site ($p_{j}^{2}=1$), and $P=\prod_{j}p_{j}$ is an involution for every $N$. At $N=2$,

$$
P=(i\vec u_{1})\otimes(i\vec u_{2})=-\vec u_{1}\otimes\vec u_{2},\qquad J_{2}=i\otimes i,
$$

different elements with different eigenspaces: $P$ separates even from odd mode number, $J_{2}$ separates the two matrix-algebra summands. They agree on the *sign*, not on the element.

### 4. What the chain adds and does not add

The chain adds the ordered cut: $N-1$ cuts, each a bipartition, which is the discrete area law — one bit per cut, $S_A\le\lvert\partial A\rvert\log2$. It does not add the single-occupancy constraint: the qubit register is a sector of the exterior algebra, not the whole mode space, and the projector that selects it, $\prod_iN_i(2-N_i)$, is separate from exclusion, which acts on modes.

## What the Article Does Not Do

No Jordan–Wigner construction, no derivation of the split, no Hamiltonian. It also does not identify the central bit with the string, and says why the identification fails.
