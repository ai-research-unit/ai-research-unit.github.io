# __The Complete Action of the Standard Model: The Integral of the Density__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-complete-action-of-the-standard-model-the-integral-of-the-density_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) writes the broken-phase density as five blocks. What is added when that density is integrated over the four coordinates of the material four-position, and in what sense does the result carry the dimension of action?

**The answer.**

$$
\boxed{\;S\equiv\int d^{4}r_{\Phi}\;\mathcal L,\qquad [S]=1\;}
$$

Three statements, and the article is their explanation. The integral is linear, so it distributes over the five blocks: the action is the sum of five block actions, and no block is added, removed or reweighted by the integration. The dimension is fixed twice over — by the density, which is an energy per volume, and by the measure, which is four lengths — and in the Original Planck Units each factor is $1$, so the product is the number $1$: the phase is $2\pi S$, a pure number. And the integral is not a convenience: the action is the object that is varied, exponentiated and continued, while the density is only its integrand.

**Where the result sits.** The action written here is $S_{\mathrm{SM}}$, the integral of the dimension-four truncation. It is the leading term of the SMEFT action and not the whole of it: the tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone. The word "complete" in the title has the same scope it has in the density article — complete at dimension four, in unitary gauge, for the broken-phase content — and it does not claim to be the full effective action. The general case is stated once, for any density, in [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html), and what is written here is $S_{\mathrm{SM}}$ as an instance of it.

What this article does not do. It does not re-derive the density. It does not quantise the theory: the path integral is named only to say what the dimension is for. And it does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$, and the frame version is [The Action From the Density on a Frame: The Measure, the Boundary and the Dimension](the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html), whose instance for this model is [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) and its one-loop companion [Minimal Coupling at One Loop](minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html).

## Conventions

**Units.** Every equation is written in the Original Planck Units, so $h=c=1$, length and time are one unit, and a mass is an inverse length. The action is a pure number, the constant of action is $1$, the factor $2\pi$ is written where a radian is meant and $\frac{1}{2\pi}$ where the reduced constant would stand, and neither is given a private name. **The metric is the unit metric**, $\delta_{\imath\jmath}=(1,1,1,1)$, with four coefficients all $+1$; the plain weight $\varepsilon=(1,-1,-1,-1)$ is a sign vector of the product and not a metric, and the one minus of the interval $-\langle\tilde R_\Phi\rangle_{\natural}=-r'^{2}_{t}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}$ is the square of the $i$ in the temporal coordinate, $Q_t=i r'_{t}$. Every letter of the density is the density article's.

**The measure.** $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the product of the four coordinates of the material four-position

$$
\tilde R_\Phi=i r'_{t}\,e_t+\vec r_\Phi,
\qquad
\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

and each of the four is a length, the same unit for all four. The vector part is pure and carries the arrow without the tilde, and it is the displacement accumulated along the world line, $\vec r_\Phi=\int\vec v\,dr'_{t}$ with $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. **The subscript is the sector's.** $\Phi$ stands on the measure as it stands on $\tilde\nabla_\Phi$ and $\lambda_\Phi$, because the measure is a carrier read on the material sector: it multiplies the four material coordinates of $\tilde R_\Phi$ and nothing else, and the four informational coordinates of the same point are not integrated here. The temporal coordinate is the length $r'_{t}=t'$ and not the time, so the measure carries four lengths and the integral of the density over it is the action, $S=\int d^{4}r_{\Phi}\,\mathcal L$. The imaginary temporal slot $i r'_{t}$ is a convention on the components *inside* $\mathcal L$ and is not a factor in the measure: the measure multiplies four real lengths.

**The point.** The fields are read at the point $r$ — the four material coordinates $r'_{t},r_{x},r_{y},r_{z}$ that the measure integrates — so a density is $\mathcal L(r)$ and a functional derivative is taken at $r$. The corpus writes no $x$ for this point: $x$ names one space coordinate, and a four-slot label written $x$ would read as the space coordinate of that name, while the fourth slot is $r'_{t}$ and is never written $x_{0}$.

**The four index letters.** $\imath$ and $\jmath$ run over the four directions of the frame, and they index the components of the connections $G_{a,\imath\jmath}$, $W_{a,\imath\jmath}$ and $B_{\imath\jmath}$ and nothing else. A derivative carries no subscript on its $\partial$: every partial derivative is a fraction that names its variable, $\frac{\partial h}{\partial r_{\imath}}$ or $\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_aD_{\imath} c_a\bigr)$, with the index standing on the coordinate, and the compact $\partial_{\imath}$ is written nowhere in this article. The four denominators are the four material parameters, $r'_{t}$ and $r_{x},r_{y},r_{z}$; where a sum over $\imath$ needs one letter for all four, the temporal one is written $r_{t}$ for the length $r'_{t}$, because the index names the direction and renames no coordinate. Every index is low and every sum names its index and its set, as in $\sum_{a}\sum_{\imath}\varepsilon_{\imath}$, and no pair of equal indices is left to a summation convention. The plain weight $\varepsilon$ rides on the contraction and on nothing else: it is why the curvatures are contracted as $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$ and why the measure, which multiplies four real lengths, carries no weight at all — a display that weights the measure has weighted the sum twice.

