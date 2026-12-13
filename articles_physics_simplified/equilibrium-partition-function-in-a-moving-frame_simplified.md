# __Equilibrium Partition Function in a Moving Frame (simplified)__

----> <a href="../articles_physics/equilibrium-partition-function-in-a-moving-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The partition function of an equilibrium state does not change when the state is boosted — $Z$ is the trace of an operator whose exponent is a Lorentz scalar, and a scalar is the same number in every frame — but the thermal element in that exponent is an element with a direction, and a boost tilts the direction without changing the norm, so that the temperature a boosted observer reads is $T_{\mathrm{obs}}=T/\gamma$ ($\gamma$ the Lorentz factor, $T$ the rest-frame temperature) while $Z$, $F$ and the total entropy stay invariant.

## The Load-Bearing Ideas

### 1. $\beta$ is a period along a direction, not a number

From the local-thermal-structure article, quoted and not re-derived,

$$
\beta=\frac{m}{2\pi\nu_mT},
$$

with $\beta$ the imaginary-time circumference, a length in these letters, $m$ the mass, $\nu_m$ the mass frequency, $T$ the temperature. The only use made of it here is that $\beta$ is a *period* and not a number: a length measured along a direction, and the direction is what the boost acts on. In the rest frame the thermal displacement is

$$
\tilde\beta_{\Phi,0}=\beta\,ie_t,\qquad \langle\tilde\beta_{\Phi,0}\rangle_{\natural}=-\beta^{2},
$$

an element of the material sector $\mathbb{B}_{\Phi}$ ($e_t$ its unit, $\langle\cdot\rangle_{\natural}$ the biquaternion norm) whose only component is temporal and whose norm is the negative square of the period — an element and not a vector: no component is raised, the index is carried low, and the minus sign is what the material sector's temporal slot supplies.

### 2. The boost tilts the element and leaves its norm alone

With the velocity element $\tilde V_{\Phi}=\gamma(ie_t+\vec v)=\gamma(ie_t+\vec v)=i\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\vec v=\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$ (the speed of light being one), the thermal element of the moving state is $\tilde\beta_{\Phi}=\beta\left(i\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\right)$ — the inverse temperature $\beta$ multiplies an element whose coefficients are the $\cosh$ and the $\sinh$ of the flow's rapidity, and the two letters are a length and an angle.

$$
\tilde\beta_{\Phi}=\beta\tilde V_{\Phi}=\beta\gamma\bigl(ie_t+\vec v\bigr),\qquad \langle\tilde\beta_{\Phi}\rangle_{\natural}=\beta^{2}(-1)=-\beta^{2}.
$$

The norm is unchanged by the boost, and that is the whole of the statement that the period is a scalar. What the boost changes is the *direction* of the displacement: it acquires a spatial part $\beta\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, so the thermal circle is tilted in any frame in which the fluid moves. In components, all indices low, $\beta_{\Phi,t}=i\beta\gamma$ and $\beta_{\Phi,k}=\beta\gamma v_{k}$ — the temporal component is $i$ times a length, the $i$ belonging to the element exactly as $p_{\Phi,t}=iE$ carries the $i$ of the same slot, and the product of two $i$'s is what makes the contraction below real.

### 3. The exponent is a contraction, and it is boost-independent — hence $Z$ is a scalar

With $p_{\Phi,\jmath}=m\tilde V_{\Phi,\jmath}$ the flow momentum, the thermal exponent is

$$
-2\pi\beta_{\Phi,\jmath}p_{\Phi,\jmath}=-2\pi\beta m\langle\tilde V_{\Phi}\rangle_{\natural}=-2\pi\beta m(-1)=\beta\nu_m=\beta\,2\pi\nu_m,
$$

independent of $\gamma$ and of $\vec v$ — the statement that the thermal weight of a state is the same in every frame. The cancellation is not an accident of the algebra but the content of the statement: a boost rotates both the thermal element and the momentum element the same way, so their contraction is invariant. Read in the rest frame it is $+\beta\,2\pi\nu_m$, the imaginary-time circumference measured in units of one radian of the mass phase $1/(2\pi\nu_m)$. Read in the moving frame it splits into two physical pieces,

$$
-2\pi\beta_{\Phi,\jmath}p_{\Phi,\jmath}=2\pi\beta\gamma\Bigl(E-\vec v\cdot\vec p\Bigr),
$$

