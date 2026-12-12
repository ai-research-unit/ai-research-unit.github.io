# __The Lorentz Transformation as a Biquaternionic Rotation (simplified)__

----> <a href="../articles_physics/the-lorentz-transformation-as-a-biquaternionic-rotation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Under the $ir'_t$ convention the Minkowski interval becomes a Euclidean quadratic form, so the Lorentz transformation is a rotation of the complexified four-dimensional space, implemented on four-vectors by rotor conjugation $\tilde Q_2=\tilde U_{\mathrm b}\tilde Q\tilde U_{\mathrm b}^{*}$ with the boost biquaternion $\tilde U_{\mathrm b}=\exp(\tfrac{\theta_{\mathrm{rap}}}{2}i\vec u_{\mathrm b})$ — the imaginary unit in the vector part is exactly what makes the transformation a boost rather than a spatial rotation.

## The Load-Bearing Ideas

### 1. The $ir'_t$ convention absorbs the Lorentzian signs into the complex structure

$$
ds^{2}=-dr_t'^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}\ \xrightarrow{\ x_0=ir'_t\ }\ ds^{2}=(x_0)^{2}+(x_1)^{2}+(x_2)^{2}+(x_3)^{2}.
$$

With $x_0=ir'_t$ and $r'_t$ real the coordinates are complex, so the group that preserves this general plain bilinear form is $SO(4,\mathbb{C})$, the group of complex rotations — the Lorentzian sign pattern has been absorbed into the complex structure of the time coordinate, and that is what makes the Lorentz transformation a rotation.

### 2. The boost biquaternion, and why $i$ appears

$$
\tilde U_{\Psi,\mathrm b}=\exp\Bigl(\frac{\theta_{\mathrm{rap}}}{2}i\vec u_{\mathrm b}\Bigr)=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
$$

with rapidity $\theta_{\mathrm{rap}}$ and unit boost direction $\vec u_{\mathrm b}$, tied to the velocity $\vec v_b=v_b\vec u_{\mathrm b}$ by

$$
\cosh\theta_{\mathrm{rap}}=\gamma,\qquad \sinh\theta_{\mathrm{rap}}=\gamma v_b,\qquad \tanh\theta_{\mathrm{rap}}=v_b,\qquad \gamma=\frac{1}{\sqrt{1-v_b^{2}}}=\cosh\theta_{\mathrm{rap}},\qquad \theta_{\mathrm{rap}}\ \text{for the element's own boost}.
$$

Four properties: it lies in the Hermitian subspace $\mathbb{B}_\Psi$ (real scalar part, purely imaginary vector part); it is Hermitian, $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$; it has unit norm, since $\tilde U\tilde U^{\natural}=(\cosh^{2}\tfrac{\theta}{2}-\sinh^{2}\tfrac{\theta}{2})e_t=e_t$ using $\vec u_{\mathrm b}^{2}=-e_t$; and it is a rotor — an even element that generates a rotation by conjugation.

The imaginary unit is the marker that converts a spacelike rotation into a timelike one. A spatial rotation about $\vec u_{\mathrm r}$ by $\theta_{\mathrm{rot}}$ has rotor $\cos\tfrac{\theta_{\mathrm{rot}}}{2}+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ with a real vector part and $\vec u_{\mathrm r}^{2}=-e_t$ (a spacelike bivector); the boost has a purely imaginary vector part with $(i\vec u_{\mathrm b})^{2}=+e_t$ (a timelike bivector). Both are rotors, both satisfy unit norm, both act by conjugation; the difference is the sign of the vector part squared, and that is the algebraic distinction between a rotation in a spacelike plane and one in a timelike plane.

### 3. The conjugation, and what it preserves

$$
\tilde Q_2=\tilde U_{\Psi,\mathrm b}\tilde Q\tilde U_{\Psi,\mathrm b}^{*};
$$

for a pure boost $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$ (Hermitian rotor) so the conjugation reads $\tilde Q_2=\tilde U\tilde Q\tilde U$, while for a general transformation $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ is not Hermitian and the starred form must be used. The same conjugation applies to every element of the anti-Hermitian subspace $\mathbb{B}_\Phi$ — $\tilde A_{\Phi,2}$, $\tilde V_{\Phi,2}$, $\tilde P_{\Phi,2}$, $\tilde J_{\Phi,2}$ all take the same form. It preserves $\mathbb{B}_\Phi$ (a unit-norm rotor sandwiching an anti-Hermitian element gives an anti-Hermitian element); it preserves the biquaternion norm, $\tilde A_{\Phi,2}\tilde A_{\Phi,2}^{\natural}=\tilde A_\Phi\tilde A_\Phi^{\natural}$, which is the biquaternion expression of the Lorentz invariance of the Minkowski interval; and it is a group action, since the product of two rotors generates the composition of the two transformations.

### 4. The boost is the square root of the four-velocity

Given the four-velocity $\tilde V_\Phi=\gamma(i\,e_t+\vec v)$,

$$
\tilde U_{\Psi,\mathrm b}=\sqrt{-i\tilde V_\Phi^{\natural}},
$$

because $\tilde U_{\Psi,\mathrm b}^{2}=\cosh\theta_{\mathrm{rap}}+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b}=\gamma+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, and $-i\tilde V_\Phi^{\natural}=-i\gamma(i e_t-\vec v)=\gamma e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. The square root is multivalued by sign, and the two branches implement the same transformation, since $\tilde U$ and $-\tilde U$ differ by the kernel element $-1$ of the two-to-one map $SL(2,\mathbb{C})\to SO^{+}(1,3)$; a boost by $-\theta_{\mathrm{rap}}$ is a different element, the quaternion conjugate $\tilde U_{\Psi,\mathrm b}^{\natural}$. The conventional branch is selected by requiring the real scalar part positive, $\cosh(\theta_{\mathrm{rap}}/2)>0$.

