# __Two Spin-Half Particles in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/two-spin-half-particles-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two spin-$\frac12$ particles live in $\mathbb B\otimes_\mathbb C\mathbb B\cong M_4(\mathbb C)$, and the whole coupling is carried by one element: the exchange operator $F=\frac12(e_t\otimes e_t-\sum_\imath\vec e_\imath\otimes\vec e_\imath)$, whose spectral projectors $\tilde\Pi_{\mathrm{id,sym}}$ and $\tilde\Pi_{\mathrm{id,asym}}$ are exactly the triplet and singlet projectors and the spectral projectors of the total Casimir $\tilde S^{2}_{\Psi,\mathrm{tot}}=\frac{h^{2}}{4\pi^{2}}(e_t\otimes e_t+F)$.

**Symbols:** $\tilde S^{(1)}_{\Psi,k}=\tilde S_{\Psi,k}\otimes e_t$ and $\tilde S^{(2)}_{\Psi,k}=e_t\otimes\tilde S_{\Psi,k}$ the one-particle spins; $\tilde S_{\Psi,\mathrm{tot},k}=\tilde S^{(1)}_{\Psi,k}+\tilde S^{(2)}_{\Psi,k}$ the total; $\mathrm{Sc}$ the scalar part with $\mathrm{Sc}(x\otimes y)=\mathrm{Sc}(x)\mathrm{Sc}(y)$, $\mathrm{Sc}(e_t)=1$, $\mathrm{Sc}(\vec e_\imath)=0$; $\mathrm{Sc}_1,\mathrm{Sc}_2$ the partial scalar parts; $F$ the exchange operator; $\tilde\Pi_{\mathrm{id,sym}},\tilde\Pi_{\mathrm{id,asym}}$ the symmetric and antisymmetric projectors; $J_{\mathrm{ex}}$ the exchange constant; $s_{\mathrm{tot}},s_{\mathrm{tot},z}$ the coupled quantum numbers.

## The Load-Bearing Ideas

### 1. The arena, and the assumption behind it

The two-qubit algebra is $\mathbb B\otimes_\mathbb C\mathbb B\cong M_4(\mathbb C)$ with $(x\otimes y)(x_2\otimes y_2)=xx_2\otimes yy_2$ and $\mathrm{Sc}(x\otimes y)=\mathrm{Sc}(x)\mathrm{Sc}(y)$, so $4\mathrm{Sc}(e_t\otimes e_t)=4$; the two one-particle spins act on different slots and therefore commute, $[\tilde S^{(1)}_{\Psi,i},\tilde S^{(2)}_{\Psi,j}]=0$. A state is a Hermitian positive element with $\mathrm{Sc}=2^{-2}$ (unit weight, $4\mathrm{Sc}=1$ in the $4\times4$ image), and the pure product states are $\tilde\Pi_{\mathrm{id}}(\vec u_m)\otimes\tilde\Pi_{\mathrm{id}}(\vec u)$; the reductions $2\mathrm{Sc}_2$ and $2\mathrm{Sc}_1$ give the reduced states of the two particles. The tensor product is the composition rule the framework assumes, not one it derives — the single structural assumption of the whole article.

### 2. The total spin and its Casimir

$\tilde S_{\Psi,\mathrm{tot},k}=\frac{h}{4\pi}(i\vec e_k\otimes e_t+e_t\otimes i\vec e_k)$ closes on the one-particle algebra, $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\frac{h}{2\pi}\epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},\ell}$, because the cross-commutators vanish. $\tilde S^{2}_{\Psi,\mathrm{tot}}=(\tilde S^{(1)}_{\Psi})^{2}+(\tilde S^{(2)}_{\Psi})^{2}+2\sum_\imath\tilde S^{(1)}_{\Psi,k}\tilde S^{(2)}_{\Psi,k}$, where the first two terms are central and known, $(\tilde S^{(a)}_{\Psi})^{2}=\frac{3h^{2}}{16\pi^{2}}e_t\otimes e_t$, and the third is the coupling term — the only part that is not a sum of one-particle pieces.

### 3. The coupling term is the exchange operator

