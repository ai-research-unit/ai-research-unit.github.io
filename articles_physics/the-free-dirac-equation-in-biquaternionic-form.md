# __The Free Dirac Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-free-dirac-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Dirac equation is the relativistic wave equation for spin-$\frac{1}{2}$ particles. It was discovered by Paul Dirac in 1928 as an attempt to reconcile quantum physics with special relativity, and it predicted the existence of antimatter. It is one of the foundational equations of quantum field theory, and it is the equation that governs electrons, quarks, and all fermions.

The Dirac equation is usually written with matrices. In the biquaternion algebra it needs none. The field is an element of $\mathbb{B}$, the operator is an element multiplying it, and the mass is the one coefficient that ties its two components together. The dynamics is the chiral pair

$$
\tilde\nabla_\Phi\tilde\Xi_{R} = 2\pi\nu_m\,\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} = 2\pi\nu_m\,\tilde\Xi_{R} ,
$$

which is the pair of *Operator and Calculus Conventions*. Every derivative in $\tilde\nabla_\Phi$ carries an inverse length, so the coefficient on the right must carry one too, and it is written as the reciprocal of a length:

$$
\nu_m=m.
$$

That wave number is the reciprocal of the Compton wavelength of the field, and it is the only one the article needs. It is defined in *The Three Wavenumbers of a Particle*, in the original Planck units used throughout the corpus, where $c=1$ and a time is a length. Below, the mass coefficient is always written $\nu_m$ and the mass-squared term always $\nu_m^{2}$: the rest energy is $\nu_m$ and the mass shell is $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=-\nu_m^{2}$, so every mass statement is read in this one length. At $m=0$ the pair decouples into the two one-sided equations $\tilde\nabla_\Phi\tilde\Xi_{R}=0$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=0$, one for each value. No matrix, no column and no array enters either line. A frame is declared once, because the value of a part is read by the frame's third direction, and no further choice is made.

**The carrier: this article works on *The Spin-Half Spaces*.** The spin fixes which subspace of $\mathbb{B}$ may hold a solution, and for spin one-half the fixing is sharp. The operator acts by left multiplication, so a carrier must be closed under multiplication on the left by an **arbitrary** element, and the subspaces of an algebra with that property are its left ideals. The minimal ones here are two-dimensional over $\mathbb{C}$, so a spin-half value needs one of them, and the field uses two: each value is the eigenspace $V_\pm=\ker(-iR_{\vec u_{\mathrm r}}\mp 1)$ of the frame's own axis, and the field is their sum, which is the whole algebra as a set: $\tilde\Xi\in\mathbb{B}$, four complex coefficients and eight real, with no constraint beyond the equation it satisfies. The family — the plane, the two values $V_\pm$ and their sum — is [The Spin-Half Spaces](the-spin-half-spaces.html), where the two consequences are also proved: the carrier absorbs an arbitrary coupling, and no non-zero subspace of the material sector is a left ideal, so a spin-half field cannot be confined to it. Nothing about the carrier is derived below.

This article develops the biquaternionic formulation of the free Dirac equation, the equation with no potential attached. The gradient $\tilde\nabla_\Phi$ is the Dirac operator of the algebra: it is first order, it acts by left multiplication, and it squares to the scalar d'Alembertian through its conjugate. The equation is the chiral pair on the two letters of the pair, and each half obeys the Klein–Gordon equation.

The article is organized as follows. First the gradient and the equation are stated, then the algebra and the two components of the pair, the value being read as a rule on elements and not as a space. The **value** is not the operator chirality of *Operator Chirality on the Biquaternion Algebra*: that label is a side of an operator and needs neither an element nor a frame, while the value is read from an element and one declared direction. The solutions of the equation have their own article, *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, and the relation to the Maxwell equation is in *Maxwell's Equations in the Biquaternionic Formulation*; neither is repeated from elsewhere. The algebra discussion follows, and a closing section states which constructions the literature carries beside a Dirac equation and which of them the equation does not need. *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused* prints the older display for the reader who has to compare with it.

The conventions are those of the companion articles: the algebra and its units are those of *Algebra and Element Conventions*, the coordinates, the metric and the frame those of *Frame and Metric Conventions*, and the invertibles and the two writings of the temporal slot those of *Physics Units and Common Elements Conventions*. No formula of theirs is repeated here. One point is this article's own: a squared three-vector such as $\vec v^2$ or $\vec p^2$ is the Euclidean square, not the quaternion square, which is its negative, and the symbol $v$ is kept for particle and frame velocities. The speed of light is one throughout, $c=1$, as in the original Planck units of *Physics Units and Common Elements Conventions*.

## The Gradient and the Equation

### The Units and the Gradient

The units are the coefficient basis of *Algebra and Element Conventions* and the gradient is the operator of *Operator and Calculus Conventions*, §*The Gradient*, written $\tilde\nabla_\Phi$, with the quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ and the central scalar $\Box_\Phi$ of the same file. This article repeats none of the three and derives nothing about them. What it uses is one consequence: the product of the operator and its conjugate is second order and scalar, so the equation below is first order in the field and second order in the wave, and no matrix square is needed anywhere in it.

### The Equation in the Algebra

The dynamics of this article is the **chiral pair**

$$
\boxed{\;
\begin{aligned}
\tilde\nabla_\Phi\tilde\Xi_{R} &= 2\pi\nu_m\,\tilde\Xi_{L},\\[4pt]
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} &= 2\pi\nu_m\,\tilde\Xi_{R},
\end{aligned}
\;}
$$

for a field of mass $m$. The gradient differentiates with respect to the coordinates $R_{\imath}$ and carries the unit of an inverse length, so the term it is equated to carries that unit as well: $m$ alone carries a mass, and $\nu_m$ carries the inverse length. The quotient $1/(2\pi\nu_m)=\frac{1}{2\pi m}$ is the length of one radian of the mass phase. The parameter $\alpha$ of the harmonic amplitude equation is an inverse length in both entries, and it writes them as $\nu_t^{\prime}$ and $\nu_m$. Here $\nu_t^{\prime}=E$ is the energy length.

The field is one element $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ of $\mathbb{B}$, and its two parts are the two components that the subscript names. Each line applies the gradient to one component and equates the result to a multiple of the other: the gradient carries one value into the other, and $\nu_m$ is the coefficient that relates the two. The mass multiplies on the left and is central, so it keeps the value: it relates the two components without moving anything across.

At $m=0$, that is $\nu_m=0$, the pair decouples into two one-sided equations, one for each letter of the pair:

$$
\tilde\nabla_\Phi\tilde\Xi_{R} = 0,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} = 0 .
$$

A field with a single value obeys one of them. The member written $R$, $\tilde\nabla_\Phi\tilde\Xi_{R}=0$, is the one written $\tilde\nabla_\Phi\tilde\Xi=0$ in the massless sections below, and the member written $L$ is its quaternion conjugate. Each member is first order, both are linear in the field, and the mass couples the two parts. Applying $(\tilde\nabla_\Phi)^{\natural}$ to the first member and using the second gives

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_{R} = \Box_\Phi\tilde\Xi_{R} = 2\pi\nu_m\,(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} = \tilde\Xi_{R}\,4\pi^{2}\nu_m^{2},
\qquad\text{that is}\qquad
\left(\Box_\Phi - 4\pi^{2}\nu_m^{2}\right)\tilde\Xi_{R} = 0
$$

the Klein–Gordon operator in this normalization. The same holds for $\tilde\Xi_{L}$. So each part obeys the Klein–Gordon equation. The factorization is the one the algebra supplies; no matrix square is used and no second metric enters.

### The Subscript and the Two Parts

The subscript that names the part, and the two letters $L$ and $R$, are fixed in *Special Element and Peirce Conventions*, §*The Value Convention*; the side that reads it is *Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*. The field of this article is one element that carries both parts, and nothing is introduced to hold them.

A single element of $\mathbb{B}$ carries four complex numbers, which is the count the four-component column of the matrix formulation carries. The difference is not the count but the object: there the four numbers are entries of a column that a matrix multiplies, and here they are the coefficients of one element that the algebra multiplies. No index, no column and no basis enters the statement.

### The Value, and the Side It Is Read From

**The notion is a side, and one basis operator realises it.** The derivative of this article multiplies the field on the left; a right multiplier supplies the other side, and the basis operator $-iR_{\vec e_z}$ is one such operator. That basis operator is an example of the right slot and not the definition of the label (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*). The basis operator is named here and not computed, and its array is printed in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*, where the older display is compared. No other object is introduced to say which part is which.

**The rules of the value.** A product takes the value of its right factor, and left multiplication keeps it. The derivative therefore carries each part into a part of the same value, and nothing that multiplies on the left acts on the value at all.

**The physical interpretation, and the frame it needs.** The two parts are the two components of the fermion field, and at $m=0$ each carries one helicity in the frame whose third direction is the momentum's. The coincidence of value with helicity is derived here and not assumed, because the value test uses the frame's $\vec e_z$ while helicity uses the direction of $\vec\nu_\Phi$, and the two agree only when those directions agree.

