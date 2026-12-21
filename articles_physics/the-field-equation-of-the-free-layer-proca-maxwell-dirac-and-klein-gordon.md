# __The Field Equation of the Free Layer: Proca, Maxwell, Dirac and Klein–Gordon__

----> <a href="../articles_physics_simplified/the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The free density is a sum of four lines, and its variation produces four equations. What are they,
once written in the algebra rather than in indices? What do they share, and what actually distinguishes them? The
second half of the question is the one worth asking, because the index notation makes four unrelated equations where
the algebra makes one operator read on four carriers.

**The answer.**

$$
\boxed{\;
\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\,\tilde A_\Phi,
\qquad
\tilde\nabla_\Phi\tilde F=0,
\qquad
\begin{aligned}
\tilde\nabla_\Phi\tilde\Xi_R&=2\pi\nu_m\,\tilde\Xi_L,\\
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L&=2\pi\nu_m\,\tilde\Xi_R,
\end{aligned}
\qquad
\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi=0\;.\;}
$$

The four are Proca, Maxwell, the Dirac pair and Klein–Gordon. One gradient, one mass wave number, four carriers: a
four-vector of the material sector, a pure vector of the algebra, a general element carrying two components, and the
centre. The mass coefficient is $2\pi\nu_m$ where the gradient is applied once and $4\pi^{2}\nu_m^{2}$ where it is
applied twice, and the second is the square of the first because it is the first applied to itself.

**Where the result sits.** This is the fourth rung of the free layer. [The Density and the
Action](the-density-and-the-action-of-the-free-layer.html) assembles the action and names the four equations; this
article writes them, states the condition each carries, and separates what they share from what they do not. [The
Force-Free Trajectory](the-force-free-trajectory-the-guidance-equation-with-no-connection.html) reads the solutions as
trajectories, and [The Promotion](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html)
quantises them.

