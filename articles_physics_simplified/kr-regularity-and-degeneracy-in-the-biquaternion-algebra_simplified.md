# __Kr-Regularity and Degeneracy in the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/kr-regularity-and-degeneracy-in-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The K norm $\mathrm{Kr}(\tilde Q)=\lvert Q_t\rvert^{2}-\lVert\vec Q\rVert^{2}$ (scalar part $Q_t$, vector part $\vec Q$) is real, signed and homogeneous of degree two, of inertia $(1,3)$ on $\mathbb{C}^{4}$ and $(2,6)$ on the eight real parameters, and its content is an inertia and not a magnitude: it sorts the algebra into a positive region, a null wall of real dimension seven and a negative region, and the only implication it carries to the algebra's own partition is that positive implies invertible.

## The Load-Bearing Ideas

### 1. The fourth norm, and why there are four

$$
\langle\tilde P,\tilde Q\rangle_{\natural*}=\sum_{\imath}\varepsilon_{\imath}P_{\imath}\overline{Q_{\imath}},\qquad \varepsilon=(1,-1,-1,-1),\qquad \mathrm{Kr}(\tilde Q)=\langle\tilde Q,\tilde Q\rangle_{\natural*}=\lvert Q_t\rvert^{2}-\lVert\vec Q\rVert^{2}.
$$

| Norm | Formula | Value in | Multiplicative | Decides |
|---|---|---|---|---|
| plain $P$ | $Q_t^{2}-B^{2}$ | $\mathbb{C}$ | no | the complex bilinear cone |
| quaternionic $N$ | $Q_t^{2}+B^{2}$ | $\mathbb{C}$ | yes | invertibility |
| Hermitian $H$ | $\lvert Q_t\rvert^{2}+\lVert\vec Q\rVert^{2}$ | $\mathbb{R}$, positive | no | size, amplitude, topology |
| K $\mathrm{Kr}$ | $\lvert Q_t\rvert^{2}-\lVert\vec Q\rVert^{2}$ | $\mathbb{R}$, signed | no | a position on the metric cone |

The two real norms are the two complex norms read on moduli: replacing each square by the square of the modulus in $P$ gives $\mathrm{Kr}$, and in $N$ gives $H$, so each real norm keeps the inertia of its complex partner and loses its complex value. Four properties follow from the formula alone: the value is real (the diagonal of a Hermitian form), homogeneous of degree two under complex scalars, so its zero set is a cone and its non-zero level sets are homogeneous; the polar form is non-degenerate with Gram matrix $E=\operatorname{diag}(1,-1,-1,-1)$; the inertia is as stated.

The K norm is not multiplicative, and both directions of failure matter:

$$
(e_t+\vec e_x)(e_t-\vec e_x)=2e_t\ (\mathrm{Kr}=4),\qquad
\Bigl(e_t+\tfrac12\vec e_x\Bigr)^{2}=\tfrac34e_t+\vec e_x\ (\mathrm{Kr}=-\tfrac{7}{16}),\qquad
\vec e_x(\vec e_x+i\vec e_y)=-e_t+i\vec e_z\ (\mathrm{Kr}=0).
$$

A null product of regular factors says the value is not bounded below; a regular product of null factors says it can drop to zero. Nothing survives except homogeneity. Both conjugations preserve it, $\mathrm{Kr}(\tilde Q^{\natural})=\mathrm{Kr}(\tilde Q)=\mathrm{Kr}(\tilde Q^{*})$, but no algebra multiplication preserves it except a scalar of modulus one: $\vec e_x$, of norm one, sends $e_t+2\vec e_x$ (value $-3$) to $\vec e_x-2e_t$ (value $3$). The value is a property of the element in the frame, not one it carries through a product.

"Regular" here is metric, not ring-theoretic: $e_t+\vec e_x$ is K-degenerate and invertible, $\vec e_x+i\vec e_y$ is ring-degenerate and K-regular, and the only implication runs one way.

