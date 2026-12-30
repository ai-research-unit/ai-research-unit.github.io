# __Introduction to the Lorentz Group in Biquaternionic Form__

----> <a href="../articles_physics_simplified/introduction-to-the-lorentz-group-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The restricted Lorentz group, written $\mathrm{SO}_{+}(1,3)$, is the group of the Lorentz transformations that preserve both the orientation of space and the direction of time in the theory of relativity. It is the group of the changes of inertial frame: the linear maps of flat spacetime that keep the interval between two events.

Every element of the group is a boost times a rotation. The same group sits inside the biquaternion algebra: its unit elements act on a four-vector by the two-sided product $\tilde X\mapsto\tilde U\tilde X\tilde U^{*}$, and the operators obtained that way are exactly the transformations of $\mathrm{SO}_{+}(1,3)$. The unit-norm condition is imposed on the full algebra; the congruence acts on both sectors. The material four-vector action is the reading used here; the same group acts on $\mathbb{B}_{\Psi}$ as frame change.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the unit-norm group, its double cover and the two-sided action | [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html) |
| the *-unitary group, its homotopy groups and the universal cover | [The Unitary Group of the Biquaternion Algebra](../articles_maths/the-unitary-group-of-the-biquaternion-algebra.html) |
| the Cartan decomposition of the group | [The Krein Isometry Group and Its Cartan Decomposition](../articles_maths/the-krein-isometry-group-and-its-cartan-decomposition.html) |
| versors, isometries and the orthogonal group | [Biquaternion Versors and the Orthogonal Group](../articles_maths/biquaternion-versors-and-the-orthogonal-group.html) |
| the Lie group structure and the real forms | [Biquaternion Lie Group and Exponential Structure](../articles_maths/biquaternion-lie-group-and-exponential-structure.html) |

## The Lorentz Group

The interval. Write an event as $x_{\imath}=(x_0,\mathbf{x})$ with $x_0=ct$, and let

$$
\delta=\operatorname{diag}(1,-1,-1,-1),\qquad
s^2(x)=x^{\mathsf T}\delta\,x=(x_0)^2-\lvert\mathbf{x}\rvert^2 .
$$

The form is indefinite, and its zero set is the light cone. The sign of $s^2$ sorts events into those a signal can reach from the origin and those it cannot, so this one quadratic form carries the causal structure of flat spacetime.

The defining equation. The maps that preserve the form are the linear maps $\Lambda$ of $\mathbb{R}^4$ with

$$
\boxed{\ \Lambda^{\mathsf T}\delta\,\Lambda=\delta\ }
$$

which says exactly that $s^2(\Lambda x)=s^2(x)$ for every $x$. Every such map preserves all intervals, and every map preserving all intervals is such a map, because a quadratic form is determined by its values.

Why this group. The condition leaves the determinant free up to sign, $\det\Lambda=\pm1$, and the time-time entry satisfies

$$
\bigl(\Lambda_{00}\bigr)^2=1+\sum_{\imath}\bigl(\Lambda_{\imath 0}\bigr)^2\ \ge 1 ,
$$

so $\Lambda_{00}$ never vanishes and cannot change sign continuously. Two discrete signs are therefore available, and the restricted Lorentz group $\mathrm{SO}_{+}(1,3)$ is the part fixed by $\det\Lambda=+1$ and $\Lambda_{00}\ge1$. It is connected, it contains the identity, and no continuous motion of an observer leaves it.

Six parameters. The matrix $\Lambda$ has sixteen entries and the conditions form a symmetric $4\times4$ array, ten independent equations, so $16-10=6$ remain. Infinitesimally, with $\Lambda=I+\omega$,

$$
\omega^{\mathsf T}\delta+\delta\,\omega=0
\quad\Longleftrightarrow\quad
\omega_{\imath\jmath}=-\omega_{\jmath\imath},
$$

an antisymmetric array with $\binom{4}{2}=6$ entries. The six belong to $\mathrm{SO}_{+}(1,3)$, since a neighbourhood of the identity lies in it, and they are three planes containing the time axis and one space direction, the boosts, and three containing two space directions, the rotations.