**What this article is not, and the boundary it keeps.** The ledger of the four leaves — each one's density, equation,
propagator, row count and parameter count — is [The Free
Components](the-free-components-maxwell-proca-dirac-and-klein-gordon.html), and it is not repeated here. The
derivations are in the four spines: [The Free Proca
Equation](the-free-proca-equation-in-biquaternionic-form.html) derives the massive vector equation from the gradient
and does not quote it; [Maxwell's Equations](maxwells-equations-in-the-biquaternionic-formulation.html) supplies the
massless equation, the field strength and the medium; [The Free Dirac
Equation](the-free-dirac-equation-in-biquaternionic-form.html) derives the chiral pair and the value test; and [The
Free Klein–Gordon Equation](the-free-klein-gordon-equation-in-biquaternionic-form.html) derives the scalar operator,
its two branches and its two defects. This article re-derives none of that. What it does is the thing none of the four
does: it puts the four side by side in one notation and asks what the comparison says.

**What the article does not do.** It adds no source, no vertex and no self-interaction; the equations are linear
because the density is quadratic, and the linearity is exact. It makes no quantum statement: the propagators, the
constraint algebra and the second quantisation belong to the promotion rung.

**Conventions.** The speed of light is one, $c=1$, as in the original Planck units of *Physics Units and Common
Elements Conventions*, so a time and a length carry one dimension and no $c$ appears below. The mass wave number is
$\nu_m=m$, the mass length is $1/(2\pi\nu_m)$, and the rest frequency is $\omega_m=2\pi\nu_m$. A plane wave is fixed by
the wave-number element $\tilde\Upsilon_\Phi=i(\omega/2\pi)e_t+\vec\nu_\Phi\in\mathbb{B}_\Phi$, with
$\omega=2\pi\nu_t'$ and $k_\Phi=2\pi\nu_\Phi=\lvert2\pi\vec\nu_\Phi\rvert$, so that

$$
k^{2}\equiv\omega^{2}-k_\Phi^{2}=4\pi^{2}\bigl(\nu_t'^{2}-\nu_\Phi^{2}\bigr)
$$

is the wave number squared in the units of the algebra. The potential is $\tilde A_\Phi=i\,a'_t\,e_t+\vec A\in \mathbb{B}_\Phi$; the field strength is $\tilde F=i\vec E-\vec B\in\mathbb{B}_V$ with $\vec B=\mu\vec H$; the gradient
is $\tilde\nabla_\Phi$ of *Operator and Calculus Conventions*, with the quaternion conjugate
$(\tilde\nabla_\Phi)^{\natural}$ and $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^{2}/ \partial{r_t'}^{2}$; and $\mathrm{Sc}$ is the scalar part.

## One Operator, Four Carriers

**The grammar.** Every equation above says the same sentence: *the gradient applied to the field is the mass
coefficient times a field of the same kind*. Proca applies it once, to the field strength, and equates the result to
the potential; Maxwell applies it once with the right side zero; Dirac applies it once to each of two components and
equates the result to the other; Klein–Gordon applies it twice. The sentence is one sentence, and the four equations
are four readings of it.

**The one thing the grammar cannot do, and the reason for the two coefficients.** A left multiplication keeps the
value of what it meets — a product takes the value of its right factor, so $(\tilde a\tilde X)\vec e_z=\tilde a(\tilde X\vec e_z)$ (*Matrix Representations Conventions*), and the gradient is a left multiplier. So in a
**first-order** equation nothing written on the left can carry one value into another: a pair whose two letters name
values must put the mass on the right, $\tilde\Xi_L\,i\vec v$, and a pair with a central coefficient on the left has
its letters name components and is a factorisation. Either way the fermion's mass **pairs the two values** — it relates two
components — and it carries one power of $\nu_m$. In the **second-order** equation the operator is central and scalar,
$\Box_\Phi$ multiplies each coefficient and mixes no two, so the mass is a scalar multiple of the identity — diagonal in
every basis, and the word says only that — and no value has to be crossed; it carries $\nu_m^{2}$. Applying the conjugate gradient to the pair is what
converts one into the other,

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\,(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L
=\tilde\Xi_R\,\bigl(2\pi\nu_m\bigr)^{2},
$$

so $4\pi^{2}\nu_m^{2}$ is not a second convention for the same number: it is $(2\pi\nu_m)^{2}$, the coefficient of the
first-order equation squared by the operation that produces the second-order one. The two coefficients are one
parameter, and the order of the equation is what decides which power appears.

**The four carriers, and why the comparison is not free.** The equations do not act on four interchangeable objects.

| equation | carrier | what the carrier is | where it is fixed |
|---|---|---|---|
| Proca | $\tilde A_\Phi\in\mathbb{B}_{\Phi}$ | the four-vector: imaginary scalar and real vector | *The Spin-One Anti-Hermitian Subspace* |
| Maxwell | $\tilde F\in\mathbb{B}_{V}$ | the field strength: complex vector, no scalar | *The Spin-One Anti-Hermitian Subspace* |
| Dirac | $\tilde\Xi\in\mathbb{B}$ | one general element, carrying two components | *The Spin-Half Spaces* |
| Klein–Gordon | $\tilde\Xi\in\mathbb{B}_{C}$ | the centre: one complex number | *The Spin-Zero Centre Subspace* |

The Proca line is a statement about the potential and the Maxwell line about the field strength, which is why the two
are comparable at all: $\tilde F$ is a function of $\tilde A_\Phi$ and of nothing else. The Dirac line is on the whole
algebra and the Klein–Gordon line on the smallest subspace of it, and those two are not comparable in the same way —
the comparison between them is the subject of the section on Klein–Gordon, and its answer is negative.

## Proca: the Equation and the Condition It Carries

**The equation.** For $\tilde A_\Phi\in\mathbb{B}_\Phi$ and

$$
\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr),
$$

the Proca equation is $\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$. The subtraction is what makes the
field strength a pure vector: the conjugate gradient of a four-vector has a scalar part and a vector part, and only the
vector part is $\tilde F$.

**The condition, in three lines.** Apply $(\tilde\nabla_\Phi)^{\natural}$ to the equation and take the scalar part. The
left side is $\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde F\bigr)=\Box_\Phi \mathrm{Sc}(\tilde F)$, which vanishes because $\Box_\Phi$ is central and scalar and $\tilde F$ has no scalar part. The
right side is $4\pi^{2}\nu_m^{2}\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)$. Hence

$$
4\pi^{2}\nu_m^{2}\,S=0,
\qquad
S\equiv\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)=\langle\tilde\nabla_\Phi,\tilde A_\Phi\rangle_{\natural},
$$

and for $\nu_m\neq0$ the Lorenz condition $S=0$ follows from the equation of motion. **This is the whole difference
between a constraint and a choice**, and it is a single scalar component of a single biquaternion product.

**What the condition buys.** With $S=0$ the subtraction in $\tilde F$ is empty, $\tilde F=(\tilde\nabla_\Phi)^{\natural} \tilde A_\Phi$, and the equation becomes

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi=4\pi^{2}\nu_m^{2}\tilde A_\Phi,
\qquad\text{that is}\qquad
\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\tilde A_\Phi=0,
$$

one Klein–Gordon equation per component. Conversely the Klein–Gordon equation together with $S=0$ returns Proca. So the
pair — Klein–Gordon and Lorenz — is equivalent to the one equation, and neither half alone is: Klein–Gordon without
the condition admits four independent components, of which one is not a physical state.

**What the condition is not.** It is not a gauge fixing, and there is no gauge to fix. The mass term is the only term
in the density built from the potential alone, and the local shift

$$
\tilde A_\Phi\longrightarrow\tilde A_\Phi-\tilde\nabla_\Phi\Gamma
$$

leaves $\tilde F$ unchanged, because the vector part of $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\Gamma=\Box_\Phi \Gamma$ vanishes, but it sends the mass term to $4\pi^{2}\nu_m^{2}(\tilde A_\Phi-\tilde\nabla_\Phi\Gamma)$. The
equation is preserved only for constant $\Gamma$, so the shift is not a symmetry and there is no orbit to quotient by.
The Proca field has three states because nothing removes one, not because a condition leaves three behind.

