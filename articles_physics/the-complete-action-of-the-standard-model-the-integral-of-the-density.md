# __The Complete Action of the Standard Model: The Integral of the Density__

----> <a href="../articles_physics_simplified/the-complete-action-of-the-standard-model-the-integral-of-the-density_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) writes the broken-phase density as five blocks. What is added when that density is integrated over the four coordinates of the material four-position, and in what sense does the result carry the dimension of action?

**The answer.**

$$
\boxed{\;S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L,\qquad [S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]\;}
$$

Three statements, and the article is their explanation. The integral is linear, so it distributes over the five blocks: the action is the sum of five block actions, and no block is added, removed or reweighted by the integration. The dimension is fixed twice over — by the density, which is an energy per volume, and by the measure, which is four lengths with the conversion $1/c$ beside them, a volume times a time — so the product carries the dimension of $h$, the dimension of $\frac{h}{2\pi}$: the ratio $2\pi S/h$ is a pure number, and it is the same pure number as $S/(h/2\pi)$. And the integral is not a convenience: the action is the object that is varied, exponentiated and continued, while the density is only its integrand.

**Where the result sits.** The action written here is $S_{\mathrm{SM}}$, the integral of the dimension-four truncation. It is the leading term of the SMEFT action and not the whole of it: the tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone. The word "complete" in the title has the same scope it has in the density article — complete at dimension four, in unitary gauge, for the broken-phase content — and it does not claim to be the full effective action. The general case is stated once, for any density, in [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html), and what is written here is $S_{\mathrm{SM}}$ as an instance of it.

What this article does not do. It does not re-derive the density. It does not quantise the theory: the path integral is named only to say what the dimension is for. And it does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$, and the frame version is [The Action From the Density on a Frame: The Measure, the Boundary and the Dimension](the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html), whose instance for this model is [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) and its one-loop companion [Minimal Coupling at One Loop](minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html).

## Conventions

**Units.** Time, length and mass are kept as three separate dimensions, $M$, $L$ and $T$, and neither $c$ nor $h$ is set to one. A declared Planck system is admissible at the head of an article, but it is not taken here: a dimension check made under it would be checking the assertion rather than the density. The constant of action is written $\frac{h}{2\pi}$ and is never given a private name. **The metric is the unit metric**, $\delta_{\mu\nu}=(1,1,1,1)$, with four coefficients all $+1$; the plain weight $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ is a sign vector of the product and not a metric, and the one minus of the interval $-\langle\tilde R_\Phi\rangle_{\natural}=-r'^{2}_{t}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}$ is the square of the $i$ in the temporal coordinate, $Q_t=i r'_{t}$. Every letter of the density is the density article's.

**The measure.** $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the product of the four coordinates of the material four-position

$$
\tilde R_\Phi=i r'_{t}\,e_t+\vec r_\Phi,
\qquad
\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

and each of the four is a length in metres. The vector part is pure and carries the arrow without the tilde, and it is the displacement accumulated along the world line, $\vec r_\Phi=\int\vec\beta\,dr'_{t}$ with $\vec\beta=\vec v/c$. **The subscript is the sector's.** $\Phi$ stands on the measure as it stands on $\tilde\nabla_\Phi$ and $\lambda_\Phi$, because the measure is a carrier read on the material sector: it multiplies the coordinates of $\tilde R_\Phi$ and nothing else, and the informational part $\tilde H_\Psi$ is not integrated here. The temporal coordinate is the length $r'_{t}=c\,t'$ and not the time, so the measure carries $L^{4}$ and the seconds enter once, in front, as $S=(1/c)\int d^{4}r_{\Phi}\,\mathcal L$. The imaginary temporal slot $i r'_{t}$ is a convention on the components *inside* $\mathcal L$ and is not a factor in the measure: the measure multiplies four real lengths.

**The point.** The fields are read at the point $r$ — the four material coordinates $r'_{t},r_{x},r_{y},r_{z}$ that the measure integrates — so a density is $\mathcal L(r)$ and a functional derivative is taken at $r$. The corpus writes no $x$ for this point: $x$ names one space coordinate, and a four-slot label written $x$ would read as the space coordinate of that name, while the fourth slot is $r'_{t}$ and is never written $x^{0}$.

**The four index letters.** $\mu$ and $\nu$ run over the four directions of the frame, and they index the components of the connections $G_{a,\mu\nu}$, $W_{a,\mu\nu}$ and $B_{\mu\nu}$ and nothing else. A derivative carries no subscript on its $\partial$: every partial derivative is a fraction that names its variable, $\frac{\partial h}{\partial r_{\mu}}$ or $\frac{\partial}{\partial r_{\mu}}\bigl(\bar c_aD_\mu c_a\bigr)$, with the index standing on the coordinate, and the compact $\partial_{\mu}$ is written nowhere in this article. The four denominators are the four material parameters, $r'_{t}$ and $r_{x},r_{y},r_{z}$; where a sum over $\mu$ needs one letter for all four, the temporal one is written $r_{t}$ for the length $r'_{t}$, because the index names the direction and renames no coordinate. Every index is low and every sum names its index and its set, as in $\sum_{a}\sum_{\mu}\varepsilon_{\mu}$, and no pair of equal indices is left to a summation convention. The plain weight $\varepsilon_{\mathrm{sgn}}$ rides on the contraction and on nothing else: it is why the curvatures are contracted as $\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}$ and why the measure, which multiplies four real lengths, carries no weight at all — a display that weights the measure has weighted the sum twice.

