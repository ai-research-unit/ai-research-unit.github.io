# __Causality and the Light Cone as an Information Barrier in Biquaternionic Form__

----> <a href="../articles_physics_simplified/causality-and-the-light-cone-as-an-information-barrier-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The special theory of relativity does more than relate the measurements of moving observers. It fixes which events can influence which other events, and it does so with a structure that is rigid, local, and independent of the particular interaction. Relative to a given event, spacetime divides into three regions: the events that can be reached from it, the events from which it can be reached, and the events that are causally disconnected from it. The boundary between them is the light cone. The interpretation of this structure adopted here is information-theoretic. The light cone is the barrier that separates the events a given event can signal, or be signalled by, from those it can neither signal nor be signalled by, and the causal order it defines is the order of possible influence.

The biquaternion framework expresses this structure in the algebra. In the material sector $\mathbb{B}_{\Phi}$ the interval between two events is the biquaternion norm $\langle\cdot\rangle_{\natural}$ of their displacement biquaternion, and the light cone is the set on which $\langle\cdot\rangle_{\natural}$ vanishes. The companion article *The Light Cone as the Biquaternion Zero-Divisor Cone* establishes that this vanishing set is the material-sector part of the algebra's zero-divisor cone, and that the null directions are the directions in which the biquaternion wave operator propagates without dispersion. That result is taken as given below: the cone is not re-derived. What is developed here is what the cone does, and why it acts as a barrier to information.

The interval $\langle\tilde{Q}_{qp}\rangle_{\natural}$ classifies each pair of events as spacelike, null or timelike, and the N-null set is the light cone. On that structure the article establishes the following, all of it classical:

- the interval is invariant under the rotor conjugation, so no element of the Lorentz group can move a displacement from one causal class to another, and the invariant strata are the orbits of the restricted group;
- the complement of the cone has exactly three connected components, so a continuous worldline crosses from the future to the past or to the spacelike region only through the cone;
- the causal relation is a partial order, with transitivity proved by the triangle inequality in the algebra;
- the contraction of two future timelike four-velocities bounds the relative Lorentz factor below by unity, so no two observers can have a relative speed at or above $1$;
- the boosts form a one-parameter family with additive rapidity $\theta_{\mathrm{rap}}$ and velocity $\beta=\tanh\theta_{\mathrm{rap}}$, so the barrier at $\beta=1$ lies at infinite rapidity and is not attained by any finite composition;
- a causal bijection of Minkowski space is a Lorentz transformation composed with a translation and a positive dilation, so the cone and its time orientation characterize the relativity group rather than merely being preserved by it.

The cone is also the characteristic cone of the algebra's wave operator. The standard finite-speed-of-propagation theorem for hyperbolic operators then makes the barrier analytic as well as geometric: a signal generated in a compact region cannot reach a point outside the region's causal future, however the signal is shaped. These results are collected as eight numbered items in the Summary below.

The word "information" is used in its physical, signal-theoretic sense: a signal is a physical process passing from one event to another that can carry a message, and the question is which pairs of events can be joined by such a process. This is classical relativistic physics with a causal postulate. It is distinct from the operator-theoretic content of the Hermitian sector $\mathbb{B}_{\Psi}$ treated in the companion article *States, Observables and the Born Weight*; the two interpretations share the algebra and nothing else.

## Events, Displacements and the Causal Order

### The Material Coordinate and the Interval

An event is an element of the material sector,

$$
\tilde R_\Phi = i r'_{t}\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,
$$

with $r'_t, r_x, r_y, r_z \in \mathbb{R}$ and the speed of light one. The scalar part is purely imaginary and the vector part is real, so $\tilde R_\Phi \in \mathbb{B}_{\Phi}$. The displacement from an event $p$ to an event $q$ is

$$
\tilde{Q}_{qp} = \tilde{Q}_q - \tilde{Q}_p = i\,\delta r'_t\,e_t + \delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
\qquad
\delta r'_t = r'_{t,q} - r'_{t,p}, \quad \delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z - (x_p\,\vec e_x+y_p\,\vec e_y+z_p\,\vec e_z),
$$

and its biquaternion norm is the invariant interval

$$
\boxed{\;\langle\tilde{Q}_{qp}\rangle_{\natural} = \tilde{Q}_{qp}\tilde{Q}^{\natural}_{qp} = (i\,\delta r'_t)^2 + |\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)|^2 = -(\delta r'_t)^2 + |\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)|^2\;}
$$

The minus sign in the time–time term is the algebraic consequence of $i^2 = -1$; it is not an independent postulate of the metric. The time orientation of the displacement is carried by the scalar projection,

$$
\mathrm{Sc}(\tilde{Q}_{qp}) = i\,\delta r'_t ,
$$

so $\delta r'_t$ is recovered as $\mathrm{Im}\,\mathrm{Sc}(\tilde{Q}_{qp})$, and the sign of $\delta r'_t$ is the sign of $\mathrm{Im}\,\mathrm{Sc}(\tilde{Q}_{qp})$.

### The Three Classes of Separation

The interval has one of three signs, and these signs define the three causal classes of Minkowski space:

- **spacelike** ($\langle\tilde{Q}_{qp}\rangle_{\natural} > 0$): the events are too far apart for any signal to join them;
- **null** ($\langle\tilde{Q}_{qp}\rangle_{\natural} = 0$): the events can be joined by a light signal;
- **timelike** ($\langle\tilde{Q}_{qp}\rangle_{\natural} < 0$): the events can be joined by a signal travelling more slowly than light.

The null displacements are the light cone. The companion article *Four-Vectors and the Interval* records the same classification, and the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone* gives the algebraic characterization of the N-null set, which the next section recalls.

