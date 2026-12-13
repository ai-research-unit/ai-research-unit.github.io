# __The Jordan–Wigner Transformation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-jordan-wigner-transformation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A spin-$\frac12$ chain and a chain of fermionic modes are one algebra read through two lists of generators, and the change between them is the map $\tilde C_j=(\prod_{k<j}\tilde Z_{\imath})2\pi\tilde S_{\Psi,+,j}$ with $\tilde Z_{\imath}=i\vec u_{\mathrm r}$ the site parity, at the axis the chain declares (the worked example is $\vec u_{\mathrm r}=\vec e_z$): the one-site case is an identity of the algebra, while the string is the tensor product of the one-site parities and is therefore not in $\mathbb B$ for $N\ge2$ — the biquaternion content of the transformation.

**Symbols:** $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k$ the spin of a site; $\tilde S_{\Psi,\pm}=\tilde S_{\Psi,x}\pm i\tilde S_{\Psi,y}$ the ladder elements; $\tilde Z_{\imath}=i\vec u_{\mathrm r}$ the site parity, spin-down value $-1$ occupied; $\tilde Z_{<j}=\prod_{k<j}\tilde Z_{\imath}$ the string, $\tilde Z_{<1}=e_t$; $\tilde C_j$ the mode and $\tilde C_j^{*}$ its star; $\tilde N_j=\tilde C_j^{*}\tilde C_j$ the site number; $J$ the XY coupling; $\bigotimes_j\mathbb B_j$ the chain algebra.

## The Load-Bearing Ideas

### 1. The one-site case is an identity, not a transformation

With $\tilde S_{\Psi,\pm}=\frac{1}{4\pi}(i\vec e_x\mp\vec e_y)$, the squares vanish because $(i\vec e_x\pm\vec e_y)^{2}=i^{2}\vec e_x^{2}\pm i(\vec e_x\vec e_y+\vec e_y\vec e_x)+\vec e_y^{2}=(-1)(-e_t)\pm0-e_t=0$, and the products are $\tilde S_{\Psi,+}\tilde S_{\Psi,-}=\frac{1}{8\pi^{2}}(e_t+i\vec u_{\mathrm r})$, $\tilde S_{\Psi,-}\tilde S_{\Psi,+}=\frac{1}{8\pi^{2}}(e_t-i\vec u_{\mathrm r})$ (at the worked example $\vec e_x,\vec e_y$, these read $e_t\pm i\vec e_z$). Hence $\tilde S_{\Psi,+}^{2}=0$, $\tilde S_{\Psi,-}^{2}=0$, $\{\tilde S_{\Psi,+},\tilde S_{\Psi,-}\}=\frac{1}{4\pi^{2}}e_t$ and $[\tilde S_{\Psi,+},\tilde S_{\Psi,-}]=i\frac{1}{4\pi^{2}}\vec e_z$. The pair is fermionic, and the commutator is not central: the centre is $\mathbb C e_t$, while $i\vec e_z$ is a Hermitian element of $\mathbb B_\Psi$. The one-site mode is $2\pi\tilde S_{\Psi,+}$: this is the one-site Jordan–Wigner transformation, an identity inside $\mathbb B$ rather than a transformation.

### 2. The many-site map, its anticommutators, and the inverse

For $N$ sites define $\tilde C_j=\tilde Z_{<j}2\pi\tilde S_{\Psi,+,j}$ and $\tilde C_j^{*}=\tilde Z_{<j}2\pi\tilde S_{\Psi,-,j}$, the second the star of the first because $\tilde Z_{\imath}^{*}=\tilde Z_{\imath}$ and $\tilde S_{\Psi,+,j}^{*}=\tilde S_{\Psi,-,j}$, with $\tilde Z_{<j}^{*}=\tilde Z_{<j}$ and $\tilde Z_{<j}^{2}=e_t$. Then $\{\tilde C_i,\tilde C_j\}=0$ and $\{\tilde C_i,\tilde C_j^{*}\}=\delta_{ij}e_t$, all three identities verified by exact computation on chains of up to four sites; the cancellation requires the sites be ordered, so the relative sign is carried by the string. The number and parity are one element read twice: $\tilde N_j=\tilde C_j^{*}\tilde C_j=\frac12(e_t-\tilde Z_j)$ and $\tilde Z_j=e_t-2\tilde N_j$, with the occupied value the spin-down value. The hopping identity $\tilde C_j^{*}\tilde C_{j+1}+\tilde C_{j+1}^{*}\tilde C_j=-\frac12((\vec e_x)_j(\vec e_x)_{j+1}+(\vec e_y)_j(\vec e_y)_{j+1})$ and the inverse $(i\vec e_x)_j=\tilde Z_{<j}(\tilde C_j+\tilde C_j^{*})$, $(i\vec e_y)_j=-i\tilde Z_{<j}(\tilde C_j-\tilde C_j^{*})$, $(i\vec e_z)_j=e_t-2\tilde N_j$ were verified bond by bond and site by site on the four-site chain. The asymmetry is visible: recovering a spin element requires the same string the mode carried.