**The superscript.** $\mathcal L_{\mathrm{SM}}^{(4)}$ is the dimension-four truncation. The $(4)$ is a label and not an exponent: the object is the density, and its dimension is an energy per volume.

**The brackets.** The bracket is read from what stands inside it: $[S]$ is the dimension of the action, $[d^{4}r_{\Phi}]$ the dimension of the measure, and $[X]$ the dimension of a generic quantity $X$. The same bracket over a field is a functional, $S[\tilde{Ξ}]$, and the field is the generic field of the corpus, $\tilde{Ξ}$ for an algebra-valued one; the two uses are distinguished by what stands inside the brackets, and the article keeps both because both are needed.

**The region.** $S$ is written over a region $\Omega$ with boundary $\partial\Omega$. When the region is all of spacetime the boundary terms are assumed to fall off; when it is finite they are kept, and §*Boundary Terms, the Theta Angle and the Zero of the Action* says what they do.

## The Expression

The action is one integral of the density, and the density is five blocks. Written once, in full,

$$
S_{\mathrm{SM}}=\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L_{\mathrm{SM}}^{(4)}
=\frac{1}{c}\int d^{4}r_{\Phi}\left(\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}\right).
$$

The measure is four lengths, and the conversion stands once. In the older writing $d^{4}x=dt\,d^{3}x=(dr'_{t}/c)\,d^{3}r=d^{4}r_{\Phi}/c$, so the two displays are the same number: one counts a time and three lengths, the other counts four lengths and divides by $c$. **The corpus integrates in $d^{4}r_{\Phi}$**, because $r'_{t}$ is the temporal coefficient of the element and the element keeps four lengths.

The integrand is the compact five-block writing of the density article, reproduced without a change of coefficient:

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_a\sum_{\mu\nu}F_{a,\mu\nu}F_{a,\mu\nu},\\
\mathcal L_{1/2}&=\sum_f\sum_\mu\bar\psi_f\,i\gamma_\mu D_\mu\psi_f,\\
\mathcal L_{0}&=\sum_\mu(D_\mu H)^\dagger(D_\mu H)-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}&=
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde H u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)\\
&\quad-\sum_{u,d,e}\left(y_u^*\bar u_R\tilde H^\dagger Q_L+y_d^*\bar d_R H^\dagger Q_L+y_e^*\bar e_R H^\dagger L_L\right),\\
\mathcal L_{1,\mathrm{top}}&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}.
\end{aligned}
$$

One curvature symbol $F_{a,\mu\nu}$ stands for all gauge fields, and
$$
D_\mu=\partial_\mu+ig_s\sum_aT_aG_{a,\mu}+ig\sum_a\tau_aW_{a,\mu}+ig_YYB_\mu,
$$
with $\tau_a=\sigma_a/2$ on the doublet, and $\lambda=m_h^2/(2v^2)$.

The integral distributes over the five blocks. Define one action per block,

$$
S_{i}\equiv\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L_{i},
\qquad i\in\{1,\tfrac12,\tfrac12\otimes0,0,1,\mathrm{top}\},
$$

so that

$$
S_{\mathrm{SM}}=S_{1}+S_{1/2}+S_{0}+S_{1/2\otimes0}+S_{1,\mathrm{top}}.
$$

The sum is finite and each block is separately integrable. This is the whole of the linearity: the integral of a finite sum is the sum of the integrals, and the block decomposition survives the integral term by term. No coefficient is changed by the integration, and no block is added by it.

| Block | Integrand | Integral |
|---|---|---|
| $\mathcal L_{1}$ | gauge kinetic and the six gauge self-interactions | $S_{1}$ |
| $\mathcal L_{1/2}$ | fermion kinetic with the gauge interactions inside $D_\mu$ | $S_{1/2}$ |
| $\mathcal L_{0}$ | Higgs kinetic, vector masses and the Higgs potential | $S_{0}$ |
| $\mathcal L_{1/2\otimes0}$ | the chiral Yukawa couplings, hence the masses and the $h\bar ff$ terms | $S_{1/2\otimes0}$ |
| $\mathcal L_{1,\mathrm{top}}$ | the $\theta_{\mathrm{QCD}}$ density | $S_{1,\mathrm{top}}$ |

The five blocks are the density's own, and they are the strong and electroweak contributions regrouped by spin in the density article's §*The Assembly from the Two Forces*. A reader who counts on the action counts the same five; a reader who writes the density writes the same integrand. The integral adds one sign per block and changes no piece inside them.

## The Dimension of the Integral

What the square brackets mean. $[X]$ is the dimension of $X$ and not its value. The dimension is named after the quantity, as $[x]=\text{length}$, and the naming is exact rather than metaphorical: action is a dimension in its own right, the one in which $h$ is quoted.

