# __Relativity in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/relativity-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Relativity is already in the biquaternion algebra: a point of spacetime is an anti-Hermitian element $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$, the interval is its biquaternion norm, a change of frame is one rotor acting by conjugation $\tilde R_\Phi\mapsto\tilde U\tilde R_\Phi\tilde U^{*}$, and the Lorentz group is the group of unit-norm elements — so the minus sign of the Minkowski metric is the square of the scalar imaginary, and every invariant of a four-vector is a norm. The four-vector content is material; the group is not: the unit-norm condition is imposed in the full algebra, and the same rotor acts on $\mathbb{B}_{\Psi}$ by congruence.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra; $\mathbb{B}_{\Phi}$ the anti-Hermitian sector (four-vectors, the material half), $\mathbb{B}_{\Psi}$ the Hermitian sector, $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$; $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$ an event with real $r'_t$ and real vector $\vec r_\Phi$; $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$ the biquaternion norm; ${}^{\natural}$ the quaternion conjugation and ${}^{*}$ the Hermitian conjugation; $\delta_{\imath\jmath}=(1,1,1,1)$ the unit metric; $\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ a boost rotor; $\tilde u_{\mathrm r}$ a rotation rotor, a real unit quaternion; $\tilde U_{\mathrm{lor}}=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ a general rotor; $\theta_{\mathrm{rap}}$ a rapidity with $\tanh\theta_{\mathrm{rap}}=v_b$ and $\gamma=\cosh\theta_{\mathrm{rap}}$; $\tilde V_\Phi$, $\tilde P_\Phi$, $\tilde A_\Phi$ the four-velocity, four-momentum and four-potential; $\tilde F=i\vec E-c\vec B$ the field strength, $c$ the speed in the medium and $c_0=1$ in vacuum; $J_{\imath}=\tfrac12\vec e_{\imath}$, $K_{\imath}=\tfrac12 i\vec e_{\imath}$ the generators; $\mathrm{SL}(2,\mathbb{C})$, $\mathrm{U}(2)$, $\mathrm{SU}(2)$ the unit-norm, $*$-unitary and rotation groups.

## The Load-Bearing Ideas

### 1. One metric, and the time is imaginary