**The derivation is two lines.** At $m=0$ the pair decouples, and a plane wave of the $R$ member satisfies $\tilde\nabla_\Phi\tilde\Xi_R=2\pi i\tilde\Upsilon_\Phi\tilde\Xi_R=0$. On the light cone with $\vec\nu_\Phi\parallel\vec e_z$ and $\nu'_t>0$ the wave vector is

$$
\tilde\Upsilon_\Phi=i\nu'_t\,e_t+\nu'_t\,\vec e_z=i\nu'_t\bigl(e_t-i\vec e_z\bigr),
$$

so the massless member says that the frame's axis element annihilates the field, $(e_t-i\vec e_z)\tilde\Xi_R=0$. The annihilator of that left multiplication is the right ideal of the axis, the copy of the value-$L$ space taken from the right: the kernel of the massless member written $R$ is therefore a two-component carrier of the same kind as the value-$L$ space, and it has the same dimension; the side is what differs. The same computation for the other member, whose symbol on the light cone is $\tilde\Upsilon_\Phi^{\natural}=\nu'_t-i\vec\nu_\Phi\cdot\vec e=\nu'_t\bigl(e_t+i\vec e_z\bigr)$, gives $(e_t+i\vec e_z)\tilde\Xi_L=0$ and the mirror of the value-$R$ space.

**The two vocabularies are opposite in this frame, and that is the point.** In the aligned frame the two parts are exactly the two eigenspaces of the value test — that is the whole content of "each carries one helicity" — and the letter of the pair is the other value: the member written $R$ carries value $L$. The letters of the pair name components and were fixed before any axis was chosen; the values are read against a declared triad. The coincidence is a division of the field into two helicity states and not an identification of the two names.

**What the coincidence does not say.** A superposition carries modes of different momenta, so no single $\vec e_z$ is aligned with all of them and the two parts of a general massless field have no definite value. The identification is a statement about one plane wave in one frame. It is used in that form in *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*; in any other frame the value and the helicity are two readings of the one field, and neither defines the other.

**A limit, stated once.** Left multiplication cannot tell the two components apart. A left multiplier keeps every value, so it acts on the two components in the same way, and the two components are two copies of one object. The inequivalence of a left-handed field and its conjugate is a fact about a larger object and not about this algebra, and nothing in this article asserts it. §*The Two Values Are Two Copies of One Element* states the same fact as a module isomorphism and draws its consequence.

**The double cover, stated once.** A left multiplier is an element of the algebra, and the algebra is a double cover of the rotation group it generates: a rotation by $2\pi$ is the identity on the group and $-1$ on the algebra, so $U(2\pi)=-1$ acts on the field and $U(4\pi)=+1$ does not. That sign is a property of the carrier and not of this equation, and it is stated here so that the two-sided nature of the field is on the record wherever a left action on it is written.

**The letters of the pair, and the values the basis operator returns.** The two subscripts of the chiral pair name two components. They are not the two values that the basis operator returns, and the difference is not cosmetic. The basis operator multiplies on the right and the gradient on the left, and a left multiplier and a right multiplier commute, $\tilde a(\tilde X\tilde b)=(\tilde a\tilde X)\tilde b$ by associativity, so left multiplication keeps the value: $\tilde\nabla_\Phi\tilde X$ carries the value of $\tilde X$ for every element $\tilde X$. A pair whose two lines equated a value-$L$ part with a value-$R$ part would therefore have only the zero solution. What the pair does is relate two components by a coefficient, and the coefficient is central.

### The Two Values Are Two Copies of One Element

**The count.** As a left module over itself, $\mathbb B\cong\mathsf M_2(\mathbb C)$ is $\mathbb B=V_+\oplus V_-$, where $V_\pm$ are the $\pm1$ eigenspaces of the axis operator $-iR_{\vec u_{\mathrm r}}$, each of complex dimension two, and the two summands are *isomorphic*: right multiplication by the transverse axis $\vec e_x$ carries $V_+$ onto $V_-$,
$$
\tilde X_+\,\vec e_x=\bigl(\tilde X\vec e_x\bigr)_- ,
$$
and being a right multiplication it commutes with every left multiplier. The two values are therefore two copies of **one** element. What separates them is not the algebra's action on the field but the right multiplication by the declared axis — which is the split itself.

**A chirality is a grading, and every complex grading of this algebra is the grading of a rank-one idempotent.** A $\mathbb Z_2$-grading of $\mathbb B$ is a decomposition $\mathbb B=\mathbb B_0\oplus\mathbb B_1$ with $\mathbb B_i\mathbb B_j\subset\mathbb B_{i+j}$, and its chirality operator is $+1$ on $\mathbb B_0$ and $-1$ on $\mathbb B_1$. Every grading of $\mathsf M_2(\mathbb C)$ *as a complex algebra* is the grading of a rank-one idempotent $P$,
$$
\mathbb B_0=P\mathbb B P\oplus(1-P)\mathbb B(1-P),\qquad
\mathbb B_1=P\mathbb B(1-P)\oplus(1-P)\mathbb B P,
$$
with operator $2R_P-\mathrm{id}$. The rank-one idempotents here are $P=\tfrac12(e_t+i\vec u)$ for a unit $\vec u$, so the gradings are a **two-sphere**, and the one this article uses is
$$
\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z},
$$
the grading of the frame's own axis. That identity is the whole content of "the field has two chiral values": the two eigenspaces of a grading are the object the grading was built from, and the chirality is the side on which that grading multiplies.

**Nothing in the algebra supplies a second one.** The operators on $\mathbb B$ fixed by the algebra's own automorphisms are the projection onto the centre, of rank one, and the projection onto the traceless part, of rank three. There is no frame-free projection of rank two, hence no frame-free split of the field into two halves of two dimensions. What is frame-free is listed once:

| structure | dimensions | frame-free | what it is |
|---|---|---|---|
| side: $L(\mathbb B)$, $R(\mathbb B)$ | $4+4$, sharing the line $\mathbb C\mathrm I$; nine operators in neither | yes | a grading of *operators*, not of the field |
| swap $\sigma:L_aR_b\mapsto L_bR_a$ | $10+6$ | yes | an anti-automorphism of $\mathrm{End}(\mathbb B)$ |
| centre and traceless part | $1+3$ | yes | the two invariant projections |
| quaternionic real form $H=\mathrm{span}_\mathbb R\{e_t,\vec e_x,\vec e_y,\vec e_z\}$ | $4$ real, a subalgebra, and $\mathbb B=H\oplus iH$ is a $\mathbb Z_2$-grading over $\mathbb R$ | yes | the real form; not complex-linear, so it cuts no complex field in two, and it is not the star's sector split |
| the two values $V_\pm$ | $2\oplus2$ | **no**: one per point of a two-sphere | the grading, and the frame it needs |

**What the side gives, and it is the whole of what survives.** The definitions are in §*The Letters Are Not Defined by Idempotents*; what the table adds is the verdict. The side, the swap, the centre and the traceless part, and the real form are all fixed before a frame is chosen, and the gradient uses the first of them: it multiplies on the left, while the mass can be written on the right. That labels *terms* and never cuts the field. What the side does not give is a left-handed field: the two sides meet only on the central scalars, $L_a=R_a$ exactly when $a\in\mathbb C$.

**Where a frame-free grading does exist, and why not here.** In $\mathrm{Cl}_{1,3}$ the fifth element is the volume element, the product of the four generators up to the scalar that the convention fixes, and in either normalisation it anticommutes with the four vectors and therefore commutes with the whole even part. What matters here is the consequence: it is a **central** element of $\mathrm{Cl}_{\mathrm{even},1,3}$, and its square is a scalar, so the two elements $\tfrac12(1\pm\omega)$, with $\omega$ the volume element, are central idempotents that split that algebra into two simple algebras of four real dimensions each. That split is canonical and frame-free, and it is what a grading is. In $\mathbb B$ the corresponding product is the three-dimensional volume element $\vec e_x\vec e_y\vec e_z=-e_t$, which is central and therefore splits nothing. The difference is the carrier: $\mathbb B=\mathbb C\otimes\mathbb H\cong\operatorname{End}(W)$ is the algebra of one Weyl copy, while the Dirac spinor space is $W\oplus W^{\ast}$. $\operatorname{End}(W)=W\otimes W^{\ast}$ acquires such a split only when a vector of $W$ is chosen, and a vector of $W$ up to scale is a point of the projective line — that is, the axis.

**What it costs.** A frame-free left-handed field does not exist in $\mathbb B$. What exists is helicity in a declared frame, which is the coincidence of §*The Value, and the Side It Is Read From*, and the side of the operators, which is the statement above. A theory that needs the former must take the Dirac carrier $W\oplus W^{\ast}$ or move to $\mathrm{Cl}_{1,3}$, where the two values are subalgebras rather than two independent complex fields.