**The three factors.** The measure first, one factor per coordinate of $\tilde R_\Phi$ and each of them a length, so

$$
[d^{4}r_{\Phi}]=[dr'_{t}]\,[dr_{x}]\,[dr_{y}]\,[dr_{z}]=L^{4},
$$

and the speed of light is what turns the temporal length into a time, $[1/c]=TL^{-1}$. Then the density: an energy per unit volume, and an energy is a mass times a velocity squared, so

$$
[\mathcal L]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2}.
$$

Therefore

$$
[S]=[1/c]\,[\mathcal L]\,[d^{4}r_{\Phi}]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1},
$$

which is a joule-second: an energy times a time, a momentum times a length. The exponents add, and that is the whole of the dimension. The conversion and the measure together are $L^{4}\cdot TL^{-1}=L^{3}T$, a volume times a time — the four-volume of the older writing, $d^{4}r_{\Phi}/c$ — and it meets the density as the four-volume did: the $L^{-1}$ of the density and the $L^{3}$ leave $L^{2}$, the $T^{-2}$ of the density and the $T$ leave $T^{-1}$, and the mass is untouched because neither factor carries one. **The number four appears twice** — once as the four coordinates of $\tilde R_\Phi$ and once in the length count inside the density, where three inverse lengths are divided out — and neither appearance is a parameter: no term of the density is multiplied by four.

The dimension is the dimension of each block, and the blocks are SI blocks. The check above fixes $[\mathcal L]$ from the definition of an energy density. The block-by-block check is the stronger one, and it is made with $c$ and $h$ carried and neither of them set to one. A term is called dimension four when four powers of mass stand in it in the grading that anchors the action at $[h]$. The grading is not a unit system, and it does not fix an SI dimension: energy and momentum both carry one power of mass and different powers of $L$ and $T$, which is why the check below is made block by block and not read off the count.

The fields carry these dimensions.

$$
[h]=[\tilde{Ξ}]=[v]=[A_{a,\mu}]=M^{1/2}L^{1/2}T^{-1},
\qquad
[\xi_f]=[\bar\xi_f]=M^{1/2}T^{-1},
$$

the scalar, the vacuum expectation value and the connection sharing one dimension because each is fixed by a kinetic row of one shape, and the spinor carrying the normalization that its own kinetic row fixes. These are the dimensions of the physical identification and not of the algebraic element, which carries no unit until it is identified, and the identification is what a density makes.

**The curvature block.** The connection of the display is the SI four-potential divided by $\sqrt{\mu_0}$ — a normalization of the field and not a choice of units — and that is why it carries a half: $[A_{a,\mu}]=[A^{\mathrm{SI}}_{\mu}]\,[\mu_0]^{-1/2}=MLT^{-1}Q^{-1}\cdot M^{-1/2}L^{-1/2}Q=M^{1/2}L^{1/2}T^{-1}$. Then $[G_{a,\mu\nu}]=[A]L^{-1}=M^{1/2}L^{-1/2}T^{-1}$, and $-\tfrac14\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}$ is $ML^{-1}T^{-2}$. It is the SI term $-\frac{1}{4\mu_0}F^{\mathrm{SI}}_{\mu\nu}F^{\mathrm{SI}}_{\mu\nu}$ with $F^{\mathrm{SI}}=\sqrt{\mu_0}\,G$, and the $\sqrt{\mu_0}$ of the normalization is $1/(\sqrt{\epsilon_0}\,c)$, with $\mu_0=1/(\epsilon_0c^{2})$: that is where the $c$ of the curvature stands.

