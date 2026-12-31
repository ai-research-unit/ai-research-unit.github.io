# __The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action: Fifteen Vorticities, a Four-Component Condensate and One Covariant Continuity (simplified)__

----> <a href="../articles_physics/su4-fluid-equations-from-the-primordial-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $\mathrm{SU}(4)$ action admits an exact fluid chart — fifteen connections read as fifteen vorticity potentials, the condensate's polar frame read as one velocity, the eight Weyl fields read as the source — and its mark is that the fluid is two objects where the eight earlier rungs had one, so every conservation law splits: the covariant statements hold, the ordinary ones fail, and the failure is one and the same term in all of them, the connection contracted with the field it transports.

This is a fluid-like chart and not a hydrodynamic limit: "Euler equation" is shorthand for the Yang–Mills equation, the velocity is an internal frame derivative, and the force slot is a momentum balance rather than a force law.

## The Load-Bearing Ideas

### 1. Two objects, where the eight rungs had one

At every earlier rung the vorticity is a function of the velocity — the Schrödinger rung's vanishes identically, the Klein–Gordon rung's is the field strength on the central class, the Dirac rung's is the frame's Maurer–Cartan form, the Proca rung's is the curl of the current — so the fluid has one field and one dynamics. Here the velocity $\Omega_{\imath}$ is built from $\Xi$'s frame and the vorticity $F_{a,\imath\jmath}$ from $A_{a,\imath}$, and the equation of motion is an equation for the vorticity, not for the velocity: the test is not "is the vorticity a curl" but "is there an equation for the vorticity," and only this rung passes it.

Three statements follow. The vorticity is not created, it is counted: no question of baroclinic generation arises, because in a first-order (Palatini) formulation the vorticity is initial data — in this second-order one the magnetic part $F_{ij}$ is determined by $A_i$ and the electric part $F_{i0}$ is the momentum conjugate to $A_i$, so the initial-data reading is exact only in the first-order formulation. The velocity has no separate equation but the off-diagonal half of the eigenvalue-label equation: because $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ contains $\partial_{\imath}U_{\mathrm{frm}}$, the kinetic term is a gauged nonlinear sigma model for the frame and its twelve physical modes carry second-order dynamics — not an algebraic constraint. And the current is the only *source term* on the Yang–Mills equation's right-hand side that carries the frame, though not the only coupling, since $\Omega$ already contains $A$.

### 2. The Euler equation, and the continuity that is covariant only

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=+g_4\,j_{a,\jmath},\qquad j_{a,\jmath}=\sum_f\bar\xi_f\mathbf{g}_{\jmath}t_a\xi_f+2i\operatorname{tr}\bigl((D_{\jmath}\Xi)[t_a,\Xi]\bigr),
$$

with $\varepsilon_{\imath}=(1,-1,-1,-1)$ the metric weights; the plus sign comes because the $\varepsilon_{\jmath}$ cancels between the terms and the matter piece's minus ends up on the left, which is why the current carries a lower index and no $\varepsilon$ of its own. Written out,

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=-\sum_{\imath}\varepsilon_{\imath}g_4f_{abc}A_{b,\imath}F_{c,\imath\jmath}+g_4j_{a,\jmath},
$$

so the ordinary divergence of the vorticity is not the current: the commutator is an extra stress, and the fluid statement is that the vorticity is transported by the flow, the transport term being the connection's action on it — in an abelian fluid that term is absent, the difference between a passive vorticity and one that carries the charge it responds to.

Taking the covariant divergence gives $\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0$, and it is on shell: what vanishes identically off shell is the covariant divergence of the left side, because $[D_{\imath},D_{\jmath}]\mathbb{F}_{\imath\jmath}=-ig_4[\mathbb{F}_{\imath\jmath},\mathbb{F}_{\imath\jmath}]=0$ — the reason being the commutator's, a matrix commuting with itself, and not the antisymmetry's, since two antisymmetric objects contracted need not vanish ($\operatorname{tr}(\mathbb{F}\mathbb{F})$ is the counterexample). And it is covariant, so it is not a conservation law:

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}j_{a,\imath}=i\,g_4\sum_{\imath}\varepsilon_{\imath}[A_{\imath},j_{\imath}]_a=-g_4\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}.
$$