## Maxwell: the Same Equation at Zero Mass, and What Changes

**The equation.** At $\nu_m=0$ the Proca equation is $\tilde\nabla_\Phi\tilde F=0$, the vacuum case of
$\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$. The left side is unchanged and the right side is gone: the mass term was
the only term the potential carried, so deleting it deletes every appearance of $\tilde A_\Phi$ from the equation.

**The same computation, and the opposite conclusion.** The three lines above go through with $\nu_m=0$, and the third
line reads $0=0$. The divergence of the equation is an identity and implies nothing about $S$. The condition is now
**available and not required**, and the difference from Proca is not a matter of emphasis: in one case $S$ is forced
to vanish by the equation, in the other $S$ is free data that the equation does not see.

**Why the freedom is a redundancy and not a fifth state.** The shift above is now a symmetry for every $\Gamma$, since
the mass term that refused it is gone, and it moves the scalar part by exactly the d'Alembertian,

$$
S\longrightarrow S-\Box_\Phi\Gamma .
$$

The shift therefore reaches every value of $S$: any representative can be brought to $S=0$, and the Lorenz condition is
a choice of representative. What the redundancy acts on is the longitudinal direction, and the removal is the same
statement as the freedom: the component that the mass term made physical is now the component a shift can delete.

**The identity of form with the fermion's massless member.** The massless Dirac equation,
$\tilde\nabla_\Phi\tilde\Xi_R=0$, is the same display. The operator is shared and the object is not: $\tilde F$ is a
pure vector, spin one, and $\tilde\Xi_R$ is a general element carrying a value, spin one half. The mass term is what
the Maxwell equation has no slot for, and that is the precise sense in which the two equations are one equation with
two carriers.

## Dirac: the Same Operator on a Field That Carries a Value

**The pair.** For one element $\tilde\Xi=\tilde\Xi_R+\tilde\Xi_L$ the equation is the boxed pair. It is linear in the
field, it exchanges the two letters, and it keeps the value, because each line applies a left multiplication to one
letter and equates the result to a multiple of the other, and a left multiplication keeps the value.

**The letters name components, not values.** This is the point at which the display is most often misread, and the
misreading is fatal: read as values, the first line equates a value-$R$ element with a value-$L$ one, and the two
halves meet only at zero. Read as components, the pair is exact, and in momentum space the second component is the
first multiplied on the left,

$$
\tilde\Xi_L=\frac{i}{2\pi\nu_m}\tilde\Upsilon_\Phi\tilde\Xi_R ,
$$

so the pair is one element's worth of data and the coefficient $\nu_m$ is the exchange rate between the components. What
does exchange two *values* is a right multiplication by $i\vec v$ with $\vec v$ perpendicular to the declared axis, and
that is where the letters name values; the boxed pair leaves that right factor implicit.

**At zero mass the pair decouples, and each member is a Maxwell display.** At $\nu_m=0$ the two lines become
$\tilde\nabla_\Phi\tilde\Xi_R=0$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=0$, one for each component. Each member
is first order, and the member written $R$ is identical in form to the source-free Maxwell equation. The difference is
the object and nothing else.

**The value is the helicity in the aligned frame, and that is derived.** At $\nu_m=0$ a plane wave of the $R$ member
satisfies $\tilde\nabla_\Phi\tilde\Xi_R=2\pi i\tilde\Upsilon_\Phi\tilde\Xi_R=0$. On the light cone with
$\vec\nu_\Phi\parallel\vec e_z$ the wave-number element is proportional to a frame idempotent,
$\tilde\Upsilon_\Phi=2i\nu_t'\tilde\Pi_{\mathrm{id},--}$, so the equation is $\tilde\Pi_{\mathrm{id},--}\tilde\Xi_R=0$,
whose kernel is the right ideal $\tilde\Pi_{\mathrm{id},++}\mathbb{B}$ — a two-component carrier of definite value. The
coincidence of value with helicity is therefore a computation and not an assumption, and it holds for one plane wave in
one frame: a superposition carries modes of different momenta, no single axis is aligned with all of them, and the two
components of a general massless field then have no definite value.

**The square is the scalar equation.** Applying $(\tilde\nabla_\Phi)^{\natural}$ to the first line and substituting the
second gives $\Box_\Phi\tilde\Xi_R=4\pi^{2}\nu_m^{2}\tilde\Xi_R$, and likewise for $\tilde\Xi_L$. Each component obeys
the Klein–Gordon equation, which is the statement that this equation and the last one in the box are the same operator
at one order and at two.

## Klein–Gordon: the Square, and the Carrier That Holds One Number

**The operator is a norm.** $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ is the biquaternion norm of the
gradient element, exactly as $\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^{2}$ is the norm of $\tilde Q$: the
mixed products cancel in pairs, by anticommutation in the two spatial slots and by sign in a mixed slot. This is the
one place where the writing is more than a relabelling, and it is the subject of *What the Algebra Adds* below.

