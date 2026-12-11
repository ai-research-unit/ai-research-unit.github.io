# __The Gap: Three Native Objects and Three Transcribed, with $\mathrm{sym}^4S$ Outside the Algebra (simplified)__

----> <a href="../articles_physics/the-gap.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Newman–Penrose construction inside the biquaternion framework is exact at the level of the tetrad — the four null legs are the four zero divisors and, up to $\sqrt2\,i$, the matrix-unit basis — but the connection, the Weyl tensor and the dynamics are transcribed rather than generated, and the two-sector decomposition $\mathbb B_\Psi\oplus\mathbb B_\Phi$ cannot organise the Weyl scalars because $\mathrm{sym}^{4}S$ is five complex dimensional while $\mathbb B$ is four.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ the biquaternion algebra, $\mathbb B_\Psi$ the informational (Hermitian) sector and $\mathbb B_\Phi$ the material (anti-Hermitian) sector; $l,n,m,\bar m$ the null tetrad legs with $l\cdot n=-1$, $m\cdot\bar m=+1$, $\langle\cdot,\cdot\rangle_{\natural}$ the bilinear form; $\tilde\Pi_{\mathrm{id},1},\tilde\Pi_{\mathrm{id},2}$ the primitive idempotents, $\vec\Pi_{\mathrm{nil}}$ the nilpotents, $\tilde\Pi_{\mathrm{id}}=\frac12(e_t+i\vec u)$ with $\vec u\in S^{2}$; $\sigma=\sqrt2\,i$; $S$ the spinor module, $\mathrm{sym}^{4}S$ its fourth symmetric power with the Weyl spinor $\tilde{Ξ}_{ABCD}$, $\tilde{Ξ}_{0},\dots,\tilde{Ξ}_{4}$ the Weyl scalars, $A$ the boost scale and $\theta_{\mathrm{cen}}$ the spin phase; $\mathrm{SL}(2,\mathbb C)_{\mathbb R}$ the six-real-dimensional bivector subspace; the light speed, $r'_t,r_x,r_y,r_z$ the coordinates; $\mathrm{tr}$ the trace.

## The Load-Bearing Ideas

### 1. What is native to the algebra

Native: the four null legs, as zero divisors and as rank-one matrices; the identity that the tetrad is $\sqrt2\,i$ times the matrix-unit basis, with the two real null directions equal to the two primitive idempotents $\tilde\Pi_{\mathrm{id},1},\tilde\Pi_{\mathrm{id},2}$; the multiplication table of the four legs, in which the two real directions annihilate each other and the two nilpotents multiply into the idempotents; the block-antidiagonal pairing on the Peirce grading, which is the structural reason a null basis and not an orthonormal one appears; the trace criterion separating idempotent from nilpotent corners; the sphere of idempotents $\frac12(e_t+i\vec u)$ and the identification of the link of the null cone with $S^{2}\times S^{3}$; the spinor dyad and its symplectic normalisation; the inner products and the interval, both rebuilt from the tetrad; the bivector subspace $\mathrm{SL}(2,\mathbb C)_{\mathbb R}$ in which a connection takes its values; the spinor module $S$ and its symmetric power $\mathrm{sym}^{4}S$ in which the Weyl scalars take their values; and the boost weights, which follow from the weights of $\mathrm{sym}^{4}S$. The mapping is exact with no residual mismatch: every leg is a zero divisor, every leg is rank one, and the four together span $\mathbb B$, so the null structure of the Newman–Penrose tetrad maps cleanly onto the zero-divisor structure and no gap is reported there.

### 2. The identification is used, not merely stated

Multiplying the four legs gives a table homogeneous of degree one in $\sigma=\sqrt2\,i$: $ln=nl=0$, so the two real null directions annihilate each other, and $m\bar m=\sigma l$, $\bar mm=\sigma n$, so the nilpotent pair multiplies into the idempotent pair. The bilinear form on the four corners is block-antidiagonal — two hyperbolic planes — which is why the algebra's multiplication basis is null for its own norm and an orthonormal frame is the thing that is *not* native. The trace separates the corners, $\mathrm{tr}\,\tilde\Pi_{\mathrm{id}}=1$ against $\mathrm{tr}\,\vec\Pi_{\mathrm{nil}}=0$, so four arbitrary null directions are not a corner basis; nilpotence is its own condition, $Q_t=0$ together with vanishing norm, checked on two thousand random elements. The primitive idempotents sweep a two-sphere, $\tilde\Pi_{\mathrm{id}}=\frac12(e_t+i\vec u)$ with $\vec u\in S^{2}$, and the link of the null cone is $S^{2}\times S^{3}$, so the fibre of a null frame field is that link. On the sector question the article corrects itself: the projector is Hermitian and informational, but the leg is material, and it is the factor $\sqrt2\,i$ that carries the projector out of $\mathbb B_\Psi$ into $\mathbb B_\Phi$ — the same $i$ that makes a boost generator Hermitian makes a projector into a light ray. And the identification holds in the unit-boost frame: a boost along the axis scales $l$ and $n$ by reciprocal factors and destroys the common $\sigma$, so the tetrad is the corner basis in that representative and a leg-by-leg rescaling of it in any other.

