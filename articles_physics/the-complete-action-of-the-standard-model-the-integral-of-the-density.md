# __The Complete Action of the Standard Model: The Integral of the Density__

## Introduction

**The question.** [The Complete Lagrangian Density of the Standard Model](the-census-in-one-display-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) writes the broken-phase density once: eight lines, forty-nine rows, fifty-three vertices, twenty blocks and nineteen parameters. **What is added when that expression is integrated over the four coordinates of the material four-position, and in what sense does the result carry the dimension of action?**

**The answer.**

$$
\boxed{\;S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L,\qquad [S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]\;}
$$

**Three statements, and the general form of all three is stated once.** The integral is linear, so every count of the density survives it: the forty-nine rows, the fifty-three vertices, the twenty blocks and the nineteen parameters are counts of the integrand, and not one of them is a count of the integration. The dimension is fixed twice over — by the density, which is an energy per volume, and by the measure, which is four lengths with the conversion $1/c$ beside them — so the product carries the dimension of $h$, the dimension of $\frac{h}{2\pi}$: the ratio $2\pi S/h$ is a pure number, and it is the same pure number as $S/(h/2\pi)$. And the integral is not a convenience: the action is the object that is varied, exponentiated and continued, while the density is only its integrand. **The definition, the linearity, the dimensional identity and the five things the integral adds are [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html)'s, and they are the same for every density.** What this article adds is the instance: the integrand written once, the dimension verified row by row against this model's own fields, the theta angle, and the counts carried through the integration unchanged.

**Where the result sits.** The action written here is $S_{\mathrm{SM}}$, the integral of the dimension-four truncation, and the leading term of the SMEFT action rather than the whole of it: the tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone. **The word "complete" in the title has the same scope it has in the density article** — complete at dimension four, in unitary gauge, for the broken-phase content — and it does not claim to be the full effective action.

**What this article does not do.** It does not re-derive the density, it does not reproduce its row-by-row audit, and it does not re-derive the action either: the definition, the measure, the dimension and the boundary argument are [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html)'s, and this article cites them rather than repeating them. It does not quantise the theory: the path integral is named only to say what the dimension is for. And it does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$, and the frame version is [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html).

## Conventions

**Units.** Time, length and mass are kept as three separate dimensions, $M$, $L$ and $T$, and neither $c$ nor $h$ is set to one: a shortcut that puts $h$ at $2\pi$ beside $c$ at one is not allowed in this corpus, and a dimension check made with it would be checking the shortcut rather than the density. The constant of action is written $\frac{h}{2\pi}$ and is never given a private name. **The metric is the unit metric**, $\delta_{\mu\nu}=(1,1,1,1)$, with four coefficients all $+1$; the plain weight $\varepsilon=(1,-1,-1,-1)$ is a sign vector of the product and not a metric, and the one minus of the interval $-\langle\tilde R_\Phi\rangle_{\natural}=-r'^{2}_{t}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}$ is the square of the $i$ in the temporal coordinate, $Q_t=i r'_{t}$. Every letter of the density is the density article's.

**The measure.** $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the product of the four coordinates of the material four-position

$$
\tilde R_\Phi=i r'_{t}\,e_t+\vec r_\Phi,
\qquad
\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

and each of the four is a length in metres. The vector part is pure and carries the arrow without the tilde, and it is the displacement accumulated along the world line, $\vec r_\Phi=\int\vec\beta\,dr'_{t}$ with $\vec\beta=\vec v/c$. **The subscript is the sector's.** $\Phi$ stands on the measure as it stands on $\tilde\nabla_\Phi$ and $\lambda_\Phi$, because the measure is a carrier read on the material sector: it multiplies the coordinates of $\tilde R_\Phi$ and nothing else, and the informational part $\tilde H_\Psi$ is not integrated here. **The temporal coordinate is the length $r'_{t}=c\,t'$ and not the time**, so the measure carries $L^{4}$ and the seconds enter once, in front, as $S=(1/c)\int d^{4}r_{\Phi}\,\mathcal L$. The imaginary temporal slot $i r'_{t}$ is a convention on the components *inside* $\mathcal L$ and is not a factor in the measure: the measure multiplies four real lengths.

**The point.** The fields are read at the point $r$ — the four material coordinates $r'_{t},r_{x},r_{y},r_{z}$ that the measure integrates — so a density is $\mathcal L(r)$ and a functional derivative is taken at $r$. **The corpus writes no $x$ for this point**: $x$ names one space coordinate, and a four-slot label written $x$ would read as the space coordinate of that name, while the fourth slot is $r'_{t}$ and is never written $x^{0}$.