### The Value Is a Rule

**The reading.** The value of an element is fixed by one multiplication, applied to the element itself:
$$
\tilde X\vec e_z=-i\tilde X\ \Longrightarrow\ \tilde X\text{ carries the value }L,
\qquad
\tilde X\vec e_z=+i\tilde X\ \Longrightarrow\ \tilde X\text{ carries the value }R .
$$
The test is made on the coefficients of the element and returns a letter. Two values, and an element that is neither is the sum of one part of each. Nothing is chosen in order to make the test: the frame supplies $\vec e_z$, and the element supplies the answer.

**The calculus.** Three rules follow from that line, and they are the whole of the arithmetic the equation needs. A product takes the value of its right factor, since $(\tilde X\tilde Y)\vec e_z=\tilde X(\tilde Y\vec e_z)$. Left multiplication keeps the value, because it acts before the test is applied. Right multiplication keeps the value for $e_t$, for $\vec e_z$ and for a central scalar, reverses it for $\vec e_x$ and for $\vec e_y$, and returns no value at all for a general element, in which the keeping and the reversing parts arrive together. Each case is one line of multiplication of invertibles, and none of them expands the element.

**The equation read with them.** The gradient is an element and multiplies on the left, so it keeps the value of whatever it meets; a central scalar is a left multiplier as well and keeps the value too; no term of the chiral pair of §*The Biquaternionic Dirac Equation* moves a value across. The pair's two letters therefore name two components and not two values: two components of definite value, one of each, would satisfy both lines only by vanishing. What the pair does is exchange its components, each line applying the gradient to one and equating the result to a multiple of the other, and $\nu_m$ is the coefficient of that exchange. Two operations do reverse a value, and only two. The first is a right multiplication by an element of the plane of $\vec e_x$ and $\vec e_y$, which reverses the value. The second is the coefficient conjugation, which reverses it because it sends the central $i$ to $-i$ and leaves the invertibles alone. No left multiplication and no central scalar can cross, so in the pair of the Introduction the mass is the coefficient that relates the two components and not a crossing operation; where a letter is carried across, the term that does it is the two-sided mass term, with its bar and its right multiplier.

**What the reading does not use.** No column, no basis, no frame beyond the one already declared, no ideal, no idempotent, no projector and no state space. The field is the element that is tested, the value is the letter returned, and the three rules are read from the multiplication of the algebra.

## The Algebra and the Gradient

### The Gradient Is an Element

The gradient is an element of $\mathbb{B}$, and an element acts on the algebra by multiplication. Nothing about that action needs a basis: the equation says what the gradient does to the field, and the answer is another element. A basis enters only when numbers are wanted, and then the choice of basis is a coordinate choice that changes nothing in the operator — two bases give two lists of numbers for one action. The equation of this article is written in neither.

The place where a basis does make a difference is the diagonal. An operator is diagonal in a basis when each basis element is carried into a multiple of itself. Of the sixteen basis operators $L_{e_{\imath}}R_{e_{\jmath}}$ of the coefficient basis exactly four are diagonal, the four with $\mu=\jmath$. The three spatial basis operators $L_{e_k}R_{e_k}$ send each basis element to a multiple of itself, $e_{\jmath}\mapsto\pm e_{\jmath}$, with the sign $-1$ where $e_{\jmath}$ commutes with $e_{\imath}$ and $+1$ where it anticommutes; that is the eigenvalue $-1$ on $e_t$ and on the basis operator's own unit, and $+1$ on the other two. The fourth, $L_{e_t}R_{e_t}$, is the identity. No other basis operator carries all four basis elements into multiples of themselves. The set is $\{L_{e_k}R_{e_k}\}$, so a permutation of the three spatial units permutes the last three members of the set and leaves the set unchanged.

The set therefore names no direction. An axis is not a property of the algebra; it is a property of the frame that is declared, and the frame and its metric are fixed in *Frame and Metric Conventions*. This article states the point once, here, and does not use it again: the equation names no unit and no axis, and the five basis operators printed in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused* are printed there for comparison with the older display.

## Relativistic Kinematics in Biquaternionic Form

Before the solutions are written, it is useful to collect the basic relativistic kinematic quantities in biquaternion form. These are the objects that appear in the Dirac equation and its solutions, and they are established physics rewritten in biquaternion notation.

### The Four-Position

The **four-position biquaternion** is

$$
\tilde R_\Phi = i r'_t\, e_t + r_x\, \vec e_x + r_y\, \vec e_y + r_z\, \vec e_z,
$$

with $Q_t=i q'_t$. The scalar part is the complex time coordinate, and the vector part is the ordinary spatial position.

### The Invariant Interval

The invariant interval is the square of the biquaternion displacement:

$$
ds^2 = \langle d\tilde R_\Phi\rangle_{\natural} = d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural} = (i\,dr'_t)^2 + dr_x^2 + dr_y^2 + dr_z^2 = -d{r'_{t}}^2 +dr_x^2+dr_y^2+dr_z^2.
$$

This is the biquaternion form of the Minkowski interval. The Lorentzian sign pattern emerges algebraically from $i^2 = -1$, as discussed in the companion article on the $i r'_t$ convention.

### The Four-Velocity

The **four-velocity biquaternion** is

$$
\tilde{V}_{\Phi} = \gamma(i\, e_t + \vec v),
$$

where $\vec v$ is the ordinary three-velocity of the particle and

$$
\gamma = \frac{1}{\sqrt{1 - \vec v^2}} = \cosh\theta_{\mathrm{rap}},
\qquad
\vec v = \tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}} ,
$$

is the Lorentz factor. The parameter of the boost is the rapidity, $\beta=\lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}}$ and $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$, so the same four-velocity is $\tilde{V}_{\Phi}=i\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$; the speed and the factor are its readings. The four-velocity satisfies the **normalization condition**

$$
\tilde{V}_{\Phi}\tilde{V}_{\Phi}^{\natural} = \gamma^2\big(-1 + \vec v^2\big) = -1.
$$

This is the biquaternion form of the standard relativistic normalization $\sum_{\imath}\varepsilon_{\imath} v_{\imath} v_{\imath} = -1$.

### The Four-Momentum

The **four-momentum biquaternion** is

$$
\tilde{P}_{\Phi} =m\,\tilde{V}_{\Phi} =m\,\gamma\left(i\,e_t + \vec v\right) = iE\, e_t + \vec p_\Phi,
$$

which is $m\tilde{V}_{\Phi}$; here $E =m\,\gamma$ is the relativistic energy and $\vec p =m\,\gamma\,\vec v$ is the relativistic three-momentum. The scalar part of $\tilde{P}_{\Phi}$ is $iE$, and the vector part is $\vec p$.

The four-momentum satisfies the **mass-shell relation**

$$
\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} =m^{2}\,\tilde{V}_{\Phi}\,\tilde{V}_{\Phi}^{\natural} = -m^{2}.
$$

This is the biquaternion form of the standard relativistic energy-momentum relation

$$
E^2 = \vec p^2 +m^{2},
$$

which is obtained by expanding $-m^{2}= -E^2 + \vec p^2$.

### The Four-Acceleration and Four-Force

The **four-acceleration biquaternion** is $\tilde{A}_{\Phi} = d\tilde{V}_{\Phi}/d\tau$, where $\tau$ is the proper time. The **four-force biquaternion** is $\tilde{\mathcal F}_{\Phi,\mathrm{frc}} = d\tilde{P}_{\Phi}/d\tau =m\,\tilde{A}_{\Phi}$. The four-acceleration satisfies $\tilde{A}_{\Phi}\tilde{V}_{\Phi}^{\natural} + \tilde{V}_{\Phi}\tilde{A}_{\Phi}^{\natural} = 0$, which is the biquaternion form of the orthogonality condition $\sum_{\imath}\varepsilon_{\imath} a_{\imath} v_{\imath} = 0$.

### Summary of Relativistic Kinematics

| Quantity | Biquaternion | Constraint |
|---|---|---|
| Four-position | $\tilde R_\Phi = i r'_t\, e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | — |
| Interval | $ds^2 = \langle d\tilde R_\Phi\rangle_{\natural} = d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural}$ | $= -d{r'_{t}}^2 +dr_x^2+dr_y^2+dr_z^2$ |
| Four-velocity | $\tilde{V}_{\Phi} = \gamma(i\, e_t + \vec v)$ | $\tilde{V}_{\Phi}\tilde{V}_{\Phi}^{\natural} = -1$ |
| Four-momentum | $\tilde{P}_{\Phi} =m\,\tilde{V}_{\Phi}$ | $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -m^{2}$ |
| Four-force | $\tilde{\mathcal F}_{\Phi,\mathrm{frc}} = d\tilde{P}_{\Phi}/d\tau$ | — |

These kinematic relations are the biquaternion form of standard relativistic mechanics, and they are the natural setting for the biquaternionic Dirac equation.

## The Biquaternionic Dirac Equation

### Statement

The equation is the chiral pair of *The Equation in the Algebra*. Let $\tilde\Xi$ be a field with values in $\mathbb{B}$, written as a pair of parts $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$, one for each letter of the pair. For a field of mass $m$ the **biquaternionic Dirac equation** is

$$
\boxed{\;
\begin{aligned}
\tilde\nabla_\Phi\tilde\Xi_{R} &= 2\pi\nu_m\,\tilde\Xi_{L},\\[4pt]
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} &= 2\pi\nu_m\,\tilde\Xi_{R}.
\end{aligned}
\;}
$$

