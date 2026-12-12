# __Exercise: The Electromagnetic Field of a Uniformly Moving Charge (simplified)__

----> <a href="../articles_physics/exercise-the-electromagnetic-field-of-a-uniformly-moving-charge.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a charge in uniform motion the retarded position is available in closed form and gives the field about the present position, $\vec E=\frac{ϙ}{4\pi\epsilon}\frac{(1-\beta^2)\vec d}{D^3}$ with $D=\sqrt{d_\parallel^2+(1-\beta^2)d_\perp^2}$ and $\vec B=\vec v\times\vec E$ — a field of electric type, not null, with no radiation.

**Symbols:** $ϙ$ the charge, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the constant velocity, $\gamma=1/\sqrt{1-\beta^2}=\cosh\theta_{\mathrm{rap}}$; $\vec d$ the present separation from the charge's present position, $d=|\vec d|$, $\vec u_d=\vec d/d$; $\vec u_{\mathrm{rap}}=\vec v/v$; $d_\parallel=\vec u_{\mathrm{rap}}\cdot\vec d$ and $\vec d_\perp=\vec d-d_\parallel\vec u_{\mathrm{rap}}$ with $d_\perp^2=d^2-d_\parallel^2$; $\vec R$ the retarded separation, $R=|\vec R|$, $\vec u_R=\vec R/R$; $\kappa=1-\vec u_R\cdot\vec v$, $D=R\kappa$; $\theta$ the angle between $\vec d$ and $\vec v$; $E_C=\frac{ϙ}{4\pi\epsilon d^2}$.

## The Load-Bearing Ideas

### 1. The retarded position in closed form

For constant velocity the worldline integrates to give $\vec R=\vec d+\vec v R$: the emission point is the present position minus $\vec v R$, so the retarded and present positions differ by that offset. Squaring, $R^2=d^2+2\beta d_\parallel R+\beta^2R^2$, gives $(1-\beta^2)R^2-2\beta d_\parallel R-d^2=0$, whose physical root is $R=\frac{\beta d_\parallel+\sqrt{\beta^2d_\parallel^2+(1-\beta^2)d^2}}{1-\beta^2}$, the other branch being non-positive. Then $D=R\kappa=R(1-\beta^2)-\beta d_\parallel=\sqrt{\beta^2d_\parallel^2+(1-\beta^2)d^2}=\sqrt{d_\parallel^2+(1-\beta^2)d_\perp^2}=\sqrt{d_\parallel^2+d_\perp^2/\gamma^2}$, and two present-position identities follow: $\vec u_R-\vec v=(\vec R-R\vec v)/R=\vec d/R$ and $\vec u_R\cdot\vec d=D$. The offset is not small: for $\vec v=0.9(1,1,1)/\sqrt3$ with the charge at $\vec v r_t^{\prime}$, the case gives $R=2.362563$, $\kappa=0.910632$, $D=2.151426$, $d=3.0175$ and $\beta R=2.1263$ — the emission event is $2.13$ away while the field point is $3.02$ away, about $70\%$ of $d$.

### 2. The key identity, and the field about the present position

The whole exercise turns on $\vec u_R-\vec v=\vec d/R$: the retarded combination in the parent's velocity field is parallel to the present separation. Substituting into $\vec E_v=\frac{ϙ}{4\pi\epsilon}\frac{(1-\beta^2)(\vec u_R-\vec v)}{\kappa^3R^2}$ gives $\vec E=\frac{ϙ}{4\pi\epsilon}\frac{(1-\beta^2)\vec d}{\kappa^3R^3}=\frac{ϙ}{4\pi\epsilon}\frac{(1-\beta^2)\vec d}{D^3}$, so the field points radially away from the charge's present position although it propagated from the retarded one; and $\vec u_R\times\vec E=\vec v\times\vec E$ because $\vec E\parallel\vec d$, so $\vec B=\frac{1}{c}\vec u_R\times\vec E=\vec v\times\vec E$ and $\vec B\perp\vec E$. Since $d\vec v/dt_{\mathrm{ret}}^{\prime}=0$ identically, the acceleration field vanishes at every event and the uniform field is entirely the velocity field. At fixed direction $\vec u_d$, $D=d\sqrt{\cos^2\theta+\sin^2\theta/\gamma^2}$ is proportional to $d$, so $|\vec E|=\frac{ϙ}{4\pi\epsilon}\frac{1-\beta^2}{d^2(\cos^2\theta+\sin^2\theta/\gamma^2)^{3/2}}\propto 1/d^2$; the surfaces of constant $\xi_{\mathrm{scp}}=\frac{ϙ}{4\pi\epsilon D}$ are the Heaviside ellipsoids $d_\parallel^2+d_\perp^2/\gamma^2=D_0^2$, with semiaxis $D_0$ along the motion and $\gamma D_0$ transverse.