The fluid exchanges charge with its own flow, and the exchange term is not small: it is the same order as the current, and it is literally the same term as the vorticity's extra stress — $-g_4f_{abc}A_bF_c$ against $-g_4f_{abc}A_bj_c$, one object, two occurrences, one reason: the connection is charged under itself.

### 3. The fifteen divergences are one object, and there is no charge

If a linear combination $\sum_a c_aj_{a,\imath}$ were ordinarily conserved, its divergence would have to vanish for every field, so $\sum_a c_af_{abc}=0$ for every pair $(b,c)$ — that is $[\sum_ac_at_a,t_b]=0$ for every $b$, so $\sum_ac_at_a$ would be central. $\mathfrak{su}(4)$ is simple and has no central element, so $c=0$: there is no ordinarily conserved combination of the fifteen, on shell, and the check is one line of structure constants rather than an enumeration. Above $M_{\mathrm{VR}}$ there is a current and no charge; the charge returns when the residual algebra does, and its count is the nine generators the condensate does not move.

### 4. The Gauss law is the constraint, and the fluid is not incompressible

The temporal component contains no second time derivative of $A_{a,t}$: gauge-invariantly it is a first-class constraint, fifteen of them, each generating a gauge transformation and each removing one canonical pair — two phase-space degrees of freedom — and it does not "determine $A_{a,t}$," which is the Lagrange multiplier conjugate to the constraint, fixed only after a gauge condition is imposed. In a gauge that solves it the Gauss law is elliptic, giving $A_{a,t}$ from the charge at once, which is the structure of an incompressible fluid with one difference that matters: the "instantaneous pressure" is gauge-dependent, a Coulomb-gauge reading and not a gauge-invariant statement. In an incompressible fluid the velocity's divergence vanishes and the pressure is the multiplier; here the *electric* divergence equals the charge, so what is fixed is the field's longitudinal part — the fluid is not incompressible, it is charge-constrained. The fifteen have no mass term — a mass term is not invariant — so nothing sets a divergence to zero and the constraint that survives is the Gauss law.

### 5. The condensate's eigenvalue chart: the article's one computation

With $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$, $U_{\mathrm{frm}}\in\mathrm{U}(4)$ and $P=\operatorname{diag}(\rho_1,\dots,\rho_4)$ real, the stabiliser is the four diagonal phases, so the frame has $16-4=12$ physical parameters, and with the four eigenvalue labels the count is $16$ — the scalar's real components, exactly. With $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ anti-Hermitian and $[\Omega,P]_{kl}=\Omega_{kl}(\rho_l-\rho_k)$,

$$
U_{\mathrm{frm}}^{\dagger}(D_{\imath}\Xi)U_{\mathrm{frm}}=\partial_{\imath}P+[\Omega_{\imath},P],\qquad \operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)=\sum_k\bigl(\partial_{\imath}\rho_k\bigr)^2+\sum_{k\ne l}\bigl|\Omega_{\imath,kl}\bigr|^2\bigl(\rho_k-\rho_l\bigr)^2,
$$

the cross term vanishing because $[\Omega,P]$ has zero diagonal.

Three results, and they are the article's. The eigenvalue labels and the frame decouple: the labels' gradients appear alone, with no cross terms and no connection. The connection reaches the frame and never the labels: every appearance of $A$ is inside $\Omega$, and $\Omega$'s off-diagonal entries are weighted by $(\rho_k-\rho_l)^2$, so the force couples to the flow's internal rotation and to nothing else. And the identity direction is invisible: shifting $A_{\imath}\to A_{\imath}+c_{\imath}\mathbb{1}$ leaves the off-diagonal entries unchanged, shifts the diagonal by $-ig_4c_{\imath}$, and enters only at $k=l$ where the weight is zero — the identity part of the vacuum's invisibility is a structural zero and not a small number. The centrifugal reading: for one complex scalar the same computation gives $(\partial\varrho)^2+\varrho^2(\partial\theta-gA)^2$ whose $\varrho(\partial\theta-gA)^2$ is the centrifugal term, and the display is its four-label version — the frame's rotation pushes the labels apart where the splitting is largest and does not act where they are equal.