**The four index letters.** $\mu$ and $\nu$ run over the four directions of the frame, and they index the components of the connections $G_{a,\mu\nu}$, $W_{a,\mu\nu}$ and $B_{\mu\nu}$ and nothing else. **A derivative carries no subscript on its $\partial$**: every partial derivative is a fraction that names its variable, $\frac{\partial h}{\partial r_{\mu}}$ or $\frac{\partial}{\partial r_{\mu}}\bigl(\bar c_aD_\mu c_a\bigr)$, with the index standing on the coordinate, and the compact $\partial_{\mu}$ is written nowhere in this article. **The four denominators are the four material parameters**, $r'_{t}$ and $r_{x},r_{y},r_{z}$; where a sum over $\mu$ needs one letter for all four, the temporal one is written $r_{t}$ for the length $r'_{t}$, because the index names the direction and renames no coordinate. **Every index is low and every sum names its index and its set**, as in $\sum_{a}\sum_{\mu}\varepsilon_{\mu}$, and no pair of equal indices is left to a summation convention. **The plain weight $\varepsilon$ rides on the contraction and on nothing else**: it is why the curvatures are contracted as $\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}$ and why the measure, which multiplies four real lengths, carries no weight at all — a display that weights the measure has weighted the sum twice.

**The superscript.** $\mathcal L_{\mathrm{SM}}^{(4)}$ is the dimension-four truncation. The $(4)$ is a label and not an exponent: the object is the density, and its dimension is an energy per volume.

**The brackets.** The bracket is read from what stands inside it: $[S]$ is the dimension of the action, $[d^{4}r_{\Phi}]$ the dimension of the measure, and $[X]$ the dimension of a generic quantity $X$. The same bracket over a field is a functional, $S[\tilde{Ξ}]$, and the field is the generic field of the corpus, $\tilde{Ξ}$ for an algebra-valued one; the two uses are distinguished by what stands inside the brackets, and the article keeps both because both are needed.

**The region.** $S$ is written over a region $\Omega$ with boundary $\partial\Omega$. When the region is all of spacetime the boundary terms are assumed to fall off; when it is finite they are kept, and §*The Theta Angle and the Zero* says what they do.

## The Action, Written Once in Full

**The action is one integral of the density, and it is written here once in full.**

$$
S_{\mathrm{SM}}=\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L_{\mathrm{SM}}^{(4)} .
$$

**The measure is four lengths, and the conversion stands once.** In the older writing $d^{4}x=dt\,d^{3}x=(dr'_{t}/c)\,d^{3}r=d^{4}r_{\Phi}/c$, so the two displays are the same number: one counts a time and three lengths, the other counts four lengths and divides by $c$. **The corpus integrates in $d^{4}r_{\Phi}$**, because $r'_{t}$ is the temporal coefficient of the element and the element keeps four lengths.

**The integrand is the eight-line display of the density article, reproduced without a change of coefficient.** The only differences are that the row numbers are not printed under the pieces and that the integral sign now stands in front.

$$
\begin{aligned}
\mathcal L_{\mathrm{SM}}^{(4)}={}&
-\tfrac14\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}
-\tfrac14\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}W_{a,\mu\nu}W_{a,\mu\nu}
-\tfrac14\sum_{\mu\nu}\varepsilon_{\mu}\varepsilon_{\nu}B_{\mu\nu} B_{\mu\nu}\\[3pt]
&{}+\tfrac12\sum_{\mu}\varepsilon_{\mu}\frac{\partial h}{\partial r_{\mu}}\frac{\partial h}{\partial r_{\mu}}
-\tfrac12m_h^2h^2
-\frac{m_h^2}{2v}h^3
-\frac{m_h^2}{8v^2}h^4\\[3pt]
&{}+\tfrac12M_W^2\sum_{\mu}\varepsilon_{\mu}W_{+,\mu}W_{-,\mu}
+\tfrac12M_Z^2\sum_{\mu}\varepsilon_{\mu}Z_\mu Z_\mu\\[3pt]
&{}+\frac{2M_W^2}{v}h\sum_{\mu}\varepsilon_{\mu}W_{+,\mu}W_{-,\mu}
+\frac{M_Z^2}{v}h\sum_{\mu}\varepsilon_{\mu}Z_\mu Z_\mu
+\frac{M_W^2}{v^2}h^2\sum_{\mu}\varepsilon_{\mu}W_{+,\mu}W_{-,\mu}
+\frac{M_Z^2}{2v^2}h^2\sum_{\mu}\varepsilon_{\mu}Z_\mu Z_\mu\\[3pt]
&{}+\sum_{f}\bar{\tilde{Ξ}}_f\,i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\frac{\partial\tilde{Ξ}_f}{\partial r_{\mu}}
-\sum_{f}m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
-\sum_{f}\frac{m_f}{v}h\,\bar{\tilde{Ξ}}_f\tilde{Ξ}_f\\[3pt]
&{}-g_s\,\bar q\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\sum_{a}G_{a,\mu}T_aq
-e\,\bar{\tilde{Ξ}}\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}A_{\mu}Q\tilde{Ξ}\\[3pt]
&{}-\frac{g}{\sqrt2}\,\bar u_L\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}W_{+,\mu}V_{\mathrm{CKM}}d_L
-\frac{g}{\sqrt2}\,\bar\nu_L\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}W_{+,\mu}e_L
+\mathrm{h.c.}\\[3pt]
&{}-\frac{g}{\cos\theta_W}\,\bar{\tilde{Ξ}}\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}Z_{\mu}\Bigl(T_3\frac{1-\gamma_5}{2}-Q\sin^2\theta_W\Bigr)\tilde{Ξ} .
\end{aligned}
$$

