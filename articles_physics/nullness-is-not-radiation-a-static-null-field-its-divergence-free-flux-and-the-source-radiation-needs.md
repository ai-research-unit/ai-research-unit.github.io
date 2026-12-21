# __Nullness Is Not Radiation: A Static Null Field, Its Divergence-Free Flux, and the Source Radiation Needs__

----> <a href="../articles_physics_simplified/nullness-is-not-radiation-a-static-null-field-its-divergence-free-flux-and-the-source-radiation-needs_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The corpus uses one phrase for two things. A field with $I_1=I_2=0$ and $\lvert\vec S\rvert=W$ is called a radiation field, and the invariants article states that a null field is radiative in every frame. The static field of *Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free* satisfies both conditions, does not depend on time, and radiates nothing.

The two statements are compatible once the words are separated. Nullness is a pointwise algebraic condition on the field at a point. Radiation is a property of a process: a bounded source, changing in time, losing energy to the field that escapes to infinity. The first is a relation between the energy density and the flux at each point; the second needs a source and a history. This article separates them, compares the two fields that make the difference sharp, and states what the static example's energy does.

**What the article claims, and what it does not.** It claims the distinction. It does not claim that the static example is a physical radiation source, and it does not claim that it has finite energy: the total flux of the example diverges at its string, and the divergence is a property of the idealised singular solution.

## The Pointwise Criterion

For a field with electric and magnetic parts $\vec E$ and $\vec H$ the two invariants are $I_1=\vec E\cdot\vec E-\vec H\cdot\vec H$ and $I_2=\vec E\cdot\vec H$, and the energy density and flux are

$$
W=\tfrac12\bigl(\vec E\cdot\vec E+\vec H\cdot\vec H\bigr),\qquad \vec S=\vec E\times\vec H .
$$

Two statements are equivalent and both are pointwise:

- $I_1=I_2=0$, that is $\lvert\vec E\rvert=\lvert\vec H\rvert$ and $\vec E\perp\vec H$;
- $\lvert\vec S\rvert=W$, since $\lvert\vec S\rvert^{2}=\lvert\vec E\rvert^{2}\lvert\vec H\rvert^{2}-(\vec E\cdot\vec H)^{2}$ equals $W^{2}$ exactly when the two conditions hold.

Both are invariant, and the invariance is the content of the phrase "in every frame" in the invariants article: the invariants are scalars, so a field that is null in one frame is null in all. That statement is about the pointwise condition and about nothing else. It does not say that the field is transporting energy to infinity, and it cannot: a pointwise algebraic relation has no room for a destination.

**Why the word "radiative" was natural.** A plane wave satisfies the criterion, and a plane wave is what one meets first. So does the far field of an oscillating source. The criterion is necessary for radiation in the ordinary cases, and the corpus took it as sufficient by a habit of examples. The static example shows that it is not sufficient.

## The Static Example

The field is $C=dG\wedge d\beta$ with $G=(x+iy)/(z+r)$ and $\beta=r'_t+r$. Its real part has

$$
\vec E_1=\digamma_{\mathrm{amp},R}\vec u_\theta-\digamma_{\mathrm{amp},I}\vec u_{\mathrm{azm}},\qquad \vec H_1=-\digamma_{\mathrm{amp},I}\vec u_\theta-\digamma_{\mathrm{amp},R}\vec u_{\mathrm{azm}},
$$

with $\digamma_{\mathrm{amp}}=e^{i\theta_{\mathrm{azm}}}/(2r\cos^{2}(\theta/2))$, and therefore

$$
W=\lvert\digamma_{\mathrm{amp}}\rvert^{2}=\frac{1}{4r^{2}\cos^{4}(\theta/2)},\qquad \vec S=-W\,\vec u_r,\qquad \lvert\vec S\rvert=W .
$$

The field satisfies the criterion exactly, at every point where it is defined, and it does not depend on $r'_t$. Nothing about it changes in time.

