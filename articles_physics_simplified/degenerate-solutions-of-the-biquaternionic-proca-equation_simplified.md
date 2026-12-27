# __Degenerate Solutions of the Biquaternionic Proca Equation (simplified)__

----> <a href="../articles_physics/degenerate-solutions-of-the-biquaternionic-proca-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A Proca solution is degenerate where its potential has vanishing quaternionic norm $\langle\tilde A_\Phi\rangle_{\natural}=-(a_t^{\prime})^2+\vec A^2=0$, and because that norm is real the degenerate set is a hypersurface — the light cone of field values, dimension three and codimension one — on which every non-zero potential lies in the stratum $\Sigma_{01}$ with purely imaginary weight $\eta=2ia_t^{\prime}$, while the field strength lies entirely in $\Sigma_{00}$, so the nilpotent stratum meets the material sector at the apex and nowhere else.

**The potency names.** The degenerate set is $\Sigma_{01}\cup\Sigma_{00}$: the **scaled idempotents**, at the halving scale, and the **nilpotents**.

**Symbols:** $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ the potential with real $a_t^{\prime}$ and $\vec A$; $\tilde F\in\mathbb{B}_V$ the field strength; $\langle\cdot\rangle_{\natural}$ the quaternionic norm; $\langle\cdot\rangle_*$ the definite norm; $\nu_m=m$; $\Sigma_{01}$ the sector with $N=0$ and $B^2\neq0$; $\Sigma_{00}$ the nilpotent stratum $B^2=0$; $\eta$ the sector weight; $\theta_{\mathrm{pwp}}$ the plane-wave phase; $\vec a_\parallel,\vec a_\perp$ the longitudinal and transverse amplitude parts.

## The Load-Bearing Ideas

### 1. The failure set is a hypersurface, not a codimension-two set

The degenerate potentials are $\mathcal N\cap\mathbb{B}_\Phi=\{\tilde A_\Phi=ia_t^{\prime}e_t+\vec A:-(a_t^{\prime})^2+\vec A^2=0\}$, the light cone of the four-vector $(a_t^{\prime},\vec A)$ with the apex included — one real equation on four real parameters.

Why one equation and not two: in the full algebra $\langle\tilde Q\rangle_{\natural}=0$ is complex, so it costs two real conditions and cuts the eight-dimensional algebra to six; on the material sector the same equation is real, because the four-vector's components are real and $\natural$ does not conjugate them.

So the material sector's cone has dimension three and codimension one, whereas on the full algebra it has dimension six and codimension two — and this codimension is what allows the polar word's two branches, since a connected open set cut by a hypersurface has two sides. The boundary is not a measure-zero set in the field's history: for a solution the local value moves in $\mathbb{B}_\Phi$, so the sign of the norm is a function of the point.

### 2. Only one sector appears on the potential

Squaring, $\tilde A_\Phi^2=-((a_t^{\prime})^2+\vec A^2)+2ia_t^{\prime}\vec A$; on the light cone $(a_t^{\prime})^2=\vec A^2$, so the scalar part is $-2(a_t^{\prime})^2$ and $\tilde A_\Phi^2=2ia_t^{\prime}(ia_t^{\prime}e_t+\vec A)=\eta\tilde A_\Phi$ with $\eta=2ia_t^{\prime}$ — the general weight formula $2Q_t$ with $Q_t=ia_t^{\prime}$, purely imaginary and non-zero, since on the cone $a_t^{\prime}=0$ forces $\vec A=0$.

So every non-zero lightlike potential is in $\Sigma_{01}$. There are no nilpotents: $\mathrm{Sc}(\tilde A_\Phi^2)=-((a_t^{\prime})^2+\vec A^2)$ is a negative real number unless the field vanishes, so $\tilde A_\Phi^2=0$ forces $\tilde A_\Phi=0$ and $\Sigma_{00}\cap\mathbb{B}_\Phi=\{0\}$.

The sector's idempotent is $\tilde Q_{\mathrm{id}}=\tilde A_\Phi/\eta$; putting $\vec u=\vec A/a_t^{\prime}$, a unit vector carrying the sign of $a_t^{\prime}$, gives $\tilde Q_{\mathrm{id}}=\frac{ie_t+\vec u}{2i}=\frac12(e_t-i\vec u)$, Hermitian, idempotent and null — so the sector keeps a null direction (the potential's spatial direction) and the weight (its scalar part).

