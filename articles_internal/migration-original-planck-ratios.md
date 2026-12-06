# __Migration to Original Planck Ratios: Step One, the Procedure__

## Scope

Internal working note, 2026-12-05. **Step one only.**

**The operation.** Replace every dimensional quantity by the adimensional ratio to the original Planck unit of its own dimension — $m$ by $m/m_P$, $r$ by $r/l_P$, $\nu$ by $\nu\,t_P$, and so for every dimension — and propagate that ratio through the article: its displays, its tables, its prose. The goal is a text where no dimensional object is left, not one decorated with ratios.

**What it does not do.** It does not collapse a ratio to a bare symbol, and does not declare an article to be *in Planck units*; that declaration is step two. It does not keep the SI column, which is a scaffold to check the arithmetic and is then removed.

**The defect need not carry a unit token.** A bare $r$, a $\Box_\Phi$ still in $\mathrm{m^{-2}}$, a table column headed "length in metres" and the phrase "one Planck length" used in place of a number all pass both scans.

## What a Dimensionless Ratio Is

**One definition, and everything below is an application of it.** A dimensionless ratio is *one* dimensional quantity divided by *the Planck unit of that quantity's own dimension*, and nothing else:

$$
Q^{P}=\frac{Q}{Q_P},\qquad [Q_P]=[Q],\qquad [Q^{P}]=1 .
$$

**It has no unit.** Write the SI units of numerator and denominator and they cancel, leaving a pure number. A quantity whose units do not cancel is not a ratio, whatever the symbols look like.

**The test is three questions, asked of every expression.** (1) Does the numerator carry exactly one dimension? (2) Does the denominator carry *that same* dimension? (3) Do they cancel? Any "no" means the expression is not a ratio, and the fix is in the numerator or the denominator, never in the answer.

| Form | Verdict |
|---|---|
| $m/m_P$, $E/E_P$, $l/l_P$, $t/t_P$, $T/T_P$, $\nu\,t_P$ | a ratio, if the symbols carry the dimension of the denominator |
| $m/E_P$, $E/m_P$ | **not a ratio**: $\mathrm{L}^{2}\mathrm{T}^{-2}$ survives |
| $m_n/m_P-m_p/m_P$ | a ratio, term by term |
| $(m_n-m_p)/m_P$ | **not a ratio of two symbols**: one quotient standing for two |
| $\dfrac{\alpha}{2\pi}\dfrac{m_P}{m_e}$ | a ratio, with a pure number outside |
| $\dfrac{\alpha\,m_P}{2\pi\,m_e}$ | **not a ratio**: the pure number is folded into both numerator and denominator |
| $\lambda_{m_e}/l_P$ | a ratio |
| $\dfrac{1}{l_P}\dfrac{\lambda_{m_e}}{2\pi}$ | **not a ratio**: a scale in front, and $2\pi$ buried inside |
| $\Box_\Phi^{\,P}=l_P^{2}\Box_\Phi$ | a ratio, absorbed into the operator's definition |
| $l_P^{2}\Box_\Phi$ inside an equation | **not a ratio**: a scale in front of an operator |
| $r_{\imath}^{\,P}=r_{\imath}/l_P$ | a ratio |
| $l_P\,r_{\imath}$ | **not a ratio**: multiplied instead of divided |

**The errors are invisible because the numbers coincide.** $E_P=m_Pc^{2}$, so $E/m_P$ and $E/E_P$ give the same digits and the wrong one passes a numeric check. Then the same author, one display later, writes a quotient whose two units do not interlock and the check fails. The dimension is the test, not the arithmetic.

**The invariant, stated once.** No dimensional quantity survives the migration. Every quantity the text names is a ratio to the Planck unit of its own dimension, and that ratio is a pure number. The Planck scales themselves survive, but only as the denominator of a ratio or inside an operator's definition: a scale is never a factor in an expression, never the subject of a sentence, and never a quantity the article reports. A scale in a denominator does not make the article dimensional; what is dimensional is a quantity stated in a unit, and no such quantity is left.

## The Objects, and Their Dimensionless Forms

**The goal is to propagate the ratio, not to annotate it.** A ratio declared above a display and never used again is an annotation, not a migration. The article is migrated when every dimensional object in it has become its own ratio, and the algebra that follows is an algebra of pure numbers. **What is propagated is the quantity:** the symbol does not keep a dimension with a ratio parked beside it, the symbol *becomes* the ratio.

**Propagation is lawful because it is a substitution.** For two objects of the same dimension,

$$
(AB)^{P}=A^{P}B^{P},\qquad \left(\frac{A}{B}\right)^{P}=\frac{A^{P}}{B^{P}},\qquad (A\pm B)^{P}=A^{P}\pm B^{P},\qquad \left(A^{n}\right)^{P}=\left(A^{P}\right)^{n},
$$

and $f(x)\mapsto f(x^{P})$ for a function of one argument. The sum rule holds only because the two terms share a dimension; that is the same reason the term-by-term rule is not a stylistic preference.

**The test is one line: set every scale to 1 and read the equation back.** If what comes back is the equation the article started from, the ratio has propagated. If a scale is still printed, or one term of a display is a ratio and the next is a bare symbol, the read-back fails and the article is unfinished. The arithmetic says the number is right; the read-back says the *equation* is dimensionless.

**One table, and this is the master list.** Every dimension the corpus prints, and every composite the articles build from them, with its Planck unit and its Planck form. A dimension with no row of its own is a product of rows that have one, and its scale is the product of their scales; §*The Operation* applies that rule. The numerical value of each Planck unit is in *Physics Units and the Original Planck Units*, §*The Original Planck Units*, and is not repeated here.

