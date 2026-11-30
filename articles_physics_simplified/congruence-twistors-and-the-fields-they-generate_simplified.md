# __Congruence Twistors and the Fields They Generate (simplified)__

----> <a href="../articles_physics/congruence-twistors-and-the-fields-they-generate.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A null shear-free congruence is a two-surface $S$ in projective twistor space cut out by one holomorphic equation $\Pi(G,\kappa_0,\kappa_1)=0$, a spacetime point is a line, the congruence's spinor at the point is the intersection — and the whole field content follows from one pair of first-order relations, $\partial G/\partial w=G\,\partial G/\partial\upsilon$ and $\partial G/\partial v=G\,\partial G/\partial p$, which hold for every generating function because they are properties of the ansatz and not of a solution.

**Symbols:** $Z$ the $2\times2$ complex coordinate matrix of complexified Minkowski space with entries $\upsilon,v,w,p$, $z_0=\frac12(\upsilon+v)$, $z_3=\frac12(\upsilon-v)$, $z_1=\frac12(w+p)$, $z_2=\frac{i}{2}(w-p)$, real slice $\upsilon=r'_t+r_z$, $v=r'_t-r_z$, $w=x-iy$, $p=x+iy=\bar w$; $\zeta,\tau$ spinors with the incidence relation $\tau=Z\zeta$, $\tau_A=\sum_BZ_{AB}\zeta_B$, $L_x$ the line (plane) of the point $x$; $\Pi$ the generating function with twistor components $G,\kappa_0,\kappa_1$; $S$ the twistor surface, $P=d\Pi/dG$, $d$ the total degree of $\Pi$; $\Sigma$ a twistor function; $\mathcal A:=2\mathrm{Sc}(\Xi\,dZ)$ the potential one-form, $\Xi$ the matrix one-form, $F=d\mathcal A$; $\alpha$ the rescaling function, $T$ the twistor; $a$ the ring's radius, $r_*^{2}=r_x^{2}+r_y^{2}+(r_z+ia)^{2}$, $\mathrm{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The join: one geometric statement and one algebraic statement

The corpus held the three pieces of one construction in three articles and never joined them; this article joins them, following Kassandrov and Rizcallah (arXiv:1612.06718, 2016). Geometrically, a congruence is a two-surface in projective twistor space, a spacetime point is a line in that space, and the congruence's spinor is the intersection of the two. Algebraically, the construction rests on one pair of first-order relations for the principal ratio, and the article shows that these hold for an arbitrary function of all three twistor components and not only of $G$ — which is what makes the rank statement work and, with one further reading of the parameter, closes the symmetry group.

### 2. The coordinate matrix, and the null plane

A point of complexified Minkowski space is a $2\times2$ complex matrix $Z$, and the incidence relation $\tau=Z\zeta$ attaches to a spinor $\zeta$ a second spinor $\tau$; the map $\zeta\mapsto(\zeta,Z\zeta)$ is complex linear from $\mathbb C^{2}$ into $\mathbb C^{4}$, its image is two-dimensional, and the pair is a twistor, so a spacetime point is a plane in twistor space, and every two-plane that is the graph of a linear map is the plane of exactly one point. On the real slice the plane is null: a twistor is null when $\tau^{*}\zeta-\zeta^{*}\tau=0$, and with $Z$ Hermitian this holds identically, since $\tau^{*}\zeta=\zeta^{*}Z^{*}\zeta=\zeta^{*}Z\zeta=\zeta^{*}\tau$ — checked on a hundred random Hermitian matrices, the worst relative residual at the double-precision floor, of order $10^{-15}$.

### 3. The twistor surface, and why the congruence is multivalued

Three projective coordinates and one equation leave a two-complex-dimensional surface $S$, and the congruence's spinor at $x$ is the intersection of $S$ with the line $L_x$. When $\Pi$ is a polynomial of total degree $d$ its restriction to the line is a polynomial in $G$ of degree at most $d$ — exactly $d$ unless the leading term degenerates — so the branch count at a point is $d$: the programme's many-valued $G$ is Bézout's theorem, the intersection number of a line with a surface. The singular locus is a tangency: when the line is tangent to the surface the roots coincide, the implicit resolution of $\Pi=0$ for $G$ fails, and $P=d\Pi/dG$ vanishes beside $\Pi$ — which is the condition the programme imposes.

### 4. The pair of relations, and its reach

For the principal ratio $G$ obtained from any $\Pi$, $\partial G/\partial w=G\,\partial G/\partial\upsilon$ and $\partial G/\partial v=G\,\partial G/\partial p$; differentiating $\Pi(G,\kappa_0,\kappa_1)=0$ at fixed coordinates with $\partial\Pi/\partial\upsilon=\partial\Pi/\partial\kappa_0$ and $\partial\Pi/\partial p=\partial\Pi/\partial\kappa_1$ gives $\partial G/\partial\upsilon=-(1/P)\partial\Pi/\partial\kappa_0$, $\partial G/\partial w=-(G/P)\partial\Pi/\partial\kappa_0$, $\partial G/\partial v=-(G/P)\partial\Pi/\partial\kappa_1$, $\partial G/\partial p=-(1/P)\partial\Pi/\partial\kappa_1$, and the pair is read off by inspection. So they are not properties of a solution: no generating function is special, and no solution has to be exhibited. Every twistor function obeys them — for any differentiable $\digamma_{\mathrm{twf}}(G,\kappa_0,\kappa_1)$ the component relations $\partial\kappa_0/\partial w=G\,\partial\kappa_0/\partial\upsilon$, $\partial\kappa_0/\partial v=G\,\partial\kappa_0/\partial p$ and the same for $\kappa_1$ carry the pair to $\digamma_{\mathrm{twf}}$ unchanged by the chain rule — but the eikonal holds for every twistor function while the wave equation holds only for functions of $G$, and the difference is computed, then reduced to a single Jacobian in the two twistor variables. Exactly two of the twistor's components are functionally independent: the map $x\mapsto(G,\kappa_0,\kappa_1)$ has Jacobian of rank exactly two, checked numerically at forty world points, so all three-by-three minors vanish and some two-by-two minor does not — which is the statement that the twistor field is a surface, and a surface is what a line has to meet.