**Each line is separately integrable, and that is the whole of the linearity.** The integral of a finite sum is the sum of the integrals, so the action can be read as eight integrals or as one; the sum over the twelve fermion kinetic rows, the nine masses and the nine Yukawa rows commutes with the integral because each sum is finite. **No coefficient is changed by the integration, and no row is added by it.**

| Line | Rows | Carries |
|---|---|---|
| 1 | $1$–$4$ | curvatures, and inside them the six gauge vertices |
| 2 | $5,6,11,12$ | $h$ kinetic, mass, $h^3$, $h^4$ |
| 3 | $48,49$ | $W$ and $Z$ masses |
| 4 | $7$–$10$ | $hVV$ and $hhVV$ |
| 5 | $13$–$24$, $30$–$47$ | fermion kinetics, masses, $h\bar ff$ |
| 6 | $25,26$ | QCD, QED |
| 7 | $27,28$ | charged current, quarks and leptons |
| 8 | $29$ | neutral current |

**The line table is the density's, and the integral preserves it.** A reader who counts on the action counts on the same eight lines; a reader who counts on the table counts on the same forty-nine rows. **The fifty-three vertices are not fifty-three integrals**: forty-seven of them are the forty-seven rows at their own order, and the other six are the two triple and four quartic gauge structures that the four curvatures carry and that no row names. A vertex is a piece of a row, and the integral of a row is one integral whatever is expanded inside it.

**What the integral adds is a functional, a variational principle, a phase, additivity over a region and a boundary — and none of them is a row.** The five-item table that says what the density has instead of each is [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html)'s §*What the Integral Adds*, and the list is the same for this density as for any other: nothing in it mentions a coefficient, a generator or a gauge group.

## The Dimension, Checked Row by Row

**The dimension is an identity, and the identity is written once.** §*The Dimension of the Integral* of [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html) multiplies the three factors — $[d^{4}r_{\Phi}]=L^{4}$, $[1/c]=TL^{-1}$ and $[\mathcal L]=ML^{-1}T^{-2}$ — and gets $[S]=ML^{2}T^{-1}$, a joule-second; it reads the integral without the $1/c$ as an action times a velocity; it states that $h$ and $\frac{h}{2\pi}$ are one dimension and that the phase $2\pi S/h$ is the only place the constant is needed. **Nothing in any of that depends on which density stands under the sign**, and none of it is repeated here.

**What is this article's is the row-by-row check, and it is the stronger of the two.** The identity above fixes $[\mathcal L]$ from the definition of an energy density; the check below fixes it from the rows, with $c$ and $h$ carried and neither of them set to one. **A density can be dimension four in the grading and still fail in $M$, $L$ and $T$**, and the four shapes the display is built from are what the check runs on.

**The grading is a count of mass powers and not a unit system.** A row is called dimension four when four powers of mass stand in it in the grading that anchors the action at $[h]$, which is the count the census uses. **The grading does not fix an SI dimension**: energy and momentum both carry one power of mass and different powers of $L$ and $T$, which is why the check is made row by row and not read off the count.

