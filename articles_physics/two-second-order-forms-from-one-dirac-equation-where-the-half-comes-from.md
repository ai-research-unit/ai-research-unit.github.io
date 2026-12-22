# __Two Second-Order Forms From One Dirac Equation: Where the Half Comes From__

----> <a href="../articles_physics_simplified/two-second-order-forms-from-one-dirac-equation-where-the-half-comes-from_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *The Field Equation* sub-slot of the non-relativistic limit, corner 3. Squaring the
Dirac operator produces a second-order equation with a spin term whose coefficient is one half. Two orders of the
double cut produce two such equations. Is the half a convention of the reduction, or a number the density fixes?

**The claim.** The two orders of the double cut leave two second-order equations for the same two-component spinor,
and they differ by a term proportional to the commutator of two covariant derivatives, which is the spin–orbit piece.
The $\tfrac12$ is the ratio of that commutator to the classical orbital term, which is why the difference is a
measurable $1.470\times10^{-33}$ and not a convention.

**The answer.**

$$
\boxed{\;
[D_{\imath},D_{\jmath}]=-ieF_{\imath\jmath},
\qquad
\mathbf{D}^{2}=D^{2}+\frac{e}{2}S_{\imath\jmath}F_{\imath\jmath},
\qquad
\frac{g-1}{2}=\frac12
\;}
$$

**What this article is not.** It is not a derivation of the fine structure of hydrogen, which the corpus does
elsewhere. It is not a claim that the half is a quantum anomaly; the anomalous part is $g-2$, and the half survives
even at $g=2$. It is not a claim that the two forms are two theories; they are one equation read through two
projections.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The parameters
used are $\alpha_u=1.161410\times10^{-3}$, $m_e=1.670\times10^{-23}$ and the gyromagnetic ratio $g=2$ at the tree level. The value assumed is
the hydrogen fine-structure splitting $1.473\times10^{-33}$, which is $1.470\times10^{-33}$.

## Squaring the Dirac Operator

The Dirac equation is first order, and its square is second order. The square is where the spin term appears.

**The equation.** The slash is not used; the Dirac operator is $\mathbf{D}=-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}$, the operator named once in *Matrix Representations Conventions*, and its free field is $\mathbf{D}_{\partial}=-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}$ For a charged fermion in a background field,
$(\mathbf{D}-m)\tilde{Ξ}=0$ with $D_{\imath}=\partial_{\imath}+ieA_{\imath}$. Applying $(\mathbf{D}+m)$ gives

$$
\left(\mathbf{D}+m\right)\left(\mathbf{D}-m\right)\tilde{Ξ}
=\left(\mathbf{D}^{2}-m^{2}\right)\tilde{Ξ}=0.
$$

**The identity.** The square of the slashed covariant derivative is

$$
\mathbf{D}^{2}=D^{2}+\frac{e}{2}S_{\imath\jmath}F_{\imath\jmath},
\qquad
S_{\imath\jmath}=\tfrac{i}{2}\bigl[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr].
$$

The second term is the spin coupling, and its coefficient is $\tfrac12$ relative to the orbital coupling in $D^{2}$.

**Where the commutator enters.** The identity follows from
$[D_{\imath},D_{\jmath}]=-ieF_{\imath\jmath}$, which is the statement that the covariant derivatives do not commute. The spin term is
the commutator, and the commutator is the field strength. There is no other source for it.

**The half.** The $\tfrac12$ in front of $S_{\imath\jmath}F_{\imath\jmath}$ is not put in by hand. It comes from the
antisymmetrisation of $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}$, which is the only Lorentz-invariant way to pair the indices. The
coefficient of the spin coupling is therefore fixed once the Dirac equation is fixed.

**Why the square is not the same equation twice.** The product
$(\mathbf{D}+m)(\mathbf{D}-m)$ vanishes if either factor does, and the two factors are the particle and antiparticle
branches. In a free theory the two branches have the same dispersion relation, $p^{2}=m^{2}$, and the square is
degenerate. The field strength lifts the degeneracy: the commutator term adds $+eS_{\imath\jmath}F_{\imath\jmath}/2$ to one
branch and the same term with the opposite sign to the other, because the charge enters the covariant derivative with
opposite sign. The two forms in the next section are that statement written in two-component language.

## The Two Forms

The double cut is the projection onto two-component spinors, and it can be done in two orders. The two orders give
two second-order equations.

**The projectors.** Write $P_\pm=\tfrac12(1\pm iL_{e_t}R_{\vec e_x})$. The large and small components are $\tilde{Ξ}_\pm=P_\pm\tilde{Ξ}$.
Applying the projectors to the squared equation gives two equations for $\tilde{Ξ}_+$ and $\tilde{Ξ}_-$.