It is **linear** in $\tilde\Xi$, and every multiplier in it stands on the left, so the value a line meets on its right is the value it keeps and the two sides of one line carry the same value. A value-$L$ element cannot equal a value-$R$ one, so the two letters of this display name the two factors of the factorisation and not two values; where they are to name the values, the mass is the term that carries the field across, and §*The Massive Case* writes the pair in that form. At $m=0$ it decouples into two one-sided equations,

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=0,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=0,
$$

one for each letter of the pair; a field of a single value obeys one of them. The two lines relate the two letters to each other — the pair is one exchange written twice, not two independent equations — because each line applies the gradient to one part and equates the result to a multiple of the other, and $\nu_m$ is the coefficient of that relation. The mass multiplies on the left, so it keeps the value, and the two lines are equalities of elements, not of matrices. The Klein–Gordon consequence for each part is derived in *The Equation in the Algebra*.

A **single-string form** of the same pair is recorded in *The Chiral Algebra of Biquaternions and the Cyclic Representation of the Dirac Equation*. Writing the wave function in the light-cone coordinates and using that article's outer and inner products, the chiral pair becomes one expression, $F_{-} \odot \bar D + D \otimes F_{+} = im\overset{\curvearrowleft}{F}$, in which the two products carry the two values and the cyclic conjugation $\overset{\curvearrowleft}{\phantom{x}}$ carries the mass term. The equivalence of that expression with the chiral pair is verified row by row there. The pair above remains the definitional home of the biquaternionic Dirac equation; the single-string form is a repackaging in a different product, not a different equation.

### The Massless Case

For a single value the massless equation is one-sided. The member written $R$, $\tilde\nabla_\Phi\tilde\Xi_{R}=0$, is identical in form to the **homogeneous biquaternion Maxwell equation** for the field-strength biquaternion $\tilde{F}$:

$$
\tilde\nabla_\Phi\tilde\Xi_{R} = 0 \quad \text{(the member written }R\text{)}, \qquad \tilde\nabla_\Phi\tilde{F} = 0 \quad \text{(source-free Maxwell)}.
$$

The member written $L$ is the quaternion conjugate, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=0$; it has the same form with $(\tilde\nabla_\Phi)^{\natural}$ in place of $\tilde\nabla_\Phi$. The full massless Dirac field is the pair of the two, not the single equation. The solutions are also the same in form: the kernel of the biquaternionic gradient consists of plane waves, spherical waves, and cylindrical waves (as in the companion article on Maxwell). The **physical interpretation** differs: $\tilde\Xi$ is a fermion field (spin-$\frac{1}{2}$), and $\tilde{F}$ is a boson field (spin-1).

The structural identity of the two equations is the algebraic content of the statement that both fields are read in the same algebra. The difference is not in the operator but in the object it acts on and in the value of the field: the Maxwell field-strength biquaternion lives in the vector part of the algebra, and the Dirac field is a general element carrying a letter of the pair.

### The Massive Case

The massive equation is the chiral pair boxed in *Statement*. The mass term is **linear** in the field and acts between the two parts: it is the biquaternion transcription of the mass term of the matrix Dirac equation, and it is what relates the two components.

The coupling does not come from the left. Left multiplication by any element preserves the value of the field: a product takes the letter of its right factor, and the left multiplier does not touch it (*Matrix Representations Conventions*, §*The Bridge to the $4\times4$ Displays*). So no left multiplication carries one value into the other. Read with its letters as the two values, the pair as printed has **no nonzero solution at all**: the first line would equate a value-$R$ element to a value-$L$ one, and the two halves meet only at zero. Read as a factorisation it is exact — in momentum space the second part is the first multiplied on the left, $\tilde\Xi_{L}=\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi}\tilde\Xi_{R}$, and $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi$ carries the second-order equation — and in that reading the two letters name the two **factors** and not the two values, which is how the mathematical article that supplies the factorisation uses them (*The First Order Root of the Biquaternion d'Alembertian*). What does exchange the two values is a right multiplication by an invertible element $i\vec v$ with $\vec v$ perpendicular to the axis, or the coefficient conjugation, and the side on which it acts is the side of the **mass** and never of the derivative: a left multiplier keeps every value, so a derivative term can carry the field out of its part only by ceasing to be a multiplication by an element (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*; *The Three Levels of the Spin-Half Carrier*, §*The Two Parts Are Exchanged on the Right*). A right multiplication by an invertible element that commutes with the axis — the time unit or the axis unit itself — is a different object again: it acts inside one value, leaves the letter alone, and carries a direction.

**The two letters, in the two readings.** Written with the exchange on the right, the pair reads
$$
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\,\tilde\Xi_{L}\,i\vec v,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\,\tilde\Xi_{R}\,i\vec v,
$$
with $\vec v$ a unit real vector perpendicular to the declared axis. Each line then lands inside one value on both sides, the mass carries the exchange, and the square is unchanged because $(i\vec v)^{2}=+1$: applying $(\tilde\nabla_\Phi)^{\natural}$ to the first line returns $\Box_\Phi\tilde\Xi_{R}=4\pi^{2}\nu_m^{2}\tilde\Xi_{R}$. This is the display in which the letters name the two values, and it is the display the two mathematical articles describe; the pair boxed in §*Statement* is the same equation with the right factor left implicit, and a reader who takes its letters for values finds the two halves meeting at zero.

**A remark on the anti-Hermitian conjugation $\flat$.** The algebra carries, besides the quaternion conjugate and the Hermitian conjugation ${}^{*}$, a further antilinear involution:

$$
\tilde\Xi^{\flat} = -\tilde\Xi^* = -\overline{\tilde\Xi^{\natural}},
$$

the **anti-Hermitian conjugate** $\flat = -{}^{*}$. It is a $\mathbb{C}$-**antilinear** involution, and it is order-reversing with a twist,

$$
\left(\tilde{Q}_2\tilde{Q}_1\right)^\flat = -\,\tilde{Q}_1^\flat\tilde{Q}_2^\flat ,
$$

the sign being the only difference from an ordinary anti-automorphism, and it acts by a sign on the two Hermitian sectors,

$$
\tilde\Xi^{\flat} = +\tilde\Xi\ \ (\tilde\Xi\in\mathbb{B}_{\Phi}), \qquad \tilde\Xi^{\flat} = -\tilde\Xi\ \ (\tilde\Xi\in\mathbb{B}_{\Psi}),
$$

so that the **fixed space of $\flat$ is the anti-Hermitian sector $\mathbb{B}_{\Phi}$**.

The convention is worth a remark, because the more familiar one takes the *Hermitian* part as the real one, and here the *anti*-Hermitian part plays that role. The two differ only by the central factor $i$: anti-Hermitian elements are $i$ times Hermitian ones, and anti-Hermitian generators are the standard choice for the Lie algebra of a $*$-unitary group (in the companion quantum article the Lie algebra of the $*$-unitary group is $\mathbb{B}_{\Phi}$). What is unusual here is not the sign convention as such, but that it is applied to the *field* rather than to the generators: it is $\mathbb{B}_{\Phi}$ that is fixed, and that is what makes $\mathbb{B}_{\Phi}$ the framework's "material" sector (the companion article *Four-Vectors and the Interval* takes $\mathbb{B}_{\Phi}$ as the fixed space of $\flat$).

The map $\flat$ is the algebra's **real structure**, and its shape is that of a charge-conjugation (Majorana) pairing: it relates the field to its own conjugate. It is *not* the mass term. A coupling built on $\flat$ pairs $\tilde\Xi$ with $\tilde\Xi^{\flat}$ rather than relating the two values to each other, and because $\flat$ is antilinear such a coupling is not invariant under the continuous central phase — precisely the two differences between a Majorana-type pairing and an ordinary Dirac mass. The single-field equation $\tilde\nabla_\Phi\tilde\Xi = 2\pi\nu_m\,\tilde\Xi^{\flat}$ is a real-linear equation of that type; it is a different equation from the one studied here, and its central-phase plane waves sit on the *spacelike* locus, not on the physical mass shell. The map $\flat$ is retained in the framework for what it is genuinely for — conjugation, the $\mathbb{B}_{\Psi}/\mathbb{B}_{\Phi}$ split, the trace and bilinear pairings, and the real-form question of Dirac versus Majorana fermions, which the companion articles on chirality, the neutrino, and the CPT theorem develop. In the present article $\flat$ is used only for conjugation, never as the mass.

**The associated Klein–Gordon equation.** Applying $(\tilde\nabla_\Phi)^{\natural}$ to the first member of the pair and substituting the second gives $\Box_\Phi\tilde\Xi_{R}=\tilde\Xi_{R}\,4\pi^{2}\nu_m^{2}$, and likewise for $\tilde\Xi_{L}$. With the $2\pi$ of the gradient restored, each chiral component satisfies

$$
\left(\Box_\Phi - 4\pi^{2}\nu_m^{2}\right)\tilde\Xi_{L,R} = 0 ,
$$

in agreement with the companion article on the Klein–Gordon equation. This is the biquaternion form of the statement that the square of the first-order operator is the Klein–Gordon operator.

## The Solutions and the Correspondence Elsewhere

**The solutions.** The plane waves, the massless and the massive kernel conditions, the spherical and cylindrical solutions, and the field read as the gradient of a scalar potential are developed in *Explicit Solutions of the Biquaternionic Dirac Equation*, together with the shifted gradient, the completion, the nullness of the elementary field and the constrained redundancy of the potential.

**The correspondence.** The Maxwell correspondence, the static-medium dictionary, the mass-shell condition and the Lanczos feedback reading are developed in *Maxwell's Equations in the Biquaternionic Formulation*.

## The Dirac Equation and the Biquaternion Algebra

### Why the Algebra and Not an Array

The Dirac equation is usually carried by four arrays that anticommute in pairs and act on a column. The same anticommutation holds inside $\mathbb{B}$, and over the reals the biquaternion algebra is the even part of the Clifford algebra those four real arrays generate,

$$
\mathrm{Cl}_{1,3}(\mathbb{R})_{\mathrm{even}}\cong\mathrm{Cl}_{3,0}(\mathbb{R})\cong M_2(\mathbb{C})\cong\mathbb{B},
$$

all four of real dimension eight, so the equation can be carried by $\mathbb{B}$ directly.

**The identity is a statement about the real form and not about the complexification.** Complexifying the generators gives $\mathrm{Cl}_{1,3}(\mathbb{C})\cong M_4(\mathbb{C})$, whose even part is $M_2(\mathbb{C})\oplus M_2(\mathbb{C})$, of complex dimension eight. That is the complexification of $\mathbb{B}$ and not $\mathbb{B}$ itself: $\mathbb{B}$ is a real form of it, the subalgebra fixed by a conjugation that exchanges the two summands — which is why "the even part" is the right description in one frame and the wrong one in the other. The doubling is where the two chiral summands appear, and it is a property of the complex display; the carrier of this article is one of them.

The advantage is that the algebra is the object and the array is a display of it. A biquaternion has four complex coefficients and the equation is one element acting on one element; the array needs a frame, a labelling of rows by the values and of columns by the letters of the units, and every identity is then a statement about one display. The corpus writes the element and prints the array only where a comparison wants it.

The price is a boundary case. A biquaternion acts on itself by left multiplication, so the field is a general element rather than a column, and the mass is a pairing of the two parts rather than an entry of a matrix; both are available in the algebra, and neither needs an extra object to hold the four numbers. What the array does better is bookkeeping: four rows make the four coefficients visible one by one, and a reader who is counting degrees of freedom will reach for it. That is why *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused* keeps the arrays, as a check on the algebra and not as its definition.

### What the Biquaternion Formulation Adds

The biquaternion formulation adds three things:

**1. A unified algebraic framework for Maxwell and Dirac.** The two equations are one operator acting in one algebra, and the two fields are two objects of that algebra. Nothing has to be added to pass from one to the other.

**2. A compact notation for the value.** The value is a letter, $L$ or $R$. No index is written: the field is one element, its two parts are named by the letter of their component, and the mass is the coefficient that relates them.

**3. A natural language for relativistic kinematics.** The four-velocity $\tilde{V}_{\Phi}$, the four-momentum $\tilde{P}_{\Phi}$, and the mass-shell relation $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -m^{2}$ are all natural objects in the biquaternion algebra. The Dirac equation is naturally stated in terms of these objects, and the plane-wave solutions are naturally written in terms of the wave biquaternion $\tilde\Upsilon_{\Phi}=\tilde{P}_{\Phi}$ and the four-position $\tilde R_\Phi$.

### The Mass as a Non-Integrable Phase

A change of variable on the same field makes the mass look like a *phase*. Liu Yu-Fen's observation is that the mass term of the massive Dirac equation can be written as a coupling to a four-vector built from the field itself, so that the massive equation is the massless equation with the ordinary derivative replaced by a derivative along that four-vector and the mass becomes a phase rather than a scalar. The source states the identity in its array form,

$$
2\pi\nu_m\,\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde\Xi = \tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}\bigl(iK_t\,e_t\tilde\Xi \vec e_x + i\sum_{\imath\in\{x,y,z\}} B_{\mathrm{boost},k}\,\vec e_{\imath}\tilde\Xi \vec e_y\bigr),
$$