**The fields carry these dimensions.**

$$
[h]=[\tilde{Ξ}]=[v]=[A_{a,\mu}]=M^{1/2}L^{1/2}T^{-1},
\qquad
[\xi_f]=[\bar\xi_f]=M^{1/2}T^{-1},
$$

the scalar, the vacuum expectation value and the connection sharing one dimension because each is fixed by a kinetic row of one shape, and the spinor carrying the normalization that its own kinetic row fixes. **These are the dimensions of the physical identification and not of the algebraic element**, which carries no unit until it is identified, and the identification is what a density makes.

**The curvature row.** The connection of the display is the SI four-potential divided by $\sqrt{\mu_0}$ — **a normalization of the field and not a choice of units** — and that is why it carries a half: $[A_{a,\mu}]=[A^{\mathrm{SI}}_{\mu}]\,[\mu_0]^{-1/2}=MLT^{-1}Q^{-1}\cdot M^{-1/2}L^{-1/2}Q=M^{1/2}L^{1/2}T^{-1}$. Then $[G_{a,\mu\nu}]=[A]L^{-1}=M^{1/2}L^{-1/2}T^{-1}$, and $-\tfrac14\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}$ is $ML^{-1}T^{-2}$. **It is the SI row $-\frac{1}{4\mu_0}F^{\mathrm{SI}}_{\mu\nu}F^{\mathrm{SI}}_{\mu\nu}$ with $F^{\mathrm{SI}}=\sqrt{\mu_0}\,G$**, and the $\sqrt{\mu_0}$ of the normalization is $1/(\sqrt{\epsilon_0}\,c)$, with $\mu_0=1/(\epsilon_0c^{2})$: that is where the $c$ of the curvature stands.

**The scalar kinetic row.** $\tfrac12\sum_{\mu}\varepsilon_{\mu}\frac{\partial h}{\partial r_{\mu}}\frac{\partial h}{\partial r_{\mu}}$ gives $[h]^{2}L^{-2}=ML^{-1}T^{-2}$. **The $c$ is absent from the row because the derivative is taken against the length**: written against the time, the same row is $\frac{1}{2c^{2}}\bigl(\frac{\partial h}{\partial t'}\bigr)^{2}-\frac12\lvert\nabla h\rvert^{2}$, and the $1/c^{2}$ is the square of the conversion $r'_{t}=ct'$ that the measure also carries. One $c$ per coordinate, and no second one.

**The mass row.** $\tfrac12m_h^{2}h^{2}$ is an energy density when $m_h$ stands for the wave number of the mass, $\nu_{m_h}=m_hc/h$: then $[\nu_{m_h}]=L^{-1}$ and $\nu_{m_h}^{2}h^{2}=L^{-2}\cdot MLT^{-2}=ML^{-1}T^{-2}$. **A quadratic row carries an inverse length and not a mass** — the inverse Compton length $\nu_m$ of [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html) — and the difference between the two is exactly $c$ and $h$. The symbol in the display is the mass and the coefficient the row carries is $m_hc/h$; row $6$ and rows $30$–$38$ carry masses in this sense, and rows $7$–$10$ carry $M_W$ and $M_Z$ in the same one.

**The fermion rows.** With $[\xi_f]=M^{1/2}T^{-1}$ the kinetic row $\bar\xi\,i\gamma_{\mu}\frac{\partial\xi}{\partial r_{\mu}}$ is $MT^{-2}\cdot L^{-1}=ML^{-1}T^{-2}$, the mass row $\nu_f\bar\xi\xi$ is the same, and the gauge row $g\,\bar\xi\gamma A\xi$ is $[g]\cdot MT^{-2}\cdot M^{1/2}L^{1/2}T^{-1}$. **So the coupling of the display carries $[g]=M^{-1/2}L^{-3/2}T=1/\sqrt{\left[\frac{h}{2\pi}\,c\right]}$**, and $g\sqrt{\frac{h}{2\pi}\,c}$ is the dimensionless coupling of the theory. The check closes on that value: $\sqrt{\frac{2\pi}{h c}}\cdot MT^{-2}\cdot M^{1/2}L^{1/2}T^{-1}=ML^{-1}T^{-2}$.

**So the display is not written in natural units.** Nothing is set to one. The three conversions a row needs are carried as symbols — the mass to its wave number, $c/h$, the coupling to $\sqrt{\frac{2\pi}{h c}}$, and the derivative's $c$ in the coordinate — and every other coefficient is the quantity it is named for: $v$ carries $[h]$, the quartics are dimensionless, and the mixing angles are pure numbers. **A row that is dimension four in the grading is an energy density in SI, and these four checks are what make the word dimension a statement about $M$, $L$ and $T$ rather than a count.**

**Four shapes, four checks, and the integral carries all four by one factor.** A curvature squared, a gradient squared, a quadratic in the field and a fermion bilinear; every other row is one of the four with a different coefficient, and the integration multiplies each of them by the same $L^{3}T$.

## The Theta Angle and the Zero

**A total derivative integrates to the boundary and changes nothing inside.** For any vector $V_\mu$ — the weight riding on the contraction —

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\,\sum_{\mu}\varepsilon_{\mu}\frac{\partial V_\mu}{\partial r_{\mu}}=\oint_{\partial\Omega}\sum_{\mu}\varepsilon_{\mu}d\Sigma_\mu\,V_\mu ,
$$

so a term that is a total derivative contributes nothing to the equations of motion in the interior and contributes a boundary term to the action. The density's fourth census condition excludes such terms before the row count begins, and this is the reason: they add no piece to the physics of the interior. **The action is where the exclusion becomes visible as a boundary condition rather than as a deletion.** The three consequences — that an action determines its density only up to a divergence, that its value on a bounded region is not a property of that class, and that a quoted value must say which member of the class it used — are §*Boundary Terms and the Zero* of [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html).

**The one parameter that has no row is a property of the integral.** The vacuum angle multiplies the topological density,

$$
\mathcal L_\theta=\theta_{\mathrm{QCD}}\,\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu},
$$

and the density is a total derivative, $\sum_{\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}=\sum_{\mu}\varepsilon_{\mu}\frac{\partial K_{a,\mu}}{\partial r_{\mu}}$. So it is absent as a row, exactly as the census says, and present as a parameter. **But its integral need not vanish.** On a finite-action configuration the integral of the topological density is a count of quanta of action, the instanton number times $\frac{h}{2\pi}$, so in the standard normalisation

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}=\frac{h}{2\pi}\,n,
\qquad
S_\theta=\frac{h}{2\pi}\,\theta_{\mathrm{QCD}}\,n .
$$

