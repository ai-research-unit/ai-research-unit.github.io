# Internal Note: The Log Variable Approach — $\tilde Q_{\log}$ as the Field Coordinate, and the Three-Place Rule That Propagates It Through the Corpus

## The Answer

**Every element of $\mathbb{B}$ that has a logarithm has one, and the corpus already uses that logarithm as the coordinate in which the scale is differentiated.** The scale's kinetic column in *The Spare Derivative in the Polar Chart* reads $\partial_{\imath}\ln\varrho$. The small parameter of the non-quantum limit is $L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert$. The quantum potential is the only place in the corpus where anything is divided by the scale: eight occurrences, all of them $\Box_\Phi\varrho/\varrho$ or $\Delta_\Phi\varrho/\varrho$.

| finding | number |
| --- | --- |
| divisions by the scale anywhere in the physics corpus | $8$, in $4$ files, and all $8$ are the quantum potential |
| occurrences of $\lvert\vec\nabla_\Phi\ln\varrho\rvert$ as the price of the non-quantum limit | $3$ articles define $\epsilon$ this way |
| displays of the field as $\varrho\,e^{i\theta}$ | $221$, in $44$ of $1045$ articles |
| occurrences of $\ln\varrho$ | $27$ |

**The claim.** $\tilde Q_{\log}$ is not a new variable to be introduced. It is the algebra element the corpus already writes whenever it differentiates the word. The work is to make it explicit, state its domain, and apply it in the six places where the corpus divides, differentiates, limits or runs.

**The rule that does the propagation.** In any display, the scale appears in exactly three ways, and each has one rewrite:

| the scale appears as | rewrite | example |
| --- | --- | --- |
| $\partial_{\imath}\ln\varrho$ | $\partial_{\imath}w$ | already the corpus's form |
| $\varrho^{n}$ as a weight | $e^{nw}$ | $\varrho^{2}(\partial\theta-gA)^{2}$ |
| a scalar function $V(\varrho)$ | $V(e^{w})$ | the quartic, the one-loop $\rho^{4}\ln\rho^{2}$ |

Nothing else is needed, because the scale is real and positive, its logarithm is $w$, and no fourth way for $\varrho$ to appear exists in a scalar Lagrangian. That is the whole of the mechanical part.

## 1. The Object

### 1.1 What is defined

*Biquaternion Elementary Functions* defines the logarithm by the equation $\exp(\tilde Q_{\log})=\tilde Q$, states that every unit has one, that it is not unique, and that no continuous single-valued branch exists on the whole group. The branches sit on the parity-matched lattice. The domain is the $\natural$-regular set, where the eigenvalues are distinct.

The polar decomposition supplies one section of that inverse. The word is

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
$$

and the logarithm of the word is the sum of the logarithms of its factors,

$$
\operatorname{Log}\tilde Q=\ln\varrho+i\theta_{\mathrm{pha}}+\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}+\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r}.
$$

That display is not new. It is the exponential coordinates at the identity that the elementary-functions article names, and it is the eight real parameters of *The Exponential and Its Three Pairings* written additively rather than multiplicatively.

### 1.2 Why the four coordinates are the fluid's four variables

*The Relativistic Quantum Space as a Fluid* reads the word as a fluid: $\varrho$ is the density, $e^{i\theta_{\mathrm{pha}}}$ is the action, $\tilde U_{\Psi,\mathrm b}$ is the four-velocity, $\tilde u_{\mathrm r}$ is the spin. The four log coordinates are the same four variables in the form in which they add: the log density, the action, the rapidity, the axis-angle.

| word factor | fluid variable | log coordinate | added by |
| --- | --- | --- | --- |
| $\varrho$ | $\rho_{\mathrm{num}}=\varrho^{2}$ | $w=\ln\varrho$ | a rescaling of the density |
| $e^{i\theta_{\mathrm{pha}}}$ | $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ | $\theta_{\mathrm{pha}}$ | a shift of the action |
| $\tilde U_{\Psi,\mathrm b}$ | four-velocity | $\theta_{\mathrm{rpd}}\vec u_{\mathrm b}/2$ | a boost, composed additively in the algebra |
| $\tilde u_{\mathrm r}$ | spin direction | $\theta_{\mathrm{axr}}\vec u_{\mathrm r}/2$ | a rotation, composed additively |

Two of the four are already additive scalars in every treatment. The other two are elements of the algebra, and they are additive there, which is the content of the exponential map. So the log chart adds one thing: it puts the density on the same footing as the action. The phase was never the problem.

### 1.3 The field's log is already differentiated in the corpus

*subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form* writes the derivative of the canonical decomposition $\tilde\Xi=\rho^{1/2}\exp(\omega\theta_{\mathrm{dua}}/2)R$ as

$$
\frac{\partial\tilde\Xi}{\partial x_{\imath}}=\tfrac12\Bigl(\frac{\partial}{\partial x_{\imath}}\ln\rho+\omega\,\frac{\partial\theta_{\mathrm{dua}}}{\partial x_{\imath}}+\Omega_{\imath}\Bigr)\tilde\Xi,
\qquad
\Omega_{\imath}=2\Bigl(\frac{\partial R}{\partial x_{\imath}}\Bigr)R^{-1}.
$$

Read the bracket: $\partial_{\imath}\ln\rho$ is the log derivative of the density, $\partial_{\imath}(\omega\theta_{\mathrm{dua}}/2)$ is the log derivative of the phase factor, and $\Omega_{\imath}/2=(\partial_{\imath}R)R^{-1}$ is the log derivative of the rotor. The display is

$$
\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi=\partial_{\imath}\log\tilde\Xi ,
$$

expanded into three terms. The corpus's own formula for the derivative of the field is the logarithmic derivative, and the additive split is the log chart. The factor $\tfrac12$ is there because the decomposition carries $\rho^{1/2}$ and half-angles: the field is the square root of the density times a spinor, and a square root adds $\tfrac12$ to the log.

This single display settles the question of whether the approach is foreign. It is the corpus's own derivative.

## 2. The Three Exact Identities

