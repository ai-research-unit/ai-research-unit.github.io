# __The Conformal Group in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-conformal-group-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra carries the conformal *structure* — the zero set of its norm is the light cone, and the algebra inverse composed with parity is the conformal inversion from which the special conformal transformations are built — but it does not carry the conformal *group*: six of the fifteen generators are elements of $\mathbb{B}$, the dilation is realized by a non-invertible element, and translations and special conformal transformations are not elements of $\mathbb{B}$ at all.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## The Load-Bearing Ideas

### 1. The fifteen generators

A conformal transformation is a diffeomorphism whose pullback of the metric is a positive multiple of the metric, $\xi^{*}g=\Omega^{2}g$ with $\Omega>0$; it need not preserve lengths, it preserves the null directions. The conformal group of Minkowski space is $O(2,4)$, of dimension $15$; its connected component is $SO_{+}(2,4)$, double-covered by $SU(2,2)$, and it is the Poincaré group completed by the dilations and the special conformal transformations.

| Family | Symbol | Count | Finite action on $x$ |
|---|---|---|---|
| Lorentz | $M_{\imath\jmath}$ | 6 | $x\mapsto\Lambda x$ |
| Translations | $P_{\imath}$ | 4 | $x\mapsto x+a$ |
| Dilation | $D$ | 1 | $x\mapsto\digamma_{\mathrm{cfm}}x$ |
| Special conformal | $\mathcal K_{\imath}$ | 4 | $x\mapsto\dfrac{x+a\,x^{2}}{1+2a\cdot x+a^{2}x^{2}}$ |

The brackets are $[D,P_{\imath}]=-P_{\imath}$, $[D,\mathcal K_{\imath}]=\mathcal K_{\imath}$, $[D,M_{\imath\jmath}]=0$, $[P_{\imath},P_{\jmath}]=0$, $[\mathcal K_{\imath},\mathcal K_{\jmath}]=0$, $[P_{\imath},\mathcal K_{\jmath}]=2(\delta_{\imath\jmath}D-M_{\imath\jmath})$, $[M_{\imath\jmath},\mathcal K_\rho]=\delta_{\jmath\rho}\mathcal K_{\imath}-\delta_{\imath\rho}\mathcal K_{\jmath}$, plus the standard Lorentz brackets; the symbol $\mathcal K_{\imath}$ is used because the literature's $K_{\imath}$ is taken in this series by the boost generator $i\vec e_{\imath}$, which *is* an element of the algebra — a distinction that matters below.

Where the generators live: the Lorentz generators $\vec e_{\imath}$ and $i\vec e_{\imath}$ are elements of $\mathbb{B}$; the other nine are differential operators on the coordinates, not elements of $\mathbb{B}$ — six inside the algebra, nine outside, this being the theme of the article. Historically the group entered physics in 1909–10 through Bateman and Cunningham, following Lie's 1871 work, by setting the fourth coordinate to $ir'_t$; Maxwell's equations are conformally invariant in four dimensions while the massive laws are not, and fixing $\digamma_{\mathrm{cfm}}=1$ leaves the ten-parameter Poincaré group.

### 2. The N-null cone is already algebraic

A displacement $\tilde Q\in\mathbb{B}_\Phi$ is null exactly when $\langle\tilde Q\rangle_{\natural}=0$, equivalently $\tilde Q\tilde Q^{\natural}=0$, and an element of $\mathbb{B}$ is a zero divisor exactly when its norm vanishes; the light cone is therefore the material sector's slice of the zero-divisor cone. Every family preserves it. Lorentz: rotor conjugation preserves the form pointwise, $\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$, since both factors have unit norm — these are the isometries, leaving the form unchanged rather than scaling it. Dilation: $\langle\digamma_{\mathrm{cfm}}\tilde Q\rangle_{\natural}=\digamma_{\mathrm{cfm}}^{2}\langle\tilde Q\rangle_{\natural}$, preserving the zero set and changing the scale. Translation: a shift does not preserve the form pointwise, but $\langle(\tilde Q_1+\tilde Q_3)-(\tilde Q_2+\tilde Q_3)\rangle_{\natural}=\langle\tilde Q_1-\tilde Q_2\rangle_{\natural}$, so null displacements go to null displacements. Inversion: $\langle I(\tilde Q)\rangle_{\natural}=1/\langle\tilde Q\rangle_{\natural}$. Two qualifications: the inversion is undefined where the form vanishes — on the light cone of the origin — so on $\mathbb{B}_\Phi$ the conformal transformations are partly defined rational maps, the global versions living on the compactification; and the invariance of the cone is a statement about the *object*, which by itself does not produce a group action inside $\mathbb{B}$.