The constant of action is carried explicitly, and the phase is $e^{2\pi iS_\theta/h}=e^{i\theta_{\mathrm{QCD}}n}$. The parameter is therefore an angle: $\theta_{\mathrm{QCD}}\to\theta_{\mathrm{QCD}}+2\pi$ multiplies the phase by $e^{2\pi i n}=1$ and changes nothing. **This is the sharpest illustration of the difference between the density and the action.** The density carries the parameter; the integral of the topological density is $\frac{h}{2\pi}n$, an integer times the constant of action; $\theta_{\mathrm{QCD}}$ multiplies that integer; and only the action knows that the parameter is periodic. [Strong Field](strong-field-the-non-perturbative-corner.html) is where the instanton weight and the angle are used, and [What the List Omits](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) is where the omission from the row count is stated.

**The zero of the action is not fixed by the density.** Adding a constant $\Lambda$ to $\mathcal L$ changes the action by $\Lambda\int_{\Omega}d^{4}r_{\Phi}/c$ and changes no equation of motion; the census contains no such row, because the term is built from no field. In flat space the constant is a convention for the zero of energy, coupled to gravity it is the cosmological constant, and **the general article states why a zero declared by the density is a convention and not a computation**. [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) gives the ledger of what the frame does and does not fix. **So "the complete action" means complete at dimension four in the fields, and not complete in the zero.**

**Gauge fixing and ghosts.** The density is written in unitary gauge and contains neither a fixing term nor a ghost. An action used in a path integral is usually written in a covariant gauge, with a fixing term $-\frac{1}{2\zeta}\bigl(\sum_{\mu}\varepsilon_{\mu}\frac{\partial A_{a,\mu}}{\partial r_{\mu}}\bigr)^{2}$ and a ghost term $-\sum_{\mu}\varepsilon_{\mu}\frac{\partial}{\partial r_{\mu}}\bigl(\bar c_aD_\mu c_a\bigr)$. These are not rows of the physical density: they are the price of a gauge in which the propagator exists. The fixing makes the quadratic form invertible, and the ghost loop cancels the contribution of the two unphysical polarisations of the connection, so that no unphysical state and no row of the physical density is added. **Nothing cancels a term of the density**: what cancels is a degree of freedom. **The choice of unitary gauge is available here and not above $M_{\mathrm{VR}}$**, because a broken phase has a physical field basis and an unbroken one has none — which is why [the primordial action](the-complete-action-of-the-primordial-model-the-integral-of-the-density.html) carries the fixing and its ghosts, and why that is the one line on which the two expressions differ.