**The carrier is the smallest one, and the equation's reach is the largest.** The spin-zero field's value is one
complex number, $\tilde\Xi=\xi e_t$ with $\xi$ complex, living on the centre $\mathbb{B}_C$. The operator, however, is
central and scalar, so read on a general element it is four decoupled copies,

$$
\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\Xi_{\imath}=0,
\qquad \imath\in\{t,x,y,z\},
$$

which is the theory of four scalar fields and not one. The restriction to the centre costs nothing in the equation and
adds nothing to it; what it costs is the interpretation, and *The Spin-Zero Centre Subspace* prices it.

**Second order means two data, and the doubling is not the sector split.** The operator has no first-order scalar
square root inside the algebra: any factorisation leaves a cross term $4\pi\nu_m\vec\nabla_\Phi$, and removing it would
need an element anticommuting with all three spatial units, which vanishes. The consequence is the conjugate pair:
because $\Box_\Phi$ is real, $\tilde\Xi$ and $\tilde\Xi^{*}$ are independent data and neither is a function of the
other. It is worth separating three operations that are easy to conflate here, because the framework's own vocabulary
invites the conflation. Multiplication by $i$ is central and exchanges the sectors, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$.
Complex conjugation acts on the coefficients and **preserves** each sector. Hermitian conjugation is the map whose
eigenspaces define the sectors in the first place. So the doubling the equation needs is not
$\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$: that split gives two $i$-related copies of one real solution space. What the
second-order structure needs is the Hamiltonian pair (field, rate) or the spinor-module doubling, and both live
elsewhere.

**The density is not a probability.** For a positive-frequency plane wave the conserved density is
$\rho=(\nu_t'/\nu_m)\lvert N\rvert^{2}$, positive; the negative-frequency branch carries the same magnitude with the
opposite sign. The current is conserved, its time component is not positive definite, and the sign follows the branch.
The equation is therefore a field equation and not a one-particle wave equation, and the biquaternion form neither
causes nor removes either defect.

## The Dispersion Relation Is One Relation

**One locus, four ways of naming it.** Every equation in the box is satisfied on shell by the same condition,

$$
k^{2}=4\pi^{2}\nu_m^{2}
\qquad\Longleftrightarrow\qquad
\omega^{2}=k_\Phi^{2}+\omega_m^{2}
\qquad\Longleftrightarrow\qquad
\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2},
$$

the third form being the mass shell as the biquaternion norm of the wave-number element, which is the same object as
the operator of the Klein–Gordon equation evaluated on a plane wave. There is one dispersion relation in this layer
and not four. The Proca symbol is $(k^{2}-4\pi^{2}\nu_m^{2})\delta-k\,k$, with $k\,k$ the rank-one piece along the
wavevector; its determinant is a simple factor $-4\pi^{2}\nu_m^{2}$ times the cube
$(k^{2}-4\pi^{2}\nu_m^{2})^{3}$ (*The Fourier Transform and the Proca Equation*), and its only zero at nonzero $\nu_m$
is the shell. The Dirac pair's two lines compose to the same condition, and the scalar equation is the condition with
nothing else attached.

**The gap is the mass.** At $\vec\nu_\Phi=0$ the relation gives $\omega=\pm2\pi\nu_m$: the rest frequency is the
bottom of the spectrum, and no solution oscillates more slowly. The mass is therefore not a parameter of the
dispersion relation but its value at zero momentum, which is why the same $\nu_m$ sets the range of the static
solution and the size of every deviation from the light cone.

**Two roots, one equation.** Both signs of $\omega$ solve the one equation, and no choice of $\vec\nu_\Phi$ or
$\nu_m$ makes the negative root disappear. The two roots are the two branches, they are not two equations, and the
question of what the negative branch means is a question about the carrier, answered differently by the two
second-order carriers above.

**The approach to the cone is the same parameter as the split's.** With
$\beta=k_\Phi/\omega=1/\sqrt{1+\omega_m^{2}/k_\Phi^{2}}$, the deviation from the light cone is
$1-\beta\simeq\omega_m^{2}/2k_\Phi^{2}$ at large wave number. That $\beta$ is the quantity the massive field strength's
self-dual weights are written in, $1\pm\beta$, and its reciprocal ratio is the Doppler factor of the frame in which the
mode moves: the mass and the wavevector fix the impurity of a massive mode, and nothing else does.

## The Counts, and What Each Count Counts

**The numbers are three, two, four and one, and they are not the same kind of number.** Two of them are dimensions of
a kernel; two are dimensions of a carrier. Reading them as one list is the error the index notation encourages.