Checked symbolically against a nontrivial $w(r'_t,r_x,r_y,r_z)$; both residuals are exactly zero. The conventions are the corpus's: $\varepsilon_t=+1$, spatial $\varepsilon_{\imath}=-1$, and $\Box_\Phi=\Delta_\Phi-\partial^2/\partial {r'_t}^2$.

### 2.1 The d'Alembertian of the scale

$$
\boxed{\;\frac{\Box_\Phi\bigl(e^{w}\bigr)}{e^{w}}=\Box_\Phi w-\mathcal{Q}_w,
\qquad
\mathcal{Q}_w=\Bigl(\frac{\partial w}{\partial r'_t}\Bigr)^{2}-\lvert\vec\nabla_\Phi w\rvert^{2}\;}
$$

The sign of $\mathcal{Q}_w$ is the corpus's: the temporal square enters with $+1$ and the spatial squares with $-1$, the sign vector written out. The residual of the symbolical check is $0$.

The consequence is the one that matters. In $\varrho$ the equation carries a second derivative and a factor $\varrho$; in $w$ the factor is gone and the equation is intensive. The corpus's phrase for this operation is already in *The Spare Derivative in the Polar Chart*: Euler is not varied, it is differentiated, and the acceleration law is the scale's equation divided by the scale. **Dividing by the scale is the change to $w$.** The two are the same step, and the article states the step without naming the coordinate.

### 2.2 The Laplacian, and the quantum potential

$$
\boxed{\;\frac{\Delta_\Phi\bigl(e^{w}\bigr)}{e^{w}}=\Delta_\Phi w+\lvert\vec\nabla_\Phi w\rvert^{2}\;}
$$

The corpus's quantum potential is, in two files,

$$
Q=-\frac{1}{8\pi^{2}\nu_m}\frac{\Delta_\Phi\varrho}{\varrho}
\qquad\text{and}\qquad
Q=-\frac{1}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho}.
$$

The two writings are one number in the Planck units of this corpus, where the action and the speed of light are
$1$ and $\nu_m=m$: the two coefficients that distinguished them are both $1$, and
$1/(4\pi^{2}\cdot2m)=1/(8\pi^{2}\nu_m)$.

Both become, with $w=\ln\varrho$,

$$
\boxed{\;Q=-\frac{1}{8\pi^{2}\nu_m}\Bigl[\Delta_\Phi w+\lvert\vec\nabla_\Phi w\rvert^{2}\Bigr]\;}
$$

The quantum potential is the free Laplacian of the log field plus its own square. That is the same combination that appears in the pasted logarithmic Klein–Gordon equation and in the reverse-Madelung logarithmic wave. **The nonlinearity the literature calls "logarithmic" is the $\lvert\vec\nabla w\rvert^{2}$ of the log coordinate, and the corpus already computes it every time it writes $Q$.** This is the strongest single reason to develop the approach: the corpus's quantum force and the literature's logarithmic nonlinearity are one object.

The relativistic rung carries $\Box_\Phi$ rather than $\Delta_\Phi$, so it carries $-\mathcal{Q}_w$ instead: at that rung the sign of the square flips, and the statement must be written with the sign vector and not copied from the non-relativistic case.

### 2.3 The kinetic weight becomes uniform, and the target is flat in two dimensions

The scale's gradient energy in *Charged Schrödinger Fluid Equations from the Polar Action* is $\frac{1}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$, and the phase's kinetic term is $\varrho^{2}(\partial\theta-gA)^{2}$ elsewhere in the corpus. Before the change the two carry different weights, $1$ and $\varrho^{2}$. After it,

$$
\frac{1}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}=\frac{1}{8\pi^{2}\nu_m}\,e^{2w}\bigl(\vec\nabla_\Phi w\bigr)^{2},
$$

so both central terms carry the one factor $e^{2w}$. The two-dimensional target space of the pair $(w,\theta)$ has metric

$$
g=e^{2w}\bigl(dw^{2}+d\theta^{2}\bigr).
$$

Computed scalar curvature: $R=0$ exactly. The conformal factor of a two-dimensional metric contributes $R=-2e^{-2w}\Delta w$, and $w$ is harmonic in its own coordinate. Adding a third coordinate breaks it: $g=e^{2w}\delta_3$ gives $R=2e^{-2w}$, nonzero. The control was run on the same code.

So the target is flat at two coordinates and curved at three. The corpus's word has four coordinates when the boost and the rotor are live; the target is then the group itself, and the log chart is the algebra, with the exponential map's Jacobian as the metric factor. The "$e^{2w}$" is not a chosen sigma-model metric. It is the Jacobian of the exponential.

## 3. The Six Places the Approach Acts

Each entry states what changes, which article carries it, the deliverable, and the risk.

### 3.1 The fluid pipeline — the strongest case

**What changes.** The four-variable table of *The Relativistic Quantum Space as a Fluid* gains a column. Continuity keeps its form, because it contains the phase's gradient once and no scale. The scale's equation is rewritten with 2.1. Euler stops being "the scale's equation divided by the scale" and becomes the scale's equation, because in $w$ the division has already happened.

**Articles.** *The Spare Derivative in the Polar Chart*, *Charged Schrödinger Fluid Equations from the Polar Action*, *The Relativistic Quantum Space as a Fluid*, *The Euler and Continuity Equations in Biquaternionic Form*.

**Deliverable.** One paragraph in the polar-chart article that says: the kinetic column already reads $\partial_{\imath}\ln\varrho$, so the scale's coordinate is $w$, and the second-order equation in $w$ is intensive. Then the two fluid articles state $Q$ in $w$ as in 2.2.

**Risk.** None at tree level. The fluid reading is defined where $\varrho\neq0$ already, so the chart's domain and the fluid's domain coincide.

### 3.2 The non-quantum limit — the limit is a property of $w$

**What changes.** The parameter is

$$
\epsilon=\frac{1}{2\pi\nu_{\Phi}L},\qquad L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert
$$

in at least three articles. In the log variable this is $\epsilon=\lvert\vec\nabla_\Phi w\rvert/(2\pi\nu_\Phi)$: the limit is the statement that the log field is slowly varying. The quantum potential over the kinetic energy is $\epsilon^{2}$, which is now a statement about $w$ alone.

**Articles.** *The Klein–Gordon Equation in the Non-Quantum Limit*, *The Dirac Equation in the Non-Quantum Limit*, *The Schrödinger Equation in the Non-Quantum Limit*, *The Eikonal Limit and the Non-Quantum Limit*.

**Deliverable.** One sentence that puts the two limits on one object: the eikonal limit is $\nabla\theta$ large, the non-quantum limit is $\nabla w$ small, and both are statements about the gradient of the log field. The corpus currently states them as two separate parameters.

**Risk.** None. This is a restatement of an existing parameter, not a new approximation.

### 3.3 The frame and the connection — the log derivative is the connection

**What changes.** From 1.3, $\Omega_{\imath}=2(\partial_{\imath}R)R^{-1}=2\partial_{\imath}\log R$. The rotor's connection *is* the log derivative of the frame. The same identity, one level up, is the operator one: for $\digamma=\exp(\xi)$,

$$
\digamma^{-1}\,\tilde\nabla_\Phi\,\digamma=\tilde\nabla_\Phi+\partial_\Phi\xi,
$$

which is the chiral-media device of *Maxwell's Equations in Chiral Media* with the multiplier written as an exponential: the conjugated operator acquires the gradient of the log. And the gauge case is the standard one, $\tilde A_{\imath}\mapsto\tilde A_{\imath}+\partial_{\imath}\digamma_{\mathrm{gge}}$ with $\digamma_{\mathrm{gge}}=\exp(i\theta_{\mathrm{gge}})$ central.

**Deliverable.** One lemma in *Operator and Calculus Conventions*: conjugation by an exponential shifts the derivative by the gradient of the exponent, and the log of a unit element is the connection.

**Risk.** Low. The scalar case is exact; the element case inherits the branch lattice.

### 3.4 The three exponentials of a reciprocal — the log of a scale is linear in a coupling

**What changes.** Nothing in the equations; the reading. The corpus writes $e^{-8\pi^{2}/g_{4}^{2}}$ for the instanton weight and $e^{-2(f/A+c)}$ for the transmuted amplitude, and runs couplings as $\mathrm{d}g/\mathrm{d}\ln\mu$ (nine occurrences, with $\ln$ and $\mu$ together $293$ times). In every one of these the log of the scale is the variable and the scale is the exponential: $\ln(e^{-8\pi^{2}/g_4^{2}})=-8\pi^{2}/g_4^{2}$, linear in the reciprocal coupling. The approach's statement here is the one the corpus already acts on, and it should be said once.

**Articles.** *The Transmutation That Is Not the Instanton*, *The Renormalization Group in Biquaternionic Form*, the transmutation notes.

**Deliverable.** One sentence: a scale that is an exponential of a coupling has a log that is linear in the coupling's reciprocal, which is why the RG variable is $\ln\mu$ and the e-fold count is $\ln a$.

**Risk.** None; this is a reading, and the equations do not move.

### 3.5 The one-loop potential — the one computed number sits on the log term

**What changes.** $\rho^{4}\ln\rho^{2}$ becomes $2w\,e^{4w}$. The phase's one computed quantum number, $0.0570\,\lambda_1^{2}$, is the coefficient of the only term in the potential that is linear in $w$ once the weight is factored. The corpus states that this coefficient is the only scheme-independent number in the one-loop potential. The log chart states why: it multiplies the logarithm, and a scheme change is additive in the logarithm.

**Articles.** *The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components*, *The Limit the One Computed Number Lives In*, *The Chain of the Degenerate Scalar Case*.

**Deliverable.** One paragraph: the scheme-dependent pieces are $e^{4w}$ times a constant, the scheme-independent piece is $e^{4w}$ times $w$, and the change to $w$ separates them by polynomial degree.

**Risk.** None. It is the same number in a chart where its uniqueness is visible.

### 3.6 The measure — legal at tree level, a source at loop level

**What changes.** $\mathcal{D}\varrho=\prod_{x}e^{w(x)}\,\mathcal{D}w$, so

$$
\ln J=\int d^{4}r\;w(r)\,\delta^{4}(0),
$$

formally a term linear in $w$: a tadpole, with a divergent coefficient. The change of variable is therefore exact at tree level and changes the theory at loop level unless the Jacobian is carried.

**Article.** *The Fujikawa Method and the Path-Integral Anomaly in Biquaternionic Form*, which establishes that the measure's Jacobian is physical content and not bookkeeping.

**Deliverable.** One sentence in the path-integral conventions: a nonlinear change of field variable is a coordinate change at tree level and a source at loop level.

**Risk.** This is the entry that limits the programme. It forbids the claim "the log formulation is equivalent" beyond tree level.

## 4. The Walls, and Which of Them Cost Nothing

| wall | in $\varrho$ | in $w$ | cost |
| --- | --- | --- | --- |
| the nodal set $\varrho=0$ | a zero | $w\to-\infty$ | the fluid's velocity is already undefined there; the fluid pipeline loses nothing |
| the null cone $N=0$ | finite limit, rapidity divergent | $w\to-\infty$ | a massless point cannot be stated as a point |
| the sign of a real field | carried by $\varrho\ge0$ and $\varepsilon$ | needs an explicit sign per region | a real field that crosses zero has no single chart |
| the branch lattice | absent | present | a solution becomes a class of solutions |
| the zero divisors | no logarithm | none | the chart stops where the logarithm stops |

The first row is the one to state plainly. The log's singular set is the fluid's own domain boundary, so for the pipeline the corpus actually uses, the chart's edge is not a new edge.

The second row is the one to state against overreach. A massless case in this corpus is a coefficient set to zero, a point of the model. $w\to-\infty$ is not a point. The log chart cannot host the massless cases, and the massless cases are the corpus's centre.

## 5. What Not to Do

1. Do not introduce a glyph. The corpus writes the logarithm as a function, $\ln q$ for a real scalar and $\operatorname{Log}\tilde Q$ for an element. A field in the log chart is the same field, $\varrho$ or $\xi$, read in another coordinate; the coordinate is $w$ or $\ln\varrho$ written at the point of use.
2. Do not write $\tilde Q_{\log}$ for a field. $\tilde Q_{\log}$ is an element, and the field family is $\xi$; the field's log is $\operatorname{Log}\tilde\Xi$, and it exists only where $\tilde\Xi$ is invertible.
3. Do not apply the chart to the phase. The phase is already additive in every treatment; it is the other coordinate of the chart, not a place where a change is needed.
4. Do not use the chart at loop level without the Jacobian of 3.6.
5. Do not restate the free equation in the log chart and call it a new equation. It is the same equation; only its intensiveness and the position of the nonlinearity change.

## 6. Order of Work

| step | where | size |
| --- | --- | --- |
| 1 | add the log column to the four-variable table and the two identities of §2 to the polar-chart article | one section |
| 2 | state $Q$ in $w$ in the two fluid articles that print it | two paragraphs |
| 3 | restate $\epsilon$ once, in the KG article, and cite it from the other two | one paragraph and two citations |
| 4 | state the conjugation lemma in the operator conventions, and cite it from the chiral-media article | one lemma |
| 5 | state the log-of-a-scale reading once, in the RG article, and cite it from the transmutation note | one paragraph |
| 6 | add the measure sentence to the path-integral conventions | one sentence |

The first two steps carry the content; the rest are citations that stop the approach from being reinvented in six articles in six ways.

## 7. Summary of Notation

| symbol | sense |
| --- | --- |
| $\varrho$ | the scale of the word, $\varrho>0$; the amplitude of a wave |
| $w$ | the log of the scale, $w=\ln\varrho$, written at the point of use and not reserved |
| $\tilde Q_{\log}$ | the logarithm of an element, $\exp(\tilde Q_{\log})=\tilde Q$; an element, not a field |
| $\operatorname{Log}\tilde\Xi$ | the logarithm of a field; exists where the field is invertible |
| $\mathcal{Q}_w$ | the corpus's quadratic form of $w$, $(\partial_{r'_t}w)^{2}-\lvert\vec\nabla_\Phi w\rvert^{2}$ |
| $Q$ | the quantum potential |
| $\epsilon$ | the non-quantum parameter, $\lvert\vec\nabla_\Phi w\rvert/(2\pi\nu_\Phi)$ |

## 8. Reproduction

```
cd articles_physics
grep -rhoE '\\frac\{[^{}]{0,40}\}\{\\varrho\}' *.md | wc -l     # 8, all quantum potentials
grep -rlE  '\\frac\{[^{}]{0,40}\}\{\\varrho\}' *.md             # 4 files
grep -rnE  'L\^\{-1\}=\|?\\lvert\\vec\\nabla_\\Phi\\ln' *.md    # 3 articles
grep -rhoE '\\ln[^$]{0,4}\\varrho' *.md | wc -l                 # 27
grep -rho '\\exp(' *.md | wc -l                                 # 2085
grep -rhE  '\\frac\{d[^}]{0,4}\}\{d\\ln' *.md | sort | uniq -c  # 9 at d/dln mu
```

The two identities of §2 were checked symbolically on a nontrivial $w(r'_t,r_x,r_y,r_z)$; the residuals $|LHS-RHS|$ are exactly $0$. The curvature check returns $R=0$ for $e^{2w}(dw^{2}+d\theta^{2})$ and $R=2e^{-2w}$ for $e^{2w}\delta_{3}$ as the control.

## Further Reading

- [The Spare Derivative in the Polar Chart](../articles_physics/the-spare-derivative-in-the-polar-chart.html), for the order accounting and the table that already reads $\partial_{\imath}\ln\varrho$.
- [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), for the four variables the log coordinates reproduce.
- [Charged Schrödinger Fluid Equations from the Polar Action](../articles_physics/charged-schrodinger-fluid-equations-from-the-polar-action.html), for $Q$ and for the gradient energy of the scale.
- [Biquaternion Elementary Functions](../articles_maths/biquaternion-elementary-functions.html), for $\tilde Q_{\log}$, its branches and its domain.
- [The Exponential and Its Three Pairings](../articles_physics/the-exponential-and-its-three-pairings.html), for the word, its two walls and the statement that it is a chart on the invertibles.
- [The Reverse Madelung Map: Fluid to Nonlinear Wave](../articles_physics/the-reverse-madelung-map-fluid-to-nonlinear-wave.html), for the $\gamma=1$ row, where the logarithmic nonlinear wave appears.
- [The Limit the One Computed Number Lives In](../articles_physics/the-limit-the-one-computed-number-lives-in.html), for $0.0570\,\lambda_1^{2}$ on $\rho^{4}\ln\rho^{2}$.