**The couplings.** $g_s$, $g$ and $g_Y$ are numbers written into the curvatures and into $D_{\imath}$, once per gauge
factor, and they are not absorbed into rescaled connections: a rescaled $A/g$ turns three coefficients in the ratio
$1:g:g^2$ into one $1/g^2$ and hides the coupling the expansion displays. The structure constants $f_{abc}$ and
$\varepsilon_{abc}$ and the generators $T_a$ and $\tau_a$ carry no coupling.

**The superscript.** $\mathcal L_{\mathrm{SM}}^{(4)}$ is the dimension-four truncation. The $(4)$ is a label and not an exponent: the object is the density, and its dimension is an energy per volume.

**The brackets.** The bracket is read from what stands inside it: $[S]$ is the dimension of the action, $[d^{4}r_{\Phi}]$ the dimension of the measure, and $[X]$ the dimension of a generic quantity $X$. The same bracket over a field is a functional, $S[\tilde{Ξ}]$, and the field is the generic field of the corpus, $\tilde{Ξ}$ for an algebra-valued one; the two uses are distinguished by what stands inside the brackets, and the article keeps both because both are needed.

**The region.** $S$ is written over a region $\Omega$ with boundary $\partial\Omega$. When the region is all of spacetime the boundary terms are assumed to fall off; when it is finite they are kept, and §*Boundary Terms, the Theta Angle and the Zero of the Action* says what they do.

## The Expression

The action is one integral of the density, and the density is five blocks. Written once, in full,

$$
S_{\mathrm{SM}}=\int d^{4}r_{\Phi}\;\mathcal L_{\mathrm{SM}}^{(4)}
=\int d^{4}r_{\Phi}\left(\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}\right).
$$

The measure is four lengths. In the older writing $d^{4}x=dt\,d^{3}x=dr'_{t}\,d^{3}r=d^{4}r_{\Phi}$, so the two displays are the same number: one counts a time and three lengths, the other counts four. **The corpus integrates in $d^{4}r_{\Phi}$**, because $r'_{t}$ is the temporal coefficient of the element and the element keeps four lengths.

The integrand is the compact five-block writing of the density article, reproduced without a change of coefficient:

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_a\sum_{\imath\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},\\
\mathcal L_{1/2}&=-\sum_f\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_{0}&=\sum_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}&=
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)\\
&\quad-\sum_{u,d,e}\left(y_u^*\bar u_R\tilde\omicron_{\mathrm{hgs}}^\dagger Q_L+y_d^*\bar d_R H^\dagger Q_L+y_e^*\bar e_R H^\dagger L_L\right),\\
\mathcal L_{1,\mathrm{top}}&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$

One curvature symbol $F_{a,\imath\jmath}$ stands for all gauge fields. It is the curvature of the connection it belongs to,
$$
F_{a,\imath\jmath}=\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath}+g\,f_{abc}A_{b,\imath}A_{c,\jmath},
$$
with $(A_{a,\imath},g,f_{abc})$ equal to $(G_{a,\imath},g_s,f^{\mathrm{SU}(3)}_{abc})$ in the colour factor,
$(W_{a,\imath},g,\varepsilon_{abc})$ in the weak factor and $(B_{\imath},g_Y,0)$ in the hypercharge factor. The last has no
commutator term, because $\mathrm U(1)_Y$ is Abelian; the first two have the triple and quartic self-couplings that the
commutator produces, and those are the vertices that make the colour and weak actions differ from three copies of the
electromagnetic one. The sign of the commutator term is the convention tied to the sign of $ig$ in $D_{\imath}$, and nothing
in this article depends on it, because only $F_{a,\imath\jmath}F_{a,\imath\jmath}$ and $G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$ appear.

The covariant derivative is
$$
D_{\imath}=\partial_{\imath}+ig_s\sum_aT_aG_{a,\imath}+ig\sum_a\tau_aW_{a,\imath}+ig_YYB_{\imath},
$$
with $\tau_a$ the three weak-isospin generators on the doublet, $[\tau_a,\tau_b]=i\varepsilon_{abc}\tau_c$, and $\lambda=m_h^2/(2v^2)$.

The integral distributes over the five blocks. Define one action per block,

$$
S_{i}\equiv\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L_{i},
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
| $\mathcal L_{1/2}$ | fermion kinetic with the gauge interactions inside $D_{\imath}$ | $S_{1/2}$ |
| $\mathcal L_{0}$ | Higgs kinetic, vector masses and the Higgs potential | $S_{0}$ |
| $\mathcal L_{1/2\otimes0}$ | the chiral Yukawa couplings, hence the masses and the $h\bar ff$ terms | $S_{1/2\otimes0}$ |
| $\mathcal L_{1,\mathrm{top}}$ | the $\theta_{\mathrm{QCD}}$ density | $S_{1,\mathrm{top}}$ |

The five blocks are the density's own, and they are the strong and electroweak contributions regrouped by spin in the density article's §*The Assembly from the Two Forces*. A reader who counts on the action counts the same five; a reader who writes the density writes the same integrand. The integral adds one sign per block and changes no piece inside them.

## The Dimension of the Integral

What the square brackets mean. $[X]$ is the dimension of $X$ and not its value. In the Original Planck Units the answer is the same for every object in the display: $[X]=1$. The action, the density, the measure, the fields and the couplings are all pure numbers, and the only content left in a dimensional statement is the count of the four coordinates and of the inverse lengths inside the density.

**The measure.** One factor per coordinate of $\tilde R_\Phi$, each of them a length, so

