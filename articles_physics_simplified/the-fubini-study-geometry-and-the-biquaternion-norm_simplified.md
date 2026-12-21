# __The Fubini–Study Geometry and the Biquaternion Norm (simplified)__

----> <a href="../articles_physics/the-fubini-study-geometry-and-the-biquaternion-norm.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ vanishes on the pure states, so it gives them no length directly; what it gives is the length as its *second* variation there, $ds^{2}_{\mathrm{FS}}=-\langle\delta\tilde Q_{\mathrm{id}}\rangle_{\natural}\rvert_{\text{tangential}}=\frac14\lvert d\vec u\rvert^{2}=\frac14(d\theta^{2}+\sin^{2}\theta\,d\theta_{\mathrm{azm}}^{2})$ — the Fubini–Study metric of the projective line, one quarter of the round metric of the Bloch sphere — while the Hermitian form separately fixes the transition probability.

## The Load-Bearing Ideas

### 1. Two forms, two jobs

The state space is the normalised hyperplane of the future cone, $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ with $\langle\tilde{Ϛ}_\Psi,e_t\rangle_*=\frac12$ and $\lvert\vec s_\Psi\rvert\le1$, and on that four-dimensional real space two symmetric forms live, which the whole geometry depends on keeping apart.

The plain (Hermitian) form $\langle\tilde H_{\Psi,1},\tilde H_{\Psi,2}\rangle_*=\mathrm{Sc}(\tilde H_{\Psi,1}\tilde H_{\Psi,2}^{*})=h_{t,1}h_{t,2}+\vec h_{\Psi,1}\cdot\vec h_{\Psi,2}$ is positive definite of inertia $(4,0)$ — the Euclidean pairing, and twice the Hilbert–Schmidt pairing of the matrix model, $\operatorname{tr}(M(\tilde H_{\Psi,1})M(\tilde H_{\Psi,2}))=2\langle\cdot,\cdot\rangle_*$ — so it measures *overlap*. The biquaternion norm $\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$ is indefinite of inertia $(1,3)$; its future cone is the positivity cone of the states and its boundary is the pure states, on which it vanishes — so it cannot measure length there directly. A quadratic form at a null direction has vanishing first variation and a second variation that carries the geometry, and that is the whole content of the Fubini–Study metric. Neither form is the algebra's product: the norm is the determinant of the matrix model and the pairing its trace, so the geometry is a statement about those two canonical functionals.

### 2. The line element comes from the second variation, twice over

Differentiating $\tilde Q_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ along the boundary ($\lvert\vec u\rvert=1$, so $\vec u\cdot\delta\vec u=0$) gives $\delta\tilde Q_{\mathrm{id}}=\frac12 i\,\delta\vec u$, and with $(\delta\vec u)^{2}=-\lvert\delta\vec u\rvert^{2}e_t$,

$$
\langle\delta\tilde Q_{\mathrm{id}}\rangle_{\natural}=\bigl(\tfrac12 i\delta\vec u\bigr)\bigl(-\tfrac12 i\delta\vec u\bigr)=\tfrac14(\delta\vec u)^{2}=-\tfrac14\lvert\delta\vec u\rvert^{2}e_t ,
$$

negative on tangential displacements, so the metric is the negative of the form there: $ds^{2}_{\mathrm{FS}}=\frac14\lvert d\vec u\rvert^{2}=\frac14(d\theta^{2}+\sin^{2}\theta\,d\theta_{\mathrm{azm}}^{2})$ — one quarter of the round metric $d\Omega^{2}$ of the unit Bloch sphere, equivalently a round sphere of radius $\frac12$, whose total area is $\pi$.

The minus sign converts the algebra's $(1,3)$ normalisation into a positive length; the same displacement has negative spatial norm in the $(1,3)$ coordinates, so the two statements agree. The second, independent derivation uses a normalised spinor $\tilde\Xi$ (with $2\,\mathrm{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)=1$) and the ray-space expression $ds^{2}=2\,\mathrm{Sc}(d\tilde\Xi^{\dagger}d\tilde\Xi)-\lvert2\,\mathrm{Sc}(\tilde\Xi^{\dagger}d\tilde\Xi)\rvert^{2}$, the second term removing the phase direction; the derivatives give $2\,\mathrm{Sc}(\partial_\theta\tilde\Xi^{\dagger}\partial_\theta\tilde\Xi)=\frac14$, $2\,\mathrm{Sc}(\partial_{\theta_{\mathrm{azm}}}\tilde\Xi^{\dagger}\partial_{\theta_{\mathrm{azm}}}\tilde\Xi)=\sin^{2}\frac{\theta}{2}$ and $\lvert2\,\mathrm{Sc}(\tilde\Xi^{\dagger}d\tilde\Xi)\rvert^{2}=\sin^{4}\frac{\theta}{2}d\theta_{\mathrm{azm}}^{2}$, so