### 2. The wall: three sets, two topologies, one orbit

$$
\mathbb{B}^{\natural*}_{+}=\{\mathrm{Kr}>0\},\qquad \mathcal K=\{\mathrm{Kr}=0\},\qquad \mathbb{B}^{\natural*}_{-}=\{\mathrm{Kr}<0\},\qquad \mathbb{B}=\mathbb{B}^{\natural*}_{+}\uplus\mathcal K\uplus\mathbb{B}^{\natural*}_{-}.
$$

The value, the sign and the definiteness of the complex line are one datum: by homogeneity the restriction to $\mathbb{C}\tilde Q$ is positive definite, negative definite or identically zero according to the sign of that number, and the same holds for the real plane $\operatorname{span}_{\mathbb{R}}\{\tilde Q,i\tilde Q\}$. An element is positive exactly when $\lvert Q_t\rvert>\lVert\vec Q\rVert$, and the null case is the one in which the line is totally isotropic and lies in its own orthogonal complement.

The two non-zero regions are parameterised by a scale and a distortion, $\tilde Q=Q_t(e_t+W)$ with $Q_t\neq0$, $\lVert W\rVert<1$ for the positive one, and $\tilde Q=r(we_t+W)$ with $r>0$, $w\in D^{2}$, $\lVert W\rVert=1$ for the negative one. Hence the positive region is a punctured complex plane times an open ball, of homotopy type $S^{1}$, and the negative region is a positive half-line times an open disc times a five-sphere, of homotopy type $S^{5}$: both of real dimension eight and not homeomorphic, so the wall separates two components that cannot be deformed into one another.

The wall is the common boundary: the norm is a real polynomial, so its non-zero set is open and its zero set closed; off the origin the gradient in the eight real coordinates does not vanish, so the null set is a smooth hypersurface of real dimension seven with empty interior, and every point of it is a limit of positive and of negative elements, the origin being the only critical point. The closure of the positive region is the Krein cone $P_K=\{\mathrm{Kr}\ge0\}$, which is star-shaped, closed and invariant under positive reals, and has three failures of conehood: it is not pointed ($\tilde Q\mapsto-\tilde Q$ leaves it invariant, so $P_K\cap(-P_K)=P_K$), it is not convex (the null elements $e_t+\vec e_y$ and $-e_t+\vec e_y$ lie in it and their midpoint $\vec e_y$ has value $-1$), and those three properties are all it has.

The wall is a single orbit: the isometry group $\mathrm{U}(1,3)$ acts transitively on $\mathcal K\setminus\{0\}$, so no continuous invariant distinguishes two non-zero null elements except the scale, which the action also moves.

### 3. The null set: one cone, two strata, and the corner lines

$$
\mathcal K=\{\mathrm{Kr}=0\}=\bigl\{Q_t(e_t+W):Q_t\in\mathbb{C}^{\times},\ W\in S^{5}\bigr\},
$$

of real dimension seven, smooth off its apex, homotopy equivalent to $S^{1}\times S^{5}$. Every non-zero null element has non-zero scalar part (a vanishing one would force a vanishing vector part, which is the origin), so the apex is the only singular point.

The null set is not the zero-divisor set:

| Set | Condition | Real dimension | Contains units | Contains zero divisors |
|---|---|---|---|---|
| the K null set | $\mathrm{Kr}=0$ | $7$ | yes | yes |
| the algebraic null cone | $N=0$ | $6$ | no | yes, off the origin |
| their intersection | $\mathrm{Kr}=0$ and $N=0$ | $4$ | no | yes, off the origin |

The two shortest witnesses: $e_t+\vec e_x$ is null and invertible, with $N=2$; $\vec e_x+i\vec e_y$ is a zero divisor and not null, with value $-2$. The intersection is the doubly null set