### 3. The non-relativistic limit has no linear term

With $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the field is $\vec E=\frac{ϙ}{4\pi\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\,\vec d}{(d_\parallel^2+d_\perp^2\operatorname{sech}^{2}\theta_{\mathrm{rap}})^{3/2}}$ and $\vec B=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\times\vec E$, so the whole anisotropy is the one angle. As $\beta\to0$, that is $\theta_{\mathrm{rap}}\to0$, $D\to d$ and $1-\beta^2\to1$, so $\vec E\to\frac{ϙ}{4\pi\epsilon}\vec u_d/d^2$ and $\vec B\to0$: Coulomb's law, with the magnetic field vanishing as $\beta$ and the retarded position converging to the present one. Writing $D=d\sqrt{1-\beta^2\sin^2\theta}$, the correction is $|\vec E|/E_C=\frac{1-\beta^2}{(1-\beta^2\sin^2\theta)^{3/2}}=1+\beta^2(\frac32\sin^2\theta-1)+O(\beta^4)$ — no term linear in $\beta$, because the field depends on the velocity only through $\beta^2$ and the fixed direction $\vec u_{\mathrm{rap}}$. The maximum relative deviation from Coulomb over the sphere, at $\beta=0.1,\,0.01,\,0.001$, equalled $\beta^2$ to six decimals, attained at $\theta=0$.

### 4. The ultrarelativistic limit is a transverse pancake

With $d_\parallel=d\cos\theta$ and $d_\perp=d\sin\theta$, $|\vec E|=\frac{ϙ}{4\pi\epsilon d^2}\frac{1}{\gamma^2(1-\beta^2\sin^2\theta)^{3/2}}=\frac{ϙ}{4\pi\epsilon d^2}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{(1-\tanh^2\theta_{\mathrm{rap}}\sin^2\theta)^{3/2}}$. At $\theta=\pi/2$ the factor is $1/(\gamma^2(1-\beta^2)^{3/2})=\gamma$, so the transverse field exceeds the Coulomb field at the same distance by $\gamma$; at $\theta=0$ it is $1/\gamma^2$. Near the transverse plane, with $\delta$ the angular offset, the profile is $\frac{1}{\gamma^2(\delta^2+\gamma^{-2})^{3/2}}$, so the half-maximum condition gives $\delta_{1/2}^2=(2^{2/3}-1)/\gamma^2$ and $\delta_{1/2}=\frac{\sqrt{2^{2/3}-1}}{\gamma}\approx\frac{0.766}{\gamma}$: the field is concentrated into a pancake of angular half-width $\sim1/\gamma$ about the plane perpendicular to the motion. At fixed impact parameter $b=d_\perp$ the transverse peak is $\gamma ϙ/(4\pi\epsilon b^2)$, while $E_\parallel=\frac{ϙ}{4\pi\epsilon}\frac{(1-\beta^2)d_\parallel}{(d_\parallel^2+b^2/\gamma^2)^{3/2}}$ is maximal at $|d_\parallel|=b/(\sqrt2\gamma)$ with $\max|E_\parallel|=\frac{0.3849ϙ}{4\pi\epsilon b^2}$, so the ratio to the transverse peak is $0.3849/\gamma\to0$. That is the precise sense in which the ultrarelativistic field becomes purely transverse — a statement about the pancake at fixed impact parameter, not about every direction, since at fixed $\theta$ the longitudinal fraction is $\cos\theta$ for every $\gamma$.

### 5. Present-position Coulomb is not the answer, and the field is not null

The true field points along $\vec d$, which tempts a Coulomb formula about the present position; it is $\vec E=\Lambda(\theta)\vec E_{C,\text{present}}$ with $\Lambda(\theta)=\frac{1-\beta^2}{(1-\beta^2\sin^2\theta)^{3/2}}=\frac{(1-\beta^2)d^3}{D^3}$, running from $1/\gamma^2$ along the motion to $\gamma$ in the transverse plane. At $\beta=0.9$ that factor is $0.190$ along the motion, $0.267$ at $30^\circ$, $0.773$ at $60^\circ$ and $2.294=\gamma$ transverse; at $\beta=0.99$ it is $0.0199$, $0.0303$, $0.1459$ and $7.089$ — not a small correction. Nor is the retarded-position Coulomb formula correct. The invariants settle the character of the field: with $\vec B=\vec v\times\vec E$, $\vec E\perp\vec B$, so $I_1=\vec E^2-c^2\vec B^2=(\vec u_R\cdot\vec E)^2=(\frac{ϙ}{4\pi\epsilon}\frac{1-\beta^2}{D^2})^2>0$ and $I_2=0$; in the biquaternion normalisation $\langle\tilde F\rangle_\natural=-\tilde F^2=-(I_1+2icI_2)=-I_1<0$ and $\tilde F^2=I_1>0$. The field is of electric type, not null and not a zero divisor, so it carries no radiation, in contrast with the parent's acceleration field whose $\tilde F_a$ is nilpotent.

