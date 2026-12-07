# __The Complete Action of a Model: The Integral of Any Density__

----> <a href="../articles_physics_simplified/the-complete-action-of-a-model-the-integral-of-any-density_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** [The Lagrangian of a Model](the-lagrangian-of-a-model-four-declarations-fix-one-density.html) writes one real scalar density from a model's four declarations, and [The Invariant Density](the-invariant-density-which-pairing-the-action-can-integrate.html) says which pairing that density is written on. What is added when the density is integrated over the four coordinates of the material four-position — and in what sense does the result carry the dimension of action, for any density and not for one model's?

**The answer.**

$$
\boxed{\;S\equiv\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L,\qquad [S]=\text{action}=[h]=ML^{2}T^{-1}=1\;}
$$

Three statements, and the article is their explanation. The integral is linear, so every count of the density survives it: the terms, the vertices, the spin blocks, the folded row groups and the parameters are counts of the integrand, and not one of them is a count of the integration. The dimension is fixed twice over — by the density, which is an energy per volume, and by the measure, which is four lengths with the conversion $1/c$ beside them — so the product carries the dimension of $h$, which is one, and the number $2\pi S$ is a pure number. And the integral is not a convenience: the functional, the variational principle, the phase and the boundary data exist only after it, and the density has none of them.

**Where the result sits.** The action written here is the general one. It becomes $S_{\mathrm{SM}}$ when the density is the Standard-Model one and $S_{\mathrm{PM}}$ when it is the primordial one, and the two model articles are instances of this article and not rivals to it: each writes its own rows, states its own count, and takes the measure, the conversion, the dimension and the recipe from here.

What this article does not do. It does not choose a model: the four declarations, the filters and the closure count belong to the articles named in §*Conventions*, and this article begins after them with one density in hand. It does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$, and the frame version — the same integral with $\sqrt{|g|}$ and the boundary it forces — is [The Action From the Density on a Frame: The Measure, the Boundary and the Dimension](the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html), of which the four model instances are [with the Standard Model](minimal-coupling-and-the-total-action-with-the-standard-model.html) and [with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html), each with a [Standard Model](minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html) and a [Primordial Model](minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html) one-loop companion. And it does not quantise: the path integral is named only to say what the dimension is for.

## Conventions

**Units.** Every quantity is a dimensionless ratio in the Original Planck Units, so $c=1$, $h=1$ and the action is a pure number. Time, length and mass keep their three names, $M$, $L$ and $T$, as a bookkeeping of exponents, and each name is the number one: a length is a count of Planck lengths and a mass a count of Planck masses. The count of §*The Dimension of the Integral* is therefore an exponent arithmetic that closes at one, and the check it makes is that the closure happens for any density and not for one model\'s. The constant of action is one and the reduced constant of action is $\frac{1}{2\pi}$.

The metric and the weight. The metric is the unit metric, $\delta_{\imath\jmath}=(1,1,1,1)$, with four coefficients all $+1$. The plain weight $\varepsilon=(1,-1,-1,-1)$ is a sign vector of the product and not a metric: it stands inside every sum that contracts a four-vector with itself, it carries no inverse and no determinant, and the one minus of the interval $-\langle\tilde R_\Phi\rangle_{\natural}=-r'^{2}_{t}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}$ is the square of the $i$ in the temporal coordinate, $Q_t=i r'_{t}$.

**The measure.** $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the product of the four coordinates of the material four-position

$$
\tilde R_\Phi=i r'_{t}\,e_t+\vec r_\Phi,
\qquad
\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

and each of the four is a length, a count of Planck lengths. The temporal coordinate is the length $r'_{t}=c\,t'$ and not the time, so the measure carries $L^{4}$ and the seconds enter once, in front, as $S=(1/c)\int d^{4}r_{\Phi}\,\mathcal L$. The subscript $\Phi$ is the material sector's, because the measure multiplies the coordinates of $\tilde R_\Phi$ and nothing else.

**The point.** The fields are read at the point $r$ — the four material coordinates that the measure integrates — so a density is $\mathcal L(r)$ and the integrand is a function of one point. The corpus writes no $x$ for this point: $x$ names one space coordinate, the fourth slot is $r'_{t}$, and it is never written $x^{0}$.