$$
\mathcal K_{\mathrm d}=\mathcal K\cap\mathcal N=\mathbb{C}^{\times}\cdot\bigl(e_t+iS^{2}\bigr),\qquad \mathcal K_{\mathrm u}=\mathcal K\setminus\mathcal K_{\mathrm d},
$$

the doubly null stratum being the union of the corner lines $\mathcal K_{\mathrm d}\setminus\{0\}=\bigcup_{\vec u\in S^{2}}\mathbb{C}(e_t+i\vec u)$ with $\tilde\Pi_{\mathrm{id},\vec u}=\tfrac12(e_t+i\vec u)$ idempotent, of real dimension four. The two strata are separated by the algebraic norm and by nothing else: on $\mathcal K_{\mathrm u}$ the norm takes every non-zero complex value (a cone of invertibles), on $\mathcal K_{\mathrm d}$ it vanishes identically (zero divisors), while the K value is zero on both — the precise sense in which the metric partition cannot see the difference.

The doubly null stratum is entirely Radial off the origin: on it $Q_t^{2}+B^{2}=0$ with $Q_t\neq0$, hence $B^{2}=-Q_t^{2}\neq0$, so a spectral subdivision of it would have nothing to subdivide. And no non-zero null element is nilpotent — a nilpotent has $Q_t=0$ while the null set off the origin has $Q_t\neq0$; the nilpotent cone is a different four-dimensional cone lying entirely in the open negative region, $\mathrm{Kr}(\vec Q_{\mathrm{nil}})=-\lVert\vec Q_{\mathrm{nil}}\rVert^{2}<0$. Products of null elements leave the null set in all three ways: $(e_t+\vec e_x)(e_t-\vec e_x)=2e_t$ (value $4$), $(e_t+\vec e_x)^{2}=2\vec e_x$ (value $-4$), $(e_t+\vec e_x)(e_t+i\vec e_x)=(1-i)e_t+(1+i)\vec e_x$ (value $0$). The maximal totally isotropic subspace is a complex line and a real plane, of Witt index one over $\mathbb{C}$ and two over $\mathbb{R}$, and a real isotropic plane is never a corner line.

### 4. The two partitions, and the single implication between them

| $\mathrm{Kr}$ | Unit (invertible) | Zero divisor |
|---|---|---|
| positive | $e_t$, pair $(1,1)$ | none |
| negative | $e_t+2\vec e_x$, pair $(-3,5)$ | $\vec e_x+i\vec e_y$, pair $(-2,0)$ |
| null | $e_t+\vec e_x$, pair $(0,2)$ | $e_t+i\vec e_x$, pair $(0,0)$ |

The pair is $(\mathrm{Kr},N)$. Positive implies invertible: positivity gives $\lvert Q_t\rvert>\lVert\vec Q\rVert$, hence $Q_t\neq0$, and if $\tilde Q$ were a zero divisor then $Q_t^{2}=-B^{2}$, so $\lvert Q_t\rvert^{2}\le\sum_{\imath}\lvert Q_{\imath}\rvert^{2}=\lVert\vec Q\rVert^{2}$, against positivity. Corollary: every zero divisor has $\mathrm{Kr}\le0$, with equality exactly on the doubly null set. All three converses fail, one witness each: a negative unit $e_t+2\vec e_x$, a negative zero divisor $\vec e_x+i\vec e_y$, a null unit $e_t+\vec e_x$ — so the invertibles meet all three strata and the zero divisors two of them.

Inversion preserves the sign and rescales the value:

$$
\mathrm{Kr}\bigl(\tilde Q^{-1}\bigr)=\frac{\mathrm{Kr}(\tilde Q)}{\lvert N(\tilde Q)\rvert^{2}},
$$

