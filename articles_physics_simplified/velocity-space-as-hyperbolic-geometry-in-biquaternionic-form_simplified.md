# __Velocity Space as Hyperbolic Geometry in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/velocity-space-as-hyperbolic-geometry-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The set of velocities of a massive particle is not a vector space but a hyperbolic three-space of curvature $-1/c^2$, in which the rapidity is the geodesic distance from rest, the light cone is the boundary at infinity, the velocity-addition law is the trigonometry of geodesic triangles, and the Wigner rotation is the curvature of the boost connection with an angle equal to the hyperbolic area the loop encloses.

## The Load-Bearing Ideas

### 1. The manifold is the future sheet of the four-velocity quadric

With the four-velocity

$$
\tilde{V}_{\Phi}=\gamma(ic\,e_t+\vec v)=ic\cosh\theta_{\mathrm{rap}}\,e_t+c\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},\qquad \langle\tilde{V}_{\Phi}\rangle_{\natural}=-c^{2},\qquad \gamma=\Bigl(1-\vec v^{2}\Bigr)^{-1/2}=\cosh\theta_{\mathrm{rap}},
$$

the normalisation holds identically in $\vec v$ (the particle velocity, in units where $c$ is the speed of light in the medium), so as $\vec v$ ranges over the open ball $\lvert\vec v\rvert<c$ the tip runs over a three-dimensional quadric in the real four-space $\mathbb{B}_{\Phi}$ (the material sector). In the real coordinates $(\gamma c,\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$ that quadric is

$$
(\gamma c)^{2}-\gamma^{2}\vec v^{2}=c^{2}\gamma^{2}\Bigl(1-\vec v^{2}\Bigr)=c^{2}\cosh^{2}\theta_{\mathrm{rap}}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=c^{2},\qquad\text{i.e.}\qquad {r'_t}^{2}-(r_x^{2}+r_y^{2}+r_z^{2})=c^{2},
$$

the *future sheet* of the hyperboloid of unit timelike vectors, whose vertex is the rest point $\tilde{V}_{\Phi,0}=ic\,e_t$.

The restriction of the ambient form to the quadric is Riemannian, and the sign deserves one line because it is convention-dependent: in the material frame, with $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, the interval is $-{r'_t}^{2}+r_x^{2}+r_y^{2}+r_z^{2}=\sum_{\imath}Q_{\imath}^{2}$ — one minus, the square of the $i$ on the time axis; at a point $X$ of the sheet that direction is represented by the position vector $X$ itself, which is normal to the quadric and not tangent, so the restriction to $X^{\perp}$ is positive definite with no sign to repair. This is the mirror of the maths article's convention, where the form carries the opposite overall sign and the metric is the negative of the restricted form; the two are the two signs of the same metric and no physical statement depends on the choice.

### 2. Weierstrass coordinates make the rapidity a distance

With $\rho\geq0$ the distance from the vertex along the sheet and $\vec u$ the direction, the Weierstrass coordinates are

$$
\tilde{V}_{\Phi}=c\Bigl(\sinh\frac{\rho}{c}\,\vec u+i\cosh\frac{\rho}{c}\,e_t\Bigr),
$$

and the normalisation is an identity, $c^{2}(-\cosh^{2}\tfrac{\rho}{c}+\sinh^{2}\tfrac{\rho}{c})=-c^{2}$, so $(\rho,\vec u)$ does parametrise the sheet. Comparing with $\gamma(ic\,e_t+\vec v)$ gives the dictionary

$$
\gamma=\cosh\frac{\rho}{c},\qquad \vec v=c\tanh\frac{\rho}{c}\,\vec u,\qquad \rho=c\,\mathrm{artanh}v=c\theta_{\mathrm{rap}},
$$

the *hyperbolic velocity* of the classical account: what the ordinary velocity becomes when the additive variable is used, reducing to $v$ for $v\ll c$. Here $\theta_{\mathrm{rap}}=\rho/c$ is the rapidity, and the boost rotor is $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u=\exp((\theta_{\mathrm{rap}}/2)i\vec u)$, Hermitian of unit norm, with $\tanh\theta_{\mathrm{rap}}=v_b$.

The metric in these coordinates is $ds^{2}=d\rho^{2}+c^{2}\sinh^{2}(\rho/c)\,d\Omega^{2}$.

### 3. The metric in velocity coordinates is the Beltrami–Klein metric

The sheet is usually described by $\vec v$ itself, the Beltrami–Klein coordinate — the central projection of the sheet onto the plane $r'_t=\mathrm{const}$, in which geodesics are straight chords and the ball $\lvert\vec v\rvert<c$ is the whole of velocity space. Substituting $\vec v=c\tanh(\rho/c)\vec u$ into the metric gives

$$
ds^{2}=c^{2}\;\frac{(c^{2}-\vec v^{2})\,\lvert d\vec v\rvert^{2}+(\vec v\cdot d\vec v)^{2}}{(c^{2}-\vec v^{2})^{2}} .
$$

This is not the Euclidean metric of the ball and not the Minkowski metric of any spacetime: it is a Riemannian metric on the abstract space of velocities, its distance is a velocity, and its curvature is $-1/c^{2}$. That is the precise sense in which the set of velocities is not a vector space — a vector space has a flat metric in its linear coordinates, and this one is not flat.

The distance is the relative rapidity, in three equivalent forms:

$$
\cosh\frac{d}{c}=\frac{c^{2}-\vec v_1\cdot\vec v_2}{\sqrt{(c^{2}-\vec v_1^{2})(c^{2}-\vec v_2^{2})}}=\gamma_1\gamma_2\Bigl(1-\frac{\vec v_1\cdot\vec v_2}{c^{2}}\Bigr),
$$

with $d=c\,\mathrm{artanh}(v_{\mathrm{rel}})$, where $v_{\mathrm{rel}}$ is the speed of $\vec v_2$ in the rest frame of $\vec v_1$: the first form is the Beltrami–Klein disc formula, the second follows from $\gamma=\cosh(\rho/c)$ and $\vec v=c\tanh(\rho/c)\vec u$, and in the third the four-velocity of $\vec v_1$ gives $\gamma_{\mathrm{rel}}=\gamma_2\gamma_1(1-\vec v_1\cdot\vec v_2)$, the second expression again. The right-hand side is $\geq1$ by the reversed Cauchy inequality, with equality exactly when the velocities coincide, so it is a distance. The cross-ratio form is the same quantity: for the two points of the ball and the two points $a,b$ where their chord meets the boundary $\lvert\vec v\rvert=c$, ordered $a,\vec v_1,\vec v_2,b$,

$$
d(\vec v_1,\vec v_2)=\frac{c}{2}\Bigl\lvert\log\frac{\lvert\vec v_1a\rvert\,\lvert\vec v_2b\rvert}{\lvert\vec v_1b\rvert\,\lvert\vec v_2a\rvert}\Bigr\rvert ,
$$

which is why the metric is the *Cayley–Klein* metric: a metric is obtained from the cross-ratio of the points with the *absolute*, and the absolute of velocity space is the light cone.

### 4. Velocity addition is hyperbolic trigonometry

Writing $\theta$ for the angle between the two velocities, $v_{\mathrm{rel}}=c\tanh(d/c)$ inverts the distance formula into

$$
\cosh\frac{d}{c}=\cosh\theta_{\mathrm{rap},1}\cosh\theta_{\mathrm{rap},2}-\cos\theta\,\sinh\theta_{\mathrm{rap},1}\sinh\theta_{\mathrm{rap},2},
$$

$$
v_{\mathrm{rel}}=\frac{\sqrt{(\vec v_1-\vec v_2)^{2}-\tfrac{1}{c^{2}}(\vec v_1\times\vec v_2)^{2}}}{1-\vec v_1\cdot\vec v_2} .
$$

Read geometrically rather than kinematically, this is the *hyperbolic law of cosines* of the geodesic triangle whose vertices are the rest point and the two velocity points, with the angle $\theta$ at the rest point: the third side is the distance between the two velocities, and the law holds because the space has constant curvature $-1/c^{2}$. The three vertices are the rest frame and the two particles' frames, and the side lengths are the three rapidities — a triangle in velocity space is the picture of the relative motion of three frames.

For two boosts along the same line the composition is the degenerate collinear triangle and the rapidity is additive:

$$
\theta_{\mathrm{rap},\mathrm{tot}}=\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2},\qquad v_{\mathrm{tot}}=c\tanh(\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2})=\frac{v_1+v_2}{1+v_1v_2},
$$

Einstein's addition law — the statement that the additive variable is the *arc length* in velocity space and not the velocity, so the composition is not vector addition, and the bound $v<c$ is the statement that the geodesic does not reach the boundary in finite arc length. In the algebra the same law is a single product: the proper velocity $\tilde V_{\Phi,\mathrm p}=\gamma(e_t+\beta i\vec u)$ (with $\vec u$ the unit real velocity direction) is a unimodular paravector, and $\tilde V_{\Phi,\mathrm{tot},\mathrm p}=\tilde V_{\Phi,\mathrm p,2}\tilde V_{\Phi,\mathrm p,1}$ has the composed Lorentz factor as scalar part and the composed velocity as vector part.

For boosts along different directions the composition is not a single boost, and the rapidity $\rho$ of the composed *frame* obeys the spherical-type law, with the plus sign,

$$
\cosh\rho=\cosh a\cosh b+\cos\theta\,\sinh a\,\sinh b ,
$$

while the *distance* between the two frames' velocities has the minus sign above; the two laws are the two faces of one identity, exchanged by $\cos\theta\mapsto-\cos\theta$ and equivalently by $c\mapsto ic$ at fixed rapidities — the Sommerfeld interchange between the Lobachevsky and spherical representations, the velocities being added on a sphere of imaginary radius. Two limits fix the rule: for $\theta=0$ the law reduces to $\cosh(a+b)$, the collinear case; for $\theta=\pi/2$ it reduces to $\cosh\rho=\cosh a\cosh b$, so two perpendicular boosts give a rapidity *not* $\sqrt{a^{2}+b^{2}}$ — the Euclidean hypotenuse is the small-rapidity approximation, the difference being of order $a^{2}b^{2}$. The two-boost product is also not a pure boost: in the polar decomposition $\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\tilde U_{\Psi,\mathrm b}\tilde U_{\mathrm{Wig}}$ it contains the Wigner rotation $\tilde U_{\mathrm{Wig}}$.

Numerical checks. For $\vec v_1=0.6c\,\vec u_x$ and $\vec v_2=0.8c\,\vec u_y$, $\cosh(d/c)=1.25\times1.6667=2.08333$ and $d=1.36379c$, whence $v_{\mathrm{rel}}=c\tanh 1.36379=0.87727c$, matching direct velocity subtraction to machine precision. For $a=b=1$ and $\theta=\pi/2$, $\cosh\rho=\cosh^{2}1=2.38110$ and $\rho=1.51337$ against the Euclidean hypotenuse $\sqrt{a^{2}+b^{2}}=1.41421$, a difference of $0.09916$ — the gap of order $a^{2}b^{2}$ between the exact rule and the flat approximation; the composed four-velocity from the two $4\times4$ boost matrices has the same $\gamma$ as $\cosh\rho$ to machine precision.

### 5. The Wigner rotation is the holonomy, and its angle is a hyperbolic area

A boost is a point of velocity space and a path of boosts a path in it; a closed path of boosts need not be a closed path of frames, which is the statement that the connection has curvature, and the Wigner rotation is its holonomy. Let $\tilde U_{\Psi,\mathrm b,1}$ have rapidity $a$ along $\vec u_x$, $\tilde U_{\Psi,\mathrm b,2}$ rapidity $b$ along $\vec u_y$, $\rho$ be the rapidity of the composed frame, and $\theta_{\mathrm{wgn}}$ the angle of the Wigner rotation of the product. Then, in rapidity units,

$$
\theta_{\mathrm{wgn}}=\pi-(A+B+C),
$$

the angle defect of the geodesic triangle of velocity space whose three side lengths are $a$, $b$ and $\rho$; equivalently, since the curvature is $-1$, $\theta_{\mathrm{wgn}}$ is the *hyperbolic area* of that triangle, and in physical units the angle is the area divided by $c^{2}$, $\theta_{\mathrm{wgn}}=A_{\mathrm{hyp}}/c^{2}$. The triangle is the *rapidity triangle* of the loop, its sides being the three rapidities, and its existence is the triangle inequality $\rho<a+b$; the statement that the whole rotation produced by a closed path of boosts is the hyperbolic area the three rapidities span is the Gauss–Bonnet theorem for the boost connection.

The triangle is not the one the eye first draws. The companion account places the vertices of the path at rapidities $(0,0)$, $(a,0)$, $(a,b)$ and calls $\tfrac12ab$ the enclosed area — that is the flat approximation to the *rapidity triangle*. The image of the path in velocity space is a different triangle, with vertices the rest point, the frame after the first boost and the frame after the second, and sides $a$, $\rho$, and the length of the orbit of the first frame under the second boost; that last length is *not* the rapidity $b$, because a boost of rapidity $b$ moves a point that is already moving further than it moves the rest point. For $a=0.7$, $b=1.1$ and perpendicular boosts, that side is $1.3472$ where $b=1.1$, and the image triangle's area is $22.46849^\circ$ where the holonomy is $19.11370^\circ$ — the latter exactly the defect of the rapidity triangle of sides $0.7$, $1.1$ and $\rho=1.36975$.

For small rapidities the defect expands as

$$
\theta_{\mathrm{wgn}}=\frac{ab}{2}-\frac{ab\,(a^{2}+b^{2})}{24}+\cdots ,
$$

so the Euclidean area $\tfrac12ab$ is the leading term and the hyperbolic area is smaller by an amount of order $a^{4}$. The companion article records the ratio $\theta_{\mathrm{wgn}}/(ab)$ at three small loops and observes it drifting *below* $\tfrac12$ without identifying the cause:

| $(a,b)$ | $\theta_{\mathrm{wgn}}/(ab)$ recorded | $\tfrac12-\tfrac{a^{2}+b^{2}}{24}$ |
|---|---|---|
| $(0.05,0.05)$ | $0.499792$ | $0.4997917$ |
| $(0.2,0.1)$ | $0.497921$ | $0.4979167$ |
| $(0.3,0.3)$ | $0.492514$ | $0.4925$ |

The drift is the angle defect: the recorded values agree with $\tfrac12-(a^{2}+b^{2})/24$ to the accuracy of the recorded digits, the residual being the next order. That is also why the values fall short of $\tfrac12$ monotonically in loop size, and why the effect is invisible at $a=b\ll1$.

The rate form is Thomas precession. For an accelerated particle the holonomy accumulated along the path is a continuous rotation of the rest-frame spin, with rate

$$
\frac{d\vec\Omega_{\mathrm{T}}}{dr'_t}=-\frac{\gamma-1}{v^{2}}\,\vec v\times\frac{d\vec v}{dr'_t},\qquad \vec\omega_{\mathrm{T}}=c\,\frac{d\vec\Omega_{\mathrm{T}}}{dr'_t},
$$

the infinitesimal form of the statement that the area swept out per unit material length is the rotation accumulated per unit material length — the clock being the length $r'_t=c\,t'$, so the precession angular velocity is $c$ times the twist. In dimensions other than three the same structure is the statement that the symmetric space $SL(2,\mathbb{C})/SU(2)$ has rank one, so its curvature is a single number and every loop's holonomy a single angle.

### 6. The light cone is the boundary at infinity, and the zero divisors are its points

The ball $\lvert\vec v\rvert<c$ is the whole of velocity space and its boundary the light cone. The distance from any velocity to the boundary is infinite, because the distance from $\vec v$ to a boundary point is $\rho$ with $v=c\tanh(\rho/c)$, and $\rho\to\infty$ as $v\to c$. So the light cone is the *boundary at infinity*, not a part of the space: a photon is not a velocity with a large value but a point at infinity, and the reason $c$ cannot be reached by composing velocities is the trigonometrical one that no finite arc length reaches the boundary.

The metric coefficient $\sinh^{2}(\rho/c)$ makes the circumference of the circle of radius $\rho$ grow exponentially, so velocity space opens so rapidly that the boundary is unreachable — the content of the statement that velocity space is *complete* as a Riemannian manifold while the Euclidean ball is not. A particle's rapidity can grow without bound while its velocity approaches $c$ asymptotically, and the energy grows as $\cosh\theta_{\mathrm{rap}}$ along the way; the divergence of the energy at $v=c$ is the infinite geodesic distance to the boundary.

In the algebra the light cone is the zero-divisor cone $\langle\tilde{Q}\rangle_{\natural}=0$: the boundary points are exactly the elements the algebra cannot invert, so the ideal points of the geometry are the lightlike elements. The cross-ratio defining the Cayley–Klein distance is built from the two boundary points of the chord, so the distance between two velocities is a cross-ratio taken against *zero divisors*; the two ends of each chord are the two null directions of the two-plane through the origin that carries the chord, so the metric of velocity space is the measure of the velocity circle against the algebra's singular elements. That the ideal points are the singular elements is the algebraic form of the statement that the boundary of the geometry is the boundary of invertibility.

### 7. The two sectors

The velocity hyperboloid is a quadric in $\mathbb{B}_{\Phi}$, the material sector, and the distance $d$ between two velocities is a material quantity, computed from the biquaternion norm $\langle\cdot\rangle_{\natural}$ of two elements of $\mathbb{B}_{\Phi}$. The boost rotor is Hermitian, an element of $\mathbb{B}_{\Psi}$ (the informational sector); the holonomy is $*$-unitary, an element of the rotation group inside $\mathbb{B}_{\Phi}^{0}$; and $\theta_{\mathrm{wgn}}$ is read off the trace of the $*$-unitary part. So the curvature of the boost connection is the one place in the relativity series where a geometric quantity of the material sector — an area — is literally equal to an operator-theoretic quantity of the informational sector — a rotation angle; the two sectors are the two sign patterns of the same form, and Gauss–Bonnet is the bridge between them. Operationally, a transverse loop of boosts imprints on the spin a rotation of that angle, and the entropy it can imprint is $h((1+\cos\theta_{\mathrm{wgn}})/2)$, so the hyperbolic area bounds the information a closed path of frame changes can carry to the spin.

## Object and Reading

The geometry is not imported: velocity space is the quadric $\langle\tilde{V}_{\Phi}\rangle_{\natural}=-c^{2}$ in the material sector, the metric is computed from the biquaternion norm in the algebra's own coordinates, and the Weierstrass parametrisation is the algebra's parametrisation of the quadric. The boundary at infinity is the zero-divisor cone, which the algebra carries as the set of non-invertible elements, so the boundary of the geometry and the boundary of invertibility are the same set. The $c\mapsto ic$ interchange of the spherical and hyperbolic representations is, in the algebra, the interchange of the two real directions of the trace-free subalgebra — the compact rotation directions and the hyperbolic boost directions — a single algebraic fact rather than a formal substitution. What is transcribed rather than supplied is classical: the metric, the Cayley–Klein distance, the velocity-addition law as hyperbolic trigonometry and the identification of the Wigner rotation with the curvature are Varićak's and Sommerfeld's hyperbolic interpretation of relativity, re-expressed here in one algebra.

## What the Article Does Not Claim

- Velocity space is not a spacetime: it is an abstract Riemannian manifold of curvature $-1/c^{2}$ whose points are the velocities of a given spacetime, not the geometry of the space of events.
- The holonomy-area statement is not claimed to be new as hyperbolic geometry: it is the exact form of the companion article's numerical observation, verified numerically rather than proved from the algebra.
- The framework does not derive the metric, the distance, the addition law or the curvature identification; it re-expresses them and adds the sector interpretation of the boundary and the exact area statement.
- The Euclidean area $\tfrac12ab$ is only the leading term, not the enclosed area.

## Five-Sentence Summary

1. The four-velocity normalisation $\langle\tilde{V}_{\Phi}\rangle_{\natural}=-c^{2}$ makes the velocities a three-dimensional quadric in the material sector, and the Weierstrass parametrisation makes the rapidity $\theta_{\mathrm{rap}}=\rho/c$ the geodesic distance from rest.
2. The metric is the Beltrami–Klein metric of curvature $-1/c^{2}$, its geodesics are the straight chords of the ball $\lvert\vec v\rvert<c$, and the distance between two velocities is the relative rapidity.
3. The relative-velocity formula is the hyperbolic law of cosines for the triangle of the three frames, the collinear composition is Einstein's addition law, and the general composition is the spherical-type law exchanged with it by $c\mapsto ic$.
4. The Wigner rotation is the holonomy of the boost connection and its angle is the hyperbolic area of the rapidity triangle, with $\tfrac12ab$ the leading term and $-\tfrac{1}{24}ab(a^{2}+b^{2})$ the correction, matching the recorded drift.
5. The light cone is the boundary at infinity — at infinite geodesic distance, and in the algebra the zero-divisor cone — so the ideal points of the geometry are exactly the elements the algebra cannot invert.

## One-Sentence Version

Velocity space is the hyperbolic three-space of curvature $-1/c^{2}$ whose distance is the rapidity, whose absolute is the zero-divisor cone, and whose curvature is the Wigner rotation of a closed boost loop.

## What This Simplification Omits

- The historical and bibliographic introduction (Varićak, Sommerfeld, Ungar, Rhodes and Semon, Barrett, Borel's epigraph), the list of companion articles, the open questions, and the Summary of Notation and Further Reading.

Kept: the four-velocity with its normalisation and Lorentz factor; the quadric computation in real coordinates and the vertex; the restriction's Riemannian sign with $Q_t=iq'_t$ and the mirror convention; the Weierstrass parametrisation with its identity, the dictionary $\gamma=\cosh$, $\vec v=c\tanh$, $\rho=c\,\mathrm{artanh}(v)=c\theta_{\mathrm{rap}}$, and the hyperbolic-velocity remark; the boost rotor with $\tanh\theta_{\mathrm{rap}}=v_b$; $ds^{2}=d\rho^{2}+c^{2}\sinh^{2}(\rho/c)d\Omega^{2}$; the Beltrami–Klein coordinate reading; the velocity-coordinate metric and the non-flatness statement; all three forms of $\cosh(d/c)$ with their derivations and the reversed Cauchy inequality; the cross-ratio distance with the absolute; the hyperbolic law of cosines and the explicit $v_{\mathrm{rel}}$; the triangle reading; the collinear law with the paravector product; the spherical-type law with both limits, the $a^{2}b^{2}$ gap and the Wigner factor in the polar decomposition; both numerical checks with all figures ($2.08333$, $1.36379c$, $0.87727c$, $2.38110$, $1.51337$, $1.41421$, $0.09916$); the holonomy proposition with $\pi-(A+B+C)$, $A_{\mathrm{hyp}}/c^{2}$ and $\rho<a+b$; the rapidity-triangle versus image-triangle distinction with $1.3472$, $22.46849^\circ$, $19.11370^\circ$, $\rho=1.36975$; the expansion and the three-row drift table; the Thomas-precession rate with $\vec\omega_{\mathrm{T}}=c\,d\vec\Omega_{\mathrm{T}}/dr'_t$ and the rank-one remark; the infinite distance to the boundary with the $\sinh^{2}$ growth and the energy divergence; the zero-divisor reading with the cross-ratio against singular elements; the two-sector account with $\mathbb{B}_{\Psi}$, $*$-unitarity and $h((1+\cos\theta_{\mathrm{wgn}})/2)$; the supplied-versus-transcribed division; and all four disclaimers.