**The four index letters.** $\imath$ and $\jmath$ run over the four directions of the frame, as they do everywhere in the corpus. A derivative carries no subscript on its $\partial$: every partial derivative is a fraction that names its variable, $\frac{\partial\mathcal L}{\partial r_{\imath}}$ or $\frac{\partial}{\partial r_{\imath}}\bigl(\frac{\partial\mathcal L}{\partial(\partial\tilde\Xi/\partial r_{\imath})}\bigr)$, with the index standing on the coordinate and never on the operator. Where a sum over $\imath$ needs one letter for all four denominators, the temporal one is written $r_{t}$ for the length $r'_{t}$, because the index names the direction and renames no coordinate.

**The brackets.** $[X]$ is the dimension of $X$. The same bracket over a field is a functional, $S[\tilde\Xi]$, and the two uses are told apart by what stands inside them.

**The region.** $S$ is written over a region $\Omega$ of the material frame with boundary $\partial\Omega$. When $\Omega$ is all of spacetime the boundary terms are assumed to fall off; when it is finite they are kept, and §*Boundary Terms and the Zero* says what they do.

**The density.** $\mathcal L$ is one real scalar on the material frame, of dimension $ML^{-1}T^{-2}$, and it is the object the previous two sections produce. Everything in this article holds for any $\mathcal L$ of that kind, and no step below reads a particular row.

## The Expression

The action is one integral of the density, and it is written here once.

$$
S=\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L .
$$

Four things stand in that display, and each is a choice that the rest of the article uses.

| the piece | what it is | where it is fixed |
|---|---|---|
| $\mathcal L$ | one real scalar density on the material frame, an energy per volume | the four declarations and the filters; §*Conventions* |
| $d^{4}r_{\Phi}$ | the volume element of the material four-position, four lengths | §*Conventions* |
| $1/c$ | the conversion that turns a temporal length into a time | §*The Two Constants* |
| $\Omega$ | the region integrated over, with its boundary $\partial\Omega$ | §*Boundary Terms and the Zero* |

The older writing is the same number. With $d^{4}x=dt'\,d^{3}r=(dr'_{t}/c)\,d^{3}r=d^{4}r_{\Phi}/c$, the integral $\int d^{4}x\,\mathcal L$ and the integral $\frac{1}{c}\int d^{4}r_{\Phi}\,\mathcal L$ differ by nothing but the placement of the conversion: one counts a time and three lengths, the other counts four lengths and divides by $c$. **The corpus integrates in $d^{4}r_{\Phi}$**, because $r'_{t}$ is a coefficient of the element and the element keeps four lengths — and because a measure of four lengths is what makes the dimension check of §*The Dimension of the Integral* a count of four factors of one kind.

The integral is linear, and that is the whole of the first statement. For any finite set of rows $\mathcal L=\sum_{k}\mathcal L^{(k)}$,

$$
S=\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\sum_{k}\mathcal L^{(k)}=\sum_{k}\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L^{(k)}=\sum_{k}S^{(k)} .
$$

No coefficient is changed by the integration, no row is added by it, and no row is removed by it. A reader who counts on the action counts on the same rows as a reader who counts on the density; the only thing the integral does to a count is leave it alone. That is why the counts of the model articles are stated once, in the density, and quoted without re-derivation in the action.

The integrand is local and the integral is not. $\mathcal L(r)$ depends on the fields and their first derivatives at one point. $S$ depends on the field configuration over the whole of $\Omega$, and two configurations that agree at a point and differ elsewhere have the same density there and different actions. The integral is the first object in the chain that can see more than one point, and everything that needs more than one point — stationarity, the boundary, the phase, the Legendre transform of a functional — begins with it.

A density of any order goes in. The corpus's densities carry first derivatives at every rung, and the display above is written for that case; a density carrying second derivatives enters the same integral and differs only in the variation, where two integrations by parts replace one. The order of the density is a property of the integrand and never of the integral, and this article is written so that changing the order changes one step of §*What the Integral Adds* and nothing else.

## The Dimension of the Integral

What the square brackets mean. $[X]$ is the dimension of $X$ and not its value, and the dimension is named after the quantity: $[r_{x}]=\text{length}$. Action is a dimension in its own right, the one in which $h$ is quoted, and it is not a derived name for something else in the table.

The three factors, taken one at a time. The measure is one factor per coordinate, each a length:

