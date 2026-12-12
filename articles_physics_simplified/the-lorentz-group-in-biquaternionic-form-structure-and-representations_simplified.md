# __The Lorentz Group in Biquaternionic Form: Structure and Representations (simplified)__

----> <a href="../articles_physics/the-lorentz-group-in-biquaternionic-form-structure-and-representations.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The group of unit-norm biquaternions is $SL(2,\mathbb{C})$; its real Lie algebra splits into two commuting $\mathrm{SU}(2)$ copies only after complexification, its finite-dimensional representations are labelled by a pair $(m,n)$ of half-integers of dimension $(2m+1)(2n+1)$, and the two-to-one cover decides which of them descend to the Lorentz group and which are genuine spin representations.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## The Load-Bearing Ideas

### 1. The boosts do not close: the composition law

For two boosts about $\vec u_x$ and $\vec u_y$, with $c_i=\cosh(\theta_{\mathrm{bst},i}/2)$ and $s_i=\sinh(\theta_{\mathrm{bst},i}/2)$ — the $\theta_{\mathrm{bst},i}$ are the boosts' rapidities, $\theta_{\mathrm{rap},i}=2\theta_{\mathrm{bst},i}=\operatorname{artanh}\lvert\vec v_i\rvert$ — using $\vec u_x\vec u_y=-\vec u_x\cdot\vec u_y+\vec u_x\times\vec u_y$,

$$
\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}=\underbrace{\bigl(c_1c_2+s_1s_2\,\vec u_x\cdot\vec u_y\bigr)+i\bigl(c_1s_2\vec u_y+s_1c_2\vec u_x\bigr)}_{\text{Hermitian}}-\underbrace{s_1s_2\,\vec u_x\times\vec u_y}_{\text{anti-Hermitian}}.
$$

The product is Hermitian — that is, a boost — if and only if $\vec u_x\times\vec u_y=0$, i.e. iff the two boosts are collinear (or one rapidity vanishes); since both factors are Hermitian, the product is Hermitian exactly when they commute. So two boosts combine to a boost exactly when they are collinear; otherwise their product is a boost together with a rotation. That residual rotation is the Thomas–Wigner rotation, with angle fixed by

$$
\tan\frac{\theta_{\mathrm{wgn}}}{2}=\frac{\sinh\frac{\theta_{\mathrm{bst},1}}{2}\sinh\frac{\theta_{\mathrm{bst},2}}{2}\sin\theta}{\cosh\frac{\theta_{\mathrm{bst},1}}{2}\cosh\frac{\theta_{\mathrm{bst},2}}{2}+\sinh\frac{\theta_{\mathrm{bst},1}}{2}\sinh\frac{\theta_{\mathrm{bst},2}}{2}\cos\theta},
$$

$\theta$ the angle between the directions, the axis being the line through $\vec u_x\times\vec u_y$ — reversing the order of the boosts reverses the sense of the rotation and leaves the angle unchanged. The composite rapidity obeys $\cosh\theta_{\mathrm{rap},\mathrm c}=\cosh\theta_{\mathrm{bst},1}\cosh\theta_{\mathrm{bst},2}+\sinh\theta_{\mathrm{bst},1}\sinh\theta_{\mathrm{bst},2}\cos\theta$. Special cases: collinear boosts give $\theta_{\mathrm{wgn}}=0$, with rapidities adding at $\theta=0$ and subtracting at $\theta=\pi$; one trivial boost gives $\theta_{\mathrm{wgn}}=0$; small velocities give $\theta_{\mathrm{wgn}}\approx\tfrac12\lvert\vec v_1\times\vec v_2\rvert$, the leading Thomas-precession angle, which for two boosts of $0.01\,c$ at right angles is $\theta_{\mathrm{wgn}}\approx5.0\times10^{-5}$; and as both rapidities go to infinity at fixed $\theta\in(0,\pi)$, $\theta_{\mathrm{wgn}}\to\theta$, the angle between the two boost directions. A boost and a rotation do not commute either: $\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ and $\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}$ differ by the rotation $\tilde u_{\mathrm r}^{-1}\tilde U_{\Psi,\mathrm b}^{-1}\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}$.

