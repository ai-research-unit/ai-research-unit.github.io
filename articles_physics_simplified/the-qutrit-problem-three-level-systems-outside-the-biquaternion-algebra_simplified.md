# __The Qutrit Problem: Three-Level Systems Outside the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A three-level system is not a module of $\mathbb B\cong M_2(\mathbb C)$: every unital finite-dimensional module has dimension $2k$, every nilpotent has square zero, and at most two orthogonal idempotents exist — three independent obstructions — so the qutrit lives only in the tensor square as $\operatorname{sym}^{2}V$ with $4=3+1$, at the cost of one extra level and the larger algebra $M_4(\mathbb C)$.

**Symbols:** $V=\mathbb C^{2}$ the defining module of column vectors; $M\cong V^{\oplus k}$ a general module with $\dim_{\mathbb C}M=2k$; $\mathbb B\cong M_2(\mathbb C)$ of complex dimension $4$ and real dimension $8$; $\mathbb B_\Psi$ its Hermitian sector of real dimension $4$; $S_+$ a raising operator; $n$ a nilpotent element; $\operatorname{Sc}$ the scalar part; $\det$ the determinant; $P_i$ orthogonal idempotents; $W=\operatorname{span}_{\mathbb C}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ the scalar-free part; $\mathrm{ad}_x$ the adjoint action; $\mathfrak{su}(2)$ the Lie algebra of the $i\vec e_{\imath}$; $J_+$ the spin-one raising matrix; $V\otimes V\cong\operatorname{sym}^{2}V\oplus\Lambda^{2}V$; $P_{\mathrm{sym}}=\frac14(3e_t\otimes e_t-\sum_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$.

## The Load-Bearing Ideas

### 1. Obstruction one: no three-dimensional module

A three-level system needs three independent states and hence a three-dimensional complex space, but the classification $M\cong V^{\oplus k}$ with $\dim_{\mathbb C}M=2k$ forbids it. Dropping unitarity of the action, a three-dimensional action exists and is unique up to isomorphism: on $\mathbb C^{3}=\mathbb C^{2}\oplus\mathbb C$ let $x\cdot(u\oplus w)=xu\oplus0$, the image of $\mathbb B$ in $M_3(\mathbb C)$ being $M_2(\mathbb C)\oplus0$, $x\mapsto\begin{pmatrix}x&0\\0&0\end{pmatrix}$. The embedding is a homomorphism but the third level is inert — every algebra element annihilates it — and the shift connecting the third level to the others, $\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}$, is not in the image: the image is eight real dimensions inside the eighteen of $M_3(\mathbb C)$, and the ten real dimensions outside it are exactly the operators involving the third level (eight connecting it, two diagonal). The embedding is unique up to conjugation by the double centraliser theorem, so no cleverer three-dimensional action exists: $\mathbb B$ can act on three levels only as a qubit plus an invisible spectator.

### 2. Obstruction two: the ladder stops at two rungs

A two-level ladder has $S_+^{2}=0$, and in the algebra this follows from Cayley–Hamilton: for any $2\times2$ matrix $n$ with $2\operatorname{Sc}(n)=0$ and $\det(n)=0$, $n^{2}-2\operatorname{Sc}(n)n+\det(n)I=0$, hence $n^{2}=0$, so every nilpotent element of $\mathbb B$ has square zero — in the algebra $(i\vec e_x-\vec e_y)^{2}=0$ for the raising element, and $(\tilde S_{\Psi,+})^{2}=0$ for the spin operator. A three-level ladder instead has two rungs and index three: $J_+\neq0$, $J_+^{2}\neq0$, $J_+^{3}=0$, verified explicitly, and the shift matrix above shares the property. In the Jordan picture a ladder over $d$ levels is one block of size $d$; $\mathbb B$ has blocks of size at most two, so the chain has at most one step.

### 3. Obstruction three: at most two orthogonal idempotents

A three-outcome projective measurement is a resolution $P_1+P_2+P_3=e_t$ with $P_iP_j=\delta_{ij}P_i$, impossible here: idempotents in $M_2(\mathbb C)$ have ranks $1$ or $2$, orthogonal idempotents have additive ranks, and $\operatorname{rank}(e_t)=2$, so at most two nonzero terms occur. The statement concerns projective measurements and must not be overstated: a three-outcome POVM, three positive elements $E_1+E_2+E_3=e_t$ without orthogonality, does exist — the qubit trine measurement is the standard example — but the sharp, repeatable three-outcome projection does not.

### 4. The adjoint action is a Lie-algebra module only

The three-dimensional space $W$ does carry spin one under $\mathrm{ad}_{\tilde S_{\Psi,k}}(ie_l)=[\tilde S_{\Psi,k},ie_l]=i\frac{1}{2\pi}\epsilon_{kln}ie_m$, but something must distinguish this from a module action, and the difference is multiplicativity: an algebra representation needs $\mathrm{ad}_{xy}=\mathrm{ad}_x\mathrm{ad}_y$, whereas the adjoint action is a derivation, $\mathrm{ad}_x(yz)=\mathrm{ad}_x(y)z+y\mathrm{ad}_x(z)$. The failure is explicit: with $i\vec e_x=\sigma_1$ and $i\vec e_y=\sigma_2$, $\mathrm{ad}_{i\vec e_x}(\mathrm{ad}_{i\vec e_x}(i\vec e_y))=[i\vec e_x,[i\vec e_x,i\vec e_y]]=+4i\vec e_y\neq0$ while $\mathrm{ad}_{(i\vec e_x)^{2}}(i\vec e_y)=[e_t,i\vec e_y]=0$. So the qutrit is a module of $\mathfrak{su}(2)$ — whose three-dimensional irreducible representation is the adjoint — not of the associative algebra $\mathbb B$: the kinematics of angular momentum, rotations, Clebsch–Gordan coefficients and spin-one state geometry are available, the qutrit algebra of observables inside $\mathbb B$ is not.