### 5. The weakened symmetry group, and the potential that shifts

A rescaling $\zeta\mapsto\alpha(x)\zeta$ is not a symmetry unless $\alpha$ is restricted, and the restriction is the pair of relations; the source's reading is $\zeta\mapsto\alpha(T)\zeta$, $\tau\mapsto\alpha(T)\tau$, $T\mapsto\alpha(T)T$. It is a group because composition is multiplication of two functions of $T$, hence of the same type, and associativity is inherited; its orbits are the projective twistors, since $\alpha$ depends on $T$ and not on $x$, so the ratio of any two twistor components is invariant. The potential $\mathcal A=2\mathrm{Sc}(\Xi\,dZ)$ shifts as $\mathcal A\mapsto\mathcal A+d\ln\alpha$, which is the transformation of an electromagnetic potential under an abelian local change, and the two-form $F=d\mathcal A$ is invariant because $d\ln\alpha$ is closed — so the invariance is exact, and the corpus's minimal coupling is here derived rather than postulated. The group is a proper subgroup of the naive one, because the parameter must be a function of the twistor and must be restricted.

### 6. The three fields, and the caustic

Three distinct field equations hold on the solutions and all three are read from the same $\Pi$: the electromagnetic field built from second derivatives of $\ln G$, the spinor inside the potential in the form the paper derives, and the closed-form Yang–Mills triplet. The two claims about the field equations are quoted and not recomputed, because they belong to the programme's own machinery rather than to the twistor geometry. For the effective curvature and the electromagnetic field the singular locus is the same locus, and the twistor picture names it: the set of points whose line is tangent to the surface; tangency is one complex condition, hence two real conditions, so the singular set has codimension two. The static family is the test case: for the ring solution $\Pi=wG^{2}+(\upsilon-v+2ia)G-p$ with $z=z_3$ and $a$ the ring's radius, the tangency condition $P=0$ gives $G=-(z+ia)/w$, and substituting back leaves $\Pi|_{P=0}=-(r_x^{2}+r_y^{2}+(r_z+ia)^{2})/w=-r_*^{2}/w$, checked symbolically — so the tangency locus is $r_*^{2}=0$, the ring of radius $a$ in the plane $z=0$, with conditions $r_x^{2}+r_y^{2}+r_z^{2}=a^{2}$ and $2az=0$. The generator is a twistor function, $\Pi=G\kappa_0-\kappa_1+2iaG$, which vanishes at the printed root identically and gives exactly $-r_*^{2}/w$ at tangency. What it does not give: no action, hence no canonical quantisation; and no superposition, since a sum of two solutions satisfies the linear equations but not the congruence.

## What the Article Does Not Claim

It is not the Penrose transform: the incidence geometry is classical, but the object attached to a twistor is the general solution of a nonlinear first-order system, not a cohomology class. It does not recompute the Maxwell and Yang–Mills statements, which belong to the programme's machinery. It does not claim an action: there is none, so no canonical quantisation. It does not claim superposition: the congruence equations are nonlinear. It does not claim the group is the naive rescaling group: the parameter is restricted. It does not claim the printed polynomial is the twistor function: the difference $2ia(G-1)$ is recorded rather than corrected.

## Five-Sentence Summary

1. A congruence is a two-surface in projective twistor space, a spacetime point is a line, and the spinor is their intersection.
2. The incidence relation makes a spacetime point a null plane, checked on a hundred Hermitian matrices to order $10^{-15}$.
3. The surface has one equation in three projective coordinates, and its intersection number with a line is the degree $d$, which is why the congruence is $d$-valued.
4. The pair of first-order relations holds for every twistor function, the rank-two Jacobian was checked at forty points, and the restricted rescaling shifts the potential by an exact form, leaving $F$ invariant.
5. The electromagnetic, spinorial and Yang–Mills fields come from one $\Pi$, the caustic reproduces the ring of radius $a$, and there is no action and no superposition.

## One-Sentence Version

A null shear-free congruence is a twistor surface whose line intersections generate the fields, with one pair of relations holding for every generating function and the caustic of tangency reproducing the particle's ring.

## What This Simplification Omits

- The detailed derivations of the electromagnetic field, the spinor inside the potential and the Yang–Mills triplet; the Bézout count in full; notation and further reading.

Kept: the claim; the symbol list; the join and its two statements; the incidence relation and the $10^{-15}$ check; the surface, the degree $d$ and the tangency condition; the four partial derivatives and the pair; the chain-rule extension; the rank-two check at forty points; the rescaling group and the potential shift; the caustic with $r_*^{2}/w$ and the ring conditions; every non-claim.
