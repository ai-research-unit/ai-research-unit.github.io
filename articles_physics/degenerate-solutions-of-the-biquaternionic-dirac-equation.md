# __Degenerate Solutions of the Biquaternionic Dirac Equation__

----> <a href="../articles_physics_simplified/degenerate-solutions-of-the-biquaternionic-dirac-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## Introduction

*The Dirac Equation in Biquaternionic Polar Variables* reads the Dirac equation through the complete polar decomposition of the field, and that decomposition exists exactly on the Regular elements. Its domain is the open set $N\neq0$ and its boundary is the cone $N=0$. This article takes the boundary as its subject. It asks what a solution of the Dirac equation looks like when the norm of the field vanishes at a point, and what the equation has to say about such a field.

Three results organise the answer, and each corrects a guess that comes naturally.

The first is that the equation does not exclude a degenerate field. For a massive plane wave the polarization biquaternion is free: every element of $\mathbb{B}$ is the polarization of exactly one solution, and the pair fixes only the split of that element into its two components. Degeneracy is a condition on the field alone, one complex equation on four complex coefficients, and the equation neither imposes it nor forbids it.

The second is that the degenerate set is the cone, and the cone carries exactly two non-zero sectors, $\Sigma_{01}$ and $\Sigma_{00}$. Each has a component form, a worked example and a reading. The readings are the ones the polar companion gives from the other side: $\Sigma_{01}$ is a ray that keeps a direction and a weight, and $\Sigma_{00}$ is a null direction that keeps neither.

The third is that at $\nu_m=0$ the two lines of the pair decouple, and every non-zero one-sided solution is degenerate. Degeneracy is then not a codimension-two accident but the generic case, which is why a massless field is written as a sum of two one-sided fields: the sum is generically an invertible element, and the interference of the two parts is what carries the norm.

**A warning about letters.** Three different objects are called $L$ and $R$ in the corpus, and one of them cannot be substituted into the pair. The next section separates the three. The separation is not pedantry: the substitution that looks most natural makes both lines of the pair vanish, so a reader who takes it writes an article about the zero field.

The sector the article works on, $\Sigma_{01}$, is the **scaled idempotent** sector: its elements are $\tilde Q=2Q_t\tilde Q_{\mathrm{id}}$, idempotent there and at no other coefficient, at the potency $\alpha^{-1}=1/(2Q_t)$.

## The Equation and the Field

The equation is the chiral pair of *The Free Dirac Equation in Biquaternionic Form*,

$$
\boxed{\;
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\,\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\,\tilde\Xi_{R},
\;}
$$

with $\nu_m=m$ the mass wave number, that is the reciprocal of the Compton wavelength. The field is one element $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ of $\mathbb{B}$. The gradient differentiates with respect to the coordinates $R_{\imath}$ and is an element of the algebra that multiplies on the left; the mass is a central coefficient. No column, no anticommuting array, no separate state space and no idempotent enters the statement.

At $\nu_m=0$ the pair decouples into two one-sided equations,

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=0,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=0 .
$$

**Definition.** A solution is **degenerate** at a point when $N\bigl(\tilde\Xi\bigr)=0$ there. It is degenerate when the condition holds at every point of its domain.

The norm here is the quaternionic norm $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$, the corpus's $\langle\cdot\rangle_{\natural}$, which is the determinant of the matrix model and is multiplicative (*Introduction to the Four Strata of Regularity and Radiality*, §*The Quaternionic Norm*). Its value is $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, and its zero set is the cone $\mathcal N$, of real dimension six inside the algebra's eight, singular at the apex and smooth elsewhere.

Two facts about the cone are used throughout, and both are proved in the companion. On the cone the scalar part decides the spectral type: with $\tilde Q=Q_te_t+\vec Q$ and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, the identity $N=Q_t^{2}+B^{2}$ makes $Q_t\neq0$ equivalent to $B^{2}\neq0$. And on the cone the non-zero elements fall into the two sectors

$$
\Sigma_{01}=\{\tilde Q^{2}=\eta\tilde Q,\ \eta\neq0\},
\qquad
\Sigma_{00}=\{\tilde Q^{2}=0,\ \tilde Q\neq0\},
$$

which are the idempotent multiples and the nilpotents of index two. The scalar $\eta$ is the non-zero eigenvalue, and $\eta=2Q_t$; the companion writes it as a letter of its own, and this article writes $\eta$ so that the letter is not mistaken for the unit speed.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the degenerate stratums are the Peirce corners at the declared axis, and the banner is the axis they cost.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the equation above is an operator array and the mass is the off-diagonal entry that couples the two values. The two degenerate stratums are one corner and one nilpotent, read at the same axis.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Three Things Called L and R

### The Operator Label