$$
ds^{2}=\tfrac14d\theta^{2}+\sin^{2}\tfrac{\theta}{2}\bigl(1-\sin^{2}\tfrac{\theta}{2}\bigr)d\theta_{\mathrm{azm}}^{2}=\tfrac14d\theta^{2}+\tfrac14\sin^{2}\theta\,d\theta_{\mathrm{azm}}^{2},
$$

the same line element, as it must be, since the idempotent is the bilinear companion $\tilde\Xi\tilde\Xi^{\dagger}$ of the spinor.

The factor $\frac14$ is the square of the double-cover ratio: the angle between two rays is half the angle between the corresponding Bloch vectors, and the ratio of metrics is the square of that half — the Fubini–Study metric is the metric induced on the ray space by the unit spinor sphere $S^{3}$ through the Hopf fibration $S^{3}\to S^{2}$, the same $SU(2)\to SO(3)$ the corpus exhibits as the unit real quaternions. It is fixed by the normalisation $\mathrm{Sc}(e_t)=1$; a rescaling of the scalar part rescales the metric, and the invariant statement is that the Fubini–Study metric is a *fixed multiple* of the round metric, the multiple being the squared double-cover ratio.

### 3. The metric is Kähler, with every structure from the algebra

The complex structure at a point $\vec u$ of the boundary is $J_{\vec u}(v)=\vec u\times v=\frac12[\vec u,v]$ on tangent $v$, since $\vec u\times(\vec u\times v)=-v$; it is integrable because the sphere is the projective line, and it is the algebra's own antisymmetric product restricted to the boundary. The metric $g(\delta_1,\delta_2)=\frac14\delta_1\vec u\cdot\delta_2\vec u$ is $J$-invariant, and the symplectic form is

$$
\omega(\delta_1,\delta_2)=-\,i\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}[\delta_1\tilde Q_{\mathrm{id}},\delta_2\tilde Q_{\mathrm{id}}]\bigr)=\tfrac14\vec u\cdot(\delta_1\vec u\times\delta_2\vec u)=\tfrac14\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}} ,
$$

the factor $i$ converting the anti-Hermitian commutator's imaginary scalar part into a real two-form, and no metric input entering beyond $\mathrm{Sc}(e_t)=1$. The pair $(g,\omega)$ is Kähler; the sphere of radius $\frac12$ has Gaussian curvature $4$, also the holomorphic sectional curvature in this normalisation; and the total symplectic area is $\int_{S^{2}}\omega=\frac14\int_{0}^{2\pi}\!\!\int_{0}^{\pi}\sin\theta\,d\theta\,d\theta_{\mathrm{azm}}=\pi$. In the stereographic coordinate $w=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$ inherited from the spinor, $ds^{2}=\lvert dw\rvert^{2}/(1+\lvert w\rvert^{2})^{2}$ with Kähler potential $K=\log(1+\lvert w\rvert^{2})$ — the logarithm of the spinor norm — under the stated normalisation in which $g_{w\bar w}=1/(1+\lvert w\rvert^{2})^{2}$ with no factor of two.

### 4. Distances, and the one triangle behind three quantities

The pure states are $\tilde Q_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ with $\lvert\vec u\rvert=1$, a bijection from $S^{2}$ onto them, with $\tilde Q_{\mathrm{id}}(-\vec u)=e_t-\tilde Q_{\mathrm{id}}(\vec u)$ the complementary projection; their rays $[\tilde\Xi]=\mathbb{C}\tilde\Xi$ are the projective line, $\mathbb{P}^{1}(\mathbb{C})\cong S^{2}$. The Hermitian form gives the overlap through the quaternion product $\vec u_1\vec u_2=-\vec u_1\cdot\vec u_2+\vec u_1\times\vec u_2$:

$$
2\langle\tilde Q_{\mathrm{id}}(\vec u_1),\tilde Q_{\mathrm{id}}(\vec u_2)\rangle_*=\tfrac12\bigl(1+\vec u_1\cdot\vec u_2\bigr)=\cos^{2}\frac{\theta}{2},\qquad d_{\mathrm{FS}}=\tfrac12\theta=\arccos\lvert\langle\tilde\Xi|\xi_{\mathrm{alt}}\rangle\rvert .
$$

