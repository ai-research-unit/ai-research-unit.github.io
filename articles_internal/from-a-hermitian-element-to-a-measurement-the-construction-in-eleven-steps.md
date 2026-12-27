# From a Hermitian Element to a Measurement: The Construction in Eleven Steps, with Worked Cases

## What This Note Answers

**The question.** A Hermitian element of $\mathbb{B}_{\Psi}$ is a number quadruple. A measurement is a probability distribution. **What happens in between, in what order, and which step is a theorem rather than a choice?** This note answers that in full, one step at a time, with every step proved and with a numerical worked case attached. It exists because a compressed summary of the same chain reads as a list of assertions, and a list of assertions about states and probabilities cannot be checked by a reader who does not already know the answer.

**The one-sentence answer.** Nothing is constructed out of the Hermitian element and nothing is added to it: **the observable, the state and the probability are three readings of one convex cone in one real four-space, and the only thing "added" is that one of the two forms on that space is used for normalisation and the other for positivity.**

**The thesis, stated once and argued below.** Positivity of a state is **not** a condition on the indefinite quaternionic norm alone, and **not** a condition on the definite Hermitian norm alone. It is the pair:

$$
\tilde H_\Psi\ \text{is positive}\iff \operatorname{tr}\mathsf M_2(\tilde H_\Psi)\ge0\ \text{and}\ \det\mathsf M_2(\tilde H_\Psi)\ge0\iff 2\,\mathrm{Sc}(\tilde H_\Psi)\ge0\ \text{and}\ N(\tilde H_\Psi)\ge0 ,
$$

and that is **Sylvester's criterion for a $2\times2$ Hermitian matrix and nothing else.** The definite form supplies the trace, the indefinite form is the determinant, and a $2\times2$ positive matrix needs both. A reader who tries to build positivity from $N$ alone gets the double cone and not its positive half; a reader who tries to build it from $\mathrm{Sc}$ alone gets every Hermitian element. This single fact dissolves most of the confusion this note was written to remove.

## Conventions, Locked Once

Everything below uses the corpus's own letters. **The table is the whole of the notation**, and a reader who fixes it here will not need to consult anything else.

| object | symbol | definition |
| --- | --- | --- |
| the algebra | $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, $\dim_{\mathbb{R}}=8$, $\vec e_{\imath}^{2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| the star | ${}^{*}$ | $\bar{\cdot}\circ{}^{\natural}$: bar conjugates the complex coefficients, $\natural$ negates the vector part |
| the Hermitian sector | $\mathbb{B}_{\Psi}$ | fixed set of ${}^{*}$: $h_te_t+i\vec h_\Psi$, $h_t,\vec h_\Psi$ real |
| the material sector | $\mathbb{B}_{\Phi}$ | the $+1$ eigenspace of $\flat=-{}^{*}$: $ir'_te_t+\vec r_\Phi$, $r'_t,\vec r_\Phi$ real |
| the scalar part | $\mathrm{Sc}$ | the coefficient of $e_t$ |
| the quaternionic norm | $N$ | $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, **equal to $\det\mathsf M_2(\tilde Q)$** |
| the Hermitian norm | $H$ | $\langle\tilde Q\rangle_{*}=\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}$ |
| the Hermitian pairing | $\langle\cdot,\cdot\rangle_{*}$ | $\mathrm{Sc}(\tilde X\tilde Y^{*})$ |
| the matrix image | $\mathsf M_2$ | $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |
| the state | $\tilde{Ϛ}_\Psi$ | $\tfrac12(e_t+i\vec s_\Psi)$, $\lvert\vec s_\Psi\rvert\le1$ |
| the state vector | $\tilde\Xi$ | an element of the module, the carrier of the flow |

**Two identities make the table usable.** $\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}\tilde Q$, and $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$. **The factor $2$ in the trace is the dimension of the carrier and cancels in every ratio; the determinant carries the exponent $1$ of the $2\times2$ image, the multiplicity of the carrier, and no dimension count.** Both are stated in [Norm and Pairing Conventions](../articles_physics/norm-and-pairing-conventions.html) and both are used below.

**The two forms do two different jobs, and this is the crux of the whole construction.**

| form | value on $\mathbb{B}_{\Psi}$ | inertia on $\mathbb{B}$ | job |
| --- | --- | --- | --- |
| $H=\langle\cdot\rangle_{*}$ | $\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}$: **positive definite** | $(8,0)$ | normalisation, probabilities, purity, unitarity |
| $N$ | $h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$: **indefinite** | $(4,4)$; $(1,3)$ on the sector | the cone, causality, mixedness, zero divisors |

**The counterintuitive row is the second on the sector.** For a *state* the definite form measures **purity** and the indefinite form measures **impurity**: $\langle\tilde{Ϛ}_\Psi\rangle_{*}=\tfrac14(1+r^{2})$ and $N(\tilde{Ϛ}_\Psi)=\tfrac14(1-r^{2})$. The form that is positive definite is the one that grows with knowledge, and the form that is indefinite is the one that grows with ignorance. This is not a paradox: they are the two coefficients of one quadratic, $\lambda^{2}-2h_t\lambda+N$, read at the two ends.

## The Shape of the Construction

**Eleven steps, and each has a status.** The status column is the point of the table: one step is a definition, eight are theorems of the algebra, one is a choice of representative, and one is an import that no algebra can supply.

| # | step | input | output | status |
| --- | --- | --- | --- | --- |
| $1$ | the element | a quadruple of reals | $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ | definition |
| $2$ | the spectrum | $\tilde H_\Psi$ | $\eta_\pm=h_t\pm\lvert\vec h_\Psi\rvert$, two idempotents | **theorem** |
| $3$ | positivity | $\tilde H_\Psi$ | the cone $h_t\ge\lvert\vec h_\Psi\rvert$ | **theorem** (Sylvester) |
| $4$ | the state | the cone plus a slice | $\tfrac12(e_t+i\vec s_\Psi)$ | convention |
| $5$ | the weight | state and observable | $h_t+\vec s_\Psi\cdot\vec h_\Psi$ | **theorem** |
| $6$ | the variance | state and observable | $\lvert\vec h_\Psi\rvert^{2}(1-r^{2}\cos^{2}\theta)$ | **theorem** |
| $7$ | the effect | the order interval $[0,e_t]$ | a POVM | **theorem** |
| $8$ | the generator | a central unit and $\tilde H_{\Psi,\mathrm{ham}}$ | $G=-\tilde Z\tilde H_{\Psi,\mathrm{ham}}$, anti-Hermitian | **theorem** |
| $9$ | the flow | $G$ | $\exp(Gr'_t)$, norm-preserving | **theorem** |
| $10$ | the reading | $iA$ for $A\in\mathbb{B}_{\Phi}$ | a real number | **theorem** |
| $11$ | the frequencies | the weight | an observed number | **import** |

**And the imports that are not steps.** Which $\tilde H_{\Psi,\mathrm{ham}}$ generates time, which axis a measurement uses, that the weights are frequencies, and what the state is after a measurement. Those four are outside the table because they are not consequences of anything in it.

## Step 1 — The Element

**The definition is four real numbers and nothing else.** A Hermitian element is

$$
\tilde H_\Psi=h_t\,e_t+i\bigl(h'_x\vec e_x+h'_y\vec e_y+h'_z\vec e_z\bigr)=h_t\,e_t+i\vec h_\Psi ,
\qquad h_t,h'_x,h'_y,h'_z\in\mathbb{R},
$$

and it is Hermitian because the star leaves $h_te_t$ alone and turns $i\vec h_\Psi$ into $\overline{(i\vec h_\Psi)^{\natural}}=i\vec h_\Psi$. **The scalar slot is real and the three vector slots are purely imaginary**, which is the entire content of "$\Psi$" in the glyph.

**The matrix image is the general qubit observable.** With $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2(\tilde H_\Psi)=h_tI_2+h'_x\sigma_1+h'_y\sigma_2+h'_z\sigma_3 ,
$$

which is every Hermitian $2\times2$ matrix and every Hermitian $2\times2$ matrix only. **"Hermitian biquaternion" and "qubit observable" are therefore one object under two names**, and no identification is being made that is not an isomorphism of $\mathbb{C}$-algebras.

**Why the observable lives in $\mathbb{B}_{\Psi}$ and not in $\mathbb{B}$.** A general element has complex coefficients in all four slots and its eigenvalues are complex. The corpus states the reason exactly: the sector, not the algebra, is the home of the observables, because every element of the sector has a real spectrum and its spectral projectors lie in the sector again. Step 2 proves both halves of that sentence.

## Step 2 — The Spectrum

### The theorem

**Statement.** Every $\tilde H_\Psi\in\mathbb{B}_{\Psi}$ factors through two idempotents of its own axis with real eigenvalues $h_t\pm\lvert\vec h_\Psi\rvert$:

$$
\tilde H_\Psi=\bigl(h_t+\lvert\vec h_\Psi\rvert\bigr)\tilde\Pi_{\mathrm{id},++}(\vec u_\Psi)+\bigl(h_t-\lvert\vec h_\Psi\rvert\bigr)\tilde\Pi_{\mathrm{id},--}(\vec u_\Psi),
\qquad
\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+ i\vec u\bigr),
,\qquad 
\tilde H_\Psi=\bigl(h_t+\lvert\vec h_\Psi\rvert\bigr)\tilde\Pi_{\mathrm{id},++}(\vec u_\Psi)+\bigl(h_t-\lvert\vec h_\Psi\rvert\bigr)\tilde\Pi_{\mathrm{id},--}(\vec u_\Psi),
\qquad
\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t- i\vec u\bigr),
$$

