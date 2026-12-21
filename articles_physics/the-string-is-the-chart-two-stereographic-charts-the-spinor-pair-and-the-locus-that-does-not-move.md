# __The String Is the Chart: Two Stereographic Charts, the Spinor Pair and the Locus That Does Not Move__

----> <a href="../articles_physics_simplified/the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free* ends with an open question: "Whether the string is an artefact of the chart or a property of the solution is a question this article leaves open." The question has an answer, and the answer is not a single word. The string is where the chart degenerates, and the direction field is perfectly regular there; but the representative written in that chart is not, and a representative written in the other chart is. The locus that does not move is neither half-axis: it is the point $r=0$ and the direction field itself.

**The claim.** The two affine charts of the stereographic coordinate produce two representatives of one construction, each singular on its own string and each regular on the other's. The direction field extends smoothly across both strings. What survives every chart is the singularity at $r=0$, the direction field $\vec n=\vec u_r$, and the antipodal relation between the charts. The string is therefore a locus of the *representative*, not of the *direction*; and the contrast with the branch locus of the complex-displaced solution, which is a locus of the solution, is what makes the difference visible.

## The Two Charts

The stereographic coordinate of the sphere is

$$
G=\frac{x+iy}{z+r}=\tan\frac{\theta}{2}\,e^{i\theta_{\mathrm{azm}}},\qquad \lvert G\rvert=\tan\frac{\theta}{2},
$$

the coordinate of the chart in which the north pole is the origin and the south pole is the point at infinity. The second affine chart is

$$
G'=\frac{1}{G}=\frac{z+r}{x+iy}=\cot\frac{\theta}{2}\,e^{-i\theta_{\mathrm{azm}}},\qquad \lvert G'\rvert=\cot\frac{\theta}{2},
$$

the chart in which the south pole is the origin. Both are coordinates on the same $\mathbb{CP}^1$; they differ by the transition function $G\mapsto1/G$, which is the standard one.

**The two strings.** $G$ is undefined where its denominator vanishes, that is on the negative $z$-axis, $\theta=\pi$, $r>0$: there $x=y=0$ and $z+r=0$. $G'=1/G$ is infinite where $G$ vanishes, that is on the positive $z$-axis, $\theta=0$, $r>0$. Written as a ratio of two functions, $G'=(z+r)/(x+iy)$ has a denominator that vanishes on the whole axis and a numerator that vanishes with it only on the negative half, so the ratio is finite on the negative half and infinite on the positive one. Each chart has exactly one string, and the two strings are the two halves of the axis, exchanged by the transition function.

## The Field in the Two Charts

The field is $C=dG\wedge d\beta$ with $\beta=r'_t+r$. In the second chart, $dG'=-dG/G^{2}$, so

$$
C'=dG'\wedge d\beta=-\frac{1}{G^{2}}\,C .
$$

The rescaled form is again closed, and the reason is one line: $dC'=d(-G^{-2})\wedge dG\wedge d\beta=2G^{-3}dG\wedge dG\wedge d\beta=0$. It is again null and duality-pure, because it is $dG'\wedge d\beta$ and the two factors are null and orthogonal. So the two charts produce two members of the same family, differing by the factor $-1/G^{2}$.

**The factor is not a profile.** A profile multiplies $C$ by a function of $\beta$ alone and leaves the field a solution; the factor here is a function of the angular coordinates and not of $\beta$, and it also leaves the field a solution, for the different reason that $dG\wedge dG=0$. The general member of the family is $f(G,\beta)\,dG\wedge d\beta$ with $f$ arbitrary, since $df\wedge dG\wedge d\beta=0$ always. The two charts are two members of that family, and neither is preferred by the construction.

**The divergences exchange.** The energy density scales by the modulus squared of the factor, $W'=W/\lvert G\rvert^{4}$. Near the negative axis $\lvert G\rvert\to\infty$, so $W'\to0$: the second chart's representative is regular where the first diverges. Near the positive axis $\lvert G\rvert\to0$, so $W'\to\infty$: the divergence has moved to the other string. Each representative has exactly one string, and it is the string of its own chart.

## The Direction Field Extends Across Both Strings

The direction field is the Bloch vector of the spinor $\zeta=(1,G)$,

$$
\vec n=\frac{1}{1+\lvert G\rvert^{2}}\bigl(G+\bar G,\;-i(G-\bar G),\;1-\lvert G\rvert^{2}\bigr)=\vec u_r,
$$