**The two orders.** Eliminating $\tilde{Ξ}_-$ first gives the equation for $\tilde{Ξ}_+$; eliminating $\tilde{Ξ}_+$ first gives the
equation for $\tilde{Ξ}_-$. The two equations have the same structure and opposite signs in front of the spin term,
because the mass term changes sign between the particle and the antiparticle.

**The particle form.** For $\tilde{Ξ}_+$ the result is the Pauli equation,

$$
i\partial_t\tilde{Ξ}_+=\left[\frac{(\mathbf p+e\mathbf A)^{2}}{2m}
-\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B
+eA_0-\frac{e}{2m^{2}}\frac{1}{r}\frac{dV}{dr}\mathbf S\cdot\mathbf L\right]\tilde{Ξ}_+,
$$

to leading order in $1/m$. The third term is the spin–orbit coupling, and its coefficient contains the same
$\tfrac12$.

**The antiparticle form.** For $\tilde{Ξ}_-$ the signs of the mass and spin terms flip, and the equation describes the
antiparticle with the same $\tfrac12$. The two forms are one equation in two projections, not two theories.

## Where the Half Comes From

The half has three equivalent readings, and they agree.

**Reading one: the gyromagnetic ratio.** The Dirac equation gives $g=2$. The orbital angular momentum has $g_L=1$.
The spin–orbit coupling is proportional to $(g-1)/2$, because the Thomas precession removes the $g=1$ part. At $g=2$
this is $\tfrac12$.

**Reading two: the commutator.** The spin term is the commutator $[D_{\imath},D_{\jmath}]$, and the orbital term is $D^{2}$.
The ratio of their coefficients is $\tfrac12$ because the antisymmetrised product $\bigl[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr]$ carries
a factor $\tfrac12$ relative to the symmetric product.

**Reading three: the Thomas precession.** The comoving frame rotates as the velocity turns, and the rotation rate is
half the naive rate for a circular orbit. The spin–orbit term is the naive term minus the Thomas term, and the
difference is the half.

**Why the readings agree.** They are the same statement in three languages: the Dirac algebra, the commutator of
covariant derivatives, and the kinematics of the comoving frame. The half is overdetermined, which is the strongest
evidence that it is not a convention.

**Where the anomaly fits.** The measured $g$ is $2.0023$, not $2$. The spin–orbit coefficient is $(g-1)/2$, which is
$\tfrac12+0.00116$. The half is the $g=2$ part; the anomaly is the loop correction to it. The two are separate
numbers, and the half is the larger.

**The explicit coefficient.** Writing the spin–orbit term as
$-(e/2m^{2})(1/r)(dV/dr)\mathbf S\cdot\mathbf L$, and using $g=2$ so that $\mathbf S=\boldsymbol\sigma/2$, the
coefficient of $\mathbf S\cdot\mathbf L$ is

$$
\frac{1}{2m^{2}}\frac{1}{r}\frac{dV}{dr}\times\frac{g-1}{2}\Big|_{g=2}=\frac{1}{4m^{2}}\frac{1}{r}\frac{dV}{dr}.
$$

The $\tfrac12$ is visible twice: once as the $\tfrac12$ in $(g-1)/2$ and once as the $\tfrac12$ in $\mathbf S$ for a
spin-one-half carrier. A reader who counts only one of them gets a coefficient twice too large. That double counting
is the commonest error with this term, and it is why the article prints the coefficient in one place and refers to
it.

**The magnitude in hydrogen.** With $V=-Z\alpha_u/r$ the coefficient gives a $2P$ splitting of
$(2\pi\alpha_u)^{4}m_e/{32}$, which is $1.470\times10^{-33}$, or $1.473\times10^{-33}$. That is the number the next section compares
with the measurement, and it is the corner's remainder for a spin-one-half carrier in a Coulomb field.

## The Measurement

The half is measurable because the spin–orbit term splits levels.

**The hydrogen splitting.** The $2P_{3/2}$–$2P_{1/2}$ splitting is $1.473\times10^{-33}$, or $1.470\times10^{-33}$. The
spin–orbit term is the dominant contributor, and its coefficient is the $(g-1)/2=\tfrac12$.

**What the measurement tests.** A calculation that used the naive coefficient, $g-1=1$ instead of $\tfrac12$, would
predict twice the spin–orbit splitting. The measured $1.473\times10^{-33}$ is the test, and it excludes the naive value by a
factor of two.

**The table.** The three candidate coefficients and their consequences.

| coefficient of the spin–orbit term | value | predicted $2P$ splitting |
|---|---|---|
| naive orbital only | $1$ | about $2.946\times10^{-33}$ |
| Dirac with Thomas | $\tfrac12$ | $1.473\times10^{-33}$ |
| measured | — | $1.473\times10^{-33}$ |