With the trace distance $D$ of the companion exercise, the three boundary quantities are monotone functions of one another — $2\langle\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\rangle_*=\cos^{2}d_{\mathrm{FS}}$, $D=\sin d_{\mathrm{FS}}$, $d_{\mathrm{FS}}=\arcsin D$ — one geometry, not three: the plain form gives the squared cosine, the trace distance the sine, the Fubini–Study distance the angle, and $D^{2}+2\langle\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\rangle_*=1$ is the Pythagorean identity of that triangle. The checks: coincident rays give $\theta=0$, $d_{\mathrm{FS}}=0$; orthogonal rays give $\theta=\pi$, $d_{\mathrm{FS}}=\pi/2$, the maximal distance — the diameter is $\pi/2$, not $\pi$, because the antipode of $\vec u_1$ corresponds to the orthogonal complement of the ray and not to the same ray. Uniqueness is two-step: $U(2)$ acts transitively on the rays and $SO(3)$ on the boundary, so any invariant metric is a multiple of the round one (symmetry fixes it up to a constant), and the normalisation fixes the constant, because the transition probability must be $\cos^{2}d_{\mathrm{FS}}$ and the line element must be $-\langle\delta\tilde Q_{\mathrm{id}}\rangle_{\natural}$ with $\mathrm{Sc}(e_t)=1$. If the physical Bloch vector has radius $r_0$, the metric is multiplied by $r_0^{2}$ and the distance by $r_0$.

### 5. The interior: the norm gives the flat metric, and the Bures metric is imported

The same computation inside the ball, now for all displacements, gives $\langle\delta\tilde{Ϛ}_\Psi\rangle_{\natural}=-\frac14\lvert\delta\vec s_\Psi\rvert^{2}e_t$, so the biquaternion norm supplies the flat Euclidean metric $\frac14\lvert d\vec s_\Psi\rvert^{2}$ everywhere — which restricts correctly on the boundary, where the radial part of a tangential displacement vanishes. The statistically distinguished interior metric is the Bures metric (equivalently the quantum Fisher information),

$$
ds^{2}_{\mathrm{Bures}}=\tfrac14\Bigl(\frac{ds^{2}}{1-s^{2}}+s^{2}d\Omega^{2}\Bigr)=\tfrac14\Bigl(\lvert d\vec s_\Psi\rvert^{2}+\frac{(\vec s_\Psi\cdot d\vec s_\Psi)^{2}}{1-s^{2}}\Bigr),\qquad s=\lvert\vec s_\Psi\rvert ,
$$

a standard result and not an algebraic one: the infinitesimal form of the Uhlmann transition probability, the unique metric on the ball monotone under stochastic maps that reduces to Fubini–Study on the boundary. With $r=\sin\theta$ and $u(\vec s_\Psi)=(\sqrt{1-s^{2}},\vec s_\Psi)$, $\lvert du\rvert^{2}=ds^{2}/(1-s^{2})+s^{2}d\Omega^{2}$, so $ds^{2}_{\mathrm{Bures}}=\frac14\lvert du\rvert^{2}=\frac14(d\theta^{2}+\sin^{2}\theta\,d\Omega^{2})$: the round metric of the $3$-sphere of radius $\frac12$ on its northern hemisphere, with the maximally mixed state at the pole, the pure states on the equator and the latitude equal to the purity. On four hundred random pairs of states the geodesic distance $d=\frac12\arccos\langle u_1,u_2\rangle=\arccos F$ agrees to $3.1\times10^{-14}$. The distance from the maximally mixed state to purity is $\pi/4$, between two orthogonal pure states $\pi/2$, and the equator is a sphere of radius $\frac12$ whose metric is the $\frac14$ of the Fubini–Study normalisation — the same $\frac14$ being $(\frac12)^{2}$ and the squared double-cover ratio is one fact, because the boundary fixes the radius of the hemisphere that has that boundary.

| | flat form from the norm | Bures metric |
|---|---|---|
| angular term at radius $s$ | $\frac14s^{2}d\Omega^{2}$ | $\frac14s^{2}d\Omega^{2}$ |
| radial coefficient | $1$ | $1/(1-s^{2})$ |
| distance from centre to purity | $\frac12$ | $\pi/4$ |
| isometry group | the congruence group | $O(3)$ |

The two agree on every sphere $s=\mathrm{const}$ at every radius and differ in the radial coefficient alone, a ratio $2/\pi$ in the radial distance; the hemisphere is not homogeneous, its latitude being an invariant, which is the geometric reason a metric invariant under the whole congruence group cannot be the Bures metric. What diverges as $r\to1$ is the Bloch coordinate and not the geometry: the factor $1/(1-s^{2})$ is the Jacobian of $r=\sin\theta$. What the picture does not explain is why the monotone metric rather than another — that criterion, monotonicity under stochastic maps, is not an algebraic relation of $\mathbb{B}$, so the interior metric is imported and the article says so.