### The Causal Order

An event $p$ can influence an event $q$ only if a signal can pass from the first to the second. Special relativity places one structural condition on such a signal: it travels on or inside the light cone, and it travels forward in time. This condition is encoded in the displacement:

$$
p \preceq q
\quad\Longleftrightarrow\quad
\langle\tilde{Q}_{qp}\rangle_{\natural} \le 0 \ \text{ and } \ \delta r'_t \ge 0 .
$$

The relation $\preceq$ is the **causal order**. It is reflexive, since $\tilde{Q}_{pp} = 0$ has $N = 0$ and $\delta r'_t = 0$; the two remaining order properties are established in the sections after the next. Physically, $p \preceq q$ says that a signal emitted at $p$ can reach $q$, and the information carried by that signal can affect what happens at $q$. The converse interpretation — that a signal *is* the only way for $p$ to affect $q$ — is the causal postulate of the theory, and it is what gives the order its information-theoretic meaning.

## The Light Cone as the Zero-Divisor Cone

The vanishing set of the biquaternion norm on the material sector is the double cone

$$
\mathcal{Z} = \{\, \tilde{Q}_1 \in \mathbb{B}_{\Phi} : \tilde{Q}_1 \ne 0,\ \langle\tilde{Q}_1\rangle_{\natural} = 0 \,\}
= \{\, i r'_{t}\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z : |r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z| = |r'_t| \,\},
$$

the light cone of Minkowski space. The companion article *The Light Cone as the Biquaternion Zero-Divisor Cone* proves the following, and it is quoted here rather than repeated.

**The cone is the zero-divisor set.** A nonzero biquaternion is N-Null, $\langle\tilde{Q}_1\rangle_{\natural} = 0$, if and only if it is a zero divisor of $\mathbb{B}$: there is a nonzero $\tilde Q_2$ with $\tilde{Q}_1\tilde Q_2 = 0$. The zero divisors split into a nilpotent family, whose scalar part vanishes, and a family of multiples of the algebra's idempotents, whose scalar part does not. On the real material slice the second family is the one that occurs: a nonzero N-null element with $r'_{t} \ne 0$ is a multiple of an idempotent by the purely imaginary scalar $2i r'_t$,

$$
\tilde R_\Phi = i r'_t\left(e_t - i\vec u_x\right) = 2i r'_t\,\tilde Q_{\mathrm{id}}(-\vec u_x),
\qquad
\tilde Q_{\mathrm{id}}(-\vec u_x) = \tfrac12\left(e_t - i\vec u_x\right),
\qquad
\vec u_x = \frac{r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z}{|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|},
$$

so the material cone is the idempotent-multiple branch of $\mathcal{Z}$ realized over the reals, and the nilpotent branch would require complex spatial components. The cone is therefore the locus at which elements of the algebra fail to be invertible. Off the cone the inverse exists explicitly,

$$
\tilde{Q}_1^{-1} = \frac{\tilde{Q}_1^{\natural}}{\langle\tilde{Q}_1\rangle_{\natural}}, \qquad \langle\tilde{Q}_1\rangle_{\natural} \ne 0,
$$

so every nonzero displacement is invertible except the null ones.

**The cone is the propagation locus.** The d'Alembertian of the algebra is the biquaternion norm of the gradient, $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, and a four-wavevector $\tilde P_{\Phi}$ solves the massless dispersion relation $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$ exactly when it is null. For a null $\tilde P_{\Phi}$ every function of the phase $\mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural})$ solves the wave equation, so the null directions are the directions in which the algebra propagates without dispersion.

Two features of $\mathcal{Z}$ are used below. First, it is the common boundary of the three regions of the classification: $\langle\cdot\rangle_{\natural}$ is a continuous real function on $\mathbb{B}_{\Phi}$, its sign is locally constant off $\mathcal{Z}$, and a continuous path can change the sign only by passing through $\mathcal{Z}$. Second, the complement of $\mathcal{Z} \cup \{0\}$ has exactly three connected components: the spacelike region $N > 0$, and the two components of the timelike region $N < 0$, distinguished by the sign of $r'_t$, called the **future** and the **past**. This is the standard three-component structure of Minkowski space; it is what makes the cone a separating surface and not merely a level set.

## The Barrier That $SU(2)$ Preserves

### Invariance of the Biquaternion Norm

The Lorentz group acts on the material sector by rotor conjugation with the Lorentz rotor $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, where $\tilde U_{\Psi,\mathrm b}$ is the Hermitian positive boost and $\tilde u_{\mathrm r}$ the rotation,

$$
\tilde R_\Phi \;\longmapsto\; \tilde{R}_{\Phi,2} = \tilde U_{\mathrm{lor}}\,\tilde R_\Phi\,\tilde U_{\mathrm{lor}}{}^{*},
\qquad
\tilde U_{\mathrm{lor}} \in \mathbb{B}, \quad \tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t,
$$

as developed in the companion article *The Lorentz Transformation as a Biquaternionic Rotation*. The biquaternion norm is multiplicative, $\langle\tilde{Q}_1\tilde Q_2\rangle_{\natural} = \langle\tilde{Q}_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, and complex conjugation supplies $\langle\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural} = \langle\tilde U_{\mathrm{lor}}\rangle_{\natural}^*$. Hence

$$
\boxed{\;\langle\tilde{R}_{\Phi,2}\rangle_{\natural} = \langle\tilde U_{\mathrm{lor}}\rangle_{\natural} \, \langle\tilde R_\Phi\rangle_{\natural} \, \langle\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural}
= \langle\tilde U_{\mathrm{lor}}\rangle_{\natural}\,\langle\tilde R_\Phi\rangle_{\natural}\,\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}^*
= \langle\tilde R_\Phi\rangle_{\natural}\;}
$$