**Three, for Proca, and two, for Maxwell, out of one kernel.** The Proca symbol is
$(k^{2}-4\pi^{2}\nu_m^{2})\delta-k\,k$, and its eigenvalues are the cube's and the single one: $k^{2}-4\pi^{2}\nu_m^{2}$
on the three directions with $k\cdot a=0$, and $-4\pi^{2}\nu_m^{2}$ along $k$. On shell the cube vanishes and the single
factor does not, so the equation excludes the direction along $k$ and admits the other three; that exclusion **is** the
Lorenz condition, read on the symbol rather than on the components. At $\nu_m=0$ the single factor vanishes too, and
$a=\lambda k$ becomes a null direction of the symbol for **every** wavevector, not only on shell — which is what gauge
invariance is when it is read on the symbol and not on the Lagrangian. On shell the kernel is three again, but one of
the three is that orbit, so two are physical. **The kernel is three in both cases; the count differs because at zero
mass one of the three is a redundancy and at nonzero mass none is.** That is the exact content of "three = two + one",
and the third is physical exactly when nothing removes it.

**Four, for Dirac, and the split of the four depends on what is being counted.** The carrier is one general element,
four complex coefficients, which is the count of the four-component column of the matrix formulation. On shell the
pair is determined by one member, $\tilde\Xi_L=(i/2\pi\nu_m)\tilde\Upsilon_\Phi\tilde\Xi_R$, so the solution space at
a fixed momentum is that of one element. At $\nu_m=0$ the pair splits into two one-sided members of two coefficients
each — one member per helicity in the aligned frame — and in the particle–antiparticle reading the same four are two
spin states of the particle and two of the antiparticle. Both readings total four and they are different splits: the
massless one is the decoupling of the pair, the other is the spinor-module doubling.

**One, for Klein–Gordon, and the one is complex.** The centre holds one complex number, an amplitude and a phase, so
two real data at each event; and the two frequency branches are two solutions of the one equation, not two components
of one carrier. The count of "degrees of freedom" is one complex, and it does not become two because the equation has
two branches.

**The third state, in the split's terms.** The massive vector's three states are often read as two transverse plus one
that a split should also carry. It should not: the split acts on the field strength and resolves the two circular
directions, and the longitudinal state's field strength is $\vec E\propto\vec u_{\jmath,\Phi}$ with $\vec B=0$, so both
chiral coordinates coincide and neither projector has an image along it. The third state is the potential's scalar
admixture made physical by the mass, its field strength carries the factor $\nu_m^{2}/\omega$, and it lives on
$\mathbb{B}_\Phi$ and not on $\mathbb{B}_V$. The count of three is a count on the potential; the split's two are a
count on the field strength; and that is why the two counts cannot be added. The development is [The Third
Polarization and the Self-Dual
Split](the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html).

## The Limits, as Deletions

**Three kinds of limit, and only two of them are exact.** A limit that sets a coefficient to zero is an exact
reduction of the equation; a limit that truncates an expansion is an approximation with a small parameter, and the
difference matters when the limit is quoted as if it were a theorem.

| limit | from | to | what is deleted | what changes |
|---|---|---|---|---|
| massless | Proca | Maxwell | the mass term | the condition: consequence becomes choice; three becomes two; the shift becomes a symmetry |
| massless | Dirac | two one-sided members | the mass coupling | one element becomes two, one per value |
| non-relativistic | Klein–Gordon | Schrödinger | the $\Omega^{2}$ of the dispersion | the order falls from two to one; the small parameter is $\Omega/(2\nu_m)$ |
| non-relativistic | Dirac | Pauli | the small component | the magnetic moment's operator survives, its coupling does not |
| static | Proca | Yukawa | the time derivatives | the range, $1/(2\pi\nu_m)$ |
| static | Maxwell | Coulomb | the time derivatives | the range, infinite |

**The massless limit of Proca is exact, and the limit of its solutions is not.** The equation at $\nu_m=0$ is the
Maxwell equation, and the density at $\nu_m=0$ is the Maxwell density: the reduction is exact. But a sequence of Proca
solutions does not converge to a Maxwell solution, because the solution spaces have different dimensions — three
against two — and something must happen to the third. The Stueckelberg form says what: the longitudinal mode is carried
by a scalar that decouples as $\nu_m\to0$, so the discontinuity is in the parametrisation and not in the equation.

**The non-relativistic limit is a truncation, and the scalar case states it cleanly.** Dividing out the rest phase
$\exp(-i\theta_{\mathrm{rst}})$ with $\theta_{\mathrm{rst}}=2\pi\nu_m r_t'$ is exact — the mass term cancels against
the second derivative of the phase, and nothing is lost, since the phase has unit modulus. What remains still carries
a second derivative in $r_t'$. The limit proper is the truncation of the excess,
$\Omega=\sqrt{\nu_\Phi^{2}+\nu_m^{2}}-\nu_m=\nu_\Phi^{2}/2\nu_m+\cdots$, and the operator statement follows by
$\nu_\Phi^{2}\to-\Delta_\Phi/(4\pi^{2})$,