identically, for every point away from the axis. On the negative axis the limit $G\to\infty$ gives $\vec n\to-\vec u_z$, which is the value the field already has there: the direction is continuous across the string. On the positive axis $G=0$ and $\vec n=+\vec u_z$. So the map $x\mapsto\vec n(x)$ is a smooth map into the sphere on the whole of $\mathbb{R}^{3}\setminus\{0\}$, and the two axes are not special for it.

**Why the coordinate fails and the direction does not.** In homogeneous coordinates the spinor is $\zeta\propto(z+r,\;x+iy)$. On the negative axis both entries vanish, so the representative vanishes and its direction is undefined *as a ratio*, though the limit of the ratio is well defined and equals the point at infinity of the chart. That is the precise content of "the string is the chart": the affine coordinate is the ratio of two functions that vanish together there, and the ratio has a limit; what has no limit is the *normalisation* of the representative, which is what the amplitude of $C$ is built from.

## What Is Invariant

Three statements survive every chart.

- **The singularity at $r=0$.** The map $\vec n$ has no limit as $r\to0$: the direction depends on the approach. This is a locus of the direction field, and no chart removes it.
- **The direction field.** $\vec n=\vec u_r$ everywhere else, and it is the same field in both charts. The two charts parametrise the same map; they differ in where their coordinate degenerates.
- **The antipodal relation.** The map $G\mapsto-1/\bar G$ sends $\vec n$ to $-\vec n$. The second chart is not that map: it sends $\vec n$ to $(x,-y,-z)/r$, a half-turn about the $x$-axis. A formula moved between the charts without the substitution reverses the wrong components.

**The honest statement about the energy.** The energy density diverges on a half-axis for each representative, and the two half-axes are different. No profile removes either divergence, because a profile is a function of $\beta$ and the divergent factor is angular. So the divergence is real for each representative. What is not real is the *choice* of which half-axis carries it: that choice is the choice of chart.

## The Contrast with the Branch Locus

The complex-displaced solution of *The Complex-Displaced Singularity and the Circle Electron* supplies the opposite case, and the contrast is the criterion.

There the kernel is built from $r_b^{2}=r_x^{2}+r_y^{2}+(r_z+i\rho_{\mathrm{dsp}})^{2}$, and the singular set is the zero set of that radicand: $r_z=0$ together with $r_x^{2}+r_y^{2}=\rho_{\mathrm{dsp}}^{2}$, a ring. The defining equation is a polynomial in the coordinates with no chart in it, so the ring is chart-covariant by construction. The disk the ring bounds is a branch locus of the square root: across it the root changes sign, the potential changes sign, and the field strength changes sign with it. That is a multi-valuedness of the function, visible in the field, and it is not removed by any change of chart.

The criterion is therefore:

| Question | The string | The ring |
|---|---|---|
| Is the locus defined by an equation in the coordinates, without a chart? | No: it is the zero of the chart's denominator | Yes: it is the zero of the radicand |
| Does the direction field extend across it? | Yes | No: the two sheets meet on the ring |
| Does a change of chart move it? | Yes, to the antipode | No |
| Is it visible in the field strength? | Only through the normalisation | Yes, through the sign |

**What this article does not say.** It does not say the field is regular on the string. It says the opposite: each representative diverges on its own string, and the direction is what is regular. It also does not say that the string is unphysical. It says that the string is a locus of the representative, and that the physical content of the construction — the direction field and the single singular point — is what a statement about the solution should name.

## Checks

1. **The moduli.** $\lvert G\rvert=\sqrt{x^{2}+y^{2}}/(z+r)=r\sin\theta/(r(1+\cos\theta))=\tan(\theta/2)$; the same computation with $z+r$ in the numerator gives $\cot(\theta/2)$.
2. **The transition.** $d(1/G)=-dG/G^{2}$, by the chain rule.
3. **The closure.** $dC'=2G^{-3}dG\wedge dG\wedge d\beta=0$, since the wedge of a one-form with itself vanishes.
4. **The energy ratio.** $\lvert C'\rvert^{2}=\lvert C\rvert^{2}/\lvert G\rvert^{4}$: at $\theta=\pi/2$ both charts agree, $\lvert G\rvert=\lvert G'\rvert=1$; at $\theta=0.1$ the ratio is $\tan^{4}(0.05)=6.3\times10^{-6}$, so the second chart's density is that much smaller there.
5. **The limit on the string.** $G\to\infty$ as $\theta\to\pi$, and $\vec n\to(0,0,-1)$ from the formula; $G=0$ at $\theta=0$ gives $\vec n=(0,0,1)$.
6. **The spinor's zero.** $\zeta\propto(z+r,\,x+iy)$ vanishes exactly at $x=y=0$, $z=-r$, that is on the negative half-axis.
7. **The half-turn.** $G'=(x-iy)/(r-z)$ returns $(x,-y,-z)/r$, as computed in the direction article; it is not $-\vec u_r$.
8. **The ring.** $r_x^{2}+r_y^{2}+(r_z+i\rho_{\mathrm{dsp}})^{2}=0$ with $r_z=0$ gives $r_x^{2}+r_y^{2}=\rho_{\mathrm{dsp}}^{2}$ and no other real solution.