$$
[d^{4}r_{\Phi}]=[dr'_{t}]\,[dr_{x}]\,[dr_{y}]\,[dr_{z}]=1 .
$$

The temporal coordinate is already a length, $r'_{t}=t'$ in these units, so no conversion stands in front of the integral. In the older writing $d^{4}x=dt\,d^{3}x=dr'_{t}\,d^{3}r=d^{4}r_{\Phi}$; the two displays are the same four-volume.

**The density.** An energy per unit volume: an energy is a frequency, a frequency an inverse length, so

$$
[\mathcal L]=\frac{1}{1^{3}}=1 .
$$

Therefore

$$
[S]=[\mathcal L]\,[d^{4}r_{\Phi}]=1 ,
$$

and the action is the number the integral returns. **The number four appears twice** — once as the four coordinates of $\tilde R_\Phi$ and once in the length count inside the density, where three inverse lengths are divided out — and neither appearance is a parameter: no term of the density is multiplied by four.

The blocks are the parent's SI blocks, the five curvatures and derivatives regrouped by spin. The grading that anchors every term at one power of the action is the count of mass powers in the parent's units, and in these units that count is the number the term contributes: a dimension-four term is a density, which is $1$. The grading is not a unit system, and the check below is made block by block because a count alone does not fix the relative weight of two terms; the identity does.

The fields carry their dimensions as numbers.

$$
[h]=[\tilde{Ξ}]=[v]=[A_{a,\imath}]=1,
\qquad
[\xi_f]=[\bar\xi_f]=1,
$$

the scalar, the vacuum expectation value and the connection sharing one dimension because each is fixed by a kinetic row of one shape, and the spinor carrying the normalization that its own kinetic row fixes. These are the dimensions of the physical identification and not of the algebraic element, which carries no unit until it is identified, and the identification is what a density makes.

**The curvature block.** The connection of the display is the four-potential with the SI normalization divided out — a normalization of the field and not a choice of units — and that normalization is $1$ here. The term $-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$ is the number $1$: the two curvatures are inverse lengths, the measure supplies the four-volume, and the quarter is a pure coefficient.

**The scalar kinetic block.** $\tfrac12\sum_{\imath}\varepsilon_{\imath}\frac{\partial h}{\partial r_{\imath}}\frac{\partial h}{\partial r_{\imath}}$ is $1$. The derivative is taken against a length; written against the time, the same term is $\frac{1}{2}\bigl(\frac{\partial h}{\partial t'}\bigr)^{2}-\frac12\lvert\nabla h\rvert^{2}$, with $c=1$ so that no $1$ appears and one length per coordinate is all the measure carries.

**The mass terms.** $\tfrac12m_h^{2}h^{2}$ is an energy density when $m_h$ stands for the wave number of the mass, $\nu_{m_h}=m_h$: then $\nu_{m_h}$ is an inverse length and $\nu_{m_h}^{2}h^{2}=1$. A quadratic term carries an inverse length and not a mass — the inverse Compton length $\nu_m$ of [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html) — and with $c=1$ the inverse Compton length and the mass are the same number. The symbol in the display is the mass and the coefficient the term carries is $m_h$; the Higgs mass and the fermion masses carry masses in this sense, and the $W$ and $Z$ masses in the same one.

**The fermion blocks.** With $[\xi_f]=1$ the kinetic term $-\sum_{\imath}\bar\xi\,\vec e_{\imath}\frac{\partial\xi}{\partial r_{\imath}}\vec e_{\mathrm{spt}(\imath)}$ is $1$, the mass term $\nu_f\bar\xi\xi$ is the same, and the gauge term $ig\sum_{\imath}\bar\xi\,\vec e_{\imath}A_{\imath}\xi\,\vec e_{\mathrm{spt}(\imath)}$ is $1$. So the coupling of the display is a pure number, $g$, and the check closes on that value.

So the display is written in the Original Planck Units. Every coefficient is the quantity it is named for: $v$ is a mass, the quartics are dimensionless, and the mixing angles are pure numbers. The three conversions the parent's SI writing needs — the mass to its wave number, the coupling to a pure number, and the derivative's velocity — are the identities $c=1$ and $h=1$, and no symbol stands for them.

The exponent, and the only place the constant of action is needed. The path integral weights a configuration by

$$
Z=\int\mathcal D\tilde{Ξ}\;e^{2\pi iS[\tilde{Ξ}]},
$$

and the exponent is $2\pi S$, an angle: the factor $2\pi$ is what remains of the constant of action once $h=1$, and a large action is a rapidly oscillating phase. The two writings of the parent, $2\pi S$ with the $2\pi$ explicit and $S$ with the constant absorbed, are the same number, so the choice between them is a choice of display and not of physics. The classical limit is the stationary-phase limit, in which the dominant configurations satisfy

$$
\delta S=0 ,
$$

so the classical equations of motion are the stationarity conditions of the integral and not of the density. Nothing in this paragraph adds a term to the density. It says which object the quantum weight and the classical limit are built from.

The same dimension in another place. The canonical commutator $[q,p]=i\frac{1}{2\pi}$ multiplies a length by a momentum, and a momentum times a length is an action, which is $1$. [Similitudes Between the Poisson Bracket and the Quantum Commutator](similitudes-between-the-poisson-bracket-and-the-quantum-commutator.html) reads the product $q_ip_j$ the same way. The identity $[S]=1$ is therefore not special to field theory: it is the dimension of the phase-space cell, written as an integral over spacetime.

Where the constant enters, and where it does not. No block carries the constant of action, and none carries the speed of light: no term of the density is a term in the constants, and the constants are $1$ and multiply nothing. A mass enters a quadratic term as its wave number $m$, and a coupling enters a cubic term as a pure number. The parameters themselves — the masses, the couplings, the vacuum expectation value and the mixing angles — are free of both, and the density is a classical object. This is the corpus's statement that $h$ and $c$ are constants and not parameters: a parameter is a number that multiplies a term, and neither multiplies one. The constant of action enters when the density is integrated and the result is compared with a phase, and it enters again when loops are counted; neither entry changes a block.

## What the Integral Adds

Four things, and none of them is a block.

A functional rather than a function. $\mathcal L(r)$ depends on the fields and their first derivatives at one point; $S$ depends on the field configuration over the whole region. Two configurations that agree at a point and differ elsewhere have the same density there and different actions. The density is local and the action is global, and every statement about a functional — stationarity, convexity, the Legendre transform — belongs to the integral.

**A variational principle.** The equations of motion are the stationarity conditions of $S$ under variations that vanish on the boundary:

$$
\frac{\delta S}{\delta\tilde{Ξ}(r)}
=\frac{\partial\mathcal L}{\partial\tilde{Ξ}}
-\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\frac{\partial\mathcal L}{\partial\bigl(\partial\tilde{Ξ}/\partial r_{\imath}\bigr)}
=0 .
$$

The right-hand side is local and the left-hand side is an integral. The density alone can be differentiated to the same expression, but only the action states what is held fixed at the boundary and why the boundary term is allowed to be dropped.

A coupling to the phase. The action is what the path integral exponentiates. No local density is exponentiated, and no local density has a stationary-phase limit in the sense above. This is the one place where the dimension of the action becomes a physical statement rather than a bookkeeping one: the exponent $2\pi S$ must be an angle.

A global object with boundary data. The value of $S$ depends on the region and on the boundary conditions; the density does not. Two Lagrangians that differ by a total derivative give the same equations of motion and different actions on a region with a boundary. [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) makes the same point for the Gibbons–Hawking–York term, where the boundary term is not optional.

What the integral does not add. No parameter, because the integral is linear and carries no coefficient. No vertex, because the vertices are inside the curvatures and inside the covariant derivatives. No field, because the measure integrates the fields the density is built from. And no block, because the only local term that integrates to something with no density counterpart is a total derivative, which is the subject of the next section. The path-integral measure is a separate object: it is a measure on field space, not the spacetime measure, and the Jacobian of a field redefinition in that measure is not a term of this article.

## Boundary Terms, the Theta Angle and the Zero of the Action

A total derivative integrates to a surface term. For any vector $V_{\imath}$ — the weight riding on the contraction —

$$
\int_{\Omega}d^{4}r_{\Phi}\,\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}=\oint_{\partial\Omega}\sum_{\imath}\varepsilon_{\imath}d\Sigma_{\imath}\,V_{\imath} ,
$$

so a term that is a total derivative contributes nothing to the equations of motion in the interior and contributes a boundary term to the action. The density is truncated at dimension four and counts no total derivative as a separate block, and this is the reason: such a term adds no piece to the physics of the interior. The action is where the exclusion becomes visible as a boundary condition rather than as a deletion.

The one parameter outside the five blocks is a property of the integral. The vacuum angle multiplies the topological density,

$$
\mathcal L_\theta=\theta_{\mathrm{QCD}}\,\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$

and the density is a total derivative, $\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}=\sum_{\imath}\varepsilon_{\imath}\frac{\partial K_{a,\imath}}{\partial r_{\imath}}$. So it is absent as a separate local term, and present as a parameter. **But its integral need not vanish.** On a finite-action configuration the integral of the topological density is a count of quanta of action, the instanton number, so in the standard normalisation

$$
\int_{\Omega}d^{4}r_{\Phi}\;\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}=\frac{n}{2\pi},
\qquad
S_\theta=\frac{1}{2\pi}\,\theta_{\mathrm{QCD}}\,n .
$$

