# __The Local Thermal Structure: the Temperature as the Scale of Imaginary Time__

----> <a href="../articles_physics_simplified/the-local-thermal-structure-the-temperature-as-the-scale-of-imaginary-time_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The local complex structure of the framework attaches one number to the algebraic imaginary-time direction: the local speed of light $c=1/\sqrt{\epsilon\mu}$. The imaginary phase is the algebra's fixed $i$, the scale is $c$, and the map $t'\mapsto i c t'\,e_t$ is what turns "the temporal direction is imaginary" into a statement about lengths. The positivity of $c$ is what makes it a rescaling of the imaginary axis rather than a rotation of it (*The Local Complex Structure and the Speed of Light*).

Thermodynamics attaches a second number to the same direction. The KMS condition says that the correlation functions of a thermal state at inverse temperature
$$
\beta=\frac{1}{2\pi T}
$$
extend analytically to a strip of width $\beta$ in the complex time plane, and that the imaginary-time direction is therefore periodic, with the thermal circle of circumference $\beta$ (*The KMS Condition and the Biquaternion Framework*). In the material sector's units the thermal circle has circumference $\frac{c}{2\pi T}$.

The resulting question is whether the temperature is a scale of the same kind as $c$:

> Is the temperature a scale of the same kind as $c$? The thermal circle has circumference $\frac{c}{2\pi T}$ in the material sector's units, and its direction is the algebraic imaginary-time direction. This makes the temperature look like $c$: a scale attached to an imaginary coordinate, without which that coordinate has no size. Whether that parallel can be made precise — whether there is a "local thermal structure" — is open.

This article answers that question. The answer has two halves, and they point in opposite directions. **Yes**: the temperature is a scale attached to the same fixed algebraic direction, of the same local character as $c$, and the parallel can be made precise as a *local thermal structure* on the field of states. **No**: it is not the same kind of scale as $c$, because $c$ is required by the algebra and a temperature is required by no algebraic structure. The framework's thermal scale is a scale of a state, not of the algebra, and that difference is the content of the interpretation.

Throughout, the algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with central $i$, the material sector is $\mathbb{B}_{\Phi}$ with $\tilde R_\Phi=i r'_{t}\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ and norm $\langle\tilde R_\Phi\rangle_{\natural}=\sum_{\imath} Q_{\imath}^2$, and the framework's local metric is $g=\mathrm{diag}(-c^2,1,1,1)$. $\frac{1}{2\pi}$ is the action of one radian of phase, $T$ the temperature and $\beta=\frac{1}{2\pi T}$ the inverse temperature.

## The Local Complex Structure, Recalled

Two ingredients of the local complex structure are used below, and it is worth separating them because the thermal structure will have an analogue of one and not of the other.

**The phase.** The imaginary unit is the algebra's own $i$, central, with $i^2=-1$. It is the same in every tangent copy, and it is what supplies the minus sign of the Minkowski interval: the $i^2$ of $(i c\,dt')^2$ is the sign. Nothing physical follows from the phase alone.