The first object is a **membership in the operator algebra**. Left multiplication by an element is a linear map $L(\tilde A)\colon\tilde X\mapsto\tilde A\tilde X$, and the set of all of them is the image $L(\mathbb{B})\subseteq\operatorname{End}_{\mathbb{C}}(\mathbb{B})$. The right multipliers form the image $R(\mathbb{B})$ in the same way. An operator is of the left slot, of the right slot, of both, or of neither, and the four cases are read from the multiplication alone, with no element chosen (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*). **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

This label is not used below. It is named here only so that it is not confused with the other two.

### The Decomposition by a Declared Unit

The second object is a **split of an element**, and it needs one choice. Declare a scalar-free element $u$ with $u^{2}=-e_t$. Then $R_u^{2}=-\mathrm{id}$, so $R_u$ has eigenvalues $\pm i$, and every element splits as

$$
\tilde X=\tilde X_L+\tilde X_R,
\qquad
R_u\tilde X_L=i\tilde X_L,
\qquad
R_u\tilde X_R=-i\tilde X_R,
$$

with each part of complex dimension two. Written out,

$$
\tilde X_L=\tfrac12\bigl(\tilde X-i\tilde Xu\bigr),
\qquad
\tilde X_R=\tfrac12\bigl(\tilde X+i\tilde Xu\bigr).
$$

The idempotent $\tfrac12(e_t+iu)$ is derived from this split and is not its definition. The unit $u$ is a declared frame choice: choose another $u$ and the two halves change, so the split is a reading of the field and not a property of it.

At $u=\vec e_z$ this split is the corpus's **value test**: $\tilde X\vec e_z=-i\tilde X$ is the value $L$ and $\tilde X\vec e_z=+i\tilde X$ is the value $R$. The two units $\pm\vec e_z$ give the same split with the two letters exchanged, so the value test is the split of this section at one declared unit.

### The Pair's Two Components

The third object is the pair's own letters. They name **two components related by a central coefficient**, and no element is declared to state them. The definition is the equation: $\tilde\Xi_{R}$ is the component the gradient acts on in the first line and $\tilde\Xi_{L}$ is the component the conjugate gradient acts on in the second, and $\nu_m$ is the coefficient of the exchange. The parent article argues this at length in §*The Subscript and the Two Parts*, and the argument is one line: a left multiplier keeps the value, since $(\tilde A\tilde X)\vec e_z=\tilde A(\tilde X\vec e_z)$, so no term of the pair moves a value across.

### The Theorem That Separates Them

The third object cannot be the second, and the reason is one associativity step.

*Theorem.* Let $u$ be a scalar-free element with $u^{2}=-e_t$ and let $\tilde\Xi_{L}$ and $\tilde\Xi_{R}$ be definite-value parts under it, that is $R_u\tilde\Xi_{L}=i\tilde\Xi_{L}$ and $R_u\tilde\Xi_{R}=-i\tilde\Xi_{R}$. If $\nu_m\neq0$, then the pair holds only for $\tilde\Xi_{L}=\tilde\Xi_{R}=0$.

*Proof.* Left multiplication keeps a value, because a left multiplier acts before the right multiplier that tests the value: if $\tilde Xu=-i\tilde X$ then $(\tilde A\tilde X)u=\tilde A(\tilde Xu)=-i\tilde A\tilde X$. The gradient is an element and multiplies on the left, so $\tilde\nabla_\Phi\tilde\Xi_{R}$ carries the value $-i$ wherever $\tilde\Xi_{R}$ does. The right side of the first line is $\nu_m\tilde\Xi_{L}$, of value $+i$, and the central coefficient does not move a value. Two definite-value elements of opposite value are equal only if both vanish, so the first line forces both sides to zero and then forces both components to vanish. The same argument applies to the second line, and it holds at each point of the field's domain, with no plane-wave assumption.

**Why the proof is short.** The only fact used is that multiplication on the left cannot change a value. A reader who takes the pair's letters to be definite values has already assumed that the operator acting on a component acts on the left, and the argument then applies to every field and every point, with no further hypothesis. The corpus's letters are not definite values, and that is the whole difference: the two components are related by a central coefficient, not by a sign of a right multiplier.

**The corollary is the useful form.** Inserting the decomposition of §*The Decomposition by a Declared Unit* into the pair returns the zero field, for every $u$ and for either assignment of signs. So the $u$-split is not a parametrisation of the pair's two components; it is a parametrisation of two objects the pair annihilates. The corpus's own proposition gives the other half of the reason: a definite-value element is a zero divisor and has $N=0$, so the two halves would be degenerate at every point of every solution (*The Dirac Equation in Biquaternionic Polar Variables*, §*One Element, Two Parts*).

**A check.** The momentum-space system with the $u$-split substituted becomes four complex equations on the single unknown $\tilde\Xi_{0}$, and its solution space has complex dimension zero. Five candidate splits return the same answer: the value split at $u=\vec e_z$, the three splits by pairs of coefficients, the row split of the matrix model and the column split.

