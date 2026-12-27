# __Exercise: The Electromagnetic Field of a Moving Charge (simplified)__

**Charge and coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the electron carries $q=-e$. Electromagnetic potentials use the unrationalized normalization $\tilde A_\Phi=\mu q\,\tilde V_\Phi/(D\cosh\theta_{\mathrm{rap}})$ with no $4\pi$ in the potential.


----> <a href="../articles_physics/exercise-the-electromagnetic-field-of-a-moving-charge.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Liénard–Wiechert field of a charge splits exactly into a velocity part that falls as $1/R^2$ and is of electric type, and an acceleration part that falls as $1/R$ and is null — a zero divisor $\tilde F_a^2=0$ — so that radiation is the pointwise realisation of the zero-divisor cone.

**Symbols:** $q$ the charge, $\vec v$ the velocity, $\tanh\theta_{\mathrm{rap}}=\lvert\vec v\rvert/c=\tanh\theta_{\mathrm{rap}}$ its speed reading along $\vec u_{\mathrm{rap}}$, $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}=\cosh\theta_{\mathrm{rap}}$, so $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$ and $\kappa=1-\tanh\theta_{\mathrm{rap}}\,\vec u_R\cdot\vec u_{\mathrm{rap}}$; $t_{\mathrm{ret}}^{\prime}=t^{\prime}-R/c$ the retarded time; $\vec R$ the retarded separation, $R=|\vec R|$, $\vec u_R=\vec R/R$; $\kappa=1-\vec u_R\cdot\vec v$, $D=R\kappa$; $\tilde V_\Phi=\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)$ the four-velocity with $\langle\tilde V_\Phi\rangle_\natural=-c^2$; $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ the potential; $\tilde\Lambda_{\Phi,\mathrm{ret}}=(\tilde\nabla_\Phi)^\natural t_{\mathrm{ret}}^{\prime}$; $g=\mu q$; $I_1=\vec E^2-c^2\vec B^2$, $I_2=\vec E\cdot\vec B$.

## The Load-Bearing Ideas

### 1. The retarded time has a denominator $\kappa$

The retarded time is defined implicitly, $t_{\mathrm{ret}}^{\prime}=t^{\prime}-R/c$ with $R$ the distance to the emission point at that same time, so the observation point enters twice and the two must be kept apart. Differentiating at fixed field point, $\partial R/\partial t^{\prime}=-\vec u_R\cdot\vec v\,\partial t_{\mathrm{ret}}^{\prime}/\partial t^{\prime}$, hence $(1-\vec u_R\cdot\vec v)\partial t_{\mathrm{ret}}^{\prime}/\partial t^{\prime}=1$ and $\partial t_{\mathrm{ret}}^{\prime}/\partial t^{\prime}=1/\kappa$; for the gradient, $\kappa\vec\nabla_\Phi t_{\mathrm{ret}}^{\prime}=-\vec u_R/c$ and $\vec\nabla_\Phi t_{\mathrm{ret}}^{\prime}=-\vec u_R/(c\kappa)$. $\kappa=1-\vec u_R\cdot\vec v$ is not bounded below by $1$: for a receding charge $\vec u_R\cdot\vec v<0$ and $\kappa>1$.

### 2. The potential is one N-null element paired with one timelike element

The retarded convolution gives $\tilde A_\Phi=\frac{\mu q}{D}\tilde V_\Phi/\cosh\theta_{\mathrm{rap}}$ with $D=R-\vec R\cdot\vec v=R\kappa$, and the scalar identity is $-\frac1c\operatorname{Sc}((\tilde V_\Phi/\cosh\theta_{\mathrm{rap}})(iRe_t+\vec R)^\natural)=D$, since that scalar is $(ic)(iR)-\vec v\cdot(-\vec R)=-cR+\vec v\cdot\vec R=-cD$. The retarded separation is null, $\langle iRe_t+\vec R\rangle_\natural=(iR)^2+|\vec R|^2=-R^2+R^2=0$, a zero divisor and a point of the light cone; the four-velocity is timelike with $\langle\tilde V_\Phi\rangle_\natural=\cosh^{2}\theta_{\mathrm{rap}}[(ic)^2+\vec v^2]=-c^2\cosh^{2}\theta_{\mathrm{rap}}(\operatorname{sech}^{2}\theta_{\mathrm{rap}})=-c^2$, since $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}$ and $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$, so the coordinate velocity has $\langle\tilde V_\Phi/\cosh\theta_{\mathrm{rap}}\rangle_\natural=-c^2/\cosh^{2}\theta_{\mathrm{rap}}$. The whole construction is therefore built from one null and one timelike element of $\mathbb{B}_\Phi$, paired through the single scale $D$, and extracting components with $\epsilon\mu c^2=1$ gives $\xi_{\mathrm{scp}}=q/(\epsilon D)$ and $\vec A=(\mu q/D)\vec v=(\vec v^2)\xi_{\mathrm{scp}}$. These identities were checked on accelerated worldlines: $|D+ \operatorname{Sc}((\tilde V_\Phi/\cosh\theta_{\mathrm{rap}})(iRe_t+\vec R)^\natural)/c|\le4\times10^{-16}$.