### 2. The Lie algebra, and the bracket that is the non-closure

The real algebra is $\mathrm{G}=\{M\in M_2(\mathbb{C}):\operatorname{tr}M=0\}$, of real dimension $6$, spanned by the rotation generators $\vec e_{\imath}$ (anti-Hermitian, in $\mathbb{B}_H$) and the boost generators $B_{\mathrm{boost},k}=i\vec e_{\imath}$ (Hermitian, in $\mathbb{B}_\Psi$), with

$$
[\vec e_j,\vec e_{\imath}]=2\varepsilon_{j\imath l}\vec e_l,\qquad [\vec e_j,B_{\mathrm{boost},k}]=2\varepsilon_{j\imath l}B_{\mathrm{boost},l},\qquad [B_{\mathrm{boost},j},B_{\mathrm{boost},k}]=-2\varepsilon_{j\imath l}\vec e_l .
$$

The first two say the rotations form the compact subalgebra $\mathrm{SU}(2)\cong\mathrm{SO}(3)$ and the boosts transform as a vector under it; the third is the infinitesimal statement that the boosts do not close — the bracket of two boost generators is a rotation generator, which is the Lie-algebraic origin of the Thomas–Wigner rotation. The Killing form is diagonal in that basis, $B(\vec e_j,\vec e_{\imath})=-16\delta_{j\imath}$, $B(B_{\mathrm{boost},j},B_{\mathrm{boost},k})=+16\delta_{j\imath}$, $B(\vec e_j,B_{\mathrm{boost},k})=0$, with inertia $(3,3)$ — negative definite on the compact part, positive definite on the boost directions, which is the Lie-algebraic expression of non-compactness. The exponential is neither injective nor surjective (an $M$ maps to $e_t$ exactly when it is diagonalisable with eigenvalues in $2\pi i\mathbb{Z}$; a matrix with a nontrivial Jordan block and eigenvalue $-1$ is no exponential), but every unit element is a product $\exp(M)\exp(N)$ by the Cartan decomposition.

### 3. Two $\mathrm{SU}(2)$ halves, after complexification only

With $\mathsf{i}$ the complexification unit — a formal scalar, not the scalar imaginary $i\in\mathbb{B}$ — and $N_{\imath,\pm}=\tfrac12(\vec e_{\imath}\pm\mathsf{i}B_{\mathrm{boost},k})$,

$$
[N_{j,+},N_{\imath,+}]=2\varepsilon_{j\imath l}N_l^{+},\qquad [N_{j,-},N_{\imath}^{-}]=2\varepsilon_{j\imath l}N_l^{-},\qquad [N_{j,+},N_{\imath}^{-}]=0,
$$

so $\mathrm{G}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathrm{SL}(2,\mathbb{C})\oplus\mathrm{SL}(2,\mathbb{C})$, the self-dual and anti-self-dual halves. The rotations are the diagonal combination $\vec e_{\imath}=N_{\imath,+}+N_{\imath}^{-}$ and the boosts the off-diagonal $B_{\mathrm{boost},k}=\tfrac{1}{\mathsf{i}}(N_{\imath,+}-N_{\imath}^{-})$: a rotation is an equal rotation in both factors, a boost an opposite one in each — which is the algebraic reason the rotation group is compact and the boosts are not. The real algebra $\mathrm{G}$ is simple and is not itself a sum of two ideals; the splitting occurs only after complexification. Parity exchanges the two factors, $N_{\imath,+}\leftrightarrow N_{\imath}^{-}$, an outer automorphism and not an element of $SO^{+}(1,3)$, and sends $(m,n)$ to $(p,q)$ — the algebraic origin of the chirality operator of the Weyl spinors.

### 4. The representations, and the dictionary

The finite-dimensional irreducibles are the outer tensor products $(m,n)=V_m\boxtimes V_n$ with $m,n\in\tfrac12\mathbb{Z}_{\ge0}$ and $\dim_{\mathbb{C}}(m,n)=(2m+1)(2n+1)$, the labels being the highest weights of the two halves — first index the holomorphic, second the antiholomorphic.