with $\vec u_\Psi=\vec h_\Psi/\lvert\vec h_\Psi\rvert$.

**Proof.** One multiplication, and it is the single algebraic accident on which the whole of quantum mechanics rests in this framework:

$$
(i\vec u)^{2}=i^{2}\vec u^{2}=(-e_t)\bigl(-\lvert\vec u\rvert^{2}e_t\bigr)=+\lvert\vec u\rvert^{2}e_t=+e_t .
$$

**The element $i\vec u$ is a square root of $+e_t$, not of $-e_t$.** Hence $\tilde Q_{\mathrm{id}}^{2}=\tfrac14(e_t+2i\vec u+(i\vec u)^{2})=\tfrac14(2e_t+2i\vec u)=\tilde Q_{\mathrm{id}}$; the two cross terms cancel, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tfrac14(e_t-(i\vec u)^{2})=0$; and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$. Expanding the right-hand side returns $h_te_t+i\vec h_\Psi$. ∎

**The sign in $(i\vec u)^2=+e_t$ is the whole difference between the two sectors.** In $\mathbb{B}_{\Phi}$ the corresponding candidate is $\tfrac12(e_t+\vec u)$ with $\vec u$ a *real* unit vector, and $\vec u^{2}=-\lvert\vec u\rvert^{2}e_t=-e_t$, so

$$
\bigl(\tfrac12(e_t+\vec u)\bigr)^{2}=\tfrac14\bigl(e_t+2\vec u+\vec u^{2}\bigr)=\tfrac14\bigl(2\vec u\bigr)=\tfrac12\vec u\ne\tfrac12(e_t+\vec u).
$$

**There are no idempotents of that shape in the material sector, and therefore no spectral projectors belonging to it and no measurements inside it.** Two qualifications keep the statement exact: a null material element is a purely imaginary multiple of a Hermitian projection (a scaled idempotent, $\tilde Q=2iq'_t\tilde\Pi_{\mathrm{id}}(\vec n)$ with $\tilde\Pi_{\mathrm{id}}\in\mathbb B_\Psi$), not an idempotent; and the spectral resolution of an anti-Hermitian element is borrowed from the informational sector, $K=U(i\Theta)U^{*}=i\sum_j\theta_jP_j$ with $P_j\in\mathbb B_\Psi$ and $\theta_j\in\mathbb R$, so its projectors are Hermitian and its coefficients imaginary. This is not a convention about where to put the observables; it is the arithmetic of $\vec e_{\imath}^{2}=-e_t$ against $(i\vec e_{\imath})^{2}=+e_t$. [The Spin-One Anti-Hermitian Subspace](../articles_maths/the-spin-one-anti-hermitian-subspace.html) states the same fact from the other side: the carrier of spin one is the vector part, and its closure is $\mathbb{B}_{\Phi}$, which is a Lie algebra and not an observable algebra.

### Worked case 1 — an observable, all four numbers

**Take** $h_t=1$, $\vec h_\Psi=(0.3,0.4,0)$, so $\lvert\vec h_\Psi\rvert=0.5$ and $\vec u=(0.6,0.8,0)$.

| quantity | value | check |
| --- | --- | --- |
| $\tilde H_\Psi$ | $1.0\,e_t+0.3i\vec e_x+0.4i\vec e_y$ | $\tilde H_\Psi^{*}=\tilde H_\Psi$ ✓ |
| eigenvalues | $\eta_+=1.5$, $\eta_-=0.5$ | sum $2=2h_t$ ✓, product $0.75=N$ ✓ |
| $\tilde\Pi_{\mathrm{id},++}$ | $0.5\,e_t+0.3i\vec e_x+0.4i\vec e_y$ | $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ to $10^{-16}$ ✓ |
| $\tilde\Pi_{\mathrm{id},--}$ | $0.5\,e_t-0.3i\vec e_x-0.4i\vec e_y$ | $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ ✓ |
| reconstruction | $1.5\tilde\Pi_{\mathrm{id},++}+0.5\tilde\Pi_{\mathrm{id},--}$ | residual $5.6\times10^{-17}$ ✓ |
| $\mathrm{Sc}\tilde Q_{\mathrm{id}}$ | $0.5$ | equal for both, which is what makes the pair a partition of the unit |
| $N(\tilde Q_{\mathrm{id}})$ | $0$ to $10^{-17}$ | **the projector is null** |

**Two entries of the table are worth naming now and using later.** $\mathrm{Sc}\tilde Q_{\mathrm{id}}=\tfrac12$ makes the resolution of the unit a partition of one; $N(\tilde Q_{\mathrm{id}})=0$ makes the projector a zero divisor, which is Step 4's "a pure state is an N-null element".

### The projectors are a two-sphere, and that sphere is the state space's boundary

The family $\{\tilde\Pi_{\mathrm{id},++}(\vec u):\lvert\vec u\rvert=1\}$ is indexed by the unit sphere $S^{2}$, with $\tilde\Pi_{\mathrm{id},++}(-\vec u)=\tilde\Pi_{\mathrm{id},--}(\vec u)$, so the *unordered pair* is indexed by $\mathbb{RP}^{2}$ and the ordered pair by $S^{2}$. **The Bloch sphere appears here, before any state is mentioned, as the set of measurement axes.** The mathematics is [The Spectral Theorem: the Hermitian Case and the Sphere of Idempotents](../articles_maths/the-spectral-theorem-the-hermitian-case-and-the-sphere-of-idempotents.html), which proves the same statement for $\mathrm{Herm}(2)$ without the biquaternion letters; the two are the same theorem.

## Step 3 — Positivity: Why It Is a Condition on the Pair $(\mathrm{Sc},N)$

### The four equivalent forms, proved

**Statement.** For $\tilde H_\Psi=h_te_t+i\vec h_\Psi$,

$$
\tilde H_\Psi\ge0\iff\eta_+\ge0\ \text{and}\ \eta_-\ge0\iff h_t\ge\lvert\vec h_\Psi\rvert\iff N(\tilde H_\Psi)\ge0\ \text{and}\ h_t\ge0 .
$$

**Proof.** The first equivalence is the definition of positivity by the spectrum. The second is Step 2's eigenvalues: $h_t-\lvert\vec h_\Psi\rvert\ge0$ is the stronger of the two conditions. For the third, note $N=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}=(h_t-\lvert\vec h_\Psi\rvert)(h_t+\lvert\vec h_\Psi\rvert)$, so $N\ge0$ with $h_t\ge0$ is exactly the second. ∎

**The third form is Sylvester's criterion.** For a $2\times2$ Hermitian matrix $\mathsf M$, positivity is $\operatorname{tr}\mathsf M\ge0$ and $\det\mathsf M\ge0$ — because the two roots of $\lambda^{2}-(\operatorname{tr}\mathsf M)\lambda+\det\mathsf M$ are non-negative exactly when their sum and product are. **And in this algebra $\operatorname{tr}\mathsf M_2=2\,\mathrm{Sc}$ and $\det\mathsf M_2=N$.** So:

$$
\boxed{\ \tilde H_\Psi\ge0\iff 2\,\mathrm{Sc}(\tilde H_\Psi)\ge0\ \text{and}\ N(\tilde H_\Psi)\ge0\ }
$$

**Two forms, one criterion, neither sufficient alone.** The definite form gives the sum of the roots; the indefinite form gives their product. **This is the whole answer to "how can an indefinite form define a positive state": it cannot, and it is not asked to. It supplies the product and the other form supplies the sum.**

### What each form does *not* do

| the false statement | the counterexample | what it gets wrong |
| --- | --- | --- |
| "$N\ge0$ is positivity" | $\tilde H_\Psi=-e_t$: $N=1\ge0$, eigenvalues $-1,-1$ | the double cone, not the positive half |
| "$2\,\mathrm{Sc}\ge0$ is positivity" | $\tilde H_\Psi=0.3e_t+0.4i\vec e_x$: $2\,\mathrm{Sc}=0.6>0$ but $N=-0.07$, eigenvalue $-0.1$ | the trace half-space, not the cone |
| "positivity is $H\ge0$" | $H$ is positive definite on the whole sector, so every element passes | vacuous |
| "$N=0$ is the boundary of positivity" | $N=0$ is the **whole** zero-divisor cone, of which only the half with $h_t\ge0$ is the boundary | past-pointing N-null elements are excluded |

**The second row is the one that catches readers, and it is worth a full worked case.**

### Worked case 2 — an element with a positive trace that is not positive

**Take** $\tilde H'=0.3\,e_t+0.4i\vec e_x$. Then $2\,\mathrm{Sc}\tilde H'=0.6>0$, and $N=0.09-0.16=-0.07<0$. The eigenvalues are $0.7$ and $-0.1$. **The trace is positive and the element is not an observable of a positive quantity**: one outcome is negative. A state built on it would assign a negative probability, and the criterion detects the failure in the second form and not in the first.

### The geometric picture, and what "cut by the weight" means

The set $\{h_t\ge\lvert\vec h_\Psi\rvert\}\subset\mathbb{R}^{4}$ is a **circular cone** with apex at the origin, opening along the $e_t$ axis, of half-angle $45^{\circ}$. Its closure is the future light cone of a four-vector in the metric $\mathrm{diag}(1,-1,-1,-1)$, which is $-N$. **The cone of positive observables and the future causal cone of the interval are the same cone in the same four coordinates**; the only difference is the name, which is "energy" in one reading and "positivity" in the other.

**"Cut by the weight" is an affine hyperplane.** Intersecting the cone with $\{\mathrm{Sc}=\tfrac12\}$ gives a compact convex body: the cone is $4$-dimensional and homogeneous, the slice is $3$-dimensional and bounded. **The slice is the state space, and the cone is the space of unnormalised states and of observables at once.** Unnormalised, the two are the same set; the difference between an observable and a state is *only* which of them has been put on the slice.

**The weight is not a fourth coordinate and not a functional of the state alone.** It is the linear functional $\mathrm{Sc}$; the slice is its level set; the value $\tfrac12$ is chosen so that $2\,\mathrm{Sc}\tilde e_t=1$, that is, so that the unit has weight one.

## Step 4 — The State

### The definition, and why the slice is a convention while the functional is not

**Definition.** A state is a positive element at unit weight:

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr),\qquad \lvert\vec s_\Psi\rvert\le1 ,
$$