**Where the declared unit does work.** The two-sided form of the same equation, $-(\tilde\nabla_\Phi)^{\natural}F-i\bar F\vec e_zk_m=0$, has a mass term that multiplies on the right and conjugates the coefficient. The conjugation reverses the value, because it sends the central $i$ to $-i$ and leaves the invertibles alone, so the two-sided equation can be split by a definite-value pair where the one-sided pair cannot. That is the structural reason the corpus keeps two forms of the equation and does not identify them.

**What this article uses.** The letters $L$ and $R$ below are the pair's components in the sense of §*The Pair's Two Components*. No unit is declared and no value is tested, except where a counterexample is being exhibited.

## Massive Plane Waves: the Field Is Free and the Split Is Fixed

### The Polarization and the Split

For a plane wave $\tilde\Xi=\tilde\Xi_{0}\exp(i\theta_{\mathrm{pwp}})$ with $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu'_tr'_t$ and $\tilde\Upsilon_{\Phi}=i\nu'_te_t+\vec\nu_\Phi$, the gradient acts as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}$ and its conjugate as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}^{\natural}$. The pair becomes

Here $\theta_{\mathrm{pwp}}$ is the plane-wave angle: it is $\vec\nu_\Phi\cdot\vec r-\omega r'_t$ with a real wave vector and a real frequency, so it is real.

$$
2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L},
\qquad
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R}.
$$

Eliminating one component gives $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,R}=-\nu_m^{2}\tilde\Xi_{0,R}$, so the mass shell is $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$. Write

$$
A=e_t+\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi},
\qquad\text{so that}\qquad
\tilde\Xi_{0}=A\,\tilde\Xi_{0,R}.
$$

*Proposition.* Let the mass shell hold, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$, and let $N(A)\neq0$. Then the solutions of the momentum-space system are exactly the pairs

$$
\tilde\Xi_{0,R}=\tilde X,
\qquad
\tilde\Xi_{0,L}=\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi}\tilde X,
\qquad
\tilde X\in\mathbb{B},
$$

with $\tilde\Xi_{0}=A\tilde X$, and the map $\tilde X\mapsto\tilde\Xi_{0}$ is a bijection.

*Proof.* Since $A-e_t=(i/\nu_m)\tilde\Upsilon_{\Phi}$, the first line reads $2\pi i\tilde\Upsilon_{\Phi}\tilde X=2\pi\nu_m(A-e_t)\tilde X=2\pi\nu_m\bigl(\tilde\Xi_{0}-\tilde X\bigr)=2\pi\nu_m\tilde\Xi_{0,L}$. For the second, $\tilde\Xi_{0,L}=(A-e_t)\tilde X=(i/\nu_m)\tilde\Upsilon_{\Phi}\tilde X$, so

$$
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=i\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi}^{\natural}\tilde\Upsilon_{\Phi}\tilde X=-\frac{1}{2\pi\nu_m}\bigl(-4\pi^{2}\nu_m^{2}\bigr)\tilde X=2\pi\nu_m\tilde X ,
$$

using the mass shell in the form $\tilde\Upsilon_{\Phi}^{\natural}\tilde\Upsilon_{\Phi}=-\nu_m^{2}$. Conversely the first line gives $\tilde\Xi_{0,L}=(i/\nu_m)\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}$ for every solution, so every solution is of the stated form. The parametrisation is by $\tilde X$ alone, and $\tilde\Xi_{0}=A\tilde X$ is a bijection of $\mathbb{B}$ because $A$ is invertible.

**What the proposition says.** Every element of the algebra is the polarization of exactly one massive plane-wave solution. The pair constrains the split completely and the field not at all. The natural guess is the opposite one, that a degenerate polarization is a special solution, and it is wrong for the massive plane wave: the eight real components of $\tilde\Xi_{0}$ are free, and the equation spends its two lines on the two components instead.

### The Norm of the Factor

The factor $A$ decides how degeneracy is transported from a component to the field.

*Proposition.* With $\gamma=\nu'_t/\nu_m$, the norm of the factor is $N(A)=2(1-\gamma)$.

*Proof.* On the mass shell $\lvert\vec\nu_\Phi\rvert^{2}=\nu_t^{\prime\,2}-\nu_m^{2}$. Write $\tilde\Upsilon_{\Phi}=i\nu'_te_t+\vec\nu_\Phi$, so $(i/\nu_m)\tilde\Upsilon_{\Phi}=-(\nu'_t/\nu_m)e_t+i\vec\nu_\Phi/\nu_m$ and $A=(1-\gamma)e_t+i\vec\nu_\Phi/\nu_m$. The norm is the sum of the squares of the four complex coefficients, so $N(A)=(1-\gamma)^{2}-\lvert\vec\nu_\Phi\rvert^{2}/\nu_m^{2}$, and substituting $\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2}(\gamma^{2}-1)$ gives $N(A)=1-2\gamma+\gamma^{2}-\gamma^{2}+1=2(1-\gamma)$.

**The corollary.** Multiplicativity gives