| Object | Dimension | Planck unit | Planck form |
|---|---|---|---|
| position | $\mathrm{L}$ | $l_P$ | $r_{\imath}^{\,P}=r_{\imath}/l_P$ |
| coordinate time | $\mathrm{T}$ | $t_P$ | $r_t^{\,P}=r'_t/t_P$ |
| velocity | $\mathrm{L}\,\mathrm{T}^{-1}$ | $c_P=c$ | $v^{P}=v/c$ |
| acceleration | $\mathrm{L}\,\mathrm{T}^{-2}$ | $c/t_P$ | $a^{P}=a\,t_P/c$ |
| mass | $\mathrm{M}$ | $m_P$ | $m^{P}=m/m_P$ |
| moment of inertia | $\mathrm{M}\,\mathrm{L}^{2}$ | $m_Pl_P^{2}=hl_P/c$ | $I^{P}=I/(m_Pl_P^{2})$ |
| momentum | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $p_P=m_Pc=h/l_P$ | $p^{P}=p/p_P$ |
| wave number | $\mathrm{L}^{-1}$ | $k_P=1/l_P$ | $k^{P}=k\,l_P$ |
| frequency, decay rate | $\mathrm{T}^{-1}$ | $1/t_P$ | $\nu^{P}=\nu\,t_P$ |
| action | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h_P=E_Pt_P=h$ | $S^{P}=S/h$ |
| angular momentum, spin | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h$ | $J^{P}=J/h$ |
| force | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$ | $E_P/l_P$ | $F^{P}=F\,l_P/E_P$ |
| power | $\mathrm{E}\,\mathrm{T}^{-1}$ | $E_P/t_P$ | $\mathfrak P^{P}=\mathfrak P\,t_P/E_P$ |
| energy | $\mathrm{E}$ | $E_P$ | $E^{P}=E/E_P$ |
| temperature | $\Theta$ | $T_P=E_P/k_B$ | $T^{P}=T/T_P$ |
| entropy, heat capacity | $\mathrm{E}\,\Theta^{-1}$ | $k_B$ | $S_{\Theta}^{P}=S_{\Theta}/k_B$ |
| entropy density | $\mathrm{E}\,\mathrm{L}^{-3}\,\Theta^{-1}$ | $k_B/l_P^{3}$ | $s_{\Theta}^{P}=s_{\Theta}\,l_P^{3}/k_B$ |
| specific heat, specific entropy | $\mathrm{L}^{2}\,\mathrm{T}^{-2}\,\Theta^{-1}$ | $k_B/m_P$ | $c^{P}=c\,m_P/k_B$ |
| thermal conductivity | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-3}\,\Theta^{-1}$ | $k_B/(l_Pt_P)$ | $\kappa^{P}=\kappa\,l_Pt_P/k_B$ |
| energy density, pressure | $\mathrm{E}\,\mathrm{L}^{-3}$ | $E_P/l_P^{3}$ | $u^{P}=u\,l_P^{3}/E_P$ |
| mass density | $\mathrm{M}\,\mathrm{L}^{-3}$ | $m_P/l_P^{3}$ | $\varrho^{P}=\varrho\,l_P^{3}/m_P$ |
| areal mass density | $\mathrm{M}\,\mathrm{L}^{-2}$ | $m_P/l_P^{2}$ | $\Sigma^{P}=\Sigma\,l_P^{2}/m_P$ |
| number density | $\mathrm{L}^{-3}$ | $n_P=1/l_P^{3}$ | $n^{P}=n\,l_P^{3}$ |
| mass flow rate | $\mathrm{M}\,\mathrm{T}^{-1}$ | $m_P/t_P$ | $\dot m^{P}=\dot m\,t_P/m_P$ |
| area, cross section | $\mathrm{L}^{2}$ | $l_P^{2}$ | $\sigma^{P}=\sigma/l_P^{2}$ |
| volume | $\mathrm{L}^{3}$ | $l_P^{3}$ | $V^{P}=V/l_P^{3}$ |
| cross section times velocity | $\mathrm{L}^{3}\,\mathrm{T}^{-1}$ | $l_P^{3}/t_P$ | $\langle\sigma v\rangle^{P}=\langle\sigma v\rangle\,t_P/l_P^{3}$ |
| number flux | $\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $1/(l_P^{2}t_P)$ | $\Phi^{P}=\Phi\,l_P^{2}t_P$ |
| intensity, energy flux | $\mathrm{M}\,\mathrm{T}^{-3}$ | $E_P/(l_P^{2}t_P)$ | $I^{P}=I\,l_P^{2}t_P/E_P$ |
| power density | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-3}$ | $E_P/(l_P^{3}t_P)$ | $w^{P}=w\,l_P^{3}t_P/E_P$ |
| diffusivity, kinematic viscosity | $\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $l_P^{2}/t_P$ | $D^{P}=D\,t_P/l_P^{2}$ |
| dynamic viscosity | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-1}$ | $m_P/(l_Pt_P)$ | $\eta^{P}=\eta\,l_Pt_P/m_P$ |
| surface tension | $\mathrm{M}\,\mathrm{T}^{-2}$ | $m_P/t_P^{2}$ | $\gamma^{P}=\gamma\,t_P^{2}/m_P$ |
| specific energy, gravitational potential | $\mathrm{L}^{2}\,\mathrm{T}^{-2}$ | $c^{2}$ | $\Phi^{P}=\Phi/c^{2}$ |
| curvature | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ | $R^{P}=R\,l_P^{2}$ |
| gradient | $\mathrm{L}^{-1}$ | $1/l_P$ | $\nabla_\Phi^{\,P}=l_P\,\nabla_\Phi=\sum_{\imath}\vec e_{\imath}\,\partial/\partial r_{\imath}^{\,P}$ |
| Laplacian | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ | $\Delta_\Phi^{\,P}=l_P^{2}\,\Delta_\Phi=\sum_{\imath}\partial^{2}/\partial {r_{\imath}^{\,P}}^{2}$ |
| d'Alembertian | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ | $\Box_\Phi^{\,P}=l_P^{2}\,\Box_\Phi=\Delta_\Phi^{\,P}-\partial^{2}/\partial {r_t^{\,P}}^{2}$ |
| time derivative | $\mathrm{T}^{-1}$ | $1/t_P$ | $\partial/\partial t^{P}=t_P\,\partial/\partial t$ |
| measure, four-volume | $\mathrm{L}^{4}$ | $l_P^{4}$ | $d^{4}r^{P}$, with $\int d^{4}r=l_P^{4}\int d^{4}r^{P}$ |
| measure, time | $\mathrm{T}$ | $t_P$ | $dt^{P}$, with $\int dt=t_P\int dt^{P}$ |
| scalar field | $\mathrm{L}^{-1}$ | $1/l_P$ | $\Xi^{P}=l_P\,\Xi$ |
| spinor field | $\mathrm{L}^{-3/2}$ | $l_P^{-3/2}$ | $\psi^{P}=l_P^{3/2}\psi$ |
| Green's function, propagator | $\mathrm{L}^{n-4}$ | $l_P^{n-4}$ | $G^{P}=G\,l_P^{4-n}$ |
| charge | $\mathrm{Q}$ | $q_P=\sqrt{\epsilon_0hc}$ | $q^{P}=q/q_P$ |
| current | $\mathrm{Q}\,\mathrm{T}^{-1}$ | $q_P/t_P$ | $I^{P}=I\,t_P/q_P$ |
| charge density | $\mathrm{Q}\,\mathrm{L}^{-3}$ | $q_P/l_P^{3}$ | $\varrho_q^{P}=\varrho_q\,l_P^{3}/q_P$ |
| surface charge density | $\mathrm{Q}\,\mathrm{L}^{-2}$ | $q_P/l_P^{2}$ | $\sigma_q^{P}=\sigma_q\,l_P^{2}/q_P$ |
| current density | $\mathrm{Q}\,\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $q_P/(l_P^{2}t_P)$ | $J_{\imath}^{P}=J_{\imath}\,l_P^{2}t_P/q_P$ |
| electric dipole moment | $\mathrm{Q}\,\mathrm{L}$ | $q_Pl_P$ | $d^{P}=d/(q_Pl_P)$ |
| magnetic dipole moment | $\mathrm{Q}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $q_Pl_P^{2}/t_P$ | $\mu^{P}=\mu\,t_P/(q_Pl_P^{2})$ |
| gauge potential | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $A_P=p_P/q_P=h/(l_Pq_P)$ | $A_\mu^{P}=A_\mu/A_P$ |
| electric field | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}\,\mathrm{Q}^{-1}$ | $E_{\imath P}=F_P/q_P$ | $E_{\imath}^{P}=E_{\imath}/E_{\imath P}$ |
| magnetic field | $\mathrm{M}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $B_{\imath P}=E_{\imath P}/c$ | $B_{\imath}^{P}=B_{\imath}/B_{\imath P}$ |
| $H$ field, magnetisation | $\mathrm{Q}\,\mathrm{L}^{-1}\,\mathrm{T}^{-1}$ | $H_{\imath P}=h/(q_Pl_P^{2})=A_P/l_P$ | $H_{\imath}^{P}=H_{\imath}/H_{\imath P}$ |
| magnetic flux | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $h/q_P$ | $\Phi_B^{P}=\Phi_B\,q_P/h$ |
| vacuum permittivity | $\mathrm{Q}^{2}\mathrm{M}^{-1}\mathrm{L}^{-3}\mathrm{T}^{2}$ | $\epsilon_{0P}=q_P^{2}/(hc)$ | $\epsilon_0/\epsilon_{0P}=1$ |
| permeability | $\mathrm{M}\,\mathrm{L}\,\mathrm{Q}^{-2}$ | $\mu_{0P}=1/(\epsilon_{0P}c^{2})$ | $\mu_0/\mu_{0P}=1$ |
| impedance | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-2}$ | $Z_P=h/q_P^{2}=1/(\epsilon_0c)$ | $Z/Z_P=1$ |
| covariant derivative | of $\partial_\mu$ | $l_P$ | $D_\mu^{P}=l_PD_\mu=\partial_\mu^{P}+i\,\dfrac{q}{q_P}\,\dfrac{A_\mu}{A_P}$ |
| Fermi constant | $\mathrm{E}^{-2}$ | $E_P^{-2}$ | $G_F^{P}=G_FE_P^{2}$ |
| Lagrangian density | $\mathrm{E}\,\mathrm{L}^{-3}$ | $E_P/l_P^{3}$ | $\mathcal L^{P}=\mathcal L/(E_P/l_P^{3})$ |