### 5. The dynamical count

The observables are $\mathbb B_\Psi$, of real dimension four, with $*$-unitary exponentials forming $\mathrm U(2)$, of real dimension four; a three-level system admits $\mathrm U(3)$ of real dimension nine. The comparison is decisive:

| Object | Real dimension | Needed for the qutrit |
| --- | --- | --- |
| $\mathbb B_\Psi$ | $4$ | $9$ ($\mathrm U(3)$) |
| $\mathbb B$ | $8$ | $9$ ($\mathrm U(3)$) |
| $\operatorname{Der}(\mathbb B)$ | $6$ | $8$ ($\mathrm{SU}(3)$) |

Even the whole algebra regarded as a real Lie algebra is too small to contain $\mathrm U(3)$, and its derivation algebra is smaller than $\mathrm{SU}(3)$; no copy of the qutrit's dynamical algebra fits inside $\mathbb B$. The remaining $\mathrm U(3)$ operations — those changing alignment without changing spin direction, and those mixing the two transition frequencies independently — are not in $\mathbb B$, though they are available in the tensor square, where the qutrit observables generate $M_3(\mathbb C)$. This identifies what a three-level system is for: its classical spin-one content is described by $\mathbb B$ through the adjoint action; its genuinely three-level content, the alignment degrees of freedom, is not.

### 6. What is available: three levels in the tensor square, and the cost

The Clebsch–Gordan rule $V\otimes V\cong\operatorname{sym}^{2}V\oplus\Lambda^{2}V$ with $4=3+1$ gives the qutrit as $\operatorname{sym}^{2}V$, the triplet of the two-spin problem; in the framework $\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C)$ with the four basis states of two spin-$\frac12$ particles, the projector is $P_{\mathrm{sym}}=\frac14(3e_t\otimes e_t-\sum_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$, and $\tilde F_{\imath}=\frac{1}{4\pi}(i\vec e_{\imath}\otimes e_t+e_t\otimes i\vec e_{\imath})$ acts irreducibly on $\operatorname{sym}^{2}V$ and annihilates $\Lambda^{2}V$. The restricted raising operator is $(\tilde S_{\Psi,+}^{(1)}+\tilde S_{\Psi,+}^{(2)})|_{\operatorname{sym}^{2}V}=\frac{1}{2\pi}J_+$ with $J_+\lvert1,0\rangle=\sqrt2\frac{1}{2\pi}\lvert1,1\rangle$ and $J_+\lvert1,-1\rangle=\sqrt2\frac{1}{2\pi}\lvert1,0\rangle$, verified by restriction; the products of $I_3,F_1,F_2,F_3$ of length up to three have real span of dimension $18=\dim_{\mathbb R}M_3(\mathbb C)$, as the density theorem requires. Three prices are paid: one extra level, since four levels must be projected to three by $P_{\mathrm{sym}}$ or an exchange-symmetry superselection rule; a larger algebra, from complex dimension $4$ to $16$; and a changed notion of elementary, since the qutrit's observables are elements of a sector selected by a projector and the sector is not closed under multiplication. The last controls the geometry: the qutrit state space is the positive unit-trace part of the projected sector, not the unit-weight slice of a cone in $\mathbb B_\Psi$; its boundary is cut by the cubic $\det\rho=0$ and the largest ball it contains has half the radius. Not claimed: the standard qutrit formalism is fully available in the tensor square — three orthonormal levels, spectral projectors, raising and lowering, the spin vector, coherent states, even the Gell-Mann basis and $\mathrm U(3)$ as polynomials — but it is not in $\mathbb B$; and the general pattern needs $2s$ factors for spin $s$, with $\dim_{\mathbb C}\operatorname{sym}^{n}V=n+1$.

## Five-Sentence Summary

1. A three-level system requires a three-dimensional complex space, and every unital $\mathbb B$-module has dimension $2k$.
2. The three obstructions are the level count, the nilpotency ceiling $n^{2}=0$ from Cayley–Hamilton, and the rank count that allows at most two orthogonal idempotents.
3. The adjoint action on $W$ is a module of $\mathfrak{su}(2)$ but only a derivation, not an algebra action, so it supplies kinematics without a qutrit algebra of observables.
4. The dynamical count $4<9$, $8<9$, $6<8$ confirms that no copy of $\mathrm U(3)$ or $\mathrm{SU}(3)$ fits inside $\mathbb B$.
5. The qutrit exists in the tensor square as $\operatorname{sym}^{2}V$ with $4=3+1$, at the price of an extra level and the algebra $M_4(\mathbb C)$.

## One-Sentence Version

Three-level systems lie outside the biquaternion algebra by three independent structural obstructions and can be represented only in the tensor square, where the qutrit is the symmetric triplet of two spin-$\frac12$ factors.

## What This Simplification Omits

- The module-classification proof; the full proof of the embedding proposition; the comparison with the standard qutrit formalism in full; the higher-spin counting table and the virtues section; the notation table and further reading.

Kept: the claim; the symbol list; the three obstructions with their numbers; the adjoint-action distinction; the dimension table; the tensor-square construction with its ladder matrix elements and three costs; and the cone-slice caveat.