because $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = e_t$ as a coefficient, that is $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = 1$ in $\mathbb{C}$. The interval is invariant, and with it the sign of the interval. A rotor cannot map a timelike displacement to a spacelike one, or a null displacement to a non-null one; the three causal classes are invariant under every Lorentz transformation. This is the algebraic form of the statement that the light cone is preserved, and it is the first sense in which the cone is a barrier: the group of allowed changes of frame cannot move a displacement across it.

### The Three Regions Are Orbits

The invariance is sharpened by the orbit structure. Under the restricted Lorentz group $SO_{+}(1,3) \cong SL(2,\mathbb{C})/\{\pm e_t\}$, realized by the rotor conjugation, the future-directed nonzero N-null elements of $\mathbb{B}_{\Phi}$ form a single orbit and their past-directed counterparts form a second, the future-directed timelike elements of a fixed biquaternion norm form a single orbit, the past-directed timelike elements of that biquaternion norm form a single orbit, and the spacelike elements of a fixed biquaternion norm form a single orbit. The automorphism interpretation of the group is developed in the companion article *The Lorentz Group as Biquaternion Norm Automorphisms*, and the covering and topology in *The Two-Sheeted Cover and the Topology of the Group*.

The orbit statement is exactly the statement that the regions are the algebra's invariant strata. Two events with a timelike separation can be brought to a standard form by a rotor; two events with a spacelike separation cannot be brought to that form, and no rotor relates them. There is no continuous Lorentz transformation that interpolates between the two cases, because the invariant $\langle\cdot\rangle_{\natural}$ would have to change sign while remaining equal to itself.

### Why the Barrier Is a Barrier

Combining the two preceding subsections: the sign of $\langle\cdot\rangle_{\natural}$ is invariant under $SU(2)$, and it is locally constant off the cone. A physical process that transforms a configuration continuously — a sequence of boosts and rotations, a worldline, the propagation of a wavefront — therefore cannot carry a displacement from one component of the complement of $\mathcal{Z}$ to another. To pass from the future to the past, or from either to the spacelike region, such a process must land on $\mathcal{Z}$. The cone is not a wall that a process is forbidden to touch; it is the unique surface through which a continuous causal process can change its causal character, and a signal that reaches a spacelike-separated event must have left the cone at some point. The physical postulate that signals do not do so is the causal postulate. The algebra supplies the invariant structure on which the postulate acts.

## Transitivity and Antisymmetry of the Causal Order

The causal order of a physical theory must be transitive: if a signal can pass from $p$ to $q$ and another from $q$ to $r$, then $p$ can influence $r$, by a relay if not directly. In the biquaternion algebra this is a statement about sums of future-directed nonspacelike displacements, and it follows from the triangle inequality.

Write a future-directed nonspacelike displacement in the form

$$
\tilde{Q}_1 = i\alpha_1\,e_t + \vec Q_1, \qquad \alpha_1 = \delta r'_{t,1} > 0, \qquad |\vec Q_1| \le \alpha_1,
$$

the last inequality being $\langle\tilde{Q}_1\rangle_{\natural} = -\alpha_1^2 + |\vec Q_1|^2 \le 0$. Let $\tilde{Q}_2 = i\alpha_2\,e_t + \vec Q_2$ be a second such displacement. Then

$$
\tilde{Q}_1 + \tilde{Q}_2 = i(\alpha_1 + \alpha_2)\,e_t + (\vec Q_1 + \vec Q_2),
$$

and the triangle inequality for the real vector part gives

$$
|\vec Q_1 + \vec Q_2| \le |\vec Q_1| + |\vec Q_2| \le \alpha_1 + \alpha_2 .
$$

Squaring,

$$
\langle\tilde{Q}_1 + \tilde{Q}_2\rangle_{\natural} = -(\alpha_1+\alpha_2)^2 + |\vec Q_1+\vec Q_2|^2 \le 0,
$$

while the scalar coefficient has $\alpha_1 + \alpha_2 > 0$, so the sum is future-directed. Hence the sum of two future-directed nonspacelike displacements is future-directed nonspacelike: if $p \preceq q$ and $q \preceq r$, then $p \preceq r$ and the causal order is transitive. Equality $\langle\tilde{Q}_1+\tilde{Q}_2\rangle_{\natural} = 0$ occurs only when both displacements are null and their spatial parts are parallel and equally oriented, so that the relay is itself a light signal; two null displacements in non-parallel or oppositely oriented directions sum to a strictly timelike one.

The order is also antisymmetric. If $p \preceq q$ and $q \preceq p$ then $\delta r'_t \ge 0$ and $\delta r'_t \le 0$, so $\delta r'_t = 0$, and $\langle\tilde{Q}_{qp}\rangle_{\natural} \le 0$ then gives $|\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)| \le 0$, hence $\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = 0$ and $p = q$. Together with reflexivity and transitivity this makes $\preceq$ a **partial order** on the events: the structure of possible influence is an order, not a graph with cycles, and distinct events are ordered in at most one direction. This is what forbids a signal loop that closes on itself and returns to its own emission event; a closed causal curve in flat spacetime would require a strict part of the order to hold in both directions.

## The Relative-Velocity Barrier

### The Invariant Relative Lorentz Factor

The causal order is between events. A second barrier stands between observers, and it is expressed by the four-velocity biquaternion. For an observer with velocity $\vec v$, the four-velocity is

$$
\tilde{V}_{\Phi} = \gamma\left(i\,e_t + \vec v\right),
\qquad
\gamma = \left(1 - \vec v^{2}\right)^{-1/2} = \cosh\theta_{\mathrm{rap}},\qquad \vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
\qquad
\langle\tilde{V}_{\Phi}\rangle_{\natural} = -1,
$$