**A composite takes the product of its rows, and the corpus prints no composite that needs a row of its own.** Pressure is the force row over the area row and is also the energy density row; a luminosity is the power row; a Hubble rate is the frequency row; a cosmological constant is the curvature row; $\langle\sigma v\rangle$ is the area row times the velocity row; a conductivity over a density is the diffusivity row; a power per volume is the power row over the volume row. Multiplying the rows multiplies their scales, and the product rule of §*What a Dimensionless Ratio Is* is what makes the composite ratio right.

**The dimensionless objects are absent from the table on purpose.** $\alpha$, $\beta=v/c$, an angle, a mass ratio, the $g$ factor, a strain, an efficiency and the argument of an exponential take no row and no scale; a row for them would divide a pure number by a Planck unit of a dimension it does not have.

**A velocity is the one row whose ratio was already written in the physics.** $c_P=c$, so $v^{P}=v/c$ is the $\beta$ the relativity articles carry; it was a ratio before the migration began. That row is the model for the rest: the migration does not create ratios, it makes explicit the ones the physics already had.

**A mass and a wave number are different rows.** $m^{P}=m/m_P$ and $k^{P}=k\,l_P$ are related by $k\,l_P=2\pi\,(p/p_P)$, and it is the $2\pi$ that must stay visible. When an article writes a mass where a wave number belongs — $\Box_\Phi-m^{2}$ — the letter there is $2\pi mc/h$, its ratio is $m\,l_P=2\pi(m/m_P)$, and the term is $4\pi^{2}(m/m_P)^{2}$. **This is the most frequent error in the corpus, and it is a row mixture, not an arithmetic slip.**

**The electromagnetic rows are the corpus's, and the charge scale carries no circle constant.** The set is unrationalized: Coulomb's law reads $F=q_1q_2/(\epsilon_0r^{2})$ and $\epsilon_0=1$, so $q_P=\sqrt{\epsilon_0hc}=4.701\,297\times10^{-18}\ \mathrm{C}$ is the unit and $q^{P}=q/q_P$. **$\epsilon_0$ is the anchor and $\mu_0$ is a whole number too:** $\epsilon_0=1$ and $\mu_0=1$, so $\mu_0\epsilon_0=1/c^{2}$ reads $1=1$ and $c$ needs no setting. With those settings $q_P$ reads $1$, which is the point of the unrationalized choice: nothing in the definition is a fraction and nothing in it is a circle constant. **The permittivity here is the unrationalized one,** $\epsilon_0=1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$, the SI value multiplied by $12.566\,370$, and $\mu_0=10^{-7}\ \mathrm{H\,m^{-1}}$; the SI pair $8.854\,188\times10^{-12}$ and $1.256\,637\times10^{-6}$ belongs to the same law with the sphere's area divided out, and using it here while keeping $q_P$ is the error the row exists to prevent. The solid angle of a sphere appears only in the flux form of the law, where it is geometry. The elementary charge is $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$, with $\alpha_u=e^{2}/(\epsilon_0hc)=1/861.023$; the familiar $1/137.036$ is $6.283\,185$ times larger, the factor being the full turn in the familiar denominator.