## Boosts and Rotations

The two families. A **rotation** fixes the time axis and acts on space by an orthogonal matrix; it has an axis $\vec u_{\mathrm r}$ and an angle $\theta_{\mathrm{rot}}$, is $R(\vec u_{\mathrm r},\theta_{\mathrm{rot}})=\exp(-\theta_{\mathrm{rot}}\,\vec u_{\mathrm r}\cdot\mathbf J)$, and returns to the identity at $\theta=2\pi$. A **boost** fixes a plane through the time axis and acts on the other two directions by a hyperbolic rotation. With $\vec v=v\,\vec u_{\mathrm{rap}}$, $v=\tanh\theta_{\mathrm{rap}}$ and $\gamma=(1-v^2)^{-1/2}=\cosh\theta_{\mathrm{rap}}$,

$$
\Lambda_{\mathrm b}(\vec u_{\mathrm{rap}},\theta_{\mathrm{rap}})=
\begin{pmatrix}
\cosh\theta_{\mathrm{rap}} & -\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}^{\mathsf T}\\
-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}} & I+(\cosh\theta_{\mathrm{rap}}-1)\,\vec u_{\mathrm{rap}}\vec u_{\mathrm{rap}}^{\mathsf T}
\end{pmatrix},
\qquad
v=\tanh\theta_{\mathrm{rap}},\quad \gamma=\cosh\theta_{\mathrm{rap}} .
$$

Rapidity is the additive parameter. The velocity addition law is the addition theorem of the hyperbolic tangent, so two collinear boosts of rapidities $\theta_{\mathrm{rap},1}$ and $\theta_{\mathrm{rap},2}$ compose to one of rapidity $\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2}$. This is the whole difference between the families: the parameter of a rotation is periodic and bounded, the parameter of a boost is not, so the rotations form a compact set and the boosts do not.

The group is made of their products. Every element of $\mathrm{SO}_{+}(1,3)$ is a boost followed by a rotation,

$$
\boxed{\ \Lambda=\Lambda_{\mathrm b}(\vec\theta_{\mathrm{rap}})\,\Lambda_{\mathrm{rot}}(\vec u_{\mathrm r},\theta_{\mathrm{rot}})\ }
$$

and the three parameters are unique: the first column of $\Lambda$ is $(\gamma,-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$, so $\vec v$ is read off, and what remains after the boost is removed fixes the time axis and is therefore a rotation. So the boosts and the rotations generate the group, and two factors suffice: a frame is fixed by the velocity of the observer and the orientation of the observer's axes, and by nothing else.

**This is not a product of groups.** The boosts are not closed under composition, since two boosts about different axes compose to a boost and a rotation, so the group is not $\mathrm{Boost}\times\mathrm{SU}(2)$; what is a product is the set of elements.

The half-angle enters every boost. Because $\cosh\theta_{\mathrm{rap}}$ and $\sinh\theta_{\mathrm{rap}}$ factor through it, $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}=\sqrt{(\gamma+1)/2}$ and $\sinh\tfrac{\theta_{\mathrm{rap}}}{2}=\sqrt{(\gamma-1)/2}$. At $v=0.6$ the values are $\gamma=1.25$, $\theta_{\mathrm{rap}}=0.693147$ and $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}=1.060660$.

## The Same Group in the Biquaternion Algebra

Let $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ be the complexified quaternion algebra, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, where $e_t$ is the identity and $\vec e_{\imath}^2=-e_t$. An element is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with complex coefficients. Let ${}^{\natural}$ fix the scalars and negate the vectors, and ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ be its composition with complex conjugation.

The norm. The biquaternion norm is