| limit | value of $\lvert\vec E\rvert/E_C$ at fixed direction | character |
| --- | --- | --- |
| $\beta\to0$ | $1+\beta^2(\frac32\sin^2\theta-1)$ | Coulomb plus anisotropic $\beta^2$ |
| $\theta=\pi/2$, any $\beta$ | $\gamma$ | transverse enhancement |
| $\theta=0$, any $\beta$ | $1/\gamma^2$ | axial suppression |
| $\beta\to1$, fixed impact parameter | pancake, half-width $0.766/\gamma$ | longitudinal part $0.3849/\gamma$ below peak |

Checks: the closed form and the parent's retarded formula agreed componentwise to better than $10^{-15}$, with quoted discrepancies from $7\times10^{-21}$ to $2.2\times10^{-16}$; $|\vec E\times\vec d|$ and $|\vec B-\vec v\times\vec E/c^2|$ never exceeded $2\times10^{-17}$; $d^2|\vec E|$ at fixed direction was constant to eight significant figures under $d\mapsto2d,4d,8d$; and for $\beta=0.9,\,0.99,\,0.999,\,0.9999$ — that is $\gamma=2.294$ through $70.712$ — the transverse field equalled $\gamma$ times Coulomb and the axial field $1/\gamma^2$ times it, with $E_\parallel/E_\perp$ at $45^\circ$ equal to $1.000000$ for every $\gamma$.

## What the Article Does Not Claim

- It does not use the reduction beyond strictly uniform motion.
- It does not bound the almost-uniform correction.
- It does not treat the caustic or superluminal worldlines.
- It does not derive the similarity law from the rank-two representation.
- It does not re-examine the overall normalization.

## Five-Sentence Summary

1. Uniform motion makes the retarded separation explicit, $\vec R=\vec d+\vec v R$, with root $R$ from a quadratic and $D=R\kappa=\sqrt{d_\parallel^2+d_\perp^2/\gamma^2}$.
2. The identity $\vec u_R-\vec v=\vec d/R$ turns the retarded velocity field into $\frac{ϙ}{4\pi\epsilon}(1-\beta^2)\vec d/D^3$, radial from the present position, with $\vec B=\vec v\times\vec E/c^2$.
3. The non-relativistic limit is Coulomb with an anisotropic correction of order $\beta^2$ and no linear term.
4. The ultrarelativistic limit concentrates the field into a pancake of half-width $0.766/\gamma$, enhanced by $\gamma$ transverse and suppressed by $1/\gamma^2$ axial, with the longitudinal part $0.3849/\gamma$ below the peak at fixed impact parameter.
5. The field is of electric type with $I_1>0$ and $I_2=0$, so it is not null and carries no radiation, and a present-position Coulomb formula is off by the anisotropic factor $\Lambda(\theta)$.

## One-Sentence Version

A uniformly moving charge's field is the Coulomb field about the present position scaled by $(1-\beta^2)$ and flattened by $D^3$, of electric type and not null, because the retarded combination $\vec u_R-\vec v$ is exactly $\vec d/R$.

## What This Simplification Omits

- The boost-rotor derivation of Problem 5, the summary, the notation table, the further reading, and the five open items about the pancake wording, strict uniformity, the $\beta\to1$ degeneracy, the underived similarity law and the normalisation caveat.

Kept: the claim; the symbol list; the closed-form worldline, quadratic and root, the $D$ simplifications, both present-position identities, and the $R=2.362563$, $\kappa=0.910632$, $D=2.151426$, $d=3.0175$, $\beta R=2.1263$ case; the substitution, the radial result, the magnetic field and its perpendicularity, the vanishing acceleration field, the $1/d^2$ law and the Heaviside ellipsoid; the Coulomb limit with the $O(\beta^2)$ expansion and the $\beta^2$ check; the ultrarelativistic profile, the $\gamma$ and $1/\gamma^2$ values, the $0.766/\gamma$ half-width, and the $0.3849/\gamma$ impact-parameter ratio; the $\Lambda(\theta)$ fallacy with the $\beta=0.9$ and $\beta=0.99$ values; the invariants and the non-null conclusion; the four-row table; and every numerical check quoted.