**The scale.** The one free number is $c$. It is what makes the statement "the temporal direction is imaginary" dimensionally meaningful, because $i c t'$ is a length and $t'$ is a time. It is local, $c=c(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ in an inhomogeneous medium, and the structure is global only in the limit in which $c$ is constant. The metric it induces is $g=\mathrm{diag}(-c^2,1,1,1)$.

The formal shape to carry away is: a fixed algebraic direction, plus one real positive scale attached to it locally. The scale is real and positive so that it rescales the imaginary axis rather than rotating it; the structure is pointwise rather than holomorphic; and it requires a scale, since without one the statement "the temporal direction is imaginary" has no metric content.

## The Thermal Structure of the Same Direction

The KMS condition is a statement about the *same* algebraic direction, and its scale is $\beta$. Three facts fix the parallel.

The direction is the algebraic one. The KMS strip is a strip in the *complex* time plane, and the direction along which the correlation functions are continued is the imaginary one — the direction of $i c t'$ in the material sector, spanned by the coefficient $i c t'$ that is imaginary by construction (*The KMS Condition and the Biquaternion Framework*). The shift $t'\mapsto t'+i\beta$ moves the real parameter along that algebraic direction.

The period in the time coordinate $t'$ is $\beta$, and the length is $c\beta$. The imaginary-time direction is compact with circumference $\beta$ *in that time coordinate*, so the thermal circle has circumference

$$
c\beta=\frac{c}{2\pi T},
$$

the coordinate period multiplied by the one factor that turns a time into a length, in the material sector's units. Three temperatures, $T=7.673\times10^{-33}$, $8.447\times10^{-31}$ and $2.816\times10^{-30}$, give the periods $\beta=2.074\times10^{31}$, $1.885\times10^{29}$ and $5.652\times10^{28}$, each the reciprocal of $2\pi T$. So the two scales multiply, and they are independent: $c$ comes from $\epsilon\mu$ and $\beta$ from $T$.

The same shape: a fixed direction with one real positive scale. Here is the parallel in its sharp form. The thermal structure is *also* a fixed algebraic direction — the algebra's imaginary-time axis — with *one real positive scale attached to it locally*, namely $\beta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)=\frac{1}{2\pi T\,(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)}$. It is pointwise: a temperature field is a field of local scales. It is global only in equilibrium, when $T$ is constant, exactly as the local complex structure is global only when $c$ is constant. And it requires a scale: without a temperature the statement "the imaginary time is periodic" has no period.

## The Parallel and the Disanalogy

The parallel is now precise, and so is its limit.

| | Local complex structure | Local thermal structure |
|---|---|---|
| Fixed algebraic direction | the imaginary-time axis, phase $i$ | the imaginary-time axis, phase $i$ |
| Scale attached to it | $c=1/\sqrt{\epsilon\mu}$ | $\beta=\frac{1}{2\pi T}$ |
| Character of the scale | real, positive, local | real, positive, local |
| Global in the limit | $c$ constant | $T$ constant (equilibrium) |
| What the algebra requires | $c$ is required: without it the quadratic form has no length | none: the imaginary direction exists without a temperature |

The last row is the disanalogy, and it is decided by the role each constant plays in the algebra. The biquaternion norm on the material sector is $\langle\tilde{Q}\rangle_{\natural}=(i r'_{t})^2+r_x^2+r_y^2+r_z^2$, and the scale $c$ is what gives the temporal term a physical size; without a scale the form is a formal expression in mixed units. $c$ is therefore a scale of the **algebra**: the algebra cannot state its own quadratic form without one, and the corpus records the result that $c$ "must appear for the algebra to state its own quadratic form" (§*The Physics Dimensions* of *Physics Units and the Original Planck Units*).

A temperature is not of that kind. The imaginary-time direction exists without it; the algebra's $i$ and the material sector's $i c t'$ are there whether or not any temperature is defined. A temperature enters only when an **energy is compared with a thermal scale**, that is, only on a state. The corpus's own formulation is that a temperature must appear for a time to be a period, and that the algebra cannot produce it, because the conversion between an energy and a temperature is invertible bookkeeping and not a statement about the algebra.

The consequence is the honest verdict on the open question: the thermal scale is of the same kind as $c$ at the level of a scale attached to the algebraic imaginary-time direction, and not of the same kind at the level of the algebra. The scale of the local complex structure is data of the algebra; the scale of the thermal structure is data of a state. A local thermal structure exists, and it is a structure on the *field of states*, not on the manifold: a pointwise period, not a pointwise metric.

## The Local Thermal Structure

That distinction has a checkable consequence, because the pointwise character of the thermal scale can be exhibited.

Tolman's law on the framework's metric. In a static metric the local temperature satisfies $T\sqrt{-g_{tt}}=\text{const}$. With the framework's $g_{tt}=-c^2$ this reads
$$
\boxed{\;T\,c=\text{const},
\qquad\text{so}\qquad
T\propto\frac{1}{c}\propto n\;}.
$$
The local temperature is inversely proportional to the local speed of light: where the medium is optically denser, the local temperature is higher. The relation was checked directly: with a reference $T_0=8.447\times10^{-31}$ at $c_1=1$, a point at $c_2=1.5$ carries $T=5.632\times10^{-31}$, and $Tc=8.447\times10^{-31}$ at both points. The pointwise character is the same as that of $c$: the temperature varies from point to point precisely as the local complex structure does, and the two variations are tied by the metric.

Two local temperatures of established physics. The two temperatures the corpus already treats are local in exactly this sense. The **Unruh temperature** of an accelerated observer,
$$
T=\frac{a}{4\pi^{2}\,c},
$$
is fixed by the local acceleration $a$ and the local light speed $c$, hence pointwise. The **Hawking temperature**,
$$
T_H=\frac{c^{3}}{16\pi^{2}M},
$$
is fixed by the local surface gravity of the horizon. Both read the same scale $\frac{1}{2\pi T}$ against the same algebraic imaginary-time direction, and both are owned elsewhere in the corpus (*Hawking Radiation in Biquaternionic Form*).

The thermal circle and the Matsubara direction. The compactness of the imaginary-time direction with period $\beta$ is what makes the Fourier modes discrete: the bosonic Matsubara frequencies are $2\pi n/\beta$ and the fermionic ones $(2n+1)\pi/\beta$. The thermal structure's scale is therefore what the spectral structure of the imaginary-time direction is measured in (*The Matsubara Thermal Formalism in Biquaternionic Form*). This is the thermal analogue of the statement that $c$ is the scale the *spatial* spectral structure of the local complex structure is measured in.

## The Thermal Structure and the Rotation

The thermal structure and the framework's Euclidean continuation are two readings of one direction, and neither needs the other. This is worth stating carefully, because the thermal partition function is usually reached by a Wick rotation.

**The standard route, quoted.** The usual treatment continues the real time, $\tau=it'$ with $t'=-i\tau$: the imaginary time coordinate $i c t'$ becomes the real $c\tau$, and the Euclidean formulation of thermal field theory is the theory on the compactified rotated direction with period $\beta$ (*Interpretation of the Wick Rotation in the Biquaternion Universe*). The central rotation $t'\mapsto \exp(i\theta_{\mathrm{cen}})t'$ is the same generator read on the time coordinate (*Special Element and Peirce Conventions*, §*The Central Map and Its Restrictions*). This is correct and standard.

Here $\theta_{\mathrm{cen}}$ is the central phase: it is the argument of a unit complex number, so it is real.

The alternative route, which needs no rotation. The imaginary-time bookkeeping of the construction can stay in the material sector, because the direction is already imaginary there; the positivity is the Hermitian form's, not a positive cone of $\mathbb{B}_{\Phi}$, which has none. The wave biquaternion is kept as $\tilde{P}_{\Phi,E} = i\omega_n e_t+\vec p_\Phi\in\mathbb{B}_{\Phi}$, where the Hermitian form is $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*} = \mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*}) = \sum_{\imath} Q_{1\imath}\overline{Q_{2\imath}}$, and $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} = \omega_n^2+\vec p_\Phi^2 = k_{\mathrm{eu}}^2 \ge 0$, where the biquaternion norm of the same element is indefinite; the two routes agree by the identity $\langle i\omega_n e_t+\vec p,\,i\omega_n e_t+\vec p\rangle_{*} = \langle -\omega_n e_t+\vec p\rangle_{\natural}$ (*The Matsubara Thermal Formalism in Biquaternionic Form*). What the temperature fixes is then not a rotation but a period.

The interpretation is that the thermal structure is the **compactification** of the same algebraic direction that the local complex structure leaves open, and that the scale of the compactification is $\frac{1}{2\pi T}$. In the medium, the sign of $\epsilon\mu$ decides whether the direction is Lorentzian or Euclidean (*The Effective Optical Metric of the Local Complex Structure*); in the state, the temperature decides the period. The two are independent, and they meet in one algebra.

**Boundary.** $\mathbb{B}_{\Phi}$ has no positive cone: the norm $\langle\tilde Q\rangle_{\natural}=-{r'_t}^2+|\vec r|^2$ is indefinite of signature $(3,1)$, so no density matrix, Gibbs state or entropy lives on the material sector. The thermal scale is a scale of a state, and the state is an informational-sector object; the material sector supplies the imaginary-time direction. Compare the two sector readings of the congruence parameter: *The Circle and the Hyperbola: Two Readings of the Congruence Parameter*.

## What Is Established and What Is Interpretation

**Established (physics).** The KMS condition and its strip of width $\beta=\frac{1}{2\pi T}$; the compactness of the imaginary-time direction and the Matsubara frequencies; Tolman's law $T\sqrt{-g_{tt}}=\text{const}$ in a static metric; the Unruh and Hawking temperatures; the numerical identities $c\beta=\frac{c}{2\pi T}$ and $Tc=\text{const}$ on the framework's metric.

**Established (algebra).** The local complex structure with its phase $i$ and its scale $c$; the material sector with the imaginary time coordinate $i c t'$; the fact that the thermal direction is the same algebraic direction; the identity $\langle i\omega_n e_t+\vec p,\,i\omega_n e_t+\vec p\rangle_{*} = \langle -\omega_n e_t+\vec p\rangle_{\natural}$, so the material-sector and rotated thermal routes agree; the corpus's result that $c$ is required by the algebra and a temperature is not.

**Interpretation.** That the parallel is precise enough to be called a *local thermal structure*; that this structure lives on the field of states and not on the manifold; that the thermal structure is the compactification of the same direction the local complex structure leaves open; and that the disanalogy — algebra scale against state scale — is the answer to the open question.

**Open.** Whether the state-dependence of the thermal scale can be given an algebraic home, for instance whether the modular Hamiltonian of the state plays the role that the central imaginary plays for the algebra; and whether the local thermal structure has consequences beyond the restatement of Tolman's law and the KMS condition.

## Physical Readings

The thermal scale reads as the local complex structure's partner on the state side. The algebra fixes the imaginary-time direction, the medium fixes its length through $c$, and the state fixes its period through $\beta=\frac{1}{2\pi T}$: three data for one direction, one of them algebraic and two of them pointwise and physical. Read on the medium, the temperature is a field tied to the local light speed by Tolman's law, $T\propto1/c$, so a denser medium is locally hotter and the thermal and optical structures vary together (*The Effective Optical Metric of the Local Complex Structure*). Read on the state, the thermal scale is what the imaginary time's periodicity is measured in, so the Matsubara spectrum is the spectrum of the algebra's own imaginary direction read with the state's scale (*The Matsubara Thermal Formalism in Biquaternionic Form*). Read on the argument route, the imaginary time is not produced by a rotation but is the sector's own direction, so the temperature fixes a period rather than performing a rotation. Read on the class of scales, the interpretation is the sharp answer to the question: the thermal scale is of the same kind as $c$ as a scale *attached to the imaginary-time direction*, and not of the same kind as $c$ as a scale *required by the algebra*, because the algebra states its quadratic form only with $c$ and states its imaginary direction with no help from a temperature.

## Summary

The question is whether the thermal scale is of the same kind as $c$. This article's answer is two-sided. The parallel can be made precise: the KMS condition attaches the scale $\beta=\frac{1}{2\pi T}$ to the *same* fixed algebraic imaginary-time direction that the local complex structure attaches the scale $c$ to; both scales are real, positive and local, hence pointwise, hence global only in the limiting case of a constant value; and the identity $c\beta=\frac{c}{2\pi T}$ between the material-sector circumference and the coordinate period is exact, checked for three temperatures.

The disanalogy is decided by the algebra's own requirement. The biquaternion norm $(i r'_{t})^2+r_x^2+r_y^2+r_z^2$ needs the scale $c$ to state a length, so $c$ is a scale of the algebra; the imaginary-time direction needs no scale at all, so a temperature is a scale of a state. The local thermal structure therefore exists, and it is a structure on the field of states: a pointwise period, not a pointwise metric. Its pointwise character is exhibited by Tolman's law on the framework's metric, $Tc=\text{const}$, so $T\propto1/c$: the local temperature varies with the local light speed, exactly as the local complex structure does, and the two are tied by the metric. The Unruh and Hawking temperatures are the two established local temperatures of the corpus read with the same scale, and the thermal circle is the compactified form of the algebraic imaginary-time direction, the same direction whose Lorentzian-or-Euclidean character is decided in the medium by the sign of $\epsilon\mu$ and in the state by the temperature. The circle is reached without a rotation: the wave biquaternion stays in $\mathbb{B}_{\Phi}$ as $i\omega_n e_t+\vec p$, and the positivity is the Hermitian form's, with the standard Wick route correct and agreeing by an identity.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $i$ | Central scalar imaginary, the fixed phase of the imaginary-time direction |
| $\mathbb{B}_{\Phi}$ | Material sector, $\tilde R_\Phi=i r'_{t}\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ |
| $\langle\tilde R_\Phi\rangle_{\natural}=(i r'_{t})^2+r_x^2+r_y^2+r_z^2$ | Biquaternion norm; needs the scale $c$ to have a length |
| $c=1/\sqrt{\epsilon\mu}$ | Local speed of light: the algebra's scale |
| $g_{\imath\jmath}=\mathrm{diag}(-c^2,1,1,1)$ | Framework's local metric |
| $\beta=\frac{1}{2\pi T}$ | Inverse temperature: the state's scale |
| $c\beta=\frac{c}{2\pi T}$ | Thermal circle in the material sector's units |
| $Tc=\text{const}$ | Tolman's law on the framework's metric; $T\propto1/c\propto n$ |
| $T=\frac{a}{4\pi^{2}\,c}$ | Unruh temperature: a local temperature |
| $T_H=\frac{c^{3}}{16\pi^{2}M}$ | Hawking temperature: a local temperature |
| $\omega_n=2\pi n/\beta$, $(2n+1)\pi/\beta$ | Bosonic and fermionic Matsubara frequencies |
| $\tilde{P}_{\Phi,E} = i\omega_n e_t+\vec p_\Phi\in\mathbb{B}_{\Phi}$ | Euclidean wave biquaternion; the material-sector route |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*} = \mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*}) = \sum_{\imath} Q_{1\imath}\overline{Q_{2\imath}}$ | Hermitian form; carries the thermal positivity without a rotation |