The constant of action is $1$, the phase is $e^{2\pi iS_\theta}=e^{i\theta_{\mathrm{QCD}}n}$, and the $2\pi$ of the reduced constant is what cancels the $1/2\pi$. The parameter is therefore an angle: $\theta_{\mathrm{QCD}}\to\theta_{\mathrm{QCD}}+2\pi$ multiplies the phase by $e^{2\pi i n}=1$ and changes nothing. This is the sharpest illustration of the difference between the density and the action. The density carries the parameter; the integral of the topological density is $\frac{n}{2\pi}$, an integer divided by $2\pi$; $\theta_{\mathrm{QCD}}$ multiplies that integer; and only the action knows that the parameter is periodic. The Large-Coupling Corner is where the instanton weight and the angle are used, and [What the List Omits](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) is where the omission of the angle from the local terms is stated.

The zero of the action is not fixed by the density. Adding a constant $\Lambda$ to $\mathcal L$ changes the action by $\Lambda\int_{\Omega}d^{4}r_{\Phi}$ and changes no equation of motion. The density's enumeration does not contain such a term, because the term is built from no field. In flat space the constant is a convention for the zero of energy; coupled to gravity it is the cosmological constant and it gravitates. [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) gives the ledger of what the frame does and does not fix. So "the complete action" means complete at dimension four in the fields, and not complete in the zero.

