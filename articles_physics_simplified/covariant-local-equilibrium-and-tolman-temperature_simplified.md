# __Covariant Local Equilibrium and Tolman Temperature (simplified)__

----> <a href="../articles_physics/covariant-local-equilibrium-and-tolman-temperature.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Covariant local equilibrium is one differential equation on the fluid's velocity — the rigidity condition, the vanishing of the symmetric part of the velocity's gradient — and the corpus's pointwise temperature satisfies it at each event in the frame where the local complex structure is constant, with Tolman's law $Tc=\text{const}$ quoted rather than re-derived; the article adds no new physics, only the spelling the following articles share.

## The Load-Bearing Ideas

### 1. Three conditions, of which only one is a differential equation

Local equilibrium in the relativistic theory of fluids is stated by three conditions: a local temperature (a temperature, a chemical potential and a velocity, functions of the event), no dissipation (the entropy production vanishes, so the second law is saturated and not merely satisfied), and a rigid flow (neighbouring fluid elements keep their distances). The first is a statement about what the state is, the second about the stress and the current, the third about how the velocity varies — and only the third involves a derivative of an element of the algebra, which is why this article is written on the velocity and not on the temperature. The three are independent — each can be imposed without the others — and tied, in that a state satisfying all three is the equilibrium state.

The verdict on the gate: the rigidity condition is satisfiable, and the pointwise temperature satisfies it pointwise, in the local frame, with the qualification that a medium whose local complex structure varies admits local and not global equilibrium — so a local temperature is available, and the later articles may proceed. Two things the verdict is not: it is not the claim that a pointwise metric exists (the thermal structure is a pointwise *period*), and it is not the claim that the condition decides the temperature (the condition constrains the flow; the temperature is a separate field; the two meet only in the thermal form of the condition).

### 2. The condition, and its relation to vorticity

$$
\frac{\partial v_{\Phi,\jmath}}{\partial R_{\imath}}+\frac{\partial v_{\Phi,\imath}}{\partial R_{\jmath}}=0,
$$

with $v_{\Phi,\imath}$ the velocity element's component spelling (index low, on the pattern of $\nu_{\Phi,\imath}$), $R_{\imath}$ running over $r'_t$ and the three $r_{\imath}$, and $\partial/\partial R_t=-i\partial/\partial r'_t$ on the material sector. Symmetric in the pair, so ten equations on four functions — the Killing equation for the velocity field — and the ten are not independent, because the normalisation $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$ and the integrability identities cut them down; the flatness of the frame is what makes the surviving solutions few. No Christoffel symbol appears and none is needed: the frame is flat, the metric is $\delta_{\imath\jmath}$, the index labels a direction.

The relation to vorticity: the vorticity 2-form is the *antisymmetric* part of the same gradient, $\omega_{\imath\jmath}=\partial_{\imath}v_{\Phi,\jmath}-\partial_{\jmath}v_{\Phi,\imath}$; rigidity is the vanishing of the *symmetric* part. The two conditions are independent — a flow can be closed and not rigid, rigid and not closed, both, or neither — and a flow that is both has constant velocity, the trivial case. A reader who takes them for one will read this article and the spin-half-fluid article as contradicting each other; they are the two halves of one gradient.

### 3. Three consequences, one line of algebra each

With $v_{\Phi,t}=ic\gamma$, $v_{\Phi,k}=\gamma v_{\imath}$, $\gamma=\cosh\theta_{\mathrm{rap}}$ ($\gamma$ the Lorentz factor, $\theta_{\mathrm{rap}}$ the rapidity, $\vec v=c\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}$ the direction):