since $\tilde Q^{-1}=(Q_t-\vec Q)/N(\tilde Q)$, with scalar part $Q_t/N$ and vector part $-\vec Q/N$. So the sign is a property of the element and the value one of the element and its scale; inverting changes the value by a positive factor and never the sign, the two non-zero strata are stable under inversion where it exists, and the null set is stable on its units. The two invariants are independent: on the wall $N(\digamma_{\mathrm{amp}}(e_t+\vec e_x))=2c^{2}$ runs over all non-zero complex values while $\mathrm{Kr}$ is zero, and in the other direction $e_t$ and $\vec e_x$ share $N=1$ with values $1$ and $-1$.

The origin sits outside the table with the pair $(0,0)$, neither invertible nor a zero divisor: the one point the algebraic partition separates from everything and the metric partition is degenerate at without being informative.

No spectral refinement is offered, unlike the plane of norm and discriminant in the spectral entry: the isometry group is transitive on the wall and so moves the spectral type, every K stratum meets both spectral types, and the only legitimate refinement pairs $\mathrm{Kr}$ with $N$, which on the two sectors degenerates because $\mathrm{Kr}=-N$ on matter and $\mathrm{Kr}=+N$ on information.

### 5. Six restrictions: where lightlike and massless coincide

| Subspace | Real dimension | Inertia of $\mathrm{Kr}$ | Non-zero null elements | Algebraic status |
|---|---|---|---|---|
| centre $\mathbb{B}_C$ | $2$ | $(2,0)$ | none | — |
| vector subspace $\mathbb{B}_V$ | $6$ | $(0,6)$ | none | — |
| quaternion $\mathbb{B}_H$ | $4$ | $(1,3)$ | a cone of dimension $3$ | every one invertible |
| anti-quaternion $\mathbb{B}_{iH}$ | $4$ | $(1,3)$ | a cone of dimension $3$ | every one invertible |
| informational $\mathbb{B}_\Psi$ | $4$ | $(1,3)$ | a cone of dimension $3$ | every one a zero divisor |
| material $\mathbb{B}_\Phi$ | $4$ | $(1,3)$ | a cone of dimension $3$ | every one a zero divisor |

Two restrictions are definite and four Lorentzian. On the quaternion subspace $N=q_t^{2}+\lVert\vec q\rVert^{2}$ and $\mathrm{Kr}=q_t^{2}-\lVert\vec q\rVert^{2}$, so a null element has $N=2q_t^{2}\neq0$ and is invertible — the null elements there are massive; the same holds on the anti-quaternion subspace with $N=-(q_t^{2}+\lVert\vec q\rVert^{2})$. On the informational sector a null element has $a_0^{2}=\lVert\vec a\rVert^{2}$, which *is* the vanishing of $N$, so every non-zero null element is a zero divisor; the material sector is the same statement multiplied by $i$. Lightlike and massless coincide on the two sectors and nowhere else, and the six rows are charts rather than a cover: a generic null element has all four coefficients non-zero and lies in none of them.

### 6. The operators follow the algebraic norm, not the value

Left multiplication $L_{\tilde Q}$ has rank $4$ on every invertible element, $2$ on every zero divisor off the origin and $0$ at the origin — so the rank does not follow the sign: $e_t+\vec e_x$ of value zero has rank four while $\vec e_x+i\vec e_y$ of value $-2$ has rank two. The two-sided operator $\mathrm{Sd}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*}$ is invertible on the invertibles and of rank one on the null cone off the origin, since $\mathrm{Sd}_{\tilde Q}(\tilde Q^{\natural})=N\tilde Q^{*}=0$ and the matrix model writes $\tilde Q=uv^{*}$ with $v^{*}u=0$; its singular set is the algebraic null cone, not the K null set. The polar decomposition exists exactly on the invertibles, so the K norm adds no condition, while the K adjoint $T^{\dagger}=JT^{*}J$ exists everywhere because the form is non-degenerate. The level sets of the value are single orbits: $\mathrm{U}(1,3)/\mathrm{U}(3)$ for a positive value and $\mathrm{U}(1,3)/\mathrm{U}(1,2)$ for a negative one, both of real dimension seven — the complex hyperbolic ball, its exterior, and the wall as the boundary at infinity of the first.

