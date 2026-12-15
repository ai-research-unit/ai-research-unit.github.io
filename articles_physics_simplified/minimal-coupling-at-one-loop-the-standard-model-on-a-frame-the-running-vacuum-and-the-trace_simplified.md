# __Minimal Coupling at One Loop: The Standard Model on a Frame, the Running Vacuum and the Trace (simplified)__


----> <a href="../articles_physics/minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The one-loop effective action of the Standard Model on a frame is the flat determinant with the whole broken-phase spectrum evaluated at a curvature-dependent vacuum, $v^{2}(R)=v^{2}-\xi R/\lambda$; every mass is the flat one times $v(R)/v$, so no ratio moves; the vacuum is restored at $R_c=\lambda v^{2}/\xi$; $\xi$ runs with a beta function proportional to $\xi-\frac16$, so the value the classical trace selects is a fixed point rather than a coincidence; and the four curvature couplings come out free in value and fixed in flow, with the Weyl coefficients $a=\frac{418}{45}$, $c=\frac{49}{30}$ and a one-loop vacuum energy dominated by the top.

**Symbols:** $\Gamma,\Gamma_1$ the effective action and its one-loop part, $\mu$ the subtraction point (not the Higgs mass parameter); $\Xi_{\mathrm{Hig}}$ the doublet with four real components, $v$ its vacuum expectation value, $v(R)$ the same on a frame, $\mu^{2}$ the mass parameter, $\lambda$ the quartic; $\xi$ the coefficient of $R\,H^{\dagger}H$, $R_c$ the restoration curvature, $\Delta m^{2}=\xi R$; $M_W,M_Z,m_h,m_f$ the masses, all proportional to $v(R)$; $\zeta$ the gauge parameter; $a$, $c$ the Weyl-anomaly coefficients; $b_0=9$ at $3.27\times10^{-23}$; $m_t=5.65\times10^{-18}$; $M_{\mathrm{VR}}$ the phase scale.

## The Load-Bearing Ideas

### 1. The vacuum moves, and it moves in one direction

$\xi RH^{\dagger}H$ shifts the Higgs mass parameter, so $\partial V/\partial h=0$ gives $v^{2}(R)=-(\mu^{2}+\xi R)/\lambda=v^{2}-\xi R/\lambda$. The two effects that make the shift are separated in the article: at fixed field the mass shifts by $+\xi R$, and the field at which the mass is read shifts by $3\lambda\delta v^{2}=-3\xi R$; their sum is $-2\xi R$, exactly $\delta(2\lambda v^{2})$. So the relation $m_h^{2}=2\lambda v^{2}$ is exact at every $R$.

### 2. Curvature rescales the electroweak scale and moves no ratio