$$
i\,\frac{\partial\chi}{\partial r_t'}=-\frac{1}{4\pi\nu_m}\,\Delta_\Phi\chi .
$$

Dropping $\Omega^{2}$ and lowering the order are one operation, because the order of the equation is the degree of its
symbol in the excess.

**The static limits are exact and the mass is their range.** With the time derivatives deleted the Proca equation's
temporal component is $(\Delta_\Phi-4\pi^{2}\nu_m^{2})A_0=0$, whose admissible solution is
$A_0\propto e^{-2\pi\nu_m r}/r$: the range is the mass length $1/(2\pi\nu_m)$ and the exponential is the mass. At
$\nu_m=0$ the same equation is harmonic and the solution is $1/r$. The pair of ranges is the cleanest classical
statement of what a mass term does.

## A Mass Can Be Topological

**Two ways for a mass term to exist, and the difference is the number of derivatives.** A **Proca** mass is second
order and scalar: a term $2\pi^{2}\nu_m^{2}\langle\tilde A_\Phi\rangle_{\natural}$ in the density, one Klein–Gordon
factor in the propagator, and a metric needed to contract the potential with itself. A **topological** mass is first
order: one derivative, one power of $\nu_m$, a Levi-Civita symbol, and no metric — which is why it survives on a
manifold where the Proca term has nothing to contract with.

**The parent is one system and the two masses are two eliminations of it.** Lanczos's pair
$\tilde\nabla_\Phi\tilde Q_1=2\pi\nu_m\tilde Q_2$, $\tilde\nabla_\Phi\tilde Q_2=2\pi\nu_m\tilde Q_1$ is first order,
and its mass is the strength of the feedback: one power of $\nu_m$, one derivative, no metric. Eliminating one of the
two fields returns the second-order equation with $4\pi^{2}\nu_m^{2}$, which is the Proca mass; keeping the pair and
superposing it returns the Dirac equation. The two descriptions carry the same modes, and which one is "the" mass is a
choice of variable rather than a fact about the field.

**The three-dimensional case is the standard illustration, and it is imported.** On a three-dimensional manifold the
first-order mass term is the Chern–Simons term, and Maxwell plus Chern–Simons is the topologically massive connection
of Deser, Jackiw and Templeton: a massive mode with one degree of freedom, of definite helicity. The Proca branch in
the same dimension carries both helicities and two degrees of freedom. The corpus records the contrast and does not
develop the three-dimensional theory; what it takes from it is the structural point, which is dimension-independent:
**the location of the mass in the action — a term in the density or a coefficient in a first-order system — is a
choice of variable, and what the choice leaves behind is the field's degrees of freedom.**

**What the duality does not say.** It does not say the two are the same quantum theory. The measures differ, the
determinants differ in sign, and every quantum statement about either carries that caveat. What it does say is that
the claim "a mass is a term in an action and not a property of a field" is checkable here for the first time in the
layer, and that it survives the check.

## Where the Mass Comes From: the Petiau Closure

**The layer's own answer is that it does not know.** $\nu_m$ is an input of every equation above; the algebra is
scale-free and fixes no value for it, and the standard-model ledger is unchanged by anything in this article. What the
corpus does carry is a line of work in which the mass parameter is treated as a **field** and the equations for it are
**closed on themselves**, and it belongs here because it answers the question the four equations leave open.

**The mass as a field.** Promoting the scalar $\nu_m$ to a biquaternion $\tilde m_{\mathrm{fld}}$ turns Lanczos's pair
into $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2\tilde m_{\mathrm{fld}}^{*}$, $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1\tilde m_{\mathrm{fld}}$, and applying the conjugate gradient gives

$$
\Box_\Phi\tilde Q_1=\tilde Q_1\bigl(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}\bigr),
\qquad
\Box_\Phi\tilde Q_2=\tilde Q_2\bigl(\tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}}\bigr).
$$

The mass is now an operator acting on the field from the right, and the two masses of a doublet are the two
eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$. The kind of biquaternion decides the spectrum:

| $\tilde m_{\mathrm{fld}}$ | eigenvalues | the doublet |
|---|---|---|
| real scalar $s e_t$ | $s^{2},s^{2}$ | degenerate |
| Hermitian idempotent | $1,0$ | split: one massive, one massless |
| singular, $\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}=0$ | $\eta,0$ | always one massless mode |

**The closure.** Petiau's step is to give the mass field an equation of its own, by adding a spin-zero field
$\tilde Q_3$ and writing $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2\tilde Q_3$, $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1\tilde Q_3$, $\tilde\nabla_\Phi\tilde Q_3=\tilde Q_1\tilde Q_2$. Every field on the right is one of the
three, so no external parameter is left — and the price is that the system is nonlinear, with products on the right.
For a constant $\tilde Q_3$ the first two lines are Lanczos's pair exactly, and the third forbids the constancy in the
presence of nontrivial $\tilde Q_1\tilde Q_2$: the closure is a genuine constraint and not a rewriting.

