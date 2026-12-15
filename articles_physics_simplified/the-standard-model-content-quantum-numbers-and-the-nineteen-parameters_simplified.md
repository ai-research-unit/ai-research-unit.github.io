# __The Standard Model: Content, Quantum Numbers and the Nineteen Parameters (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Standard Model is a short list of objects and a short list of numbers: the group $SU(3)_c\times SU(2)_L\times\mathrm{U}(1)_Y$, fifteen Weyl fields per generation, twelve connections, one scalar doublet and nineteen parameters — and this article prints both lists, derives nothing, and decides nothing on behalf of the model.

The standing, named at the start because it is the strongest objection: every object below is standard theory, recorded in the corpus's symbols and tables, and nothing here is a framework result. The table is a checklist; its use is to say what a derivation would have to reproduce.

## The Load-Bearing Ideas

### 1. The group, and its two asymmetries

The group is a product and not a simple group: each factor carries its own coupling, its own connections and its own quantum number, and the model supplies no relation between the three couplings — that absence is why a mixing angle is a parameter rather than a number. The three couplings are written $g_s$ (strong), $g$ (weak isospin) and $g_{\mathrm Y}$ (hypercharge); the reference checklist calls them $g_3$, $g_2$, $g_1$, and the series avoids $g_1$ because the GUT-normalised convention gives it $\sqrt{5/3}\,g_{\mathrm Y}$.

A field is placed by three labels: the strong representation — triplet $3$, octet $8$ or singlet $1$; the weak representation — doublet $2$ or singlet $1$; and the hypercharge $Y$, fixed by the convention

$$
Ϙ=Y+T_3,
$$

with $Ϙ$ the electric charge in units of the elementary charge and $T_3$ the eigenvalue of the third weak-isospin generator, $T_3=\pm\tfrac12$ in a doublet and $0$ in a singlet; the reference checklist writes $Y_W=2Y$, twice this number, and that factor of two is the only difference.

Two features are structural, and both show in the subscripts: the $L$ on $SU(2)_L$ is a restriction, since the factor acts on left-handed fields and not right-handed ones — that is the chirality operator of the model; and $\mathrm{U}(1)_Y$ acts on the two values with different charges, $Y_L\neq Y_R$ for a given species. Together the two asymmetries forbid a bare fermion mass: a term $m\bar\Xi_{\mathrm{wfn}}\Xi_{\mathrm{wfn}}$ couples the two values and is not invariant under the product, so no fermion mass exists before symmetry breaking.

### 2. The matter content, counted in Weyl fields

Matter is counted in Weyl fields: a left-handed two-component field and separately its conjugate, which is right-handed — which is why the content is fifteen per generation and not a longer list; a Dirac field is two Weyl fields, and the antiparticles are the conjugates of the same fifteen, not fifteen more.

| Multiplet | $SU(3)_c$ | $SU(2)_L$ | $Y$ | $T_3$ | $Ϙ=Y+T_3$ | Weyl fields |
|---|---|---|---|---|---|---|
| $Q_L=(u_L,d_L)$ | $3$ | $2$ | $1/6$ | $+1/2$, $-1/2$ | $2/3$, $-1/3$ | $6$ |
| $u_R$ | $3$ | $1$ | $2/3$ | $0$ | $2/3$ | $3$ |
| $d_R$ | $3$ | $1$ | $-1/3$ | $0$ | $-1/3$ | $3$ |
| $L_L=(\xi_{\mathrm{neu},L},e_L)$ | $1$ | $2$ | $-1/2$ | $+1/2$, $-1/2$ | $0$, $-1$ | $2$ |
| $e_R$ | $1$ | $1$ | $-1$ | $0$ | $-1$ | $1$ |