- The Lorentz factor does not vary in time: the $(t,t)$ entry gives $\partial\gamma/\partial r'_t=0$ — a rigid flow has a constant time-dilation factor along its own time direction; no element changes its rapidity as it moves.
- Neither expansion nor shear: the spatial entries give $\partial_{r_{\imath}}(\gamma v_{\imath})=0$ and $\partial_{r_j}(\gamma v_{\imath})+\partial_{r_{\imath}}(\gamma v_j)=0$ — the spatial current density's symmetric gradient is zero, the classical statement that a rigid body's velocity field is an antisymmetric matrix plus a translation, and a rigid rotation is left free.
- The acceleration is locked to the rapidity gradient: $\partial_{r'_t}(\gamma v_{\imath})=c\,\partial_{r_{\imath}}\gamma$ — both sides real, no $i$ surviving, the flow's acceleration fixed by the rapidity gradient and nothing else; for a static flow $\partial_{r'_t}=0$ forces $\partial_{r_k}\gamma=0$, so a static rigid flow is inertial.

### 4. Vorticity is free, but the relativistic rigid rotation is not rigid

With $\gamma$ held constant a flow can be rigid and vortical at once — the classical rigid rotation $\vec v=\Omega\,\vec e_z\times\vec r$ satisfies the conditions at constant $\gamma$. But a rotation cannot hold $\gamma$ constant: the unit norm forces $\gamma=1/\sqrt{1-\Omega^{2}r^{2}/c^{2}}=\cosh\theta_{\mathrm{rap}}$, which varies with radius, so the diagonal entries fail ($\partial_x(\gamma v_x)=-\Omega y\,\partial_x\gamma\ne0$) and the acceleration entry fails too — two independent families violated, not one: the relativistic rigid rotation is *accelerating*, the centripetal acceleration is real, and the classical rigid body is a non-relativistic artefact the unit norm excludes. What survives globally is uniform translation — the only global rigid flow in the flat frame is inertial — so every other flow is rigid at most pointwise, which is exactly the sense in which the equilibrium is *local*.

### 5. The check: $0$ against $0.471\,438$

Evaluated with $c=2$, central differences of step $10^{-6}$, at the event $(r'_t,r_x,r_y,r_z)=(0.3,0.5,0.7,1.1)$: uniform translation, $\theta_{\mathrm{rap}}=0.4$ and $\vec u_{\mathrm{rap}}=\vec e_y$ everywhere, gives a largest entry of $0$, exactly, in double precision; the transverse shear flow $\theta_{\mathrm{rap}}(r_x)=0.4+0.2\sin(1.3r_x)$ gives a largest entry of $0.471\,438$, attained at the $(r_x,r_y)$ pair, equal to the single derivative $\partial_{r_x}(\gamma v_y)=c\cosh\theta_{\mathrm{rap}}\,\partial_{r_x}\theta_{\mathrm{rap}}$ computed independently, and the $(t,r_x)$ entry carries $c\,\partial_{r_x}\gamma=c\sinh\theta_{\mathrm{rap}}\,\partial_{r_x}\theta_{\mathrm{rap}}=0.225\,583$ at the same event. The entries with $\upsilon_{\mathrm{rnd}}$ along the flow vanish because nothing depends on $r_y$; the entry across the flow does not. The shear flow fails in two families of entries — no-shear and acceleration — and the translation in none, so the condition is not vacuous.

### 6. The pointwise temperature and Tolman's law, quoted

$$
\beta=\frac{1}{2\pi T},\qquad c\beta=\frac{c}{2\pi T},
$$

the imaginary-time circumference as the length $c\beta$, because $r'_t$ is a length and the KMS shift is $r'_t\mapsto r'_t+i c\beta$; $\beta$ itself is the inverse temperature, a time. The second display's numerical check is withdrawn: the ratio it compared is $1$ by the definition of $\beta$, and the three temperatures $T=7.67\times10^{-33}$, $8.45\times10^{-31}$ and $2.82\times10^{-30}$ are quoted with their periods $\beta=2.074\times10^{31}$, $1.885\times10^{29}$ and $5.652\times10^{28}$ — quoted, not derived. The letter is not free: the form with no $c$ belongs to a description whose temporal coordinate is a time; here the temporal coordinate is a length, so the circumference is $c\beta$ and the $\frac{1}{2\pi}$ appears with the $c$ converting length to time — a reader who identifies the circumference with $\beta$ will find every subsequent length display off by that factor.

Tolman's law: the local temperature is inversely proportional to the local speed of light,

$$
Tc=\text{const},\qquad T\propto\frac{1}{c}\propto n,
$$

with its own check: $T_0=8.45\times10^{-31}$ at $c_1=1$ and a point at $c_2=1.5$ carries $T=5.63\times10^{-31}$, and $Tc=8.45\times10^{-31}$ at both points. In words: where the medium is optically denser the local temperature is higher, by exactly the factor by which the local light speed is lower — pointwise, and the thermodynamic counterpart of the local complex structure: $c$ is the scale the medium attaches to the imaginary-time direction, $\beta$ the scale the state attaches to the same direction, and the law says the two scales move together.

### 7. Why the condition is on the velocity, and how the pointwise state satisfies it

The temperature enters the *stress* and the *entropy current*, not the kinematics — a field of temperatures with no flow has no rigidity condition to satisfy, and a temperature gradient with a rigid flow is not dissipative, which is why the three conditions are stated separately. A fluid at rest in the local frame is rigid wherever the medium is uniform, and the pointwise thermal state is exactly such a fluid: in the frame where the medium is isotropic and the local complex structure is $c(x)$, $v_{\Phi,t}=ic$, $v_{\Phi,k}=0$; the six purely spatial components vanish identically, because the spatial current is zero throughout the frame and not only at $x$, and the four temporal ones vanish exactly when the medium is uniform at $x$. The failure in a varying medium is the Tolman gradient:

$$
\frac{\partial v_{\Phi,t}}{\partial r_{\imath}}=i\frac{\partial c}{\partial r_{\imath}}=ic\frac{\partial\ln c}{\partial r_{\imath}}=-ic\frac{\partial\ln T}{\partial r_{\imath}},
$$

the last equality being Tolman's law differentiated — so a varying medium violates rigidity by exactly the logarithmic gradient of the Tolman temperature. That is not a defect of the spelling: the violation and the temperature gradient are one phenomenon, and the number in the display measures how far the state is from global equilibrium.

### 8. The mechanical form versus the thermal form, and what the letters add

The literature's covariant form puts the velocity over the temperature, $\partial_{\imath}(v_{\Phi,\jmath}/T)+\partial_{\jmath}(v_{\Phi,\imath}/T)=0$ — the statement that $v_{\Phi,\imath}/T$ is a Killing field — and expanding it gives the mechanical form plus a correction proportional to the temperature gradient; the two coincide exactly when $T$ is constant. The flat frame cannot carry the difference: that difference is a Christoffel symbol in disguise, and the flat frame has none — what plays the metric's role is the local complex structure, a property of the *medium*, not of the frame. So the two statements are the same equation in two settings, not two spellings of one in this corpus; a reader who differentiates the mechanical form in the flat frame to obtain Tolman's law will fail, and the failure is not an error of this article. The division, stated as a rule: the velocity enters the kinematics, the temperature the state, and the two meet in the stress and the entropy current, not in the equilibrium condition.

What the letters add is a spelling, and nothing to the physics — the rigidity condition is in Landau and Lifshitz, in Eckart, and in every covariant formulation since; the pointwise temperature is the KMS temperature read as a period; Tolman's law is Tolman's. The spelling has four parts: the velocity is an element whose index stays low (the letter $u$ is not used for it); the derivative is the algebra's own, so the $(t,\upsilon_{\mathrm{rnd}})$ pair carries an $i$; the metric is $\delta_{\imath\jmath}$ with all coefficients $+1$, which is why Tolman's law appears as $Tc=\text{const}$ and not as a lapse; and the condition is symmetric while the vorticity is antisymmetric.

The category's two conditions on the velocity answer different questions:

| | Closure | Rigidity |
|---|---|---|
| Equation | $\partial_{\imath}v_{\Phi,\jmath}-\partial_{\jmath}v_{\Phi,\imath}=0$ | $\partial_{\imath}v_{\Phi,\jmath}+\partial_{\jmath}v_{\Phi,\imath}=0$ |
| Part of the gradient | antisymmetric | symmetric |
| What it forbids | vorticity | expansion, shear, acceleration |
| Which flows satisfy it | gradient flows; the scalar field | uniform translation; inertial observers |
| What it states | the flow is a gradient | the flow is in local equilibrium |

A flow satisfying both is a uniform translation, and it is the only one; one satisfying neither is general and is what the dissipative articles describe. Together the two exhaust the flat-frame decomposition of the velocity's gradient — nothing is left over.

## What the Article Does Not Claim

- That a pointwise metric exists — the thermal structure is a pointwise period; the answer is adopted and not reopened.
- That the mechanical and thermal forms coincide in the flat frame — they do not, and the difference is stated.
- That the rigidity condition determines the temperature — it does not; the division of labour is stated.
- That the corpus's $\beta$ is the action quantum over $T$ — it is not; the difference is a factor of $c$.
- That anything here is new physics — the interpretation is only that the letters are a faithful transcription of standard relativistic thermodynamics.

## Five-Sentence Summary

1. Local equilibrium requires a local temperature, no dissipation and a rigid flow, and only the third is a differential equation, so it is the one the corpus's spelling must get right.
2. Rigidity is the vanishing of the symmetric part of the velocity's gradient — ten equations on four functions, cut down by the unit norm and flatness — and it leaves the antisymmetric part, the vorticity, completely free.
3. Its three consequences are a constant time-dilation factor in time, no expansion and no shear, and an acceleration locked to the rapidity gradient, so that the only global rigid flow is uniform translation and the relativistic rigid rotation fails in two families of entries.
4. The check returns $0$ exactly for the translation and $0.471\,438$ for the transverse shear, equal to $c\cosh\theta_{\mathrm{rap}}\,\partial_{r_x}\theta_{\mathrm{rap}}$, with $0.225\,583$ in the acceleration entry.
5. The pointwise period $\beta=\frac{1}{2\pi T}$ satisfies the condition exactly where the medium is uniform and fails elsewhere by the logarithmic gradient of the Tolman temperature $Tc=\text{const}$, so the equilibrium is local — which is standard thermodynamics in the corpus's letters, adding only the spelling.

## One-Sentence Version

Covariant local equilibrium is the rigidity of the fluid's velocity — the symmetric part of its gradient vanishing, which permits vorticity but not relativistic rotation and is satisfied exactly by the pointwise thermal state only where the medium is uniform, failing elsewhere by the log-gradient of Tolman's $Tc=\text{const}$.

## What This Simplification Omits

- The introduction's framing of the article as a transcription, the ledger of where counted numbers live, the gate-decision table of what would have changed the answer, the enumeration of the four spelling rules in full, and the summary, notation table and further reading.

Kept: the three conditions and the verdict with its two exclusions; the condition with the Killing count and the vorticity relation; all three consequences; the rotation argument with the two violated families; the full check with every number; both quoted displays with their numerical checks; the varying-medium failure with the log gradient; the mechanical/thermal comparison; and the closure-versus-rigidity table.