Every mass is proportional to $v$, so $m_h^{2}/M_W^{2}=8\lambda/g^{2}$, $m_f/m_{f'}=y_f/y_{f'}$ and $M_W/M_Z=g/\sqrt{g^{2}+g'^{2}}$ are all $R$-independent. The companion article's "one parameter gives three masses" survives in the stronger form: a frame can make the electroweak scale heavier or lighter and cannot change what the Standard Model says about its ratios.

### 3. The shift has a critical value, and the two ends are both unusable

$v^{2}(R)$ vanishes at $R_c=\lambda v^{2}/\xi=-\mu^{2}/\xi$: electroweak symmetry restored by curvature, in a de Sitter frame for $\xi>0$ and an anti-de Sitter one for $\xi<0$. Today's $R\sim H_0^{2}$ makes the relative shift $10^{-88}$; inflation's $R\sim H^{2}$ with $\xi\sim10^{4}$ makes it $10^{28}$ and puts the linearised relation outside its domain. The result is exact in the middle and meaningless at both ends, and the article says so rather than quoting the middle.

### 4. The structure survives the frame; only the masses move

The frame enters the quadratic operator through the measure, through $G_{\imath\jmath}$, and through $\xi R$; the first two produce local $a_2$ terms and the third a mass shift, and neither adds a field. The $\zeta$-cancellation between Goldstones and ghosts holds at every $R$ because it holds at every $M_W^{2}$, and the ghost action is a scalar's, so it carries no spin connection.

### 5. $\xi$ runs, and the running strengthens the trace argument

$\beta_\xi\propto(\xi-\frac16)$ times the quartic, Yukawa and gauge combination the channel carries, because the $\xi$-divergence comes from the $\Box R$ and $R^{2}$ terms of $a_2$, both built from $\xi-\frac16$. So $\xi=\frac16$ is a fixed point: the theory does not fix the value, but it fixes the point, and the flow is logarithmic, so a large $\xi$ at inflation is still a large $\xi$ today.

### 6. The trace: two anomalies, four kinds of term

$\Theta=\sum_I\beta_I\partial\mathcal L/\partial g_I$ sums the classical trace $-(\partial H)^{2}(6\xi-1)-4V-\sum_f m_f\bar{\tilde\Xi}_f\tilde\Xi_f$, the QCD anomaly ($0.673$ of the gauge density at $3.27\times10^{-23}$, $0.144$ at $M_Z$), the Weyl anomaly and the $\beta_\xi RH^{\dagger}H$ term. The Weyl coefficients follow by addition over four real scalars, eight Dirac fields and twelve vectors:

$$
a=\frac{4+88+744}{90}=\frac{418}{45}\approx9.29,
\qquad
c=\frac{4+48+144}{120}=\frac{49}{30}\approx1.63 .
$$

Below VR the vacuum has $H^{\dagger}H\neq0$ and $V<0$, so the classical trace does not vanish and the geometric term is a correction to it — against the primordial phase, where the vacuum's trace is the geometric term alone.

### 7. The vacuum energy: the number behind the parent's table

With the quartic divergence absorbed by $\Lambda$ and the quadratic one by $1/G$, the finite remainder is dominated by the top, $\rho_\Lambda^{(1)}\approx\frac{12}{64\pi^{2}}(5.65\times10^{-18})^{4}\approx1.94\times10^{-71}$ with the bracket at one, which is $6.7\times10^{53}$ times the measured density — the parent's electroweak row, $9.1\times10^{53}$, computed rather than estimated. The divergences are absorbed by coefficients the theory already carries; the finite remainder is not, and the measured $\Lambda$ is a boundary condition fixed to fifty-three digits.

| result | tree level | one loop |
| --- | --- | --- |
| blindness, gauge row, vierbein | exact | exact |
| one parameter, three masses | yes | yes, at every $R$: no ratio moves |
| the vacuum | fixed at $v$ | $v(R)$, restored at $R_c$ |
| the trace's $\xi=\frac16$ | a value forced | a fixed point of the flow |
| the four curvature couplings | free | free in value, fixed in flow |
| the vacuum energy | cutoff-dependent estimate | a finite sum, $6.7\times10^{53}$ too large |

## What the Article Does Not Claim

It does not compute the constant in $\beta_\xi$, quoting the structure and declaring the constant. It does not claim the curvature shift is observable: it is a zero today and outside the linear regime at inflation. It does not solve the cosmological constant problem, and does not claim to worsen it: it locates the problem in the finite remainder. It does not resum the logarithm, and it does not vary the frame.

## Five-Sentence Summary

1. On a frame the Higgs mass parameter shifts by $\xi R$, so the vacuum moves to $v^{2}(R)=v^{2}-\xi R/\lambda$ and every mass follows it.
2. No mass ratio moves: $m_h^{2}/M_W^{2}=8\lambda/g^{2}$ at every curvature, so a frame rescales the electroweak scale and nothing else.
3. The shift vanishes above $R_c=\lambda v^{2}/\xi$, where the symmetry is restored by curvature — a zero today and past the linear regime at inflation.
4. $\xi$ runs with a beta function proportional to $\xi-\frac16$, so $1/6$ is a fixed point of the flow and the classical trace's selection survives quantisation as a fixed point rather than a value.
5. The trace carries the QCD anomaly at $0.673$, the Weyl coefficients $a=\frac{418}{45}$ and $c=\frac{49}{30}$, and a one-loop vacuum energy of $1.94\times10^{-71}$, which is $6.7\times10^{53}$ times the measured density.

## One-Sentence Version

Quantising the Standard Model on a frame turns the non-minimal coupling into a curvature-dependent electroweak scale with every mass ratio intact, makes $1/6$ a fixed point of the $\xi$ flow, and leaves the vacuum energy a finite, top-dominated number fifty-three orders too large.

## What This Simplification Omits

- The three named assumptions of the background and the account of the five spectrum types with the $\zeta$-cancellation at every $R$.
- The comparison table between the two phases' $a$, $c$, gauge anomalies and vacuum traces, and the discussion of why the trace has no single number.
- The eight checks and their exact arithmetic, and the further reading.

Kept: the claim; the symbol list; the vacuum shift with its two effects separated; the ratio invariance; the critical curvature and both ends' numbers; the structure-survives argument; the running and its fixed point; the trace's four kinds of term with $a$, $c$ and the QCD anomaly; the vacuum-energy number against the parent's row; the free-in-value, fixed-in-flow reading; and the survives/moves table.
