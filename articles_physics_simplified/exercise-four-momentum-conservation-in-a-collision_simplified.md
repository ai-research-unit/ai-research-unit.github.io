# __Exercise: Four-Momentum Conservation in a Collision (simplified)__

----> <a href="../articles_physics/exercise-four-momentum-conservation-in-a-collision.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** An isolated collision conserves four-momentum as the single $\mathbb{B}_\Phi$-valued equation $\tilde P_{\Phi,1}+\tilde P_{\Phi,2}=\tilde P_{\Phi,3}+\dots+\tilde P_{\Phi,n}$ (imaginary scalar and real vector parts), which is exactly energy and three-momentum conservation written once, is linear and frame-covariant, and from which the Mandelstam invariants $s,t,u$ (with $s$ the square of the total centre-of-momentum energy), the centre-of-momentum frame, and the production thresholds all follow.

## The Load-Bearing Ideas

### 1. One equation, four real conditions, and it is linear

Each four-momentum is $\tilde P_{\Phi,a}=m_a\tilde V_{\Phi,a}=iE_a/c\,e_t+\vec p_a$ with $\langle\tilde P_{\Phi,a}\rangle_{\natural}=-m_a^{2}c^{2}$ (the biquaternion norm), $E_a=\gamma_am_ac^{2}$ and $\vec p_a=\gamma_am_a\vec v_a$. Both sides of the conservation law lie in $\mathbb{B}_\Phi$ (imaginary scalar, real vector), a real four-dimensional subspace of the eight-real-dimensional algebra $\mathbb{B}$, so the single difference $i\delta_0e_t+\vec r_{12}$ vanishes iff its scalar and vector projections vanish separately:

$$
\mathrm{Sc}\bigl(\tilde P_{\Phi,\rm in}-\tilde P_{\Phi,\rm out}\bigr)=0\iff\sum_aE_a=\sum_fE_f,\qquad \mathrm{Vect}\bigl(\tilde P_{\Phi,\rm in}-\tilde P_{\Phi,\rm out}\bigr)=0\iff\sum_a\vec p_a=\sum_f\vec p_f .
$$

It is not a new law but the pair of standard laws, the compression being possible because energy and three-momentum are the scalar and vector components of one element; and no information is lost, since one $\mathbb{B}_\Phi$-valued equation with a real four-dimensional target is exactly four real equations.

The law is linear — it equates sums, not norms — and the norm does not commute with the sum, so applying $\langle\cdot\rangle_{\natural}$ gives only $\langle\tilde P_{\Phi,1}+\tilde P_{\Phi,2}\rangle_{\natural}=\langle\tilde P_{\Phi,3}+\dots\rangle_{\natural}$, the invariance of the total invariant mass. That consequence is strictly weaker: it fixes one number while four-momentum conservation fixes four, and two final configurations with the same total mass but different total momentum can both satisfy the norm condition while at most one conserves four-momentum. (For a $2\to2$ elastic collision at fixed $s$, all COM angles share $s$ and $t+u$, but only $\theta^*$ fixes the split of $t$ and $u$.)

Frame covariance is immediate: the rotor conjugation is real-linear and distributive, so

$$
\tilde P_{\Phi,\rm in,2}-\tilde P_{\Phi,\rm out,2}=\tilde U_{\mathrm{lor}}\bigl(\tilde P_{\Phi,\rm in}-\tilde P_{\Phi,\rm out}\bigr)\tilde U_{\mathrm{lor}}{}^{*},
$$

which vanishes whenever the difference in the first frame does — the invariant content is carried by the *element* $\tilde P_{\Phi,\rm in}-\tilde P_{\Phi,\rm out}$, not by its components. Translations of the Poincaré frame leave every $\tilde P_{\Phi,a}$ alone, since the four-momentum is built from $d\tilde R_\Phi/d\tau$, unchanged by a shift of origin, and the shift drops out of every interval. A conservation law checked only in the frame that suggested it is therefore not checked.