**The flux is steady and divergence-free.** Because $r^{2}W=1/(4\cos^{4}(\theta/2))$ is independent of $r$, $\nabla\cdot\vec S=0$ on the punctured domain. The flux through every sphere of radius $r$ with the string excised is the same, and it is infinite in the limit: the value is $\pi[\csc^{2}(\varepsilon/2)-1]$ for a cap of angular radius $\varepsilon$, diverging as $4\pi/\varepsilon^{2}$. The flow is therefore perfectly steady, and it is fed.

**The source of the flow is the singularity.** Apply the divergence theorem to the region between a small tube around the string and a large sphere. The flux through the outer sphere equals the flux through the tube, because the divergence vanishes in between. So the energy that crosses every sphere is supplied by the string, at a constant rate, forever. That is not radiation from a charge: it is the idealised solution feeding itself from its own singular locus. The statement is exact and it is the reason the example cannot be read as a source of radiation.

## What Radiation Needs

Radiation is a statement about a source and a history, and the corpus's radiation article exhibits the difference in the cleanest form.

The acceleration field of a moving charge falls as $1/R$, is transverse, is null pointwise, and is a zero divisor, exactly as the static example is. What it has that the example has not is a congruence fixed by the motion: the family of retarded null directions to a moving source. And what it has is a source that changes: the field is computed from the Liénard–Wiechert potentials, which carry the retarded position, velocity and acceleration.

**A charge at rest has no acceleration field.** Its field is the Coulomb field, which is not null: $I_1=\vec E^{2}\ne0$. So the static example is not the limit of the radiation field as the velocity goes to zero. It is a different solution of the same construction, applied to a point at rest, and the two agree in nothing but their pointwise algebra.

**The operational criterion.** Radiation is energy crossing a large sphere per unit time, with a source that is bounded. For the oscillating source the flux at large $R$ is independent of $R$ and positive, and the energy inside the sphere decreases. For the static example the flux is also independent of $R$, but it is supplied by the string at the same rate: the energy inside any region is constant, and the source is not bounded away from the region. The two are distinguished by the bookkeeping of the source, not by the pointwise algebra.

## The Two Fields Compared

| | The static example | The acceleration field |
|---|---|---|
| Pointwise algebra | Null, $\lvert\vec S\rvert=W$ | Null, $\lvert\vec S\rvert=W$ |
| Depends on time | No | Yes, through the retarded time |
| Congruence | Radial from a fixed point | Retarded null directions to a moving source |
| Falloff of $W$ | $1/r^{2}$ | $1/R^{2}$ |
| Source of the flux | The string singularity | The changing motion of the charge |
| Radiates | No | Yes |

The fourth row is the one that misleads: the two fields have the same power law, and the power law is what a reader looks at. The fifth row is the one that decides.

## Checks

1. **The pointwise criterion.** $\lvert\vec E_1\rvert=\lvert\vec H_1\rvert=\lvert\digamma_{\mathrm{amp}}\rvert$ and $\vec E_1\cdot\vec H_1=-\digamma_{\mathrm{amp},R}\digamma_{\mathrm{amp},I}+\digamma_{\mathrm{amp},I}\digamma_{\mathrm{amp},R}=0$, so $W=\lvert\digamma_{\mathrm{amp}}\rvert^{2}$ and $\lvert\vec S\rvert=\lvert\vec E_1\rvert\lvert\vec H_1\rvert=W$.
2. **The divergence.** $r^{2}W=1/(4\cos^{4}(\theta/2))$ is independent of $r$, so $\partial_r(r^{2}W)=0$ and $\nabla\cdot\vec S=0$.
3. **The flux balance.** On the region between the tube and the sphere the divergence vanishes, so the two boundary fluxes are equal; the outer flux is $\pi[\csc^{2}(\varepsilon/2)-1]$ and the tube flux is the same.
4. **The Coulomb field is not null.** For a point charge at rest $\vec H=0$ and $\vec E\ne0$, so $I_1=\vec E^{2}\ne0$ and $I_2=0$: not null, no congruence.
5. **The acceleration field is null.** Its invariants vanish in the radiation zone, where $\vec E$ and $\vec H$ are transverse, equal in magnitude and orthogonal; the corpus's radiation article carries the computation.
6. **The time independence of the example.** Every component of $C$ is built from $G$ and $\beta$; $G$ carries no $r'_t$, and $\beta$ enters only through $d\beta$, which is also time-independent. So $\partial_{r'_t}C=0$.

