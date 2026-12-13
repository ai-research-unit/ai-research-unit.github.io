# __The Profile Freedom of a Null Field: One Function of One Characteristic, and the Three Conditions It Leaves Intact__

----> <a href="../articles_physics_simplified/the-profile-freedom-of-a-null-field-one-function-of-one-characteristic-and-the-three-conditions-it-leaves-intact_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Mariot–Robinson converse says that a geodesic shear-free null congruence is the principal direction of *some* null field, and that the field is fixed only up to a function. The null-field article repeats the clause and moves on: "fixed up to one function of one variable", which in the Bateman representation is the amplitude multiplying $d\alpha\wedge d\beta$. What that function is free to change, and what it is not, is never stated. It is the object of this article.

**The claim.** The general member of the Bateman family is $C=f(\alpha,\beta)\,d\alpha\wedge d\beta$ with $f$ an arbitrary function of the two characteristics. Multiplying by $f$ preserves closure, nullness and duality-purity, and it preserves the two legs, hence the principal null direction and the whole congruence. It changes the energy density by $\lvert f\rvert^{2}$ and nothing else that the theorem sees. A profile depending on $\beta$ alone cannot change the angular structure of a field; a factor depending on the other characteristic can, and the second chart of *The String Is the Chart* is exactly such a factor.

## The General Member

Bateman's construction is $C=d\alpha\wedge d\beta$ with $d\alpha$ and $d\beta$ null and orthogonal. The condition is linear in the amplitude, so the general member of the family is

$$
C=f(\alpha,\beta)\,d\alpha\wedge d\beta,
$$

and the closure of this form is one line:

$$
dC=df\wedge d\alpha\wedge d\beta,
$$

while $df=f_{,\alpha}\,d\alpha+f_{,\beta}\,d\beta$ makes the wedge product vanish for every $f$. So no condition on $f$ arises from the field equations. The family is as large as a function of two variables, and the corpus's "one function of one variable" is the subfamily with $f=f(\beta)$ once the two characteristics are fixed.

**Why the subfamily is the natural one.** In the eikonal chart the two-form is $dG\wedge d\beta$, and a profile $f(\beta)$ multiplies it. The function of $\beta$ is the amplitude of the wave on its own wave fronts, and it is what an initial-value prescription fixes. The dependence on the other characteristic changes the field across the wave fronts, and it does so without changing the fronts.

## Three Conditions That Survive

Three structural properties of the field are untouched by the amplitude, and each has a one-line reason.

- **Closure.** $\partial_{[\imath}C_{\jmath\varkappa]}=0$ is $dC=0$, which holds for any $f$ as above.
- **Nullness.** A two-form is null when its two legs are null and orthogonal. The legs of $f\,d\alpha\wedge d\beta$ are $d\alpha$ and $d\beta$, the same two covectors, so nullness is a property of the characteristics and not of $f$.
- **Duality-purity.** $\star C=\pm iC$ holds for $d\alpha\wedge d\beta$ and survives multiplication by any complex scalar, since the star is real-linear and commutes with the scalar.

A fourth property follows from the three together with the Mariot–Robinson theorem: the principal null direction is unchanged, so the congruence is geodesic and shear-free for every $f$. The theorem's conclusions are therefore properties of the pair $(\alpha,\beta)$ and of nothing else in the field.

## The Direction Does Not Change

The legs of $f\,d\alpha\wedge d\beta$ are $d\alpha$ and $d\beta$ because $C\wedge d\alpha=f\,d\alpha\wedge d\alpha\wedge d\beta=0$ and the same for $d\beta$. The annihilator two-plane is spanned by the two metric-dual vectors, and it is the same plane for every $f\ne0$. So the principal null direction — the unique real null direction in that plane — is the same direction, and the direction field is the same map into the sphere.

What changes is the transverse data: the electric and magnetic vectors are scaled by $f$, and with them the energy density, the flux and the field's own scale. A profile is therefore not a gauge choice. It changes the field, and it changes what the field carries, while leaving the geometry of the congruence exactly as it was. The corpus's phrase "fixed up to a function" is a statement about this: the congruence determines the geometry and not the amplitude.

## What the Profile Can and Cannot Do

The energy density of the example is $\lvert f(\beta)\rvert^{2}/(4r^{2}\cos^{4}(\theta/2))$, so a profile multiplies it by a function of $\beta=r'_t+r$.

**It can change the radial falloff.** With $f=1$ the density falls as $1/r^{2}$; with $f(\beta)=\beta$ it is finite at large $r$ along a fixed asymptotic direction; with $f(\beta)=1/\beta^{2}$ it falls as $1/r^{6}$. The null four-momentum article uses exactly this freedom, and its profile removes the growth in $r'_t$ without touching the transverse structure.

**It cannot remove the angular factor.** The density carries $\cos^{-4}(\theta/2)$, which depends on the angle and not on $\beta$, and a function of $\beta$ cannot cancel it. So no profile makes the example regular at the string. This is why the string's divergence is not a gauge artefact of the amplitude, and why the question of *The String Is the Chart* has to be answered by a change of chart and not by a choice of profile.

**It can vanish.** A profile with a zero at some $\beta_0$ makes the field vanish on the wave front $\beta=\beta_0$, and the divergence of the density there is a zero, not a pole. A zero of the amplitude is the only way a profile removes a divergence, and it removes it by removing the field.

## The Wider Freedom