**The scalar kinetic block.** $\tfrac12\sum_{\mu}\varepsilon_{\mu}\frac{\partial h}{\partial r_{\mu}}\frac{\partial h}{\partial r_{\mu}}$ gives $[h]^{2}L^{-2}=ML^{-1}T^{-2}$. The $c$ is absent because the derivative is taken against the length: written against the time, the same term is $\frac{1}{2c^{2}}\bigl(\frac{\partial h}{\partial t'}\bigr)^{2}-\frac12\lvert\nabla h\rvert^{2}$, and the $1/c^{2}$ is the square of the conversion $r'_{t}=ct'$ that the measure also carries. One $c$ per coordinate, and no second one.

**The mass terms.** $\tfrac12m_h^{2}h^{2}$ is an energy density when $m_h$ stands for the wave number of the mass, $\nu_{m_h}=m_hc/h$: then $[\nu_{m_h}]=L^{-1}$ and $\nu_{m_h}^{2}h^{2}=L^{-2}\cdot MLT^{-2}=ML^{-1}T^{-2}$. A quadratic term carries an inverse length and not a mass — the inverse Compton length $\nu_m$ of [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html) — and the difference between the two is exactly $c$ and $h$. The symbol in the display is the mass and the coefficient the term carries is $m_hc/h$; the Higgs mass and the fermion masses carry masses in this sense, and the $W$ and $Z$ masses in the same one.

**The fermion blocks.** With $[\xi_f]=M^{1/2}T^{-1}$ the kinetic term $\bar\xi\,i\gamma_{\mu}\frac{\partial\xi}{\partial r_{\mu}}$ is $MT^{-2}\cdot L^{-1}=ML^{-1}T^{-2}$, the mass term $\nu_f\bar\xi\xi$ is the same, and the gauge term $g\,\bar\xi\gamma A\xi$ is $[g]\cdot MT^{-2}\cdot M^{1/2}L^{1/2}T^{-1}$. So the coupling of the display carries $[g]=M^{-1/2}L^{-3/2}T=1/\sqrt{\left[\frac{h}{2\pi}\,c\right]}$, and $g\sqrt{\frac{h}{2\pi}\,c}$ is the dimensionless coupling of the theory. The check closes on that value: $\sqrt{\frac{2\pi}{h c}}\cdot MT^{-2}\cdot M^{1/2}L^{1/2}T^{-1}=ML^{-1}T^{-2}$.

So the display is not written in natural units. Nothing is set to one. The three conversions a term needs are carried as symbols — the mass to its wave number, $c/h$, the coupling to $\sqrt{\frac{2\pi}{h c}}$, and the derivative's $c$ in the coordinate — and every other coefficient is the quantity it is named for: $v$ carries $[h]$, the quartics are dimensionless, and the mixing angles are pure numbers. A term that is dimension four in the grading is an energy density in SI, and these four checks are what make the word dimension a statement about $M$, $L$ and $T$ rather than a count.

The same identity in SI units. With the joule, the metre and the second,

$$
[\mathcal L]=\mathrm{J\,m^{-3}},\qquad
[d^{4}r_{\Phi}]=\mathrm{m^{4}},\qquad
[1/c]=\mathrm{s\,m^{-1}},\qquad
[S]=\mathrm{J\,s},
$$

and the four-volume of the older writing is recovered as $\mathrm{m^{4}}\cdot\mathrm{s\,m^{-1}}=\mathrm{m^{3}\,s}$, one measure in two units, as $r'_{t}$ and $t'$ are one coordinate in two units. **The joule-second is the unit** in which both $h$ and $\frac{h}{2\pi}$ are quoted, differing by the $2\pi$ and by nothing else. The statement $[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]$ is an identity of dimensions and not a convention of units.

The integral before the division by $c$. The $1/c$ stands in front of the action and is not part of the measure, so it is worth reading the integral without it, because that is the object four lengths and a density produce on their own:

$$
\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L=c\,S,
\qquad
\left[\int d^{4}r_{\Phi}\,\mathcal L\right]=[c]\,[S]=LT^{-1}\cdot ML^{2}T^{-1}=ML^{3}T^{-2}.
$$

That is the dimension of an action times a velocity, $[h]\,[c]$, and the same exponent is reached three other ways: as an **energy times a length**, $ML^{2}T^{-2}\cdot L$; as a mass times a velocity squared times a length, $M\cdot L^{2}T^{-2}\cdot L$; and in SI units as a **joule-metre**, $\mathrm{J\,s}\cdot\mathrm{m\,s^{-1}}=\mathrm{J\,m}$. The three readings are one exponent written three ways, and none of them needs a new unit: the joule-metre is a joule-second with a length in place of a time. The velocity in it is the speed of light and nothing else, and that is exactly what the division by $c$ removes: $c$ is what turns the temporal coordinate $r'_{t}$ into a time, so integrating over four lengths gives an action times the very velocity that would have converted the fourth one. Divided by $hc$ the integral is $S/h$, a pure number, which is the statement $[S]=[h]$ with the velocity cancelled above and below.

The two constants of action differ by $2\pi$ and by nothing else. Both $h$ and $\frac{h}{2\pi}$ carry $ML^{2}T^{-1}$, so

$$
[S]=\left[h\right]=\left[\frac{h}{2\pi}\right],
\qquad
\left[\frac{2\pi S}{h}\right]=1,
\qquad
\left[\frac{S}{h/2\pi}\right]=1 .
$$

The ratio is written twice because the two writings are the same number: $2\pi S/h$ is the action measured in units of $h$, and $S/(h/2\pi)$ is the action measured in units of $\frac{h}{2\pi}$. Which of the two is used is a choice of display and not a choice of physics, and the corpus carries both, with $\frac{h}{2\pi}$ where a radian is meant and $h$ where a count of cycles is meant.

The exponent, and the only place the constant is needed. The path integral weights a configuration by

$$
Z=\int\mathcal D\tilde{Ξ}\;e^{2\pi iS[\tilde{Ξ}]/h}=\int\mathcal D\tilde{Ξ}\;e^{iS[\tilde{Ξ}]/(h/2\pi)},
$$

and the exponent must be a pure number. That is the operational content of $[S]=[h]$: the ratio $2\pi S/h$ is an angle measured in radians, and a large action is a rapidly oscillating phase. The classical limit is the stationary-phase limit, in which the dominant configurations satisfy

$$
\delta S=0 ,
$$

so the classical equations of motion are the stationarity conditions of the integral and not of the density. Nothing in this paragraph adds a term to the density. It says which object the quantum weight and the classical limit are built from.

The same dimension in another place. The canonical commutator $[q,p]=i\frac{h}{2\pi}$ multiplies a length by a momentum, and a momentum times a length is an action. [Similitudes Between the Poisson Bracket and the Quantum Commutator](similitudes-between-the-poisson-bracket-and-the-quantum-commutator.html) reads the product $q_ip_j$ the same way. The identity $[S]=[h]$ is therefore not special to field theory: it is the dimension of the phase-space cell, written as an integral over spacetime.

Where the constant enters, and where it does not. No block is proportional to $h$, and no block is proportional to $c$: no term of the density is a term in the constants. But two kinds of coefficient carry them as conversions. A mass enters a quadratic term as its wave number $mc/h$, and a coupling enters a cubic term as $g\sqrt{\frac{h}{2\pi}\,c}$ made dimensionless, so both constants stand in the coefficients as the units of those two conversions and never as a free number. The parameters themselves — the masses, the couplings, the vacuum expectation value and the mixing angles — are free of both, and the density is a classical object. This is the corpus's statement that $h$ and $c$ are constants and not parameters: a parameter is a number that multiplies a term, and neither multiplies one. The constant of action enters when the density is integrated and the result is compared with a phase, and it enters again when loops are counted; neither entry changes a block.

## What the Integral Adds

Four things, and none of them is a block.

A functional rather than a function. $\mathcal L(r)$ depends on the fields and their first derivatives at one point; $S$ depends on the field configuration over the whole region. Two configurations that agree at a point and differ elsewhere have the same density there and different actions. The density is local and the action is global, and every statement about a functional — stationarity, convexity, the Legendre transform — belongs to the integral.

**A variational principle.** The equations of motion are the stationarity conditions of $S$ under variations that vanish on the boundary:

$$
\frac{\delta S}{\delta\tilde{Ξ}(r)}
=\frac{\partial\mathcal L}{\partial\tilde{Ξ}}
-\sum_{\mu}\varepsilon_{\mu}\frac{\partial}{\partial r_{\mu}}\frac{\partial\mathcal L}{\partial\bigl(\partial\tilde{Ξ}/\partial r_{\mu}\bigr)}
=0 .
$$

The right-hand side is local and the left-hand side is an integral. The density alone can be differentiated to the same expression, but only the action states what is held fixed at the boundary and why the boundary term is allowed to be dropped.

A coupling to the phase. The action is what the path integral exponentiates. No local density is exponentiated, and no local density has a stationary-phase limit in the sense above. This is the one place where the dimension of the action becomes a physical statement rather than a bookkeeping one: the ratio $2\pi S/h$ must be an angle.

A global object with boundary data. The value of $S$ depends on the region and on the boundary conditions; the density does not. Two Lagrangians that differ by a total derivative give the same equations of motion and different actions on a region with a boundary. [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) makes the same point for the Gibbons–Hawking–York term, where the boundary term is not optional.

What the integral does not add. No parameter, because the integral is linear and carries no coefficient. No vertex, because the vertices are inside the curvatures and inside the covariant derivatives. No field, because the measure integrates the fields the density is built from. And no block, because the only local term that integrates to something with no density counterpart is a total derivative, which is the subject of the next section. The path-integral measure is a separate object: it is a measure on field space, not the spacetime measure, and the Jacobian of a field redefinition in that measure is not a term of this article.

## Boundary Terms, the Theta Angle and the Zero of the Action

A total derivative integrates to a surface term. For any vector $V_\mu$ — the weight riding on the contraction —

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\,\sum_{\mu}\varepsilon_{\mu}\frac{\partial V_\mu}{\partial r_{\mu}}=\oint_{\partial\Omega}\sum_{\mu}\varepsilon_{\mu}d\Sigma_\mu\,V_\mu ,
$$

so a term that is a total derivative contributes nothing to the equations of motion in the interior and contributes a boundary term to the action. The density is truncated at dimension four and counts no total derivative as a separate block, and this is the reason: such a term adds no piece to the physics of the interior. The action is where the exclusion becomes visible as a boundary condition rather than as a deletion.

The one parameter outside the five blocks is a property of the integral. The vacuum angle multiplies the topological density,

$$
\mathcal L_\theta=\theta_{\mathrm{QCD}}\,\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu},
$$

and the density is a total derivative, $\sum_{\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}=\sum_{\mu}\varepsilon_{\mu}\frac{\partial K_{a,\mu}}{\partial r_{\mu}}$. So it is absent as a separate local term, and present as a parameter. **But its integral need not vanish.** On a finite-action configuration the integral of the topological density is a count of quanta of action, the instanton number times $\frac{h}{2\pi}$, so in the standard normalisation

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}=\frac{h}{2\pi}\,n,
\qquad
S_\theta=\frac{h}{2\pi}\,\theta_{\mathrm{QCD}}\,n .
$$