### 3. Differentiation along the retarded time is a null operator

For any source quantity depending only on $t_{\mathrm{ret}}^{\prime}$, the chain rule gives $(\tilde\nabla_\Phi)^\natural\tilde Q=\tilde\Lambda_{\Phi,\mathrm{ret}}d\tilde Q/dt_{\mathrm{ret}}^{\prime}$ with $\tilde\Lambda_{\Phi,\mathrm{ret}}=\frac{1}{c\kappa}(-ie_t+\vec u_R)$, and $N(-ie_t+\vec u_R)=(-i)^2+|\vec u_R|^2=-1+1=0$. So the gradient of the retarded time is itself a null biquaternion, a zero divisor: the light-cone structure enters the differentiation itself, not only the answer. The denominator $D$ is not a function of $t_{\mathrm{ret}}^{\prime}$ alone, since at fixed $t_{\mathrm{ret}}^{\prime}$ it still depends on the observation point through $R$ and $\vec u_R$, so $(\tilde\nabla_\Phi)^\natural D=-(\vec u_R-\vec v)+\tilde\Lambda_{\Phi,\mathrm{ret}}dD/dt_{\mathrm{ret}}^{\prime}$ with $dD/dt_{\mathrm{ret}}^{\prime}=-c\vec u_R\cdot\vec v+c\tanh^{2}\theta_{\mathrm{rap}}-\vec R\cdot d(\vec v)/dt_{\mathrm{ret}}^{\prime}$. Applying this to the potential gives an exact structural split: $\tilde F_v$, what survives uniform motion, is independent of $d(\vec v)/dt_{\mathrm{ret}}^{\prime}$, and $\tilde F_a$ is linear in it and vanishes for unaccelerated motion — both pure vectors, their vanishing scalar parts being the Lorenz condition.

### 4. The two fields, and their falloffs

The components are $B=\frac1c\vec u_R\times\vec E$ and

| field | value | falloff | invariants |
| --- | --- | --- | --- |
| velocity | $\vec E_v=\frac{q}{\epsilon}\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})(\vec u_R-\vec v)}{\kappa^3R^2}$, with $\vec v=\tanh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ and $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$ | $1/R^2$ | $I_{1,v}>0$, $I_{2,v}=0$ |
| acceleration | $\vec E_a=\frac{q}{\epsilon c}\frac{\vec u_R\times[(\vec u_R-\vec v)\times d(\vec v)/dt_{\mathrm{ret}}^{\prime}]}{\kappa^3R}$ | $1/R$ | $I_{1,a}=I_{2,a}=0$ |

In the compact single form $\vec E=\frac{q}{\epsilon D^3}[(\operatorname{sech}^{2}\theta_{\mathrm{rap}})(\vec R-R\vec v)+\frac1c\vec R\times((\vec R-R\vec v)\times d(\vec v)/dt_{\mathrm{ret}}^{\prime})]$, whose first term reproduces $\vec E_v$ and second $\vec E_a$ when $D=R\kappa$ and $\vec R=R\vec u_R$. The two factors $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ and $d(\vec v)/dt_{\mathrm{ret}}^{\prime}$ make the parts transform differently.

### 5. Velocity field: electric type, not radiation

Holding the retarded configuration fixed and scaling $R$, $R^2|\vec E_v|$ is independent of $R$; numerically, with $R$ taken through $2.5,\,5,\,10,\,20$, it stayed at $0.110513$. Since $\vec B_v=\frac1c\vec u_R\times\vec E_v$, $I_{1,v}=\vec E_v^2-|\vec u_R\times\vec E_v|^2=(\vec u_R\cdot\vec E_v)^2$ and $\vec u_R\cdot\vec E_v=\frac{q}{\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\kappa^2R^2}$, so $I_{1,v}=(\frac{q}{\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\kappa^2R^2})^2>0$ and $I_{2,v}=0$: the velocity field is of electric type with a nonzero longitudinal component and is not a radiation field, $\langle\tilde F_v\rangle_\natural=-\epsilon I_{1,v}\neq0$. At $\vec v=0$, $\kappa=1$ and $\vec E_v=\frac{q}{\epsilon}\vec u_R/R^2$ with $\vec B_v=0$: the Coulomb field, pointing radially away from a positive charge, with the acceleration field vanishing.

### 6. Acceleration field: transverse, null, a zero divisor