### 6. Six heavy vectors are six stratified frame directions

Each unordered pair $(k,l)$ carries one complex off-diagonal entry, two real directions, twelve in all, and $4+12=16$. At $P_0=\operatorname{diag}(v,v,v,-3v)$ — the traceless direction, and therefore a below-VR evaluation — three pairs are split and three degenerate: the weight is nonzero on $(k,4)$, $k=1,2,3$, giving $3\times2=6$ real directions, and zero on $(1,2),(1,3),(2,3)$, another $6$.

The eating count is sign-blind; the weights are not: $(v-(-3v))^2=16v^2$ but $(v-3v)^2=4v^2$, and the physical mass is $g_4^2(\rho_k-\rho_l)^2$ with the signed eigenvalues, so $g_4^2\cdot16v^2$ on the signed branch — the $4v^2$ is what one gets by taking absolute values without also changing $P$, which changes the physics. So the fourth eigenvalue is a signed label and not a density: a traceless diagonal matrix with non-negative entries has all entries zero, and the branch with four non-negative eigenvalues is a different vacuum with a different degeneracy pattern. What survives automatically is the pattern of vanishing, hence the eating count, not the numbers.

The six split directions acquire the coefficient $g_4^2(\rho_k-\rho_l)^2$ on the off-diagonal connection components — schematic, the exact mass matrix being the restructuring's — and the arithmetic closes in the chart: $4$ labels $+\,6$ degenerate frame directions $=\,10$ surviving. So a heavy vector's mass is the frame's inertia against a density difference: a rotation where the fluid is uniform costs nothing, one where it is stratified costs $g_4^2(\rho_k-\rho_l)^2$ per unit field — the Higgs mechanism in fluid language, written in the eigenvalues and gauge-invariant by construction.

### 7. The equation of state, the helicity, and the source

Every invariant $\operatorname{tr}\Xi^n$ is $\sum_k\rho_k^n$, so $V$ is a function of the four eigenvalues and of nothing else — the six-term truncation $\mu_{\Xi}\sum\rho_k^2+\mu_s(\sum\rho_k)^2+\lambda_1\sum\rho_k^4+\lambda_2(\sum\rho_k^2)^2+\lambda_3(\sum\rho_k)^2\sum\rho_k^2+\lambda_4(\sum\rho_k)^4$, not the most general $Z_2$-even quartic, which would also allow $\operatorname{tr}\Xi\operatorname{tr}\Xi^3$; the six coefficients are free and the group does not fix them. So the equation of state is barotropic in the only sense available: no velocity enters it, and the baroclinic torque vanishes because $-\partial V/\partial\rho_k$ is a gradient — but the question is moot, since the vorticity is never generated here; the vanishing torque says the condensate cannot rotate its own vorticity. The pressure is null-free by construction, one per label, so a four-label fluid has four sound speeds, the eigenvalues of the Hessian — and the naive count is wrong: a general symmetric $4\times4$ Hessian has ten independent entries that six coefficients cannot fix, though at $P_0$ it is far more restricted, exactly: block-diagonal, a $2\times2$ block on the distinguished label and the sum of the equal three, plus a degenerate pair.

The helicity term: $\operatorname{tr}(\mathbb{F}\wedge\mathbb{F})$ is $\mathrm{d}\,\mathrm{CS}(A)$, a total derivative whose integral is quantised under standard boundary conditions, admitted by the group with a free coefficient $\theta_4$; in the abelian case $\int A\wedge\mathrm{d}A=\int\vec A\cdot\vec B$ is exactly the fluid's helicity, so $\theta_4$ is the coefficient of the flow's helicity — an identification and not a derivation, and a total derivative does not enter the local equations at all.

The eight Weyl fields enter only through $j_a$ and the Yukawa matrix: they are not a second fluid here, and the alternative chart of sixteen zitterbewegung flows is a different chart of the same action. The source rides the flow and exchanges with it, the Euler equation is not homogeneous, and at the eight rungs the source *was* the fluid while here the fluid is the vacuum's condensate and the source is matter — the rung's largest change of vocabulary.