Each summand factorises as $\tilde S^{(1)}_{\Psi,k}\tilde S^{(2)}_{\Psi,k}=\frac{h^{2}}{16\pi^{2}}(i\vec e_k)\otimes(i\vec e_k)=-\frac{h^{2}}{16\pi^{2}}\vec e_k\otimes\vec e_k$, since $i^{2}=-1$, so $\sum_\imath\tilde S^{(1)}_{\Psi,k}\tilde S^{(2)}_{\Psi,k}=-\frac{h^{2}}{16\pi^{2}}\sum_\imath\vec e_\imath\otimes\vec e_\imath$. Defining $F=\frac12(e_t\otimes e_t-\sum_\imath\vec e_\imath\otimes\vec e_\imath)$ gives $\sum_\imath\tilde S^{(1)}_{\Psi,k}\tilde S^{(2)}_{\Psi,k}=\frac{h^{2}}{8\pi^{2}}F-\frac{h^{2}}{16\pi^{2}}e_t\otimes e_t$: the exchange operator is the algebraic carrier of the interaction. It satisfies $F^{2}=e_t\otimes e_t$, $F^{*}=F$, $4\mathrm{Sc}(F)=2$, $F\ne\pm e_t\otimes e_t$, and it swaps the factors; it commutes with every total spin operator, $[F,\tilde S_{\Psi,\mathrm{tot},k}]=0$. Hence the total Casimir is $\tilde S^{2}_{\Psi,\mathrm{tot}}=\frac{3h^{2}}{8\pi^{2}}e_t\otimes e_t+2(\frac{h^{2}}{8\pi^{2}}F-\frac{h^{2}}{16\pi^{2}}e_t\otimes e_t)=\frac{h^{2}}{4\pi^{2}}(e_t\otimes e_t+F)=2\frac{h^{2}}{4\pi^{2}}\tilde\Pi_{\mathrm{id,sym}}+0\cdot\tilde\Pi_{\mathrm{id,asym}}$: the coupled idempotents are its spectral projectors.

### 4. The four coupled states, their exchange symmetry and their reductions

$\tilde\Pi_{\mathrm{id,sym}}=\frac14(3e_t\otimes e_t-\sum_\imath\vec e_\imath\otimes\vec e_\imath)$ and $\tilde\Pi_{\mathrm{id,asym}}=\frac14(e_t\otimes e_t+\sum_\imath\vec e_\imath\otimes\vec e_\imath)$ are Hermitian, orthogonal and complete, with $4\mathrm{Sc}(\tilde\Pi_{\mathrm{id,sym}})=3$, $4\mathrm{Sc}(\tilde\Pi_{\mathrm{id,asym}})=1$ and vanishing cross scalar part. Diagonalising $\tilde S_{\Psi,\mathrm{tot},3}$ inside the symmetric subspace with $\tilde\Pi_{\mathrm{id},\pm}=\frac12(e_t\pm i\vec e_z)$ splits the triplet: $\tilde\Pi_{\mathrm{id},1,1}=\tilde\Pi_{\mathrm{id},+}\otimes\tilde\Pi_{\mathrm{id},+}$, $\tilde\Pi_{\mathrm{id},1,-1}=\tilde\Pi_{\mathrm{id},-}\otimes\tilde\Pi_{\mathrm{id},-}$, $\tilde\Pi_{\mathrm{id},1,0}=\tilde\Pi_{\mathrm{id,sym}}-\tilde\Pi_{\mathrm{id},1,1}-\tilde\Pi_{\mathrm{id},1,-1}$, $\tilde\Pi_{\mathrm{id},0,0}=\tilde\Pi_{\mathrm{id,asym}}$, four mutually orthogonal unit-weight idempotents resolving $e_t\otimes e_t$. Exchange gives $F\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=(-1)^{1-s_{\mathrm{tot}}}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, the two-particle instance of $(-1)^{s_1+s_2-s_{\mathrm{tot}}}$: the singlet is antisymmetric, the triplet symmetric. The reductions separate two classes:

| Coupled state | Reduced state | Kind |
| --- | --- | --- |
| $\tilde\Pi_{\mathrm{id},1,\pm1}$ | $\tilde\Pi_{\mathrm{id},\pm}$ (pure) | product |
| $\tilde\Pi_{\mathrm{id},1,0}$ | $\frac12e_t$ (maximally mixed) | correlated |
| $\tilde\Pi_{\mathrm{id},0,0}$ | $\frac12e_t$ (maximally mixed) | entangled, purity $\frac12$ |