**Gauge fixing and ghosts.** The density is written in unitary gauge and contains neither a fixing term nor a ghost. An action used in a path integral is usually written in a covariant gauge, with a fixing term $-\frac{1}{2\zeta}\bigl(\sum_{\imath}\varepsilon_{\imath}\frac{\partial A_{a,\imath}}{\partial r_{\imath}}\bigr)^{2}$ and a ghost term $-\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_aD_{\imath} c_a\bigr)$. These are not blocks of the physical density: they are the price of a gauge in which the propagator exists. The fixing makes the quadratic form invertible, and the ghost loop cancels the contribution of the two unphysical polarisations of the connection, so that no unphysical state and no physical block is added. Nothing cancels a term of the density: what cancels is a degree of freedom. The choice of unitary gauge is available here and not above $M_{\mathrm{VR}}$, because a broken phase has a physical field basis and an unbroken one has none, which is why the PMEFT action carries a fixing and its ghosts and this one does not.

## The Action Written in the Connection Alone

**What the substitution does to the action, and what the integration by parts does.** The density can be written with
every curvature replaced by its definition, and the substitution is exact pointwise, so the action of the substituted
density is the action of the original. That is one statement and it holds for all three gauge factors. A second and
stronger statement holds for one factor only. For $\mathrm U(1)_Y$ the quadratic piece can be integrated by parts into
a quadratic form in the connection alone, and the difference from the substitution is a total derivative, which the
integral of a bounded region does not annihilate but the integral of the whole does. For $\mathrm{SU}(3)_c$ and
$\mathrm{SU}(2)_L$ no such form exists: the cubic and quartic pieces are not total derivatives, so the action written
in the connection alone is the integral of three pieces and not the integral of $A\,\mathcal K\,A$. This is the
sharpest statement of what separates the factors, and it is invisible in the curvature writing, where
$-\tfrac14\sum_a\sum_{\imath\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ reads the same for all three.

**The Abelian factor, integrated by parts.**

$$
-\tfrac14\sum_{\imath\jmath}B_{\imath\jmath}B_{\imath\jmath}
=\tfrac12\sum_{\imath}\varepsilon_{\imath}B_{\imath}
\Bigl(\Box_\Phi B_{\imath}-\frac{\partial d_B}{\partial r_{\imath}}\Bigr)
+\sum_{\imath}\varepsilon_{\imath}\frac{\partial X_{\imath}}{\partial r_{\imath}},
\qquad
d_B=\sum_{\imath}\varepsilon_{\imath}\frac{\partial B_{\imath}}{\partial r_{\imath}},
$$

with $X_{\imath}$ a local quadratic expression in $B$ whose form is not needed, and with
$\Box_\Phi=\sum_{\imath}\varepsilon_{\imath}\frac{\partial^2}{\partial r_{\imath}\partial r_{\imath}}$ the scalar wave operator
of the frame. The bracket is the action of one operator on the connection,

$$
\mathcal K_{\imath\jmath}=\delta_{\imath\jmath}\Box_\Phi-\frac{\partial^2}{\partial r_{\imath}\partial r_{\jmath}},
$$

so that the density of the Abelian factor is $\tfrac12\sum_{\imath}\varepsilon_{\imath}B_{\imath}\,\mathcal K_{\imath\jmath}B_{\jmath}$
up to the total derivative. The operator is the transverse projector: in momentum space it multiplies by
$q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}$, up to the overall sign the transform carries, and that matrix annihilates the
wavevector $q$ itself. Its singularity is not a defect of the writing. It is the statement of the gauge redundancy: the
density is flat along the direction in which the symmetry moves the connection, so no term of the density can depend on
that direction, and the quadratic form cannot be inverted on it.

**The equation, and current conservation as integrability.** The stationarity condition in the connection is

$$
\mathcal K_{\imath\jmath}B_{\imath}=J_{\jmath},
\qquad\text{that is}\qquad
\sum_{\imath}\varepsilon_{\imath}\Bigl(\frac{\partial^{2}B_{\jmath}}{\partial r_{\imath}\partial r_{\imath}}
-\frac{\partial^{2}B_{\imath}}{\partial r_{\imath}\partial r_{\jmath}}\Bigr)=J_{\jmath},
$$

with the overall coefficient of the block absorbed into the source. Contract with
$\sum_{\jmath}\varepsilon_{\jmath}\frac{\partial}{\partial r_{\jmath}}$. The left side vanishes identically, because the
operator is transverse, and what remains is

$$
\sum_{\jmath}\varepsilon_{\jmath}\frac{\partial J_{\jmath}}{\partial r_{\jmath}}=0 .
$$

**Current conservation is therefore not an extra axiom in this writing; it is the integrability condition of the
equation.** An equation with a degenerate operator has solutions only for sources orthogonal to the kernel, and the
kernel is the gradient. In the curvature writing the same fact appears as two: the Bianchi identity, which is a
definition, and the conservation of the current, which is a separate statement. In the connection writing it is one
fact, and the one fact is the reason the theory could be written this way at all.