### 3. Dilations: expressible, but not of the group

The dilation $\tilde Q\mapsto\digamma_{\mathrm{cfm}}\tilde Q$ can be written as multiplication on both sides by a central element, $\tilde Q\mapsto\sqrt{\digamma_{\mathrm{cfm}}}e_t\tilde Q\sqrt{\digamma_{\mathrm{cfm}}}e_t$, and that display shows both what the algebra provides and what it withholds. The element $\sqrt{\digamma_{\mathrm{cfm}}}e_t$ has norm $\digamma_{\mathrm{cfm}}\neq1$, so it lies outside $SL(2,\mathbb{C})$: the dilation is realizable *by* the algebra but is not *of* the group of the algebra. It is not an algebra automorphism — $\digamma_{\mathrm{cfm}}(\tilde Q\tilde Q_1)\neq(\digamma_{\mathrm{cfm}}\tilde Q)(\digamma_{\mathrm{cfm}}\tilde Q_1)$ for $\digamma_{\mathrm{cfm}}\neq1$, so it cannot be read as a relabelling of the product. And its generator is not an inner derivation: extended to all of $\mathbb{B}$ the dilation is $\digamma_{\mathrm{cfm}}$ times the identity, of trace $8\digamma_{\mathrm{cfm}}$, while every inner derivation of the eight-dimensional algebra is scalar-free — so no element of $\mathbb{B}$ generates the dilation by commutator. That is the precise sense in which one of the fifteen parameters sits half inside the algebra.

### 4. Inversion, and the distinction that must be recorded

For $\tilde Q\in\mathbb{B}_\Phi$ with $\langle\tilde Q\rangle_{\natural}\neq0$,

$$
I(\tilde Q)=\frac{\tilde Q}{\langle\tilde Q\rangle_{\natural}}=\boxed{\ (\tilde Q^{\natural})^{-1}\ },
$$

the four-vector form of $Q_{\imath}\mapsto Q_{\imath}/x^{2}$; it is the quaternion conjugate followed by the algebra inverse, because $\langle\tilde Q^{\natural}\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$ and the norm is a central scalar. Two properties follow: $I^{2}=\mathrm{id}$ where defined, and $\langle I(\tilde Q)\rangle_{\natural}=1/\langle\tilde Q\rangle_{\natural}$ — so $I$ maps the light cone to itself with reciprocal scale factor, and unlike the Lorentz, dilation and translation parts it is a rational map of the module.

The algebra's own inverse is $\tilde Q^{-1}=\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, which differs from $I$ by the spatial reflection of the vector part — an improper Lorentz transformation already in the conformal group, so the group generated is the same, but the two maps are different: writing "inversion is the biquaternion inverse" without this qualification is false, and the correction is exactly parity.

### 5. Special conformal transformations: a translation between two inversions

$$
\tilde Q_2=I\bigl(I(\tilde Q)+\tilde Q_3\bigr)=\frac{\tilde Q+\tilde Q_3\langle\tilde Q\rangle_{\natural}}{1+2\langle\tilde Q,\tilde Q_3\rangle_{\natural}+\langle\tilde Q_3\rangle_{\natural}\langle\tilde Q\rangle_{\natural}},\qquad \tilde Q_3\in\mathbb{B}_\Phi,
$$