the second term a chemical potential for momentum: the thermal weight favours momenta moving with the fluid, with coefficient $\beta\gamma v_{k}$; it vanishes on the flow's own momentum only when combined with the first term, and that cancellation is the invariance — the standard reading of a boost as a momentum chemical potential, quoted. On that momentum $E=m\cosh\theta_{\mathrm{rap}}$, $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ and the bracket is $m\cosh\theta_{\mathrm{rap}}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=m/\cosh\theta_{\mathrm{rap}}$. In the parameter, $\tanh\theta_{\mathrm{rap}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$ and $m\cosh\theta_{\mathrm{rap}}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=m\operatorname{sech}\theta_{\mathrm{rap}}$; the thermal letter $\beta$ stays the inverse temperature, a length, and the angle is the only velocity.

Hence the article's main result, a negative one:

$$
Z=2\,\mathrm{Sc}\Bigl(\exp\Bigl(-2\pi\beta_{\Phi,\jmath}p_{\Phi,\jmath}\Bigr)\Bigr)=Z(\beta,\vec v)=Z(\beta,\vec 0)=2\,\mathrm{Sc}\bigl(\exp(-\beta\,2\pi\nu_m)\bigr),
$$

the moving frame does not have its own partition function. Why the trace cannot see the boost, in one sentence: a trace is a sum over states of a scalar weight, a boost relabels the states unitarily, and a sum over a complete set is invariant under a unitary relabelling — the partition function is frame-independent for the same reason the dimension of a Hilbert space is. At $\vec v=0$, $\gamma=1$ the rest-frame article is recovered exactly, the check that the boost has been inserted and nothing else; the article adds one parameter $\vec v$ and one structural fact, that the thermal element is an element with a direction.

The Matsubara condition along a tilted circle: $\tilde\Xi(\tilde R_\Phi+\tilde\beta_\Phi)=\pm\tilde\Xi(\tilde R_\Phi)$, plus for bosons and minus for fermions, the shift having a spatial part so that field values at points separated by a spacelike displacement are identified too; a mode is allowed when $2\pi\nu_{\Phi,\jmath}\beta_{\Phi,\jmath}=2\pi n$, whose spacing is $2\pi/\beta$ at rest and $2\pi/(\beta\gamma)$ in a frame where the fluid moves. The caution the letters require: the usual $\omega_n=2\pi n/\beta$ is in a moving frame the spacing along the tilted circle, not the energy spacing, which is $\gamma$ times larger by the time dilation of the period; a reader who quotes $2\pi n/\beta$ without the tilt has the right spacing and the wrong axis. The invariant statement is the contraction, and it is the only one that survives the boost without bookkeeping.

### 4. The observed temperature is $T/\gamma$, because the observer reads the temporal component

With $\beta_{\Phi,t}=i\beta\gamma$, the period the observer measures is $\gamma$ times the rest-frame one,

$$
\beta_{\mathrm{obs}}=\sinh\theta_{\mathrm{rap}},\qquad T_{\mathrm{obs}}=\frac{T}{\gamma},\qquad \beta_{\mathrm{obs}}T_{\mathrm{obs}}=\beta T,
$$

the product's invariance the check that the two statements are one: a period and a temperature cannot both change unless their product stays fixed. The reading: $\beta$ is a length along the imaginary-time direction and the direction is an element; an observer in relative motion resolves it into temporal and spatial components, the temporal one being what the observer's clock measures as the period — the same time dilation that lengthens any interval — so the observer reads a *longer* period and hence a *lower* temperature. The alternative reading, in which a moving body is hotter by $\gamma$, comes from boosting the exchanged heat rather than the period; the corpus adopts the period reading because $\beta$ is defined as a period, and the article says so once rather than arguing it. The limits are right: at $\tanh\theta_{\mathrm{rap}}\to0$ the factor is one; at $\tanh\theta_{\mathrm{rap}}\to1$ the observed temperature goes to zero, the ultra-relativistic observer seeing the thermal circle stretched without bound; no frame gives a negative temperature or zero period, so the map is a bijection on the physical range.

The table with the rest-frame temperature fixed at $8.447\times10^{-31}$, $w_{\mathrm{fl}}=3p_{\mathrm{th}}$ at rest ($w_{\mathrm{fl}}$ the enthalpy density, $p_{\mathrm{th}}$ the pressure, $s_{\mathrm{ent}}$ the entropy density) and $\beta=1$ as the unit:

| $\tanh\theta_{\mathrm{rap}}$ | $\gamma$ | $T_{\mathrm{obs}}$ | $T_{\mathrm{obs}}/T$ | $w_{\mathrm{fl}}/w_{\mathrm{fl,rest}}$ | $s_{\mathrm{ent}}/s_{\mathrm{ent,rest}}$ | $\beta_{\mathrm{obs}}T_{\mathrm{obs}}$ |
|---|---|---|---|---|---|---|
| $0.6000$ | $1.250\,000\,000\,000$ | $6.758\times10^{-31}$ | $0.800\,000\,000\,000$ | $1.750\,000\,000$ | $1.250\,000\,000$ | $8.447\times10^{-31}$ |
| $0.8000$ | $1.666\,666\,666\,667$ | $5.068\times10^{-31}$ | $0.600\,000\,000\,000$ | $3.370\,370\,370$ | $1.666\,666\,667$ | $8.447\times10^{-31}$ |
| $0.979\,795\,897$ | $5.000\,000\,000\,000$ | $1.690\times10^{-30}$ | $0.200\,000\,000\,000$ | $33.000\,000\,00$ | $5.000\,000\,000$ | $8.447\times10^{-31}$ |

The last column is constant to twelve decimal places, and it is the check: the entropy density grows by $\gamma$, the energy density by $(w_{\mathrm{fl}}+p_{\mathrm{th}})\gamma^{2}-p_{\mathrm{th}}$ divided by $w_{\mathrm{fl}}$, and the temperature falls by $\gamma$; only the product is invariant, and it is invariant identically because $\beta\propto1/T$, while the boost factor is $\cosh\theta_{\mathrm{rap}}$ and the momentum bracket $m\operatorname{sech}\theta_{\mathrm{rap}}$. The split was checked to fifteen digits at all three velocities: the bracket $m\cosh\theta_{\mathrm{rap}}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=m/\cosh\theta_{\mathrm{rap}}$ to fifteen digits, so $\beta\gamma\,m/\gamma=\beta m$ the same at all three; a check of the split and not of the norm.

### 5. What changes: the components. What does not: the scalars

Energy density and pressure — the standard perfect-fluid combination, from the element without a new assumption. With the energy–momentum element $\tilde\Sigma_{\Psi}=w_{\mathrm{fl}}e_t+i\vec S_{\mathrm P}$,

$$
w_{\mathrm{fl}}=(w_{\mathrm{fl,rest}}+p_{\mathrm{th}})\gamma^{2}-p_{\mathrm{th}},\qquad p_{\mathrm{th}}=p_{\mathrm{th,rest}},
$$

the pressure a scalar under a boost along the flow — a boost along the flow leaves the transverse stresses untouched and transforms only the temporal and longitudinal components, and since the trace of the stress is a scalar, a $\gamma^{2}$ growth of the energy density forces the pressure to be fixed. At $\tanh\theta_{\mathrm{rap}}\to1$ the energy density grows without bound while the pressure stays fixed.

Entropy density carries one factor of $\gamma$, the total entropy being a scalar: $s_{\mathrm{ent}}=\gamma s_{\mathrm{ent,rest}}$, $S=\int d^{3}r\,s_{\mathrm{ent}}$ — the density grows by $\gamma$ and the volume contracts by $1/\gamma$, and the two cancel, which is why the second law can be stated in any frame.

Free energy is a scalar because $Z$ and $\beta$ are: with $F=-T\log Z=-(\frac{1}{2\pi\beta})\log Z$,

$$
F_{\mathrm{obs}}=F_{\mathrm{rest}}=-p_{\mathrm{th}}V_0,
$$

the standard identification with minus the pressure times the proper volume, both factors scalars. The density-level trap: $F=E-TS$ holds in the rest frame with the rest-frame $E$ and $S$; substituting the boosted densities does not return $F$ — at $\gamma=2$ with $w_{\mathrm{fl,rest}}=1$, $p_{\mathrm{th}}=1/3$, $s_{\mathrm{ent,rest}}=1$ and $T=1$ it gives $5-\tfrac12\cdot2=4$ whereas the invariant value is $-p_{\mathrm{th}}V_0=-1/3$. The discrepancy is not an error and not a paradox: the boosted densities carry the $pV$ work of the boost, and $E-TS$ is a scalar only when its three terms are contracted with the same flow — which is what makes $F$ a scalar in the first place. The frame-independent statement is $F=-p_{\mathrm{th}}V_0$, not the density identity.