| representation | dimension | object |
|---|---|---|
| $(0,0)$ | $1$ | Lorentz scalar |
| $(\tfrac12,0)$ | $2$ | left-handed Weyl spinor |
| $(0,\tfrac12)$ | $2$ | right-handed Weyl spinor |
| $(\tfrac12,\tfrac12)$ | $4$ | four-vector (the algebra as a module) |
| $(1,0)$ | $3$ | self-dual antisymmetric 2-form |
| $(0,1)$ | $3$ | anti-self-dual antisymmetric 2-form |
| $(1,0)\oplus(0,1)$ | $6$ | adjoint representation |
| $(1,1)$ | $9$ | symmetric traceless rank-2 tensor |

The Dirac spinor is $(\tfrac12,0)\oplus(0,\tfrac12)$ of dimension $4$; the field strength splits into a self-dual and an anti-self-dual part, $(1,0)$ and $(0,1)$, which is the representation-theoretic content of $\vec E+i\vec B$; the adjoint is $(1,0)\oplus(0,1)$ of dimension $6$, matching the six generators. Under the maximal compact subgroup $SU(2)$, $(m,n)$ restricts to $V_m\otimes V_n$ and decomposes by Clebsch–Gordan: $(\tfrac12,\tfrac12)|_{SU(2)}\cong V_1\oplus V_0$, that is $3\oplus1$ — the four-vector splits into a spatial vector and the time component, the statement that rotations do not mix time with space. Tensor products follow the product rule with $(m,n)\otimes(m_2,n_2)$ summing over integer steps, e.g. $(\tfrac12,\tfrac12)\otimes(\tfrac12,\tfrac12)\cong(0,0)\oplus(1,0)\oplus(0,1)\oplus(1,1)$ of dimension $1+3+3+9=16=4\times4$. The finite-dimensional irreducibles are exactly the polynomial ones, and restriction to $SU(2)$ is the $*$-unitary trick, an equivalence of categories that carries highest weights but does not carry unitarity for the non-compact group. The defining module $V_{1/2}=\mathbb{C}^2$ is self-dual (an invariant alternating form exists because the determinant is one), while its conjugate $\overline{V_{1/2}}=(0,\tfrac12)$ is a different, inequivalent representation — the other value — and $V_{1/2}\otimes\overline{V_{1/2}}\cong(\tfrac12,\tfrac12)$.

### 5. The two-to-one cover controls which representations descend

$\mathrm{Ad}:SL(2,\mathbb{C})\to SO^{+}(1,3)$ has kernel $\{\pm e_t\}$, so $SO^{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\}$, $\pi_1(SO^{+}(1,3))\cong\mathbb{Z}/2\mathbb{Z}$, and $SL(2,\mathbb{C})$ is the universal cover. On $(m,n)$ the central element acts as $(-1)^{2(m+n)}$, so:

- if $m+n\in\mathbb{Z}$ the element acts trivially and the representation descends to a genuine representation of the Lorentz group — integer spin, tensor case: $(0,0)$, $(\tfrac12,\tfrac12)$, $(1,0)$, $(1,1)$;
- if $m+n\in\tfrac12+\mathbb{Z}$ it acts as $-\mathrm{id}$ and does not descend — it is a genuine spin representation of the double cover: $(\tfrac12,0)$, $(0,\tfrac12)$, $(\tfrac32,0)$.

A rotation by $2\pi$, which is $e_t$ in the four-vector representation, is $-e_t$ on the spinor module; a rotation by $4\pi$ is the identity on both — so the spinor carries a genuine two-valued representation, and the sign of a spinor is a degree of freedom invisible to any four-vector.

### 6. Unitarity: finite-dimensional only for the compact part