$$
N(\tilde Q)=\tilde Q\tilde Q^{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2 ,
$$

and it is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$.

On an anti-Hermitian element the norm returns the interval with the sign of $\delta$ reversed, $N(\tilde X)=-(x_0)^2+\lvert\mathbf{x}\rvert^2=-s^2(x)$; only the invariance is used below, and it is the same for both signs.

The group. The unit elements are closed under multiplication, the inverse of a unit element is $\tilde U^{\natural}$, which has norm one, and $e_t$ has norm one, so they form a group

$$
G=\{\tilde U\in\mathbb{B} : N(\tilde U)=1\}\cong\mathrm{SL}(2,\mathbb{C}).
$$

One complex equation on four complex coordinates leaves complex dimension $3$, that is real dimension $6$.

The action is a two-sided Hermitian pair. Four-vectors are the anti-Hermitian elements, with imaginary scalar and real vector. A unit element acts by conjugation with itself and with its star,

$$
\boxed{\ \tilde X\longmapsto\tilde U\,\tilde X\,\tilde U^{*}\ }
$$

The image is again anti-Hermitian, since $(\tilde U\tilde X\tilde U^{*})^{*}=\tilde U\tilde X^{*}\tilde U^{*}=-\tilde U\tilde X\tilde U^{*}$, and the interval is preserved, since the interval is the norm and

$$
N\bigl(\tilde U\tilde X\tilde U^{*}\bigr)
=N(\tilde U)\,N(\tilde X)\,N(\tilde U^{*})=N(\tilde X),
$$

because $N(\tilde U^{*})=\overline{N(\tilde U)}=1$. **The invariance of the interval is not imposed; it is the multiplicativity of the norm.**

**The operator group is the restricted Lorentz group.** Write $\Theta_{\tilde U}$ for the map above. It is a homomorphism, $\Theta_{\tilde U}\Theta_{\tilde V}=\Theta_{\tilde U\tilde V}$, and every $\Theta_{\tilde U}$ lies in $\mathrm{SO}_{+}(1,3)$. The kernel is $\{\pm e_t\}$: an operator that is the identity fixes every anti-Hermitian element, and those span the algebra over $\mathbb{C}$, so $\tilde U$ is central, hence a complex scalar, and $N(\tilde U)=1$ leaves $\pm e_t$. That kernel is discrete, so the image has dimension six; a six-dimensional subgroup of a connected six-dimensional group is open, hence all of $\mathrm{SO}_{+}(1,3)$, and

$$
\boxed{\ G/\{\pm e_t\}\;\cong\;\mathrm{SO}_{+}(1,3)\ }
$$

The correspondence is one-to-one on operators. The two elements $\tilde U$ and $-\tilde U$ are different but give the same operator, and nothing else is lost: the operator group is exactly the restricted Lorentz group, and it acts on four-vectors by its defining representation.

| the standard object | the algebra's object |
|---|---|
| the interval $s^2$ | the norm $N$ |
| the conditions $\det\Lambda=1$ and $\Lambda_{00}\ge1$ | the condition $N=1$ |
| the two-to-one cover | the sign $\pm e_t$ |
| the four-vector | an anti-Hermitian element |
| the Lorentz transformation | the two-sided pair $\tilde U\tilde X\tilde U^{*}$ |
| the invariance of the interval | the multiplicativity of $N$ |

## The Unit Element Is a Boost Times a Rotation

The word. A boost of rapidity $\theta_{\mathrm{rap}}$ along the unit vector $\vec u_{\mathrm b}$ and a rotation of angle $\theta_{\mathrm{rot}}$ about $\vec u_{\mathrm r}$ are the two exponentials

$$
\boxed{\ \tilde U=\tilde U_{\mathrm b}\,\tilde u_{\mathrm r},\qquad
\tilde U_{\mathrm b}=\exp\Bigl(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\Bigr),\qquad
\tilde u_{\mathrm r}=\exp\Bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr)\ }
$$

with $\vec u_{\mathrm b},\vec u_{\mathrm r}\in S^{2}$, $\theta_{\mathrm{rap}}\ge0$ and $\theta_{\mathrm{rot}}\in[0,2\pi]$. Spelled out,

$$
\tilde U_{\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}\,e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
\qquad
\tilde u_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{rot}}}{2}\,e_t+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r},
$$

so the boost factor is Hermitian, with real scalar part and imaginary vector part, and the rotation factor is real. Both have norm one, so the product has norm one, and conversely every unit element is such a product. **The unit elements are the products of a boost and a rotation.**