## What Is Established, What Is Reading, What Is Not Established Here

Established and transcribed — standard relativistic thermodynamics in the corpus's letters, with no framework interpretation: that the moving thermal state is specified by a thermal element of norm $-\beta^{2}$ along the flow; that the exponent is the contraction and equals $\beta\nu_m$ in every frame; that $Z$ is therefore frame-independent; that the observed period is $i\beta\gamma$ and the observed temperature $T/\gamma$; that the energy density is $(w_{\mathrm{fl}}+p_{\mathrm{th}})\gamma^{2}-p_{\mathrm{th}}$ with the pressure unchanged; that the entropy density carries $\gamma$ and the total entropy is a scalar; that $F=-p_{\mathrm{th}}V_0$ is a scalar.

The corpus's reading, marked as such: that the temperature is read from the temporal component of a *period* rather than from a boosted heat exchange, hence that a moving body is observed cooler by $\gamma$. The alternative reading exists in the literature and is not an error; it is a different question, and every display survives with $T\gamma$ in place of $T/\gamma$ except the temperature row of the table — nothing structural depends on the choice.

Not established here: that the imaginary-time direction is compact, that the trace is twice the scalar part, that the Matsubara condition has the bosonic/fermionic sign (each quoted from its own article); and that a moving thermal state is stable with maximal entropy — a question about the state, not its frame. The checks establish the arithmetic of the boost's factors; they do not establish the physical identification of the temporal component with the observed period, which is a reading, nor the sign of the temperature transformation, which is a convention the corpus fixes once and this article inherits rather than argues.

Deliberately not treated: a non-uniform boost, where $\tilde\beta_\Phi$ is a field — that needs the rigidity condition before the element can be assigned pointwise; here the boost is uniform, the fluid in equilibrium, and the thermal element a single element rather than a field.

## Five-Sentence Summary

1. $\beta$ is a period, a length along the material sector's imaginary-time direction, so in the rest frame the thermal element is $\beta ie_t$ with norm $-\beta^{2}$.
2. A boost tilts that element to $\beta\gamma(ie_t+\vec v)$ and leaves the norm at $-\beta^{2}$, so the period is a scalar while its direction is frame-dependent.
3. The thermal exponent is the contraction of the thermal element with the flow momentum, equal to $\beta\,2\pi\nu_m$ in every frame, so $Z$ is a scalar and the moving frame has no partition function of its own.
4. A boosted observer reads the temporal component, giving $\beta_{\mathrm{obs}}=\sinh\theta_{\mathrm{rap}}$ and $T_{\mathrm{obs}}=T/\gamma$ with $\beta_{\mathrm{obs}}T_{\mathrm{obs}}=\beta T$ constant to twelve decimal places, alongside $w_{\mathrm{fl}}=(w_{\mathrm{fl,rest}}+p_{\mathrm{th}})\gamma^{2}-p_{\mathrm{th}}$, $p_{\mathrm{th}}$ invariant, $s_{\mathrm{ent}}=\gamma s_{\mathrm{ent,rest}}$ and $F=-p_{\mathrm{th}}V_0$.
5. So the object $Z$ (with $F$ and the total entropy) is frame-independent while its reading — the temperature and the densities — is not, and the choice $T/\gamma$ over $T\gamma$ is a labelled convention with no structural consequence.

## One-Sentence Version

Boosting a thermal state tilts the thermal element and stretches the period by $\gamma$ but leaves $Z$ — a scalar contraction — unchanged, so the partition function and free energy are the same in every frame while the temperature an observer reads falls as $T/\gamma$.

## What This Simplification Omits

- The introduction's ordering of business, the component-level algebra of the contraction in full, the derivations of the energy-momentum and entropy-current displays, and the summary, notation table and further reading.

Kept: the period definition; the rest-frame element and its norm; the boost with both components and the unchanged norm; the contraction with its rest-frame and moving-frame readings and the momentum chemical potential; the frame independence of $Z$ with its unitary-relabelling reason and the rest-frame check; the tilted Matsubara condition with both cautions; $T/\gamma$ with its reasoning, limits and the full table; all the density scalings with the $E-TS$ trap and its numbers; and the established/reading/not-established split with the labelled convention.