so that $2\,\mathrm{Sc}\tilde{Ϛ}_\Psi=1$ and $\tilde{Ϛ}_\Psi\ge0$ are the two conditions, and the four real numbers of a general sector element have been reduced to three by the first and confined to a ball by the second.

**Among positive functionals the scalar part is the only invariant one.** A positive functional on the cone is $X\mapsto\langle A,X\rangle_{*}$ with $A\ge0$, so demanding invariance under the unitary action, $f(\tilde UX\tilde U^{*})=f(X)$ for every unitary $\tilde U$, forces $A$ to commute with every unitary, hence to be central, hence $A=\lambda e_t$. **So the normalisation is unique up to scale**, and the scale is the only freedom.

**The same uniqueness in the algebra's own terms.** A linear functional vanishing on commutators is a multiple of the trace, because $M_2$ is simple and $[M_2,M_2]=\mathfrak{sl}_2$ has codimension one; in the algebra that is $\mathrm{Sc}(XY)=\mathrm{Sc}(YX)$. **One theorem, two statements, one addressed to the group and one to the product.**

**The value is the convention.** Choosing the scale is choosing what the unit weighs. $\tau=\tfrac12$ is the choice $2\,\mathrm{Sc}\tilde{Ϛ}=1$, that is $\operatorname{tr}\mathsf M_2(\tilde{Ϛ})=1$, which is the statement that the two outcomes of a projective measurement sum to one. **Any other $\tau$ gives the same probabilities**, because the weight is a ratio; proper normalisation is a slice and not a law.

**The pairing is the only one compatible with the product.** Suppose a sesquilinear form $\beta$ satisfies $\beta(AX,Y)=\beta(X,A^{*}Y)$ for every $A$ — the statement that an element can be moved across the product. Every sesquilinear form is $\beta(X,Y)=\mathrm{Sc}(X^{*}CY)$ for a unique $C$; the demand becomes $A^{*}C=CA^{*}$ for every $A$, so $C$ commutes with the whole algebra, hence is central, hence $C=\lambda e_t$. **Therefore $\beta=\lambda\langle\cdot,\cdot\rangle_{*}$: the probability pairing is not chosen from a menu, it is the only one there is.** What is chosen is again the scale.

### Purity and impurity are the two forms

$$
\langle\tilde{Ϛ}_\Psi\rangle_{*}=\tfrac14\bigl(1+r^{2}\bigr),\qquad N(\tilde{Ϛ}_\Psi)=\tfrac14\bigl(1-r^{2}\bigr),\qquad r=\lvert\vec s_\Psi\rvert .
$$

The purity is usually written $2\langle\tilde{Ϛ}\rangle_{*}=\tfrac12(1+r^{2})$ and equals $\operatorname{tr}\bigl(\mathsf M_2(\tilde{Ϛ})^{2}\bigr)$; the linear entropy is $S_{\mathrm{lin}}=2N=\tfrac12(1-r^{2})$ and equals $1-\operatorname{tr}\bigl(\mathsf M_2(\tilde{Ϛ})^{2}\bigr)$. **They are complementary, and the two forms are the two halves of the same statement.** At $r=0$, $\langle\cdot\rangle_{*}=\tfrac14$ and $N=\tfrac14$: the maximally mixed state is the one place where the definite and indefinite forms agree on the sector.

### Worked case 3 — a mixed state, every number

**Take** $\vec s_\Psi=(0.3,0.4,0)$, $r=0.5$.