$$
N\bigl(\tilde\Xi_{0}\bigr)=2(1-\gamma)\,N\bigl(\tilde\Xi_{0,R}\bigr),
$$

so a massive plane wave is degenerate exactly when its right component is degenerate, and, since $\gamma\neq1$, exactly when its polarization is a zero divisor. The equation does not select the degenerate solutions and does not forbid them; it transports the cone.

**The count.** The polarization is eight real parameters and the cone is six, so the degenerate polarizations are of real codimension two inside the free field. The momentum contributes three parameters on the mass shell, one for $\lvert\vec\nu_\Phi\rvert$ and two for its direction, so the degenerate massive plane waves form a family of nine real parameters against the eleven of the general plane wave. Degeneracy is not rare and it is not generic; it is the cone, carried along by the momentum.

### The Rest Frame

At $\vec\nu_\Phi=0$ the two branches of the mass shell are $\nu'_t=\pm\nu_m$, and $\gamma=\pm1$. The factor is

$$
A=\bigl(1-\gamma\bigr)e_t=\begin{cases}0, & \nu'_t=+\nu_m,\\[2pt] 2e_t, & \nu'_t=-\nu_m.\end{cases}
$$

On the branch $\nu'_t=+\nu_m$ the factor vanishes, so $\tilde\Xi_{0}=A\tilde\Xi_{0,R}=0$: the single-frequency plane wave has no polarization, although its two components are separately non-zero and opposite, $\tilde\Xi_{0,L}=-\tilde\Xi_{0,R}$. On the other branch the factor is $2e_t$, an invertible element, and the field survives.

This asymmetry belongs to the sign convention of the pair and not to the physics: the polarization is the sum of the two components, and at $+\nu_m$ the two components cancel in that sum. The hypothesis $N(A)\neq0$ of the proposition fails exactly here, and the rest frame is the one momentum at which the map $\tilde X\mapsto\tilde\Xi_{0}$ is not a bijection. The consequence is worth stating once, because it is easy to misread a table of rest-frame solutions: a rest-frame field of this corpus is a superposition of the two branches, one of each sign of the frequency, and no single-frequency rest field of the positive branch exists.

## The stratum $\Sigma_{01}$: a Scaled Projection

### The Condition and Its Form

The first sector is $\Sigma_{01}=\{\tilde\Xi^{2}=\eta\tilde\Xi,\ \eta\neq0\}$. Its spectrum is $\{\eta,0\}$, the two eigenvalues are distinct, and the minimal polynomial $X(X-\eta)$ is squarefree. The element is $\eta$ times a non-trivial idempotent, and the idempotent is $\tilde Q_{\mathrm{id}}=\tilde\Xi/\eta$.

**In components.** With $\vec Z=\vec Q/Q_t$ the element is

$$
\tilde\Xi=Q_t\bigl(e_t+\vec Z\bigr)=2Q_t\,\tilde Q_{\mathrm{id}},
\qquad
\tilde Q_{\mathrm{id}}=\tfrac12\bigl(e_t+\vec Z\bigr),
\qquad
\langle\vec Z\rangle_{\natural}=-1,
$$

where the last condition says that $\vec Z$ is invertible in the $\natural$ norm; in the quaternion square it reads $\vec Z^{2}=e_t$. Written out on the field it is

$$
Q_x^{2}+Q_y^{2}+Q_z^{2}=-Q_t^{2},
\qquad
Q_t\neq0 .
$$

So a member is a scalar part together with a vector part whose Euclidean square is minus the square of the scalar part. The condition is one complex equation in the three complex coefficients of $\vec Z$, which cuts the six real parameters of $\vec Z$ to four and returns the sector's six real parameters once the scalar part is added back.

**In the matrix model.** Under the isomorphism $\mathbb{B}\cong\mathsf M_2(\mathbb{C})$ the norm is the determinant and $2Q_t$ is the trace. The sector is the set of matrices of rank one with non-zero trace: $\det=0$ is the cone, and rank one follows from $\det=0$ and $\tilde\Xi\neq0$. Cayley–Hamilton then reads $M^{2}=(\operatorname{tr}M)M$, which is the sector's identity with $\eta=\operatorname{tr}M=2Q_t$. A rank-one matrix with a non-zero trace is a projection up to scale: it selects a line, scales it by $\eta$, and kills a complementary line. The image of left multiplication by $M$ is the set of elements whose columns lie in the image of $M$, the kernel is the set whose columns lie in the kernel of $M$, and the two are complementary here, because $M^{2}=\eta M$ with $\eta\neq0$ leaves nothing in both.

### The Split of a Degenerate Field in This Sector

Take the momentum of §*Massive Plane Waves* with $2\pi\nu_m=1$ and $2\pi\vec\nu_\Phi=\sqrt3\,\vec u_{\mathrm r}$, where the axis is the particular spatial direction and here the plane wave's own — the propagation direction is the physical datum and the algebra selects none, so it is declared, with the worked example $\vec u_{\mathrm r}=\vec e_z$ — so that $2\pi\nu'_t=2$, $\gamma=2$ and $N(A)=-2$. The inverse factor is

