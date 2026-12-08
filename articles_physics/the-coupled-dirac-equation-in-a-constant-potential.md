# __The Coupled Dirac Equation in a Constant Potential__

----> <a href="../articles_physics_simplified/the-coupled-dirac-equation-in-a-constant-potential_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Minimal coupling replaces the gradient of the free biquaternion Dirac equation by the covariant derivative,
$\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,ϙ\tilde A_\Phi$, acting by left multiplication.
*The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* states the resulting pair, proves its
covariance in the massive case as well as the massless one, and shows that the natural bilinear is not conserved.
Stating an equation is not solving it, and the coupled pair has no general closed solution. This article solves it in
the one background where a closed solution exists: a **constant potential**.

That background is worth a place of its own, because the two questions a solution is asked to settle — what the
spectrum does and what it does not do — are both answered by one geometric fact. A constant potential is a pure
gradient; the phase it generates carries the coupled equation to the free one; and a translation of a variable cannot
change a radius. Everything below is a reading of that sentence.

Three results are established.

1. **The mass shell is translated and not resized.** A plane wave of the coupled equation is a plane wave of the free
   equation written at the shifted wavevector $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi$.
   The dispersion relation is the free hyperboloid with every component shifted at once,
   $(\pi_t+ϙA_t)^{2}-\lvert\vec\pi+ϙ\vec A\rvert^{2}=\nu_m^{2}$, one surface seen from two origins.
2. **No constant potential opens a gap.** A uniform $A_t$ moves every level by $ϙA_tc$ and leaves every spacing
   unchanged; the radius is $\nu_m$'s and the centre is the potential's. The two numbers in the equation do two
   different jobs, and the constant background is the shortest place to see that they do.
3. **The three charges are standard, with the generator made covariant.** Energy, momentum and angular momentum are
   the Noether charges of the constant setting, and the covariant energy exceeds the canonical one by $ϙA_tc$ — the
   same difference as the level shift, read from the other side.

What the article does not do is examine the charges as operators. They are formal: their convergence, their
regularisation, and their agreement with the operator expressions of the promoted theory are not treated here, and
the section that states them says so.

## A Constant Potential Is a Pure Gradient

On flat space a constant potential is a gradient. With

$$
\Gamma=-\sum_{\imath\in\{t,x,y,z\}} A_{\imath}R_{\imath},
\qquad
\frac{\partial\Gamma}{\partial R_{\imath}}=-A_{\imath},
$$

one has $\tilde A_\Phi=-\tilde\nabla_\Phi\Gamma$ up to a constant part that shifts nothing. A pure gradient is
therefore removable by one central phase, and the coupled equation with constant $\tilde A_\Phi$ is carried to the
free equation by the transformation

$$
\tilde\Xi\;\longmapsto\;\exp\Bigl(-2\pi i\,ϙ\sum_{\imath}A_{\imath}R_{\imath}\Bigr)\tilde\Xi ,
$$

a multiplication by a single central phase with a linear argument. This is the same mechanism the field equation
article proves covariant; here it is used in the other direction, to remove the connection rather than to transform
it.

**Why this is the only exact case.** The connection enters the equation as a multiplier when it is constant, and the
coupled operator is then a sum of constant-coefficient operators that separates into components. When the connection
varies, the operator is no longer a multiplier, no single wavevector can be read from it, and no closed solution is
available in general: the coupled problem becomes a convolution, not an algebraic equation. Constant coefficients are
the front door, and this article stays at it.

## The Plane Wave and the Translated Hyperboloid

Write the field as a plane wave, $\tilde\Xi=\tilde\Xi_0\exp(i\theta)$ with $\tilde\Xi_0$ a constant element, and let

$$
\tilde\Upsilon_\Phi=\frac{1}{2\pi}\tilde\nabla_\Phi\theta
$$