The constant of action is carried explicitly, and the phase is $e^{2\pi iS_\theta/h}=e^{i\theta_{\mathrm{QCD}}n}$. The parameter is therefore an angle: $\theta_{\mathrm{QCD}}\to\theta_{\mathrm{QCD}}+2\pi$ multiplies the phase by $e^{2\pi i n}=1$ and changes nothing. This is the sharpest illustration of the difference between the density and the action. The density carries the parameter; the integral of the topological density is $\frac{h}{2\pi}n$, an integer times the constant of action; $\theta_{\mathrm{QCD}}$ multiplies that integer; and only the action knows that the parameter is periodic. [The Large-Coupling Corner](../articles_internal/archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html) is where the instanton weight and the angle are used, and [What the List Omits](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) is where the omission of the angle from the local terms is stated.

The zero of the action is not fixed by the density. Adding a constant $\Lambda$ to $\mathcal L$ changes the action by $\Lambda\int_{\Omega}d^{4}r_{\Phi}/c$ and changes no equation of motion. The density's enumeration does not contain such a term, because the term is built from no field. In flat space the constant is a convention for the zero of energy; coupled to gravity it is the cosmological constant and it gravitates. [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) gives the ledger of what the frame does and does not fix. So "the complete action" means complete at dimension four in the fields, and not complete in the zero.

