# __The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names__

----> <a href="../articles_physics_simplified/the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A hundred and thirty articles of the corpus carry a section called *Situation in Case of a Particular Spatial Direction*. Each declares one real unit pure element and reads the article's results in the frame it fixes. Fifteen of those articles declare the axis to be a null direction outright, and six more declare the axis of a massless propagation — a light signal, a vacuum wave, a massless momentum — whose four-vector is that same ray. In those twenty-one the declaration does something it does nowhere else: the axis itself becomes lightlike, and the two projectors of the declared direction become the two rays through it. The twenty-second, the stereographic chart, declares an ordinary spatial axis, and its clause records what the null reading does not cover: the two rays along the axis are not the string.

The passage was stated nowhere before this article. The conditional sections named the projectors and stopped; the null-field articles named the null legs and never connected them to the projectors. Each of the twenty-two sections now carries one clause that names the rays, and the derivation is here. The connection is short, it is exact, and it explains a sign that the corpus has been carrying without a reason.

**The claim.** One declared direction, read in the Hermitian sector, is a real unit pure element and fixes two idempotents. Those two idempotents, multiplied by $i$, are two null elements of the material sector, with null four-vectors $\tfrac12(1,-\vec u_{\mathrm r})$ and $\tfrac12(1,+\vec u_{\mathrm r})$. Every null leg of a null field whose axis is the declared direction is a positive multiple of one of them, the multiplier being the amplitude and the frequency of the leg. The declared direction and the light ray it names are therefore one datum, and the two readings are related by multiplication by $i$.

## The Declared Datum

The declaration is one real unit pure element $\vec u_{\mathrm r}$, $\vec u_{\mathrm r}^2=-1$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ such that $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. The axis is the direction and the ordered pair is the orientation bit. Nothing else is supplied, and everything below is a reading of that one datum.

Two features make the datum usable. It is Hermitian, so it lies in the sector whose elements are the observables, and it is pure, so its square is $-1$ and it generates a complex structure rather than a rotation angle. A direction in space is exactly an element with those two properties, and the corpus's convention articles use it in that role throughout.

## The Two Idempotents and the Two Rays

The declared direction fixes the two projectors

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12\bigl(e_t\pm i\vec u_{\mathrm r}\bigr).
$$

They are Hermitian, idempotent, $\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm}$, orthogonal, $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$, and they sum to the identity. Their norms vanish, $\langle\tilde\Pi_{\mathrm{id},\pm}\rangle_\natural=\tilde\Pi_{\mathrm{id},\pm}\tilde\Pi_{\mathrm{id},\pm}^\natural=0$, which is the statement that a projector onto a null direction is itself a zero divisor.

**Multiplying by $i$ moves the datum to the material sector.** The element $i\tilde\Pi_{\mathrm{id},\pm}$ is anti-Hermitian and therefore lies in $\mathbb{B}_\Phi$, and its material four-vector is

$$
i\tilde\Pi_{\mathrm{id},\pm}=\tfrac12\bigl(i e_t\mp\vec u_{\mathrm r}\bigr)\;\longleftrightarrow\;\tfrac12\bigl(1,\;\mp\vec u_{\mathrm r}\bigr),
$$

using $Q_t=i q'_t$ for the timelike component. Both four-vectors are null: $1^2-\lvert\vec u_{\mathrm r}\rvert^2=0$. They are the two future rays through the declared axis, and the choice between them is the choice of projector. So the declared direction, which in $\mathbb{B}_\Psi$ names a plane of projectors, names in $\mathbb{B}_\Phi$ the two rays along that direction, and the passage is multiplication by $i$ and nothing else.

**This is where the corpus's "outward" and "inward" belong.** A null direction in a Lorentzian manifold is a ray, not a line: the future ray and the past ray are different objects. The two projectors are the two future rays. When an article calls a null direction "outward" or "inward" it is naming one of them, and the sign it writes is the choice of projector. The ambiguity is not a convention about signs; it is the difference between $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$.

## The Frame Legs Are the Rays