$$
[d^{4}r_{\Phi}]=[dr'_{t}]\,[dr_{x}]\,[dr_{y}]\,[dr_{z}]=L^{4}.
$$

The conversion is what turns the temporal length into a time:

$$
[1/c]=TL^{-1}.
$$

The density is an energy per volume, and an energy is a mass times a velocity squared:

$$
[\mathcal L]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2}.
$$

Therefore

$$
[S]=[1/c]\,[\mathcal L]\,[d^{4}r_{\Phi}]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1}=1,
$$

which is an action: an energy times a time, a momentum times a length. The exponents add and nothing else happens, and with $M=L=T=1$ the arithmetic closes at one, $[S]=1$. The conversion and the measure together are $L^{4}\cdot TL^{-1}=L^{3}T$, a volume times a time — the four-volume of the older writing — and they meet the density exactly as the four-volume did: the $L^{-1}$ of the density against the $L^{3}$ leaves $L^{2}$, the $T^{-2}$ against the $T$ leaves $T^{-1}$, and the mass stands alone; $ML^{2}T^{-1}$ is what the survivors multiply to, and at the Planck values it is one.

The number four appears twice and is a parameter neither time. Once as the four coordinates of $\tilde R_\Phi$, once in the length count of the density, where three inverse lengths are divided out. No row of any density is multiplied by four, and a reader who finds a four in a coefficient has found a group's dimension or a count of fields and not the measure.

The same identity read as a count. Each of the three names is one, so the exponents are the whole content: four lengths against three inverse lengths leave one length, one inverse time against none leaves an inverse time, and the mass of the density is carried through untouched. $ML^{2}T^{-1}$ is what the three survivors multiply to, and the product is the action, which is one. A reader who drops the conversion $1/c$ instead finds $ML^{3}T^{-2}$, an action times a velocity — the velocity being the speed of light, which the division by $c$ removes because it is one.

What the action is a unit of. The action is the dimension in which both $h$ and its reduced form $\frac{1}{2\pi}$ were quoted before the units were fixed, and they differed by the $2\pi$ and by nothing else; with $h=1$ the two numbers are $1$ and $\frac{1}{2\pi}$.

The integral before the division by $c$. The conversion stands in front of the action and not in the measure, so it is worth reading the object that four lengths and a density make on their own:

$$
\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L=c\,S,
\qquad
\left[\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L\right]=LT^{-1}\cdot ML^{2}T^{-1}=ML^{3}T^{-2}.
$$

That is an action times a velocity, $[h]\,[c]$, and the same exponent is reached three other ways: an energy times a length, $ML^{2}T^{-2}\cdot L$; a mass times a velocity squared times a length, $M\cdot L^{2}T^{-2}\cdot L$; and the product $[S]\,[c]$ itself. The velocity in it is the speed of light and nothing else, and that is precisely what the division by $c$ removes, $c$ being one.

The two constants of action differ by $2\pi$ and by nothing else. The action quantum and its reduced form $\frac{1}{2\pi}$ both carry $ML^{2}T^{-1}=1$ and differ by $2\pi$ in value, so

$$
[S]=1,
\qquad
\left[2\pi S\right]=1,
\qquad
\left[\frac{S}{1/(2\pi)}\right]=1 .
$$

The ratio is written twice because the two writings are one number: $2\pi S$ counts the action in cycles, and $S$ over the reduced constant $\frac{1}{2\pi}$ counts the same action in radians. Which is used is a choice of display and not of physics, and the corpus carries both, with $\frac{1}{2\pi}$ where a radian is meant and $1$ where a count of cycles is meant.

The exponent, and the only place the constant is needed. The path integral weights a configuration by

$$
Z=\int\mathcal D\tilde\Xi\;e^{2\pi iS[\tilde\Xi]},
$$

and the exponent must be a pure number. That is the operational content of $[S]=1$: the number $2\pi S$ is an angle measured in radians, and a large action is a rapidly oscillating phase. The classical limit is its stationary-phase limit, in which the dominant configurations satisfy

$$
\delta S=0,
$$

so the equations of motion are the stationarity conditions of the integral and not of the density. Nothing in this paragraph adds a row. It says which object the quantum weight and the classical limit are built from.