**The four components of the potential take one scale, because the corpus's temporal slot is a length.** $A_\mu$ carries $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ in all four slots — *Common Elements Conventions*, §*The Four-Vectors and the Currents* — so $A_P=p_P/q_P=h/(l_Pq_P)=3.478\,87\times10^{18}\ \mathrm{Wb\,m^{-1}}$ and $A_\mu^{P}=A_\mu/A_P$. A writing that puts the scalar potential in volts and the vector potential in $\mathrm{Wb\,m^{-1}}$ carries a factor $c$ between the two, and that factor stands on the page; it is not a second scale. The fields follow from the same unit: $E_{\imath P}=F_P/q_P=2.574\,30\times10^{61}\ \mathrm{V\,m^{-1}}$ and $B_{\imath P}=E_{\imath P}/c=8.586\,95\times10^{52}\ \mathrm{T}$, with $q_PE_{\imath P}=F_P$ and $q_PcB_{\imath P}=F_P$ the statements that the Planck charge in the Planck field feels the Planck force. **A field scale invented independently is the failure mode of this block:** it shows up as a coupling that is not a number.

**The constants that define the units are their own Planck units, exactly, and the charge anchor is $\epsilon_0$.**

| Constant | Dimension | Its Planck unit | Ratio |
|---|---|---|---|
| $c$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $c_P=l_P/t_P$ | $1$ |
| $h$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h_P=E_Pt_P$ | $1$ |
| $G$ | $\mathrm{M}^{-1}\mathrm{L}^{3}\mathrm{T}^{-2}$ | $G_P=l_P^{3}/(m_Pt_P^{2})$ | $1$ |
| $k_B$ | $\mathrm{E}\,\Theta^{-1}$ | $k_{BP}=E_P/T_P$ | $1$ |
| $\epsilon_0$ | $\mathrm{Q}^{2}\mathrm{M}^{-1}\mathrm{L}^{-3}\mathrm{T}^{2}$ | $\epsilon_{0P}=q_P^{2}/(hc)$ | $1$ |
| $\mu_0$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{Q}^{-2}$ | $\mu_{0P}=1/(\epsilon_{0P}c^{2})$ | $1$ |

**Setting them to 1 is therefore a consequence, not a convention.** The scales were built from these constants, so each is its own unit by construction; $c_P/c$, $h_P/h$, $G_P/G$, $k_{BP}/k_B$ and $\epsilon_{0P}/\epsilon_0$ each return $1.000\,000\,000\,000$, and no charge constant carries a circle constant, because the charge scale is $\sqrt{\epsilon_0hc}$ and a circle constant stands only in the sphere's solid angle. **What is not 1 is the reduced constant:** $h=1$ while $h/(2\pi)=0.159\,155\ldots$, so the $2\pi$ does not cancel and must appear wherever a reduced quantity is used:

$$
k\,l_P=2\pi\,\frac{p}{p_P},\qquad \omega^{P}=2\pi\,\nu^{P},\qquad m\,l_P=2\pi\,\frac{m}{m_P}\ \text{for a mass read as a wave number}.
$$

**The ratio that closes without a $2\pi$ is the pair that share a convention.** $E^{P}=\nu^{P}$ exactly, because $E=h\nu$ and $h=E_Pt_P$; the $2\pi$ enters only when the same energy is written on an angular frequency.

## The Operation

**The substitution is uniform, it changes no equation, and its goal is to propagate the dimensionless quantity through the equations rather than to name it at their edges.** The objects and their dimensionless forms are listed once in §*The Objects, and Their Dimensionless Forms*, and that list is the master; what follows is how it is applied. Every symbol that carries a dimension is divided by the scale of that dimension, and every constant *with a dimension* is replaced by its residue from *Physics Units and the Original Planck Units*, §*The Original Planck Units*, under *The residues*. Dimensionless constants are already pure numbers and are left as they are; the special cases below name them.

**Two operations and no others follow the substitution.** The exact scale identities of §*The Original Planck Units*, such as $l_P/m_P=G/c^{2}$, to cancel a constant against a scale; and the rearrangement needed to put the equation in ratio form. No term is dropped, and no form is simplified beyond what those two require. The Schwarzschild example below performs both, and it is the example that fixes what "no algebra" is allowed to mean here.

**The ratio is a name.** $\dfrac{m}{m_P}$ is read *the mass in Planck masses* and is written in full. It is never collapsed to a bare $m$ in this step, and never evaluated to a decimal inside an equation. §*What a Dimensionless Ratio Is* is the definition; what follows are its applications.

**The denominator is the Planck unit of the numerator's own dimension, and never another.** A mass is over $m_P$, an energy over $E_P$, a length over $l_P$, a time over $t_P$, a temperature over $T_P$. An energy over $m_P$ is not a ratio at all: it carries $\mathrm{L}^{2}\mathrm{T}^{-2}$ and is a velocity squared. The interlock $E_P=m_Pc^{2}$ makes the two numbers equal, and that is exactly why the error passes unnoticed, but a number that comes out right from a quotient of the wrong dimension is still the wrong quotient and it will be wrong the first time the interlock is not used.

**A sum or a difference is migrated term by term, each term over its own scale.** The rule is one symbol over one Planck unit, so $m_n-m_p$ does not become $(m_n-m_p)/m_P$ in one step; it becomes $m_n/m_P-m_p/m_P$, and only then is the difference taken. The same holds for a sum in a Lagrangian, a difference of energies, and a bracketed combination of two symbols. Combining first hides which symbols were migrated and by which scale.