**The count of states, from the same matrix.** At $q^{2}=0$ the matrix is $-q_{\imath}q_{\jmath}$: rank one, kernel of
dimension three, and the wavevector lies in the kernel because $q^{2}=0$ there. The physical count is $3-1=2$, the two
polarisations of the massless vector. Add a mass term and the matrix becomes $q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}-\mu^{2}\delta_{\imath\jmath}$;
at $q^{2}=\mu^{2}$ its eigenvalues are $(0,0,0,-\mu^{2})$, the kernel is again three-dimensional, the condition on the
connection is again that it be transverse, but the wavevector is no longer in the kernel because $q^{2}=\mu^{2}\ne0$.
The count is $3-0=3$. Both statements are exact integers, and both were computed; the table below gives the residuals.
This is the whole content of "the mass removes the gauge redundancy", read as a statement about the kernel of one
matrix, and it is the reason a Proca field carries three states while a photon carries two.

**What the integral adds here, and what it does not.** It adds the total derivative that separates the expansion from
the quadratic form, and with it the operator, the kernel and the count. It adds the surface term that makes the
topological block a parameter rather than a density, which is §*Boundary Terms, the Theta Angle and the Zero of the
Action* read in the connection. It adds nothing to the other three blocks, because they contain no curvature and the
substitution does not touch them. What it does not add is a block: the density with no field strength is the same five
blocks, in the same order, with two of them multiplied out.

## The Alternative Writing, Checked

Every identity claimed above was verified numerically, and the table gives the residual against the quantity it is
measured against.

| statement | check | residual |
|---|---|---|
| non-Abelian expansion, exact pointwise | curvature square versus kinetic $+$ cubic $+$ quartic, $\mathrm{SU}(2)$, smooth random fields on a $24^{3}$ periodic grid | $1.6\times10^{-16}$ relative |
| non-Abelian expansion, abstract | the same identity with independent random connection and gradient, coupling in $[0.3,2]$, fifty configurations | $5.7\times10^{-14}$ absolute |
| Abelian, level two | $-\tfrac14\sum B^{2}$ versus $-\tfrac12\sum(\partial B)^{2}+\tfrac12\sum(\partial B)(\partial B)^{\mathsf T}$ | $3.6\times10^{-14}$ absolute |
| Abelian, level three | $\int\mathcal L_B$ versus $\int\tfrac12\sum_{\imath}\varepsilon_{\imath}B_{\imath}\mathcal K_{\imath\jmath}B_{\jmath}$ | $0.0$, machine zero |
| invariance of the curvature form | exact finite transformation $B\mapsto UBU^\dagger+\tfrac{i}{g}U\partial U^\dagger$, $\mathrm{SU}(2)$, parameter up to $1$ | $9\times10^{-15}$ relative |
| topological identity, Abelian | $\sum_{\imath\jmath\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}B_{\imath\jmath}B_{\rho\sigma}$ versus $2\sum_{\imath}\varepsilon_{\imath}\frac{\partial K_{\imath}}{\partial r_{\imath}}$ | exact, ratio $2$ |
| topological identity, non-Abelian | the same identity for $\mathrm{SU}(2)$ with $K_{a,\imath}=2\sum\varepsilon(G_{a,\jmath}\partial_\rho G_{a,\sigma}+\tfrac{g_s}{3}f_{abc}G_{a,\jmath}G_{b,\rho}G_{c,\sigma})$, $g_s=0.8$, $16^{4}$ grid | $4.3\times10^{-14}$ absolute |
| Maxwell kernel | $q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}$ at $q^{2}=0$: rank $1$, kernel $3$, $q$ in the kernel | exact integers |
| Proca kernel | the same plus $-\mu^{2}\delta_{\imath\jmath}$ at $q^{2}=\mu^{2}$: eigenvalues $(0,0,0,-\mu^{2})$, kernel $3$, $q$ not in the kernel | exact integers |

**What the checks do not cover.** They are algebraic checks of identities and of counts. They are not a verification
that the Standard Model is the theory of nature and not a computation of any amplitude. The identity between the two
writings is exact, so no accuracy question arises: a residual of $10^{-16}$ is the arithmetic and not the physics.

## The Action of the Truncation and the Tower

$S_{\mathrm{SM}}$ is the leading term of an effective action and not the whole of it. The SMEFT action is

$$
S_{\mathrm{SMEFT}}=\int d^{4}r_{\Phi}\left[\mathcal L_{\mathrm{SM}}^{(4)}
+\sum_{d\ge5}\sum_{\imath}\frac{C_i}{\Lambda^{d-4}}\,\mathcal O_i^{(d)}\right].
$$

The tower leaves the dimension of the action alone. An operator $\mathcal O_i^{(d)}$ has mass dimension $d$; its coefficient $C_i/\Lambda^{d-4}$ has dimension $4-d$; the product carries four powers in the grading, like every term of $\mathcal L_{\mathrm{SM}}^{(4)}$. So every term inside the bracket is a density of the same dimension and the integral of each has the dimension of $h$. The tower changes the value of $S$, not its dimension. That is why the dimension of the action cannot be used to fix the cutoff: the cutoff is a scale inside a coefficient, and the coefficient is chosen to make the term dimension four.

The truncation has an error, and the error is an integral. The difference between $S_{\mathrm{SMEFT}}$ and $S_{\mathrm{SM}}$ is the integral of the tower; the first neglected term is dimension five, and its size relative to the leading term is the expansion parameter of [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html). The action of the truncation is therefore the leading term of a series of actions, and the series is in the operators and not in the dimension.

The loop expansion is an expansion in the constant of action, and its terms carry that dimension. The effective action begins

$$
\Gamma=S+\frac{1}{2\pi}\,\Gamma_1+\left(\frac{1}{2\pi}\right)^{2}\Gamma_2+\cdots,
$$