with $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\tfrac12(\langle\tilde Q_1+\tilde Q_2\rangle_{\natural}-\langle\tilde Q_1\rangle_{\natural}-\langle\tilde Q_2\rangle_{\natural})$, the polar form — the complex bilinear dot product, which on $\mathbb{B}_\Phi$ is the Minkowski inner product. In components, with $x^{2}=\langle\tilde Q\rangle_{\natural}$ and $a\cdot x=\langle\tilde Q,\tilde Q_3\rangle_{\natural}$, this is the standard $Q_{2\imath}=(Q_{\imath}+a_{\imath}x^{2})/(1+2a\cdot x+a^{2}x^{2})$, the two formulas agreeing to $10^{-13}$ on random four-vectors in the $Q_t=iq'_t$ reading.

This answers in part the open question of the Poincaré article: the translation does appear as a product of generalized inversions, but the product is the *special conformal* transformation, not the translation, and it is not linear in $\tilde Q$ — the translation itself remains an additive shift. Two qualifications: the expression is fractional, not the two-sided linear map $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$; and it is only partly defined, the inversion being singular on the N-null cone of the origin and the denominator vanishing on a cone as well — globally these are transformations of the compactification. Expanding to first order in $a$ gives $\delta Q_{\imath}=a_{\imath}x^{2}-2Q_{\imath}(a\cdot x)=-a_{\jmath}\mathcal K_{\jmath}Q_{\imath}$: the algebra produces the finite transformation but not an element of $\mathbb{B}$ that generates it.

### 6. Where the algebra strains

Dimension: $\mathbb{B}$ has real dimension $8$ and its unit-norm subgroup $SL(2,\mathbb{C})$ real dimension $6$, against the conformal group's $15$; $\mathfrak{so}(2,4)$ is fifteen-dimensional while the commutator of $\mathbb{B}$ closes on a six-dimensional Lie algebra — no arrangement of the existing algebra closes the gap. Linearity: the natural self-action $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves the form pointwise, hence produces isometries only, never dilations; for a rotation it is an inner automorphism, for a boost the twisted map $\tilde U_{\Psi,\mathrm b}\tilde Q\tilde U_{\Psi,\mathrm b}$ (since $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$), linear but not multiplicative — either way linear in $\tilde Q$, and the special conformal transformations are not. Classified: the six Lorentz generators are elements of $\mathbb{B}$; the dilation is realized by a non-invertible element and its generator is a non-inner, nonzero-trace linear map; the four translations are affine; the four special conformal transformations are fractional. The size of the linearly realized part: the transformations acting linearly or affinely are exactly the similarities $x\mapsto\digamma_{\mathrm{cfm}}\Lambda x+a$ — Lorentz (6) plus dilation (1) plus translations (4), dimension $11$ — and the four remaining generators are precisely the nonlinear part; the algebra carries all eleven, the last four only through the nonlinear inversion. That is the sharp form of the boundary.

The second sector: the Lorentz action extends to the whole algebra and preserves $\mathbb{B}_\Psi$ as well, and the inversion preserves each sector separately since the form is real on both — but the translations are $\mathbb{B}_\Phi$-valued and the special conformal transformations are anchored there, so the full conformal group has no canonical action on the informational sector; whether $\mathbb{B}_\Psi$ is meant to be conformally invariant, and with what weight, is not determined by the algebra. This is a gap, not a result.

Larger homes: the Ahlfors–Vahlen construction uses $2\times2$ matrices with entries in $\mathrm{Cl}_{1,3}$, of real dimension $16$ — twice that of $\mathbb{B}$, which is its even subalgebra $\mathrm{Cl}_{+,1,3}$ — and the ambient matrix algebra $M_2(\mathrm{Cl}_{1,3})$ has real dimension $64$; alternatively the conformal group is a rotation group of a six-dimensional space, the conformal compactification being the projectivized null cone of $\mathbb{R}^{2,4}$, with $\mathrm{Cl}_{2,4}$ bivectors spanning the fifteen-dimensional algebra and its even subalgebra — the home of conformal rotors — of real dimension $32$, four times $\mathbb{B}$.

### 7. The compactification, and its boundaries