$$
A^{-1}=\tfrac12\bigl(e_t+i\sqrt3\,\vec u_{\mathrm r}\bigr),
$$

and the polarization $\tilde\Xi_{0}=\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec u_{\mathrm r})$ gives

$$
\tilde\Xi_{0,R}=\frac{1+\sqrt3}{4}\bigl(e_t+i\vec u_{\mathrm r}\bigr),
\qquad
\tilde\Xi_{0,L}=\frac{1-\sqrt3}{4}\bigl(e_t+i\vec u_{\mathrm r}\bigr).
$$

Both components are real multiples of the same idempotent, both have vanishing norm, and both are in $\Sigma_{01}$ with the weights $\eta_R=(1+\sqrt3)/2$ and $\eta_L=(1-\sqrt3)/2$. The two lines of the pair hold: the first gives $2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}-2\pi\nu_m\tilde\Xi_{0,L}=0$ and the second gives $2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}-2\pi\nu_m\tilde\Xi_{0,R}=0$, both to machine precision. The field has $N=0$, $\tilde\Xi^{2}=\tilde\Xi$ and $Q_t=\tfrac12$, so it is in $\Sigma_{01}$ with $\eta=1=2Q_t$.

**The parts do not leave the ideal.** The factor $A^{-1}$ multiplies on the left, so both components lie in the left ideal $\mathbb{B}\tilde\Xi_{0}$ generated by the field, which for a $\Sigma_{01}$ element is a minimal left ideal of complex dimension two. The split of a degenerate field mixes no directions that the field did not already carry.

### What Survives and What Does Not

**The word fails and the state does not.** The polar word of the field is $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, and its scale is read from the norm, $N=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ with $\rho_{\mathrm{num}}=\varrho^{2}$. On the cone $N=0$, so $\varrho=0$ and the word has no value. What survives is the pair's own data: the idempotent $\tilde Q_{\mathrm{id}}$ and the weight $\eta$. The idempotent carries a direction and the weight carries a complex number, and neither is read by the word.

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

**The two numbers are the trace.** The two numbers that the word would have called amplitude and phase are the modulus and the argument of $\eta$,

$$
\lvert\eta\rvert=2\lvert Q_t\rvert,
\qquad
\arg\eta=\arg Q_t .
$$

The polar companion's density is $\rho_{\mathrm{num}}=\varrho^{2}$, a quadratic object, and its angle is half the argument of the norm. Here the norm is gone and the reading drops to the trace, which is linear. The factor of two that the companion carries in $N=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ has no counterpart, which is the algebraic reason the polar word does not extend to this sector.

### The Physical Interpretation

A non-trivial idempotent is a ray. The Hermitian members of the sector, $\tilde Q_{\mathrm{id}}(\pm\vec u)=\tfrac12(e_t\pm i\vec u)$ with $\vec u$ a real unit vector, are the members with real $Q_t$ and imaginary $\vec Z$, and the corpus reads them as the pure states of the spin direction $\vec u$. A null momentum is one of them up to a weight: for a real unit vector $\vec n$ and a real $\kappa$,

$$
i\kappa\,e_t+\kappa\,\vec n=2i\kappa\,\tilde Q_{\mathrm{id}}(-\vec n),
$$

so the massless momentum itself sits in this sector, with $\kappa$ its wave number and $\alpha=2i\kappa$ the coefficient of the idempotent in it.

The sector keeps a direction and a weight and has no frame. That is what makes it the sector of a ray and not of a transformation: the idempotent says which plane survives and the weight says how much and with what phase, and neither says how the field is moving. A moving field of this sector has its frame in the momentum, and the momentum's frame is the factor $A$ that the proposition of §*The Norm of the Factor* shows to be blind to degeneracy.

## The stratum $\Sigma_{00}$: a Nilpotent

### The Condition and Its Form for $\Sigma_{00}$

The second sector is $\Sigma_{00}=\{\tilde\Xi^{2}=0,\ \tilde\Xi\neq0\}$. Its only eigenvalue is $0$, its minimal polynomial is $X^{2}$ off the apex, and it has no spectral decomposition at all: no non-trivial idempotent commutes with a non-zero nilpotent.

**In components.** The scalar part vanishes, so the condition falls on the vector part alone:

$$
\tilde\Xi=\vec Q,
\qquad
\vec Q^{2}=0
\quad\Longleftrightarrow\quad
Q_t=0,
\quad
Q_x^{2}+Q_y^{2}+Q_z^{2}=0 .
$$

Written in real coordinates $\vec Q=\vec\rho+i\vec\rho'$ the two equations are $\lvert\vec\rho\rvert=\lvert\vec\rho'\rvert$ and $\vec\rho\cdot\vec\rho'=0$: two real three-vectors of equal length at right angles, which in the electromagnetic reading are the electric and magnetic parts of a null bivector. The sector has four real parameters, one common length, one direction for the first vector and one angle for the second, and the apex is its only point that is not a nilpotent.