**A pure number stands outside the ratio, and a scale never stands in front of a symbol.** The ratio is $m/m_P$ and it is one object; $2\pi$, $\alpha$ and any other pure number multiply it from the outside and are never folded into its numerator or denominator. The rule has two faces:

- Write $\dfrac{\alpha}{2\pi}\dfrac{m_P}{m_e}$, never $\dfrac{\alpha\,m_P}{2\pi\,m_e}$. The first states a pure number times a ratio; the second states a ratio of two products and the reader cannot see which factor is the ratio.
- Write $\dfrac{\lambda_{m_e}}{l_P}$, and divide that ratio by $2\pi$ where the article's quantity is $\lambda_{m_e}/(2\pi)$. Never $\dfrac{1}{l_P}\dfrac{\lambda_{m_e}}{2\pi}$, which puts a scale in front of a symbol — the same defect as $l_P^{2}\Box_\Phi$ — and buries the pure number inside the ratio.

**A derivative absorbs the scale of its own unit, and the operator that results is a new object.** This is the one case where the substitution cannot be done by putting a denominator under a symbol, and it is the case an article fails at most often. The scale of a length is $l_P$, so

$$
\frac{\partial}{\partial r_{\imath}}=\frac{1}{l_P}\,\frac{\partial}{\partial (r_{\imath}/l_P)},
$$

and a derivative of order $n$ absorbs $l_P^{\,n}$. Multiplying the operator by a power of $l_P$ and leaving it in front is **not** the substitution: it leaves a dimensionful factor beside a dimensionless claim, which is the same defect as writing $l_P^{2}m$ for $m/m_P$. The scale is carried inside the derivative, and the operator that carries it is a new, dimensionless operator.

**The dimensionless set is built from the ratios of the coordinates, and a superscript $P$ marks it.** One symbol, one meaning, applied to every object of this kind; the objects and their forms are listed once in §*The Objects, and Their Dimensionless Forms*, which is the master list and is not repeated here.

**Every power of $l_P$ in the table comes from the order of the derivative and from nothing else.** The gradient is first order and absorbs one power, the Laplacian and the d'Alembertian are second order and absorb two. A fourth-order operator absorbs four. An operator with a mixed order, such as $\partial_t\Delta_\Phi$, absorbs the sum.

**A field absorbs the scale of its own dimension, and the dimension must be declared before it can.** The canonical scalar carries $[\Xi]=\mathrm{L}^{-1}$, so $\Xi^{P}=l_P\Xi$. The dimension is read from the article's kinetic term, $\int d^{4}r\,\partial\Xi\,\partial\Xi$ being dimensionless in the action's units, and it is *not* inferable from the display alone: a field entering linearly and homogeneously, as in $(\Box_\Phi+m^{2})\Xi=0$, cancels every scale put on it and the equation fixes nothing. **When an article states no field dimension and its kinetic term does not settle it, the migration stops at that article.** The declaration is a physics statement and belongs to the author, not to this step.

**The covariant derivative is not a fourth rule: it is the test that the other two agree.** It has two terms, and both must carry the same absorbed power or the operator cannot be written at all. The derivative term takes the scale of its own coordinate, so the connection term must take the same one, and that fixes the Planck unit of the gauge potential with no freedom left:

$$
q_PA_P=p_P=\frac{h}{l_P},\qquad D_\mu^{P}=l_PD_\mu=\partial_\mu^{P}+i\,\frac{q}{q_P}\,\frac{A_\mu}{A_P},\qquad \frac{B_{\imath P}}{E_{\imath P}}=\frac{1}{c}.
$$

The scale $A_P=p_P/q_P=3.478\,87\times10^{18}\ \mathrm{Wb\,m^{-1}}$, and the product $q_PA_P=h/l_P$ is what makes the connection dimensionless, since $qA_\mu/h$ is an inverse length and $l_P$ is the unit of it. Both factors of the connection are ratios, so the term is a number and adds to $\partial_\mu^{P}$. An author who invents a different $A_P$ finds $D_\mu^{P}$ no longer equals $\partial_\mu^{P}$ plus a number, and the operator splits into two objects of different dimension. **That is the failure, and it is detected by the operator, not by inspection.**

**The two halves multiply, and the product is the ratio of the product's dimension.** The derivative takes one power of $l_P$ and the field takes one, so $D_\mu\Xi$ takes two and its ratio is $l_P^{2}D_\mu\Xi=(l_PD_\mu)(l_P\Xi)$. A ratio applied to each factor of a product gives the ratio of the product; this is what makes the operator and the field rules consistent instead of merely compatible, and it is why a vertex cannot pick up a scale from one factor and not the other.

**A gauge phase is a pure number and survives untouched.** The transformation multiplies a field by a phase, and a phase is dimensionless by construction, so the migrated field transforms by the same phase and the symmetry is preserved by the migration rather than checked after it. The charge $Q$ is a number for the same reason, and only $q$ and $A_\mu$ in the connection carry a dimension.

**An object that is dimensionful as a whole takes one overall ratio, and the ratio goes on the left.** A Lagrangian density, an action, an amplitude and a matrix element are not sums of independently scaled terms; they are single objects with a single dimension. Divide the whole display once, by the scale of that object, and write the result as a ratio outside. The scale factor on the left of an equation is legitimate; a power of $l_P$ on one term of a sum is not.

**The superscript $P$ is not the tilde.** The tilde of the corpus marks an algebra-valued object, $\tilde Q$, $\tilde R_\Phi$, $\tilde\nabla_\Phi$; it says the value is a biquaternion and has nothing to do with units. A superscript $P$ marks the Planck-normalised version of an object and says nothing about its algebra. $\tilde\nabla_\Phi$ is the biquaternionic gradient, still in $\mathrm{m^{-1}}$; $\nabla_\Phi^{\,P}$ is the same gradient in the ratios, dimensionless, and $\tilde\nabla_\Phi^{\,P}$ is both at once.

**The operator carries its scale in its definition, and its display carries none.** An article that introduces $\Box_\Phi^{\,P}$ writes the two lines that define it, $r_{\imath}^{\,P}=r_{\imath}/l_P$ and $\Box_\Phi^{\,P}=l_P^{2}\Box_\Phi$, once, and thereafter prints the dimensionless operator bare.