## What the Article Does Not Claim

- The interior (Bures) metric is not derived from the algebra. The algebra determines its boundary value, its value at the centre, and the flat alternative it is not; it does not determine the interpolation.
- The complex structure does not live on $\mathbb{B}_\Psi$: multiplication by $i$ exchanges the sectors, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$; the geometry is that of the state module $\mathbb{B}\tilde\Pi_{\mathrm{id},++}\cong\mathbb{C}^{2}$, descended to the boundary through $\tilde\Xi\mapsto\tilde\Xi\tilde\Xi^{\dagger}$, and treating $\mathbb{B}_\Psi$ as a complex vector space is the characteristic error this separation avoids.
- All normalisation statements are relative to the scalar part: the factor $\frac14$, the area $\pi$ and the curvature $4$ are stated with $\mathrm{Sc}(e_t)=1$.
- The physical identification of $\vec u$ with a direction in space, and any radius $r_0$, is a separate posit.
- The article does not do the informational interpretation of this geometry, which belongs to the informational articles, nor the spin-specific interpretations.

## Five-Sentence Summary

1. The biquaternion norm vanishes on the pure states and cannot give them a length, but its second variation on that null boundary does, yielding $ds^{2}_{\mathrm{FS}}=-\langle\delta\tilde Q_{\mathrm{id}}\rangle_{\natural}=\frac14\lvert d\vec u\rvert^{2}$, one quarter of the round Bloch-sphere metric, of area $\pi$, with the factor $\frac14$ the square of the double-cover ratio.
2. The Hermitian form gives the overlap rather than the distance, $2\langle\tilde Q_{\mathrm{id}}(\vec u_1),\tilde Q_{\mathrm{id}}(\vec u_2)\rangle_*=\cos^{2}(\theta/2)$, so the plain form supplies the squared cosine, the trace distance the sine, and the Fubini–Study distance the angle $d_{\mathrm{FS}}=\theta/2$.
3. The metric is Kähler with complex structure $J(v)=\vec u\times v$ from the algebra's commutator and symplectic form $\omega=-\,i\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}[\delta_1\tilde Q_{\mathrm{id}},\delta_2\tilde Q_{\mathrm{id}}])=\frac14\vec u\cdot(\delta_1\vec u\times\delta_2\vec u)$, the sphere having curvature $4$ and area $\pi$.
4. The boundary metric is unique up to a scale that the normalisation fixes, and the interior is a different matter: the norm gives the flat $\frac14\lvert d\vec s_\Psi\rvert^{2}$ everywhere, while the statistically distinguished interpolation is the Bures metric, the northern hemisphere of radius $\frac12$ with $\pi/4$ from pole to equator.
5. The two interior forms agree in every angular term and differ in the radial coefficient alone, $1$ against $1/(1-s^{2})$ — a ratio $2/\pi$ — so the algebra gives the pure-state geometry exactly and the flat geometry everywhere, but the interpolation is imported because monotonicity is not an algebraic relation.

## One-Sentence Version

The biquaternion norm, though zero on the pure states, generates the Fubini–Study metric as its second variation there — one quarter of the round sphere, Kähler with the commutator as complex structure — while the interior Bures metric is imported rather than derived.

## What This Simplification Omits

- The article's road map, the full spinor derivative list and the matrix-unit relations $y^{2}=x^{2}=0$, $xy=\tilde\Pi_{\mathrm{id},++}$, $yx=e_t-\tilde\Pi_{\mathrm{id},++}$, the Hopf-connection and Berry-phase aside, the discussion of symmetry, divergence and the three consequences of the hemisphere picture beyond the lines kept, the summary of notation and the further reading.

Kept: the state space and both forms with their inertias, matrix readings and the determinant/trace remark; the idempotent variation with the negative sign and its rationale, the line element and the $\frac14$/area $\pi$, the full spinor derivation and the double-cover reading with the normalisation caveat; the complex structure, $J$-invariance, symplectic form in both forms, curvature $4$, area integral and Kähler potential; the pure-state parametrisations, the transition probability, the three equivalent boundary quantities with the Pythagorean identity, the diameter $\pi/2$, the two-step uniqueness and the $r_0$ scaling; the flat interior form, the Bures formula with both checks, the hemisphere with $3.1\times10^{-14}$ on four hundred pairs, the three numbers $\pi/4$, $\pi/2$ and the $\frac12$ radius, the flat-versus-Bures table, the Jacobian remark and the import disclaimer; and all five disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the norm's own splitting, and the projection read is the real part against the imaginary part.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