The count is $6+3+3+2+1=15$: fifteen left-handed Weyl fields, twelve carrying a triplet index and three not, every non-singlet carrying fractional charge. The neutrino is the upper component of $L_L$ and has no right-handed partner in the minimal content — the reason the minimal model has massless neutrinos. The model has three generations identical in quantum numbers, so the table is the same three times with only the masses differing; with three generations the count is $45$ Weyl fields, and the number three is a discrete input the corpus accommodates but does not derive. Written as left-handed conjugates, as the anomaly conditions require, each right-handed field reverses its hypercharge: $\bar u_R$ carries $-2/3$, $\bar d_R$ carries $+1/3$, $\bar e_R$ carries $+1$.

### 3. The charge is not independent, and the anomaly conditions nearly fix the assignment

The charge is the sum $Ϙ=Y+T_3$, computed for every state in the table above. A chiral connection theory is consistent only if four anomaly coefficients vanish — $SU(3)_c^2\mathrm{U}(1)_Y$, $SU(2)_L^2\mathrm{U}(1)_Y$, $\mathrm{U}(1)_Y^3$ and the mixed gravitational one — and with the five hypercharges written $Y_Q,Y_u,Y_d,Y_L,Y_e$ they read

$$
2Y_Q-Y_u-Y_d=0,\qquad 3Y_Q+Y_L=0,
$$

$$
6Y_Q-3Y_u-3Y_d+2Y_L-Y_e=0,\qquad 6Y_Q^3-3Y_u^3-3Y_d^3+2Y_L^3-Y_e^3=0,
$$

while the fifth, $SU(3)_c^3$, vanishes identically because the triplet content of the quarks is vector-like, $2A(3)-A(3)-A(3)=0$. The three linear equations solve three hypercharges in terms of two: with $a=Y_u$ and $b=Y_d$,

$$
Y_Q=\frac{a+b}{2},\qquad Y_L=-\frac{3(a+b)}{2},\qquad Y_e=-3(a+b),
$$

and the cubic reduces to one equation in two unknowns, $a^3+b^3=7(a+b)^3$. It is homogeneous, so it fixes a ray and not a point: with $s=a+b$ and $t=a/s$ one gets $1-3t+3t^2=7$, that is $t^2-t-2=0$, with roots $t=2$ and $t=-1$, plus the branch $s=0$. The branches are the observed assignment at $k=\tfrac13$, namely $\tfrac{k}{2}(1,4,-2,-3,-6)$; the same assignment with $u$ and $d$ mislabelled; and $k(0,1,-1,0,0)$, excluded because it gives quark charges $\pm\tfrac12$ and lepton charges $\pm\tfrac12$. So the conditions fix the assignment up to one overall scale on each branch, and the observed charges select branch and scale. The cubic vanishes by cancellation and not by smallness: $6(1/6)^3=\tfrac{1}{36}$, $-3(2/3)^3=-\tfrac89$, $-3(-1/3)^3=+\tfrac19$, $2(-1/2)^3=-\tfrac14$ and $-(-1)^3=+1$, and the five fractions sum to zero exactly.

### 4. The connections and the scalar

The adjoint of the product gives $8+3+1=12$ connections, all massless before breaking, with the photon not yet distinguished from the hypercharge field; the two neutrals mix through the Weinberg angle, $Z_{\imath}=\cos\theta_WW_{\imath3}-\sin\theta_WB_{\imath}$ and $A_{\imath}=\sin\theta_WW_{\imath3}+\cos\theta_WB_{\imath}$, with $\tan\theta_W=g_{\mathrm Y}/g$. After breaking: eight gluons massless and confined, two charged $W$ at $M_W$, one $Z$ at $M_Z$, one photon massless.