The interval is $ds^2=-d{r'_t}^2+d\vec r^2$, and with $q_0=i r'_t$ it is a sum of four squares in the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$. The Lorentzian pattern is not an entry of the form; it is $i^2=-1$. The textbook alternative, a real time and $g_{\imath\jmath}=\mathrm{diag}(-1,1,1,1)$, is the same geometry with the $i$ moved into the metric, and its price is that the $i$ must then reappear in every formula that mixes time with space. A frame carries a coordinate, not a metric.

### 2. A point of spacetime is an element, and the interval is its norm

$\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$ is anti-Hermitian and lies in $\mathbb{B}_{\Phi}$, and

$$
\langle\tilde R_\Phi\rangle_\natural=-{r'_t}^2+\lvert\vec r_\Phi\rvert^2=ds^2 .
$$

Timelike is a negative norm, spacelike a positive one, null a vanishing one; the N-null elements are the zero divisors, so the light cone is the zero-divisor cone. A displacement is a difference of two elements, and the conjugation is linear, so preserving all intervals is preserving the norm of every element.

### 3. A change of frame is one rotor

$$
\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b},\qquad
\tilde R_{\Phi,2}=\tilde U_{\mathrm b}\tilde R_\Phi\tilde U_{\mathrm b}^{*}.
$$

The boost rotor is Hermitian and of unit norm, lying in $\mathbb{B}_{\Psi}$; its vector part is imaginary, and that $i$ is the entire difference from the rotation rotor $\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$, whose vector part is real. At $\theta_{\mathrm{rap}}=0.8$ the conjugation carries $i e_t$ to $1.337435\,i e_t-0.888106\,\vec e_x$ and $\vec e_x$ to $-0.888106\,i e_t+1.337435\,\vec e_x$, which is the standard transformation with $\cosh\theta_{\mathrm{rap}}=\gamma$ and $\sinh\theta_{\mathrm{rap}}=\gamma v_b$.

### 4. The interval survives because the norm is multiplicative

$$
\langle\tilde Q_1\tilde Q_2\rangle_\natural=\langle\tilde Q_1\rangle_\natural\langle\tilde Q_2\rangle_\natural,\qquad
\langle\tilde U\tilde R_\Phi\tilde U^{*}\rangle_\natural=\left\lvert\langle\tilde U\rangle_\natural\right\rvert^{2}\langle\tilde R_\Phi\rangle_\natural .
$$

On the unit-norm group the factor is one. The conjugation is an isometry and not an automorphism: the product of two images equals the image of the product only when $\tilde U^{*}\tilde U$ is central, and for a boost $\tilde U^{*}\tilde U=\tilde U^2=\gamma+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ is not.

### 5. One congruence, two normalisations, two groups

| normalisation | condition | group | role |
| --- | --- | --- | --- |
| $*$-unitary | $\tilde Q\tilde Q^{*}=e_t$ | $\mathrm{U}(2)$ | quantum dynamics and channels on $\mathbb{B}_{\Psi}$ |
| unit norm | $\tilde U\tilde U^{\natural}=e_t$ | $\mathrm{SL}(2,\mathbb{C})$ | the Lorentz group on $\mathbb{B}_{\Phi}$ |
| both | both conditions | $\mathrm{SU}(2)$ | the spatial rotations |

The same map acts in both halves and only the normalisation decides whether it is a change of frame or a change of state. A boost is a Lorentz element that is not $*$-unitary; the intersection is the unit real quaternions.

### 6. The group, its generators, and why the boosts do not close

The unit-norm elements are $\mathrm{SL}(2,\mathbb{C})$, because the norm is the determinant, and the map to $\mathrm{SO}_{+}(1,3)$ is two-to-one with kernel $\{\pm e_t\}$. The six generators are $J_{\imath}=\tfrac12\vec e_{\imath}\in\mathbb{B}_{\Phi}$ and $K_{\imath}=\tfrac12 i\vec e_{\imath}\in\mathbb{B}_{\Psi}$, with brackets

$$
[J_{\imath},J_{\jmath}]=J_{k},\qquad [J_{\imath},K_{\jmath}]=K_{k},\qquad [K_{\imath},K_{\jmath}]=-J_{k} .
$$

The minus in the third bracket is the Lorentzian sign pattern read on the generators: with a plus the algebra would be $\mathfrak{so}(4)$. The six span a six-real-dimensional subspace closed under the commutator and not under the product.

### 7. The four-vectors and their norms

Every four-vector is an element of $\mathbb{B}_{\Phi}$ and every invariant is its norm: $\langle\tilde V_\Phi\rangle_\natural=-1$ with $\tilde V_\Phi=\gamma(i e_t+\vec v_b)$ and $\tilde U_{\mathrm b}=\sqrt{-i\tilde V_\Phi^{\natural}}$; $\langle\tilde P_\Phi\rangle_\natural=-m^2$ with $\tilde P_\Phi=m\tilde V_\Phi=iEe_t+\vec p_\Phi$, so the mass shell is a level set of the norm and the N-null cone of the norm is the massless cone; $\tilde A_\Phi=i\xi e_t+\vec A_\Phi$ transforms by the same rotor as the position. The field strength is the exception: a pure vector $\tilde F=i\vec E-c\vec B$ of vanishing scalar part, where $c=1/\sqrt{\epsilon\mu}$ is the speed in the medium and the vacuum value is $c_0=1$, so that in vacuum the field prints as $i\vec E-\vec B$; it transforms in the antisymmetric-tensor representation and its two invariants are $\langle\tilde F\rangle_\natural=-[\vec E^2-c^2\vec B^2]-2ic\,\vec E\cdot\vec B$.

### 8. Three effects that are arithmetic

A null ray along the boost is scaled by $e^{\mp\theta_{\mathrm{rap}}}$ — the Doppler factor, $0.449329$ and $2.225541$ at $\theta_{\mathrm{rap}}=0.8$; a transverse null ray tilts by $\sin\alpha=\tanh\theta_{\mathrm{rap}}=v_b$, which is $0.664036$ at the same rapidity — aberration; and collinear rapidities add, giving $v_{12}=(v_1+v_2)/(1+v_1v_2)$ and $0.5\oplus0.5=0.8$ — velocity addition. These are checks that the rotor is the Lorentz transformation.

### 9. What the algebra does not choose

The algebra writes real and imaginary angles alike, so the kinematics is selected by experiment: aberration and the Fizeau drag at first order, the Michelson–Morley null result at second order. The rapidity is a parameterisation of a one-parameter group and not an element of the algebra. A reformulation of the group reproduces the group's experiments by construction, so it predicts nothing beyond the group on the developed domains.

## The Dictionary from the Usual Writing

| usual | biquaternion | what moves in the translation |
| --- | --- | --- |
| event $q_{\imath}=(i r'_t,\vec r)$ | $\tilde R_\Phi\in\mathbb{B}_{\Phi}$ | the quadruple is one element |
| metric $g_{\imath\jmath}=\mathrm{diag}(-1,1,1,1)$ | unit metric, with the explicit $i$ | the minus is $i^2$ |
| interval $\sum g_{\imath\jmath}dq_{\imath}dq_{\jmath}$ | $\tilde R_\Phi\tilde R_\Phi^{\natural}$ | the form is a product |
| $\Lambda_{\imath\jmath}$ with $\Lambda^{\mathsf T}g\Lambda=g$ | $\tilde U$ with $\tilde U\tilde U^{\natural}=e_t$ | one scalar condition replaces the quadratic one |
| $q_{2\imath}=\sum_{\jmath}\Lambda_{\imath\jmath}q_{\jmath}$ | $\tilde R_\Phi\mapsto\tilde U\tilde R_\Phi\tilde U^{*}$ | the sum over an index is a multiplication |
| $\mathrm{SO}_{+}(1,3)$ | $\mathrm{SL}(2,\mathbb{C})$, two-to-one | one group, two names |
| $\mathrm{SO}(3)$ | unit real quaternions | the intersection $\mathrm{SU}(2)$ |
| boost, $\gamma$, $v_b$ | imaginary vector part, $\cosh\theta_{\mathrm{rap}}=\gamma$ | the $i$ is the whole difference |
| $u_{\imath}$, $p_{\imath}$, $A_{\imath}$ | $\tilde V_\Phi$, $\tilde P_\Phi$, $\tilde A_\Phi$ | the invariant is a norm |
| $F_{\imath\jmath}$ | $\tilde F=i\vec E-c\vec B$ | the field is a pure vector |
| generators of $\mathfrak{so}(1,3)$ | $J_{\imath}$ in $\mathbb{B}_{\Phi}$, $K_{\imath}$ in $\mathbb{B}_{\Psi}$ | three in each sector |

Three warnings. The matrix is a display and not a second object: each $\Lambda_{\imath\jmath}$ has two rotors, $\pm\tilde U$. The coefficient $i$ is not a unit, and $i e_t$ is not $i\vec e_{\imath}$, because $(i\vec u_{\mathrm b})^2=+e_t$ while $\vec u_{\mathrm r}^2=-e_t$; moving the $i$ from one slot to the other exchanges a boost for a rotation. The congruence is a similarity only for a $*$-unitary element, and a boost is Hermitian, so $\tilde U^{*}\ne\tilde U^{-1}$ and a step that cancels $\tilde U$ against $\tilde U^{*}$ is invalid here. The test is that the translated formula is an element of $\mathbb{B}_{\Phi}$, that every invariant is a norm or a difference of norms, and that no free index, no $g_{\imath\jmath}$ and no $4\times4$ array survives.

## Five-Sentence Summary

1. A point of spacetime is $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$ and the interval is its biquaternion norm, the minus sign being $i^2$.
2. A change of frame is one unit-norm rotor acting by $\tilde R_\Phi\mapsto\tilde U\tilde R_\Phi\tilde U^{*}$, and the unit-norm elements are $\mathrm{SL}(2,\mathbb{C})$, a two-to-one cover of the proper orthochronous Lorentz group.
3. The interval is preserved because the norm is multiplicative and $\lvert\langle\tilde U\rangle_\natural\rvert^{2}=1$ on the group; the conjugation is an isometry and not an automorphism.
4. The boost is $\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ and the rotation is the same display with a real vector part, one factor of $i$ separating a closed direction from an open one.
5. The four-vectors are the elements of $\mathbb{B}_{\Phi}$, their invariants are norms, and the Doppler factor, the aberration and the velocity-addition law follow as arithmetic.

## One-Sentence Version

Relativity in biquaternionic form identifies events with the anti-Hermitian elements of $\mathbb{B}$, the interval with their biquaternion norm, and changes of frame with the conjugations by unit-norm elements, so that the Lorentz group, its four-vector invariants and its kinematics follow from the algebra's norm rather than from a postulated metric.

## What This Simplification Omits

- The full verification of the boost action on the four-potential, the active and passive readings, the density of frames and the proof that the exponential map leaves the Lie algebra, the invariant form and the Casimirs, the field-strength transformation law with its scope in a medium, the topology of the two-sheeted cover, the open-questions discussion and the notation table.

Kept: the claim; the symbol list; the dictionary from the usual writing with its three warnings and its test; the unit metric and the imaginary time; the event element and the three signs of the norm; the boost and rotation rotors with the numerical check at $\theta_{\mathrm{rap}}=0.8$; the multiplicativity of the norm and the failure of the automorphism property; the two normalisations and the three groups; the six generators and the Lorentzian bracket; the four-vectors with their norms and the field strength; the three arithmetic effects; and the empirical boundary.