### 5. The group, and the submanifold that is not a subgroup

The unit-norm biquaternions, $\{\tilde Q:\tilde Q\tilde Q^{\natural}=e_t\}$, form a group isomorphic to $SL(2,\mathbb{C})$, the $2\times2$ complex matrices of determinant $1$, and the map to the proper orthochronous Lorentz group $SO^{+}(1,3)$ is two-to-one, exactly as in the matrix formulation. Pure boosts are the Hermitian elements and do not form a subgroup, because the product of two non-collinear boosts is generally a boost plus a spatial rotation (the Thomas–Wigner rotation), which is not Hermitian — so the pure boosts are a symmetric submanifold and not a group. Pure spatial rotations are the elements with real vector part, lying in the real quaternion subalgebra and forming $SU(2)\subset SL(2,\mathbb{C})$. The general transformation is the product, a general element of $SL(2,\mathbb{C})$.

### 6. What the algebra does not fix: the angle and the parameterisation

Nothing in the algebra forces the boost's rotation angle to be imaginary — the algebra expresses a boost with a real angle as readily as one with an imaginary angle. That is what the constancy of the light speed forces, at second order; the first-order experiments place the same constraint on the velocity-addition law; and the rapidity with $\tanh\theta_{\mathrm{rap}}=v_b$ is an interpretation of the experiments and not of the algebra.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| Experiment | Order in $\beta$ | What it measures | Result |
|---|---|---|---|
| Aberration of starlight, Bradley, 1725 | first | the apparent direction of a star as the Earth's velocity turns through the year | $9.9387\times10^{-5}$ of annual shift, equal to the classical $\tan\alpha=\beta$ |
| Light drag in moving water, Fizeau, 1851 | first | the speed of light in water of velocity $v$ | the Fresnel fraction $1-1/n^{2}$ of $v$, which is $0.435$ at $n=1.33$ |
| Ether drift, Michelson 1881, Michelson and Morley 1887 | second | the round-trip light time in two perpendicular arms | null, where about $0.37$ fringe was expected at $1.0\times10^{-4}$ |

Aberration settles nothing by itself: at $v=9.937\times10^{-5}$ the aberration angle is $9.9387\times10^{-5}$, the observed shift, and the classical $\tan\alpha=\beta$ follows from a ballistic picture of light as well as from a wave in a stationary ether — the experiment shows a relative velocity, not which kinematics governs it. Fizeau's drag is first order and partial: an ether neither dragged nor displaced predicts no dependence, a fully dragged ether the whole $v$, and what is measured is $0.435$ at $n=1.33$ — accommodated historically by postulating a partial drag, so the experiment does not by itself refute Galilean kinematics, though the relativistic velocity-addition formula reproduces Fresnel's fraction exactly at first order. Michelson–Morley is second order and decisive: the ether wind enters as $(v)^{2}=1.0\times10^{-8}$ at $1.0\times10^{-4}$, the expected shift is that factor times the effective optical path over the wavelength — $0.37$ fringe for an arm of about $2.71514\times10^{35}$ and $\lambda=1.4563\times10^{28}$, within the interferometer's reach — and the measured shift was consistent with zero, which made the ether immobile with respect to the Earth and so contradicted both aberration and Fizeau.