The space on which the conformal group acts globally is the $*$-unitary group $\mathrm{U}(2)=\{\tilde Q:\tilde Q\tilde Q^{*}=e_t\}$ — compact, of real dimension $4$, not the norm-units $SL(2,\mathbb{C})$; the two unit conditions belong to different forms and must not be merged. Every element factors as a phase times a unit real quaternion, $\tilde Q=cq$ with $\lvert c\rvert=1$, $q\in\mathbb{B}_H$, $qq^{*}=e_t$, two-to-one, so $\mathrm{U}(2)\cong(\mathrm{U}(1)\times SU(2))/\{\pm(e_t,e_t)\}\cong(S^{1}\times S^{3})/\mathbb{Z}_2$ — verified by factoring fifty random star-unitary elements, the phase being a square root of the norm and the remaining factor unit-norm, real-quaternionic and star-unitary, to $6\times10^{-16}$.

The chart is the Cayley transform at a $*$-unitary pole, $\tilde U_{\mathrm C}=(\tilde Q-p)(\tilde Q+p)^{-1}$, with $p=ie_t$ for $\mathbb{B}_\Psi$ and $p=e_t$ for $\mathbb{B}_\Phi$ — each pole in the sector not being charted. Both charts land in the $*$-unitary group, checked on fifty elements of each sector to $7\times10^{-16}$, and both invert by $\tilde Q=p(e_t+\tilde U_{\mathrm C})(e_t-\tilde U_{\mathrm C})^{-1}$, the round trip returning to $3\times10^{-15}$; a chart never fails on the sector it charts. The boundary is where the chord $e_t-\tilde U_{\mathrm C}$ is a zero divisor, equivalently where $\tilde Q$ sits on the light cone through the pole; the light cone of the origin is the corresponding locus for $e_t+\tilde U_{\mathrm C}$, verified in both directions to $3\times10^{-15}$; and where both chords vanish the boundary is a two-sphere.

That sphere is the set of half-turns: vanishing of both chords gives $\langle\tilde U_{\mathrm C}\rangle_{\natural}=-1$ and $\langle e_t,\tilde U_{\mathrm C}\rangle_{\natural}=0$, so the chart value is a scalar-free star-unitary element of norm $-1$, with spectrum $\{\eta,-\eta\}$ and $\eta=\pm1$ — the whole sphere being $\tilde U_{\mathrm C}=\pm i\vec n$, $\vec n\in S^{2}$, with $\tilde U_{\mathrm C}^{2}=e_t$ and $\langle\tilde U_{\mathrm C}\rangle_{\natural}=-1$, verified on fifty unit vectors to $10^{-15}$. That sphere is the Bloch sphere of the pure states read as generators: the half-turn is the difference of the two complementary idempotents, $i\vec n=\tilde\Pi_{\mathrm{id},++}(\vec n)-\tilde\Pi_{\mathrm{id},--}(\vec n)=2\tilde\Pi_{\mathrm{id},++}(\vec n)-e_t$, checked to $10^{-16}$, and on the material sector it is the $\pi$-rotation about $\vec n$.

What the construction does not give: one sector at a time — the two charts are two coordinate systems on one $\mathrm{U}(2)$, not a unification of the sectors; not the group inside the algebra, the global action being fractional and the group remaining $SU(2,2)$; and not a compact universe by necessity — the compactification is available, not forced, and the algebra is equally consistent with the non-compact reading. Left translation by an element of $\mathrm{U}(2)$ is a conformal map of it, a four-parameter subgroup, and the cross-ratios of four intervals are preserved, verified on the flows of the four one-parameter subgroups to $10^{-11}$.

### 8. The symmetry, and the mass

The group is the symmetry of the free gradient equation, first order in one field at zero mass; a conformal map carries a solution to a solution times a power of the conformal factor, and the mass term is the only obstruction. The mass cannot be a term of the same kind: the square of the gradient is not scalar — $\tilde\nabla_\Phi^{2}=\partial^{2}/\partial R_t^{2}-\Delta_\Phi+2\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial^{2}/\partial R_t\partial R_{\imath}$ — while the product with the conjugate is scalar, $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$. So the square of the gradient is not the d'Alembertian, and the claim that it is must not be made. The massive law is a pair of first-order lines, one per value, both acting from the left on their own field; composing them returns a second-order scalar operator on each half, the mass coupling the halves, so the massless law is first order in one field and the massive law first order in two — no rewriting puts the mass into a first-order equation for one field, and the mass is exactly what breaks conformal invariance.

