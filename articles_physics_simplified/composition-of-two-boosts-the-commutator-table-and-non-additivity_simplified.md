# __Composition of Two Boosts: The Commutator Table and Non-Additivity (simplified)__

----> <a href="../articles_physics/composition-of-two-boosts-the-commutator-table-and-non-additivity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two boosts do not compose to a boost: their product is a boost times a rotation that grows like the product of the two rapidities and vanishes only when the two directions are collinear — the Thomas–Wigner rotation, here a single term of a product — and the reason is the one bracket-table entry $[K_a,K_b]=-\epsilon_{abc}J_c$, the commutator of two boosts being a rotation.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The bracket table, and the one identity behind it

With $J_{\imath}=\tfrac12\vec e_{\imath}$ (the rotation generators, anti-Hermitian, $J_{\imath}^{*}=-J_{\imath}$) and $K_{\imath}=\tfrac12 i\vec e_{\imath}$ (the boost generators, Hermitian, $K_{\imath}^{*}=+K_{\imath}$):

| $[\cdot,\cdot]$ | $J_b$ | $K_b$ |
|---|---|---|
| $J_a$ | $\epsilon_{abc}J_c$ | $\epsilon_{abc}K_c$ |
| $K_a$ | $\epsilon_{abc}K_c$ | $-\epsilon_{abc}J_c$ |

The three blocks say three different things: $[J,J]=\epsilon J$ — rotations close into a Lie algebra, the compact $\mathfrak{so}(3)$; $[J,K]=\epsilon K$ — the boosts form a vector under rotations, so a rotation carries a boost direction into another boost direction; $[K,K]=-\epsilon J$ — the commutator of two boosts is a rotation, with a minus sign relative to the rotation algebra. The third block is the whole content of "boosts are not additive": its antisymmetry means the bracket of two boosts is a rotation about the axis perpendicular to both, and the minus sign is what makes the real span of the $K$'s a hyperbolic rather than a circular geometry — the subalgebra spanned by the boosts alone is not closed, and if it were closed with a plus sign the boosts would form a compact group and rapidity would be periodic.

Everything is the one identity $[\vec e_\alpha,\vec e_\beta]=2\vec e_\alpha\times\vec e_\beta$ — proved in one line from $\vec a\vec b=-\vec a\cdot\vec b+\vec a\times\vec b$, the scalar parts cancelling and the vector products being antisymmetric — plus the factor $i$: $[J_a,J_b]=\tfrac14[\vec e_a,\vec e_b]=\epsilon_{abc}J_c$, $[K_a,K_b]=\tfrac14i^{2}[\vec e_a,\vec e_b]=-\epsilon_{abc}J_c$, $[J_a,K_b]=\tfrac14 i[\vec e_a,\vec e_b]=\epsilon_{abc}K_c$. Three signs must be kept apart: the $+2$ in the vector identity, from the algebra's orientation; the $-$ in $[K_a,K_b]$, from $i^{2}=-1$; and the $-$ in the product's rotation axis lying along $-\vec u_1\times\vec u_2$, a convention about which boost comes first, which flips when the order is exchanged.

### 2. The product of two boosts, exactly

With $\tilde B_i=\cosh a_i+i\sinh a_i\vec u_i$, $a_i=\tfrac12\theta_{\mathrm{rap},i}$, and $\vec u_1\cdot\vec u_2=\cos\theta$, and using $\vec u_1\vec u_2=-\cos\theta+\vec u_1\times\vec u_2$,

$$
\tilde B_1\tilde B_2=\underbrace{\bigl(\cosh a_1\cosh a_2+\cos\theta\sinh a_1\sinh a_2\bigr)}_{\text{scalar}}+\underbrace{\bigl(-\sinh a_1\sinh a_2\,\vec u_1\times\vec u_2\bigr)}_{\text{real vector}}+i\underbrace{\bigl(\sinh a_1\cosh a_2\vec u_1+\cosh a_1\sinh a_2\vec u_2\bigr)}_{\text{imaginary vector}}.
$$