A trap in the parent's four-force. The parent defines $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde P_\Phi/d\tau$ by proper time; since $d\tau_a=dr'_t/\gamma_a$, summing two of these gives $\gamma_1d\tilde P_{\Phi,1}/dr'_t+\gamma_2d\tilde P_{\Phi,2}/dr'_t$, which equals the derivative of the total only when $\gamma_1=\gamma_2$. The conservation law is the vanishing of the *coordinate*-time derivative of the *total* four-momentum, and the parent's symbol cannot be carried over to several bodies without the $\gamma$ factors — a real gap for the present purpose.

### 2. The invariants, and the exact sum rule

With $s:=-c^{2}\langle\tilde P_{\Phi,1}+\tilde P_{\Phi,2}\rangle_{\natural}$, $t:=-c^{2}\langle\tilde P_{\Phi,1}-\tilde P_{\Phi,3}\rangle_{\natural}$ and $u:=-c^{2}\langle\tilde P_{\Phi,1}-\tilde P_{\Phi,4}\rangle_{\natural}$ (the invariant pairing being $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{\natural})$),

$$
s=(E_1+E_2)^{2}-(\vec p_1+\vec p_2)^{2}c^{2} :
$$

in the COM frame the momentum sum vanishes, so $s=W^{2}$ with $W=E_1^{*}+E_2^{*}$ the total COM energy, and by invariance $W=\sqrt{s}$ in every frame, the total invariant mass being $M_{\rm tot}=W/c^{2}=\sqrt{s}/c^{2}$. Expanding norms of differences using $\langle\tilde P_{\Phi,i}\rangle_{\natural}=-m_i^{2}c^{2}$,

$$
s=(m_1^{2}+m_2^{2})c^{4}-2c^{2}\langle\tilde P_{\Phi,1},\tilde P_{\Phi,2}\rangle,\quad t=(m_1^{2}+m_3^{2})c^{4}+2c^{2}\langle\tilde P_{\Phi,1},\tilde P_{\Phi,3}\rangle,\quad u=(m_1^{2}+m_4^{2})c^{4}+2c^{2}\langle\tilde P_{\Phi,1},\tilde P_{\Phi,4}\rangle .
$$

Adding the three, the conservation law in the form $\tilde P_{\Phi,2}=\tilde P_{\Phi,3}+\tilde P_{\Phi,4}-\tilde P_{\Phi,1}$ gives, by bilinearity, $\langle\tilde P_{\Phi,1},\tilde P_{\Phi,2}\rangle=\langle\tilde P_{\Phi,1},\tilde P_{\Phi,3}\rangle+\langle\tilde P_{\Phi,1},\tilde P_{\Phi,4}\rangle+m_1^{2}c^{2}$; the bracket of pairing terms is then $-m_1^{2}c^{2}$ and

$$
s+t+u=(m_1^{2}+m_2^{2}+m_3^{2}+m_4^{2})c^{4} .
$$

The sum rule is exact and rests only on the mass-shell relation and the linearity of the law — it fails if the law is weakened to equality of norms. For elastic scattering ($m_3=m_1$, $m_4=m_2$), with $E_1^{*2}=m_1^{2}c^{4}+p^{*2}c^{2}$,

$$
t=-2c^{2}p^{*2}(1-\cos\theta^{*}),
$$

irrespective of $m_2$; and if also $m_1=m_2=m$, then $u=-2c^{2}p^{*2}(1+\cos\theta^{*})$ and $s+t+u=4m^{2}c^{4}=4E^{*2}-4c^{2}p^{*2}$, which is $E^{*2}-p^{*2}c^{2}=m^{2}c^{4}$ rearranged.

Only $s$ is a mass. The construction $\langle\tilde P_\Phi\rangle_{\natural}=-M^{2}c^{2}$ with real $M\ge0$ presupposes a timelike (or null) four-momentum, which the total of a physical initial state is; $t$ and $u$ are norms of *differences* and carry no such guarantee — they can be negative, as they are at $\theta^{*}=90^{\circ}$, corresponding to spacelike momentum transfer with no real mass attached. The meaningful statements are $t\le0$ for elastic scattering with $m_1=m_3$ (since $1-\cos\theta^{*}\ge0$) and the sum rule.