**Gauge fixing and ghosts.** The density is written in unitary gauge and contains neither a fixing term nor a ghost. An action used in a path integral is usually written in a covariant gauge, with a fixing term $-\frac{1}{2\zeta}\bigl(\sum_{\mu}\varepsilon_{\mu}\frac{\partial A_{a,\mu}}{\partial r_{\mu}}\bigr)^{2}$ and a ghost term $-\sum_{\mu}\varepsilon_{\mu}\frac{\partial}{\partial r_{\mu}}\bigl(\bar c_aD_\mu c_a\bigr)$. These are not blocks of the physical density: they are the price of a gauge in which the propagator exists. The fixing makes the quadratic form invertible, and the ghost loop cancels the contribution of the two unphysical polarisations of the connection, so that no unphysical state and no physical block is added. Nothing cancels a term of the density: what cancels is a degree of freedom. The choice of unitary gauge is available here and not above $M_{\mathrm{VR}}$, because a broken phase has a physical field basis and an unbroken one has none, which is why the PMEFT action carries a fixing and its ghosts and this one does not.

## The Action of the Truncation and the Tower

$S_{\mathrm{SM}}$ is the leading term of an effective action and not the whole of it. The SMEFT action is

$$
S_{\mathrm{SMEFT}}=\frac{1}{c}\int d^{4}r_{\Phi}\left[\mathcal L_{\mathrm{SM}}^{(4)}
+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal O_i^{(d)}\right].
$$

The tower leaves the dimension of the action alone. An operator $\mathcal O_i^{(d)}$ has mass dimension $d$; its coefficient $C_i/\Lambda^{d-4}$ has dimension $4-d$; the product carries four powers in the grading, like every term of $\mathcal L_{\mathrm{SM}}^{(4)}$. So every term inside the bracket is a density of the same dimension and the integral of each has the dimension of $h$. The tower changes the value of $S$, not its dimension. That is why the dimension of the action cannot be used to fix the cutoff: the cutoff is a scale inside a coefficient, and the coefficient is chosen to make the term dimension four.

The truncation has an error, and the error is an integral. The difference between $S_{\mathrm{SMEFT}}$ and $S_{\mathrm{SM}}$ is the integral of the tower; the first neglected term is dimension five, and its size relative to the leading term is the expansion parameter of [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html). The action of the truncation is therefore the leading term of a series of actions, and the series is in the operators and not in the dimension.

The loop expansion is an expansion in the constant of action, and its terms carry that dimension. The effective action begins

$$
\Gamma=S+\frac{h}{2\pi}\,\Gamma_1+\left(\frac{h}{2\pi}\right)^{2}\Gamma_2+\cdots,
$$

with $\Gamma_1$ dimensionless, so every term has the dimension of $h$. In a writing that sets $h$ at $2\pi$ the powers are absorbed into the loop counting and the statement is hidden; with the constant carried it is the statement that the loop expansion counts powers of the same unit that makes $S$ an action. So the dimension of the action is not decoration: it is the expansion parameter of the quantum theory, and the classical action is its zeroth term.

The other actions of the corpus are the same construction. Above $M_{\mathrm{VR}}$, [The $\mathrm{SU}(4)$ Action](the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) integrates the PMEFT density, with the same $d^{4}r_{\Phi}$ and the same dimension; the frame actions replace $d^{4}r_{\Phi}$ by $\sqrt{|g|}\,d^{4}r_{\Phi}$, which is dimensionless in the same way because $\sqrt{|g|}$ carries the Jacobian. What differs between them is the integrand and the measure, not the definition of $S$.

## What the Integral Does Not Change

The integral distributes over the five blocks and changes nothing inside them.