The same dimension in another place. The canonical commutator $[q,p]=i\frac{1}{2\pi}$ multiplies a length by a momentum, and a momentum times a length is an action. [Similitudes Between the Poisson Bracket and the Quantum Commutator](similitudes-between-the-poisson-bracket-and-the-quantum-commutator.html) reads the product $q_ip_j$ the same way. The identity $[S]=[q][p]$ is therefore not special to field theory: it is the dimension of the phase-space cell, written as an integral over the material frame.

The dimension four of a truncation is a different statement, and both are needed. A density whose rows are graded by mass, $[\mathcal L]=M^{4}$, is dimension four in the standard sense, and that grading is what fixes which rows a truncation keeps. The two statements are related by the two conversions, $c$ and the action constant, and neither implies the other: the mass grading says how many powers of mass stand in a row, and $[S]=ML^{2}T^{-1}=1$ says what the integral of the assembled density is. A sector states its rows by mass and the action states its value by $h$, and an article that carried only one of the two would be unable to say what the other measures.

## The Two Constants

Two constants stand in the display, and neither is a parameter of the algebra.

$c$ stands in the measure, and it is an exchange rate between a time and a length. $r'_{t}=c\,t'$ is a definition of the fourth coordinate, so $c$ is the speed of light in Planck units and is not a coupling: it multiplies no field and no row, and at $c=1$ the rate is the identity. $h$ stands in the phase, and it is an exchange rate between an action and a count. $2\pi S$ is the number of cycles in a configuration's phase, so $h$ is the action per cycle and is not a coupling either: it is one, so an action and its count are the same number. Each converts one thing into another and neither measures the strength of anything, which is why a density can be written without either of them and an action is read through both.


Where each constant enters a row, and where neither does. No row of any density in this corpus is proportional to $h$ or to $c$: no term is a term in the constants. But two kinds of coefficient carry them as conversions. A mass enters a quadratic row as its wave number $mc$, so the constant stands in the coefficient as the unit of that conversion. A coupling enters a cubic row as $g\sqrt{c/(2\pi)}$ made dimensionless, so the constant stands there as the unit of that one. The parameters themselves — masses, couplings, the vacuum expectation value, the mixing angles — are free of both, and that is the corpus's statement that the density is a classical object and the constants are the units in which its quantum reading is expressed.

## What the Integral Adds

Five things, and none of them is a row.

| what the integral adds | what the density has instead |
|---|---|
| a functional of the configuration over $\Omega$ | a function of one point |
| a variational principle, $\delta S=0$ | an expression with no extremum property |
| a phase, $2\pi S$ | nothing: a density has no phase |
| additivity over a partition of $\Omega$ | pointwise addition only |
| boundary data on $\partial\Omega$ | no boundary at all |

A functional rather than a function. The density at $r$ knows the fields at $r$; the action knows the configuration everywhere in $\Omega$. Every statement that quantifies over configurations — stationarity, convexity, the Legendre transform, the effective action — belongs to the integral, and none of them can be made of a density.

**A variational principle.** Varying the field, $\tilde\Xi\mapsto\tilde\Xi+\delta\tilde\Xi$, and integrating by parts once,

$$
\delta S=\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\left[\frac{\partial\mathcal L}{\partial\tilde\Xi}-\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\frac{\partial\mathcal L}{\partial\bigl(\frac{\partial\tilde\Xi}{\partial r_{\imath}}\bigr)}\right]\delta\tilde\Xi
\;+\;\frac{1}{c}\int_{\partial\Omega}d^{3}\sigma_{\imath}\;n_{\imath}\,\varepsilon_{\imath}\,\frac{\partial\mathcal L}{\partial\bigl(\frac{\partial\tilde\Xi}{\partial r_{\imath}}\bigr)}\,\delta\tilde\Xi ,
$$

with $n_{\imath}$ the outward normal of the boundary and $d^{3}\sigma_{\imath}$ its surface element. For variations that vanish on $\partial\Omega$ the surface term is zero, and $\delta S=0$ for every such variation gives

$$
\frac{\partial\mathcal L}{\partial\tilde\Xi}-\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\frac{\partial\mathcal L}{\partial\bigl(\frac{\partial\tilde\Xi}{\partial r_{\imath}}\bigr)}=0 ,
$$

the Euler–Lagrange equation. This is the step at which the density's own content becomes an equation, and it is the only use the integral is put to classically. The derivation is [The Lagrangian of a Model](the-lagrangian-of-a-model-four-declarations-fix-one-density.html)'s, and it is repeated here in one display because the surface term is needed below.