### 3. The centre-of-momentum frame

Treating the total $\tilde P_\Phi=\tilde P_{\Phi,1}+\tilde P_{\Phi,2}$ as one body of mass $M_{\rm tot}=W/c^{2}$, with $\tilde P_\Phi\tilde P_\Phi^{\natural}=-W^{2}/c^{2}$, the parent's four-velocity-to-rotor relation gives

$$
\tilde U_{\rm CM}=\sqrt{-\frac{ic}{W}\tilde P_\Phi^{\natural}}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_V,\qquad \tilde U_{\rm CM}\tilde U_{\rm CM}^{\natural}=e_t ,
$$

a Hermitian element of $\mathbb{B}_\Psi$ with $\tanh\theta_{\mathrm{rpd}}=V/c$ the COM rapidity, and direct substitution gives

$$
\tilde U_{\rm CM}\tilde P_\Phi\tilde U_{\rm CM}^{*}=iM_{\rm tot}c\,e_t=i\frac{W}{c}e_t :
$$

the total four-momentum has been rotated until its vector part vanishes. The data return to the lab through the quaternion conjugate, $\tilde P_{\Phi,a}=\tilde U_{\rm CM}^{\natural}\tilde P_{\Phi,a}^{*}\overline{\tilde U_{\rm CM}}$, the boost of the same rapidity in the opposite direction. In the COM frame $\vec p_1^{*}+\vec p_2^{*}=0$ and $E_1^{*}+E_2^{*}=W$, and the mass-shell relations give

$$
E_1^{*}=\frac{s+m_1^{2}c^{4}-m_2^{2}c^{4}}{2\sqrt{s}},\qquad E_2^{*}=\frac{s+m_2^{2}c^{4}-m_1^{2}c^{4}}{2\sqrt{s}},\qquad p^{*2}c^{2}=\frac{\left[s-(m_1+m_2)^{2}c^{4}\right]\left[s-(m_1-m_2)^{2}c^{4}\right]}{4s},
$$

with $W\ge(m_1+m_2)c^{2}$ (equality iff the bodies are at relative rest), so the radicand is non-negative and $p^{*}=0$ exactly at threshold; the final pair obeys the identical formulas with $m_3,m_4$ and magnitude $k^{*}$, momenta back to back. Conservation fixes the magnitudes and the back-to-back configuration but leaves the COM scattering angle $\theta^{*}$ free — it must come from the dynamics or from measurement. The lab velocity of the COM frame is $\vec V=\vec Pc^{2}/E$ with $\gamma=E/W$, and $E_a=\gamma(E_a^{*}+\vec V\cdot\vec p_a^{*})$; the construction is undefined for a null total ($W=0$, massless collinear momenta), a degenerate case not treated. In the elastic case $k^{*}=p^{*}$, $E_3^{*}=E_1^{*}$, $E_4^{*}=E_2^{*}$: the bodies scatter back to back preserving each energy and the common momentum magnitude.

### 4. The production threshold

Production at rest in its own COM frame is the configuration of least total energy, so $1+2\to3+\dots+n$ is possible exactly when

$$
\sqrt{s}\ge\Bigl(\sum_{f\ge3}m_f\Bigr)c^{2},
$$

with equality when the final particles emerge with no relative kinetic energy; since $s$ is invariant the condition is frame-independent, as a threshold must be. For a fixed target ($\vec p_2=0$, $\langle\tilde P_{\Phi,1},\tilde P_{\Phi,2}\rangle=-E_1m_2$),

$$
s=(m_1^{2}+m_2^{2})c^{4}+2E_1m_2c^{2},\qquad E_{1,\rm thr}=\frac{\bigl(\sum_{f\ge3}m_f\bigr)^{2}-m_1^{2}-m_2^{2}}{2m_2}c^{2},\qquad T_{\mathrm{kin},1,\rm thr}=E_{1,\rm thr}-m_1c^{2}.
$$