| quantity | value | check |
| --- | --- | --- |
| $\tilde{Ϛ}_\Psi$ | $0.5\,e_t+0.15i\vec e_x+0.2i\vec e_y$ | $2\,\mathrm{Sc}=1$ ✓ |
| $\mathsf M_2(\tilde{Ϛ}_\Psi)$ | $\begin{pmatrix}0.5&0.15-0.2i\\ 0.15+0.2i&0.5\end{pmatrix}$ | Hermitian ✓, $\operatorname{tr}=1$ ✓ |
| eigenvalues | $0.75$, $0.25$ | $\tfrac12(1\pm r)$ ✓ |
| $N$ | $0.1875$ | $=\det\mathsf M_2$ ✓ $=\tfrac14(1-r^{2})$ ✓ |
| $\langle\cdot\rangle_{*}$ | $0.3125$ | $=\tfrac14(1+r^{2})$ ✓ |
| purity | $0.625$ | $=\tfrac12(1+r^{2})$ ✓ |
| $S_{\mathrm{lin}}$ | $0.375$ | $=\tfrac12(1-r^{2})=2N$ ✓ |

**The matrix column is the bridge to the standard formalism, and its two entries are the two forms**: the trace is $2\,\mathrm{Sc}$ and the determinant is $N$. A reader who knows the density matrix will recognise the table as $\varrho=\tfrac12(I+\vec s\cdot\vec\sigma)$ with $\operatorname{tr}\varrho=1$ and $\det\varrho=\tfrac14(1-\lvert\vec s\rvert^{2})$.

### The pure states are the N-null elements, and this is why the state is a ray

**At $r=1$** the eigenvalues are $1$ and $0$, so $\tilde{Ϛ}_\Psi=\tilde\Pi_{\mathrm{id},++}(\vec u_s)$, an idempotent. Then $N=0$ and $\mathrm{Sc}=\tfrac12$: **the state of maximal information is annihilated by the quaternionic norm while the Hermitian norm is at its maximum**, $\langle\cdot\rangle_{*}=\tfrac12$. Both statements hold because the two forms are different, and confusing them produces the false claim that a pure state is "trivial".

**$N=0$ means no inverse.** $N$ is the determinant, so a pure state is a zero divisor: there is no element whose product with it returns the unit. **"A state is a ray and not a vector" is the geometric name for that algebra**, and the central phase is what the rank-one map $\xi\mapsto\xi\xi^{*}$ loses.

### Worked case 4 — the pure state, and the zero divisor

**Take** $\vec s_\Psi=(0.6,0.8,0)$, $r=1$.

$N=\tfrac14(1-1)=0$ to $10^{-17}$; eigenvalues $1$ and $0$; $\tilde{Ϛ}_\Psi^{2}=\tilde{Ϛ}_\Psi$; $\mathrm{Sc}=\tfrac12$. **A pure state is simultaneously an idempotent, a projector, an N-null element, a zero divisor, an extreme point of the ball and a point of the two-sphere.** Six names, one element, and every one of them is a theorem about $N$ and $\mathrm{Sc}$.

### Worked case 5 — the state of a particle of definite velocity

**The corpus's own reading, and its numbers.** For a particle of mass $m$ and velocity $\vec v$,

$$
\vec s_\Psi=-\vec v,\qquad N(\tilde{Ϛ}_\Psi)=\tfrac14\Bigl(\frac{m}{E}\Bigr)^{2}=\tfrac14\gamma^{-2},\qquad S_{\mathrm{lin}}=\tfrac12\gamma^{-2}.
$$

**At $\beta=0.6$**: $\gamma=1.25$, $r=0.6$, $N=\tfrac14(0.8)^{2}=0.16$, $S_{\mathrm{lin}}=0.32$. The state is mixed, the ball's radius is the speed fraction, and the centre of the ball is the particle at rest with $S_{\mathrm{lin}}=\tfrac12$.

**The positivity of the state and the causality of the momentum are one inequality.** $\lvert\vec s_\Psi\rvert\le1\iff\lvert\vec v\rvert\le1\iff E\ge\lvert\vec p\rvert\iff$ the four-momentum is future timelike or null. **A spacelike momentum gives $\lvert\vec s\rvert>1$, which is not a state; a null momentum gives a pure state; the boundary of the ball is the speed of light.** The ball is the Klein model of hyperbolic three-space and a boost is a hyperbolic translation.

**This is the sharpest statement in the whole construction and it is worth pausing on.** The same cone that Step 3 identified with the positivity of an observable is, under the reading $\vec s_\Psi=-\vec v$, the causal cone of relativistic kinematics. The two readings are not analogous; they are the same inequality on the same coordinates.

## Step 5 — The Born Weight

### The derivation, in full

**Definition.**

$$
\langle\tilde H_\Psi\rangle_{\tilde{Ϛ}_\Psi}=\frac{\langle\tilde{Ϛ}_\Psi,\tilde H_\Psi\rangle_{*}}{\langle\tilde{Ϛ}_\Psi,e_t\rangle_{*}}=\frac{\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde H_\Psi^{*}\bigr)}{\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\bigr)} .
$$

**The numerator, computed.** With $\tilde{Ϛ}=\tfrac12(e_t+i\vec s)$ and $\tilde H=h_te_t+i\vec h$,

$$
\tilde{Ϛ}\tilde H=\tfrac12\Bigl[\bigl(h_t+\vec s\cdot\vec h\bigr)e_t+i\bigl(h_t\vec s+\vec h\bigr)-\vec s\times\vec h\Bigr],
$$

because $-\vec s\vec h=\vec s\cdot\vec h-\vec s\times\vec h$. **The cross product is a real pure quaternion and has no scalar part**, so the scalar part of the product is already $\tfrac12(h_t+\vec s\cdot\vec h)$, and the weight is that scalar part over $\mathrm{Sc}\tilde{Ϛ}=\tfrac12$:

**The quotient** is

$$
\boxed{\ \langle\tilde H_\Psi\rangle_{\tilde{Ϛ}_\Psi}=h_t+\vec s_\Psi\cdot\vec h_\Psi\ }
$$

**Three structural remarks.** The weight is affine in the observable's four numbers and linear in the state's three; **it is the only such function**, because the pairing is fixed by the product (Step 4). The star in the numerator is the identity on the sector, so on Hermitian arguments the weight is the symmetric bilinear form $h_{1t}h_{2t}+\vec h_1\cdot\vec h_2$ — **the Euclidean inner product of $\mathbb{R}^{4}$, restricted to the cone.** It is kept in the formula because it is the pairing that is positive definite on the whole algebra and because it survives the extension to maps.

### The three probability properties are theorems

| property | why | status |
| --- | --- | --- |
| **reality** | for two Hermitian elements the star is the identity twice, so the pairing is real | theorem |
| **positivity** | if $\tilde{\mathcal E}\ge0$ and $\tilde{Ϛ}\ge0$ then $2\,\mathrm{Sc}(\tilde{\mathcal E}\tilde{Ϛ})\ge0$: write both in one idempotent family, and the scalar part is a sum of products of non-negative numbers | theorem |
| **normalisation** | a resolution of the unit sums to $e_t$, and the pairing is linear in its first slot | theorem |

**The positivity proof is the only one that needs work, and it needs the spectral theorem of Step 2.** The product of two positive elements is not Hermitian — $(i\vec e_x)(i\vec e_y)=-\vec e_z$ is anti-Hermitian — but its **scalar part** is real and non-negative, and the reason is that both elements can be written in the same idempotent family, where the scalar part becomes $\sum_k\eta_k(\tilde{\mathcal E})\,\eta_k(\tilde{Ϛ})$ with every factor $\ge0$. **This is why the framework can use a product of elements where the standard formalism uses a trace**: the trace of a product of positive matrices is positive for the same reason, and the scalar part *is* half that trace.

### Worked case 6 — the weight, computed three ways

**With case 1's observable and case 3's state**: $h_t+\vec s\cdot\vec h=1+0.3\cdot0.3+0.4\cdot0.4=1+0.25=1.25$.

| route | computation | value |
| --- | --- | --- |
| coordinates | $h_t+\vec s_\Psi\cdot\vec h_\Psi$ | $1.25$ |
| pairing | $\mathrm{Sc}(\tilde{Ϛ}\tilde H^{*})/\mathrm{Sc}(\tilde{Ϛ})=0.625/0.5$ | $1.25$ |
| matrix | $\operatorname{tr}(\mathsf M_2(\tilde{Ϛ})\mathsf M_2(\tilde H))/\operatorname{tr}\mathsf M_2(\tilde{Ϛ})$ | $1.25$ |