### 3. The field strength sits in the other sector

The two objects live on different carriers of different dimensions, and the table collects the comparison.

| | potential $\tilde A_\Phi$ | field strength $\tilde F$ |
|---|---|---|
| carrier | $\mathbb{B}_\Phi$ | $\mathbb{B}_V$ |
| real dimension | $4$ | $6$ |
| norm | $-(a_t^{\prime})^2+\vec A^2$, real | $\sum_{\imath} f_{\imath}^2$, complex |
| cone, in equations | one real | two real |
| cone, dimension and codimension | $3$, and $1$ | $4$, and $2$ |
| trace $2Q_t$ | $2ia_t^{\prime}$ | $0$ |
| $B^2$ | $\vec A^2$ | $\sum_{\imath} f_{\imath}^2$ |
| sector of the cone | $\Sigma_{01}$ | $\Sigma_{00}$ |

On its cone $\tilde F^2=0$, so a non-zero field strength is in $\Sigma_{00}$: it cannot be in $\Sigma_{01}$, because a pure vector squares to a scalar (the cross terms vanish), so $\tilde F^2=\eta\tilde F$ with $\eta\neq0$ would put a scalar equal to a vector. The trace decides, and the two results are one result read twice: $\Sigma_{01}$ needs $\eta=2Q_t\neq0$, $\Sigma_{00}$ needs a vanishing trace.

One sector per object: in the Dirac case one object contains both sectors, while here they are separated between two objects, and no single element carries both. Two corollaries hold for every element of each carrier, not just for solutions: the potential is never nilpotent, and the field strength is never a scaled projection.

### 4. The massive plane-wave amplitude is strictly spacelike

With $\tilde A_\Phi=\tilde A_0\exp(-i\theta_{\mathrm{pwp}})$, $\tilde A_0=ia_t^{\prime}e_t+\vec a$, the dispersion relation $\omega^2 -4\pi^2\nu_\Phi^2=4\pi^2\nu_m^2$ and the Lorenz condition $a_t^{\prime}=\frac{1}{\omega}2\pi\vec\nu_\Phi\cdot\vec a$ leave the three real components of $\vec a$ as the amplitude data. Splitting $\vec a=\vec a_\parallel+\vec a_\perp$:

$$
\langle\tilde A_0\rangle_{\natural}=\vec a^2-\frac{1}{\omega^2}(2\pi\vec\nu_\Phi\cdot\vec a)^2=\vec a_\perp^2+\vec a_\parallel^2\frac{4\pi^2\nu_m^{2}}{\omega^2},
$$

a sum of two non-negative terms that vanish together only if both parts vanish, unless the second coefficient does. So for $\nu_m\neq0$ the coefficient $\nu_m^{2}/\omega^2$ is positive, the norm vanishes only for the zero amplitude, and every non-zero amplitude of a massive plane wave is spacelike — the opposite of the natural guess.

At $\nu_m=0$ the coefficient vanishes and $\langle\tilde A_0\rangle_{\natural}=\vec a_\perp^2$, vanishing exactly for the longitudinal amplitude and no other.

Two objects are called a plane wave: the complex one has norm $\langle\tilde A_0\rangle_{\natural}\exp(-2i\theta_{\mathrm{pwp}})$, degenerate everywhere or nowhere, while the real one, $\cos\theta_{\mathrm{pwp}}\tilde A_0$, has norm $\cos^2\theta_{\mathrm{pwp}}\langle\tilde A_0\rangle_{\natural}$ and is degenerate at its nodes — and the chart, being a chart of real values, sees the real wave. So a real massive plane wave is spacelike off its nodes and the apex on them.

### 5. The identity that links the two objects, and its two limits

For a plane wave the field strength's square is exactly $\tilde F_0^2=-4\pi^2\nu_m^2\langle\tilde A_0\rangle_{\natural}$: minus the mass squared times the potential's norm, for every plane wave, so the two degeneracies coincide except where the mass vanishes.