**In the matrix model.** The sector is the set of rank-one matrices with zero trace, and Cayley–Hamilton reads $M^{2}=0$ directly.

### The Split of a Degenerate Field in $\Sigma_{00}$

With the same momentum, the polarization $\tilde\Xi_{0}=\vec e_x+i\vec e_y$ gives

$$
\tilde\Xi_{0,R}=\frac{1+\sqrt3}{2}\bigl(\vec e_x+i\vec e_y\bigr),
\qquad
\tilde\Xi_{0,L}=\frac{1-\sqrt3}{2}\bigl(\vec e_x+i\vec e_y\bigr).
$$

Both components are again real multiples of the field, both are pure, and both square to zero. The field has $Q_t=0$ and $\tilde\Xi^{2}=0$, so it is in $\Sigma_{00}$, and both lines of the pair hold to machine precision.

**A member, checked.** Take $\tilde\Xi=\vec e_x+i\vec e_y$. Then

$$
\tilde\Xi^{2}=-e_t+i\bigl(\vec e_x\vec e_y+\vec e_y\vec e_x\bigr)+i^{2}\vec e_y^{2}=-e_t+0+e_t=0,
$$

the cross terms cancelling because the quaternion units anticommute.

**The image is the kernel.** In the matrix model the image of left multiplication is the set of elements whose columns lie in the image of $\tilde\Xi$, and the kernel is the set whose columns lie in the kernel of $\tilde\Xi$. Both are of complex dimension two, and the image lies inside the kernel because $\tilde\Xi^{2}=0$. The element sends the algebra onto the plane it kills, and a nilpotent of index two is a shift.

### The Physical Interpretation of $\Sigma_{00}$

The element is pure, and a nilpotent is neither Hermitian nor anti-Hermitian, so it lies in neither $\mathbb{B}_\Phi$ nor $\mathbb{B}_\Psi$. A physical four-momentum has a non-zero scalar part, so no momentum is a nilpotent and this sector carries no momentum of its own.

Two physical objects sit here. The first is the null field strength. Write $\tilde F=i\vec V-\vec W$ with $\vec V$ and $\vec W$ the rescaled electric and magnetic vectors, both real and both pure. Then

$$
\tilde F^{2}=\Bigl[\lvert\vec V\rvert^{2}-\lvert\vec W\rvert^{2}+2i\,\vec V\cdot\vec W\Bigr]e_t ,
$$

so the field is a nilpotent exactly when the two real vectors are perpendicular with equal lengths, which is the radiative field with both invariants zero. The second is the complex isotropic model of a null direction, the algebraic form of a direction whose representative erases itself in one composition; a real lightlike displacement has $Q_t=ict\neq0$ and $B^2=\lvert\vec r\rvert^2\neq0$ away from the origin, so it lies in $\Sigma_{01}$ and not here.

The sector has a plane and no weight. Its one complex invariant is the direction of the nilpotent, and a direction is what a null line carries. That is the difference in one sentence: $\Sigma_{01}$ keeps a plane and a complex number, and $\Sigma_{00}$ keeps a plane and no number.

## The Massless Case: Degenerate by Construction

### The One-Sided Fields

At $\nu_m=0$ the pair decouples, and a plane wave reduces each line to a kernel condition,

$$
\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}=0,
\qquad
\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=0 .
$$

A non-zero solution requires $\tilde\Upsilon_{\Phi}$ to be a zero divisor, that is a null element, which is the massless dispersion relation $\nu_t^{\prime\,2}=\vec\nu_\Phi^{2}$. When it holds, each kernel is of complex dimension two.

*Proposition.* Every non-zero solution of either one-sided equation is degenerate.

*Proof.* A non-zero element annihilated by a non-zero element is a zero divisor, and the zero divisors are the elements of vanishing norm. The multiplier here is $\tilde\Upsilon_{\Phi}$ or its conjugate, and it is non-zero by the mass-shell condition $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=0$ combined with $\tilde\Upsilon_{\Phi}\neq0$.

**This is the sharp difference from the massive case.** For $m\neq0$ a degenerate solution is a codimension-two condition on a free polarization. For $m=0$ a one-sided solution is degenerate identically, at every momentum and at every amplitude, and there is no regular one-sided solution at all.

### The Kernel and Its Two Lines

Take $\tilde\Upsilon_{\Phi}=ik\,e_t+k\,\vec e_z$, which is null for every $k$. Its left kernel is spanned by

$$
\vec e_t+i\vec e_z\in\Sigma_{01},
\qquad
\vec e_x+i\vec e_y\in\Sigma_{00},
$$