**Everything the operation needs is stated once, elsewhere.** The constants, the scales, the rule, the residues, the conversion factors and the rest-frame interlock are in *Physics Units and the Original Planck Units*, §*The Original Planck Units*; the dimension table is in its §*The Physics Dimensions*, and the glyph catalogue is in *Common Elements Conventions*. This note does not repeat them; it applies them and reports what the application finds.

## The Procedure

**Eight steps. The first is the field's dimension and the second is classification; those two are the hard ones, and the rest are mechanical.**

0. **Declare the field's dimension, or stop.** Read the kinetic term for the dimension of the field that appears in every display. A field whose dimension is stated nowhere and cannot be read from the kinetic term blocks the migration, because every correlator and every amplitude depends on it. Record the block and go to the next article.
1. **Classify every symbol.** Read the article's symbol table and mark each symbol as dimensional, dimensionless, or a constant. This is not conversion; it is the decision of what each symbol *is*, and it is where the procedure can go wrong.
2. **Build the substitution list.** One row per dimensional symbol from the dimension table of §*The Physics Dimensions*, and one row per constant from the residue table of §*The Original Planck Units*.
3. **Substitute in every display.** Replace each symbol by its ratio, keep the ratio visible, replace each dimensional constant by its residue, and keep the $2\pi$ written out. A derivative is the exception and takes the treatment above: it absorbs the scale of its coordinates and becomes the dimensionless operator of the table, never a scale in front. Then use the two operations above and nothing else.
4. **Convert every table.** Multiply each value by its conversion factor, name the scale in the column header, and check the row against the SI column, which is then removed.
5. **Convert the prose.** A value with a unit becomes a ratio plus the scale name: "the mass is $9.1\times10^{-31}\ \mathrm{kg}$" becomes "the mass is $1.670\times10^{-23}$ Planck masses", the number the worked example below computes exactly.
6. **Scan for unit tokens.** Both scans, given under *The Audit*. Read every hit, dismiss the symbol collisions, and the surviving count must be zero.
7. **Record the doubtful cases.** Every symbol that did not fall cleanly into step 1, every reading that could go two ways, every sentence whose meaning changed.

**The rule for a doubtful symbol.** If it has a dimension, it takes a ratio; if it has none, it does not. There is no third case. A symbol that seems to fall in a third case was misclassified in step 1, and the fix belongs in step 1, not later.

## When the Article Blocks the Migration

**Three blocks, and all three are reported rather than worked around.** A block is a statement about the article, not a licence to leave a dimensionful expression in place. The article stays as it is, the block is recorded in step 7, and the next article is taken.

**The field's dimension is undeclared.** Any article that writes a correlator, an amplitude, a vertex function or a functional integral needs the field's dimension, because those objects are built from powers of the field. If the kinetic term is present, the dimension is read from it and the block does not arise. If it is absent, the display cannot be migrated and the article waits.

**The display is malformed in the source.** A matrix whose row lengths differ, a bracket that closes nothing, a sum of objects of different rank: the migration multiplies every symbol by a scale and cannot repair an equation that does not add up, and a migrated display of a broken one hides the break under new notation. The break is reported and the article is not touched.

**The symbol is carrying two objects.** A letter that names a mass in one display and a wave number in the next has one dimension too many for step 1's single row. The case that recurs is $m$ inside $\Box_\Phi-m^{2}$: the box needs $m$ in $\mathrm{L}^{-1}$, so the letter there is the reduced wave number $2\pi mc/h$ and not the mass in kilograms. The ratio is then $m\,l_P$ and not $m/m_P$, and the two differ by $2\pi$. The collision is recorded, and the article's own notation is repaired before the migration, not during it.

## The Audit

**The rest-frame interlock of §*The Original Planck Units* must hold, and both scans must end at zero once the symbol collisions are read and dismissed.** A zero scan without the interlock is not yet a proof, and the interlock without a zero scan is not a conversion.

**The first scan finds a markup token,** $\mathrm{kg}$, $\mathrm{eV}$, $\mathrm{J}$, $\mathrm{cm}$ and the like:

```
grep -nE '\\mathrm\{(kg|g|mg|ug|km|cm|mm|nm|pm|fm|s|ms|ns|us|ps|fs|min|yr|kyr|Myr|Gyr|pc|kpc|Mpc|Gpc|ly|AU|K|J|eV|keV|MeV|GeV|TeV|Hz|kHz|MHz|GHz|mol|C|V|W|N|Pa|Wb|dyn|rad|sr|atm|barn|nb|pb|fb|mb)\}' ARTICLE.md
```

**The second scan finds a bare word after a display,** as in `$m = 1.67\times10^{-27}$ kg`:

```
grep -nE '\$\s+(kg|g|mg|GeV|MeV|TeV|keV|eV|cm|km|mm|nm|pm|fm|Hz|kHz|MHz|GHz|mol|J|K|s|ms|ns|us|ps|fs|min|yr|kyr|Myr|Gyr|pc|kpc|Mpc|Gpc|ly|AU|Wb|dyn|rad|sr|atm|nb|pb|fb|mb)\b' ARTICLE.md
```

**The second scan is the one that is easy to forget, and it catches real cases.** A check of the corpus found an article whose units were all markup tokens except one bare `kg` after a display; the first scan alone would have certified it as converted.

**Two units escape both scans, and both are read by hand.** $m$ is the mass and the metre, so $10^{-3}$ m and $\mathrm{m}$ pass both lists; $b$ is the barn and the colour label of the $b$ quark, so the base unit stays out of the lists and only its multiples are scanned. The corpus prints no tesla, gauss, henry, farad or siemens, so $T$, $G$, $H$, $F$ and $S$ stay out of the lists and are read as symbols. **A unit printed only as a multiple is scanned only as a multiple:** $nb$, $pb$, $mb$ and $fb$ are in both lists, and the tree-amplitude and precision articles print cross sections in $nb$ and $pb$ more often than any other dimensional number, so a scan built on the base units alone would pass them.

**The scans find units, and the criterion is wider than the scans.** A dimensionful object need not carry a token, and the four cases named under *Scope* carry none. The hand pass in step 6 therefore reads the article's symbol table, one row at a time, and every row that names a dimensional quantity must come out as a ratio. A zero token count with a symbol table still in dimensions is a failed migration that the scans call clean.