### 8. What the rung adds, and what it does not claim

| rung | what the field is | the velocity | the vorticity | continuity |
|---|---|---|---|---|
| Schrödinger | a wavefunction | the phase gradient | zero, identically | the phase's equation |
| Klein–Gordon | a wavefunction | a four-gradient | the central class's field strength | the phase's equation |
| Dirac | a spinor | a frame element | the frame's Maurer–Cartan form | the phase's equation |
| Proca, free | the current | the field's direction | the curl of the current | the Lorenz condition, an identity |
| Proca, charged | the current, complex | the frame | the covariant curl | the covariant Lorenz condition |
| $\mathrm{SU}(4)$ | the vorticity's potential | the condensate's frame | the connection's curvature, dynamical | covariant, with the exchange as its failure |

The velocity's source moves from the field to the condensate, the vorticity moves from a derived quantity to a field with its own first-order equation, and continuity moves from a separate equation to an on-shell consequence; what does not change is that the equations come from varying an action and reading which term supplies which object. The mode count is the check, and it must be stated in the phase it is taken: symmetric, $15\times2+16+32=78$; broken, $9\times2+6\times3+10+32=78$, the total the same because the six scalars are the six longitudinal modes. And the reading constrains nothing — it is a change of chart of a transcribed action, whose content is the location of each object in a term, not a new equation; the chart's singularity at a level crossing and the restoration of the symmetry are the same point, which is why the chart is worth using.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The fluid pair and its flow line as beable are that reading; the continuity equation carries the density along the flow and the frequency statement is the empirical bridge the pair does not use.

## Five-Sentence Summary

1. The $\mathrm{SU}(4)$ action takes an exact fluid chart with four objects — four eigenvalue labels, one frame velocity $\Omega_{\imath}$, one curvature vorticity and one coupling — and that is the rung's mark: two objects where the eight rungs had one.
2. Because the flow carries the charge it responds to, the covariant continuity and Helmholtz statements hold while the ordinary ones fail by one and the same term, $-g_4f_{abc}A_b(\cdot)_c$, and no ordinarily conserved combination of the fifteen exists because $\mathfrak{su}(4)$ is simple.
3. The Gauss law is fifteen first-class constraints, an elliptic condition on the field's longitudinal part, so the fluid is charge-constrained rather than incompressible, since the fifteen have no mass term to set a divergence to zero.
4. The kinetic term's chart is the article's one computation, and it gives the label-frame decoupling, the connection's reach to the frame only, weighted by $(\rho_k-\rho_l)^2$, and the identity direction's structural invisibility.
5. Six split directions at $P_0=\operatorname{diag}(v,v,v,-3v)$ carry weight $16v^2$ and are the six heavy vectors below VR, the mass being the frame's inertia against a density difference, with $4+6=10$ surviving and the mode count $62$ in both phases.

## One-Sentence Version

The $\mathrm{SU}(4)$ action's fluid chart has a condensate frame for velocity and the curvature for vorticity, two independent objects, so its continuity is covariant and not conserved, its Gauss law constrains the field's divergence rather than zero, and its heavy vectors are frame directions stratified by an eigenvalue splitting.

## What This Simplification Omits

- The conventions section's full restatement, the proof details behind the $\varepsilon$-cancellation and the Helmholtz failure, the appendix convention check and symbolic Hessian, the objections section, the open questions, the summary, the notation table and further reading.

Kept: the scope statement; the two-object mark with the Palatini caveat; the dynamical-frame correction; the Euler equation with the sign argument and the current; the ordinary-divergence display; the on-shell continuity with the commutator reason; the exchange term as one object; the simplicity argument for no charge; the nine below VR; the Gauss-law count of fifteen and the not-incompressible distinction; the $16-4=12$ count; the kinetic-term display; all three chart results; the centrifugal reading; the pair count and $4+12=16$; the $16v^2$ against $4v^2$ correction; the signed-label statement; the mass as frame inertia; the six-term potential with the missing $Z_2$ invariant; the baroclinic mootness; four pressures and four sound speeds; the Hessian count; the helicity as total derivative and identification; the fermions as source only; the rung table; the $62$ count in both phases; and the decoration objection.