## Summary

Nullness is a pointwise algebraic condition: equal electric and magnetic magnitudes, orthogonality, and $\lvert\vec S\rvert=W$. It is invariant, and that is all the phrase "in every frame" asserts. Radiation is a property of a process: a bounded source changing in time, sending energy to infinity. The static null field of the worked example satisfies the pointwise condition and radiates nothing: its flux is steady, divergence-free on the punctured domain, and supplied entirely by its own string singularity. The acceleration field of a moving charge satisfies the same pointwise algebra and radiates, because its congruence is the retarded family fixed by a changing source. The example is the counterexample that separates the two notions, and its infinite total flux is a property of the idealised singular solution, not a claim about radiation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $I_1$, $I_2$ | The invariants $\vec E\cdot\vec E-\vec H\cdot\vec H$ and $\vec E\cdot\vec H$ |
| $W$, $\vec S$ | Energy density and Poynting vector; $\lvert\vec S\rvert=W$ is the pointwise null relation |
| $\digamma_{\mathrm{amp}}$ | The amplitude $e^{i\theta_{\mathrm{azm}}}/(2r\cos^{2}(\theta/2))$ of the static example |
| $\beta=r'_t+r$ | The advanced null coordinate |
| $\varepsilon$ | The angular cutoff at the string |
| $\vec u_r$ | The radial unit; the flux of the example is $-W\vec u_r$ |

## Further Reading

- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the static example, its real field, its invariants and its string.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html), for the reading of $I_1=I_2=0$ as the null condition and as a zero divisor.
- [Radiation from Accelerated Charges in Biquaternionic Form](radiation-from-accelerated-charges-in-biquaternionic-form.html), for the retarded field, its null and transverse structure, and the congruence fixed by the motion.
- [The Optical Scalars of the Radial Null Congruence](the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray.html), for the exact cutoff integral and the flux balance this article uses.
- [The Mariot–Robinson Theorem in Spin-Coefficient Form: The Four Maxwell Equations and the Two That Force Geodesy and Shear-Freeness](the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html), for the proof that this direction field is geodesic and shear-free.
- [The String Is the Chart](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html), for the status of the string that supplies the flow.
- [The Profile Freedom of a Null Field: One Function of One Characteristic, and the Three Conditions It Leaves Intact](the-profile-freedom-of-a-null-field-one-function-of-one-characteristic-and-the-three-conditions-it-leaves-intact.html), for the profile that removes the growth in $r$, which is the freedom N2 exercises.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the invariants and the criterion above are pointwise and frame-independent. Here the declared axis is the axis of the flux, which is null, and the projection read is the sign of the flow.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector. In the static example $\vec u_{\mathrm r}$ is the outward radial unit, the flux is along $-\vec u_{\mathrm r}$, the electric part is radial and the magnetic part lies in the transverse plane. The two fields the article compares are read in this frame: the static one has flux along the axis and no time dependence, the radiative one has flux along the axis and a retarded argument.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ are idempotent, Hermitian and of vanishing norm, and their imaginary multiples are the two future rays along the axis,
$$
\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(i e_t-\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,+}\rangle_{\natural}=0.
,\qquad 
\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i e_t+\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,-}\rangle_{\natural}=0.
$$
The inward flow of the example is the ray $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}$ up to the factor $2$; the outward one is the other projector. The identities are stated in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html); this section is their instance here.