### 3. The string is a product of one-site parities

$\tilde Z_{<j}=\prod_{k<j}\tilde Z_{\imath}=\prod_{k<j}(-1)^{n_{\imath}}$ with $(-1)^{n}=i\vec u_{\mathrm r}=2\pi\,2\tilde S_{\Psi,\mathrm r}$, so the string is the tensor product of one-site biquaternion parities, an element of $\bigotimes_{k=1}^{j-1}\mathbb B_{\imath}$. This explains both structural features at once: one site needs no string because the empty product is the identity, and the string is not in $\mathbb B$ for $N\ge2$ because it is a tensor product with at least one nontrivial factor, outside the diagonal copy of $\mathbb B$ — the algebra has no way to express a parity of one site inside another.

### 4. The map is a change of generators, graded by parity

The $3N$ spin elements generate the chain algebra and so do the $2N$ modes, so the two lists generate one algebra of complex dimension $4^{N}$, and the change between them is the transformation. The whole-chain parity $\prod_j\tilde Z_j$ is one element, the same on both lists — the transformation does not transport it because there is nothing to transport — and elements are even or odd by commuting or anticommuting with it; each $\tilde Z_j$ is even, each mode odd. The transformation respects that parity but not locality; it is a choice of square root, since the modes are odd and their products span the elements commuting with the whole-chain parity — at $N=2$ an algebra of complex dimension $8$. The string is also a multiplicative one-cocycle of the site ordering: $\tilde Z_{<j+1}=\tilde Z_{<j}\tilde Z_j$ and $\tilde Z_{<j}\tilde Z_{<i}^{-1}=\prod_{i\le k<j}\tilde Z_{\imath}$ for $i<j$, so the relative string of two sites is the parity of the interval between them.

### 5. Consequences for the chain

The hopping identity makes the XY Hamiltonian $H_{XY}=-J\sum_j((\vec e_x)_j(\vec e_x)_{j+1}+(\vec e_y)_j(\vec e_y)_{j+1})$ equal to $2J\sum_j(\tilde C_j^{*}\tilde C_{j+1}+\tilde C_{j+1}^{*}\tilde C_j)$, free in the modes and diagonalised by a Bogoliubov transformation in momentum space; the transverse-field Ising chain reaches the same form up to a pairing term $\tilde C_j\tilde C_{j+1}+\tilde C_j^{*}\tilde C_{j+1}^{*}$. For $N=2$ the two sides are one element with spectrum $\{-2J,0,0,+2J\}$: a non-degenerate lowest value, a non-degenerate highest, and a doubly degenerate zero — the free spectrum of two modes with hopping on. The nonlocality has a physical place, at the chain's ends: the whole-chain parity commutes with $H_{XY}$ but the boundary term distinguishes the two parity sectors. Not claimed: the transformation, the string, the anticommutators, the identities and the free solutions are all standard and transcribed with explicit signs; the biquaternion content is the one-site identity and the parity reading of the string.

## Five-Sentence Summary

1. One site already contains a fermionic mode: the ladder squares vanish and the anticommutator is $\frac{1}{4\pi^{2}}e_t$, so the one-site map is an identity.
2. For $N$ sites the mode carries the string $\tilde Z_{<j}=\prod_{k<j}i\vec u_{\mathrm r}$, giving the anticommutators $\{\tilde C_i,\tilde C_j\}=0$ and $\{\tilde C_i,\tilde C_j^{*}\}=\delta_{ij}e_t$.
3. Number and parity are one element, $\tilde Z_j=e_t-2\tilde N_j$, and the inverse map needs the same string.
4. The string is the tensor product of one-site parities, which is why one site needs none and why it lies outside $\mathbb B$ for $N\ge2$.
5. The two lists generate one algebra of dimension $4^{N}$, the transformation preserves parity but not locality, and the XY chain becomes free.

## One-Sentence Version

Jordan–Wigner is one algebra in two lists of generators, with the string being exactly the product of the one-site parities $i\vec u_{\mathrm r}$.

## What This Simplification Omits

- The introduction's advance list; the declared-axis and frame discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the one-site identities; the many-site map with anticommutators, number/parity, hopping and inverse; the parity reading of the string; the grading and cocycle; and the XY consequences with the two-site spectrum.