## The Truncation and the Tower

**$S_{\mathrm{SM}}$ is the leading term of an effective action and not the whole of it.** The SMEFT action is

$$
S_{\mathrm{SMEFT}}=\frac{1}{c}\int d^{4}r_{\Phi}\left[\mathcal L_{\mathrm{SM}}^{(4)}
+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal O_i^{(d)}\right].
$$

**The tower changes the value of $S$ and leaves its dimension alone.** An operator $\mathcal O_i^{(d)}$ has mass dimension $d$, its coefficient $C_i/\Lambda^{d-4}$ has dimension $4-d$, and the product carries four powers in the grading, like every row of $\mathcal L_{\mathrm{SM}}^{(4)}$ — so every term inside the bracket is a density of one dimension and its integral is an action. §*The Action of a Truncation and the Tower* of [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html) states the argument once, and with it the reason the dimension of the action cannot be used to fix the cutoff: the cutoff is a scale inside a coefficient.

**The truncation has an error, and the error is an integral.** The difference between $S_{\mathrm{SMEFT}}$ and $S_{\mathrm{SM}}$ is the integral of the tower; the first neglected term is dimension five, and its size relative to the leading term is the expansion parameter of [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html). **The action of the truncation is the leading term of a series of actions, and the series is in the operators and not in the dimension.**

**The loop expansion is an expansion in the constant of action, and its terms carry that dimension.** The effective action begins

$$
\Gamma=S+\frac{h}{2\pi}\,\Gamma_1+\left(\frac{h}{2\pi}\right)^{2}\Gamma_2+\cdots,
$$

with $\Gamma_1$ dimensionless, so every term has the dimension of $h$. **So the dimension of the action is not decoration: it is the expansion parameter of the quantum theory, and the classical action is its zeroth term.** A writing that sets $h$ at $2\pi$ absorbs the powers into the loop counting and hides the statement.

**The other actions of the corpus are the same construction, and this is the last thing the instance adds.** Above $M_{\mathrm{VR}}$ [The $\mathrm{SU}(4)$ Action](the-su4-action-of-the-relativistic-quantum-case-eleven-pfeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) integrates the PMEFT density over the same $d^{4}r_{\Phi}$, and the frame actions replace $d^{4}r_{\Phi}$ by $\sqrt{|g|}\,d^{4}r_{\Phi}$ with a dimensionless $\sqrt{|g|}$. **What differs between them is the integrand and the measure, not the definition of $S$** — which is why the definition is written once, in [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html).

## The Ledger of the Integration

**Every count of the density is a count of the integrand, and the table says so entry by entry.**

| Quantity | In the density | In the action | Why the number is the same |
|---|---|---|---|
| terms | $47$ | $47$ | the integral of a sum of $47$ terms is a sum of $47$ integrals |
| Proca rows | $2$ | $2$ | rows $48$ and $49$ are integrated with line 3 |
| rows, total | $49$ | $49$ | the two counts above add to the same total |
| vertices | $53$ | $53$ | $53=47+6$: the rows at their own order, and the six gauge structures inside the curvatures |
| blocks | $20$ | $20$ | a block is a set of rows closed under the gauge symmetry, and the integral preserves the grouping |
| parameters | $19$ | $19$ | the integral carries no coefficient, so no number is introduced or removed |
| integrals | — | $1$ (or $8$ by line) | linearity: one integral of the sum, or the sum of eight integrals |
| measure | — | $1$ factor $d^{4}r_{\Phi}/c$ | one integration over one region, four lengths divided by $c$ |
| dimension of each row | $ML^{-1}T^{-2}$ | $ML^{2}T^{-1}$ | the measure contributes $L^{4}$ and the conversion $TL^{-1}$, so $L^{3}T$, which is the dimension of $h$ |

**Eight of the nine entries are counts of the integrand, and the ninth is the only thing the integral does.** It multiplies by $d^{4}r_{\Phi}/c$ and sums; a density becomes an action, which is the density times $L^{3}T$, and nothing else moves.

**The row count is closed under integration.** A closed list of forty-nine rows whose pieces all carry the density's dimension integrates to a closed list of forty-nine integrals; there is no term of the action that is not the integral of a row or of a total derivative. **A reader who wants to enumerate the action enumerates the density and writes an integral sign in front** — which is why this table is the whole of the section.