**The first scan over-reports by design, because a unit and a symbol share a letter.** $\mathrm{C}$, $\mathrm{W}$, $\mathrm{N}$, $\mathrm{V}$ and $\mathrm{Pa}$ are also a counting constant, work, a number, a volume and a word; $K$ is also a kernel label; $rad$ is also a subscript. Every hit is read: a hit that is a symbol is dismissed, and a hit that is a unit is a failure.

## Worked Examples

**Four cases, each chosen for a different failure mode.** Each one tests a part of the procedure the others do not.

### A Display Where a Scale Ratio Cancels the Constants

**Exercises:** substitution in a display that carries constants. The Schwarzschild radius is $r_s=2GM/c^{2}$.

**The substitution uses an exact ratio of scales,** $l_P/m_P=G/c^{2}$, so

$$
r_s=\frac{2GM}{c^{2}}=2M\,\frac{l_P}{m_P}\qquad\Longrightarrow\qquad \frac{r_s}{l_P}=2\,\frac{M}{m_P}.
$$

**What the case shows.** The constants did not have to be set to one by hand; the ratio of two scales removed them. The residues of $c$ and $G$ are both $1$, and the remaining $2$ is not a residue but the coefficient of the law.

**The numbers.** For ten solar masses, $M/m_P=3.646\times10^{38}$ and $r_s/l_P=7.291\times10^{38}$; multiplying by $l_P$ returns $2.954\times10^{4}\ \mathrm{m}$.

### A Display With No Numbers

**Exercises:** the absorption of a scale into a differential operator, which is the one case the bare ratio rule does not cover. The Klein-Gordon equation is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$, with $\Box_\Phi$ in $\mathrm{m^{-2}}$, $\nu_m=mc/h$ in $\mathrm{m^{-1}}$, and $\xi$ the real scalar of the field family.

**The operator takes the ratio of its coordinates, not a factor in front.** With $r_{\imath}^{\,P}=r_{\imath}/l_P$ and $r_t^{\,P}=r'_t/l_P$, each derivative brings $l_P^{-1}$ and the second-order box brings $l_P^{-2}$:

$$
\Box_\Phi^{\,P}=l_P^{2}\,\Box_\Phi=\Delta_\Phi^{\,P}-\frac{\partial^{2}}{\partial {r_t^{\,P}}^{2}},
\qquad
\nabla_\Phi^{\,P}=l_P\,\nabla_\Phi=\sum_{\imath}\vec e_{\imath}\,\frac{\partial}{\partial r_{\imath}^{\,P}} .
$$

**The wave number absorbs one power of $l_P$ and leaves the equation**, since $\nu_m l_P=m/m_P$ exactly. Every symbol that carried a dimension now carries the $P$, and no scale appears:

$$
\left(\Box_\Phi^{\,P}-4\pi^{2}\left(\frac{m}{m_P}\right)^{2}\right)\xi=0 .
$$

**The field absorbs nothing.** $\xi$ enters linearly and homogeneously, so a scale on it multiplies both terms and cancels; it is not fixed by the equation and takes no ratio. This is the classification of step one, and it is the only judgement in the display.

**What would have been wrong.** $l_P^{2}\Box_\Phi$ printed inside the equation, with the scale still visible in front of the operator, is the failure the master table exists to prevent: it is dimensionless, but it is not substituted, and a reader cannot tell it from a scale left behind by a mistake.

### A Display Where the Scales Do Not Stand in Front

**Exercises:** a measure, a product of operators and a correlator in one display, all three dimensionful, plus a $2\pi$ hidden by a reduced wave number. The LSZ reduction is written with $N=n+m$ external legs.

**The source display carries three kinds of dimensionful object.** Each $d^{4}r$ is a four-volume, each $(\Box_\Phi-m^{2})$ is an inverse length squared, and each field is an inverse length; the exponential phases are numbers and take nothing. Writing what each absorbs and leaving it in front is the failure, not the substitution:

$$
\int d^{4}r_j=l_P^{4}\int d^{4}r_j^{P},
\qquad
\Box_\Phi-m^{2}=\frac{1}{l_P^{2}}\Bigl(\Box_\Phi^{P}-4\pi^{2}\Bigl(\frac{m}{m_P}\Bigr)^{2}\Bigr),
\qquad
\Xi=l_P^{-1}\Xi^{P}.
$$

**These three lines are the definitions, and they belong above the display, once.** The display itself carries only the ratio variables, so no scale stands in front of an integral, an operator or a field:

$$
\frac{\langle p_{n+1}\cdots p_{n+m}|S|p_{1}\cdots p_{n}\rangle}{l_P^{\,N}}
=\Big[\prod_{j}\int d^{4}r_j^{\,P}\Big]\Big[\prod_{i}\int d^{4}r_i^{\,P}\Big]
\Big[\prod_{k}\bigl(\Box_\Phi^{P}-4\pi^{2}\bigl(\tfrac{m}{m_P}\bigr)^{2}\bigr)\Big]
\big\langle 0\big|T\,\Xi^{P}(r_1)\cdots\Xi^{P}(r_N)\big|0\big\rangle ,
$$

with $N=n+m$ and $\prod_{j}$ running over the outgoing legs and $\prod_{i}$ over the incoming ones.

**The leftover power is one overall factor and it is placed on the left.** With $[\Xi]=\mathrm{L}^{-1}$ the exponents are $+4N$ from the measure, $-2N$ from the boxes and $-N$ from the fields, so the display is homogeneous of degree $N$ and its ratio is the amplitude in Planck lengths. An overall factor is legitimate because it divides the whole object; a factor on one term of a sum is not.

**The $4\pi^{2}$ is the tell that the source wrote $h/(2\pi)$ and called it $1$.** The box needs $m$ in $\mathrm{L}^{-1}$, so the letter in $\Box_\Phi-m^{2}$ is the reduced wave number $2\pi mc/h$ and not the mass. Its ratio is $m\,l_P=2\pi\,m/m_P$, and the square brings $4\pi^{2}$. An author who migrates the term as $(m/m_P)^{2}$ has lost a $2\pi$ and cannot say where.

### A Table Where Every Row Must Reproduce the Division