## Further Reading

- R. Tolman, "On the weight of heat and thermal equilibrium in general relativity," *Physical Review* 35 (1930) 904–924, and R. Tolman and P. Ehrenfest, "Temperature equilibrium in a static gravitational field," *Physical Review* 36 (1930) 1791–1798, for the pointwise character of temperature in a static field.
- W. G. Unruh, "Notes on black-hole evaporation," *Physical Review D* 14 (1976) 870–892, for the Unruh temperature.
- S. W. Hawking, "Particle creation by black holes," *Communications in Mathematical Physics* 43 (1975) 199–220, for the Hawking temperature.
- R. Haag, N. M. Hugenholtz, and M. Winnink, "On the equilibrium states in quantum statistical mechanics," *Communications in Mathematical Physics* 5 (1967) 215–236, for the KMS characterization of equilibrium.
- M. Le Bellac, *Thermal Field Theory* (Cambridge, 1996), for the imaginary-time formalism and the Matsubara frequencies.
- The companion articles: [Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), §*The Original Planck Units: The 1899 Set* (the placement of $c$ and of the thermal scale), [The Local Complex Structure and the Speed of Light](the-local-complex-structure-and-the-speed-of-light.html), [The Effective Optical Metric of the Local Complex Structure](the-effective-optical-metric-of-the-local-complex-structure.html), [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html), [The Matsubara Thermal Formalism in Biquaternionic Form](the-matsubara-thermal-formalism-in-biquaternionic-form.html), [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html), and [Hawking Radiation in Biquaternionic Form](hawking-radiation-in-biquaternionic-form.html).