which is one ray of each sector. A general element of the kernel is a combination $a(e_t+i\vec u_{\mathrm r})+b(\vec e_x+i\vec e_y)$, and $Q_t=a$, so the sector is decided by the coefficient of the first line: the kernel is $\Sigma_{01}$ off one complex line and $\Sigma_{00}$ on it. The whole kernel lies on the cone, and the cone's two sectors meet inside it as two of its lines.

The kernel is a right ideal of complex dimension two, since $\tilde\Upsilon_{\Phi}(\tilde X\tilde A)=(\tilde\Upsilon_{\Phi}\tilde X)\tilde A$ for every $\tilde A$, and in the matrix model it is a column. A one-sided massless field is therefore a point of a fixed column, and its polarization is a spinor direction and a scale.

### The Two-Sided Massless Field

A massless field of the corpus's pair carries both components, one from each kernel, and the sum is generically an invertible element. Take the component $\vec e_y-i\vec e_x$ from the kernel of $\tilde\Upsilon_{\Phi}$ and the component $\vec e_y+i\vec e_x$ from the kernel of $\tilde\Upsilon_{\Phi}^{\natural}$. Both have vanishing norm, and their sum is $2\vec e_y$, of norm $4$. Written as a sum of cross terms, $\tilde X_L\tilde X_R^{\natural}=2(e_t+i\vec e_z)$ and $\tilde X_R\tilde X_L^{\natural}=2(e_t-i\vec e_z)$, and the two add to $4e_t$: with both parts on the cone, the whole norm of the sum is the interference of the two parts.

So masslessness does not put the field on the cone. The two parts are degenerate and their sum is not, and the quantity that carries the field's norm is the interference of the two. That is the same cross term the polar companion records as the mass of a sum of two rays seen from the side of the domain.

**The lesson.** *Degenerate solution* means two different things in the two regimes. For $m=0$ it is the definition of a one-sided field. For $m\neq0$ it is a condition on the polarization, of real codimension two, which the equation transports but does not impose.

## The Two Sectors Compared

The two sectors differ at every level, and the table is the whole of the difference.

| | $\Sigma_{01}$ | $\Sigma_{00}$ |
| --- | --- | --- |
| algebraic condition | $\tilde\Xi^{2}=\eta\tilde\Xi$, $\eta\neq0$ | $\tilde\Xi^{2}=0$, $\tilde\Xi\neq0$ |
| trace, $2Q_t$ | $\eta\neq0$ | $0$ |
| spectrum | $\{\eta,0\}$, distinct | $\{0\}$ |
| minimal polynomial | $X(X-\eta)$, squarefree | $X^{2}$ |
| components | $Q_x^{2}+Q_y^{2}+Q_z^{2}=-Q_t^{2}$, $Q_t\neq0$ | $Q_t=0$, $Q_x^{2}+Q_y^{2}+Q_z^{2}=0$ |
| matrix model | rank one, non-zero trace | rank one, zero trace |
| image against kernel of $L_{\tilde\Xi}$ | complementary | equal |
| what survives | a plane and a weight $\eta$ | a plane and no weight |
| real parameters | six | four |
| polar word | absent | absent |
| reading | a ray with a direction and a weight | a null direction with neither |

**One line for each.** $\Sigma_{01}$ is a scaled projection: it selects a plane, scales it, and kills a transversal plane. $\Sigma_{00}$ is a shift: it maps the algebra onto the plane it kills and annihilates its own output.

**Why there is no third.** The two sectors are the two ways for a quadratic to degenerate off the apex: two distinct roots with one of them zero, and a double root at zero. The other two patterns of the four belong to $N\neq0$, where the polar word exists, and the companion treats them. On the cone there is no fifth case, and there is no sector in which the field is degenerate and regular at once.

## What Degeneracy Is Not

**It is not a zero field.** $N=0$ says nothing about the size of the field. The corpus carries three norms, and the definite one is $\langle\tilde Q\rangle_{*}=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}$. For the nilpotent $\vec e_x+i\vec e_y$ it is $2$ while $\langle\tilde Q\rangle_{\natural}=0$. The definite norm measures the size and the $\natural$ norm decides the cone, so a field of the cone has a size and no $\natural$ norm.

**It is not a failure of the equation.** The pair still holds, the current is still the bilinear of the field, and the spin is still a bilinear, because each is an expression in the element and needs no word. What is lost is the reading of the element in the word's eight named coordinates.

**It is not a condition the mass imposes.** For a massive plane wave the polarization is free and degeneracy is a free choice of that polarization. For a massless one-sided field it is forced. The word *degenerate* names the field's position relative to the cone, and the equation's only role is to transport that position.

**It is not a single condition on the four components.** The norm is one complex equation, so it is two real equations on eight real numbers. A reader who looks for a single component vanishing looks in the wrong place: what vanishes is the determinant, and the determinant is a sum of products.

## Summary

The degenerate solutions of the biquaternionic Dirac equation are the solutions whose field has vanishing quaternionic norm, and they are classified by the cone.