as in the companion article *Relativistic Mechanics in Biquaternionic Form*. For two observers with four-velocities $\tilde{V}_{\Phi,1}, \tilde{V}_{\Phi,2}$, the contraction

$$
\boxed{\;-\,\mathrm{Sc}\!\left(\tilde{V}_{\Phi,1}\tilde{V}_{\Phi,2}^{\natural}\right)
= \gamma_1\gamma_2\left(1 - \vec v_1\cdot\vec v_2\right)
= \gamma_1\gamma_2\left(1 - \beta_1\beta_2\cos\theta\right)
\equiv \gamma_{\mathrm{rel}}\;}
$$

is the Lorentz factor of their relative motion, where $\beta_i = |\vec v_i|$ and $\theta$ is the angle between the two velocities. The computation is the direct product of the two four-velocities in the coefficient representation; it uses $\tilde{V}_{\Phi,2}^{\natural} = \gamma_2(i\,e_t - \vec v_2)$ and $\mathrm{Sc}((i\,e_t+\vec v_1)\cdot(i\,e_t-\vec v_2)) = -1 + \vec v_1\cdot\vec v_2$. The result is frame-independent because it is built from the invariant biquaternion norm, as it must be.

### The Inequality That Makes the Barrier

The barrier is the statement that $\gamma_{\mathrm{rel}} \ge 1$, with equality only for identical velocities. Squaring the definition,

$$
\gamma_{\mathrm{rel}}^2 - 1
= \frac{\beta_1^2 + \beta_2^2 - 2\beta_1\beta_2\cos\theta - \beta_1^2\beta_2^2\sin^2\theta}{(1-\beta_1^2)(1-\beta_2^2)}
\equiv \frac{g(\theta)}{(1-\beta_1^2)(1-\beta_2^2)} .
$$

The denominator is positive, so it suffices to show $g \ge 0$. Put $x = \cos\theta \in [-1,1]$ and expand $\sin^2\theta = 1-x^2$:

$$
g(x) = \beta_1^2\beta_2^2\,x^2 - 2\beta_1\beta_2\,x + \beta_1^2 + \beta_2^2 - \beta_1^2\beta_2^2 .
$$

If either speed vanishes then $g(\theta)$ is the square of the other and the bound is immediate, so assume $\beta_1\beta_2 \ne 0$. This is then a quadratic in $x$ with positive leading coefficient $\beta_1^2\beta_2^2$, so it is decreasing up to its vertex, which sits at

$$
x_0 = \frac{2\beta_1\beta_2}{2\beta_1^2\beta_2^2} = \frac{1}{\beta_1\beta_2} > 1
$$

because $\beta_1\beta_2 < 1$. The interval $[-1,1]$ therefore lies entirely on the decreasing branch, and the minimum on it is at $x = 1$, that is at $\theta = 0$:

$$
g(\theta) \ge g(1) = \beta_1^2 + \beta_2^2 - 2\beta_1\beta_2 = (\beta_1 - \beta_2)^2 \ge 0 .
$$

Hence $\gamma_{\mathrm{rel}} \ge 1$, and equality holds only if $\beta_1 = \beta_2$ and $\theta = 0$, that is only if $\vec v_1 = \vec v_2$. Since the relative speed is

$$
v_{\mathrm{rel}} = \sqrt{1 - \gamma_{\mathrm{rel}}^{-2}},
$$

the inequality says $v_{\mathrm{rel}} < 1$ for every pair of distinct observers, with $v_{\mathrm{rel}} = 0$ for coincident velocities. The contraction of two future timelike four-velocities is bounded above by $-1$, and the bound is attained only in the rest frame common to both. No pair of observers can be in relative motion at the speed of light or beyond, and the bound is an algebraic consequence of the biquaternion norm rather than an extra dynamical assumption.

### Two Evaluations

The formula and its bound are worth checking on the two configurations in which the answer is fixed by symmetry. For $\vec v_1 = 0.6\,\vec u_x$ and $\vec v_2 = 0.8\,\vec u_x$, collinear,

$$
\gamma_{\mathrm{rel}} = \gamma_1\gamma_2(1-\beta_1\beta_2) = \frac{5}{4}\cdot\frac{5}{3}\left(1-\frac{12}{25}\right) = \frac{25}{12}\cdot\frac{13}{25} = \frac{13}{12} \approx 1.0833333,
$$

giving $v_{\mathrm{rel}} = \sqrt{1-(12/13)^2} = \frac{5}{13} \approx 0.3846154$, which is the velocity-subtraction value $(0.8-0.6)/(1-0.48)$. For $\vec v_1 = 0.6\,\vec u_x$ and $\vec v_2 = 0.6\,\vec u_y$, orthogonal and of equal speed, $\cos\theta = 0$ and

$$
\gamma_{\mathrm{rel}} = \gamma_1\gamma_2 = \left(\frac{5}{4}\right)^2 = \frac{25}{16} = 1.5625,
\qquad
v_{\mathrm{rel}} = \sqrt{1-\frac{256}{625}} = \frac{\sqrt{369}}{25} \approx 0.7683749 .
$$

This is the equal-rapidity orthogonal instance worked in the companion article *Exercise: Boosting a Four-Velocity and Rapidity Composition*, which obtains the same $0.7683749$ both as the composed speed $\tanh\theta_{\mathrm{rap}}$ of the product rotor and from the velocity-addition formula applied twice. For equal orthogonal rapidities the relative speed and the composed speed coincide, $\gamma_{\mathrm{rel}} = \cosh\theta_{\mathrm{rap}}$, so the agreement of the invariant contraction with the explicitly composed rotor is a check on the sign and direction conventions of the boost.