## What the Article Does Not Claim

- It does not claim the algebra contains the conformal group: it is eight real dimensions, its unit-norm subgroup six, and the linearly or affinely realized part is eleven-dimensional.
- It does not claim the inversion is the algebra inverse: it is the conjugate followed by the inverse, differing by parity.
- It does not claim the two sectors are one sector, nor that a compact spacetime is forced.
- It does not claim the square of the gradient is the d'Alembertian, nor that the conformal group acts canonically on $\mathbb{B}_\Psi$.
- It does not settle whether the Vahlen conditions can be imposed with entries in the even subalgebra alone.

## Five-Sentence Summary

1. The conformal group has fifteen generators, and six of them — the Lorentz ones — are elements of the biquaternion algebra while the other nine are differential operators on the coordinates.
2. The algebra nevertheless carries the conformal object: the zero-divisor cone is the light cone, and Lorentz, dilation, translation and inversion all preserve it.
3. Inversion is algebraic, $I(\tilde Q)=(\tilde Q^{\natural})^{-1}=\tilde Q/\langle\tilde Q\rangle_{\natural}$, and a translation sandwiched between two inversions gives the special conformal transformation in closed form, verified to $10^{-13}$.
4. The strain is structural: dimension $8$ against $15$, linearity admitting only the eleven-dimensional similitude group linearly or affinely, with the four special conformal generators reached only through the nonlinear inversion.
5. What the algebra does carry on a different form is the compactification on $\mathrm{U}(2)$, whose boundary is a zero-divisor chord and whose sphere at infinity is the set of half-turns $i\vec n$ — the Bloch sphere read as generators — available rather than forced.

## One-Sentence Version

The biquaternion algebra expresses the conformal group through its norm's zero set, its inverse and its module, but contains only eleven of the fifteen parameters — and those eleven only up to the nonlinearity of the inversion.

## What This Simplification Omits

- The derivation of the brackets from vector fields, the Cayley-chart chord values and the source's naming collisions, the Castro–Pavšič Clifford-group interpretation with its dilational speculation, and the Summary of Notation and Further Reading.

Kept: the conformal definition with $\Omega>0$ and the null-direction reading; $O(2,4)$, $SO_{+}(2,4)$, $SU(2,2)$ and dimension $15$; the generator table with all four families and counts; the full bracket list; the $\mathcal K$ versus $K$ notation warning; the six-inside-nine-outside split; the Bateman–Cunningham and Lie history with the $\digamma_{\mathrm{cfm}}=1$ reduction; the null condition and zero-divisor identification; all four preservation statements with their reasons; the rational-map and object-versus-action qualifications; the dilation's two-sided form, norm, non-automorphism, trace $8\digamma_{\mathrm{cfm}}$ and non-inner generator; both inversion formulas with $I^{2}$, the reciprocal scale and the parity correction; the special conformal closed form with the polar form and component version and the $10^{-13}$ agreement; the translation-not-linear point; the first-order expansion with $\mathcal K$; the dimension and Lie-algebra counting; the natural-self-action linearity argument with the boost twist; the eleven-dimensional similitude count; the second-sector gap; the Vahlen $16$/$64$ and Clifford $32$ sizes; the $\mathrm{U}(2)$ definition, dimension and factorisation with $6\times10^{-16}$; the Cayley charts with both poles, the $7\times10^{-16}$ and $3\times10^{-15}$ checks; the two chord loci with $3\times10^{-15}$; the half-turn sphere with $10^{-15}$ and the idempotent difference with $10^{-16}$; the three "does not give" items with the cross-ratio $10^{-11}$; the massless/massive operator split; the non-scalar gradient square and the d'Alembertian warning; and all five disclaimers.