| Block | In the density | In the action | Why the block is the same |
|---|---|---|---|
| $\mathcal L_{1}$ | gauge kinetic and the six gauge self-interactions | $S_{1}$ | the integral of a curvature term is the same curvature term integrated |
| $\mathcal L_{1/2}$ | fermion kinetic with gauge interactions inside $D_\mu$ | $S_{1/2}$ | the covariant derivative is untouched by the spacetime integral |
| $\mathcal L_{0}$ | Higgs kinetic, vector masses and potential | $S_{0}$ | the $(v+h)^2$ squares are untouched |
| $\mathcal L_{1/2\otimes0}$ | the chiral Yukawa couplings | $S_{1/2\otimes0}$ | the Yukawa matrix and its h.c. are untouched |
| $\mathcal L_{1,\mathrm{top}}$ | $\theta_{\mathrm{QCD}}$ density | $S_{1,\mathrm{top}}$ | the total derivative integrates to a surface term |
| dimension of each block | $ML^{-1}T^{-2}$ | $ML^{2}T^{-1}$ | the measure and the conversion contribute $L^{3}T$, the dimension of $h$ |

The one entry that changes is a dimension, and it changes by the measure. Everything that counts blocks is untouched; the only thing the integral does is multiply by $d^{4}r_{\Phi}/c$ and sum, and the only consequence is that a density becomes an action, which is the density times $L^{3}T$.

The action is closed under the block decomposition. A density of five blocks whose pieces all carry the density's dimension integrates to five block actions; there is no term of the action that is not the integral of a block or of a total derivative. A reader who wants to enumerate the action enumerates the density and writes one integral sign in front of each block.

The invariance remark. The density before a gauge is fixed is a gauge scalar: a gauge transformation is a field redefinition at each point and leaves it unchanged, and the integral over a region with a fixed metric is a scalar because the measure is invariant. The display is written after the gauge is fixed, in unitary gauge, so its gauge invariance is not manifest — it is one representative of the scalar and not the scalar itself, and its Goldstone fields have been eaten. The two statements agree because the physical content is the orbit: the unfixed density is constant along it, and the unitary-gauge density is one point of it, written once. The region and the boundary data are held fixed while the orbit is counted once, which is the same statement that Faddeev and Popov make with a fixing and a determinant. **Global symmetries integrate the same way**: a total derivative of a current integrates to a surface term, and that is Noether's theorem read as a statement about the action.

## Five Checks

**1. The block check.** Five blocks in the density, five block actions in the integral. The sum is finite and each block is separately integrable, so the decomposition is preserved term by term. No coefficient is changed, and no block is added or removed.

**2. The dimensional check.** $[\mathcal L]=ML^{-1}T^{-2}$, $[d^{4}r_{\Phi}]=L^{4}$ and $[1/c]=TL^{-1}$, so $[S]=ML^{2}T^{-1}=\left[\frac{h}{2\pi}\right]=[h]$ and the exponent $2\pi S/h$ is a pure number. Read without the $1/c$ the integral is $ML^{3}T^{-2}$, an action times a velocity, which is an energy times a length and a mass times a velocity squared times a length. If the density had dimension three or five the check would fail and the theory would not be renormalisable at dimension four.

**3. The invariance check.** The density before a gauge is fixed is a gauge scalar: a gauge transformation is a field redefinition at each point and leaves it unchanged, and the integral over a region with a fixed metric is a scalar because the measure is invariant. The display is written after the gauge is fixed, in unitary gauge, so its gauge invariance is not manifest — it is one representative of the scalar and not the scalar itself. **Global symmetries integrate the same way**: a total derivative of a current integrates to a surface term, and that is Noether's theorem read as a statement about the action.

**4. The boundary check.** Two densities that differ by $\sum_{\mu}\varepsilon_{\mu}\frac{\partial V_\mu}{\partial r_{\mu}}$ have the same equations of motion and different actions on a bounded region. So the action is the object that carries the boundary data, and the density is not. The theta angle is the case where the difference is a parameter rather than a nuisance.

**5. The reproduction check.** The action reproduces the density's own physics: the five blocks integrate to the Standard Model action whose vertices are those of the density, whose parameters are the nineteen, and whose zeroth-order term in the constant of action is the classical theory. The loop terms are the corrections, and they are ordered by the same unit that $S$ is measured in.

## Summary

**The answer, once more.**

$$
S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\,\mathcal L,
\qquad
[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h],
\qquad
[\mathcal L]=ML^{-1}T^{-2},\quad[d^{4}r_{\Phi}]=L^{4},\quad[1/c]=TL^{-1},\quad ML^{-1}T^{-2}\cdot L^{3}T=ML^{2}T^{-1}.
$$

The density is the integrand and the action is the integral, and the difference is exactly the density times a four-volume, divided by $c$, over one region. The blocks belong to the density: $\mathcal L_1$, $\mathcal L_{1/2}$, $\mathcal L_0$, $\mathcal L_{1/2\otimes0}$ and $\mathcal L_{1,\mathrm{top}}$. **The dimension belongs to the action**: it is the unit in which $h$ is quoted, the exponent of the path integral is $2\pi S/h$, and the classical limit is $\delta S=0$. What the integral adds is a functional, a variational principle, a phase and a boundary; what it does not add is a block. The tower above dimension four adds integrals of operators of dimension $d$ with coefficients of dimension $4-d$, so it changes the value of the action and leaves its dimension alone; the vacuum angle adds no local block and changes the action by $\frac{h}{2\pi}\theta_{\mathrm{QCD}}n$; and the zero of the action is fixed by no density term at all.