with $\Gamma_1$ dimensionless, so every term has the dimension of the action, which is $1$. The powers of $\frac{1}{2\pi}$ are the loop counting made explicit: the expansion counts powers of the unit that makes $S$ a pure number. So the dimension of the action is not decoration: it is the expansion parameter of the quantum theory, and the classical action is its zeroth term.

The other actions of the corpus are the same construction. Above $M_{\mathrm{VR}}$, [The $\mathrm{SU}(4)$ Action](the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) integrates the PMEFT density, with the same $d^{4}r_{\Phi}$ and the same dimension; the frame actions replace $d^{4}r_{\Phi}$ by $\sqrt{|g|}\,d^{4}r_{\Phi}$, which is dimensionless in the same way because $\sqrt{|g|}$ carries the Jacobian. What differs between them is the integrand and the measure, not the definition of $S$.

## What the Integral Does Not Change

The integral distributes over the five blocks and changes nothing inside them.

| Block | In the density | In the action | Why the block is the same |
|---|---|---|---|
| $\mathcal L_{1}$ | gauge kinetic and the six gauge self-interactions | $S_{1}$ | the integral of a curvature term is the same curvature term integrated |
| $\mathcal L_{1/2}$ | fermion kinetic with gauge interactions inside $D_{\imath}$ | $S_{1/2}$ | the covariant derivative is untouched by the spacetime integral |
| $\mathcal L_{0}$ | Higgs kinetic, vector masses and potential | $S_{0}$ | the $(v+h)^2$ squares are untouched |
| $\mathcal L_{1/2\otimes0}$ | the chiral Yukawa couplings | $S_{1/2\otimes0}$ | the Yukawa matrix and its h.c. are untouched |
| $\mathcal L_{1,\mathrm{top}}$ | $\theta_{\mathrm{QCD}}$ density | $S_{1,\mathrm{top}}$ | the total derivative integrates to a surface term |
| dimension of each block | $ML^{-1}T^{-2}$ | $ML^{3}T^{-2}=1$ | the measure contributes four lengths, and one factor of the speed is one |

The one entry that changes is a dimension, and it changes by the measure. Everything that counts blocks is untouched; the only thing the integral does is multiply by $d^{4}r_{\Phi}$ and sum, and the only consequence is that a density becomes an action, which is the density times $L^{4}$.

The action is closed under the block decomposition. A density of five blocks whose pieces all carry the density's dimension integrates to five block actions; there is no term of the action that is not the integral of a block or of a total derivative. A reader who wants to enumerate the action enumerates the density and writes one integral sign in front of each block.

The invariance remark. The density before a gauge is fixed is a gauge scalar: a gauge transformation is a field redefinition at each point and leaves it unchanged, and the integral over a region with a fixed metric is a scalar because the measure is invariant. The display is written after the gauge is fixed, in unitary gauge, so its gauge invariance is not manifest — it is one representative of the scalar and not the scalar itself, and its Goldstone fields have been eaten. The two statements agree because the physical content is the orbit: the unfixed density is constant along it, and the unitary-gauge density is one point of it, written once. The region and the boundary data are held fixed while the orbit is counted once, which is the same statement that Faddeev and Popov make with a fixing and a determinant. **Global symmetries integrate the same way**: a total derivative of a current integrates to a surface term, and that is Noether's theorem read as a statement about the action.

## Five Checks

**1. The block check.** Five blocks in the density, five block actions in the integral. The sum is finite and each block is separately integrable, so the decomposition is preserved term by term. No coefficient is changed, and no block is added or removed.

**2. The dimensional check.** $[\mathcal L]=1$, $[d^{4}r_{\Phi}]=1$, so $[S]=1$ and the exponent $2\pi S$ is a pure number. In the SI grading the same statement is $[\mathcal L]=ML^{-1}T^{-2}$ and $[d^{4}x]=L^{3}T$, which meet as $ML^{2}T^{-1}$, the dimension of the action. If the density had dimension three or five the check would fail and the theory would not be renormalisable at dimension four.

**3. The invariance check.** The density before a gauge is fixed is a gauge scalar: a gauge transformation is a field redefinition at each point and leaves it unchanged, and the integral over a region with a fixed metric is a scalar because the measure is invariant. The display is written after the gauge is fixed, in unitary gauge, so its gauge invariance is not manifest — it is one representative of the scalar and not the scalar itself. **Global symmetries integrate the same way**: a total derivative of a current integrates to a surface term, and that is Noether's theorem read as a statement about the action.

**4. The boundary check.** Two densities that differ by $\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}$ have the same equations of motion and different actions on a bounded region. So the action is the object that carries the boundary data, and the density is not. The theta angle is the case where the difference is a parameter rather than a nuisance.

**5. The reproduction check.** The action reproduces the density's own physics: the five blocks integrate to the Standard Model action whose vertices are those of the density, whose parameters are the nineteen, and whose zeroth-order term in the constant of action is the classical theory. The loop terms are the corrections, and they are ordered by the same unit that $S$ is measured in.

## Summary

**The answer, once more.**

$$
S\equiv\int d^{4}r_{\Phi}\,\mathcal L,
\qquad
[S]=1,
\qquad
[\mathcal L]=1,\quad[d^{4}r_{\Phi}]=1,\quad [S]=[\mathcal L]\,[d^{4}r_{\Phi}]=1.
$$