## Five Checks

**1. The counting check.** Forty-seven terms in the numbered table, the two Proca rows numbered $48$ and $49$ outside it and printed as line 3 of the display, twenty blocks, fifty-three vertices, nineteen parameters. Integrate term by term and the same five numbers come out; any integration that changed one of them would have to add or remove a term, and linearity forbids both.

**2. The dimensional check.** $[\mathcal L]=ML^{-1}T^{-2}$, $[d^{4}r_{\Phi}]=L^{4}$ and $[1/c]=TL^{-1}$, so $[S]=ML^{2}T^{-1}=\left[\frac{h}{2\pi}\right]=[h]$ and the exponent $2\pi S/h$ is a pure number, **and each of the four shapes of §*The Dimension, Checked Row by Row* closes the same way**. If the density had dimension three or five the check would fail and the theory would not be renormalisable at dimension four, which is the same statement the census makes by counting.

**3. The invariance check.** The density before a gauge is fixed is a gauge scalar: a gauge transformation is a field redefinition at each point and leaves it unchanged, and the integral over a region with a fixed metric is a scalar because the measure is invariant. **The display is written after the gauge is fixed**, in unitary gauge, so its gauge invariance is not manifest — it is one representative of the scalar and not the scalar itself, and its Goldstone fields have been eaten. The two statements agree because the physical content is the orbit: the unfixed density is constant along it, and the unitary-gauge density is one point of it, written once. The region and the boundary data are held fixed while the orbit is counted once, which is the same statement that Faddeev and Popov make with a fixing and a determinant.

**4. The boundary check.** Two densities that differ by $\sum_{\mu}\varepsilon_{\mu}\frac{\partial V_\mu}{\partial r_{\mu}}$ have the same equations of motion and different actions on a bounded region, so the action is the object that carries the boundary data and the density is not. **The theta angle is the case where the difference is a parameter rather than a nuisance**, and §*The Theta Angle and the Zero* is where the parameter is read.

**5. The reproduction check.** The action reproduces the density's own results: the eight-line display integrates to the Standard Model action whose Feynman rules are the fifty-three vertices, whose parameters are the nineteen, and whose zeroth-order term in the constant of action is the classical theory. **The loop terms are the corrections, and they are ordered by the same unit that $S$ is measured in.**

## Summary

**The answer, once more.**

$$
S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\,\mathcal L,
\qquad
[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h],
\qquad
[\mathcal L]=ML^{-1}T^{-2},\quad[d^{4}r_{\Phi}]=L^{4},\quad[1/c]=TL^{-1},\quad ML^{-1}T^{-2}\cdot L^{3}T=ML^{2}T^{-1}.
$$

**The density is the integrand and the action is the integral, and the difference is exactly the density times a four-volume, divided by $c$, over one region.** The counts belong to the density: forty-seven terms, fifty-three vertices, twenty blocks and nineteen parameters, with the two Proca rows numbered $48$ and $49$ outside its numbered table of forty-seven and printed as line 3 of the display. **The dimension belongs to the action**: it is the unit in which $h$ is quoted, the exponent of the path integral is $2\pi S/h$, and the classical limit is $\delta S=0$. **What the integral adds is a functional, a variational principle, a phase and a boundary; what it does not add is a row**, and none of the five additions mentions a coefficient, a generator or a gauge group.

**Three things in this action are the model's own, and the general article has none of them.** The theta angle, whose integral is $\frac{h}{2\pi}\theta_{\mathrm{QCD}}n$ and whose parameter is periodic because only the action knows the integer; the tower above dimension four, whose coefficients make every term dimension four and therefore change the value of $S$ and not its dimension; and the eight-line display itself, with its forty-nine rows. **Everything else — the measure, the conversion, the dimensional identity, the boundary argument, the zero — is the general statement, and this article cites it.**

**One sentence.** The Standard Model's content is the density, and the Standard Model's physics is the action — the same forty-nine rows, raised to a phase by one integration.

## Notation