## The Rapidity Barrier

The barrier at $v = 1$ has a second, group-theoretic expression, and it is the one that shows why the speed of light is unreachable rather than merely unexceeded. A boost is generated by the Hermitian unit-norm biquaternion

$$
\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u,
\qquad
\tanh\theta_{\mathrm{rap}} = v,
\qquad
\cosh\theta_{\mathrm{rap}} = \gamma,
\qquad
\sinh\theta_{\mathrm{rap}} = \sinh\theta_{\mathrm{rap}},
$$

where $\theta_{\mathrm{rap}}$ is the **rapidity** and $\vec u$ the boost direction. The rapidity is an additive coordinate on the boost group: two boosts along a common direction compose to a boost of summed rapidity,

$$
\tilde U_2\tilde U_1
= \cosh\frac{\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2}}{2} + i\sinh\frac{\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2}}{2}\vec u,
$$

as verified in the companion article *Exercise: Boosting a Four-Velocity and Rapidity Composition*. The corresponding velocities compose by the hyperbolic addition law

$$
w = \tanh(\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2})
= \frac{v_1+v_2}{1+v_1v_2} .
$$

The velocity is therefore a bounded, monotone function of the rapidity,

$$
v = \beta = \tanh\theta_{\mathrm{rap}} \in (-1,1) \quad \text{for every finite } \theta_{\mathrm{rap}} \in \mathbb{R},
$$

and the bound is approached only as $\theta_{\mathrm{rap}} \to \infty$:

$$
1 - \tanh\theta_{\mathrm{rap}} = \frac{2}{\exp(2\theta_{\mathrm{rap}})+1} \;\longrightarrow\; 0 .
$$

A finite composition of boosts has a finite total rapidity $\theta_{\mathrm{rap},1}+\cdots+\theta_{\mathrm{rap},n}$, hence a speed strictly below $1$; to reach the cone one would need an infinite rapidity, and no finite sequence of subluminal operations supplies it. This is the sense in which the light cone lies at infinity in the group parameter. The barrier is not a ceiling that a process approaches and stops at; it is a limit that is approached but never attained, and the group is non-compact precisely because its boost parameter is unbounded. The check is elementary: composing the subluminal speed $\beta = 0.9$ with itself $n$ times in the hyperbolic sense gives $\beta_n = \tanh(n\,\mathrm{atanh}\,0.9)$, for which $1-\beta_n \approx 2\exp(-2n\,\mathrm{atanh}\,0.9)$; at $n = 5$ the deficit is $8.08\times10^{-7}$, at $n = 10$ it is $3.26\times10^{-13}$, and it remains positive for every finite $n$, becoming indistinguishable from zero in double precision only when the deficit falls below the representable range, near $n = 13$.

The same bound appears in the contraction of a null wavevector with an observer, treated in the companion article *Exercise: The Relativistic Doppler Effect*: the measured frequency $-\mathrm{Sc}(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural})$ is strictly positive for every future timelike $\tilde{V}_{\Phi}$ and every future null $\tilde P_{\Phi}$, so a light signal cannot be brought to zero frequency by a change of observer. The impossibility of bringing that contraction to zero, the impossibility of closing the relative-velocity deficit, and the vanishing of $\langle\tilde P_{\Phi}\rangle_{\natural}$ are three faces of the same cone.

### The Boundary of the Theorem: a Constant Rapidity

Every bound in this section composes **fixed** rapidities, that is, changes between inertial frames. A rotor whose rapidity varies along the trajectory is not covered: its coordinate velocity is the same tangent-addition form with the acceleration rate $\tau\,d\xi/d\tau$ in place of a second rapidity, and the worldline ceases to be timelike when $|\tau\,d\xi/d\tau| = 1$, so past that point it is not the worldline of a material corpuscle and no signal leaves the cone. The construction is worked as *Problem 5: A Varying Rapidity* of the companion article *Exercise: Boosting a Four-Velocity and Rapidity Composition*, where the formulas and their source are given. Nothing constructed in this article depends on it; the paragraph marks the theorem's domain as the inertial case.

## The Cone as the Characteristic Cone of the Wave Operator

The barrier has an analytic form, and it is the form in which the algebra itself enforces it. The biquaternionic gradient and its conjugate are

$$
\tilde\nabla_\Phi = e_t\,\partial/\partial R_{1t} + \vec\nabla_\Phi,
\qquad
(\tilde\nabla_\Phi)^{\natural} = e_t\,\partial/\partial R_{1t} - \vec\nabla_\Phi,
\qquad
\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \partial^2/\partial R_{1t}^2 + \Delta_\Phi,
$$

the series' d'Alembertian. For a wave whose phase is the scalar $s = \mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural}) = -\omega r'_t + 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, the chain rule gives the corpus identity

$$
\Box_\Phi f(s) = \langle\tilde P_{\Phi}\rangle_{\natural}\,\frac{d^2f}{ds^2}(s),
\qquad
\langle\tilde P_{\Phi}\rangle_{\natural} = -\omega^2 + |2\pi\vec\nu_\Phi|^2,
$$

because $s$ is linear and $\Box_\Phi s = 0$. The exponential $\exp(s)$ is therefore an eigenfunction with eigenvalue $\langle\tilde P_{\Phi}\rangle_{\natural}$, and the oscillatory positive-frequency wave $\exp(is)$ has eigenvalue $-\langle\tilde P_{\Phi}\rangle_{\natural}$, the two differing by the overall sign that leaves the kernel unchanged. In either case the characteristic variety, the set on which the symbol vanishes, is exactly the N-null cone $\mathcal{Z}$. The cone is therefore the characteristic cone of the algebra's own wave operator, and the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone* records the equivalent zero-divisor statement.