**What the closure produces, and its status.** The solutions are double-periodic rather than trigonometric, built from
elliptic functions with a modulus $k$; at $k=0$ they are de Broglie plane waves and at $k=1$ localised solitons, so
the modulus interpolates the two faces of wave–particle duality. The Hamiltonian is quartic in the proper mass,
$H=C_0\mu^{4}k^{2}$, and the closure quantises the amplitude and $\mu$ — the free parameters of a linear theory become
a discrete set. The status of each statement is kept apart: the reduction to Lanczos is algebra and is checked; the
elliptic waves, the quartic Hamiltonian and the quantisation of $\mu$ are **transcribed** from Petiau through the
review of Gsponer and Hurni and are not re-derived; Barut's leptonic formula and the moduli ratio $7.464$ are
**empirical**, a fit and a numerical resemblance respectively; and no mass value is **derived** from $\mathbb{B}$.

**The honest division.** The algebra supplies the carrier; the quantisation of the mass is a property of a dynamics
the carrier does not determine. That is the sharpest statement the layer can make about its own only parameter, and
it is a negative one. The construction is developed in [The Petiau System and the Quantisation of
Mass](the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form.html).

## What the Algebra Adds and What It Only Relabels

**The relabelling, stated first.** For each equation taken alone the biquaternion form adds no prediction. The
dispersion relation is the textbook one, the counts are the textbook counts, the currents are the textbook currents,
and no measurement distinguishes the two writings. The four spines say so each in its own case, and this article does
not contradict them.

**Five things that are rearranged rather than renamed.**

1. **The operator is a norm.** $\Box_\Phi$ is the biquaternion norm of the gradient, and the mass shell is the same
   norm on the wave-number element. The equation of motion and its on-shell condition are two evaluations of one
   object, and the "mass-shell condition" is therefore not an extra equation imposed from outside.
2. **The constraint is one scalar component.** $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ is a
   single number, and the Lorenz condition is $S=0$. The index-notation derivation is a divergence argument with an
   antisymmetry; here it is the statement that a central scalar operator cannot produce a vector.
3. **The field strength is the vector part of a conjugate gradient.** $\tilde F$ is defined by one subtraction, and
   the self-dual split is a property of the algebra's complex structure acting on $\mathbb{B}_V$. The purity of that
   split is a massless property, and the mass is its measure — a statement that has no compact index form.
4. **One operator, four carriers.** The four equations are one family, and the family has a parent: Lanczos's pair,
   whose descendants are Dirac by superposition, Proca by the reversal-even combination, Maxwell as Proca's massless
   limit, and Klein–Gordon by the scalar restriction. Gürsey's classification is the general statement of the family.
   Index notation writes four unrelated equations; the algebra writes one system and four readings of it.
5. **The bookkeeping of the coefficient is visible.** One power of $\nu_m$ per power of the gradient, so $2\pi\nu_m$
   first order and $4\pi^{2}\nu_m^{2}$ second order, and the passage between them is the application of the conjugate
   gradient. There is no second parameter and no convention to remember.

**Two negative results, which are results.** The second-order scalar equation does **not** organise itself by
$\mathbb{B}_\Psi/\mathbb{B}_\Phi$: the sectors host two $i$-related copies of one real solution space, and the doubling
the equation needs is elsewhere. And the Dirac pair's letters name **components, not values**: a reading that takes
them for values finds only the zero solution, and the value is recovered by a right multiplication that the boxed form
leaves implicit. Both are corrections of a natural first reading, and both are why the article states the carriers in
a table before it states anything else.

## Five Checks

**The coefficient check.** $4\pi^{2}\nu_m^{2}=(2\pi\nu_m)^{2}$, and the left side is what the conjugate gradient
returns from the right side of the first-order pair. Checked by the two-line computation in *One Operator, Four
Carriers*; a discrepancy of $2\pi$ anywhere in the layer is a symptom of mixing the two orders.

**The constraint check.** $4\pi^{2}\nu_m^{2}S=0$ with $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$.
At $\nu_m\neq0$ it forces $S=0$; at $\nu_m=0$ it is vacuous. Both cases are read off the same three lines, and the
difference between "implied" and "chosen" is the value of one coefficient.

**The shell check.** $k^{2}=\omega^{2}-k_\Phi^{2}=4\pi^{2}\nu_m^{2}$, equivalently $\omega^{2}=k_\Phi^{2}+\omega_m^{2}$,
equivalently $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2}$. At $\omega_m=0$ the locus is the light cone; at
$\vec\nu_\Phi=0$ it is the rest frequency. One relation, four namings.

**The carrier check.** $\tilde A_\Phi\in\mathbb{B}_\Phi$ has a scalar and a vector part; $\tilde F\in\mathbb{B}_V$ has
none of the scalar; $\tilde\Xi$ of the Dirac equation ranges over $\mathbb{B}$ and carries two components; the scalar
ranges over $\mathbb{B}_C$ and has one coefficient. Each count in the previous section is a dimension of one of these
four spaces or of a kernel acting on it, and none is a dimension of a different one.

**The limit check.** The massless limits are exact and change a count; the non-relativistic limits are truncations and
change an order; the static limits are exact and change a range. No limit is quoted as exact unless a coefficient is
set to zero.

## Summary