## What the Article Does Not Claim

- The K norm is an inertia, not a magnitude: it does not rank by size, does not decide invertibility and carries no phase; it sorts.
- No dynamics: a law keeping an element on a level set, one moving it across the wall and one doing neither are all compatible; conservation of the weight is neither implied nor excluded.
- No statistics (no Krein-space completion, no indefinite spectral theory) and no measurement theory (the Born rule belongs to the informational sector).
- No symmetry is varied: $\mathrm{U}(1,3)$ is the isometry group of the form and nothing more; no field content is computed.
- No scale is fixed: homogeneity leaves a one-parameter family of rescalings on each level set, and the mass shell is a chart-dependent choice of level.
- No topology beyond the homotopy type: no index, no characteristic class, no invariant separating two elements of one level set.
- The two sectors are charts and not subalgebras with their own physics: $\mathrm{Kr}=-N$ on matter and $\mathrm{Kr}=+N$ on information are exact, and a statement holding on one chart is a statement about the chart.
- The Krein form, its inertia, its isometry group and its hyperbolic level sets are classical; what the entry contributes is the placement and the comparison of the two partitions.

## Five-Sentence Summary

1. The K norm is $\lvert Q_t\rvert^{2}-\lVert\vec Q\rVert^{2}$, real, homogeneous of degree two, non-degenerate, of inertia $(1,3)$ on $\mathbb{C}^{4}$ and $(2,6)$ on the real parameters, and it is the plain norm read on moduli.
2. It is not multiplicative in either direction and no multiplication preserves it except a scalar of modulus one, although both conjugations do.
3. The wall $\{\mathrm{Kr}=0\}$ is a smooth hypersurface of real dimension seven, a single $\mathrm{U}(1,3)$ orbit, splitting the algebra into a positive region of homotopy type $S^{1}$ and a negative region of homotopy type $S^{5}$ that are not homeomorphic.
4. The null set splits into the doubly null corner lines, which are zero divisors and Radial, and the isotropic units, which are invertible and carry every non-zero value of $N$ — and positive implies invertible while no converse holds.
5. The operators follow the algebraic norm rather than the value, lightlike coincides with massless only on the two physical sectors, and the level sets are the orbits $\mathrm{U}(1,3)/\mathrm{U}(3)$ and $\mathrm{U}(1,3)/\mathrm{U}(1,2)$.

## One-Sentence Version

The K norm is a signed inertia that sorts the algebra into a positive region, a single-orbit null wall and a negative region, and the only thing it implies about invertibility is that a positive element is never a zero divisor.

## What This Simplification Omits

- The five equivalent descriptions of the three sets in full, the four declined reasons for a spectral split, the readings I.11.a to I.11.l, the Summary of Notation and Further Reading.

Kept: the form with the Gram matrix and both inertias; the four-norm comparison table; the moduli relation; the three non-multiplicativity witnesses; the conjugation invariances and the $\vec e_x$ non-preservation; the metric-versus-ring distinction; the three-set partition; the line and plane equivalences; both parameterisations with the homotopy types; the wall's smoothness, dimension and boundary property; the Krein cone with non-pointedness and the midpoint witness; the transitivity; the null-set parameterisation, the apex argument and the dimension table; both witnesses; the two strata with the Peirce lines and the norm separation; the $B^{2}=-Q_t^{2}$ and nilpotent statements; the three product outcomes; the Witt indices; the $(\mathrm{Kr},N)$ table; the theorem with its inequality, the corollary and all three converse witnesses; the inversion formula; the independence; the no-spectral-refinement reasons; the six-restriction table with both computations; the operator table's four rows with the rank argument and the $\mathrm{Sd}$ rank drop; the orbit level sets.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the indefinite form's split, and the projection read is the sign of the norm.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