with $\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}$ the Dirac adjoint, written in the frame basis operator $iR_{\mathrm{axf},\vec e_x}$, and $U_{\mathrm{vec},\imath}$ a unit complex four-vector. The corpus records the display as the source's and does not restate it in basis operators: what the display carries is the shape, a four-vector built from the field and multiplying it from the right, and the shape survives the transcription while the array does not. The phase is **non-integrable**: if $U_{\mathrm{vec},\imath} = \partial/\partial R_{\imath}\,\theta_{\mathrm{cen}}$ were a gradient, the change of variable $\tilde\Xi \mapsto \exp(i\theta_{\mathrm{cen}})\tilde\Xi$ would remove it and the field would be massless; the mass is exactly the statement that $K$ is not a gradient, and the obstruction is the field strength $\partial U_{\mathrm{vec},\imath}/\partial R_{\jmath} - \partial U_{\mathrm{vec},\jmath}/\partial R_{\imath}$.

Here $\theta_{\mathrm{cen}}$ is the central phase: it is the argument of a unit complex number, so it is real.

The on-shell content of the interpretation is verified and simple: for a plane wave of momentum $p_{\imath}$ satisfying the mass shell $N = -m^{2}$, the vector

$$
U_{\mathrm{vec},\imath} = \frac{p_{\imath}}{m}
$$

satisfies $\sum_{\imath}\varepsilon_{\imath} U_{\mathrm{vec},\imath} U_{\mathrm{vec},\imath} = 1$. The momentum per unit mass is a unit vector, and the source reads it as the unit vector that carries the mass term. The condition is this article's own mass shell and not a new one: dividing $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2}$ by $\nu_m^{2}$ gives $-(\nu_t'/\nu_m)^{2}+|\vec\nu_\Phi/\nu_m|^{2}=1$, and the two brackets are $U_{\mathrm{vec},t}=E/m$ and $U_{\mathrm{vec},k}=p_{\imath}/m$, the slots of $\tilde V_\Phi$ for a plane wave. What the source adds is the reading of that unit vector as the carrier of the mass term, and the reading is a statement about the equation of §*The Biquaternionic Dirac Equation* and not about a different one.

This interpretation is the origin of the *triality construction* recorded in the companion articles. The two parts of the field, the vector they combine into, and the unit vector $K$ are the three objects that the order-three map permutes; the mass term is the coupling that the order-three (cubic) form expresses. The reader who wants the construction itself is referred to *The s-Vector Representation of the Dirac Spinor in Biquaternionic Form*, *Triality and the Ding Construction for the Dirac Spinor in Biquaternionic Form*, and *Dual Equivalence of the Dirac and Topologically Massive Connections*. The present article records only the origin: the mass is a unit vector, a non-integrable phase, and it is the object the triality construction is built on.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is the frame's third direction $\vec e_z$ of §*The Value, and the Side It Is Read From*, written $\vec u_{\mathrm r}$ when the direction itself is the subject, and it carries one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ with $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. The axis and the completion are the whole datum, and every number printed below is a reading of the equation already stated above. **This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

### The Oriented Orthonormal Basis

**The display, and where it is set out.** The preferred basis of this article is the oriented orthonormal one: the four coordinates $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ at a free axis, with complex coordinates covering all of $\mathbb{B}$. It is set out once, in *The Dirac Equation in an Oriented Orthonormal Basis*, which also proves that any oriented orthonormal basis does the same work and that the coordinates must be complex; the field and the operator are placed in their two algebras in *The Dirac Field Is in $\mathbb{B}$, Not in $\operatorname{End}(\mathbb{B})$*, which is what makes a display a display of a derived object. Neither is repeated here, and this article prints no array of its own.

**What the display adds, and it adds nothing to the equation.** In those coordinates the free equation of §*The Equation in the Algebra* is the operator array with the dispersion relation $E^{2}=p^{2}+\nu_m^{2}$, and the mass is the off-diagonal entry that couples the two values. That reading is a way of printing the equation stated above; the equation is the one stated above. Every result this article owns is settled in §*The Gradient and the Equation*, before any basis is named, and the residual of the display is the residual of the algebra.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.** The elements are collected here because an outside reader arrives with them and because they are a second display of the same four numbers — not because anything above needs them.