**A phase.** The quantum weight is $e^{2\pi iS}$, and it exists only for the integral: a density has no phase, so no local object can be weighted. The two ways of reading the phase are the same statement: as $2\pi S$ it counts cycles, and as $iS$ over the reduced constant $\frac{1}{2\pi}$ it is an imaginary action divided by a constant of the same dimension, and the equality of the two is $[S]=1$.

**Additivity.** For a partition $\Omega=\Omega_1\cup\Omega_2$ with $\Omega_1\cap\Omega_2$ of measure zero,

$$
S_{\Omega}=S_{\Omega_1}+S_{\Omega_2},
$$

and the sum is exact because the integral is. The density is additive pointwise and the action is additive over regions, and the second is what makes an action a quantity a region can own.

**Boundary data.** The region has a boundary, and the surface term above says that an action over a finite region is not determined by the density alone: it depends on what the field does at the edge. That is the subject of the next section.

## Boundary Terms and the Zero

A total derivative integrates to the boundary and changes nothing inside.

**The identity.** If a group of rows is a divergence,

$$
\mathcal L_{\mathrm{div}}=\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}},
$$

then

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L_{\mathrm{div}}=\frac{1}{c}\int_{\partial\Omega}d^{3}\sigma_{\imath}\;n_{\imath}\,\varepsilon_{\imath}V_{\imath},
$$

by Gauss, and the right-hand side is a functional of the boundary values only. So a divergence can be added to a density without changing the equations of motion, and two densities that differ by a divergence are called equivalent.

The three consequences, and the third is a warning. First, the equation of motion is insensitive to a total derivative, so an action does not determine its own density but only the class of densities that differ from it by a divergence. Second, the value of the action is not insensitive: the two members of a class differ by a surface term, and on a region with a boundary the difference is real. Third, the two statements together mean that an action's value on a finite region is not a property of the class, and a computation of $S$ that quotes a number must say which member of the class it used. The corpus's densities are written with the divergence kept or dropped by a stated convention, never silently.

**The zero.** An action is defined up to an additive constant, because the variation cannot see one: $\delta(S+\text{const})=\delta S$. Nothing in the density fixes the constant, and nothing in the integral can. **So the corpus declares a zero**, and the declaration is part of the model and not of the algebra — a convention, in the sense the corpus uses the word, with a label that says it is one.

The zero is not always free to be chosen arbitrarily, and that is the case worth stating. Suppose a density's integral takes values in a discrete set rather than a continuum. Then the additive constant is fixed by the requirement that the set be the integers, and the one density that does this is the topological density,

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\sum_{\imath}\varepsilon_{\imath}\frac{\partial K_{\imath}}{\partial r_{\imath}}\;\propto\;n,
\qquad n\in\mathbb{Z},
$$

where $n$ counts the winding of the configuration at infinity — the instanton number — and the integer is not a small parameter but an exact one. Its coefficient is therefore a parameter and not a coupling: it multiplies an integer, so its effect is periodic, and a shift by $2\pi$ in the coefficient changes nothing. The two model articles name this term in their own language, $\theta$ in the Standard Model and the vacuum angle in the primordial model, and the general statement is the one made here: a topological term is a term whose integral is an integer, whose coefficient is a parameter, and whose zero the topology fixes.

What the constant does to the phase. Since the phase is $2\pi S$, an additive constant $S_0$ multiplies the weight by $e^{2\pi iS_0}$, a pure phase. An action's zero is therefore not observable in a single amplitude and is observable in an interference, and that is the exact sense in which the zero is a convention with content.

## What the Integral Does Not Change

The list is short, and it is the list a reader most often gets wrong.

| the integral does not change | why |
|---|---|
| the number of terms | it is linear, and linear maps preserve finite sums (§*The Expression*) |
| the number of vertices | a vertex is a piece of a row, and the integral of a row is one integral whatever is expanded inside it |
| the number of spin blocks and folded row groups | a spin block groups rows by spin, a folded row group folds the flavour sums; both groupings are the density's |
| the number of parameters | a parameter is a coefficient, and no coefficient is touched |
| the dimensions of the rows | they are read from the row and the density's own dimension |
| the equation of motion's order | one integration by parts per derivative in the density, and the density's order is unchanged |
| the field content | the integral sums the fields the density names and introduces none |