The standard theory of hyperbolic operators now supplies the propagation bound. A second-order linear hyperbolic equation with the characteristic cone $\mathcal{Z}$ has finite propagation speed: if a source $\tilde Q_{\mathrm{src}}$ is supported in a compact set $K$ at time $r'_t = 0$, then the solution of $\Box_\Phi\tilde{Ξ} = \tilde Q_{\mathrm{src}}$ is supported at time $r'_t$ inside the set of points that lie within distance $r'_{t}$ of $K$, that is, inside the union of the light cones erected on $K$. This is a theorem of the classical theory of partial differential equations, not a property of the biquaternion formulation, and it is cited as standard. Its content here is that the barrier is not imposed on the algebra from outside: the wave operator that the algebra naturally carries has the cone as its characteristic surface, so a field generated in a bounded region propagates only into that region's causal future. The algebraic zero-divisor cone, the geometric light cone and the analytic characteristic cone are the same set.

## Causal Automorphisms and the Time Orientation

The invariance of the biquaternion norm identifies the Lorentz group as a group of transformations preserving the cone. The converse is a classical theorem, and it is what makes the cone the complete invariant of the causal structure. A bijection of Minkowski space that preserves the causal order, in the sense that

$$
p \preceq q \quad\Longleftrightarrow\quad f(p) \preceq f(q),
$$

is the composition of a Lorentz transformation, a translation, and a positive dilation. This is the theorem of Aleksandrov and Zeeman; it is cited as a standard result of the causal structure of Minkowski space. In the biquaternion formulation the Lorentz part is the rotor conjugation $\tilde R_\Phi \mapsto \tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ with $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = e_t$, and the translation is the addition of a fixed displacement $\tilde{R}_{\Phi,\mathrm d} \in \mathbb{B}_{\Phi}$:

$$
\tilde R_\Phi \;\longmapsto\; \tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*} + \tilde{R}_{\Phi,\mathrm d}.
$$

The theorem says that the cone, together with the time orientation, determines the allowed transformations up to these operations. Nothing beyond the causal order is needed to recover the kinematics of the frame changes; the barrier is not only preserved by the relativity group, it characterizes it.

**The theorem is a special case of a statement about symmetric cones, and the special case is the only one the corpus uses.** The light cone in the material sector is, up to the multiplication by $i$, the boundary of an object defined by a product rather than by a form: the cone of squares of the symmetrised plain product on the Hermitian sector, which is a symmetric cone. For a symmetric cone the order automorphisms and the linear automorphisms coincide, a theorem of Vinberg, so a bijection preserving the order of a symmetric cone is linear up to a translation, and the Aleksandrov–Zeeman theorem is that statement at the Lorentz cone. The Jordan reading of the cone, and the identity $\mathcal{Z}\cap\mathbb{B}_{\Phi}=i(\partial C\cup\partial(-C))$ on which the specialisation rests, are *The Biquaternion Algebra as a JB-Algebra*; what it adds here is the reason the rigidity holds, and the reason it holds for the cone of every formally real Jordan algebra and not for this cone alone.

Within the full Lorentz group, the proper orthochronous component is the one realized by the rotor conjugation with $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = e_t$, namely $SO_{+}(1,3) \cong SL(2,\mathbb{C})/\{\pm e_t\}$. This is the identity component, and it is the component that preserves the distinction between future and past: a composition of boosts and spatial rotations maps a future-directed timelike displacement to a future-directed timelike displacement, never to a past-directed one. The discrete transformations that exchange the sheets — time reversal and the combined parity–time reversal — are not rotor conjugations, and in the biquaternion interpretation they are not elements of the connected group at all. The immediate physical consequence is that a process built from continuous changes of frame cannot reverse a causal arrow, and the two timelike components of the complement of $\mathcal{Z}$, though related by an inadmissible reflection, are not connected by any allowed motion.

## The Barrier in Information-Theoretic Form

It is now possible to state the result in the language for which the article is named. Relative to an event $p$, define

$$
J_{+}(p) = \{\, q : p \preceq q \,\},
\qquad
J_{-}(p) = \{\, q : q \preceq p \,\},
\qquad
E(p) = \mathbb{B}_{\Phi} \setminus \big(J_{+}(p) \cup J_{-}(p)\big).
$$

$J_{+}(p)$ and $J_{-}(p)$ are the **causal future** and **causal past** of $p$, and $E(p)$ is its **elsewhere**, the set of events with a spacelike separation from $p$. In terms of the displacement $\tilde{Q}_{qp}$, membership in $J_{+}(p)$ is the condition $\langle\tilde{Q}_{qp}\rangle_{\natural} \le 0$ with $\mathrm{Im}\,\mathrm{Sc}(\tilde{Q}_{qp}) \ge 0$; membership in $J_{-}(p)$ is the same norm condition with the opposite sign of the scalar part; and $E(p)$ is the set on which $\langle\tilde{Q}_{qp}\rangle_{\natural} > 0$. Each of the three sets is a union of orbits of $SU(2)$, and their common boundary is the light cone through $p$.

The information-theoretic content is the following pair of statements.

**What can be exchanged.** A signal emitted at $p$ can be received exactly at the events of $J_{+}(p)$. Within that set the delay is bounded below by the straight-line light travel time, $\delta r'_t \ge |\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, with equality exactly for a null displacement. For two events in $J_{+}(p)$ the relay of the transitivity section shows that a chain of causal segments is again a causal segment, so the reachable set is closed under relays. Nothing in this statement distinguishes one interaction from another: the reachable set is fixed by the causal order alone.