### 3. What is not native: connection, curvature, dynamics

Three items in increasing order of severity, and the ledger is the article's centre.

| Item | Status | Why |
| --- | --- | --- |
| connection | not native | the spin coefficients exist once a metric-compatible connection is chosen, but the algebra selects none; they are components of a $\mathbb B$-valued one-form, not objects the algebra produces |
| curvature | not native | the Weyl tensor is a rank-four object outside $\mathbb B$; the algebra says what an element of $\mathrm{sym}^{4}S$ is, but nothing determines which element a spacetime produces |
| dynamics and global structure | not native | there are no field equations, so the algebra cannot say which Petrov types occur; the construction is pointwise and linear, so it carries no topological or asymptotic information |

The second item is where the gap is made precise: naming the missing object — the element of $\mathrm{sym}^{4}S$ that a given spacetime produces — is the article's contribution, and it remains open rather than being closed. The third includes peeling: the behaviour of the scalars along a null direction is a statement about a limit and lies outside the algebra.

### 4. The two-sector decomposition does not organise the scalars

The bivectors on which the self-dual Weyl tensor acts do have a native home: the algebra's bivector subspace is the six-real-dimensional derived algebra identified with $\mathrm{SL}(2,\mathbb C)_{\mathbb R}$, and the three-complex-dimensional self-dual bivector space sits inside its complexification. But the Weyl tensor is not a bivector: its self-dual part is a symmetric traceless map on the three-dimensional self-dual bivector space, equivalently the spin-two object $\tilde{Ξ}_{ABCD}\in\mathrm{sym}^{4}S$, which is five complex dimensional. Since $\mathbb B$ itself is four complex dimensional, $\mathrm{sym}^{4}S$ is not a subspace of $\mathbb B$, and the decomposition into $\mathbb B_\Psi$ and $\mathbb B_\Phi$ cannot organise $\mathrm{sym}^{4}S$ as a decomposition into subspaces. The two-sector split therefore does not by itself organise the Weyl scalars; whether some finer correspondence exists — for instance between the self-dual/anti-self-dual split of the curvature and the complex structure the algebra carries — is not settled here and is left open rather than forced.

### 5. The counts that support the ledger

The count $4\times6=24$ real $=12$ complex was derived twice, once from the antisymmetry of the connection coefficients and once from the dimension of the scalar-free subspace; the count $10=5$ complex was verified by exhibiting the ten-dimensional space of Weyl tensors and computing the rank of the map to the five scalars to be ten over $\mathbb R$. The boost weights $\tilde{Ξ}_\imath\mapsto A^{2-k}\exp(i(2-k)\theta_{\mathrm{cen}})\tilde{Ξ}_\imath$ were recomputed for all five scalars, and the Petrov classification was exhibited as the multiplicity pattern of the root structure of the binary quartic in $\mathrm{sym}^{4}S$, with the canonical vanishing patterns stated together with the convention on which they depend. The construction was also checked on a dyad chosen for the check rather than on the basis dyad that suggested it, so the identification is not an artefact of one basis.

## What the Article Does Not Claim

It does not claim the construction is a theory of gravity: the connection, the Weyl tensor and the dynamics are not supplied. It does not claim the gap is closed: it is named precisely and left open. It does not claim the two-sector decomposition organises the Weyl scalars: it cannot, on dimension grounds. It does not claim the identification is basis-free: it holds in the unit-boost representative. It does not claim the projector is material: the projector is Hermitian and the leg is material because of $\sqrt2\,i$. It does not claim Petrov types or peeling: no field equations and no limits. It does not claim a finer self-dual correspondence: that is left open.

## Five-Sentence Summary

1. The tetrad identification is exact: every leg is a rank-one zero divisor, and the four are $\sqrt2\,i$ times the matrix units.
2. The multiplication table, the block-antidiagonal pairing, the trace criterion and the $S^{2}\times S^{3}$ link are all native structure, used rather than admired.
3. The connection, the Weyl tensor and the dynamics are transcribed: the algebra hosts their homes and produces none of their inhabitants.
4. The two-sector decomposition cannot organise the Weyl scalars, since $\mathrm{sym}^{4}S$ is five complex dimensional and the algebra four.
5. The ledger's counts were derived twice each, and the gap is named — the missing element of $\mathrm{sym}^{4}S$ — and left open.

## One-Sentence Version

The null tetrad is native to the algebra exactly, but the connection, the Weyl tensor and the dynamics are not, and the two-sector decomposition cannot organise the Weyl scalars because they live in a five-complex-dimensional space outside a four-dimensional algebra.

## What This Simplification Omits

- The full section summary; the notation table and further reading; the detailed recomputation of inner products and interval.

Kept: the claim; the symbol list; the native list; the used identification with the two-thousand check and the sector correction; the three-item table with the precise naming of the gap; the two-sector dimension argument; the twice-derived counts; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the gap is measured along, and the projection read is the two sides of it.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