**The four elements.**

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+ i\vec u_{\mathrm r}\bigr),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(-\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t- i\vec u_{\mathrm r}\bigr),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(-\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),
$$

| element | form | square | product |
|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tfrac12(e_t+i\vec u_{\mathrm r})$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $\tfrac12(e_t-i\vec u_{\mathrm r})$ | $\tilde\Pi_{\mathrm{id},--}$ | $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $\tfrac12(\vec u_{\mathrm r1}+i\vec u_{\mathrm r2})$ | $0$ | |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\tfrac12(-\vec u_{\mathrm r1}+i\vec u_{\mathrm r2})$ | $0$ | |

with $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$, which is the sum of the two mixed products and not a fifth entry beside them: four entries and their sum, at residual $0$, and no matrix is printed to check them.

**The ideals and the two spaces.** Right multiplication by the projectors cuts $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, the two minimal left ideals of real dimension $4$, and $\mathbb{B}=S_+\oplus S_-$ is the $2+2$: the two values are the two summands. The plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space of one value; the algebra as a pair of ideals is the bispinor space. The axis alone fixes the projectors, the corners and the split; the orientation bit fixes the two nilpotents, and that is the sense in which this basis costs more than the value test.

**Creation and annihilation.** On $V=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ the pair raises and lowers a single mode, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ is the projector onto the filled state and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}$ the projector onto the empty one, and nilpotence caps the ladder at one particle. The algebra of the module is §*The Consequences* of *The Particular Spatial Direction*; this section states the reading.

**No five-operator display is printed here.** The chirality basis operator of §*The Value, and the Side It Is Read From* is the only place this article names one, and the display itself stays refused, in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The nilpotents, not that display, are the pair that creates and annihilates.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## The Letters Are Not Defined by Idempotents

**The claim to be refuted.** A recurring reading says the letters $L$ and $R$ are defined by choosing an idempotent $\tilde Q_{\mathrm{id}}$, a square root of $e_t$, or another element of the algebra. The claim is false, and it fails twice over. The letters have two uses, the side of an operator and the value of an element, and neither is an idempotent construction. An idempotent exists in the second case, and there it is derived.

**The side is a membership, and nothing is chosen.** Multiplication defines two maps,
$$
L\colon\mathbb{B}\to\operatorname{End}_{\mathbb{C}}(\mathbb{B}),\quad L(a)(\tilde X)=a\tilde X,
\qquad
R\colon\mathbb{B}\to\operatorname{End}_{\mathbb{C}}(\mathbb{B}),\quad R(b)(\tilde X)=\tilde Xb,
$$
and nothing else enters their definition: no basis, no frame, no root, no idempotent, no unit. Both are complex-linear, unital and injective. The label of an operator is its membership in the two images,
$$
A\in L(\mathbb{B})\ \text{(left slot)},\quad
A\in R(\mathbb{B})\ \text{(right slot)},\quad
A\in L(\mathbb{B})\cap R(\mathbb{B})\ \text{(both)},\quad
A\notin L(\mathbb{B})\cup R(\mathbb{B})\ \text{(no single side)} .
$$
This is the operator chirality of *Operator Chirality on the Biquaternion Algebra*, and it takes four values, of which the last is not a subspace at all.

**The two images are four-dimensional and meet in the scalars.** If $L(a)=R(b)$ then $a\tilde X=\tilde Xb$ for every element $\tilde X$; at $\tilde X=e_t$ this gives $a=b$, and the common element then commutes with everything, so it is central. The intersection is therefore the line $\mathbb{C}\,\mathrm I$ and their sum is seven-dimensional, so nine of the sixteen dimensions of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ carry no side.

**The swap.** The structure isomorphism $a\otimes b\mapsto L_aR_b$ carries the flip of the two tensor factors to $\sigma$, with $\sigma(L_aR_b)=L_bR_a$ and so $\sigma(L_a)=R_a$ for every $a$. The swap is an involution, an anti-automorphism, intrinsic and not inner, and it names no element: it is the map that belongs to the definition of the two sides.

**The second exchanger.** The quaternion conjugation exchanges the sides as well, but it moves the parameters,
$$
\natural\,L(a)\,\natural=R\bigl(a^{\natural}\bigr).
$$
Away from the scalars the two maps differ, and that difference is where the phases the corpus computes from a change of side come from. Neither map replaces the other.

**The value uses an invertible element.** The second use of the letters is the split $\tilde X=\tilde X_L+\tilde X_R$, and it does use a chosen element. The element is the frame's third unit $\vec e_z$, a scalar-free unit with $\vec e_z^2=-e_t$, and the letters name the two eigenspaces of the right multiplier,
$$
R_{\vec e_z}\tilde X_L=-i\tilde X_L,\qquad R_{\vec e_z}\tilde X_R=+i\tilde X_R ,
$$
which is the test of §*The Value Is a Rule* written as an eigenvalue problem. No idempotent is chosen here either, and the halves belong to the unit: a different third direction splits the same element differently. What the value costs is the frame, declared once for the whole article; what it does not cost is an idempotent.

**The idempotent is derived, and the direction of the derivation is the point.** With $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ one has $\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$, and right multiplication by $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ returns the two parts, $\tilde X\tilde\Pi_{\mathrm{id},++}=\tilde X_L$ and $\tilde X\tilde\Pi_{\mathrm{id},--}=\tilde X_R$. The idempotent reproduces the split exactly, and it is a polynomial in the unit: the unit is the datum, the idempotent is derived from it. Read as a definition, "the split is made by an idempotent" inverts that order. **A derived idempotent also cuts a subspace**, $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, and that subspace is the carrier of the value; §*The Approaches the Equation Does Not Need* states what the carrier adds to the letter, and [The Spin-Half Spaces](the-spin-half-spaces.html) proves it.

**The category error.** Operator chirality is a membership in a subspace of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, of complex dimension sixteen. An idempotent is an element of $\mathbb{B}$, of complex dimension four. A membership in a subspace of operators cannot be read off a chosen element, and the four cases are fixed before any element is named. The confusion merges the third row of the table below with the first two.

**The instructive case.** The basis operator $-iR_{\vec e_z}$ is a right multiplier, so its label is the right slot; it squares to $\mathrm I$, has trace zero and, its multiplier being scalar-free, the spectrum $\{+1,+1,-1,-1\}$. It behaves like a chirality element because it is an example of a side, and an example is not a definition: an object that has a chirality cannot be what chirality means.

**What the letters are not.**

| Object | Why it is not the label |
| --- | --- |
| a square root of $e_t$ | the label uses no element |
| an idempotent $\tilde Q_{\mathrm{id}}$ | a condition on an element, not on an operator |
| a Peirce decomposition | four lines of $\mathbb{B}$, not four cases on the operator space |
| a Peirce basis | a display; the images exist before one is declared |
| a spectrum $\{+1,+1,-1,-1\}$ | a consequence of a basis operator that was chosen |
| a spinor, an element of a minimal left ideal | a subspace of $\mathbb{B}$ of dimension two; the label lives in the sixteen-dimensional endomorphism algebra |
| a Clifford algebra | it fixes a dimension and an inertia; the images do not |
| a matrix unit of $M_4(\mathbb{C})$ | a display; a basis operator is a sum of four of them |
| $-iR_{\vec e_z}$ | an example of the right slot |

**One display.**

| Notion | Carrier | Chosen element | Idempotent |
| --- | --- | --- | --- |
| the side: $L(\mathbb{B})$, $R(\mathbb{B})$, both, neither | $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, $16$ | no | no |
| the swap $\sigma$ | $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, $16$ | no | no |
| the value, $\tilde X=\tilde X_L+\tilde X_R$ | $\mathbb{B}$, $4$ | yes, the frame's $\vec e_z$ | no; $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ is derived |

**The statement.** As sides, $L$ and $R$ are the two images of the regular representation, fixed by the multiplication. As values, they are the two eigenspaces of the right multiplier by the frame's third unit. Neither is fixed by an idempotent, and the second is not fixed by one even though an idempotent exists that reproduces it. A text that grounds the letters in an idempotent has merged a membership in $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ with a choice of element in $\mathbb{B}$.

**The dimensions are the whole check, and they are exact.** Both images are four-dimensional, because $L$ and $R$ are faithful representations of a four-dimensional algebra; their intersection is the line $\mathbb{C}\,\mathrm I$ of central elements, so the sum has dimension $4+4-1=7$ and the operators outside both images form a line. That line is why a general $L_a+R_b$ is in neither image, and it is why a display that wants both ends at once leaves the one-sided images. The spectrum $\{+1,+1,-1,-1\}$ of $-iR_{\vec e_z}$ follows from the trace: it is an involution, so its eigenvalues are $\pm1$, and its trace is zero, so the multiplicities are equal.

## The Approaches the Equation Does Not Need