**What cannot be exchanged.** No admissible signal connects $p$ to any event of $E(p)$. A process that starts inside the cone and is built from continuous causal steps remains inside the cone, as the connectivity and invariance arguments of the preceding sections show, so it cannot arrive at a spacelike-separated event. Equivalently, an influence that reached $E(p)$ would have to leave the cone at some intermediate event, which is the negation of the causal postulate.

The honest qualification is that the second statement is a physical postulate, not a theorem of the algebra. The algebra contains spacelike elements of $\mathbb{B}_{\Phi}$ with $N > 0$, and it assigns them an inverse and a well-defined norm; it does not by itself exclude a process that propagates on them. What the algebra does is fix the structure on which the postulate is imposed: the three invariant strata, the partial order, the relative-velocity bound and the characteristic cone. Given the postulate that physical signals travel on or inside the cone, the barrier is then complete: the elsewhere is informationally inert, the cone is its boundary, and no change of frame moves the boundary. The sharpness of the barrier is the sharpness of the postulate, and the clean separation of the two — the algebra's invariant structure on the one hand, the causal postulate on the other — is the contribution of the biquaternion interpretation.

There is no corresponding barrier for observers at a single event: two observers may coincide at an event and separate thereafter, and each later event of either worldline lies in the causal future of that coincidence, though events on the two worldlines after the coincidence need not be causally related to one another. The barrier is between events and between velocities, not between observers as such. What the relative-velocity bound adds is that the relative speed of the two observers remains below $1$, and no finite sequence of frame changes can make it reach $1$.

The conventions and the results taken over from the relativity series are those of the following companion articles:

- Companion article *Introduction to the Biquaternion Universe*, for the notation, the biquaternion norm and the causal trichotomy.
- Companion article *Algebra and Element Conventions*, for the algebra and basis, the four conjugations, the real subspaces and the metric (its three levels are ruled on in *Comparison of the Four Products, Their Forms and Their Halves*).
- Companion article *Four-Vectors and the Interval*, for the material four-vector, the interval and the causal classification.
- Companion article *States, Observables and the Born Weight*, for the Hermitian sector and its distinct informational interpretation.
- Companion article *The Light Cone as the Biquaternion Zero-Divisor Cone*, for the zero-divisor criterion, the idempotent form of the real cone and the dispersionless propagation locus.
- Companion article *The Lorentz Transformation as a Biquaternionic Rotation*, for the rotor conjugation and its component action.
- Companion article *The Lorentz Group as Biquaternion Norm Automorphisms*, for the orbit structure of the causal classes.
- Companion article *The Two-Sheeted Cover and the Topology of the Group*, for the topology of the boost group and the two sheets.
- Companion article *Relativistic Mechanics in Biquaternionic Form*, for the four-velocity, the proper-time integral and the invariant interval.
- Companion article *Exercise: Boosting a Four-Velocity and Rapidity Composition*, for the additive composition of rapidities and the composed velocity.
- Companion article *Exercise: The Relativistic Doppler Effect*, for the four-wavevector, the invariant phase and the frequency measured by an observer.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the signal's propagation, which is null, and the projection read is the side of the cone. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; a signal travels along the future ray of its direction, so the side of the cone read below is the choice of ray and not a second direction. The identity of the two rays with the two projectors is the multiplication by $i$ written above.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The causal structure of the material sector $\mathbb{B}_{\Phi}$ is the structure of the biquaternion norm $\langle\tilde{Q}_1\rangle_{\natural} = \tilde{Q}_1\tilde{Q}_1^{\natural}$ and of its vanishing set, the light cone.

1. **The interval and its sign.** For the displacement $\tilde{Q}_{qp} = i\,\delta r'_t\,e_t + \delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, the interval is $\langle\tilde{Q}_{qp}\rangle_{\natural} = -(\delta r'_t)^2 + |\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)|^2$, and its sign divides Minkowski space into the spacelike, null and timelike regions. The N-null set is the light cone, which the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone* identifies with the material-sector part of the zero-divisor set of the algebra.

2. **The causal order.** The relation $p \preceq q$, defined by $\langle\tilde{Q}_{qp}\rangle_{\natural} \le 0$ with $\delta r'_t \ge 0$, is a partial order. Transitivity follows from the triangle inequality: a sum of future-directed nonspacelike displacements is future-directed nonspacelike, with equality in $\langle\cdot\rangle_{\natural}$ only for null segments that are parallel and equally oriented.

3. **Invariance.** The biquaternion norm is invariant under the rotor conjugation, $\langle\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural} = \langle\tilde R_\Phi\rangle_{\natural}$ for $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = e_t$, so the causal classes are invariant, and the invariant strata — the two sheets of the N-null cone, the two timelike sheets of a fixed biquaternion norm, and the spacelike region of that biquaternion norm — are the orbits of the restricted Lorentz group.

4. **The topological barrier.** The complement of the cone has three connected components, and $\langle\cdot\rangle_{\natural}$ can change sign along a continuous path only at the cone. A continuous causal process therefore reaches the elsewhere only by leaving the cone.

5. **The relative-velocity barrier.** The invariant contraction of two future timelike four-velocities satisfies $-\mathrm{Sc}(\tilde{V}_{\Phi,1}\tilde{V}_{\Phi,2}^{\natural}) = \gamma_1\gamma_2(1-\beta_1\beta_2\cos\theta) = \gamma_{\mathrm{rel}} \ge 1$, with equality only for equal velocities; the relative speed is strictly below $1$.