The three parts are exactly the three pieces the Cartan word needs: the scalar part is real and positive and equals $\cosh\tfrac{\theta_{\mathrm{rap},12}}{2}\cos\tfrac{\theta_{\mathrm{wgn}}}{2}$, the product of the resulting boost's half-rapidity factor and the rotation's half-angle factor; the real vector part is proportional to $\vec u_1\times\vec u_2$ and is the rotation; the imaginary vector part is the resulting boost's direction. So a product of two boosts is never a boost: the real vector part is nonzero exactly when $\vec u_1\times\vec u_2\neq0$ and both rapidities are nonzero — the bracket table read off a product. The exact statements are

$$
\cos\tfrac{\theta_{\mathrm{wgn}}}{2}=\frac{S}{\sqrt{S^{2}+\lvert\vec v\rvert^{2}}},\qquad \tan\tfrac{\theta_{\mathrm{wgn}}}{2}=\frac{\lvert\vec v\rvert}{S},\qquad \cosh\theta_{\mathrm{rap},12}=\cosh\theta_{\mathrm{rap},1}\cosh\theta_{\mathrm{rap},2}+\cos\theta\,\sinh\theta_{\mathrm{rap},1}\sinh\theta_{\mathrm{rap},2},
$$

with $S$ the scalar part, $\vec v$ the real vector part, and $\theta_{\mathrm{rap},12}$ the resulting rapidity; the form is not an ansatz, since writing the product as $\tilde R\tilde B_{12}$ puts all of $\vec v$ in the rotation's half-angle and all of the imaginary part in the boost's half-rapidity, giving $\tan\tfrac{\theta_{\mathrm{wgn}}}{2}=\lvert\vec v\rvert/S$ and $\cosh^{2}\tfrac{\theta_{\mathrm{rap},12}}{2}=S^{2}+\lvert\vec v\rvert^{2}$. Verified against a polar decomposition of the matrix product to $10^{-10}$ on random pairs, with the axis anti-parallel to $\vec u_1\times\vec u_2$ to machine precision.

The statement to carry: two boosts along different directions compose to a boost plus a rotation about the axis perpendicular to both, with rotation angle of order $\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}$ — the bracket table with the parameters put back, and all the physics the exact formula is used for.

### 3. The power series: the correction is a commutator

The product $e^{\tilde X}e^{\tilde Y}$ is not $e^{\tilde X+\tilde Y}$; the correct statement is the Baker–Campbell–Hausdorff series

$$
\ln\bigl(e^{\tilde X}e^{\tilde Y}\bigr)=\tilde X+\tilde Y+\tfrac12[\tilde X,\tilde Y]+\tfrac1{12}\bigl[\tilde X,[\tilde X,\tilde Y]\bigr]-\tfrac1{12}\bigl[\tilde Y,[\tilde X,\tilde Y]\bigr]+\ldots
$$

The first two terms are the naive addition of parameters; the third is the first correction, and it is a commutator — so the failure of additivity is not an accident of the parametrisation but the first term after the linear one. For two boosts, $\tilde X=ia\vec u_1$ and $\tilde Y=ib\vec u_2$, $[\tilde X,\tilde Y]=-2ab\,\vec u_1\times\vec u_2$, a real vector and therefore a rotation generator, of coefficient $ab\sin\theta$; exponentiating a rotation generator of coefficient $m$ rotates through $2m$, so the first correction is a rotation through $2ab\sin\theta=\tfrac12\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}\sin\theta$ — exactly the leading term of the Thomas–Wigner angle, so the series and the closed form are the same statement at different orders.

Verified in the matrix model: with $a=b=10^{-3}$ and perpendicular axes the residual $\lVert e^{\tilde X}e^{\tilde Y}-\exp(\tilde X+\tilde Y+\tfrac12[\tilde X,\tilde Y])\rVert$ is $3.3\times10^{-10}$; with $a=b=10^{-2}$ it is $3.4\times10^{-7}$, larger by the expected factor $10^{3}$, so the residual is $O(a^{3})$ and not $O(a^{2})$. The rotation part extracted by polar decomposition is $4.99167\times10^{-3}$ at $a=b=0.05$ against $2a^{2}=5.0\times10^{-3}$.