The singlet belongs to both the coupled basis and the Bell basis, $\tilde\Pi_{\mathrm{id},0,0}=\tilde\Pi_{\mathrm{id},\epsilon}$ with $\epsilon=(+1,+1,+1)$; the coupled basis diagonalises $\tilde S^{2}_{\Psi,\mathrm{tot}}$ and $\tilde S_{\Psi,\mathrm{tot},3}$, the Bell basis diagonalises $\sigma_1\otimes\sigma_1$ and $\sigma_3\otimes\sigma_3$.

### 5. Heisenberg coupling and the singlet–triplet splitting

$\tilde H_\Psi=-J_{\mathrm{ex}}\sum_\imath\tilde S^{(1)}_{\Psi,k}\tilde S^{(2)}_{\Psi,k}=-\frac{h^{2}J_{\mathrm{ex}}}{8\pi^{2}}F+\frac{h^{2}J_{\mathrm{ex}}}{16\pi^{2}}e_t\otimes e_t$ is Hermitian, hence a legitimate observable, and its spectral decomposition is immediate: $\tilde H_\Psi=-\frac{h^{2}J_{\mathrm{ex}}}{16\pi^{2}}\tilde\Pi_{\mathrm{id,sym}}+\frac{3h^{2}J_{\mathrm{ex}}}{16\pi^{2}}\tilde\Pi_{\mathrm{id,asym}}$. So $E_{\text{triplet}}=-\frac{h^{2}J_{\mathrm{ex}}}{16\pi^{2}}$ with multiplicity $3$ and $E_{\text{singlet}}=+\frac{3h^{2}J_{\mathrm{ex}}}{16\pi^{2}}$ with multiplicity $1$, the splitting being $\frac{h^{2}}{4\pi^{2}}J_{\mathrm{ex}}$. For $J_{\mathrm{ex}}>0$ (ferromagnetic) the triplet lies lower; for $J_{\mathrm{ex}}<0$ (antiferromagnetic) the singlet lies lower. Not claimed: the singlet is not a single quaternion — the framework composes into $\mathbb B\otimes\mathbb B$, so no element of $\mathbb B$ alone can be an entangled pair — and the composition rule itself is assumed, not derived.

### 6. Why $\mathbb{B}\otimes\mathbb{B}$ is not a biquaternion algebra

$\mathbb{B}\otimes_{\mathbb R}\mathbb{B}\cong M_4(\mathbb R)$ is **sixteen-dimensional and not a division algebra**, so a product of two non-zero elements can vanish: **composition of two one-particle descriptions is not a one-particle description**. $n$ qubits need $M_{2^n}(\mathbb C)$; the **multi-qubit boundary is this dimensional failure**.

## Five-Sentence Summary

1. The arena is $\mathbb B\otimes_\mathbb C\mathbb B$, with the tensor product an assumed composition rule rather than a derived one.
2. The total spin closes on the one-particle algebra, and its Casimir contains one non-central part, the coupling term.
3. That coupling term is $\frac{h^{2}}{8\pi^{2}}F-\frac{h^{2}}{16\pi^{2}}e_t\otimes e_t$, so the exchange operator carries the interaction and its projectors are the copies of the identity.
4. The four coupled states are Hermitian idempotents; the outer triplet members reduce to pure states, the middle triplet member and the singlet to maximally mixed ones.
5. Heisenberg coupling splits triplet and singlet by $\frac{h^{2}}{4\pi^{2}}J_{\mathrm{ex}}$, and no single quaternion can be an entangled pair.

## One-Sentence Version

Two spin-$\frac12$ particles are one assumed tensor product in which a single exchange operator $F$ carries both the coupling and the singlet–triplet structure.

## What This Simplification Omits

- The introduction's roadmap; the explicit tensor-basis forms of the idempotents; the nilpotency and zero-divisor remarks; the Bell-basis detail; the literature comparison on the singlet; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the arena with its assumption; the total spin and Casimir; the exchange operator and coupling term; the four coupled idempotents with exchange signs and reductions; and the Heisenberg spectrum with the splitting.