**All three agree, and the third is the standard formula.** The factor two of the trace cancels in the ratio, as it must.

### Worked case 7 — a two-outcome measurement

**The projector along the observable's own axis**, $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+i\vec u)$ with $\vec u=(0.6,0.8,0)$:

$$
p_+=\frac{\mathrm{Sc}\bigl(\tilde{Ϛ}\tilde\Pi_{\mathrm{id},++}\bigr)}{\mathrm{Sc}\tilde{Ϛ}}=\tfrac12\bigl(1+\vec u\cdot\vec s_\Psi\bigr)=\tfrac12\bigl(1+0.5\bigr)=0.75,\qquad p_-=0.25,\qquad p_++p_-=1 .
$$

**The two weights sum to one because the two projectors sum to the unit**, and the pairing is linear in its first slot. **This is an analyser transmission law**, and its content is exhausted by the two numbers.

### Worked case 8 — the half-angle law and the double cover

**A pure state at $60^{\circ}$ from the measurement axis**: $\vec u\cdot\vec s=\cos 60^{\circ}=0.5$, so $p_+=\tfrac12(1.5)=0.75$, and $\cos^{2}(60^{\circ}/2)=\cos^{2}30^{\circ}=0.75$ ✓.

**The factor of a half in the angle is the double cover.** The state lives in the sector, where the axis is a direction in $\mathbb{R}^{3}$; the state vector lives in the module, where the same ray is reached by a spinor and the spinor's angle is half the direction's. **The sector sees $\cos^{2}(\theta/2)=\tfrac12(1+\cos\theta)$, which is quadratic in the spinor and affine in the direction.**

## Step 6 — The Variance

**Definition and formula.**

$$
\bigl\langle\tilde H_\Psi^{2}\bigr\rangle-\bigl\langle\tilde H_\Psi\bigr\rangle^{2}=\bigl(1-r^{2}\cos^{2}\theta\bigr)\lvert\vec h_\Psi\rvert^{2}.
$$

**Proof.** $\tilde H^{2}=(h_t^{2}+\lvert\vec h\rvert^{2})e_t+2h_ti\vec h$, whose weight is $h_t^{2}+\lvert\vec h\rvert^{2}+2h_t\vec s\cdot\vec h$; subtract $(h_t+\vec s\cdot\vec h)^{2}$ and use $\vec s\cdot\vec h=r\lvert\vec h\rvert\cos\theta$. ∎

**The two factors are the two reasons for failing to predict**: a direction that is not the observable's ($\cos^{2}\theta<1$) and a radius below one ($r<1$). **The variance vanishes exactly at $r=1$ and $\cos^{2}\theta=1$**, which is the statement that only a pure state can be an eigenstate of anything. On its own axis a mixed state still has the residue $(1-r^{2})\lvert\vec h\rvert^{2}$.

### Worked case 9 — the variance, both ways

**Case 1's observable, case 3's state, on the same axis** ($\cos\theta=1$, $r=0.5$, $\lvert\vec h\rvert=0.5$): the formula gives $0.25(1-0.25)=0.1875$.

**Direct**: $\langle\tilde H^{2}\rangle=1.75$ and $\langle\tilde H\rangle^{2}=1.5625$, so the variance is $0.1875$ ✓. **At $r=0$ it is $\lvert\vec h\rvert^{2}=0.25$, its largest value; at $r=1$ it is zero.**

## Step 7 — Effects and POVMs

**An effect is an element of the order interval.**

$$
\tilde{\mathcal E}_\Psi=ae_t+i\vec w\in[0,e_t]\iff a\ge\lvert\vec w\rvert\ \text{and}\ 1-a\ge\lvert\vec w\rvert\iff0\le a\le1,\ \lvert\vec w\rvert\le\min(a,1-a).
$$

**The two inequalities are Step 3 applied twice**, to $\tilde{\mathcal E}\ge0$ and to $e_t-\tilde{\mathcal E}\ge0$. The interval is a double cone with apexes at $0$ and at $e_t$ and widest at $a=\tfrac12$; **the projections are its extreme points and no projection is in its interior.**

**A resolution of the unit is a measurement.** For $\{\tilde{\mathcal E}_k\}$ with $\tilde{\mathcal E}_k\ge0$ and $\sum_k\tilde{\mathcal E}_k=e_t$,

$$
p_k=\frac{\mathrm{Sc}\bigl(\tilde{\mathcal E}_k\tilde{Ϛ}\bigr)}{\mathrm{Sc}\tilde{Ϛ}}=a_k+\vec w_k\cdot\vec s_\Psi,\qquad \sum_k a_k=1,\qquad \sum_k\vec w_k=0 .
$$

**The sum of the $a_k$ is one and the sum of the $\vec w_k$ is zero because the resolution sums to $e_t$**, whose scalar part is one and whose vector part is zero. **This is the biquaternion form of a POVM, and it is a theorem, not an axiom.**

### Worked case 10 — a three-outcome POVM

**Take** $\vec s_\Psi=(0.3,0.4,0)$ and the three effects with $a=(0.5,0.25,0.25)$ and

$$
\vec w_1=0.25\,(0.6,0.8,0),\qquad \vec w_2=\vec w_3=-0.125\,(0.6,0.8,0).
$$

| check | value |
| --- | --- |
| $\sum a_k$ | $1$ ✓ |
| $\sum\vec w_k$ | $(0,0,0)$ ✓ |
| $\lvert\vec w_1\rvert\le a_1$ and $\le 1-a_1$ | $0.25\le0.5$ ✓ |
| $\lvert\vec w_2\rvert\le a_2$ and $\le1-a_2$ | $0.125\le0.25$ ✓ |
| $p_k=a_k+\vec w_k\cdot\vec s$ | $(0.625,\ 0.1875,\ 0.1875)$ |
| $\sum p_k$ | $1.0$ ✓ |

**The unsharpness is visible in the numbers**: the first effect has $a_1=\tfrac12$ and $\lvert\vec w_1\rvert=0.25$, so it is intermediate between the sharp projector ($\lvert\vec w\rvert=a=\tfrac12$) and the trivial effect ($\vec w=0$).

**What the interval does not supply is the post-measurement state.** The interval gives statistics and nothing else; the update needs Kraus operators, which the algebra does not fix. [Covariant Qubit Channels](../articles_physics/covariant-qubit-channels.html) supplies them and proves the two facts that matter here: **a completely positive map that is multiplicative is a conjugation** (Choi rank one $\iff$ a single Kraus operator $\iff$ $N$ preserved), because $\mathbb{B}$ is simple and its only two-sided ideals are $0$ and itself; **and so no channel is internal.** Irreversibility and non-multiplicativity are one statement: any map that contracts the ball must carry the destroyed information somewhere the algebra does not reach.

## Step 8 — Dynamics: Why the Generator Is Anti-Hermitian and Why $i$ Is Forced

### The flow

**The equation and the generator.**

$$
\dot{\tilde\Xi}=G\tilde\Xi,\qquad G=-\tilde Z\tilde H_{\Psi,\mathrm{ham}},\qquad \tilde Z^{2}=-e_t,\qquad \tilde Z=\pm i ,
$$

so that $G=\mp i\tilde H_{\Psi,\mathrm{ham}}$ and $\tilde\Xi(r'_t)=\exp(Gr'_t)\tilde\Xi(0)$. **Either root gives an anti-Hermitian $G$** — $G^{*}=+\tilde Z\tilde H_{\Psi,\mathrm{ham}}=-G$, because $\tilde Z^{*}=-\tilde Z$ — so the pair $\pm i$ is the pair of time arrows and not a degeneracy of the construction; the sign is fixed by which direction of $r'_t$ the evolution runs.