The three rows read off the series: $[\mathfrak k,\mathfrak k]\subset\mathfrak k$ — two real vectors give a real vector, so two rotations compose to a rotation and the rotations are a subgroup; $[\mathfrak k,\mathfrak p]\subset\mathfrak p$ — a real vector with an imaginary one gives an imaginary one, so a conjugate of a boost by a rotation is a boost, which is why a boost axis can be turned; $[\mathfrak p,\mathfrak p]\subset\mathfrak k$ — two imaginary vectors give a real one, so two boosts compose to a boost and a rotation, the row with no analogue in a product of groups and the whole of the Thomas–Wigner effect.

### 4. Why the third row forbids a subgroup

Because $[\mathfrak p,\mathfrak p]\subset\mathfrak k$ is not zero, $\exp(\mathfrak p)$ is not closed under multiplication: a product of two boosts is a boost times a rotation, and the rotation is trivial only when the axes are collinear or one rapidity vanishes. So the boost set is a submanifold and not a subgroup — by the Cartan decomposition $G=KP$ it is a section of $G\to G/K$, diffeomorphic to the hyperboloid $G/K$ — and a reader who expects the boosts to be a subgroup will also expect rapidities to add, and both expectations fail for the same bracket.

### 5. The magnitude, in two regimes

For small rapidities

$$
\theta_{\mathrm{wgn}}=\tfrac12\,\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}\,\sin\theta+O(\theta^{3}),
$$

with $\theta$ the angle between the directions; verified numerically — at $\theta_{\mathrm{rap},1}=\theta_{\mathrm{rap},2}=10^{-3}$ the computed angle agrees to six significant figures, and at $0.05$ to four. The factor $\tfrac12$ is one line: $\lvert\vec v\rvert=\sinh\tfrac{\theta_1}{2}\sinh\tfrac{\theta_2}{2}\sin\theta\approx\tfrac{\theta_1\theta_2}{4}\sin\theta$ while $S\to1$, so $\tan\tfrac{\theta_{\mathrm{wgn}}}{2}$ is half the angle — and the same half appears from the commutator, since the BCH series puts $\tfrac12$ in front of the bracket.

It vanishes in two ways: when $\sin\theta=0$, the directions being collinear, and to first order when either rapidity is small — both are the bracket table, $\vec u_1\times\vec u_2=0$ and $\sinh a_i=0$. For equal large rapidities the angle tends to the angle between the directions: $\theta_{\mathrm{wgn}}\to\theta$ as $\theta_{\mathrm{rap},1}=\theta_{\mathrm{rap},2}\to\infty$, exact in the limit and approached quickly — at rapidity $10$ the computed angle is $1.570615$ against $\pi/2=1.570796$, and at rapidity $50$ the ratio $\theta_{\mathrm{wgn}}/\theta$ is one to sixty digits; the rotation saturates at the geometric angle and cannot exceed $\pi$, which it cannot anyway because it is an angle.

The two limits do not commute. If one rapidity is held small while the other grows, the angle tends to the small rapidity itself times a geometric factor, not to $\theta$: with $\theta_{\mathrm{rap},1}=50$, $\theta_{\mathrm{rap},2}=0.1$, $\theta=\pi/2$, the computed angle is $0.09983$. So "the large-rapidity limit" is a statement about both rapidities growing together, and a reader who takes one limit at a time gets a different answer.

The order matters: exchanging the two boosts does not give the inverse rotation but a rotation about the same axis with a different angle, because the composition law is not symmetric — "the Thomas–Wigner rotation of $B_1$ followed by $B_2$" and "of $B_2$ followed by $B_1$" are different rotations, and a formula treating the pair as unordered is wrong. The asymmetry is visible in the product: the imaginary vector part weights the two directions by $\sinh a_1\cosh a_2$ and $\cosh a_1\sinh a_2$, and swapping the labels swaps the weights.

### 6. The physical reading