**Exercises:** the table audit. An SI table of electron quantities becomes a table of ratios.

| Quantity | Ratio to its scale | Value | SI value (audit only) |
|---|---|---|---|
| Mass | $m/m_P$ | $1.669\,758\times10^{-23}$ | $9.109\,384\times10^{-31}\ \mathrm{kg}$ |
| Compton length | $\lambda_m/l_P$ | $5.988\,892\times10^{22}$ | $2.426\,310\times10^{-12}\ \mathrm{m}$ |
| Compton time | $t/t_P$ | $5.988\,892\times10^{22}$ | $8.093\,300\times10^{-21}\ \mathrm{s}$ |
| Rest energy | $E/E_P$ | $1.669\,758\times10^{-23}$ | $8.187\,106\times10^{-14}\ \mathrm{J}$ |
| Rest temperature | $T/T_P$ | $1.669\,758\times10^{-23}$ | $5.929\,897\times10^{9}\ \mathrm{K}$ |
| Wave number | $\nu_m l_P$ | $1.669\,758\times10^{-23}$ | $4.121\,484\times10^{11}\ \mathrm{m^{-1}}$ |

**The SI column is the step-4 scaffold and it does not survive.** It is kept here to check the row, and a migrated article prints only the ratio and its value. **What the case shows.** Every converted row must equal the SI value times the conversion factor, and equal the direct division. The mass, the energy, the temperature and the wave number are one number here, which is the rest-frame interlock of §*The Original Planck Units*; the reduced set would have put the wave number at that number over $2\pi$. The two routes are the audit; when they disagree, the factor was applied to the wrong unit.

## Special Cases of Application

**Edge cases of the rule, not conventions.** Each is a decision about *applying* the substitution, so it belongs here.

**An already dimensionless quantity is untouched.** The fine-structure constant, a velocity ratio the article already writes as $v/c$, an angle in radians, a mass ratio such as $m_e/m_p$, the argument of an exponential or a logarithm, and any ratio of two like quantities are numbers already. Dividing them by a scale would be an error.

**A counting unit is a number.** $\mathrm{mol}$ appears in a few articles. Amount of substance is a count of entities, so one mole is $6.022\,140\,76\times10^{23}$ entities, a pure number. No Planck scale exists for it and none is needed; the symbol is removed by multiplication by Avogadro's number.

**An angle is a ratio of lengths.** Radians are dimensionless and stay; degrees are multiplied by $\pi/180$ and then left alone.

**A product or power of units converts factor by factor.** $\mathrm{kg\,m\,s^{-1}}$ becomes the product of a mass ratio and a velocity ratio; $\mathrm{GeV^{4}}$ becomes the fourth power of an energy ratio; $\mathrm{eV\,cm^{-3}}$ becomes an energy ratio times an inverse volume ratio. The scale table of §*The Original Planck Units* applies to each factor.

**A pure number stays a pure number.** $4\pi$, $\sqrt{2}$, $\alpha$, and the group constants of the corpus's tables carry no dimension and take no scale.

**A constant that is already a ratio needs nothing.** Where an article writes $\alpha$ or $m_e/m_p$ directly, step one passes over it.

## The End State

**Nothing remains in metres, seconds, joules, kelvins or kilograms.** A migrated article prints no value in a unit of measurement: $6.9556\times10^{19}$ where it said $2.818\times10^{-15}\ \mathrm{m}$, $1.1384\times10^{-34}$ where it said $3.484\times10^{-12}\ \mathrm{MeV}$, $1.6698\times10^{-23}$ where it said $9.109\,384\times10^{-31}\ \mathrm{kg}$. The unit does not become a label on a number; it disappears, because the number already carries none.

**The SI column is a scaffold and it comes down.** It checks the arithmetic at conversion time — $r_e/l_P=\alpha m_P/(2\pi m_e)$ is wrong if the metre column disagrees — and the result goes into the commit message and the shard report, not into the article. A reader who finds $\mathrm{m}$ in a "migrated" article has found an unfinished one. The single permitted exception is a sentence that says what the article no longer does.

**The count is the meter, and the meter lives in the shard note.** The census, the token totals and the per-unit breakdown are in §*Progress* of *Migration Shards: Step One*: they are project state, not procedure, and they change every day. **The token count is a floor and not the work list.** The scan sees a markup token; it does not see a bare unit after a display, the two units that escape both lists, a table column headed "length in metres", or a number in prose written without either. The symbol table finds those, and an article with no token is not thereby an article with no dimension.

**The collapse is taken at the head, and it is the declaration.** Once $m_P$ is set to one the ratio has nothing left to carry, so $M/m_P$ and $M$ are the same number and the article writes $M$. The ratio is not a separate stage that a later step removes; it is the substitution that the declaration performs, and an article that writes $M/m_P$ after declaring the fold has written a one.

**The electrical setting is two rows, and it is not a second step.** The fold declares $\epsilon_0=1$ together with $c$, $G$, $h$ and $k_B$, and $\mu_0=1$ follows from $\mu_0\epsilon_0=1/c^{2}$; no rationalization factor is written and none is carried in a setting. The charge scale is read from Coulomb's law written without a rationalization factor, $F=q_1q_2/(\epsilon_0r^{2})$, so $q_P=\sqrt{\epsilon_0hc}$ and it reads $1$. The one residue that is not a whole number is the elementary charge, $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$, with $\alpha_u=1/861.023$.

**The norm does not change.** The temporal slot is a length because $ct$ is a length and the corpus already writes it that way; the fold makes $c$ read as one, it does not redefine the slot.

## Further Reading

- *Physics Units and the Original Planck Units*  -  §*The Physics Dimensions* the five dimensions, §*The Original Planck Units* the original set: the constants, the scales, the rule, the residues, the conversion factors and the interlock.
- *Common Elements Conventions*  -  the glyph catalogue, the operators and the observables.
- *Norm and Pairing Conventions*  -  the four norms and the sum of four squares.
- *Audit: The SI Base Dimensions*  -  the dimension-count scan that step one makes unnecessary and step two makes coarser.
- *The Three Wavenumbers of a Particle*  -  $\lambda_m$, $\lambda_\Phi$, $\lambda_t$ and the $2\pi$ bookkeeping used above.