**Norm preservation is one line.**

$$
\frac{d}{dr'_t}2\,\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde\Xi\bigr)=2\,\mathrm{Sc}\bigl(\tilde\Xi^{*}(G^{*}+G)\tilde\Xi\bigr),
$$

which vanishes identically when $G^{*}+G=0$. **The generator is anti-Hermitian, and the statement is not postulated: it is imposed by the demand that the norm not change.**

### The theorem that forces $i$ into the centre

**Statement.** The norm $2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ is preserved for **every** $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$ exactly when $G$ is anti-Hermitian, and with $G=-\tilde Z\tilde Q_\Psi$ this is exactly

$$
\tilde Q_\Psi\tilde Z=\tilde Z\tilde Q_\Psi\qquad\text{for every }\tilde Q_\Psi\in\mathbb{B}_{\Psi},
$$

that is, $\tilde Z$ commutes with the whole sector, hence with the algebra the sector generates together with $i$ — that is, with $\mathbb{B}$ — so $\tilde Z$ lies in the centre $\mathbb{C}$, and with $\tilde Z^{2}=-e_t$ this gives $\tilde Z=\pm i$.

**The argument has a converse that is the interesting half.** Over the **real quaternions** $\mathbb{H}$ the Hermitian elements are the reals alone — too few to generate the algebra — so a non-central root such as $\vec e_x$ generates a norm-preserving flow for the Hamiltonians $\mathbb{H}$ admits. **Over the biquaternions the Hermitian elements are rich enough that the exceptional roots fail.** The complex numbers are therefore not a convenience of notation: **they are the smallest coefficient field in which a Hermitian generator is available and the unit is central.** This is the corpus's own argument, and it is the strongest structural statement in the state article.

### Worked case 11 — the norm conserved, and the norm that explodes

**Take** $\tilde H_{\Psi,\mathrm{ham}}$ of case 1, the speed one, and a random state vector $\tilde\Xi_0=(1+0i,\ 0.2+0.3i,\ 0,\ 0.1)$ with $2\,\mathrm{Sc}(\tilde\Xi_0^{*}\tilde\Xi_0)=2.28$.

| generator | $t=0$ | $t=0.5$ | $t=1$ |
| --- | --- | --- | --- |
| $G=-i\tilde H_{\Psi,\mathrm{ham}}$ (anti-Hermitian) | $2.280000000000$ | $2.280000000000$ | $2.280000000000$ |
| $G=+\tilde H_{\Psi,\mathrm{ham}}$ (Hermitian) | $2.28$ | — | $33.08$ |

**The first row is constant to twelve digits; the second explodes by a factor of fourteen in one unit of time.** The difference is one factor of $i$, and it is the difference between an oscillation and an exponential.

### Worked case 12 — the non-central root fails

**Take** $\tilde Z=\vec e_x$ and $\tilde H_{\Psi,\mathrm{ham}}$ of case 1: $[\tilde H_{\Psi,\mathrm{ham}},\vec e_x]$ has residual $0.8$, not zero. **With $\tilde Z=i$ the commutator vanishes identically (residual $0.0$).** So the exceptional root fails and the central one works, exactly as the theorem says.

### Remark — a factor of $i$ in the displayed equation

**The corpus's display in [States, Observables and the Born Weight](../articles_physics/states-observables-and-the-born-weight.html) is**

$$
i\,\frac{\partial}{\partial r'_t}\tilde\Xi=\tilde Z\,\tilde H_{\Psi,\mathrm{ham}}\tilde\Xi,\qquad \tilde Z^{2}=-e_t,\qquad \text{solution }\exp(Gr'_t),\qquad G=-\tilde Z\tilde H_{\Psi,\mathrm{ham}}.
$$

**Solving the equation gives $G=-i\tilde Z\tilde H_{\Psi,\mathrm{ham}}$, which with $\tilde Z=i$ is $G=+\tilde H_{\Psi,\mathrm{ham}}$ — Hermitian, and therefore norm-*increasing*.** The displayed *solution* is the correct one: $G=-\tilde Z\tilde H_{\Psi,\mathrm{ham}}$ with $\tilde Z=i$ is $-i\tilde H_{\Psi,\mathrm{ham}}$, anti-Hermitian, and it conserves the norm to twelve digits in worked case 11. **So the two displays differ by a factor of $i$, and the physics selects the second**: the equation consistent with the printed solution is

$$
i\,\frac{\partial}{\partial r'_t}\tilde\Xi=-i\,\tilde Z\,\tilde H_{\Psi,\mathrm{ham}}\tilde\Xi,\qquad\text{equivalently}\qquad \frac{\partial}{\partial r'_t}\tilde\Xi=-\tilde Z\tilde H_{\Psi,\mathrm{ham}}\tilde\Xi .
$$

**This is a typographical defect in the parent article and it does not affect any conclusion there**, because every later statement uses $G$'s anti-Hermiticity rather than the equation's exact form; but a reader who tries to verify the equation as printed will find the sign wrong, and that reader is the reason this remark exists.

## Step 9 — The Two Sectors Meet Exactly Once: The Reading

**Every observable is $i$ times a material element.** Since $i\,\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$, every $\tilde H_\Psi$ is uniquely $\tilde H_\Psi=iA$ with $A\in\mathbb{B}_{\Phi}$, namely $A=-i\tilde H_\Psi$ — which is the same element as Step 8's generator, $G=A$. **The observable's generator and the anti-Hermitian element behind it are one object.**

**The weight against the material element.**

$$
\langle iA\rangle_{\tilde{Ϛ}}=\frac{\mathrm{Sc}\bigl(\tilde{Ϛ}(iA)^{*}\bigr)}{\mathrm{Sc}\tilde{Ϛ}}=\frac{i\,\mathrm{Sc}\bigl(\tilde{Ϛ}A\bigr)}{\mathrm{Sc}\tilde{Ϛ}},
$$

**and the numerator is purely imaginary, so the factor $i$ makes the weight real.** The reason is the sectors: $\tilde{Ϛ}$ is Hermitian, $A$ is anti-Hermitian, so $\tilde{Ϛ}A$ is anti-Hermitian, so its scalar part is purely imaginary. **The $i$ of the map is exactly the $i$ that converts an imaginary scalar part into a real reading.**

**This is where the two sectors interact, and it is the only place.** An observable is an element of one sector; its material mirror is an element of the other; the weight pairs a state of one sector with an element of the other and the central $i$ is the conversion. **Energy is the scalar part of a material element** — the four-momentum's $E$ — and reading it requires an informational element to pair it with.

### Worked case 13 — the reading, with the imaginary numerator

**Case 1's observable and case 3's state.** $A=-i\tilde H_\Psi=-ie_t+(0.3,0.4,0)$.

$\mathrm{Sc}(\tilde{Ϛ}A)=-0.625i$; then $i(-0.625i)/0.5=+1.25$ ✓, real to $0$ imaginary part, and equal to $\langle\tilde H_\Psi\rangle$ computed directly. **The imaginary numerator and the $i$ in front are one mechanism seen twice.**

### The dissipative case is the same split

**The effective generator** with an eliminated channel is

$$
\tilde H_{\Psi,\mathrm{eff}}=\tilde H_{\Psi,\mathrm{ham}}-\tfrac{i}{2}\tilde\Gamma,\qquad \tilde\Gamma=\tilde\Gamma^{*}\ge0,
$$

that is $G=-i\tilde H_{\Psi,\mathrm{eff}}=-\tfrac12\tilde\Gamma-i\tilde H_{\Psi,\mathrm{ham}}$: **Hermitian part $-\tfrac12\tilde\Gamma$, anti-Hermitian part $-i\tilde H_{\Psi,\mathrm{ham}}$.** The squared norm obeys $\frac{d}{dr'_t}\langle\tilde\Xi\rangle_{*}=-\langle\tilde\Xi,\tilde\Gamma\tilde\Xi\rangle_{*}\le0$, so **the sign of $\tilde\Gamma$ decides loss against gain**, and an indefinite $\tilde\Gamma$ produces growth. **The anti-Hermitian part of an effective generator is not a new element of the algebra**: it describes the branch on which no jump has occurred, and the norm it loses is exactly the probability that a jump has occurred.

**The same warning on the state space.** With the Hilbert–Schmidt form $\langle X,Y\rangle_{\mathrm{HS}}=2\,\mathrm{Sc}(X^{*}Y)$, the commutator map $-i[\tilde H_{\Psi,\mathrm{ham}},\cdot]$ is anti-Hermitian and preserves the norm; **the jump part is generally neither Hermitian nor anti-Hermitian** (the corpus measures the smallest distance to either form as $1.24$ over random single-jump terms). So anti-Hermiticity marks the reversible generator and nothing else.

## Step 10 — The Group, and Why It Is $U(2)$

**Two forms, two groups, one intersection.**

$$
\mathrm{Sc}\bigl(\Gamma_{\tilde U}(\tilde X)^{*}\Gamma_{\tilde U}(\tilde X)\bigr)=\mathrm{Sc}(\tilde X^{*}\tilde X)\ \forall\tilde X\iff\tilde U^{*}\tilde U=e_t\iff\tilde U\in U(2),
$$

$$
\langle\Gamma_{\tilde U}(\tilde X)\rangle_{\natural}=\lvert N(\tilde U)\rvert^{2}\langle\tilde X\rangle_{\natural}\iff \lvert N(\tilde U)\rvert=1\iff\tilde U\in U(1)\cdot SL(2,\mathbb{C}).
$$

**Positivity alone survives every invertible congruence** — the eigenvalues of $\tilde U\tilde X\tilde U^{*}$ keep their signs — **and the slice survives only the unitary group. The state space is the intersection**, which is $U(2)$ and nothing larger.

**The physical content is a relativistic statement.** A boost is not unitary in this sense: it is $\exp(i\theta\vec u/2)$, Hermitian of unit $N$, and it moves a mixed state off the slice. **A preparation is Lorentz-covariant as a ray and not as a normalised state.**

### Worked case 14 — a boost, and the velocity-addition law

**Take** $\theta=0.5$ along $\vec e_x$ and case 3's state with $r=0.5$ on the same axis. The rotor is $\tilde U_{\mathrm b}=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec e_x$, Hermitian with $N=1$.

$\Gamma_{\tilde U_{\mathrm b}}(\tilde{Ϛ})=\tilde U\tilde{Ϛ}\tilde U^{*}$ evaluates to

$$
0.6941\,e_t+0.5425\,i\vec e_x ,
$$

whose scalar part is $0.6941$ — **not $\tfrac12$, so the image is not a state** — while $0.6941=\tfrac12(\cosh\theta+r\sinh\theta)$ exactly. Renormalised, the radius is

$$
r'=\frac{0.5425}{0.6941}=0.7815=\frac{r+\tanh\theta}{1+r\tanh\theta},
$$

**the velocity-addition law, to the last digit.** The mixed state's radius has *increased*, so the boost has made the state **more pure**, and in the limit of the speed of light it is pure — which is the same statement as $N=\tfrac14\gamma^{-2}$ falling with $\gamma$. Rapidity adds like a velocity and the ball is the Klein model.

## Step 11 — Two Readings That Are Not Steps

**Both are quoted in the corpus as readings of $N$ and neither adds a law.**

**Thermal.** The Gibbs state of $\tilde H_{\Psi,\mathrm{ham}}$ is the state with $\vec s_\Psi=-\tanh(\beta\lvert\vec h_\Psi\rvert)\vec u_\Psi$. Then $p_+=\tfrac12(1-\tanh(\beta\lvert\vec h\rvert))=1/(1+e^{2\beta\lvert\vec h\rvert})$ and $p_-/p_+=e^{2\beta\lvert\vec h\rvert}$, **the Boltzmann ratio of two levels split by $2\lvert\vec h\rvert$.** At small $\beta$, $\lvert\vec s\rvert\approx\beta\lvert\vec h\rvert$: **Curie's law.** The centre of the ball is the infinite-temperature state and the boundary is unreachable at finite temperature.

**Entanglement.** For a pure state of two carrier copies the reduced state of one copy is a state of the sector and its concurrence is $\mathcal{C}=2\sqrt{N}$. **A maximally entangled pair has $N=\tfrac14$ and $\mathcal{C}=1$; a product state has $N=0$ and $\mathcal{C}=0$.**

### Worked case 15 — Gibbs, Curie, and the Boltzmann ratio

**Take** $\beta=1.3$, $\lvert\vec h\rvert=0.5$. Then $\tanh(0.65)=0.5717$, $p_+=0.21417$, and $1/(1+e^{1.3})=0.21417$ ✓. The ratio is $3.6693$ and $e^{1.3}=3.6693$ ✓.

**Curie**: $\lvert\vec s\rvert/(\beta\lvert\vec h\rvert)$ is $0.7616$ at $\beta=2$, $0.9242$ at $\beta=1$, $0.9948$ at $\beta=0.25$ — **tending to one as $\beta\to0$, which is the linear regime.**

### Worked case 16 — concurrence

**Take** $\lvert\psi\rangle=\cos\alpha\lvert00\rangle+\sin\alpha\lvert11\rangle$, whose reduced state is $\tfrac12(e_t+i\cos2\alpha\,\vec e_z)$.

| $\alpha$ | $r=\cos2\alpha$ | $N$ | $2\sqrt N$ | $\sin2\alpha$ |
| --- | --- | --- | --- | --- |
| $\pi/4$ | $0$ | $0.25$ | $1.000$ | $1.000$ |
| $\pi/8$ | $0.7071$ | $0.125$ | $0.7071$ | $0.7071$ |
| $0$ | $1$ | $0$ | $0$ | $0$ |

**The middle row is the check that matters**: the concurrence of the pure pair equals $\sin2\alpha$ to four digits, and it is computed from the norm of the *mixed* half. **The mixedness of a half and the entanglement of the whole are one number.**

## Where the Construction Stops: Layer Two

**Every step above lives in $\mathbb{B}\cong M_2$.** The primordial action's scalar $\Xi$ is a Hermitian $4\times4$ of $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}$, and the construction does not transport to it. The reason is arithmetic and it is the same Sylvester criterion:

**For $2\times2$, positivity is $\operatorname{tr}\ge0$ and $\det\ge0$. For $4\times4$ it is not.** The matrix $\mathrm{diag}(-1,-1,1,1)$ has $\operatorname{tr}=0\ge0$ and $\det=1\ge0$ and is not positive. **So no pair of numbers can certify positivity at layer two, and there is no biquaternion analogue of the two-form criterion.**

**And $\Xi$ fails even the two-number test.** At the declared vacuum $\langle\Xi\rangle=v\,\mathrm{diag}(-3,1,1,1)$: $\operatorname{tr}=0$ and $\det=-3v^{4}<0$. **A negative determinant is a negative eigenvalue, so $\Xi$ is not a positive element and not a state**; it is an observable-valued field, and no choice of normalisation makes it a state.

**The bridge that exists is thin.** $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$ makes left multiplication a $\ast$-homomorphism, so a Hermitian element of $\mathbb{B}$ becomes a Hermitian $4\times4$ — verified, residual $0$ on random elements. **The image of the whole informational sector is a four-real-dimensional plane inside the sixteen of $\mathrm{Herm}(4)$**, and the other twelve directions are reached by no left multiplication at all. That plane is where the layer-one construction lives inside the layer-two theory, and it is the only place it lives.

## The Scorecard

| what a quantum theory needs | supplied by | the step | what it costs |
| --- | --- | --- | --- |
| observables with real spectra | $\mathbb{B}_{\Psi}$, $(i\vec u)^{2}=+e_t$ | $1$–$2$ | none |
| spectral projectors | the idempotents, a two-sphere | $2$ | **an axis must be declared** |
| a positive cone | $(\mathrm{Sc},N)$ and Sylvester | $3$ | none |
| states | the slice $\mathrm{Sc}=\tfrac12$ | $4$ | the value $\tfrac12$ is a convention |
| pure states as rays | $N=0$, zero divisors | $4$ | none — and the phase is *explained* |
| probabilities real, positive, normalised | the unique invariant pairing | $5$ | none |
| the rule's *form* | uniqueness of the trace form | $5$ | none |
| variance and uncertainty | the two factors of $(1-r^{2}\cos^{2}\theta)$ | $6$ | none |
| POVMs | the order interval $[0,e_t]$ | $7$ | none |
| unitary evolution | $G$ anti-Hermitian, $\tilde Z=\pm i$ | $8$–$9$ | **which $\tilde H_{\mathrm{ham}}$ is imported** |
| energy as a reading | $\tilde H_\Psi=iA$, the imaginary numerator | $9$ | none |
| relativistic covariance of the ray | $U(2)$ is the stabiliser of the slice | $10$ | a boost is not a symmetry of the state |
| **frequencies** | — | — | **imported: the Born rule** |
| **post-measurement state** | — | — | **imported: Kraus / collapse** |
| **the Hamiltonian** | — | — | **imported** |
| **the axis of a measurement** | — | — | **imported** |
| the interior metric | flat, not Bures | — | **not supplied** |
| two carriers | $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}$ is an assumption | — | **not a theorem** |
| $[x,p]$ | — | — | **not in the algebra** |

**The count is the conclusion.** Twelve rows are supplied, four are imported, three are absent. **A theory of the *structure* of quantum probability is what the algebra gives, and it gives it exactly; a dynamics, a measurement postulate and a composite structure are what it does not give, and no amount of algebra will.**

## Twelve Confusions, Each Corrected

**1. "An indefinite form cannot define a positive state."** Correct, and it is not asked to. Positivity is the pair: $2\,\mathrm{Sc}\ge0$ gives the sum of the eigenvalues and $N\ge0$ gives their product. Sylvester, in two dimensions.

**2. "But $N$ is the determinant, and a determinant can be positive for a non-positive matrix."** Only above $2\times2$. In two dimensions $\operatorname{tr}\ge0$ and $\det\ge0$ is *equivalent* to positivity, and that equivalence is exactly what fails at layer two.

**3. "A state is a vector, so the formalism needs a Hilbert space."** The state is an element; the vector is in the module, one rank-one map away, and the map loses the phase. **The phase is unobservable because it is central, and that is an explanation rather than a postulate.**

**4. "If a pure state has $N=0$, it is trivial."** $N=0$ is nullness for the *indefinite* form; the Hermitian norm is at its maximum, $\tfrac12$. Two forms, two verdicts, both true.

**5. "The Born weight should depend on the normalisation."** It is a ratio, so it does not; and $\mathrm{Sc}$ is the unique invariant functional, so there is nothing else to normalise by.

**6. "The probabilities are the squared overlap, so something is still postulated."** What is derived is reality, positivity, normalisation and the half-angle form. What is postulated is that these numbers are observed frequencies. **The corpus states both halves of that sentence in the same paragraph**, and a reader who takes only the second half will think the framework claims more than it does.

**7. "Positivity of a state and causality of a momentum are two conditions."** One inequality, two readings: $\lvert\vec s_\Psi\rvert\le1$ is $\lvert\vec v\rvert\le1$ under $\vec s_\Psi=-\vec v$.

**8. "The generator is anti-Hermitian by assumption."** It is anti-Hermitian because the unit is central, and the unit is central because a non-central root fails to commute with the sector. **Worked case 12 measures the failure: $0.8$.**

**9. "Why is the state's radius $\vec s_\Psi=-\vec v$ with a minus?"** Because the series uses $-i$ for the map from an object to its observable, the sign that makes a four-momentum's scalar part positive. **The minus sign in the Bloch vector and the plus sign of the energy are the same convention.**

**10. "The variance is the standard deviation of a distribution."** It is, and its two factors are structural: a wrong axis and a mixed preparation. **Only a pure state on the observable's axis has zero variance**, which is why only a pure state is an eigenstate.

**11. "Effects are a separate axiom."** They are the order interval of the cone, and the POVM sum rules follow from the resolution of the unit. **Worked case 10 checks all four sum rules.**

**12. "The primordial model's $\Xi$ is a state because it is Hermitian."** Hermitian is necessary and not sufficient, and at four-by-four neither trace nor determinant decides. $\Xi$'s vacuum has $\det<0$, so it is not positive, so it is not a state.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ | the observable: four reals, real scalar slot and imaginary vector slots |
| $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t- i\vec u)$ | the spectral projectors, a two-sphere, null and of scalar part $\tfrac12$ |
| $\eta_\pm=h_t\pm\lvert\vec h_\Psi\rvert$ | the two real eigenvalues; sum $2h_t$, product $N$ |
| $h_t\ge\lvert\vec h_\Psi\rvert$ | positivity: trace and determinant both non-negative |
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | the state: the cone at unit weight, $\lvert\vec s_\Psi\rvert\le1$ |
| $\mathrm{Sc}=h_t$, $N=h_t^{2}-\lvert\vec h\rvert^{2}$ | the sum and the product of the eigenvalues, in the algebra's own forms |
| $r=\lvert\vec s_\Psi\rvert$ | the radius; purity $\tfrac12(1+r^{2})$, impurity $\tfrac14(1-r^{2})$ |
| $\langle\tilde H_\Psi\rangle=h_t+\vec s_\Psi\cdot\vec h_\Psi$ | the Born weight, the unique pairing compatible with the product |
| $\tilde{\mathcal E}_\Psi\in[0,e_t]$ | an effect; a resolution of the unit is a POVM |
| $G=-i\tilde H_{\Psi,\mathrm{ham}}$ | the anti-Hermitian generator; norm-preserving |
| $\tilde Z=\pm i$ | the forced central root of $-e_t$ |
| $\tilde H_\Psi=iA$, $A\in\mathbb{B}_{\Phi}$ | the reading: an observable is $i$ times a material element |