A particle boosted along one direction and then along another has its spin rotated relative to the frame the naive addition of rapidities would produce — the Thomas–Wigner rotation — and it is why the spin precession of a particle in a circular accelerator is not the naive relativistic correction. In this algebra the rotation is not an effect of a spinor representation or of operator order: it is the real vector part of a product of two real-quaternion-and-imaginary-quaternion elements, visible in the scalar algebra and computed by multiplying two group elements — where the same rotation usually appears as a messy matrix product or as a minus sign in the $\vec K$ algebra, here the two derivations are one line each and they are the same line. If boosts added, the rapidity vector of the product would be $\vec\theta_{\mathrm{rap},1}+\vec\theta_{\mathrm{rap},2}$ with no rotation; instead $\vec\theta_{\mathrm{rap},12}\neq\vec\theta_{\mathrm{rap},1}+\vec\theta_{\mathrm{rap},2}$ with a difference of order $\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}$ — so the failure of additivity and the presence of the rotation are one fact, and $[K,K]\neq0$ is its statement.

## What the Article Does Not Claim

- It does not claim boosts form a subgroup or that rapidities add; the boost set is a submanifold, a section of $G\to G/K$.
- The rotation is not the inverse on exchange of order: the composition law is not symmetric, and the angle changes.
- The large-rapidity limit is not a one-at-a-time limit; with one rapidity small the answer is different ($0.09983$, not $\theta$).
- The Thomas–Wigner angle is not a representation artefact: it is visible in the scalar algebra.

## Five-Sentence Summary

1. The bracket table, all of it from $[\vec e_\alpha,\vec e_\beta]=2\vec e_\alpha\times\vec e_\beta$ and the factor $i$, has $[K,K]=-\epsilon J$: two boosts bracket to a rotation.
2. The product of two boosts splits into a positive scalar, a real vector along $\vec u_1\times\vec u_2$ (the rotation) and an imaginary vector (the resulting boost), with $\tan\tfrac{\theta_{\mathrm{wgn}}}{2}=\lvert\vec v\rvert/S$ verified to $10^{-10}$.
3. The Baker–Campbell–Hausdorff series makes the failure quantitative, its first correction being a rotation through $\tfrac12\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}\sin\theta$, with residual $O(a^{3})$ at $3.3\times10^{-10}$ and $3.4\times10^{-7}$.
4. Because $[\mathfrak p,\mathfrak p]\subset\mathfrak k$ is nonzero, the boosts are not closed, which is why they are a submanifold and not a subgroup and why rapidities do not add.
5. The angle is $\tfrac12\theta_1\theta_2\sin\theta$ at small rapidity, tends to the geometric angle at equal large rapidity ($1.570615$ against $1.570796$ at rapidity $10$), depends on the order, and saturates.

## One-Sentence Version

Two boosts multiply to a boost and a Thomas–Wigner rotation about the axis perpendicular to both directions, of size $\tfrac12\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}\sin\theta$ at small rapidity — the single fact that $[K,K]\neq0$, and the reason boosts are a submanifold rather than a subgroup.

## What This Simplification Omits

- The full derivations of the structure constants, the numerical tables behind the verifications, the detailed re-split of the middle product, and the Summary of Notation and Further Reading.

Kept: both generator definitions with their Hermiticity; the four-row bracket table with all entries; the three readings of the blocks including the hyperbolic-geometry consequence; the vector identity and its one-line proof; all three bracket derivations; the three-sign table; the full product with all three underbraced parts and their identifications; the never-a-boost statement with both conditions; all three exact formulas with the polar-decomposition derivation and the $10^{-10}$ and machine-precision checks; the simpler statement with the order-of-magnitude angle; the BCH series with all four displayed terms; the boost case with both coefficients and the $2m$ rule; both residual values with the $10^{3}$ scaling argument; the $4.99167\times10^{-3}$ versus $5.0\times10^{-3}$ comparison; all three series rows; the non-subgroup argument with the $G=KP$ section; the small-rapidity formula with both accuracies and the one-line derivation; both vanishing conditions; the large-rapidity limit with $1.570615$, $\pi/2=1.570796$, sixty digits and the $\pi$ bound; the non-commuting limits with $0.09983$; the order-dependence with the weight asymmetry; and the physical setting with the accelerator remark and the failure-of-addition comparison.