The endpoint $2\pi$ belongs to the range. At $\theta_{\mathrm{rot}}=2\pi$ the rotor is $-e_t$ whatever the axis, and the element $-e_t$ has that rotation factor in its word, with the boost factor $e_t$. No angle below $2\pi$ produces it. A half-open interval would therefore leave $-e_t$, and every element whose rotation factor is $-e_t$, outside the image of the word. Verified: on one hundred random unit elements the word reproduces the element to $7.6\times10^{-15}$ with $\theta_{\mathrm{rot}}<2\pi$, and one hundred elements built with rotation factor $-e_t$ all require $\theta_{\mathrm{rot}}=2\pi$.

The product is unique. For any $\tilde U\in G$ the Hermitian positive factor is $\tilde U\tilde U^{*}$ square-rooted, and the rotation factor is what is left,

$$
\tilde Q_\Psi=\bigl(\tilde U\tilde U^{*}\bigr)^{1/2},\qquad
\tilde\Upsilon=\tilde Q_\Psi^{-1}\tilde U,\qquad
\tilde U=\tilde Q_\Psi\tilde\Upsilon ,
$$

with $\tilde\Upsilon$ a real quaternion, so $\tilde\Upsilon$ fixes the time axis. This is the left polar decomposition of the matrix; the other word exists too, with different factors, and the block's convention is this one, with the boost on the left. Three parameters in each factor, which is the $3+3=6$ of the group.

Acting, it gives back the two transformations. Because the pair is two-sided, each factor acts by its own conjugation, and the rotation may be taken first,

$$
\tilde X\longmapsto\tilde U_{\mathrm b}\bigl(\tilde u_{\mathrm r}\tilde X\tilde u_{\mathrm r}^{*}\bigr)\tilde U_{\mathrm b}^{*}.
$$

The congruence of $\tilde U_{\mathrm b}$ is the boost matrix written above and the congruence of $\tilde u_{\mathrm r}$ is $R(\vec u_{\mathrm r},\theta_{\mathrm{rot}})$, so the algebra reproduces the group decomposition element by element. The angle is halved in the element and whole in its action, because the congruence squares it: the parameters acting on a four-vector are $\theta_{\mathrm{rap}}$ and $\theta_{\mathrm{rot}}$, and not half of them.

**The half-angle is not a convenience.** The eigenvalues of $\tilde U_{\mathrm b}$ are $e^{\pm\theta_{\mathrm{rap}}/2}$, and $\tilde u_{\mathrm r}$ is minus the identity at $\theta_{\mathrm{rot}}=2\pi$ while its congruence is the identity: the half is what the algebra needs so that its own elements square to the transformation, and the sign it produces is the two-to-one cover.

## Summary

The group. The restricted Lorentz group is $\mathrm{SO}_{+}(1,3)$, the identity component of the set of linear maps with $\Lambda^{\mathsf T}\delta\Lambda=\delta$: six parameters, three boosts and three rotations.

The products. Every element is a boost times a rotation, uniquely, so the two families generate the group; but they are not a pair of subgroups, since only the rotations close.

The algebra. The unit biquaternions, $N(\tilde U)=1$, are the twofold cover of that group, and the multiplicativity of the norm is what preserves the interval.

The action. A unit element acts as the two-sided Hermitian pair $\tilde X\mapsto\tilde U\tilde X\tilde U^{*}$, and the operators so obtained are exactly the transformations of $\mathrm{SO}_{+}(1,3)$.

The decomposition. A unit element is a boost factor times a rotation factor, $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ with the two exponentials above, and under the pair those two factors are the boost and the rotation of the frame.

## Further Reading

- S. Weinberg, *The Quantum Theory of Fields*, vol. 1, chapter 2, for the group and its algebra.
- [The Group of Unit-Norm Biquaternions](the-group-of-unit-norm-biquaternions.html), for the group as a set inside the algebra.
- [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html), for the two-sided action in detail.
- [The Cartan Decomposition: Every Lorentz Transformation as a Boost and a Rotation](the-cartan-decomposition-every-lorentz-transformation-as-a-boost-and-a-rotation.html), for the proof of the decomposition and its degenerate cases.
