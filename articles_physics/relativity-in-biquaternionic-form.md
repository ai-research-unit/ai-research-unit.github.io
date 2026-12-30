# __Relativity in Biquaternionic Form__

----> <a href="../articles_physics_simplified/relativity-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Standard relativity presents a change of frame as a coordinate transformation. A $4\times4$ real matrix $\Lambda_{\imath\jmath}$ acts on the coordinate quadruple, and the interval survives because the matrix satisfies the quadratic condition $\sum_{\imath\jmath}\Lambda_{\imath\imath'}g_{\imath\jmath}\Lambda_{\jmath\jmath'}=g_{\imath'\jmath'}$ for the metric $g_{\imath\jmath}=\mathrm{diag}(-1,1,1,1)$. Three objects are kept apart: the point, the matrix and the metric.

In the biquaternion formulation the three are one. A point of spacetime is an element of the algebra, $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$, where $i$ is the central imaginary unit — the same $i$ of the quantum phase and not a coefficient attached to the time — and $r'_t$ is a length, so that the time coordinate $i r'_t$ is imaginary. A change of frame is a rotor, one element $\tilde U$ multiplied on the left and its conjugate on the right,

$$
\tilde R_\Phi\ \longmapsto\ \tilde U\,\tilde R_\Phi\,\tilde U^{*}.
$$