The scalar is one complex doublet of $SU(2)_L$ with $Y=\tfrac12$, carrying four real components — two of charge $+1$ (the real and imaginary parts of $\omicron_{\mathrm{hgs},+}$) and two of charge $0$ (the real and imaginary parts of $\omicron_{\mathrm{hgs},0}$); the conjugate of $\omicron_{\mathrm{hgs},+}$ is not a fifth component. Three of the four are Goldstones — the two real parts of $\omicron_{\mathrm{hgs},+}$ and the imaginary part of $\omicron_{\mathrm{hgs},0}$ — and the fourth, $\mathrm{Re}\,\omicron_{\mathrm{hgs},0}$ after the shift, is the physical scalar $H$. The degree-of-freedom check closes: before breaking, twelve massless connections with two polarisations each give twenty-four and the doublet four, for twenty-eight; after, the eight gluons sixteen, the photon two, the three massive bosons nine, and the scalar one, for twenty-eight — the three Goldstone degrees having become longitudinal polarisations.

### 5. The nineteen parameters, with values and schemes

A parameter is a number in the Lagrangian whose value the model does not fix; a measured number the model computes is not a parameter — and a value without its scheme is not a number, since a quark mass is quoted at a scale and a coupling in a renormalisation scheme. The nine fermion masses are $m_e=1.6699\times10^{-23}$,
$m_\mu=3.4534\times10^{-21}$,
$m_\tau=5.8070\times10^{-20}$,
$m_u=7.0571\times10^{-23}$,
$m_d=1.5270\times10^{-22}$ and
$m_s=3.0611\times10^{-21}$ (all three light quarks in $\overline{\mathrm{MS}}$
at $\mu=6.535\times10^{-20}$),
$m_c=4.1426\times10^{-20}$ ($\overline{\mathrm{MS}}$ at $\mu=m_c$),
$m_b=1.3656\times10^{-19}$ ($\overline{\mathrm{MS}}$ at $\mu=m_b$)
and $m_t=5.6429\times10^{-18}$ (on shell, direct measurement).

The four mixing parameters are the CKM angles $\theta_{12}=13.0^\circ$, $\theta_{23}=2.4^\circ$, $\theta_{13}=0.2^\circ$ and the phase $\delta\simeq65^\circ$, all from global fits. The three couplings are $g_{\mathrm Y}=0.3574$, $g=0.6517$ and $g_s=1.221$, in $\overline{\mathrm{MS}}$ at $\mu=M_Z$. The vacuum angle is $|\theta_{\mathrm{QCD}}|<10^{-10}$;
the electroweak scale is $v=8.0458\times10^{-18}$, fixed by $G_F$ at tree level; and the scalar mass is $M_H=4.0874\times10^{-18}$. The vintage is one date: the nine masses, three angles and phase are the central values of the PDG 2022 averages, with uncertainties of order $10\%$ for $u$ and $d$, about $1\%$ for $s$, and below $1\%$ for $c$ and $b$.

The sectors add up as $9+4+3+1+1+1=19$: nine fermion masses, four mixing parameters, three couplings, one vacuum angle, one electroweak scale, one scalar mass. The same nineteen is regrouped as $3+1+2+13=19$ — three couplings, one vacuum angle, the two scalar parameters of the potential ($\mu^2$ and $\digamma_{\mathrm{qtc}}$, equivalently $v$ and $M_H$), and thirteen flavour numbers. The four of the mixing is a computation and not a convention: a $3\times3$ unitary matrix carries nine real parameters, rephasing absorbs $2N-1=5$ phases for $N=3$, leaving $9-5=4$ — which is why the phase is a parameter and not a basis choice. One worked use: $M_W=\tfrac12\hat g\,v$ and $M_Z=\tfrac12\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v$ are not parameters but follow from the couplings and $v$, and recomputing gives $M_W=2.6214\times10^{-18}$ and $M_Z=2.9898\times10^{-18}$ against the measured $1.4329\times10^{-25}$ and $2.9798\times10^{-18}$.

### 6. What the count leaves out, and what the algebra fixes