6. **The rapidity barrier.** Boosts compose additively in rapidity, $\beta = \tanh\theta_{\mathrm{rap}}$, so the barrier $\beta = 1$ lies at $\theta_{\mathrm{rap}} = \infty$ and is attained by no finite composition.

7. **The analytic barrier.** The cone is the characteristic cone of $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, and the standard finite-speed-of-propagation theorem confines the support of a solution to the causal future of its source.

8. **The uniqueness of the structure.** A causal bijection of Minkowski space is a Lorentz transformation composed with a translation, up to a positive dilation (Aleksandrov–Zeeman), so the cone and its time orientation characterize the relativity group rather than merely being preserved by it. The proper orthochronous component is the one realized by the rotor conjugation, and it preserves the time orientation.

The information-theoretic interpretation is that $J_{+}(p)$ is the set of events that $p$ can signal, $J_{-}(p)$ the set that can signal $p$, and $E(p)$ the set that can neither signal $p$ nor be signalled by it. The algebra fixes the structure; the causal postulate that signals travel on or inside the cone makes the boundary of the reachable set an information barrier.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector): imaginary scalar, real vector |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector) |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\tilde{Q}_1^{\natural}$, $\bar{\tilde{Q}_1}$, $\tilde{Q}_1^{*} = \overline{\tilde{Q}_1^{\natural}}$ | Quaternion, complex and Hermitian conjugation |
| $\tilde R_\Phi = i r'_{t}\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material four-position |
| $\tilde{Q}_{qp} = \tilde{Q}_q - \tilde{Q}_p$ | Displacement from $p$ to $q$ |
| $\langle\tilde{Q}_1\rangle_{\natural} = \tilde{Q}_1\tilde{Q}_1^{\natural} = \sum_{\imath} Q_{1,\imath}^2$ | Biquaternion norm; the interval on $\mathbb{B}_{\Phi}$ |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The metric, the identity matrix; with $Q_t=i q'_t$ the material interval is $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$ |
| $\mathrm{Sc}$ | Scalar projection of a biquaternion |
| $\mathcal{Z}$ | Light cone: the $N=0$ locus of $\mathbb{B}_{\Phi}$, the material-sector part of the zero-divisor set of $\mathbb{B}$ |
| $p \preceq q$ | Causal order: $\langle\tilde{Q}_{qp}\rangle_{\natural}\le 0$ and $\delta r'_t\ge 0$ |
| $J_{+}(p)$, $J_{-}(p)$, $E(p)$ | Causal future, causal past, and elsewhere of $p$ |
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$, $\langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural}=e_t$ | Boost rotor (unit-norm biquaternion) |
| $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ | Rotor conjugation |
| $\tilde{V}_{\Phi} = \gamma(i\,e_t+\vec v)$, $\langle\tilde{V}_{\Phi}\rangle_{\natural}=-1$ | Four-velocity |
| $\beta = \lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}}$, $\gamma = (1-\beta^2)^{-1/2}=\cosh\theta_{\mathrm{rap}}$ | Dimensionless speed and Lorentz factor, read from the rapidity |
| $\theta_{\mathrm{rap}}$, $\tanh\theta_{\mathrm{rap}}=\beta$ | Rapidity |
| $\gamma_{\mathrm{rel}} = \gamma_1\gamma_2(1-\beta_1\beta_2\cos\theta)$ | Relative Lorentz factor, $= -\mathrm{Sc}(\tilde{V}_{\Phi,1}\tilde{V}_{\Phi,2}^{\natural})$ |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient and its conjugate |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \partial^2/\partial R_{1t}^2+\Delta_\Phi$ | d'Alembertian, series convention |
| $SO_{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\}$ | Restricted Lorentz group |

## Further Reading

- Hermann Minkowski, "Space and Time" (1908), reprinted in *The Principle of Relativity* (Dover), for the light cone and the four-dimensional formulation of the causal structure.
- Albert Einstein, "Zur Elektrodynamik bewegter Körper," *Annalen der Physik* **17** (1905) 891–921, for the relativity principle and the invariant interval.
- E. C. Zeeman, "Causality implies the Lorentz group," *Journal of Mathematical Physics* **5** (1964) 490–493, for the theorem that the causal order determines the Lorentz group.
- A. D. Aleksandrov, "Mappings of spaces with families of cones and space–time transformations," *Annali di Matematica Pura ed Applicata* **103** (1975) 229–257, for the Aleksandrov–Zeeman theorem in its general form.
- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the interval, the light cone and the causal classification.
- Christian Møller, *The Theory of Relativity* (Oxford, 1972), for the causal structure and the impossibility of superluminal signalling.
- Stephen W. Hawking and George F. R. Ellis, *The Large Scale Structure of Space-Time* (Cambridge, 1973), for the future and past sets, the causal order and the three-component structure of Minkowski space.
- Robert M. Wald, *General Relativity* (Chicago, 1984), for the causal structure and the proofs of the order properties.
- Richard Courant and David Hilbert, *Methods of Mathematical Physics*, Vol. II (Interscience, 1962), for the characteristic cone of the wave operator.
- F. G. Friedlander, *The Wave Equation on a Curved Space-Time* (Cambridge, 1975), for the finite speed of propagation and the support of retarded solutions.
- Stefano Liberati, Sebastiano Sonego and Matt Visser, "Faster-than-c signals, special relativity, and causality," *Annals of Physics* **298** (2002) 167–185, for the relation between superluminal signalling and the failure of the causal order.
- [Exercise: Boosting a Four-Velocity and Rapidity Composition](exercise-boosting-a-four-velocity-and-rapidity-composition.html), companion article, for *Problem 5: A Varying Rapidity*, the construction behind *The Boundary of the Theorem: a Constant Rapidity*.