For $p+p\to p+p+\pi_0$, with $m_p=3.0659\times10^{-20}$ and $m_\pi=4.4108\times10^{-21}$ so that $2m_p+m_\pi=6.5730\times10^{-20}$:

| quantity | fixed target | symmetric collider |
|---|---|---|
| required total energy | $E_{1,\rm thr}=3.9797\times10^{-20}$ | $E_{\rm beam,\rm thr}=3.2866\times10^{-20}$ |
| required kinetic energy | $T_{\mathrm{kin},1,\rm thr}=9.1383\times10^{-21}$ | $T_{\mathrm{kin,beam},\rm thr}=2.2053\times10^{-21}$ |

A projectile kinetic energy of $6.5353\times10^{-21}$ is below threshold ($\sqrt{s}=6.4503\times10^{-20}<6.5728\times10^{-20}$) and a beam of $9.8029\times10^{-21}$ is above it ($\sqrt{s}=6.6039\times10^{-20}$), while the threshold lies at the computed threshold value $9.1383\times10^{-21}$. In a symmetric collider the laboratory *is* the COM frame, $s=(2E)^{2}=4E^{2}$, so $E_{\rm beam,\rm thr}=\frac12\bigl(\sum_fm_f\bigr)c^{2}$, and the two kinetic energies stand as $9.1384\times10^{-21}$ against $2.2053\times10^{-21}$, a ratio of $4.14$. The origin is visible in the two expressions: $s$ grows only linearly in $E_1$ with one body at rest but quadratically in $E$ in a collider, so a fixed-target beam must spend most of its energy on the centre-of-mass motion, and only the invariant $s$ is available for production.

### 5. The numerical instance, in two frames

For equal masses $m_1=m_2=m$, $E_1=3mc^{2}$ along $\vec e_z$ on a stationary target:

$$
\tilde P_{\Phi,1}=i\,3m\,e_t+\sqrt{8}\,m\,\vec e_z,\qquad \tilde P_{\Phi,2}=i\,m\,e_t,\qquad \tilde P_\Phi=i\,4m\,e_t+\sqrt{8}\,m\,\vec e_z ,
$$

$$
s=16m^{2}-8m^{2}=8m^{2},\qquad W=2\sqrt{2}\,m=2.828427\,m,\qquad E_1^{*}=E_2^{*}=\sqrt{2}\,m=1.414214\,m,
$$

$$
p^{*}=\sqrt{E_1^{*2}-m^{2}}=m,\qquad V=\frac{p^{*}}{E_1^{*}}=\frac{1}{\sqrt{2}}=0.707107,\qquad \gamma=\sqrt{2}=1.414214 .
$$

The COM momentum is exactly $m$ in these units because $E_1^{*2}=2m^{2}$ and $m_1^{2}=m^{2}$; the numbers are chosen so the arithmetic is exact. With the COM scattering at $\theta^{*}=90^{\circ}$ in the $\vec e_x$–$\vec e_z$ plane, $\tilde P_{\Phi,3}^{*}=i\sqrt{2}\,m\,e_t+m\vec e_x$ and $\tilde P_{\Phi,4}^{*}=i\sqrt{2}\,m\,e_t-m\vec e_x$; boosting back with $\vec u_V=\vec e_z$, a particle with COM momentum transverse to $\vec V$ acquires lab momentum $\gamma p^{*}=\sqrt{2}m$ along $\vec V$ and energy $\gamma E^{*}=2m$, so

$$
\tilde P_{\Phi,3}=i\,2m\,e_t+m\vec e_x+\sqrt{2}\,m\vec e_z,\qquad \tilde P_{\Phi,4}=i\,2m\,e_t-m\vec e_x+\sqrt{2}\,m\vec e_z .
$$