For a massive plane wave the polarization biquaternion is free. Every element of the algebra is the polarization of exactly one solution, the pair fixes only the split into its two components, and the factor $A=e_t+(i/\nu_m)\tilde\Upsilon_{\Phi}$ carries the field to its right component with $N(A)=2(1-\gamma)$. The degenerate massive plane waves are therefore exactly the polarizations on the cone, of real codimension two, carried along by a momentum of three parameters.

The cone has two non-zero sectors. $\Sigma_{01}$ is $\tilde\Xi^{2}=\eta\tilde\Xi$ with $\eta\neq0$, a rank-one matrix with non-zero trace, in components $Q_x^{2}+Q_y^{2}+Q_z^{2}=-Q_t^{2}$ at $Q_t\neq0$, of six real parameters; its image and kernel under left multiplication are complementary, and it keeps a plane and a weight. $\Sigma_{00}$ is $\tilde\Xi^{2}=0$ with $\tilde\Xi\neq0$, a rank-one matrix with zero trace, in components an isotropic vector part at $Q_t=0$, of four real parameters; its image equals its kernel, and it keeps a plane and no weight.

The polar word fails on both sectors, because its scale is read from the norm and the norm has vanished. What survives is the trace: the amplitude and the phase of a degenerate field are the modulus and the argument of $\eta=2Q_t$, a linear object where the word's reading was quadratic.

At $\nu_m=0$ the two lines decouple and every non-zero one-sided solution is degenerate, at every momentum and every amplitude. The kernel of a null left multiplier is a right ideal of complex dimension two, and inside it the two sectors appear as two lines, one of each. The sum of one component from each kernel is generically an invertible element, so a massless field with both components is generically regular, and the norm of the sum is the interference of the two parts.

The letters $L$ and $R$ are the pair's two components and are fixed by the equation. They are not a definite-value split: a definite-value pair inserted into the chiral pair forces both components to vanish, for any declared traceless unit and either assignment of signs. That incompatibility is why the two-sided form of the equation, whose mass term conjugates and so reverses the value, is the form in which a definite-value split does work.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ | The Dirac field and the pair's two components |
| $\tilde\Xi_{0}$ | The polarization biquaternion of a plane wave |
| $\nu_m=m$ | Mass wave number; the reciprocal of the Compton wavelength |
| $\tilde\Upsilon_{\Phi}=i\nu'_te_t+\vec\nu_\Phi$ | Wave biquaternion; $2\pi\nu'_t=\omega$ |
| $\gamma=\nu'_t/\nu_m$ | Lorentz factor of the plane wave, on shell |
| $N(\tilde Q)=\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}$ | Quaternionic norm; the determinant of the matrix model; its zero set is the cone |
| $\langle\tilde Q\rangle_{*}=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}$ | Definite Hermitian norm; measures the size, never zero off the apex |
| $Q_t$, $\vec Q$ | Scalar part and vector part of an element |
| $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ | Square of the vector part; $N=Q_t^{2}+B^{2}$ |
| $\mathcal N=\{N=0\}$ | The cone of zero divisors |
| $\Sigma_{01}$, $\Sigma_{00}$ | The two non-zero sectors of the cone |
| $\eta=2Q_t$ | The non-zero eigenvalue of a $\Sigma_{01}$ element; the companion's letter |
| $\tilde Q_{\mathrm{id}}=\tilde\Xi/\eta$ | The idempotent of a $\Sigma_{01}$ element |
| $A=e_t+(i/\nu_m)\tilde\Upsilon_{\Phi}$ | The momentum factor; $\tilde\Xi_{0}=A\tilde\Xi_{0,R}$ |
| $u$, $R_u$ | A declared scalar-free unit with $u^{2}=-e_t$, and its right multiplier |

## Further Reading

- *The Free Dirac Equation in Biquaternionic Form*, for the chiral pair, the one-sided and two-sided forms, and the argument that the pair's letters name two components and not two values. This article takes the equation from there and adds no term to it.
- *The Dirac Equation in Biquaternionic Polar Variables*, for the word whose domain this article leaves, and for the two families of fields on the cone, the parts of definite value and the one-sided plane waves.
- *Relations between the N Norm and the Regular and Radial Strata: The Partition and the Four Regimes*, for the cone, its two strata, its two sectors, and the component forms of $\Sigma_{01}$ and $\Sigma_{00}$ that this article restates.
- *Operator Chirality on the Biquaternion Algebra*, for the operator label, for the decomposition by a declared scalar-free unit, and for the list of objects that are offered as a home for chirality and are not one.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966; second edition Birkhäuser, 2015), for the null fields of the algebra and the reading of a degenerate spinor as a direction without a frame.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge University Press, second edition 2001), for the structure of the zero divisors of a Clifford algebra and the rank-one idempotents that this article's two sectors are.
- Walter Greiner, *Relativistic Quantum Mechanics: Wave Equations* (Springer, 1990), for the massive and massless plane waves, the mass shell, and the two branches of the frequency.