## Where Each Step Is Proved

- The two forms, the trace, the determinant and the pairing: [Norm and Pairing Conventions](../articles_physics/norm-and-pairing-conventions.html).
- The sector split, the glyphs and the two readings: [Algebra and Element Conventions](../articles_physics/algebra-and-element-conventions.html).
- The observable, the state, the weight, the effects and the group: [States, Observables and the Born Weight](../articles_physics/states-observables-and-the-born-weight.html).
- The channels, the Kraus operators and the Choi rank: [Covariant Qubit Channels](../articles_physics/covariant-qubit-channels.html).
- The effective generator, the damping and the branch reading: [Energy and Information: Four Conservation Laws from One Identity](../articles_physics/energy-and-information-four-conservation-laws-from-one-identity.html).
- The spectral theorems: [the Hermitian case](../articles_maths/the-spectral-theorem-the-hermitian-case-and-the-sphere-of-idempotents.html), [the anti-Hermitian case](../articles_maths/the-spectral-theorem-the-anti-hermitian-case-and-the-two-imaginary-eigenvalues.html).
- The two halves, the Jordan and Lie structures and the positive cone: [Hermitian and Anti-Hermitian Elements](../articles_maths/hermitian-and-anti-hermitian-elements.html), [Hermitian Squares and the Algebraic Positive Cone](../articles_maths/hermitian-squares-and-the-algebraic-positive-cone.html).
- The spin-one carrier and the absence of projectors in $\mathbb{B}_{\Phi}$: [The Spin-One Anti-Hermitian Subspace](../articles_maths/the-spin-one-anti-hermitian-subspace.html).
- The obstructions that bound the construction: [What the Biquaternion Algebra Cannot Do](../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html).
- The inventory of which object is an element and which is not: [The Hermitian and Anti-Hermitian Inventory](./the-hermitian-and-anti-hermitian-inventory-and-the-biquaternion-test.html).