The one thing it does change is the status of each of those. A count is a count of the integrand before the integral and a count of the action after it, and the sentence "the action has fifty-three vertices" is shorthand for "the density that this action integrates has fifty-three". The shorthand is harmless once stated and misleading once forgotten: no vertex is a vertex of an integral.

What it also does not do is decide the model. Two different densities, each with its own rows and its own parameters, are integrated by the same formula. The integral is the same operation on every model, which is the reason this article can be written once and the density article cannot: the operation is generic, and the content it operates on is not.

## The Action of a Truncation and the Tower

Every model in this corpus is an effective one, and its density is a truncation.

**The truncation.** A density is organised by the mass grading, and a truncation is the part of it up to some dimension:

$$
S^{(4)}=\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L^{(4)},
$$

with $\mathcal L^{(4)}$ the rows of dimension four and below. This is the object the model articles call the complete action, and the word complete has their scope: complete at dimension four, in the stated gauge, for the stated content.

**The tower.** The full density is the truncation plus everything above it,

$$
S=S^{(4)}+\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\sum_{d\geq5}\mathcal L^{(d)},
$$

and the sum is formal: each term is a higher-dimension operator with a coefficient carrying the inverse power of a scale that makes its dimension come out right. Two statements hold of the tower and are worth separating. Its terms **change the value of $S$**, because they are rows like any other and the integral is linear. Its terms **leave the dimension of $S$ alone**, because every row of the sum is a density of the same dimension by construction. So the value is not stable and the dimension is, and a reader who checks the dimension of one truncation has checked the dimension of every member of the tower.

The convergence is not claimed. A tower is asymptotic in the corpus's usage, as [The Limits of the Expansion](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html) states for the method as a whole, and the integral of a divergent series is not a number. What is claimed is weaker and sufficient: each truncation has an action, the dimension of that action is $[h]$, and the difference between two truncations is the integral of the rows between them.

## Two Instances

The same integral, two densities, and the counts that differ because the models differ.

**The Standard Model.** With $\mathcal L^{(4)}_{\mathrm{SM}}$ the broken-phase density of [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html),

$$
S_{\mathrm{SM}}=\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L^{(4)}_{\mathrm{SM}},
$$

an integral of eight lines, forty-nine rows, fifty-three vertices, five spin blocks, twenty folded row groups and nineteen parameters. Every one of those numbers is the density's, and the integral changes none of them; what it supplies is the functional, the variational principle that returns the field equations, the phase whose ratio to $h$ is a pure number, and the boundary term of §*Boundary Terms and the Zero*. The article that works the instance through, check by check, is [The Complete Action of the Standard Model](the-complete-action-of-the-standard-model-the-integral-of-the-density.html).

**The primordial model.** With $\mathcal L^{(4)}_{\mathrm{PMEFT}}$ the density above $M_{\mathrm{VR}}$ of [The Complete Lagrangian Density of the Primordial Model](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html),

$$
S_{\mathrm{PM}}=\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L^{(4)}_{\mathrm{PMEFT}},
$$

an integral of eleven structures, seven vertex types and ten constants, with its own vacuum angle in place of the theta angle. Not one step of this article differs between the two instances, and that is the test of whether the article is general: every sentence above holds of both, and each model supplies only its rows. Each instance also carries what only an instance can — the integrand written once, the dimension checked row by row against its own fields, its own angle and its own tower — and neither repeats the definition, the measure, the boundary argument or the zero, which are this article's.

## Five Checks

Each check is a way the display could be wrong, and each is a computation a reader can repeat.

| check | what it tests | how it fails |
|---|---|---|
| the dimension | that $[S]=ML^{2}T^{-1}$ with $c$ and $h$ carried | a missing $1/c$ leaves $[c][S]$, an action times a velocity |
| the counts | that the integral is linear and changes no count | a row that disappears, or a coefficient that moves |
| the phase | that $2\pi S$ is a pure number | a factor of $2\pi$ in the wrong place, which changes cycles into radians |
| the boundary | that a divergence moves the value and not the equation | a surface term dropped where the region is finite |
| the zero | that the additive constant is declared and not derived | a topological term treated as a coupling |