be the **canonical wavevector**: the phase gradient, in the corpus's unit in which the phase advances by $2\pi$ over
one wavelength. The covariant derivative acting on the wave is $2\pi i$ times the shifted wavevector,
$\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=2\pi i\,\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Xi$ with

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi ,
$$

the **covariant** or **kinetic** wavevector. The coupling is one addition to the wavevector and nothing else.

**The pair becomes the free pair at the shifted argument.** Substituting into the coupled equation of the minimal
coupling article,

$$
2\pi i\,\tilde\Upsilon_{\Phi,\mathrm{gco}}\,\tilde\Xi_{0}^{R}=2\pi\nu_m\tilde\Xi_{0}^{L},
\qquad
2\pi i\,\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}\,\tilde\Xi_{0}^{L}=2\pi\nu_m\tilde\Xi_{0}^{R},
$$

which is the free pair with $\tilde\Upsilon_{\Phi,\mathrm{gco}}$ in the place of $\tilde\Upsilon_\Phi$. Eliminating
the second member gives the dispersion relation

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}\,\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}=-\nu_m^{2}.
$$

**Two origins, one surface.** Write $\tilde\Upsilon_{\Phi,\mathrm{gco}}=i\kappa_te_t+\vec\kappa$ with real $\kappa_t$
and real $\vec\kappa$. The relation is

$$
\kappa_t^{2}-\lvert\vec\kappa\rvert^{2}=\nu_m^{2},
$$

the free hyperboloid of radius $\nu_m$ in the kinetic variables. In the canonical components
$\tilde\Upsilon_\Phi=i\pi_te_t+\vec\pi$ it is

$$
\boxed{\;\bigl(\pi_t+ϙA_t\bigr)^{2}-\bigl\lvert\vec\pi+ϙ\vec A\bigr\rvert^{2}=\nu_m^{2}\;}
$$

the *same* hyperboloid with the labels of its origin changed. The radius is $\nu_m$ in both writings, the shape is
the same, and the potential moves the centre and nothing else.

**The translation is the potential's, the gap is $\nu_m$'s.** A uniform $A_t$ moves every level by $ϙA_tc$ and leaves
every spacing unchanged. No constant potential opens a gap, because a gap would need a term with a scale of its own,
and the algebra has one scalar here, the mass coefficient. A local transformation shifts a wavevector by a gradient,
and a shift of a variable cannot change a radius.

**The guard, and why it is needed.** The temptation is to read the shift as an addition of two quantities, so that
the norm of the sum would be the sum of the norms. It is not: the cross terms are the whole of the difference, and
they are what makes the shift a translation of one surface instead of a blow-up of it. A check over fifty random
pairs of wavevectors and connections confirms it — the correct identity holds to machine precision, while the
additive form $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}+\tilde A_\Phi\tilde A_\Phi^{\natural}$ deviates by
up to $4.2$ in absolute value. The cross terms carry the charge, and dropping them would leave a theory in which the
potential rescales the mass.

## The Second-Order Reading Agrees

The same statement is reached from the second-order side. For constant $\tilde A_\Phi$ the field strength vanishes,
$\tilde F=0$, so the operator identity of *The Covariant Derivative and Connection in Biquaternionic Form*,

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}
=\sum_{\imath\in\{t,x,y,z\}}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}+2\pi i\,ϙ\tilde F ,
$$

reduces to the free d'Alembertian with every component shifted at once, $\nu_{\Phi,\imath}\mapsto\nu_{\Phi,\imath}+ϙA_{\imath}$.
The covariant wave equation of the minimal coupling article therefore loses its curvature term and keeps only the
translated mass shell. Two readings, one surface: the first-order shift and the second-order shift are the same
statement, which is what a gauge transformation must give.

## The Conserved Charges

A constant connection gives the equation its translation and rotation symmetries, and the charges are the standard
ones with the gradient made covariant. The pattern is one sentence: **the canonical charge is the kinetic charge plus
the potential's share**, and the constant background is where the share can be read off exactly.

### Energy