**The position.** The equation of this article is one element acting on one element by left multiplication, no term of it moving a value across. Every other object that the literature carries beside a Dirac equation is either a display of that action or a construction that pays a choice the equation does not make. The section states the list once, because the cost of each is not a matter of taste: a construction that adjoins an object also adjoins the choice that selects the object, and the choice is then mistaken for physics.

| Object | What it would supply | Why the equation does not need it |
| --- | --- | --- |
| a column of four numbers | the field as a list | the field is the element itself; a column is the element read in a basis and multiplied from outside |
| four anticommuting arrays | the factors of the operator | the anticommutation is a product of the units of the algebra |
| a separate state space | somewhere for the field to live | the algebra acts on itself by left multiplication, and the field is an element of it |
| a Peirce decomposition | the two parts of the field | the value is a letter returned by a test on the element |
| a chiral projector | one of the two parts | the test returns the value; a projector is derived from the basis operator when one is wanted |
| a Clifford algebra | the sign the mass needs | the sign is the side on which an operator multiplies |
| a second-order equation | the dynamics | it follows from the gradient being an element, with no matrix square |

**No column.** A column needs a basis in order to be written and a matrix in order to be multiplied, and both are displays. The equation says what an element does to an element and the answer is another element; four coefficients appear when numbers are wanted, and they appear as coefficients of the element and not as entries of a column. The arrays printed in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused* are printed there for comparison and are not the equation.

**No anticommuting arrays.** The four arrays of the traditional display anticommute in pairs and multiply a column. In the algebra the same anticommutators are products of invertibles, computed from the multiplication of the frame rather than imposed as relations. The algebra is then free of the two quantities that the arrays carry in from outside, a dimension and an inertia.

**No separate state space, and no space of spinors.** The phrase "the Dirac equation acts on a spinor" survives because a bispinor is a spinor in the older vocabulary, and the field of this article is a bispinor in that sense. What does not survive is the inference drawn from the phrase, that the equation needs a space of spinors to act on. The operator is an element of the algebra, the field is an element of the algebra, and the multiplication is the algebra's own: nothing is adjoined, and nothing has to be.

**The minimal left ideal, derived and kept.** The ideal is not on the list above, because it is not a construction that pays a choice: $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ is a polynomial in the frame's third unit, which the value test of §*The Value Is a Rule* already declares. A derived idempotent costs nothing beyond the frame, so the subspace it cuts is free, and the two subspaces it cuts are the two values written as subspaces:

$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},
\qquad
\tilde X\tilde\Pi_{\mathrm{id},++}=\tilde X_{L,R}\iff\tilde X\in S_+,
,\qquad 
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--},
\qquad
\tilde X\tilde\Pi_{\mathrm{id},--}=\tilde X_{L,R}\iff\tilde X\in S_-,
$$

the second form checked against the value test on two hundred random elements of each value, with no exception. **What the ideal adds to the letter is a closure statement.** The test says which part of an element is which; the ideal says what happens to a part under left multiplication by an *arbitrary* element $\tilde G$, namely $\tilde G(\tilde X\tilde\Pi_{\mathrm{id},++})=(\tilde G\tilde X)\tilde\Pi_{\mathrm{id},++},\quad \tilde G(\tilde X\tilde\Pi_{\mathrm{id},--})=(\tilde G\tilde X)\tilde\Pi_{\mathrm{id},--}$, so the part survives any left multiplier and the carrier absorbs an arbitrary coupling or local transformation. It adds a negative theorem as well: no non-zero subspace of the material sector is a left ideal, so a spin-half field cannot be confined to matter. Both statements are proved in [The Spin-Half Spaces](the-spin-half-spaces.html).

**What is still rejected is the free idempotent and the confined field.** A point of a projective line chosen independently of the frame would be a choice the equation does not make; the idempotent used here is a function of $\vec e_z$, so the choice was made once, when the frame was declared for the value test, and it is not made again. And the field is not confined to one ideal: each value is one ideal and the field is their sum, which is the whole algebra. **So the earlier statement stands as it was written and no longer says what it seemed to say**: the letters are not *defined* by an idempotent — the idempotent is derived from the unit that does define the values — and the derived idempotent is the carrier of each value.

**No Peirce decomposition and no chiral projector.** A Peirce decomposition returns four corners of two idempotents, and a projector onto one part returns a part. Neither is used: the test returns the letter, the letter is the whole of what §*The Value, and the Side It Is Read From* needs, and the mass reverses the letter rather than exchanging two subspaces. A projector can be built from the basis operator whenever a projection is wanted, since the basis operator is an involution, and it is then a derived object.

**No Clifford algebra.** Two algebras must be kept apart before the phrase is used. The carrier is $\mathbb{B}$, of complex dimension four. The operators on it are $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$, of complex dimension sixteen, and the four generators of the frame live in that second algebra: each is a product $L_aR_b$, one left multiplication and one right. The Dirac algebra of the literature is the operator algebra and $\mathbb{B}$ is what it acts on; running the two together is what makes the construction look as though a Clifford algebra were needed for the field to exist. A Clifford algebra is generated by vectors with a stated anticommutator, and it fixes a dimension and an inertia. The frame here is four declared units whose products are computed, and the anticommutation of the three spatial ones is a fact about them and not an axiom. Nothing in the equation is derived from a Clifford relation that the multiplication of the algebra does not already give.

**No second-order equation.** The product of the operator with its quaternion conjugate is the wave operator, $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi$, so each part of the field obeys $\Box_\Phi\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$. That is a consequence, used in §*The Biquaternionic Dirac Equation* to check the pair, and not a starting point: nothing is squared in order to reach the first-order equation, and no matrix square is taken.

**The criterion.** One test separates the two families of approach. If a construction needs an object chosen that the equation does not otherwise use — a basis for a column, a frame for an array, an inertia for a Clifford algebra, a free idempotent for an ideal — then the object belongs to the display and not to the equation, and whatever physics is attached to it is attached to the choice. **The idempotent of the previous paragraph passes the test and a free idempotent fails it**, and the difference between the two is the whole of the distinction: $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ is a function of $\vec e_z$, and the frame is used by the equation. The equation of this article needs the algebra, the field, and the frame that supplies $\vec e_z$ in the test. It needs nothing else.

## Open Questions

1. **The real structure $\flat$ and the electroweak interaction.** The conjugation $\flat = -{}^{*}$, whose fixed space is the anti-Hermitian sector $\mathbb{B}_{\Phi}$ and which is the algebra's real structure, has the shape of a Majorana-type pairing. Does that real structure have a natural interpretation in terms of the electroweak interaction — in particular, does it supply the real form in which the neutrino is distinguished from the charged fermions?

2. **The relation to the Standard Model.** The Standard Model describes fermions in the spinor representation of the Lorentz group. How does the biquaternion framework extend to the full Standard Model, including the connections?

3. **The non-abelian generalization.** The biquaternionic Dirac equation is abelian (the field is a single biquaternion). How does the framework extend to Yang–Mills theory, where the fermion field is a vector in a representation of the symmetry group?

4. **The quantization.** The Dirac equation is the classical equation of motion for a fermion field. How does the biquaternion framework extend to the quantized theory (quantum field theory), and what is the role of the biquaternion structure in the quantized case?

These questions are open.

## Summary

The Dirac equation in biquaternionic form is the chiral pair

$$
\tilde\nabla_\Phi\tilde\Xi_{R} = 2\pi\nu_m\,\tilde\Xi_{L}, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} = 2\pi\nu_m\,\tilde\Xi_{R}
$$

for a field of mass $m$, where $\tilde\nabla_\Phi$ is the biquaternionic gradient, $\tilde\Xi = \tilde\Xi_{L} + \tilde\Xi_{R}$ is one element of $\mathbb{B}$ whose parts are the two components that the subscript names, the coefficient of the mass term is $\nu_m$, the inverse Compton wavelength, and the mass is the central coefficient that relates the two components. At $m=0$ the pair decouples into the two one-sided equations

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=0, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=0,
$$

one for each letter of the pair; the single equation $\tilde\nabla_\Phi\tilde\Xi=0$ is the member written $R$. The letters $L$ and $R$ name the two components of the pair; the value is a separate property of an element, read by the basis operator, the value of a product is the value of its right factor, and left multiplication keeps it. The mass multiplies on the left and is central, so it relates the two components and moves no value across. The value is read by one test on the element, $\tilde X\vec e_z=-i\tilde X$ for $L$ and $\tilde X\vec e_z=+i\tilde X$ for $R$, so no column, no basis, no projector and no space of spinors is needed for the reading, and the ideals enter as carriers and not as definitions; §*The Letters Are Not Defined by Idempotents* states why the letters are fixed without one, and §*The Approaches the Equation Does Not Need* states for each of them what it would supply and why the equation does without it. In the massless limit, in the frame whose third direction is the momentum's, each part carries one helicity, the two parts being the two eigenspaces of the value test there and the letter of the pair being the other value (§*The Value, and the Side It Is Read From*). The member written $R$ has the same form as the source-free biquaternion Maxwell equation, and the member written $L$ is its conjugate. The structural identity is the statement that both fields are read in the same algebra — no matrix, no column and no separate space. Each part satisfies the Klein–Gordon equation $(\Box_\Phi - 4\pi^{2}\nu_m^{2})\tilde\Xi_{L,R} = 0$.