$R|\vec E_a|$ is independent of $R$ where the velocity field falls one power faster; the same run gave $R|\vec E_a|=0.067453$ for $R=2.5$ through $20$, so at large $R$ the acceleration field dominates and $|\vec E_v|/|\vec E_a|$ falls as $1/R$ — the ratio went $4.905$ at $R=1$, $2.453$ at $R=2$, $1.226$ at $R=4$ and $0.613$ at $R=8$, halving as $R$ doubles, and the crossover where $|\vec E_a|>|\vec E_v|$ for fixed retarded data occurred near $R\approx5$. Transversality is immediate from the double cross product, $\vec u_R\cdot\vec E_a\propto\vec u_R\cdot\{\vec u_R\times[(\vec u_R-\vec v)\times d(\vec v)/dt_{\mathrm{ret}}^{\prime}]\}=0$. With $\vec B_a=\frac1c\vec u_R\times\vec E_a$ this gives $\vec E_a\perp\vec B_a$ and $|\vec E_a|=c|\vec B_a|$, hence $I_{1,a}=0$ and $I_{2,a}=0$: the acceleration field is null, $\langle\tilde F_a\rangle_\natural=0$, and for a pure vector with vanishing norm $\tilde F_a^2=0$. Numerically $\vec u_R\cdot\vec E_a$ vanished to $10^{-18}$, and $I_{1,a}$, $I_{2,a}$ to $10^{-19}$. At an instant of rest, $\vec E_a=-\frac{q}{\epsilon c}\,d(\vec v_\perp/c)/dt_{\mathrm{ret}}^{\prime}/R$, opposing the retarded transverse acceleration.

### 7. The boost law for the field is a similarity, not a four-vector conjugation

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The field strength is a rank-two object, so the four-vector law $\tilde Q\mapsto\tilde U\tilde Q\tilde U^*$ does not apply to it; the correct boost is the similarity $\tilde F_2=\tilde U_{\Psi,\mathrm b}^\natural\tilde F\tilde U_{\Psi,\mathrm b}=\tilde U_{\Psi,\mathrm b}^{-1}\tilde F\tilde U_{\Psi,\mathrm b}$, which reproduces $\vec E_{\parallel,2}=\vec E_\parallel$, $\vec E_{\perp,2}=\cosh\theta_{\mathrm{rap}}(\vec E_\perp+\vec v_b\times\vec B_\perp)$ and $\vec B_{\perp,2}=\cosh\theta_{\mathrm{rap}}(\vec B_\perp-\vec v_b\times\vec E_\perp)$. Across six random boosts and random test fields the similarity matched the standard formulas to $4\times10^{-16}$. Boosting the rest-frame Coulomb field to the lab reproduces the velocity field exactly: for $\vec v=(0.35,-0.25,0.45)c$ with $R=2.609$ and $\kappa=0.439$, the two agreed to $7\times10^{-18}$.

## What the Article Does Not Claim

- It does not expand the two biquaternion brackets symbolically.
- It does not derive the field transformation from the rank-two representation.
- It does not treat the caustic or the superluminal case.
- It does not include radiation reaction.

## Five-Sentence Summary

1. The retarded time is implicit and its derivatives carry the denominator $\kappa=1-\vec u_R\cdot\vec v$, which is not bounded below by one.
2. The Liénard–Wiechert potential pairs a null retarded separation with a timelike four-velocity through the single scale $D=R\kappa$.
3. Differentiating along the retarded time multiplies by the null biquaternion $\tilde\Lambda_{\Phi,\mathrm{ret}}$, and the field splits structurally into a velocity part and an acceleration part.
4. The velocity field falls as $1/R^2$ with $I_{1,v}>0$ and $I_{2,v}=0$, while the acceleration field falls as $1/R$, is transverse, and is null with $\tilde F_a^2=0$.
5. The field boosts by the similarity $\tilde U^\natural\tilde F\tilde U$, which reproduces the standard transformation and turns the rest-frame Coulomb field into the velocity field.

## One-Sentence Version

The Liénard–Wiechert field is a $1/R^2$ electric-type velocity part plus a $1/R$ null acceleration part, obtained by differentiating a potential built from one null and one timelike biquaternion along the retarded time.

## What This Simplification Omits

- The further problems, the summary, the notation table, the further reading, the detailed gap list about the parent's asserted differentiation, and the explicit κ and charge-sign tables for the two test worldlines.

Kept: the claim; the symbol list; both retarded-time derivatives and the $\kappa$ remark; the potential with the $D$ identity, the null separation, the timelike norms, the component extraction and the $4\times10^{-16}$ check; the chain rule, the null $\tilde\Lambda$, the explicit-versus-retarded split of $D$ and the structural $\tilde F_v$-$\tilde F_a$ split; the component table, the falloffs and the compact form; the $0.110513$ scaling run, the invariants of $\vec E_v$ and the Coulomb limit; the $0.067453$, the crossover near $R\approx5$, transversality, the null invariants, $\tilde F_a^2=0$, the $10^{-18}$ and $10^{-19}$ figures and the rest limit; and the similarity boost law with $4\times10^{-16}$ and $7\times10^{-18}$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the charge's motion, and the projection read is the field's transverse part.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