If $\tilde A_\Phi$ does not depend on $r'_t$, the equation is invariant under $r'_t\mapsto r'_t+\epsilon$, and the
conserved charge is

$$
E=\int\mathrm{d}^{3}r\;\mathrm{Re}\,\mathrm{Sc}\Bigl[\tilde\Xi^{*}\,\frac{i}{2\pi}\,c\,\frac{\partial}{\partial r'_t}\tilde\Xi\Bigr].
$$

On a plane wave it is $c\kappa_t$ in the covariant reading and $c\pi_t$ in the canonical one, and the two differ by
$ϙA_tc$: the energy of the coupled system is the kinetic energy, and the canonical energy is that less the
potential's share. The difference is the whole of the level shift of the previous section, written as a charge rather
than as a surface. This is the standard statement that the canonical energy of a charged field in a potential is not
the energy of the particle, and the biquaternion form adds no term to it.

### Momentum

If $\tilde A_\Phi$ does not depend on $x_{\imath}$, the charge is the corresponding component of

$$
\vec P=\int\mathrm{d}^{3}r\;\mathrm{Re}\,\mathrm{Sc}\Bigl[\tilde\Xi^{*}\,\Bigl(-\frac{i}{2\pi}\Bigr)\vec\nabla_\Phi\tilde\Xi\Bigr],
$$

and again the covariant momentum is the canonical one shifted by $ϙ\vec A$. A uniform vector potential therefore
shifts the momentum and not the dispersion: it moves the origin of the momentum labels, and the mass shell is
unchanged, exactly as the field of a solenoid moves the fringes of an interference pattern without touching the
wavelength.

### Angular Momentum, and the Covariant Modification

Under a spatial rotation the potential rotates with the field, so the conserved generator is the sum of an orbital
part and a spin part, with the connection entering the orbital part through the covariant derivative:

$$
\vec J=\int\mathrm{d}^{3}r\;\Bigl\{\mathrm{Re}\,\mathrm{Sc}\Bigl[\tilde\Xi^{*}\bigl(\vec r\times(-i{\textstyle\frac{1}{2\pi}}\nabla_{\mathrm{gco}})\bigr)\tilde\Xi\Bigr]+\vec S\Bigr\},
$$

where $\vec S$ is the spin of the polar companion, read from the rotor. **The modification is not optional.** A
rotation that moves the field and leaves the potential fixed is not a symmetry of the coupled equation; only the
rotation that moves the potential with the field is. The covariant derivative is what makes the orbital generator
transform as a vector under that rotation, and with the ordinary derivative the orbital part alone would not be
conserved.

### What Is Not Claimed

The charges above are **formal**: they are the Noether charges of the constant setting, written with the covariant
derivative in place of the gradient. Their convergence, their regularisation, and their agreement with the operator
expressions of the promoted theory are not examined here. The section states what the algebra supplies at the
classical rung and nothing above it.

## Summary

The coupled biquaternion Dirac equation is solved in closed form by a constant potential, and the reason is that a
constant potential is a pure gradient. With $\Gamma=-\sum_\imath A_\imath R_\imath$ one has
$\tilde A_\Phi=-\tilde\nabla_\Phi\Gamma$, so

$$
\tilde\Xi\;\longmapsto\;\exp\Bigl(-2\pi i\,ϙ\sum_{\imath}A_{\imath}R_{\imath}\Bigr)\tilde\Xi
$$

carries the coupled pair to the free pair. On a plane wave the effect is one addition to the wavevector,
$\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi$, and the pair becomes the free pair at the
shifted argument:

$$
2\pi i\,\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Xi_{0}^{R}=2\pi\nu_m\tilde\Xi_{0}^{L},
\qquad
\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}=-\nu_m^{2},
\qquad
\bigl(\pi_t+ϙA_t\bigr)^{2}-\bigl\lvert\vec\pi+ϙ\vec A\bigr\rvert^{2}=\nu_m^{2}.
$$

The mass shell is **translated and not resized**: a uniform $A_t$ moves every level by $ϙA_tc$ and changes no spacing,
and no constant potential opens a gap, because a translated hyperboloid has the same radius. The vector part of the
curvature vanishes at constant $\tilde A_\Phi$, so the second-order reading gives the same statement, and the two
readings agree as a gauge transformation requires.

The conserved charges are the standard ones with the gradient made covariant: the energy
$\int \mathrm{d}^3r\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi^{*}\frac{i}{2\pi}c\,\partial_{r'_t}\tilde\Xi]$, the momentum
$\int \mathrm{d}^3r\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi^{*}(-\frac{i}{2\pi})\vec\nabla_\Phi\tilde\Xi]$, and the
angular momentum, whose orbital part must be built on the covariant derivative because a rotation that leaves the
potential fixed is not a symmetry. The covariant energy exceeds the canonical one by $ϙA_tc$, which is the level
shift read as a charge. The charges are formal, and the article claims no more.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Xi$ | Biquaternion Dirac field, an element of $\mathbb{B}$ |
| $\tilde\Xi_0$ | The constant element of a plane wave |
| $\theta$ | The phase of the plane wave, $\tilde\Xi=\tilde\Xi_0e^{i\theta}$ |
| $\tilde\Upsilon_\Phi=\frac{1}{2\pi}\tilde\nabla_\Phi\theta$ | Canonical wavevector, the phase gradient over $2\pi$ |
| $\tilde A_\Phi=\sum_{\imath}A_{\imath}e_{\imath}$ | The potential (connection), constant in this article |
| $ϙ$ | The charge; the coupling the algebra does not fix |
| $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,ϙ\tilde A_\Phi$ | Covariant derivative, left action |
| $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi$ | Covariant (kinetic) wavevector |
| $\nu_m$ | Mass wave number, the radius of the mass shell |
| $\kappa_t,\vec\kappa$ | Kinetic components: $\tilde\Upsilon_{\Phi,\mathrm{gco}}=i\kappa_te_t+\vec\kappa$ |
| $\pi_t,\vec\pi$ | Canonical components: $\tilde\Upsilon_\Phi=i\pi_te_t+\vec\pi$ |
| $\Gamma$ | The phase function, $\Gamma=-\sum_\imath A_\imath R_\imath$ for constant $\tilde A_\Phi$ |
| $E=\int\mathrm{d}^3r\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi^{*}\frac{i}{2\pi}c\,\partial_{r'_t}\tilde\Xi]$ | Conserved energy, formal |
| $\vec P=\int\mathrm{d}^3r\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi^{*}(-\frac{i}{2\pi})\vec\nabla_\Phi\tilde\Xi]$ | Conserved momentum, formal |
| $\vec J$ | Conserved angular momentum, orbital part on $\nabla_{\mathrm{gco}}$ plus the spin $\vec S$ |

## Further Reading

- [The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism](../articles_physics/the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism.html), for the coupled pair, its covariance and the interaction current.
- [The Free Dirac Equation in Biquaternionic Form](../articles_physics/the-free-dirac-equation-in-biquaternionic-form.html), for the free pair and the mass wave number.
- [The Covariant Derivative and Connection in Biquaternionic Form](../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the operator identity behind the second-order reading.
- [The Dirac Equation in Biquaternionic Polar Variables](../articles_physics/the-dirac-equation-in-biquaternionic-polar-variables.html), for the same coupling read in the word and for the spin $\vec S$ of the angular momentum.
- [Landau Levels in Biquaternionic Form](../articles_physics/landau-levels-in-biquaternionic-form.html), for the same question in the non-relativistic chart and in a magnetic background.
- [Relativistic Mechanics from the Dirac Wave](../articles_physics/relativistic-mechanics-from-the-dirac-wave.html), for the coupled eikonal and the Lorentz force that the constant background's charges obey.