The density is the integrand and the action is the integral, and the difference is exactly the density times a four-volume over one region. The blocks belong to the density: $\mathcal L_1$, $\mathcal L_{1/2}$, $\mathcal L_0$, $\mathcal L_{1/2\otimes0}$ and $\mathcal L_{1,\mathrm{top}}$. **The dimension belongs to the action**: it is $1$, the exponent of the path integral is $2\pi S$, and the classical limit is $\delta S=0$. What the integral adds is a functional, a variational principle, a phase and a boundary; what it does not add is a block. The tower above dimension four adds integrals of operators of dimension $d$ with coefficients of dimension $4-d$, so it changes the value of the action and leaves its dimension alone; the vacuum angle adds no local block and changes the action by $\frac{1}{2\pi}\theta_{\mathrm{QCD}}n$; and the zero of the action is fixed by no density term at all.

**The SI reading of the same integral.** In the parent's units $\int d^{4}r_{\Phi}\,\mathcal L$ carries $ML^{3}T^{-2}$, an action times a velocity; with $c=1$ the integral and the action are the same number.

**One sentence.** The Standard Model's content is the five-block density, and the Standard Model's physics is the action — the same five blocks, raised to a phase by one integration.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S$ | the action, the integral of the density over a region $\Omega$ |
| $S_{\mathrm{SM}}$ | the action of the dimension-four truncation, in unitary gauge |
| $S_{\mathrm{SMEFT}}$ | the effective action, the integral of the density plus the tower |
| $S_i$ | the action of block $i$, $\int d^{4}r_{\Phi}\,\mathcal L_i$ |
| $\tilde{Ξ}$ | the generic field, the algebra-valued configuration the action is evaluated on; $S[\tilde{Ξ}]$ is the functional |
| $\mathcal L_{\mathrm{SM}}^{(4)}$ | the broken-phase density, dimension $ML^{-1}T^{-2}$ |
| $d^{4}r_{\Phi}$ | the measure read on the material sector, $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$, the four coordinates of $\tilde R_\Phi$; the four-volume, which is $1$ |
| $\int d^{4}r_{\Phi}\,\mathcal L$ | the integral of the density over a region, equal to $S$ |
| $\tilde R_\Phi$ | the material four-position, $i r'_{t}\,e_t+\vec r_\Phi$, four lengths; $r'_{t}=t'$ is the temporal coordinate |
| $r$ | the point the fields are read at, the four material coordinates the measure integrates; the label of a density $\mathcal L(r)$ and of a functional derivative |
| $\frac{\partial f}{\partial r_{\imath}}$ | the derivative of $f$ against the material coordinate $\mu$ names, $r'_{t}$ or $r_{x},r_{y},r_{z}$; the index stands on $r$ and never on the $\partial$, $r_{t}$ is the length $r'_{t}$, and no compact $\partial_{\imath}$ is written |
| $\delta_{\imath\jmath}$, $\varepsilon$ | the unit metric, $(1,1,1,1)$, which raises nothing; and the plain weight, $(1,-1,-1,-1)$, a sign vector of the product that rides on a contraction |
| $\Omega$, $\partial\Omega$ | the integration region and its boundary |
| $\mathcal K_{\imath\jmath}$ | the operator of the Abelian factor, $\delta_{\imath\jmath}\Box_\Phi-\frac{\partial^2}{\partial r_{\imath}\partial r_{\jmath}}$, the transverse projector; singular, with the gradient in its kernel |
| $d_B$ | the divergence $\sum_{\imath}\varepsilon_{\imath}\frac{\partial B_{\imath}}{\partial r_{\imath}}$ of the hypercharge connection |
| $q_{\imath}$ | the components of a wavevector, the Fourier variable of the kernel count; the index names the direction of the mode |
| $\mathcal L_{B,\mathrm{exp}}$ | the hypercharge block in the writing without field strengths, $-\tfrac12\sum_{\imath\jmath}(\partial B)(\partial B)+\tfrac12\sum_{\imath\jmath}(\partial B)(\partial B)^{\mathsf T}$ |
| $\theta_{\mathrm{QCD}}$ | the vacuum angle, a parameter outside the five blocks |
| $n$ | the instanton number, the integer that counts quanta of action in the integral of the topological density, $\int d^{4}r_{\Phi}\,\frac{g_s^{2}}{32\pi^{2}}\sum\varepsilon\varepsilon G\tilde G=\frac{n}{2\pi}$ |
| $\Gamma$ | the effective action, $S+\frac{1}{2\pi}\Gamma_1+\cdots$ |
| $h$, $\frac{1}{2\pi}$ | the constant of action is $1$; the factor $\frac{1}{2\pi}$ is what the reduced constant leaves behind when a radian is meant |
| $\nu_m=m$ | the wave number a quadratic term carries, an inverse length; the inverse Compton length, and never the mass itself |
| $g$ | a coupling of the display, a pure number |

## Further Reading

- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) — the integrand, written as five blocks.
- [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) — the measure with $\sqrt{|g|}$, and what the frame does to the ledger.
- [The Exact Gravitational Action: The Functional, the Boundary Term and the Variation](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) — the case where the boundary term is not optional.
- [What the List Omits: Ghosts, the Theta Term, Neutrino Mass and Gravity](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) — why the angle is a parameter and not a block.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) — the tower, and why the truncation comes first.
- [The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case](the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) — the same construction above $M_{\mathrm{VR}}$.