At $\nu_m=0$ the square vanishes for every amplitude and the field strength is a null bivector, non-zero for a transverse mode; the potential then sits on its cone only for the longitudinal amplitude, where the field strength vanishes. The two cones are not reached together: at zero mass every mode with a non-zero field strength has a spacelike potential, and every mode with a lightlike potential has no field strength. The mass is the switch — at $\nu_m\neq0$ the identity gives a strictly negative square because the amplitude's norm is strictly positive.

A caveat: neither statement survives a sum of modes with different momenta, because the field strength of a sum is not the sum of the field strengths and its square is not the sum of the squares. Indeed two lightlike values add to a non-lightlike one, $N((ie_t+\vec e_z)+(ie_t+\vec e_x))=N(2ie_t+\vec e_x+\vec e_z)=-4+2=-2$, so a superposition of modes passes through the cone.

### 6. What degeneracy is not

Not a zero field: the lightlike potential $ie_t+\vec e_z$ has $\langle\cdot\rangle_{\natural}=0$ and definite norm $2$, so it has a size and no $\natural$ norm — the exception is a node, where the value is the apex. Not a failure of the equation: the Proca equation, the Lorenz condition and the field strength all hold at a degenerate point; what fails is the reading of the potential in the chart's coordinates. Not imposed by the mass: the mass enters the identity as a coefficient and keeps the plane-wave amplitude spacelike, so it acts on degeneracy rather than causing it. Not two conditions on the potential, since the norm is one real equation. Not a condition on a single component: what vanishes is a quadratic form, and no component need vanish. And not the same statement for the two objects, which are different conditions on different carriers in different sectors.

In the polar word's terms, the chart is piecewise with four parameters on each branch and none on the light cone; on the boundary $r=0$, so the scale vanishes and the direction $\vec u$ survives alone, with the apex the one point where the direction is undetermined as well.

## Five-Sentence Summary

1. Degeneracy is the vanishing of the real quaternionic norm $-(a_t^{\prime})^2+\vec A^2$, so the degenerate set is a hypersurface of dimension three and codimension one.
2. Every non-zero lightlike potential lies in $\Sigma_{01}$ with weight $2ia_t^{\prime}$, and the nilpotent stratum meets the material sector only at the apex.
3. The field strength, being a pure vector with zero trace, lies entirely in $\Sigma_{00}$ when degenerate, so the two sectors are separated between two carriers rather than coexisting in one object.
4. A massive plane-wave amplitude has norm $\vec a_\perp^2+\vec a_\parallel^2 4\pi^2\nu_m^{2}/\omega^2$, hence is strictly spacelike, and the identity $\tilde F_0^2=-4\pi^2\nu_m^2\langle\tilde A_0\rangle_{\natural}$ ties the two objects' degeneracies together except at zero mass.
5. What fails at a degenerate point is the polar chart's scale, not the equation, the Lorenz condition or the field strength.

## One-Sentence Version

The degenerate set of the biquaternionic Proca equation is a codimension-one light cone on which the potential is a $\Sigma_{01}$ element of weight $2ia_t^{\prime}$, the field strength is a $\Sigma_{00}$ element, and the two degeneracies coincide only off the massless limit.

## What This Simplification Omits

- The conventions section, the full proof of $\Sigma_{01}\cap\mathbb{B}_V=\{0\}$, the detailed computation of $\tilde F_0$'s components, the count of parameters for a general plane wave, the comparison with the Dirac plane wave, the static solution reaching the apex, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the light-cone description and the one-versus-two-equation reason; the codimension and its role for the polar branches; the squaring and the weight; the absence of nilpotents; the idempotent; the comparison table; the trace argument; the sector-separation corollaries; the plane wave's two conditions and amplitude norm; the strict spacelike result with its zero-mass contrast; the complex-versus-real wave; the identity $\tilde F_0^2=-4\pi^2\nu_m^2\langle\tilde A_0\rangle_{\natural}$ and both limits; the superposition caveat with the explicit $-4+2=-2$; the six "what degeneracy is not" statements; and the boundary in the polar chart.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the lightlike direction the degenerate stratum selects, and the projection read is which of the two cones the solution lies on. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the two cones are the two rays, so which cone the solution lies on is the index of the projector. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