The interval is the biquaternion norm, $\langle\tilde R_\Phi\rangle_\natural=\tilde R_\Phi\tilde R_\Phi^{\natural}=-{r'_t}^2+\lvert\vec r_\Phi\rvert^2$, where the quaternion conjugation ${}^{\natural}$ fixes $e_t$ and $i$ and negates the vector units $\vec e_{\imath}$, and it survives the transformation because the norm is multiplicative and the rotor has norm one. No matrix, no metric tensor and no free index appears.

**The claim.** The kinematics of a frame change is one conjugation in one algebra. The minus sign of the Minkowski interval is the square of the scalar imaginary. The Lorentz group is the group of unit-norm elements. The four-vectors are the anti-Hermitian elements, and their invariants are norms. Every one of these statements is a reading of the multiplication, not an added structure. The four-vector content is material; the group is not: the unit-norm condition is imposed in the full algebra, and the same rotor acts on $\mathbb{B}_{\Psi}$ by congruence (a boost there is a frame change, not a channel).

**The dictionary, and the three warnings.** A reader who knows the standard formalism needs three things: the dictionary, the places where it stops being literal, and the test that a translated formula has closed. §*The Dictionary* gives the table and the three warnings. The first warning is that the matrix $\Lambda_{\imath\jmath}$ is a display of the rotor and not a second object. The second is that the coefficient $i$ is not one of the units: the time direction is $i e_t$ and a spin direction is $i\vec e_{\imath}$, and exchanging the two turns a boost into a rotation. The third is that the congruence is a similarity only for a $*$-unitary element, and a boost is not one.

**What is derived and what is imported.** The article derives the flat kinematics: the transformation, the group, the invariants of the four-vectors, the Doppler factor and the aberration angle. It imports the dynamics, that is, the field equations the transformation is applied to, and it imports the empirical fact that the boost angle is imaginary. §*What the Transformation Does Not Fix* states the boundary, and it is the reason this article is a reformulation and not a new theory.

**The order.** §*The One Metric and the Imaginary Time* fixes the form of the interval. §*The Element of a Point* puts spacetime into the algebra. §*The Dictionary* gives the correspondences and the test. §*The Transformation Is One Rotor* writes the boost and checks it against the components. §*Three Effects the Algebra Gives at Once* reads the Doppler factor, the aberration and the velocity composition off the same rotor. §*Why the Interval Survives* proves the invariance. §*The Group and Its Generators* identifies the group and its Lie algebra. §*The Four-Vectors and Their Norms* collects the objects that transform. §*What the Transformation Does Not Fix* states what experiment decides. §*The Material Half and the Quantum Half* places the article beside its companion.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The speed of light in the medium is $c=1/\sqrt{\epsilon\mu}$, and the vacuum speed is $c_0=1$; the vacuum case is written $c=1$ throughout.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the complex four-dimensional carrier and its coordinate systems | [The Complex Four-Dimensional Space of the Biquaternion Carrier](../articles_maths/the-complex-four-dimensional-space-of-the-biquaternion-carrier.html) |
| the Hermitian and anti-Hermitian subspaces and the two real slices | [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the quaternionic bilinear product and its norm: the interval and its sign | [The Algebraic Norm of the Quaternionic Bilinear Product](../articles_maths/the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |
| the standard Hermitian and bilinear forms on the carrier | [The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier](../articles_maths/the-standard-hermitian-and-bilinear-forms-on-the-biquaternion-carrier.html) |
| the two-sided rotor action, the orbits and their invariants | [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html) |
| the four products, their forms and their halves | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |

## The One Metric and the Imaginary Time

The interval is

$$
ds^2=-d{r'_t}^2+dr_x^2+dr_y^2+dr_z^2 .
$$

The time coordinate is a length, and the minus sign is carried by the coefficient and not by the form. Write $q_0=i r'_t$ and $q_{\imath}=r_{\imath}$ for the three spatial coordinates. Then

$$
ds^2=(i\,dr'_t)^2+dr_x^2+dr_y^2+dr_z^2=\sum_{\imath} dq_{\imath}^2 ,
$$

which is the norm of the coefficient quadruple in the unit metric

$$
\delta_{\imath\jmath}=(1,1,1,1).
$$

The four coefficients enter with one sign. The Lorentzian pattern is not in the metric; it is in the fact that $q_0$ is imaginary, because $i^2=-1$.

That is the whole metric question of the series, and it is decided once. A frame carries a coordinate, not a metric: the unit metric is the same in every frame because it is the Gram matrix of the four units, and the units do not change. The minus sign is a fact of arithmetic, $(i e_t)^2=-e_t$, and no article has to declare it again. The construction, its ten fixed entries and the proof that nothing was chosen are in *The Unit Metric in the Biquaternion Universe*.

**The alternative, and its price.** One can instead keep the time coordinate real and put the minus into the form, $g_{\imath\jmath}=\mathrm{diag}(-1,1,1,1)$ with $q_0=r'_t$. That is the textbook language, and it is not an error: it is the same geometry with the $i$ moved from the coordinate into the metric. The series does not write it. The price of the textbook form is that the factor $i$ then has to reappear in every formula that mixes time with space, in the generators of the boosts and in the phase of a wave function, and it reappears without a home of its own. Keeping the $i$ in the coordinate gives it that home: it is the central element of the algebra, the same $i$ that appears in the evolution factor of the quantum half.

**The Euclidean appearance is the point and not an accident.** Because the form is a sum of four squares, its isometry group over $\mathbb{C}$ is $O(4,\mathbb{C})$, the complex orthogonal group, and the maps among them that also preserve the anti-Hermitian slice are the Lorentz group. Its identity component is $\mathrm{SO}(4,\mathbb{C})$. A rotation in the plane of the time coordinate $q_0=i r'_t$ and one spatial coordinate is available at every complex angle: at a real angle it is a rotation of Euclidean four-space, and at the imaginary angle $i\theta_{\mathrm{rap}}$ it is the boost of rapidity $\theta_{\mathrm{rap}}$. The Lorentz algebra is spanned, over the reals, by the spatial rotations and by $i$ times the rotations that mix the time direction with a spatial one, and that span is a real form of $\mathfrak{so}(4,\mathbb{C})$. This is the precise sense in which a Lorentz transformation is a rotation, and it is why the boost angle in this article is a rapidity and not an angle. §*The Transformation Is One Rotor* computes it.

## The Element of a Point

A point of spacetime is an element of the material sector,

$$
\tilde R_\Phi=i r'_t\,e_t+\vec r_\Phi,\qquad \vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

with $r'_t$ and the three $r_{\imath}$ real. Its scalar part is imaginary and its vector part is real, so it is anti-Hermitian, $\tilde R_\Phi^{*}=-\tilde R_\Phi$, and it lies in $\mathbb{B}_{\Phi}$.

The biquaternion norm of that element is the interval of the point from the origin:

$$
\langle\tilde R_\Phi\rangle_\natural=\tilde R_\Phi\tilde R_\Phi^{\natural}=i r'_t\cdot i r'_t+\vec r_\Phi\cdot\vec r_\Phi=-{r'_t}^2+\lvert\vec r_\Phi\rvert^2=ds^2 .
$$

The three signs of the interval are therefore the three signs of the norm. A point is **timelike** when $\langle\tilde R_\Phi\rangle_\natural<0$, **spacelike** when it is positive, and **null** when the norm vanishes. The N-null elements are the zero divisors of the algebra: they are nonzero, and their product with their conjugate vanishes, $\tilde R_\Phi\tilde R_\Phi^{\natural}=0$. Their square does not: $\tilde R_\Phi^{2}=2i r'_t\,\vec r_\Phi-({r'_t}^{2}+\lvert\vec r_\Phi\rvert^{2})e_t$, which is nonzero unless the element is zero, so the vanishing is a property of the norm and not of the product. The light cone of the origin is the zero-divisor cone of $\mathbb{B}_{\Phi}$, and this is why the cone plays the same role here as the light cone in the standard formulation.

A displacement is a difference of two elements and transforms as one does, because the conjugation is linear:

$$
\tilde U(\tilde R_{\Phi,2}-\tilde R_{\Phi,1})\tilde U^{*}=\tilde U\tilde R_{\Phi,2}\tilde U^{*}-\tilde U\tilde R_{\Phi,1}\tilde U^{*}.
$$

So the interval between two points is the norm of their difference, and the statement that the transformation preserves every interval is the statement that it preserves the norm of every element.

**Why the material sector carries positions.** The two sectors of the algebra split the physical roles, and the split is a reading of the star and not a further postulate. The anti-Hermitian sector $\mathbb{B}_{\Phi}$ carries the four-vectors: positions, velocities, momenta, potentials. The Hermitian sector $\mathbb{B}_{\Psi}$ carries the states and the observables of the quantum half, and its elements are fixed by the star. The two are complementary, $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$, and multiplication by the central $i$ carries one onto the other. *The Two Sectors: The Hermitian Split and the Four Bridges* states the split and the four maps that join the halves.

## The Dictionary

| usual | biquaternion | what moves in the translation |
| --- | --- | --- |
| event $q_{\imath}=(i r'_t,r_x,r_y,r_z)$ | $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi\in\mathbb{B}_{\Phi}$ | the quadruple is one element; the time entry is imaginary |
| metric $g_{\imath\jmath}=\mathrm{diag}(-1,1,1,1)$ | unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, with the explicit $i$ | the minus sign is $i^2$ and not an entry of the form |
| interval $ds^2=\sum_{\imath\jmath}g_{\imath\jmath}dq_{\imath}dq_{\jmath}$ | $\langle\tilde R_\Phi\rangle_\natural=\tilde R_\Phi\tilde R_\Phi^{\natural}$ | the quadratic form is one product |
| matrix $\Lambda_{\imath\jmath}$, with $\Lambda^{\mathsf T}g\Lambda=g$ | rotor $\tilde U$, with $\tilde U\tilde U^{\natural}=e_t$ | the matrix is a display of the rotor; one scalar condition replaces the quadratic one |
| $q_{2\imath}=\sum_{\jmath}\Lambda_{\imath\jmath}q_{\jmath}$ | $\tilde R_{\Phi,2}=\tilde U\tilde R_\Phi\tilde U^{*}$ | the sum over an index is a multiplication |
| group $\mathrm{SO}_{+}(1,3)$ | group $\mathrm{SL}(2,\mathbb{C})$ of unit-norm elements, two-to-one | one group, two names; the kernel is $\pm e_t$ |
| rotation subgroup $\mathrm{SO}(3)$ | unit real quaternions, $\mathrm{SU}(2)\subset\mathrm{SL}(2,\mathbb{C})$ | a rotation is the rotor with a real vector part |
| boost, factor $\gamma$, speed $v_b$ | imaginary vector part, $\cosh\theta_{\mathrm{rap}}=\gamma$, $\tanh\theta_{\mathrm{rap}}=v_b$ | the factor $i$ is the whole difference between a boost and a rotation |
| four-velocity $u_{\imath}$ | $\tilde V_\Phi=\gamma(i e_t+\vec v_b)$, $\langle\tilde V_\Phi\rangle_\natural=-1$ | the normalisation is the norm |
| four-momentum coefficients $p_{\imath}$ | $\tilde P_\Phi=iEe_t+\vec p_\Phi$, $\langle\tilde P_\Phi\rangle_\natural=-m^2$ | the mass shell is a level set of the norm |
| four-potential coefficients $A_{\imath}$ | $\tilde A_\Phi=i\xi e_t+\vec A_\Phi$ | the same element kind as the position |
| field tensor $F_{\imath\jmath}$ | $\tilde F=i\vec E-c\vec B$, $c$ the speed in the medium, $c_0=1$ in vacuum | the field is a pure vector and not a four-vector |
| generators of $\mathfrak{so}(1,3)$ | $J_{\imath}=\tfrac12\vec e_{\imath}$ and $K_{\imath}=\tfrac12 i\vec e_{\imath}$ | three generators in each sector |

**First warning: the matrix is a display.** The rotor is one element and the matrix is one arrangement of its action on the four coefficients. The map is two-to-one, so each $\Lambda_{\imath\jmath}$ has two rotors, $\pm\tilde U$. The rotor is the object and the matrix is one display of it. The sign of the rotor is not arbitrary, since the map is two-to-one and the two signs are the two sheets of the cover; where spinors are read, that sign is the difference between a field and its negative, and it is taken up in §*The Group and Its Generators*. Write the statement about the rotor, and let the display follow.

**Second warning: the coefficient $i$ is not a unit.** The time direction is $i e_t$ and a spin direction is $i\vec e_{\imath}$. Both carry an $i$ and they are different objects: $e_t$ is central and $\vec e_{\imath}$ is not. The algebraic difference between a boost and a rotation is exactly the square of the vector part, $(i\vec u_{\mathrm b})^2=+e_t$ against $\vec u_{\mathrm r}^2=-e_t$. A formula that moves an $i$ from one slot to the other has exchanged a boost for a rotation, and no relabelling repairs it.

**Third warning: the congruence is not a similarity.** The action is $\tilde R_\Phi\mapsto\tilde U\tilde R_\Phi\tilde U^{*}$, and the inverse of $\tilde U$ is $\tilde U^{\natural}$, not $\tilde U^{*}$, unless $\tilde U\tilde U^{*}=e_t$. A boost is Hermitian, $\tilde U_{\mathrm b}^{*}=\tilde U_{\mathrm b}$, so for a boost the two differ and $\tilde U^{*}\tilde U=\tilde U^2\ne e_t$. A step that cancels $\tilde U$ against $\tilde U^{*}$ is valid for the compact group of the quantum half and invalid here.

**The test that a translated formula has closed.** Replace $q_{\imath}$ by $\tilde R_\Phi$, $\Lambda_{\imath\jmath}$ by a rotor $\tilde U$ with $\tilde U\tilde U^{\natural}=e_t$, $g_{\imath\jmath}$ by the unit metric together with the explicit $i$ in the time entry, a sum over an index by a multiplication, and $\gamma$ by $\cosh\theta_{\mathrm{rap}}$. The result has closed when it is an element of $\mathbb{B}_{\Phi}$, when every invariant is a norm or a difference of norms, and when no free index and no $4\times4$ array survives. Three symptoms diagnose a mistranslation: a leftover $g_{\imath\jmath}$ is a metric that was not read off the product; a $\gamma$ multiplying an element is a hyperbolic function of the rapidity hidden inside a number; and a surviving array is a display mistaken for the object.

## The Transformation Is One Rotor

### The Boost

A boost along the unit direction $\vec u_{\mathrm b}$ with rapidity $\theta_{\mathrm{rap}}$ is the element

$$
\tilde U_{\mathrm b}=\exp\!\left(\frac{\theta_{\mathrm{rap}}}{2}\,i\vec u_{\mathrm b}\right)=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
$$

with $\vec u_{\mathrm b}$ a unit pure real quaternion, $\vec u_{\mathrm b}^2=-e_t$, and the rapidity related to the speed of the frame by

$$
\cosh\theta_{\mathrm{rap}}=\gamma,\qquad \sinh\theta_{\mathrm{rap}}=\gamma v_b,\qquad \tanh\theta_{\mathrm{rap}}=v_b .
$$

Three properties are checked in one line each. The scalar part is real and the vector part is purely imaginary, so the element is Hermitian and lies in $\mathbb{B}_{\Psi}$. Its norm is one, because $\cosh^2-\sinh^2=1$ and $\vec u_{\mathrm b}^2=-e_t$ supply the sign. And it is a rotor: it acts by conjugation, as every unit-norm element does.

### The Rotation, and the One Factor That Separates Them

A spatial rotation about the unit direction $\vec u_{\mathrm r}$ by the angle $\theta_{\mathrm{rot}}$ is

$$
\tilde u_{\mathrm r}=\exp\!\left(\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r}\right)=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r},
$$

a real quaternion of unit norm. The two elements have the same shape and one difference: the $i$ in the vector part of the boost. The consequences are the difference between a closed direction and an open one. The rotation is periodic, $\tilde u_{\mathrm r}(\theta_{\mathrm{rot}}+2\pi)=-\tilde u_{\mathrm r}(\theta_{\mathrm{rot}})$, and the frame returns after a full turn while the element returns after two. The boost is monotone and unbounded, and it never repeats.

The reason is the sign of the square. For the rotation the vector part is $\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ and its square is negative, so the trigonometric functions follow. For the boost the vector part is $i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ and its square is positive, so the hyperbolic functions follow. One factor of $i$ is the entire distinction, and it is also the reason the Lorentz group is non-compact while the rotation group is compact.

### The Action, Checked Against the Components

The transformation of a four-vector is the conjugation

$$
\tilde R_{\Phi,2}=\tilde U_{\mathrm b}\,\tilde R_\Phi\,\tilde U_{\mathrm b}^{*},
$$

and for a boost $\tilde U_{\mathrm b}^{*}=\tilde U_{\mathrm b}$, so this is $\tilde U_{\mathrm b}\tilde R_\Phi\tilde U_{\mathrm b}$.

The check is arithmetic. Take $\theta_{\mathrm{rap}}=0.8$, so $\cosh\theta_{\mathrm{rap}}=1.337435$ and $\sinh\theta_{\mathrm{rap}}=0.888106$, and take the boost along $\vec e_x$. The four basis directions are carried to

| direction | image |
| --- | --- |
| $i e_t$ | $i\cosh\theta_{\mathrm{rap}}\,e_t-\sinh\theta_{\mathrm{rap}}\,\vec e_x$ |
| $\vec e_x$ | $-i\sinh\theta_{\mathrm{rap}}\,e_t+\cosh\theta_{\mathrm{rap}}\,\vec e_x$ |
| $\vec e_y$ | $\vec e_y$ |
| $\vec e_z$ | $\vec e_z$ |

so the components transform as

$$
r'_{t,2}=\cosh\theta_{\mathrm{rap}}\,r'_t-\sinh\theta_{\mathrm{rap}}\,r_x,\qquad
r_{x,2}=-\sinh\theta_{\mathrm{rap}}\,r'_t+\cosh\theta_{\mathrm{rap}}\,r_x,\qquad
r_{y,2}=r_y,\qquad r_{z,2}=r_z .
$$

This is the standard transformation with $\cosh\theta_{\mathrm{rap}}=\gamma$ and $\sinh\theta_{\mathrm{rap}}=\gamma v_b$. The signs are those of the passive reading: the frame is boosted along $+\vec u_{\mathrm b}$, and the coordinate of the original rest frame moves along $-\vec u_{\mathrm b}$. The active reading is the same rotor with the inverse conjugation, and the two readings are one element distinguished by which side is inverted.

The same computation applied to the four-potential $\tilde A_\Phi=i\xi e_t+\vec A_\Phi$ gives

$$
\xi_2=\gamma\left(\xi-\vec v_b\cdot\vec A_\Phi\right),\qquad
\vec A_{\Phi,2}=\vec A_\Phi+\frac{\gamma-1}{v_b^2}\left(\vec v_b\cdot\vec A_\Phi\right)\vec v_b-\gamma\xi\,\vec v_b ,
$$

which is the standard transformation of the potential, longitudinal projection and scalar contribution included. At $\xi=0.7$, $\vec A_\Phi=(0.3,-0.2,0.5)$ and $v_b=0.6$ along $\vec e_x$, the algebra returns $\xi_2=0.65$ and $\vec A_{\Phi,2}=(-0.15,-0.2,0.5)$.

### The General Transformation

A general rotor is a boost followed by a rotation,

$$
\tilde U_{\mathrm{lor}}=\tilde U_{\mathrm b}\,\tilde u_{\mathrm r},
$$

and it is not Hermitian, so the action keeps the star and the two-sided form $\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$. Two consequences follow from the non-Hermiticity. The product of two boosts is not a boost in general: it is a boost together with a rotation, the Thomas–Wigner rotation, and the set of pure boosts is therefore a submanifold of the group and not a subgroup. And the composition of two transformations is the product of the rotors in the same order, because

$$
\tilde U_2\left(\tilde U_1\tilde R_\Phi\tilde U_1^{*}\right)\tilde U_2^{*}=\left(\tilde U_2\tilde U_1\right)\tilde R_\Phi\left(\tilde U_2\tilde U_1\right)^{*} .
$$

*Composition of Two Boosts: The Commutator Table and Non-Additivity* computes the rotation angle of the product, and *The Cartan Decomposition: Every Lorentz Transformation as a Boost and a Rotation* proves that every element factors this way.

## Three Effects the Algebra Gives at Once

Three standard effects are read off the rotor of the previous section without further input. They are checks that the rotor is the Lorentz transformation, not new results.

**The Doppler factor is a rescaling of a null vector.** A ray along the boost direction is the N-null element $\tilde R_\Phi=i r'_t e_t-r'_t\vec e_x$ with $r'_t>0$, of norm zero. Its image is

$$
\tilde R_{\Phi,2}=e^{-\theta_{\mathrm{rap}}}\,\tilde R_\Phi ,
$$

a multiplication by the scalar $e^{-\theta_{\mathrm{rap}}}$. At $\theta_{\mathrm{rap}}=0.8$ the factor is $0.449329$, and the reversed ray, $i r'_t e_t+r'_t\vec e_x$, is scaled by $e^{+\theta_{\mathrm{rap}}}=2.225541$. The two factors are the redshift and the blueshift factors of the relativistic Doppler effect, and the algebra produces them as the eigenvalues of the conjugation on the two null directions of the boost axis.

**The aberration angle is a tilt of a transverse ray.** A ray transverse to the boost, $\tilde R_\Phi=i r'_t e_t+r'_t\vec e_y$, has the image $1.337435\,i r'_t e_t-0.888106\,r'_t\vec e_x+r'_t\vec e_y$, again null. The direction tilts by the angle $\alpha$ from the perpendicular with

$$
\sin\alpha=\frac{\sinh\theta_{\mathrm{rap}}}{\cosh\theta_{\mathrm{rap}}}=\tanh\theta_{\mathrm{rap}}=v_b ,
$$

which at $\theta_{\mathrm{rap}}=0.8$ is $0.664036$. This is the exact aberration relation for a transverse ray, and its first-order form is the classical tilt $\alpha\approx v_b$ of the stellar aberrations.

**The composition of velocities is the sum of rapidities.** Two collinear boosts of rapidities $\theta_1$ and $\theta_2$ compose to the boost of rapidity $\theta_1+\theta_2$, because the rotors multiply and the exponents add in the same direction. With $\tanh\theta_{\mathrm{rap}}=v_b$ this is the velocity-addition law

$$
v_{12}=\frac{v_1+v_2}{1+v_1v_2},
$$

and at $v_1=v_2=0.5$ it returns $0.8$. The law is a statement about the parameter of a one-parameter group; the velocity is a reading of that parameter, and it is the reading that fails to be additive.

## Why the Interval Survives

**The norm is multiplicative.** For any two elements,

$$
\langle\tilde Q_1\tilde Q_2\rangle_\natural=\tilde Q_1\tilde Q_2\left(\tilde Q_1\tilde Q_2\right)^{\natural}
=\tilde Q_1\tilde Q_2\tilde Q_2^{\natural}\tilde Q_1^{\natural}
=\tilde Q_1\langle\tilde Q_2\rangle_\natural\tilde Q_1^{\natural}
=\langle\tilde Q_1\rangle_\natural\langle\tilde Q_2\rangle_\natural,
$$

the last step because a norm is a complex scalar and therefore central. The norm also satisfies $\langle\tilde Q^{*}\rangle_\natural=\overline{\langle\tilde Q\rangle_\natural}$. Applying the two,

$$
\langle\tilde U\tilde R_\Phi\tilde U^{*}\rangle_\natural
=\langle\tilde U\rangle_\natural\langle\tilde R_\Phi\rangle_\natural\overline{\langle\tilde U\rangle_\natural}
=\left\lvert\langle\tilde U\rangle_\natural\right\rvert^{2}\langle\tilde R_\Phi\rangle_\natural .
$$

The transformation therefore multiplies the interval by $\lvert\langle\tilde U\rangle_\natural\rvert^{2}$, the squared modulus of the scalar $\tilde U\tilde U^{\natural}$, and on the unit-norm group the factor is one. This is the invariance of the interval, and it is one line of algebra.

**The conjugation is an isometry and not an automorphism.** The two properties are different and only the first is claimed. For the product of two images,

$$
\left(\tilde U\tilde Q_1\tilde U^{*}\right)\left(\tilde U\tilde Q_2\tilde U^{*}\right)=\tilde U\tilde Q_1\left(\tilde U^{*}\tilde U\right)\tilde Q_2\tilde U^{*},
$$

which equals $\tilde U\tilde Q_1\tilde Q_2\tilde U^{*}$ for all $\tilde Q_1,\tilde Q_2$ exactly when $\tilde U^{*}\tilde U$ is central. For a boost, $\tilde U^{*}\tilde U=\tilde U^2=\gamma+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}$, which is not central. So a boost is an isometry of the interval and not an automorphism of the product, and the difference has a reading: the insertion $\tilde U^{*}\tilde U$ is a Hermitian element of $\mathbb{B}_{\Psi}$, the complement of the sector the rotor acts on, and its vector part does not commute with the factors it stands between. For the compact group, $\tilde U^{*}\tilde U=e_t$ and the conjugation is an automorphism as well as an isometry, which is the reason the quantum half can use it for a symmetry of the product.

**The invariant is quadratic, and that is why the statement is about a norm.** A linear form cannot be preserved by a boost, because a boost has no invariant vector: it moves the time axis. The invariant object is the quadratic norm of an element, and on the difference of two elements it is the interval. The statement "the interval is preserved" is therefore not a coincidence of a well-chosen matrix; it is the multiplicativity of a quadratic form under a group of elements of norm one.

**Two normalisations, two groups, one congruence.** The same action, with two different normalisations of the acting element, gives the two groups of the framework:

| normalisation | condition | group | what it is |
| --- | --- | --- | --- |
| $*$-unitary | $\tilde Q\tilde Q^{*}=e_t$ | $\mathrm{U}(2)$ | the quantum dynamics on $\mathbb{B}_{\Psi}$, and the quantum channels |
| unit norm | $\tilde U\tilde U^{\natural}=e_t$ | $\mathrm{SL}(2,\mathbb{C})$ | the Lorentz group on $\mathbb{B}_{\Phi}$ |
| both | $\tilde Q\tilde Q^{*}=\tilde Q\tilde Q^{\natural}=e_t$ | $\mathrm{SU}(2)$ | the spatial rotations, the intersection |

The intersection is the set of unit real quaternions, and its conjugation rotates a spatial vector. A boost is a Lorentz element that is not $*$-unitary; a quantum channel is $*$-unitary and, unless it is a rotation, not of unit norm. The two normalisations are one star apart, and that star is the whole difference between a change of frame and a change of state. *The Two Actions of One Group: Adjoint and Congruence* states the two actions and the kernel of each.

## The Group and Its Generators

The set of unit-norm elements is a group under multiplication, and under the matrix isomorphism it is $\mathrm{SL}(2,\mathbb{C})$, the group of $2\times2$ complex matrices of determinant one, because the biquaternion norm is the determinant. The map to the proper orthochronous Lorentz group is two-to-one, with kernel $\{\pm e_t\}$. The two-to-one cover is not a technicality: it is why a spinor returns after a full turn only up to a sign, and why $\mathrm{SL}(2,\mathbb{C})$ is simply connected while the Lorentz group is not. *The Group of Unit-Norm Biquaternions* states the group and *The Two-Sheeted Cover and the Topology of Boosts* the topology.

The Lie algebra has six generators, and they sit in the two sectors:

$$
J_{\imath}=\tfrac12\vec e_{\imath}\in\mathbb{B}_{\Phi},\qquad K_{\imath}=\tfrac12 i\vec e_{\imath}\in\mathbb{B}_{\Psi},\qquad \imath=x,y,z .
$$

The three $J_{\imath}$ are anti-Hermitian and exponentiate to rotations; the three $K_{\imath}$ are Hermitian and exponentiate to boosts. The brackets, for cyclic $(\imath,\jmath,k)=(x,y,z)$, are

$$
[J_{\imath},J_{\jmath}]=J_{k},\qquad [J_{\imath},K_{\jmath}]=K_{k},\qquad [K_{\imath},K_{\jmath}]=-J_{k} .
$$

The third bracket is the Lorentzian sign pattern in algebraic form: the boosts do not close, and the bracket of two boosts is a rotation. With a plus in its place the algebra would be $\mathfrak{so}(4)$, the rotation algebra of four-dimensional Euclidean space. The minus is the same minus as $i^2$ in the interval, read on the generators.

The six elements span a six-real-dimensional subspace of the eight-real-dimensional algebra, closed under the commutator and not under the product. The exponential map sends it into the group and not into itself, which is why a finite transformation is an element of the group while an infinitesimal one is a generator. The table, the structure constants, the invariant form of inertia $(3,3)$ and the two Casimirs are in *The Six Generators and Their Commutators*, *The Two Casimirs of the Lorentz Algebra* and *The Cartan Subalgebra, the Roots and the Three Real Forms*.

## The Four-Vectors and Their Norms

Every four-vector is an element of $\mathbb{B}_{\Phi}$, and every invariant of a four-vector that the group preserves is its norm. The pattern is one row per object.

**Velocity.** For a frame or a particle moving with speed $v_b=\tanh\theta_{\mathrm{rap}}$ along $\vec u_{\mathrm b}$,

$$
\tilde V_\Phi=\gamma\left(i e_t+\vec v_b\right),\qquad \langle\tilde V_\Phi\rangle_\natural=\gamma^2\left(-1+v_b^2\right)=-1 ,
$$

so the four-velocity is the element of $\mathbb{B}_{\Phi}$ of norm $-1$ whose vector part is the velocity. The boost rotor is its square root, $\tilde U_{\mathrm b}=\sqrt{-i\tilde V_\Phi^{\natural}}$, with the branch fixed by the positive scalar part. The relation is a computation, and it explains why the velocity and the transformation are not independent data: one determines the other.

**Momentum.** With $\tilde P_\Phi=m\tilde V_\Phi=iEe_t+\vec p_\Phi$,

$$
\langle\tilde P_\Phi\rangle_\natural=-E^2+\lvert\vec p_\Phi\rvert^2=-m^2 ,
$$

so the mass shell is the level set of the norm. A null momentum has vanishing norm, and then $E=\lvert\vec p_\Phi\rvert$: the N-null cone of the norm is the massless cone. The wave-number biquaternion $\tilde\Upsilon_\Phi$ is $\tilde P_\Phi$ read in inverse lengths, with $\nu_m=m$, and its norm is $-\nu_m^2$.

**Potential.** $\tilde A_\Phi=i\xi e_t+\vec A_\Phi$ is the element the transformation of the previous section acts on, and the gauge move $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Lambda$ shifts it by a gradient, which is the part the field strength does not read. The potential is defined up to that shift, and this is the one place the word gauge is spent here.

**Field strength.** The electromagnetic field is the exception that shows the rule. It is not a four-vector but the pure vector

$$
\tilde F=i\vec E-c\vec B ,
$$

with vanishing scalar part and mixed coefficients: the electric half lies in $\mathbb{B}_{\Psi}$ and the magnetic half in $\mathbb{B}_{\Phi}$. The coefficient $c$ is the speed of light in the medium and it is there by right: $\vec E$ and $\vec B$ are not in the same unit, and $c\vec B=c\mu\vec H=Z\vec H$, with $Z=\sqrt{\mu/\epsilon}=c\mu$ the wave impedance, puts the magnetic half in the unit of $\vec E$. In vacuum $c=c_0=1$ and $\vec B=\vec H$, so the field prints as $\tilde F=i\vec E-\vec B$ and no $c$; a field in a medium keeps the $c$. It transforms in the antisymmetric-tensor representation and not by the four-vector congruence, and its two Lorentz invariants are the real and imaginary parts of its norm,

$$
\langle\tilde F\rangle_\natural=-\left[\vec E^2-c^2\vec B^2\right]-2ic\,\vec E\cdot\vec B .
$$

*The Field Strength Biquaternion and Its Invariants* derives the transformation law from the four-potential, and states the scope of the invariance in a medium and the two invariants.

**The pattern in one sentence.** A four-vector is an element of the anti-Hermitian sector, a change of frame is a rotor, and everything the group preserves is a norm. The position gives the interval, the velocity its normalisation, the momentum the mass shell, and the field its two invariants.

## What the Transformation Does Not Fix

The derivation above is exact and it settles the group. It does not settle everything, and the article states what it leaves open, because a derivation that never says what selects it invites the reader to mistake it for the evidence.

**The angle is imaginary because experiment says so.** The algebra carries real and imaginary rotation angles alike. It writes a rotor with a real angle as readily as one with an imaginary angle, and the choice between them is not a choice the algebra makes. That the boost angle is imaginary, that is, that the kinematics is Lorentzian rather than Galilean or Euclidean, is fixed by measurement. Three optical experiments bear on it, at two different orders in $v_b$. The aberration of starlight and the Fizeau drag are first order, and neither settles the kinematics alone: a ballistic picture of light reproduces the first, and the Fresnel drag was accommodated by a partial ether drag. The Michelson–Morley null result is second order, and it is the decisive one. The record and the numbers are in *The Lorentz Transformation as a Biquaternionic Rotation*, §*What Fixes the Transformation: The Experimental Route*; the evidence there is external and this article adds nothing to it.

**The rapidity is a parameterisation and not an element.** The relation $\tanh\theta_{\mathrm{rap}}=v_b$ is an interpretation of the one-parameter group, and the group would be the same with any other monotone parameter. The velocity is the reading that is not additive; the rapidity is the reading that is. Neither is more real than the other, and the algebra does not prefer one.

**What follows for the empirical status.** A reformulation of the Lorentz group reproduces every experiment on the group by construction, so those experiments can neither confirm nor refute it. What a reformulation can do is what this article has done: display the transformation as one multiplication, the invariants as norms, and the group as a set of elements of norm one. Whether that display predicts anything beyond the group is the question of *What Would Count as a Test: The Four Conditions and the Barrier of Empirical Equivalence*, and the answer there is that it does not, on the developed domains. A reformulation could be separated from the standard one, if at all, only by a deviation from the Lorentz group at some scale, a modified dispersion relation at the Planck scale for instance, and no such deviation is known or claimed here.

## The Material Half and the Quantum Half

The two halves of the series meet in this article, and the meeting is one algebra and one conjugation.

**One algebra, two sectors, one product.** The material sector $\mathbb{B}_{\Phi}$ carries the four-vectors of this article. The Hermitian sector $\mathbb{B}_{\Psi}$ carries the states and the observables of the quantum half, where the Born rule is the Hermitian form on that sector. Both sectors are four real dimensional, they are complementary, and the central $i$ carries one onto the other.

**One conjugation, two normalisations.** The action $\tilde X\mapsto\tilde Q\tilde X\tilde Q^{*}$ is the same map in both halves. The normalisation of $\tilde Q$ decides which group acts: $\tilde Q\tilde Q^{*}=e_t$ gives the compact $\mathrm{U}(2)$ of the quantum dynamics, and $\tilde Q\tilde Q^{\natural}=e_t$ gives the Lorentz group. The intersection is $\mathrm{SU}(2)$, the spatial rotations, and this is why a rotation is a symmetry of both halves at once.

**The shared imaginary unit.** The $i$ of the evolution factor $\exp(-i\theta_{\mathrm{evo}})$ in the quantum half, the $i$ of the time coordinate $i r'_t$ in the material half, and the $i$ that turns a rotation into a boost are one element, the central imaginary. This is the strongest structural statement the two halves share, and it costs nothing: it is one element of one algebra.

**What is not achieved.** The two halves share a common algebraic home, and that is an algebraic fact. The physical unification of quantum mechanics and relativity is not achieved by the two articles placed side by side, and it is not claimed here. What the algebra does give is that one rotor acts in both halves. The state space of the quantum half is the Bloch ball, the slice $\{\mathrm{Sc}=\tfrac12\}$ of the future light cone of the informational sector, and a boost acts on it: the rotor preserves the sector, the cone and the norm, but it is not $*$-unitary, so it carries the state off the normalisation slice and the read state is the renormalised element, with the read Bloch radius becoming $\tanh\theta_{\mathrm{rap}}$ on the maximally mixed state. A boost is therefore an isometry of the state space and not a quantum channel: the change of frame is common to both halves and the class of admissible quantum operations is not. The covariant state space, the spinor module and the many-particle structure belong to the Dirac articles, beginning with *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* and continuing in *The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics*.

## Summary

A point of spacetime is an element of the anti-Hermitian sector, $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$, and its biquaternion norm is the interval. The minus sign of the Minkowski interval is the square of the scalar imaginary, so the metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$ and the Lorentzian pattern sits in the coefficient.

A change of frame is a rotor: one element $\tilde U$ with $\tilde U\tilde U^{\natural}=e_t$, acting by $\tilde R_\Phi\mapsto\tilde U\tilde R_\Phi\tilde U^{*}$. The unit-norm elements are $\mathrm{SL}(2,\mathbb{C})$, the map to the proper orthochronous Lorentz group is two-to-one, and the spatial rotations are the unit real quaternions, $\mathrm{SU}(2)$.

The interval survives because the norm is multiplicative: the transformation multiplies it by $\lvert\langle\tilde U\rangle_\natural\rvert^{2}$, which is one on the group. The conjugation is an isometry of the norm and not an automorphism of the product, and the difference is the insertion of $\tilde U^{*}\tilde U$, which is central only on the compact subgroup.

A boost is the rotor $\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$; a rotation is the same display with a real vector part. The factor $i$ is the whole difference, and it is why the boosts do not close: the bracket of two boosts is a rotation, and the product of two boosts is a boost together with the Thomas–Wigner rotation.

The four-vectors are the elements of $\mathbb{B}_{\Phi}$ and their invariants are norms: the velocity has norm $-1$, the momentum norm $-m^2$ so that the mass shell is a level set, and the N-null cone of the norm is the light cone. The field strength is the exception, a pure vector with two invariants in the real and imaginary parts of its norm.

Three effects follow as arithmetic: a null ray along the boost is scaled by $e^{\mp\theta_{\mathrm{rap}}}$, which is the Doppler factor; a transverse ray tilts by $\sin\alpha=\tanh\theta_{\mathrm{rap}}$, which is aberration; and collinear rapidities add, which is the velocity-addition law.

The algebra does not choose the kinematics. That the boost angle is imaginary is fixed by the optical experiments, and the rapidity is a parameterisation and not an element. The reformulation reproduces the group by construction, and it therefore predicts nothing beyond the group on the developed domains. What it provides is the display: one product, one rotor, one norm, and the two sectors of the corpus in one algebra.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra, real dimension eight |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian sector; four-vectors, the material half |
| $\mathbb{B}_{\Psi}$ | Hermitian sector; states, observables, the informational half |
| $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$ | Event; $r'_t$ the temporal length, $\vec r_\Phi$ the spatial vector |
| $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$ | Biquaternion norm; the interval on $\mathbb{B}_{\Phi}$ |
| ${}^{\natural}$ | Quaternion conjugation: fixes $e_t$ and $i$, negates $\vec e_{\imath}$ |
| ${}^{*}$ | Hermitian conjugation, $\bar{\cdot}$ after ${}^{\natural}$; it negates $i$ and $\vec e_{\imath}$ |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The unit metric, read off the product |
| $\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | Boost rotor, Hermitian, $\tilde U_{\mathrm b}^{*}=\tilde U_{\mathrm b}$, and of unit norm |
| $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | Rotation rotor, a real unit quaternion; $\tilde u_{\mathrm r}^{*}=\tilde u_{\mathrm r}^{-1}=\tilde u_{\mathrm r}^{\natural}$ |
| $\tilde U_{\mathrm{lor}}=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | General Lorentz rotor |
| $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ | The action on four-vectors |
| $\theta_{\mathrm{rap}}$, $\theta_{\mathrm{rot}}$ | Rapidity and rotation angle; $\tanh\theta_{\mathrm{rap}}=v_b$ |
| $\gamma=\cosh\theta_{\mathrm{rap}}$ | Lorentz factor, a number and not an element |
| $\tilde V_\Phi$, $\tilde P_\Phi$, $\tilde A_\Phi$ | Four-velocity, four-momentum, four-potential |
| $\tilde F=i\vec E-c\vec B$ | Field-strength biquaternion, of vanishing scalar part; $c$ the speed in the medium, $c_0=1$ in vacuum |
| $J_{\imath}=\tfrac12\vec e_{\imath}$, $K_{\imath}=\tfrac12 i\vec e_{\imath}$ | Rotation and boost generators |
| $\mathrm{SL}(2,\mathbb{C})$, $\mathrm{U}(2)$, $\mathrm{SU}(2)$ | Unit-norm group, $*$-unitary group, and their intersection |

## Further Reading

- C. W. Misner, K. S. Thorne and J. A. Wheeler, *Gravitation* (Freeman, 1973), for the standard treatment of the Lorentz group and the invariance of the interval.
- W. Rindler, *Relativity: Special, General, and Cosmological* (Oxford, 2006), for the kinematics, the optical experiments and the rapidity parameterisation.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the transformation of the four-potential and of the field tensor.
- D. Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the rotor formulation of the Lorentz transformation in geometric algebra.
- W. E. Baylis, *Electrodynamics: A Modern Geometric Approach* (Birkhäuser, 1999), for the paravector formulation and the closed-form rotor.
- L. Silberstein, *The Theory of Relativity* (Macmillan, 1914), for the biquaternion formulation of special relativity in textbook form, and A. W. Conway, *Relativity* (Edinburgh, 1915), for the independent British route.
- S. L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford, 1995), for the quaternionic formulation and its comparison with the complex theory.