Neutrino masses: the minimal content has no right-handed neutrino, so the count is nineteen, but experiment requires masses, and adding them costs at least three masses, three lepton mixing angles and one Dirac phase — seven parameters, or eight with two Majorana phases — taking the count to twenty-six or twenty-seven. The QCD vacuum angle is a parameter with the bound $|\theta_{\mathrm{QCD}}|<10^{-10}$, and a mechanism setting it to zero would take the count to eighteen. Three discrete inputs are not in the count because they are not continuous: the group, the representation content of one generation, and the number of generations — the model explains none of them. And the nineteen carry no relation among their magnitudes: the electron and top masses differ by more than five orders of magnitude, and the electroweak scale sits about sixteen orders below the Planck scale, with nothing in the list explaining either gap.

The algebra fixes nothing in the list: the framework's minimal coupling supplies a central abelian factor with a charge parameter $q$, a connection, a covariant derivative and a curvature, and that parameter is free, bound to no second coupling, with no hypercharge assignment and no scalar sector derived. The framework's own parameters are not the model's — $q$, and the mass $m$ and constant $\nu_m$ of the massive equation, none of them among the nineteen and none fixed by the algebra either — so the framework is in the same position as the model it reformulates, with a different list. Varlamov's mass formula, in which masses are proportional to the dimensions of the Lorentz representations normalised to the electron, fixes no absolute scale, and the absolute scale is what a mass parameter is. The count is therefore the measure: the nineteen say how much the model does not explain, the framework inherits the whole count, and a reader asking whether the framework is a theory of the model or a language for it should ask which of the nineteen it fixes — the answer recorded here is none.

## Five-Sentence Summary

1. The model is a product group with three independent couplings, fifteen Weyl fields per generation, twelve connections, one doublet and nineteen parameters, and every item is standard theory.
2. The five multiplets carry hypercharges $1/6$, $2/3$, $-1/3$, $-1/2$, $-1$ and sum to fifteen Weyl fields, with three identical generations making forty-five.
3. The four anomaly conditions reduce to $a^3+b^3=7(a+b)^3$, fixing the hypercharge assignment up to one scale on each of three branches, of which the observed charges select the branch with $k=\tfrac13$.
4. The twelve connections and the four real scalar components balance twenty-eight degrees of freedom before and after breaking, and the nineteen parameters split $9+4+3+1+1+1$ with values, schemes and a stated vintage.
5. The count leaves out neutrino masses, the QCD angle's origin, three discrete inputs and all hierarchy, and the algebra fixes none of the nineteen.

## One-Sentence Version

The Standard Model's content is fifteen Weyl fields, twelve connections and one doublet with charges fixed by four anomaly conditions up to a scale, and its nineteen parameters — printed with values and schemes — are exactly what neither the model nor the biquaternion algebra explains.

## What This Simplification Omits

- The summary, notation table, further reading, the menu-sorting rationale, and the detailed derivations cross-referenced to the hypercharge-assignment, Weinberg-angle, anomaly and generation-count articles.

Kept: the claim and the headline count; the standing and the checklist purpose; the product-group argument and all three coupling symbols including the $g_1$ caution; the $Ϙ=Y+T_3$ convention with the $Y_W=2Y$ note; both asymmetries and the no-bare-mass consequence; the Weyl-field convention and the Dirac/conjugate remarks; the full five-row multiplet table; the $6+3+3+2+1=15$ sum and the $45$ three-generation count; the conjugate hypercharge reversals; all four anomaly equations, the identically vanishing fifth with $2A(3)-A(3)-A(3)=0$, the linear solution, the cubic $a^3+b^3=7(a+b)^3$, the quadratic $t^2-t-2=0$ with both roots and the third branch, all three branch readings, and the five-fraction arithmetic; the twelve connections with the mixing displays; the four scalar components with their fates; the $28=28$ count; all nineteen parameter values with schemes and the PDG 2022 vintage and uncertainty sizes; both regroupings; the $9-5=4$ mixing computation; the $M_W$/$M_Z$ recomputation against measured values; and the omissions and no-fixing sections in full.