The classical rescue and its price: the FitzGerald–Lorentz contraction by $1/\gamma$, of order $\beta^{2}/2$, which is $5.0\times10^{-9}$ at the orbital speed, hides the ether wind and is a deformation inserted against the kinematics, not derived from anything — which is why it is not the ancestor of the biquaternionic rotor.

What the experiments do and do not decide: they select the group $SO^{+}(1,3)$, and every faithful representation of that group reproduces them, so they can neither confirm nor refute the biquaternionic reformulation; a reformulation must be judged by what it predicts beyond the group.

## What the Article Does Not Claim

- The formulation is a reformulation of the second postulate, not a competitor to it: the 1905 postulates — the vacuum speed of light the same in every inertial frame whatever the motion of the source, and the laws of physics the same form in every inertial frame — replace the inserted contraction by a kinematics.
- Nothing in the experimental section is biquaternionic or a result of this corpus: the optical experiments, the contraction hypothesis and the two postulates are standard special relativity, recorded from one source and recomputed arithmetically where a number appears.
- The formal derivation decides neither the angle nor the parameterisation — the algebra does not forbid a real angle, and the rapidity is an interpretation.
- Nothing below depends on which real slice the rotor is displayed on: the subscripts record the slice, and the two spellings are one element with one multiplication.
- The bounds that could tell the reformulation apart from the group belong to the empirical-status article, not here.

## Five-Sentence Summary

1. The $ir'_t$ convention turns the Minkowski interval into a Euclidean form in complex coordinates, so the Lorentz transformation is a complex rotation.
2. The boost biquaternion $\cosh(\theta_{\mathrm{rap}}/2)+i\sinh(\theta_{\mathrm{rap}}/2)\vec u_{\mathrm b}$ is Hermitian, unit-norm and a rotor, and its imaginary vector part with $(i\vec u_{\mathrm b})^{2}=+e_t$ is exactly what distinguishes a timelike from a spacelike rotation.
3. Rotor conjugation preserves the anti-Hermitian subspace, preserves the biquaternion norm — the algebraic statement of interval invariance — and composes as a group action.
4. The boost is the square root of the conjugate four-velocity up to $-i$, multivalued by a sign that lies in the kernel of the two-to-one map onto $SO^{+}(1,3)$, with boosts a symmetric submanifold rather than a subgroup and rotations the $SU(2)$ subgroup.
5. The algebra cannot fix the imaginary angle or the rapidity, and the three optical experiments — aberration at first order, Fizeau at first order with $0.435$, Michelson–Morley at second order with $0.37$ fringe expected and zero seen — select the group, not the representation.

## One-Sentence Version

Once time is written as $ir'_t$ the Lorentz transformation is a rotation generated by a Hermitian unit-norm boost biquaternion whose imaginary vector part encodes the timelike plane, and everything the algebra then fixes is the group $SL(2,\mathbb{C})\to SO^{+}(1,3)$ while the imaginary angle itself is fixed by experiment.

## What This Simplification Omits

- The verification against component formulas, the closed-form rotor and bisector property, the active/passive/relative section and reciprocal basis, the complex-rotation and local-complex-structure sections, the open questions, the Summary of Notation and Further Reading.

Kept: the interval and its Euclidean rewriting with the $SO(4,\mathbb{C})$ statement; the boost formula with all three rapidity relations and $\gamma$; all four properties with the unit-norm computation; the rotation-versus-boost comparison with both squared bivectors; the conjugation with its three properties and the general non-Hermitian rotor; the four-velocity square root with its derivation and the kernel/sign statement; the group structure with $SL(2,\mathbb{C})$, the two-to-one map, Thomas–Wigner, $SU(2)$; the experiment table with every number; the analysis of what each experiment settles; the FitzGerald–Lorentz contraction and its price; the two things the derivation does not decide; all listed limits.