The remaining dependence, on the other characteristic, is not idle. The factor that relates the two charts of the stereographic coordinate is $-1/G^{2}$, a function of $G$ and hence of the characteristic, and it is what turns the first chart's representative, divergent at the string, into the second chart's, which vanishes there. That factor is not of the form $f(\beta)$: it depends on the angular coordinate through $G$, and it is precisely the kind of factor that the subfamily $f(\beta)$ excludes.

So the freedom is stratified:

| Factor | Depends on | Changes the congruence | Can move an angular divergence |
| --- | --- | --- | --- |
| $f(\beta)$ | the advanced characteristic | No | No |
| $f(\alpha,\beta)$ | both characteristics | No | Yes, by a zero of $f$ |
| a change of the $\alpha$-chart | neither, a coordinate change | No | Yes, by a vanishing factor |

The second row is a genuine two-variable freedom of the field with a fixed congruence; the third is a change of description, and the example of the chart article sits in it.

## Checks

1. **Closure.** $d(f\,d\alpha\wedge d\beta)=df\wedge d\alpha\wedge d\beta=0$, because $df$ is a combination of $d\alpha$ and $d\beta$ and the wedge of a one-form with itself vanishes.
2. **The legs.** $C\wedge d\alpha=f\,d\alpha\wedge d\alpha\wedge d\beta=0$ and $C\wedge d\beta=0$: the legs do not depend on $f$.
3. **Nullness.** The legs are unchanged, so $d\alpha\cdot d\alpha=d\beta\cdot d\beta=d\alpha\cdot d\beta=0$ still holds and $C$ is still null.
4. **Duality.** $\star(f\,d\alpha\wedge d\beta)=f\,\star(d\alpha\wedge d\beta)=\pm if\,d\alpha\wedge d\beta$, since $\star$ is real-linear.
5. **The energy.** $W_f=\lvert f\rvert^{2}\lvert\digamma_{\mathrm{amp}}\rvert^{2}$ with $\digamma_{\mathrm{amp}}=e^{i\theta_{\mathrm{azm}}}/(2r\cos^{2}(\theta/2))$, so the ratio of any two profiles is $\lvert f_1/f_2\rvert^{2}$, independent of the point.
6. **The falloffs.** $f=1$: $W\sim1/r^{2}$. $f=\beta$: with $\beta=r'_t+r$ and $r\to\infty$ along fixed $\theta$, $\lvert\beta\rvert^{2}\sim r^{2}$ and $W\sim r^{2}/(4r^{2}\cos^{4}(\theta/2))=1/(4\cos^{4}(\theta/2))$, finite. $f=1/\beta^{2}$: $W\sim1/r^{6}$.
7. **The zero.** $f(\beta)=\beta-\beta_0$ makes $C$ vanish on the sphere $\beta=\beta_0$; the density vanishes quadratically there and the flux through that sphere is zero.
8. **The chart factor.** $\lvert G\rvert=\tan(\theta/2)$, so $\lvert G\rvert^{-2}=\cot^{2}(\theta/2)$ is a function of the angle, not of $\beta$; multiplying by it changes the angular profile and hence can move the divergence.

## Summary

The Bateman field with given characteristics is $f(\alpha,\beta)\,d\alpha\wedge d\beta$, and the amplitude is free: closure, nullness and duality-purity survive every $f$, and so does the principal null direction, because the legs do not move. The congruence and the theorem are therefore properties of the pair of characteristics, and the amplitude is the field's scale. A profile $f(\beta)$ changes the radial falloff and cannot touch the angular factor; an $f$ that depends on the other characteristic, or a change of that chart, can move an angular divergence, and does so only by a zero. The corpus's "one function of one variable" names the first case; the second is the subject of the chart article, and the two are distinguished by what they are allowed to move.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\alpha$, $\beta$ | The two eikonal characteristics, $d\alpha$ and $d\beta$ null and orthogonal |
| $f(\alpha,\beta)$ | The amplitude of the general member $f\,d\alpha\wedge d\beta$ |
| $f(\beta)$ | The profile of the corpus: dependence on the advanced characteristic alone |
| $\digamma_{\mathrm{amp}}$ | $e^{i\theta_{\mathrm{azm}}}/(2r\cos^{2}(\theta/2))$, the amplitude of the example at $f=1$ |
| $W_f$ | $\lvert f\rvert^{2}\lvert\digamma_{\mathrm{amp}}\rvert^{2}$, the energy density of the profiled field |

## Further Reading

- [Null Maxwell Fields Are the Real Part of a Two-Eikonal Product: Bateman's Converse Derived Without Spin Coefficients](null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients.html), for the general profile $f(\alpha,\beta)$ and the $\mathrm{GL}(2,\mathbb{C})$ freedom of the pair, of which the two freedoms recorded here are the diagonal slice.
- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the construction, the example and its amplitude.
- [The Mariot–Robinson Theorem in Spin-Coefficient Form](the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html), for the converse and the phrase "fixed up to one function of one variable".
- [The Optical Scalars of the Radial Null Congruence: Zero Shear, Zero Twist, and the Expansion That Follows the Ray](the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray.html), for the expansion, shear and twist of the congruence and the sign the ray carries.
- [The String Is the Chart](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html), for the factor $-1/G^{2}$ and the two representatives.
- [The Particular Null Direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), for the direction field that no profile changes.
- [The Null Four-Momentum](the-null-four-momentum.html), for the profile that removes the growth in $r'_t$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Here the declared axis is the direction of the profile's characteristic, which is null, and the projection read is the wave front.

The declared axis $\vec u_{\mathrm r}$ fixes the two projectors; the profile of the field is a function of the advanced characteristic and not of the axis, so the conditional reading touches the amplitude only through the normalisation of the two rays, which [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html) states.