Let the frame be the one adapted to the declared direction: $\vec u_t$ timelike, $\vec u_{\mathrm r}$ the axis, and $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ transverse, with $\vec u_t^2=+1$, $\vec u_{\mathrm r}^2=-1$ and all cross products zero in the interval. The two null legs of that frame are $\vec u_t+\vec u_{\mathrm r}$ and $\vec u_t-\vec u_{\mathrm r}$, and their four-vectors are

$$
\vec u_t+\vec u_{\mathrm r}\;\longleftrightarrow\;(1,\,\vec u_{\mathrm r}),\qquad \vec u_t-\vec u_{\mathrm r}\;\longleftrightarrow\;(1,\,-\vec u_{\mathrm r}),
$$

both null and both future, in the orthonormal frame of the declared direction. Compare with §*The Two Idempotents and the Two Rays*: the four-vector of $2i\tilde\Pi_{\mathrm{id},\mp}$ is exactly $(1,\pm\vec u_{\mathrm r})$. So the two legs of the frame and the two idempotents of the declared direction are the same two rays, and the correspondence is $\vec u_t+\vec u_{\mathrm r}\leftrightarrow 2i\tilde\Pi_{\mathrm{id},-}$ and $\vec u_t-\vec u_{\mathrm r}\leftrightarrow 2i\tilde\Pi_{\mathrm{id},+}$.

**What the correspondence says, and what it does not.** It says that the null direction, which the null-field articles carry as a frame letter, is an algebraic object of the declared direction: an idempotent of $\mathbb{B}_\Psi$ multiplied by $i$. It does not say that the frame leg and the idempotent are the same element: the frame leg is a covector basis letter, the idempotent is a projector, and the equality of the two statements is an equality of four-vectors. That distinction is the one the null-field article's own worked example turns on, where the one-form factor $d\beta=\vec u_t+\vec u_{\mathrm r}$ and the vector $\vec u_t-\vec u_{\mathrm r}$ are different objects and only the second is the principal direction.

**The multiplier is a normalisation, and nothing more.** A null leg of a field is a positive multiple of one of the two rays, the multiplier carrying the amplitude and the frequency. The discrete content is the choice of ray, and that choice is the choice of projector. This is why a null direction is a ray and not a line: the past ray is the other projector, and no continuous parameter takes one to the other.

## The Direction Field Is the Congruence

The conditional sections of the corpus declare one axis, once, for the whole article. A congruence is more: it is a declared direction at each point of a domain, that is a map from the domain into the set of unit pure elements, which is the two-sphere. The corpus has the two objects in different places and never says that one is the other.

**A congruence is a direction field, and the null congruence of a null field is its direction field.** The map is $\vec u_{\mathrm r}:\text{domain}\to S^2$, and the null ray at each point is the projector of that point. The example of the null-field article is the simplest instance: the map is the radial one, $\vec u_{\mathrm r}=\vec u_r$, singular at $r=0$ and defined everywhere else, and the congruence is the family of inward radial rays. The Kerr congruence of the programme is a second instance, with the map built from the complex-displaced kernel and its two sheets meeting on the ring.

Geodesy is then a statement about the map and not about a curve. With the direction field $\vec n$ the transport equation reads $\partial\vec n/\partial r'_t+(\vec n\cdot\vec\nabla_\Phi)\vec n=0$: the field is transported along itself. Shear-freeness is the statement that the map distorts the transverse metric conformally. Both are conditions on one map into $S^2$, which is why the conditional sections and the null-field articles are talking about the same thing.

## The Dictionary: Chart, Spinor, Bloch Vector

In the eikonal chart the direction field is carried by the stereographic coordinate $G$, and the chain runs through the spinor. The spinor is $\zeta=(1,G)$; its Bloch vector is

$$
\vec n=\frac{1}{1+\lvert G\rvert^2}\bigl(G+\bar G,\;-i(G-\bar G),\;1-\lvert G\rvert^2\bigr),
$$

which is the inverse stereographic map from $\mathbb{CP}^1$ to $S^2$. For $G=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$ it returns $\vec n=\vec u_r$: the components are $2\tan(\theta/2)\cos^2(\theta/2)\cos\theta_{\mathrm{azm}}=\sin\theta\cos\theta_{\mathrm{azm}}$, $\sin\theta\sin\theta_{\mathrm{azm}}$ and $\cos\theta$. So the declared axis of the conditional section, the Bloch vector of the spinor, and the principal null direction of the field are one direction, written in three languages.