The first check is the one that is a dimension and not a convention, and it is stated twice: as $[S]=1$ and as $[2\pi S]=1$. The second is the one that connects this article to the density articles, and it is the check that fails visibly if the integral is treated as a machine that adds or removes terms. The third is the one that is quantum, and it fails silently: a phase wrong by $2\pi$ is a phase that looks right. The fourth and the fifth are the ones a finite region and a topological density make necessary, and each of them is a sentence in §*Boundary Terms and the Zero* that a computation can contradict.

## Summary

**The answer, once more.**

$$
S\equiv\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L,
\qquad
[S]=\text{action}=[h]=ML^{2}T^{-1}=1.
$$

1. The integral is taken over four lengths and divided by $c$ once, because $r'_{t}=ct'$ is a length and the seconds enter in front. The older writing $\int d^{4}x\,\mathcal L$ is the same number with the conversion inside the measure.
2. The dimension is fixed by three factors, $TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1}$, and every name in it is one, so the product is one and $2\pi S$ is a pure number.
3. The integral is linear, so every count of the density survives it: terms, vertices, spin blocks, folded row groups and parameters are counts of the integrand.
4. The integral adds five things and no row: a functional, a variational principle, a phase, additivity over regions, and boundary data.
5. A total derivative moves the value on a finite region and never the equation, so an action determines its density only up to a divergence, and its zero is declared and not derived.
6. A topological density is the exception that fixes its own zero, because its integral is an integer and its coefficient is therefore a parameter.
7. The truncation's action is the complete action of a model, and the tower above it changes the value and not the dimension.
8. Both models are instances, and no step of the article differs between them.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L$ | the Lagrangian density: one real scalar on the material frame, of dimension $ML^{-1}T^{-2}$, an energy per volume |
| $S$, $S[\tilde\Xi]$ | the action: the integral of $\mathcal L$ over $\Omega$, of dimension $ML^{2}T^{-1}$; a functional of the configuration |
| $r_{\Phi}=(r'_{t},r_{x},r_{y},r_{z})$ | the material four-position, four lengths; $r'_{t}=ct'$ is the fourth, and the corpus writes no $x$ and no $x^{0}$ for it |
| $\Omega$, $\partial\Omega$ | the region integrated over and its boundary; $n_{\imath}$ the outward normal, $d^{3}\sigma_{\imath}$ the surface element |
| $d^{4}r_{\Phi}$ | the measure, of dimension $L^{4}$, written $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ |
| $1/c$ | the conversion carrying $TL^{-1}$; $c=1$, and it turns an energy times a length into an action |
| $h$ and its reduced form | the action quantum, $1$, and the reduced action quantum, $\frac{1}{2\pi}$; $2\pi S$ is a pure number |
| $\varepsilon=(1,-1,-1,-1)$ | the plain sign weight of the product, a sign vector and not a metric |
| $\mathcal L^{(d)}$ | the rows of mass dimension $d$; $\mathcal L^{(4)}$ is the truncation |
| $S^{(4)}$ | the action of the truncation, the object a model article calls its complete action |
| $n$ | the winding number of a topological density, an integer, whose coefficient is a parameter |
| $\delta S$ | the variation: a bulk term that vanishes with the Euler–Lagrange bracket, plus a surface term on $\partial\Omega$ |

## Further Reading

- [The Lagrangian of a Model](the-lagrangian-of-a-model-four-declarations-fix-one-density.html) — the density's four declarations, the shape every density has, and the Euler–Lagrange equation whose surface term §*What the Integral Adds* repeats.
- [The Invariant Density](the-invariant-density-which-pairing-the-action-can-integrate.html) — which pairing the density is written on, and why the integral receives a real scalar and never an element.
- [The Complete Action of the Standard Model](the-complete-action-of-the-standard-model-the-integral-of-the-density.html) and [The Complete Action of the Primordial Model](the-complete-action-of-the-primordial-model-the-integral-of-the-density.html) — the two instances worked through in full, each with its own rows and its own five checks.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) and [The Complete Lagrangian Density of the Primordial Model](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) — the two densities this article integrates.
- [The Limits of the Expansion](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html) — why the tower above the truncation is asymptotic and what that means for its integral.
- [Minimal Coupling and the Total Action with the Standard Model](minimal-coupling-and-the-total-action-with-the-standard-model.html) — the same integral with $\sqrt{|g|}$ in the measure.
- [Operator and Calculus Conventions](operator-and-calculus-conventions.html) and [Index and Notation Conventions](index-and-notation-conventions.html) — the notation this article follows, including the fraction form of every partial derivative.