The free layer's four equations are one operator on four carriers. Proca is
$\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$ with $\tilde F$ the vector part of the conjugate gradient,
and its divergence forces the Lorenz condition because the d'Alembertian is central and scalar and cannot produce a
vector; Maxwell is the same equation with the mass term deleted, and the same computation becomes an identity, so the
condition changes from a consequence into a choice of representative; the Dirac pair is the same gradient applied to a
general element and equated, part to part, to the mass coefficient times the other part, the mass pairing the two
values because a left multiplication cannot cross a value; Klein–Gordon is the square, and its carrier is the one
complex number of the centre. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

Three consequences are worth the article. The coefficient of the second-order equation is the square of the
first-order one, $4\pi^{2}\nu_m^{2}=(2\pi\nu_m)^{2}$, because the second-order equation is the first with the conjugate
gradient applied. There is one dispersion relation, $k^{2}=4\pi^{2}\nu_m^{2}$, which is the light cone with a gap whose
size is the rest frequency, and the same $\nu_m$ sets the static range $1/(2\pi\nu_m)$ and the departure of the
self-dual weights from purity. And the four counts — three, two, four, one — are not one list: three and two are
dimensions of a symbol's kernel, which is three in both cases and differs only in whether one direction is a
redundancy; four and one are dimensions of a carrier.

Where the mass itself comes from the layer does not say. The mass field of Einstein and Mayer and the closed system of
Petiau turn the parameter into an eigenvalue problem and a nonlinear dynamics, and the quantisation of the mass is then
a property of that dynamics and not of the algebra. What the algebra supplies is the carrier, the operator and the
family; what it does not supply is a scale.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\nabla_\Phi,(\tilde\nabla_\Phi)^{\natural}$ | biquaternionic gradient and quaternion conjugate |
| $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | the d'Alembertian, the biquaternion norm of the gradient |
| $\nu_m=m$ | mass wave number; mass length $1/(2\pi\nu_m)$; rest frequency $\omega_m=2\pi\nu_m$ |
| $\nu_t'=\omega/2\pi$ | frequency wave number (energy length) |
| $\vec\nu_\Phi$, $\nu_\Phi$, $k_\Phi=2\pi\nu_\Phi$ | spatial wave number, its magnitude, and $2\pi$ times it |
| $\tilde\Upsilon_\Phi=i(\omega/2\pi)e_t+\vec\nu_\Phi$ | the wave-number element, $\in\mathbb{B}_\Phi$ |
| $k^{2}=\omega^{2}-k_\Phi^{2}=4\pi^{2}(\nu_t'^{2}-\nu_\Phi^{2})$ | wave number squared in the algebra's units |
| $\tilde A_\Phi=i a'_t\,e_t+\vec A$ | the four-potential, $\in\mathbb{B}_\Phi$ (anti-Hermitian) |
| $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}(\cdot)$ | the field strength, $\in\mathbb{B}_V$ (pure vector) |
| $\tilde F=i\vec E-\vec B$, $\vec B=\mu\vec H$ | the field strength in field letters, $c=1$ |
| $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ | the Lorenz scalar; $S=0$ is the Lorenz condition |
| $\tilde\Xi_R,\tilde\Xi_L$ | the two components of the Dirac element |
| $\tilde\Xi=\xi e_t\in\mathbb{B}_C$ | the spin-zero field, one complex number |
| $\tilde m_{\mathrm{fld}}$ | the Einstein–Mayer mass field, a general element |
| $\langle\cdot\rangle_{\natural}$ | the biquaternion norm, $\mathrm{Sc}(\tilde Q\tilde Q^{\natural})$ |
| $\beta=k_\Phi/\omega$ | the mode's speed; the self-dual weights are $1\pm\beta$ |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the
  Proca, Dirac and Klein–Gordon equations, the Lorenz condition and the counting of polarisations.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. I (Cambridge, 1995), for the massive vector field, its
  constraint and the Goldstone reading of the longitudinal mode.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge, 2014), for the free equations and
  their non-relativistic limits.
- Alexandre Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs," *Journal de Physique et le
  Radium* 7 (1936) 347–353, for the original massive vector equation.
- C. Lanczos, "Die tensoranalytischen Beziehungen der Diracschen Gleichung," *Zeitschrift für Physik* 57 (1929)
  447–493, for the coupled first-order system from which the four equations descend.
- F. Gürsey, "Applications of quaternions to field equations," PhD thesis, University of London, 1950, for the
  classification of the scalar, vector, pseudoscalar and pseudovector equations as cases of that system.
- A. Einstein and W. Mayer, "Die Diracgleichung für Semivektoren," *Proceedings of the Royal Academy of Amsterdam* 36
  (1933) 497–516, 615–619, for the mass promoted to a biquaternion.
- G. Petiau, "Sur les théories quantiques des champs associés à des modèles simples d'équations d'ondes non linéaires,"
  *Il Nuovo Cimento* 40 (1965) 84–101, for the closed nonlinear system and the quartic Hamiltonian.
- S. Deser, R. Jackiw and S. Templeton, "Topologically massive gauge theories," *Annals of Physics* 140 (1982) 372–411,
  for the first-order mass and the single-helicity mode.