**Read without the $1/c$.** The integral itself, $\int d^{4}r_{\Phi}\,\mathcal L=c\,S$, then carries $ML^{3}T^{-2}$: an action times a velocity, an energy times a length, a mass times a velocity squared times a length. The $1/c$ is what buys the missing time, and it is the only thing between a joule-metre and a joule-second.

**One sentence.** The Standard Model's content is the five-block density, and the Standard Model's physics is the action — the same five blocks, raised to a phase by one integration.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S$ | the action, $\frac{1}{c}$ times the integral of the density over a region $\Omega$ |
| $S_{\mathrm{SM}}$ | the action of the dimension-four truncation, in unitary gauge |
| $S_{\mathrm{SMEFT}}$ | the effective action, the integral of the density plus the tower |
| $S_i$ | the action of block $i$, $\frac{1}{c}\int d^{4}r_{\Phi}\,\mathcal L_i$ |
| $\tilde{Ξ}$ | the generic field, the algebra-valued configuration the action is evaluated on; $S[\tilde{Ξ}]$ is the functional |
| $\mathcal L_{\mathrm{SM}}^{(4)}$ | the broken-phase density, dimension $ML^{-1}T^{-2}$ |
| $d^{4}r_{\Phi}$ | the measure read on the material sector, $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$, the four coordinates of $\tilde R_\Phi$, dimension $L^{4}$; the action carries $1/c$ beside it, and $d^{4}r_{\Phi}/c$ is the four-volume of dimension $L^{3}T$ |
| $\int d^{4}r_{\Phi}\,\mathcal L$ | the integral before the $1/c$, equal to $c\,S$; dimension $ML^{3}T^{-2}$, an action times a velocity, an energy times a length, a mass times a velocity squared times a length |
| $\tilde R_\Phi$ | the material four-position, $i r'_{t}\,e_t+\vec r_\Phi$, four lengths; $r'_{t}=c\,t'$ is the temporal coordinate |
| $r$ | the point the fields are read at, the four material coordinates the measure integrates; the label of a density $\mathcal L(r)$ and of a functional derivative |
| $\frac{\partial f}{\partial r_{\mu}}$ | the derivative of $f$ against the material coordinate $\mu$ names, $r'_{t}$ or $r_{x},r_{y},r_{z}$; the index stands on $r$ and never on the $\partial$, $r_{t}$ is the length $r'_{t}$, and no compact $\partial_{\mu}$ is written |
| $\delta_{\mu\nu}$, $\varepsilon_{\mathrm{sgn}}$ | the unit metric, $(1,1,1,1)$, which raises nothing; and the plain weight, $(1,-1,-1,-1)$, a sign vector of the product that rides on a contraction |
| $c$ | the local speed of light, $TL^{-1}$; the conversion between $r'_{t}$ and $t'$, and the factor in front of the integral |
| $\Omega$, $\partial\Omega$ | the integration region and its boundary |
| $\theta_{\mathrm{QCD}}$ | the vacuum angle, a parameter outside the five blocks |
| $n$ | the instanton number, the integer that counts quanta of action in the integral of the topological density, $\frac{1}{c}\int d^{4}r_{\Phi}\,\frac{g_s^{2}}{32\pi^{2}}\sum\varepsilon_{\mathrm{sgn}}\varepsilon_{\mathrm{sgn}} G\tilde G=\frac{h}{2\pi}n$ |
| $\Gamma$ | the effective action, $S+\frac{h}{2\pi}\Gamma_1+\cdots$ |
| $h$, $\frac{h}{2\pi}$ | the constants of action, $ML^{2}T^{-1}$ each; $[S]=\left[\frac{h}{2\pi}\right]=[h]$; neither is set to one and neither is given a private name |
| $\mu_0=1/(\epsilon_0c^{2})$, $\epsilon_0$ | the SI constants of the field; the connection of the display is $A^{\mathrm{SI}}/\sqrt{\mu_0}$, so the $c$ of the curvature term stands in $\mu_0$ |
| $\nu_m=mc/h$ | the wave number a quadratic term carries, $L^{-1}$; the inverse Compton length, and never the mass itself |
| $g$ | a coupling of the display, $M^{-1/2}L^{-3/2}T$; $g\sqrt{\frac{h}{2\pi}c}$ is the dimensionless coupling |

## Further Reading

- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) — the integrand, written as five blocks.
- [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) — the measure with $\sqrt{|g|}$, and what the frame does to the ledger.
- [The Exact Gravitational Action: The Functional, the Boundary Term and the Variation](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) — the case where the boundary term is not optional.
- [The Large-Coupling Corner](../articles_internal/archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html) — the instanton weight $e^{i\theta_{\mathrm{QCD}}n}$ and the non-perturbative corner.
- [What the List Omits: Ghosts, the Theta Term, Neutrino Mass and Gravity](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) — why the angle is a parameter and not a block.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) — the tower, and why the truncation comes first.
- [The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case](the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) — the same construction above $M_{\mathrm{VR}}$.