The relativistic kinematic relations are expressed in the same language: the four-velocity $\tilde{V}_{\Phi} = \gamma(i\, e_t + \vec v)$ satisfies $\tilde{V}_{\Phi}\tilde{V}_{\Phi}^{\natural} = -1$, the four-momentum $\tilde{P}_{\Phi} =m\,\tilde{V}_{\Phi}$ satisfies the mass-shell relation $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -m^{2}$, and the four-position $\tilde R_\Phi = i r'_t\, e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ gives the invariant interval $ds^2 = \langle d\tilde R_\Phi\rangle_{\natural} = d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural}$.

**The solutions** are in *Explicit Solutions of the Biquaternionic Dirac Equation*: the massless plane wave with $\tilde\Upsilon_{\Phi}\tilde\Xi_{0} = 0$ and its two-state kernel on the light cone, the massive plane waves with the mass shell $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$, whose two frequency branches and two spin states give the four solutions the field carries, and the completed spherical and cylindrical harmonics.

The dictionary between the massive equation and the static Maxwell medium, the mass shell read as the condition on that correspondence, and the Lanczos feedback reading are in *Maxwell's Equations in the Biquaternionic Formulation*. The potentials are outside this article's scope, which is the free equation: the electric and magnetic ones are the minimal coupling of *The Minimal Coupling in Biquaternionic Form*, and the scalar and pseudoscalar ones are coefficients on the algebra's two central directions, $e_t$ and $i$.

The mass can be written as a non-integrable phase: $U_{\mathrm{vec},\imath} = p_{\imath}/m$ is invertible four-vector on shell, and the mass term is the statement that $K$ is not a gradient. That observation is the origin of the triality construction of the companion articles.

The biquaternion framework provides a compact and unified language for the Maxwell and Dirac equations, but it does not by itself derive the mass term or the electroweak structure. Those require additional physics beyond the algebraic framework.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\tilde{Q}_L$, $\tilde{Q}_R$ | A part of the pair, named by the letter of its component; the value is read from the element by the chirality test, and only the zero element carries both values |
| $L_a$, $R_b$ | The left and right multipliers, $L_a(\tilde X)=a\tilde X$ and $R_b(\tilde X)=\tilde Xb$; the images $L(\mathbb{B})$ and $R(\mathbb{B})$ are what an operator's side is a membership in |
| $\sigma$ | The swap, $\sigma(L_aR_b)=L_bR_a$ and $\sigma(L_a)=R_a$; the flip of the two tensor factors of $a\otimes b\mapsto L_aR_b$, intrinsic, an anti-automorphism, not inner |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ | The idempotents derived from the frame's third unit; right multiplication by them returns the two parts, and they are not what defines the letters |
| $\mathsf{V}_{\mathrm{vol}}$ | The fifth basis operator of the frame, the chirality basis operator; its array is printed in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused* |
| $\vec v$ | Particle three-velocity |
| $\gamma = 1/\sqrt{1 - \vec v^2} = \cosh\theta_{\mathrm{rap}}$ | Lorentz factor, the reading of the rapidity |
| $\theta_{\mathrm{rap}}$, $\beta=\tanh\theta_{\mathrm{rap}}$ | Rapidity; $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$ |
| $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Four-position biquaternion |
| $\tilde{V}_{\Phi} = \gamma(i\,e_t + \vec v)$ | Four-velocity biquaternion |
| $\tilde{P}_{\Phi} =m\,\tilde{V}_{\Phi}$ | Four-momentum biquaternion; the shell is $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=-m^{2}$ |
| $\nu_m=m$ | The mass wave number of the field, the one wave number of the article; $\mathsf{L}^{-1}$, the coefficient of the mass term, and $\nu_m^{2}$ the coefficient of the Klein–Gordon mass term. Its inverse $\lambda_m=1/\nu_m$ is the Compton wavelength; one radian of it is the quotient $1/(2\pi\nu_m)=\frac{1}{2\pi m}$. Defined in *The Three Wavenumbers of a Particle* |
| $\tilde\nabla_\Phi$ | Biquaternionic gradient (Dirac operator), the first-order element of *Operator and Calculus Conventions* |
| $(\tilde\nabla_\Phi)^{\natural}$ | Its quaternion conjugate |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | d'Alembertian, central scalar |
| $\vec\nabla_\Phi = \sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath}$ | The spatial gradient, pure and arrowed, $\vec\nabla_\Phi^2=-\Delta_\Phi$, with real quaternion coefficients on the material sector |
| $\tilde\Xi = \tilde\Xi_{L} + \tilde\Xi_{R}$ | The field: one element of $\mathbb{B}$, one part per letter of the pair |
| $\tilde\Xi^{\flat} = -\tilde\Xi^*$ | Anti-Hermitian conjugate (the algebra's real structure; not the mass term) |
| $\tilde\Upsilon_{\Phi}=\tilde{P}_{\Phi}=i \nu_t^{\prime}e_t+\vec\nu_\Phi$ | Wave biquaternion; $2\pi\nu_t^{\prime}=\omega$ |
| $U_{\mathrm{vec},\imath}$ | Unit complex four-vector carrying the mass term, $2\pi\nu_m\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde\Xi=\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}(iK_t\,e_t\tilde\Xi \vec e_x+i\sum_{\imath\in\{x,y,z\}} B_{\mathrm{boost},k}\,\vec e_{\imath}\tilde\Xi \vec e_y)$; $U_{\mathrm{vec},\imath}=\frac{p_{\imath}}{m}$ on shell, $\sum_{\imath}\varepsilon_{\imath} U_{\mathrm{vec},\imath} U_{\mathrm{vec},\imath}=1$ |
| $iR_{\mathrm{axf},\vec e_x}$ | The timelike basis operator, the Dirac adjoint in the bilinear covariants |
| $m$ | Fermion mass; in the equations of this article it enters only through the length, so a display writes $\nu_m$ and never $m$ |

## Further Reading

- [The Spin-Half Spaces](the-spin-half-spaces.html), for the two minimal left ideals as the carriers of the two values, the exactness of the closure, and the theorem that no subspace of the material sector is a left ideal.
- [Explicit Solutions of the Biquaternionic Dirac Equation](explicit-solutions-of-the-biquaternionic-dirac-equation.html), for the plane waves, the massless and massive kernel conditions, the completed spherical and cylindrical solutions and the field as the gradient of a scalar potential.
- [The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit](the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html), for the pairing, the bilinears, the non-relativistic limit and the massless two-component case.
- *Maxwell's Equations in the Biquaternionic Formulation*, for the identity of form with the Maxwell equation, the mass term, the static-medium dictionary, the mass shell as a condition and the Lanczos feedback reading.
- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html), for the definition of the wave number $\nu_m=m$ and of the two state wave numbers $\nu_{\Phi}$ and $\nu_t^{\prime}$, their values for the electron, the proton and the other particles, and the unit argument that fixes the coefficient of the mass term.
- P. A. M. Dirac, "The quantum theory of the electron," *Proceedings of the Royal Society A* **117** (1928) 610–624, for the original Dirac equation.
- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the foundational treatment of the Dirac equation.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Mechanics* (McGraw-Hill, 1964), for the standard physics treatment.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the historical background on Clifford algebras and the objects the literature calls spinors.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric algebra approach to the Dirac equation.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original formulation of the Dirac equation in geometric algebra.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the spinor formulation of the Dirac equation.
- L. A. Alexeyeva, "Differential algebra of biquaternions. Dirac equation and its generalized solutions," *Progress in Analysis, Proceedings of the 8th Congress of the ISAAC* (Moscow, 2013), pp. 153–161, for the biquaternion formulation of the Dirac equation.
- Liu Yu-Fen, "Triality, Biquaternion and Vector Representation of the Dirac Equation," arXiv:math-ph/0109008 (2001), for the interpretation of the mass term as a coupling $\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}(iK_t\,e_t\tilde\Xi \vec e_x+i\sum_{\imath\in\{x,y,z\}} B_{\mathrm{boost},k}\,\vec e_{\imath}\tilde\Xi \vec e_y)$ to a unit vector, hence as a non-integrable phase; and for the vector representation of the spinor built on it, recorded in the companion *The s-Vector Representation of the Dirac Spinor in Biquaternionic Form*.
- Liu Yu-Fen, "Triality and Dual Equivalence Between Dirac Field and Topologically Massive Gauge Field," arXiv:hep-th/0602275 (2006), for the same interpretation in the order-$\ell$ ding language, and for the parent-action duality recorded in *Dual Equivalence of the Dirac and Topologically Massive Connections*.