The defining module is $*$-unitary for the compact form $SU(2)$ and not for $SL(2,\mathbb{C})$, because the non-compact hyperbolic one-parameter subgroups — the boosts — preserve no positive-definite form; a non-compact simple group has no nontrivial finite-dimensional $*$-unitary representation, since the image would lie in a compact group. Hence the only finite-dimensional $*$-unitary representation of the Lorentz group is the trivial one, and no finite-dimensional representation carries a boost on a positive-definite state space; the $*$-unitary representations of the non-compact group are the infinite-dimensional principal and complementary series. For a smaller group the shape changes: the stabiliser of a space-like direction is $SU(1,1)\cong SL(2,\mathbb{R})\cong Sp(2,\mathbb{R})$, the double cover of $SO(1,2)$, whose $*$-unitary dual is the trivial representation together with the discrete series (parameters in $-\tfrac12\mathbb{N}$), the continuous series and the complementary series — and because a non-compact group has no finite-dimensional $*$-unitary multiplets, exactly the non-compact case carries an infinite-dimensional boundary label.

## What the Article Does Not Claim

- The parametrisation of a single transformation and the construction of the spinor module are used and not re-derived; they belong to the companions.
- The splitting into two $\mathrm{SU}(2)$ algebras is not a statement about the real algebra, which is simple: it holds only after complexification, and the formal unit $\mathsf{i}$ must be distinguished from the scalar imaginary $i$ of $\mathbb{B}$.
- The $*$-unitary trick does not carry unitarity across to the non-compact group.
- The exponential is neither injective nor surjective, and the entry claims only that every unit element is a product of exponentials.

## Five-Sentence Summary

1. Two boosts combine to a boost only when collinear; otherwise the product is a boost times a Thomas–Wigner rotation whose angle is given in closed form, is $\tfrac12\lvert\vec v_1\times\vec v_2\rvert$ to leading order — $5.0\times10^{-5}$ for two boosts of $0.01\,c$ at right angles — and tends to the angle between the directions at large rapidity.
2. The real Lie algebra of dimension six has rotations and boosts as its two halves, with the bracket of two boost generators giving a rotation generator, a Killing form of inertia $(3,3)$, and an exponential that is neither injective nor surjective.
3. Only after complexification does the algebra split into two commuting $\mathrm{SU}(2)$ copies, with rotations diagonal, boosts off-diagonal, and parity exchanging the halves.
4. Finite-dimensional irreducibles are labelled $(m,n)$ with dimension $(2m+1)(2n+1)$, the four-vector is $(\tfrac12,\tfrac12)$ restricting to $3\oplus1$, and the Dirac spinor, the field strength and the adjoint sit at dimensions $4$, $3\oplus3$ and $6$.
5. The kernel $\{\pm e_t\}$ makes the cover two-to-one, so integer-spin representations descend and half-integer ones do not, while only the trivial representation is finite-dimensional and $*$-unitary.

## One-Sentence Version

The Lorentz group's biquaternion group is $SL(2,\mathbb{C})$, whose simple real algebra splits into two $\mathrm{SU}(2)$ halves only over $\mathbb{C}$, whose representations $(m,n)$ descend to the Lorentz group exactly when $m+n$ is an integer, and whose only finite-dimensional unitary representation is the trivial one.

## What This Simplification Omits

- The detailed computation of the product of two boosts, the stabiliser and spinfoam boundary discussion in full, the tensor-power and ballot-number formulas, the derivation of the Killing form, the discussion of where the algebra sits as a module, and the Summary of Notation and Further Reading.

Kept: the non-closure with both parts of the product and the collinearity criterion; the Thomas–Wigner angle formula, its axis and order-reversal property; the composite rapidity; all four special cases with every number; the boost–rotation non-commutation; the algebra's dimension and both generator types with all three brackets; the Killing entries and inertia; the exponential's failures and the Cartan product; the $N_{\imath,\pm}$ construction with all brackets, the diagonal/off-diagonal reading, the simplicity caveat, the parity automorphism; the $(m,n)$ label and dimension; the full dictionary table; the spinor, field-strength and adjoint statements; the $SU(2)$ restriction with $3\oplus1$ and the $16$ tensor product; the polynomial/$*$-unitary trick with its limitation; the self-dual and conjugate modules; the cover with its kernel, fundamental group and the $(-1)^{2(m+n)}$ rule with both cases; the $2\pi$/$4\pi$ statement; the unitarity theorem; the $SU(1,1)$ stabiliser and its series.