## Summary

The stereographic construction has two affine charts, and each is singular on one half-axis. In the other chart the representative is regular there, indeed vanishing, and singular on the opposite half-axis. The direction field is $\vec u_r$ everywhere away from the origin and extends smoothly across both strings, so the string is a locus of the chart and of the representative's normalisation, not of the direction. The invariant content is the singular point $r=0$, the direction field, and the antipodal relation $G\mapsto-1/\bar G$; the second chart is a half-turn, not the antipode. The ring of the complex-displaced solution is the opposite case, a locus defined without a chart and visible in the field strength, and the comparison gives the test the corpus should apply to any singularity it meets: ask what equation defines it, and whether a change of chart moves it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G$ | The stereographic coordinate $(x+iy)/(z+r)=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$ |
| $G'=1/G$ | The second affine chart, $(z+r)/(x+iy)=\cot(\theta/2)e^{-i\theta_{\mathrm{azm}}}$ |
| $\zeta\propto(z+r,\,x+iy)$ | The homogeneous spinor, vanishing on the negative half-axis |
| $\vec n$ | The direction field, $\vec u_r$ away from the origin |
| $r_b^{2}$ | The complex displaced distance whose zero set is the ring |
| $\rho_{\mathrm{dsp}}$ | The radius of the circle electron, the magnitude of the displacement |

## Further Reading

- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the field $C=dG\wedge d\beta$, its string, and the open question this article closes.
- [The Complex-Displaced Singularity and the Circle Electron](the-complex-displaced-singularity-and-the-circle-electron.html), for the ring, the branch disk and the two sheets that the contrast table of this article uses.
- [The Profile Freedom of a Null Field: One Function of One Characteristic, and the Three Conditions It Leaves Intact](the-profile-freedom-of-a-null-field-one-function-of-one-characteristic-and-the-three-conditions-it-leaves-intact.html), for the profile that removes the growth in $r$, which is the freedom N2 exercises.
- [The Particular Null Direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), for the direction field as the declared axis and for the two charts of the spinor.
- [The Optical Scalars of the Radial Null Congruence](the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray.html), for the energy density and the cutoff that locates the divergence on the string.
- [The Mariot–Robinson Theorem in Spin-Coefficient Form: The Four Maxwell Equations and the Two That Force Geodesy and Shear-Freeness](the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html), for the proof that this direction field is geodesic and shear-free.
- [Nullness Is Not Radiation](nullness-is-not-radiation-a-static-null-field-its-divergence-free-flux-and-the-source-radiation-needs.html), for what the divergence of the representative does and does not imply for the field.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the two charts and the direction field are stated above in coordinates that name no preferred axis. Here the declared axis is the chart's pole, the axis its coordinate measures from, and the projection read is the direction field. The symbol $\vec u_{\mathrm r}$ already names the radial unit of the field in this article, so the declared axis is written $\vec u_z$. It is a spatial direction, and the two rays along it are not the string: the string is the antipodal point, the one the coordinate sends to infinity.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_z,i\vec u_x,i\vec u_y$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector. In the chart $G=(x+iy)/(z+r)$ the declared axis is $\vec u_z$, the completion is $\vec u_x,\vec u_y$, and the azimuth of the chart is the phase of $x+iy$. The direction field of the example is radial and is not the axis: $\vec n=\vec u_r$ at every point away from the origin, while the axis of the chart is the fixed $\vec u_z$ from which the angle $\theta$ is measured.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_z)$ are idempotent, Hermitian and of vanishing norm, and their imaginary multiples are the two future rays along the chart's axis,
$$
\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(i e_t-\vec u_z\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,+}\rangle_{\natural}=0.
,\qquad 
\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i e_t+\vec u_z\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,-}\rangle_{\natural}=0.
$$
Neither ray is the string. The string is the point $-\vec u_z$, the value the direction field takes on the negative axis and the point at which $G\to\infty$; a change of chart moves the string to the other pole and leaves the field and the locus $r=0$ fixed. The identities are stated in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html); this section is their instance here.