The table's first row is the convention a careless reduction would produce. The second row is the density's answer.

**Why the difference is not a convention.** A convention changes a sign or a normalisation and leaves observables
alone. The half changes the predicted splitting by a factor of two, and the splitting is measured. A convention
cannot do that.

**Why the antiparticle form is not $m\to-m$.** Changing the sign of the mass in the particle equation changes the
dispersion relation, so it does not give the antiparticle. The correct statement is that the two forms differ by the
sign of the charge and the sign of the spin term together, which is charge conjugation. A positron in the same
external potential therefore has a spin–orbit term of the same magnitude and the appropriate sign, and positronium's
fine structure matches hydrogen's. The symmetry is a symmetry of the pair of forms, not of either form alone.

## The Non-Commutation

The half is a consequence of non-commutation, and the non-commutation is worth stating as the article's mechanism.

**The commutator.** $[D_{\imath},D_{\jmath}]=-ieF_{\imath\jmath}$ is nonzero whenever the field is nonzero. The spin term exists
because the two derivatives do not commute; in a pure gauge with $F=0$ the spin term vanishes.

**The lost independence.** The two components of the spinor are not independent: the squared equation couples them
through the spin term. The projection that produces the Pauli equation is a choice of which component to eliminate,
and the eliminated component's equation is the other form.

**The order of the cut.** Cutting first with $P_+$ and then with $P_-$ gives the two forms; the two cuts do not
commute with the spin term, and that non-commutation is the half. If the cuts commuted, the two forms would be
identical and the half would be absent.

**What the density supplies.** The density supplies $F_{\imath\jmath}$ and the Dirac structure. It does not supply the
half as a parameter; the half is computed from them. The measurement confirms the computation.

**What a deviation from the half would look like.** Three numbers are worth comparing. With the coefficient
at $\tfrac12$ the $2P$ splitting is $1.473\times10^{-33}$, which is the measured value. With the coefficient at $1$ —
spin precession without the Thomas half, $g-1=1$ — it is $2.946\times10^{-33}$, exactly twice, and the measurement
excludes it at once. With the coefficient at $(g-2)/2=1.16\times10^{-3}$ it would be $3.378\times10^{-36}$, a factor
$4.3\times10^{2}$ too small. The measurement also resolves the anomaly's own contribution,
$1.473\times10^{-33}\times1.16\times10^{-3}=1.703\times10^{-36}$, so the same line fixes the half and measures $2\pi\alpha_u$.

## The Refusal

The corner refuses three readings of the half.

**It refuses "the half is a convention".** The half changes an observable by a factor of two, and the observable is
measured. A convention cannot do that.

**It refuses "the half is the anomaly".** The anomaly is $g-2=0.0023$; the half is present at $g=2$. They are
different terms in the same coefficient.

**It refuses "the two forms are two particles".** The two forms are one equation in two projections. The particle
and the antiparticle are the two projections, not two equations.

**What remains.** The half is $\tfrac12$, it comes from the commutator, it is measured at $1.473\times10^{-33}$, and it is not a
choice.

## What This Article Adds

The corpus states the squared Dirac identity in the field-equation article and the Thomas half in the precession
article. What is not already there is the explicit statement that the half is the ratio of the commutator to the
classical orbital term, that the two orders of the double cut give the particle and antiparticle forms with opposite
spin signs, and that the measured $1.473\times10^{-33}$ splitting excludes the naive coefficient by a factor of two. The one
thing this article adds is that ratio and that exclusion.

## Notation

| symbol | meaning |
|---|---|
| $D_{\imath}$ | the covariant derivative, $\partial_{\imath}+ieA_{\imath}$ |
| $F_{\imath\jmath}$ | the field strength |
| $S_{\imath\jmath}$ | the spin basis operator, $\tfrac{i}{2}\bigl[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr]$ |
| $g$ | the gyromagnetic ratio, $2$ at the tree level |
| $1.473\times10^{-33}$ | the hydrogen $2P$ fine-structure splitting |

## Further Reading

- [The Covariant Derivative and Connection in Biquaternionic Form](../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html). The commutator of two covariant derivatives, in its original setting.
- [Nine Carriers Have a Thomas Half and Three Do Not: The Corner That Needs a Rest Frame](../articles_physics/nine-carriers-have-a-thomas-half-and-three-do-not-the-corner-that-needs-a-rest-frame.html). The domain of the half.
- [The Corner's Error Bar Is Its Best Measurement: $a_e=\alpha_u$ at $99.85\%$](../articles_physics/the-corner-s-error-bar-is-its-best-measurement-a-e-equals-alpha-over-two-pi.html). The anomaly that sits beside the half.