The lab energies are $E_3=E_4=2m$ and the lab angles from $\vec V$ are $\tan\theta_3=\tan\theta_4=1/\sqrt{2}$, i.e. $\theta_3=\theta_4=35.2644^{\circ}$, so the opening angle is $\Theta=70.5288^{\circ}$. Adding, $\tilde P_{\Phi,3}+\tilde P_{\Phi,4}=i\,4m\,e_t+\sqrt{8}\,m\vec e_z=\tilde P_{\Phi,1}+\tilde P_{\Phi,2}$ exactly; in the COM frame it holds by construction, $\tilde P_{\Phi,1}^{*}+\tilde P_{\Phi,2}^{*}=\tilde P_{\Phi,3}^{*}+\tilde P_{\Phi,4}^{*}=i\,2\sqrt{2}\,m\,e_t$ — and that second frame is the one that did not suggest the law. The invariants are $s=8m^{2}$, $t=-2p^{*2}(1-\cos90^{\circ})=-2m^{2}$, $u=-2p^{*2}(1+\cos90^{\circ})=-2m^{2}$, so $s+t+u=8m^{2}-2m^{2}-2m^{2}=4m^{2}$, the sum rule with four equal masses.

### 6. The non-relativistic limit

For $\vec v_a\ll c$, $\tilde P_{\Phi,a}=i(m_ac+\frac12m_av_a^{2}/c)e_t+m_a\vec v_a+O(v^{3})$: the scalar part is $i/c$ times rest plus kinetic energy and the vector part the Newtonian momentum, so the single equation splits into the separate conservation of total rest-plus-kinetic energy and total Newtonian momentum — and since rest masses are separately conserved, into the Newtonian conservation of kinetic energy and momentum. Writing $E_1=m_1c^{2}+T_{\mathrm{kin},1}$ in the fixed-target $s$ gives $s=(m_1+m_2)^{2}c^{4}+2T_{\mathrm{kin},1}m_2c^{2}$, and at threshold $s=M_{\rm out}^{2}c^{4}$ so

$$
T_{\mathrm{kin},1,\rm thr}=\frac{M_{\rm out}^{2}-(m_1+m_2)^{2}}{2m_2}c^{2}\approx\frac{(m_1+m_2)\delta m}{m_2}c^{2}
$$

for $M_{\rm out}=m_1+m_2+\delta m$: the projectile supplies the mass excess, diluted by the recoil of the heavy target. For $p+p\to p+p+\pi_0$ this gives $2m_\pi c^{2}=8.8226\times10^{-21}$, within $3.5\%$ of the exact $9.1383\times10^{-21}$, the correction being the target's recoil kinetic energy that the approximation neglects. For elastic equal-mass scattering,

$$
\tan\theta_3=\frac{\sin\theta^{*}}{\gamma(1+\cos\theta^{*})}\to\tan\frac{\theta^{*}}{2},\qquad \tan\theta_4=\frac{\sin\theta^{*}}{\gamma(1-\cos\theta^{*})}\to\cot\frac{\theta^{*}}{2},
$$

so $\theta_3+\theta_4\to\pi/2$: right angles, the Newtonian result; the relativistic opening angle is always less than $\pi/2$, the deficit growing with $\gamma$ — at $T_{\mathrm{kin},1}=2mc^{2}$ the instance gives $70.53^{\circ}$, $19.5^{\circ}$ below, so the limit is nowhere near valid at twice the rest energy, while for $T_{\mathrm{kin},1}\ll mc^{2}$ the corrections are of order $V^{2}/c^{2}\sim T_{\mathrm{kin},1}/(mc^{2})$.

## What the Exercise Does Not Claim

- The conservation law is not stated in the parent, which treats a single particle; it is supplied here, and no derivation from translation invariance is attempted (that belongs to a planned companion).
- The parent's four-force cannot be summed across bodies without the $\gamma_a$ factors, and the parent's invariant-mass construction covers only the timelike total, not the crossed $t$ and $u$.
- $t$ and $u$ are not masses: they can be negative, and no real mass is extracted from them.
- The norm consequence is weaker than the law and does not replace it.
- The null-total case $W=0$ is not treated, and four-momentum conservation leaves $\theta^{*}$ undetermined — the angle is not predicted.
- The star-to-lab rotor convention is inherited, not a new finding: the rotor with $+\vec u_V$ carries lab to COM, so the return is generated by the conjugate.