| Symbol | Meaning |
|---|---|
| $S$ | the action, $\frac{1}{c}$ times the integral of the density over a region $\Omega$ |
| $S_{\mathrm{SM}}$ | the action of the dimension-four truncation, in unitary gauge |
| $S_{\mathrm{SMEFT}}$ | the effective action, the integral of the density plus the tower |
| $\tilde{Ξ}$ | the generic field, the algebra-valued configuration the action is evaluated on; $S[\tilde{Ξ}]$ is the functional |
| $\mathcal L_{\mathrm{SM}}^{(4)}$ | the broken-phase density, dimension $ML^{-1}T^{-2}$ |
| $d^{4}r_{\Phi}$ | the measure read on the material sector, $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$, the four coordinates of $\tilde R_\Phi$, dimension $L^{4}$; the action carries $1/c$ beside it, and $d^{4}r_{\Phi}/c$ is the four-volume of dimension $L^{3}T$ |
| $\int d^{4}r_{\Phi}\,\mathcal L$ | the integral before the $1/c$, equal to $c\,S$; dimension $ML^{3}T^{-2}$, an action times a velocity, an energy times a length, a mass times a velocity squared times a length |
| $\tilde R_\Phi$ | the material four-position, $i r'_{t}\,e_t+\vec r_\Phi$, four lengths; $r'_{t}=c\,t'$ is the temporal coordinate |
| $r$ | the point the fields are read at, the four material coordinates the measure integrates; the label of a density $\mathcal L(r)$ and of a functional derivative |
| $\frac{\partial f}{\partial r_{\mu}}$ | the derivative of $f$ against the material coordinate $\mu$ names, $r'_{t}$ or $r_{x},r_{y},r_{z}$; the index stands on $r$ and never on the $\partial$, $r_{t}$ is the length $r'_{t}$, and no compact $\partial_{\mu}$ is written |
| $\delta_{\mu\nu}$, $\varepsilon$ | the unit metric, $(1,1,1,1)$, which raises nothing; and the plain weight, $(1,-1,-1,-1)$, a sign vector of the product that rides on a contraction |
| $c$ | the local speed of light, $TL^{-1}$; the conversion between $r'_{t}$ and $t'$, and the factor in front of the integral |
| $\Omega$, $\partial\Omega$ | the integration region and its boundary |
| $\theta_{\mathrm{QCD}}$ | the vacuum angle, a parameter with no row |
| $n$ | the instanton number, the integer that counts quanta of action in the integral of the topological density, $\frac{1}{c}\int d^{4}r_{\Phi}\,\frac{g_s^{2}}{32\pi^{2}}\sum\varepsilon\varepsilon G\tilde G=\frac{h}{2\pi}n$ |
| $\Gamma$ | the effective action, $S+\frac{h}{2\pi}\Gamma_1+\cdots$ |
| $h$, $\frac{h}{2\pi}$ | the constants of action, $ML^{2}T^{-1}$ each; $[S]=\left[\frac{h}{2\pi}\right]=[h]$; neither is set to one and neither is given a private name |
| $\mu_0=1/(\epsilon_0c^{2})$, $\epsilon_0$ | the SI constants of the field; the connection of the display is $A^{\mathrm{SI}}/\sqrt{\mu_0}$, so the $c$ of the curvature row stands in $\mu_0$ |
| $\nu_m=mc/h$ | the wave number a quadratic row carries, $L^{-1}$; the inverse Compton length, and never the mass itself |
| $g$ | a coupling of the display, $M^{-1/2}L^{-3/2}T$; $g\sqrt{\frac{h}{2\pi}c}$ is the dimensionless coupling |

## Further Reading

- [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html) — the same integral for any density: the definition, the measure, the dimension, the boundary and the zero.
- [The Complete Lagrangian Density of the Standard Model: Forty-Seven Terms, Fifty-Three Vertices, Twenty Blocks and Nineteen Parameters](the-census-in-one-display-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) — the integrand, written once and counted.
- [The Audit: Every Constant Against Every Piece](the-audit-every-constant-against-every-piece.html) — the same content read by rows.
- [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) — the measure with $\sqrt{|g|}$, and what the frame does to the ledger.
- [The Exact Gravitational Action: The Functional, the Boundary Term and the Variation](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) — the case where the boundary term is not optional.
- [Strong Field](strong-field-the-non-perturbative-corner.html) — the instanton weight $e^{i\theta_{\mathrm{QCD}}n}$ and the non-perturbative corner.
- [What the List Omits: Ghosts, the Theta Term, Neutrino Mass and Gravity](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) — why the angle is a parameter and not a row.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) — the tower, and why the truncation comes first.
- [The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case](the-su4-action-of-the-relativistic-quantum-case-eleven-pfeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) — the same construction above $M_{\mathrm{VR}}$.