The same chain gives the idempotent reading. The projector $\tilde\Pi_{\mathrm{id},+}$ is the density matrix of the spinor state $\zeta=(1,0)$ up to the factor $\tfrac12$: $\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec u_{\mathrm r})$ is a pure state, and $\tilde\Pi_{\mathrm{id},-}$ is the orthogonal one. The corpus's state articles read the same projector as a probability datum; the null-field articles read it as a light ray. Both readings are exact, and the difference is what is done with the object.

## The Chart Caveat

The chart $G=(x+iy)/(z+r)$ and the chart $G'=1/G=(z+r)/(x+iy)$ are the two affine charts of the same projective coordinate. The direction field computed from $G'$ is $(x,-y,-z)/r$, which is a half-turn about the $x$-axis, **not** $-\vec u_r$. The antipodal direction is produced by $G\mapsto-1/\bar G$, which sends $\vec n$ to $-\vec n$.

The caveat matters because a null direction is a ray, and the two rays of an axis are not antipodal points of the sphere in this chart. A formula moved from one chart to the other without the substitution reverses the wrong components, and the error is invisible in the modulus. The rule is: the direction is the Bloch vector of the spinor, the spinor transforms in the chart, and the direction follows the spinor. The two charts, the substitution that carries the spinor between them, and the locus the change of chart leaves fixed are the subject of [the string is the chart](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html).

## Checks

1. **Idempotence and nullity.** For $\vec u_{\mathrm r}=e_z$, $\tilde\Pi_{\mathrm{id},+}=\tfrac12(1+ie_z)$ satisfies $\tilde\Pi_{\mathrm{id},+}^2=\tfrac14(1+2ie_z-e_z^2)=\tfrac14(2+2ie_z)=\tilde\Pi_{\mathrm{id},+}$, and $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},+}^\natural=\tfrac14(1-(ie_z)^2)=\tfrac14(1+e_z^2)=0$.
2. **The four-vector.** $i\tilde\Pi_{\mathrm{id},+}=\tfrac12(i e_t-\vec u_{\mathrm r})$ has $Q_t=i/2$, hence $q'_t=Q_t/i=\tfrac12$, and vector part $-\tfrac12\vec u_{\mathrm r}$: the four-vector is $\tfrac12(1,-\vec u_{\mathrm r})$, null.
3. **The correspondence, both signs.** $2i\tilde\Pi_{\mathrm{id},-}=i e_t+\vec u_{\mathrm r}$ has four-vector $(1,\vec u_{\mathrm r})$, the leg $\vec u_t+\vec u_{\mathrm r}$; $2i\tilde\Pi_{\mathrm{id},+}=i e_t-\vec u_{\mathrm r}$ has four-vector $(1,-\vec u_{\mathrm r})$, the leg $\vec u_t-\vec u_{\mathrm r}$. Both legs have interval norm $1-\lvert\vec u_{\mathrm r}\rvert^2=0$, and so do both four-vectors.
4. **The Bloch vector.** $G=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$ at $\theta=1.1$, $\theta_{\mathrm{azm}}=0.4$ gives $\vec n=(0.820856,\,0.347052,\,0.453596)$, and $(\sin\theta\cos\theta_{\mathrm{azm}},\,\sin\theta\sin\theta_{\mathrm{azm}},\,\cos\theta)$ is the same triple.
5. **The second chart.** $G'=(x-iy)/(r-z)$ has $\lvert G'\rvert=\sin\theta/(1-\cos\theta)=\cot(\theta/2)$, and the formula returns $(\sin\theta\cos\theta_{\mathrm{azm}},\,-\sin\theta\sin\theta_{\mathrm{azm}},\,-\cos\theta)=(x,-y,-z)/r$.
6. **The antipode.** $G\mapsto-1/\bar G$ sends $\vec n$ to $-\vec n$, component by component, because $\lvert G\rvert\mapsto1/\lvert G\rvert$ and $G+\bar G\mapsto-(G+\bar G)/\lvert G\rvert^2$.