## Five-Sentence Summary

1. Four-momentum conservation is one $\mathbb{B}_\Phi$-valued linear equation that is exactly energy and three-momentum conservation, is preserved by every Lorentz rotor and translation, and whose norm consequence is strictly weaker than itself.
2. From it follow the invariants $s=-c^{2}\langle\tilde P_{\Phi,1}+\tilde P_{\Phi,2}\rangle_{\natural}$, $t$ and $u$, with the exact sum rule $s+t+u=(m_1^{2}+m_2^{2}+m_3^{2}+m_4^{2})c^{4}$ and, for elastic scattering, $t=-2c^{2}p^{*2}(1-\cos\theta^{*})$.
3. The rotor $\tilde U_{\rm CM}=\sqrt{-(ic/W)\tilde P_\Phi^{\natural}}$ carries the lab to the COM frame, rotating the total four-momentum to $i(W/c)e_t$, and fixes the COM energies and momentum magnitudes while leaving the scattering angle free.
4. Production needs $\sqrt{s}\ge(\sum_fm_f)c^{2}$; a fixed target needs $9.1383\times10^{-21}$ of kinetic energy for $p+p\to p+p+\pi_0$ where a collider needs $2.2053\times10^{-21}$ per beam, a ratio of $4.14$ from the linear versus quadratic growth of $s$.
5. The equal-mass instance with $E_1=3mc^{2}$ and $\theta^{*}=90^{\circ}$ gives $s=8m^{2}$, $W=2\sqrt{2}m$, $p^{*}=m$, $V=1/\sqrt{2}$, $\gamma=\sqrt{2}$, lab angles $35.2644^{\circ}$ and opening angle $70.5288^{\circ}$ with $s+t+u=4m^{2}$, and the non-relativistic limit recovers Galilean conservation and the right-angle emergence.

## One-Sentence Version

Four-momentum conservation in a collision is a single linear biquaternion equation that carries energy and momentum together, yields the invariants, the centre-of-momentum frame and the thresholds, and proves its own consistency by holding in a frame that did not suggest it.

## What This Simplification Omits

- The introduction's account of assumed conventions, the detailed algebra of the bilinear expansion in the sum-rule proof beyond the key substitution, the remark on counting complex versus real dimensions beyond the one line kept, and the Summary of Notation and Further Reading sections.

Kept: the four-momentum, four-velocity and mass-shell definitions with the pairing; the conservation law as one equation with the four real conditions, the dimension count, the linearity, the weak norm consequence with the fixed-$s$ remark, the rotor covariance, the translation argument and the "checked only where suggested" warning; the four-force $\gamma$ trap; the definitions of $s$, $t$, $u$, the $s=W^{2}$ identification, the pairing expressions, the sum-rule derivation and its exactness, the elastic $t$ formula and the $u$ companion, the $s+t+u=4E^{*2}-4c^{2}p^{*2}$ rearrangement and the spacelike-$t$ discussion with $t\le0$; the COM rotor with its Hermiticity, the rotation to $i(W/c)e_t$, the conjugate return, the energies, momentum magnitudes, threshold radicand, free angle, $\vec V$, $\gamma=E/W$ and $E_a$ formula with the null-total exclusion; the threshold condition, fixed-target $s$ and $E_{\rm thr}$ formula, the $p+p\to p+p+\pi_0$ numbers in both configurations with the two test energies and the $4.14$ ratio; the full numerical instance with all values, angles and the two-frame check; the non-relativistic expansion, the mass-excess formula, the threshold comparison with its $3.5\%$, the angle limits and the $19.5^{\circ}$ deficit; and all six disclaimers.