## Summary

One declared direction fixes two idempotents, and their imaginary multiples are the two future null rays along that direction, with four-vectors $\tfrac12(1,\mp\vec u_{\mathrm r})$. A null leg of a null field is a positive multiple of one of them, the multiplier being a normalisation, so the declared direction and the light ray it names are one datum read in the two sectors. A congruence is that declaration made at every point, a map into the two-sphere, and geodesy and shear-freeness are conditions on the map. The chain chart, spinor, Bloch vector writes the same direction three ways, and the two affine charts differ by a half-turn, not by an antipode.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}$ | The declared real unit pure element, the axis of the conditional section |
| $\vec u_{\mathrm r1}$, $\vec u_{\mathrm r2}$ | The ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$ |
| $\tilde\Pi_{\mathrm{id},\pm}$ | The two projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ of the declared direction |
| $i\tilde\Pi_{\mathrm{id},\pm}$ | The null elements of $\mathbb{B}_\Phi$ with four-vectors $\tfrac12(1,\mp\vec u_{\mathrm r})$ |
| $\theta$ | The boost parameter that takes the rest frame to the frame in which the axis is $\vec u_{\mathrm r}$ |
| $\zeta=(1,G)$ | The spinor of the direction and its stereographic coordinate |
| $\vec n$ | The Bloch vector of the spinor, the direction field, and the principal null direction |
| $\vec u_1$, $\vec u_2$ | The transverse orthonormal units of the declared frame |

## Further Reading

- [Null Maxwell Fields Are the Real Part of a Two-Eikonal Product: Bateman's Converse Derived Without Spin Coefficients](null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients.html), for the eikonal legs read as null rays, and for the twist criterion that decides when one of the two legs can be a real ray.
- [The Algebraic Vocabulary: Element, Conjugations, Six Subspaces and Two Ledgers](the-algebraic-vocabulary-element-conjugations-six-subspaces-and-two-ledgers.html), for the Hermitian and anti-Hermitian sectors, the conjugations and the norm.
- [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html), for the passage between the sectors that multiplication by $i$ performs.
- [The Null Four-Momentum: The Cone Derives the Unit Speed, the Mass Term Is Added](the-null-four-momentum.html), for the identity $\tilde P=2iE\tilde\Pi_{\mathrm{id}}(-\vec u)$ and the reading of a null momentum as a scaled idempotent.
- [The String Is the Chart: Two Stereographic Charts, the Spinor Pair and the Locus That Does Not Move](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html), for the two charts and the substitution the caveat above states.
- [The Optical Scalars of the Radial Null Congruence: Zero Shear, Zero Twist, and the Expansion That Follows the Ray](the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray.html), for the expansion, shear and twist of the congruence and the sign the ray carries.
- [The Newman–Penrose Formalism in Biquaternionic Form](the-newman-penrose-formalism-in-biquaternionic-form.html), for the null tetrad of zero divisors and the principal null direction as a root of the algebraic classification.
- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the worked example whose direction field is the radial map, and for the sign the article carries through its density and flux.
- [The Profile Freedom of a Null Field: One Function of One Characteristic, and the Three Conditions It Leaves Intact](the-profile-freedom-of-a-null-field-one-function-of-one-characteristic-and-the-three-conditions-it-leaves-intact.html), for the profile that removes the growth in $r$.
- [The Complex-Displaced Singularity and the Circle Electron](the-complex-displaced-singularity-and-the-circle-electron.html), for the displaced kernel whose congruence is a second instance of the direction field.
- [Nullness Is Not Radiation: A Static Null Field, Its Divergence-Free Flux and the Source Radiation Needs](nullness-is-not-radiation-a-static-null-field-its-divergence-free-flux-and-the-source-radiation-needs.html), for the static field that satisfies the null condition and radiates nothing.
- [The Mariot–Robinson Theorem in Spin-Coefficient Form: The Four Maxwell Equations and the Two That Force Geodesy and Shear-Freeness](the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html), for the proof that this direction field is geodesic and shear-free.
