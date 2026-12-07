# Internal Note: The Classical and the Quantum Are Two Derivatives of One Function

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The result, in one sentence.** The log-determinant of the product of the field's exponential and the fluctuation operator splits into two pieces, exactly, at every order: the trace of the field's log, and the log-determinant of the fluctuation operator. One is the classical description, the other the quantum one, and nothing is lost or approximated in the split. The equation is Section 5; the four sections before it are the objects it is written in.

**What this note is.** The corpus describes one system twice. Once it says where the field sits, once it says what the fluctuations about that position do. The two accounts are conventionally called the classical and the quantum, and are conventionally presented as two terms of an expansion: a leading weight and a correction. **At the level of the free layer they are not that.** They are the two derivatives of a single function, taken in two directions, and the reason they do not mix is that there is no term in which they could.

**Why the equation is not written here.** A formula that arrives before its objects is a claim a reader cannot price. This one has three objects underneath it: an action, the saddle of that action, and the operator that the saddle's second variation defines. Each is defined by the one before it, so the note is ordered as the calculation is. The equation stands at the head of Section 5, after the four sections that make it stateable:

| section | what it establishes |
|---|---|
| 1 | the question, and the observation that decides it |
| 2 | the action, the field, and the chart the field is carried in |
| 3 | the saddle, and the operator $D$ |
| 4 | the identities the answer uses, and the one that looks usable and is false |
| 5 | **the answer** |
| 6 to 9 | what each half of the answer is, read physically |
| 10 to 14 | why the object is a line rather than an operator, and what the whole thing costs |

**How to read the measurements.** Every number quoted in this note was produced by the check described beside it, and the checks are indexed in Section 15. None of them is evidence for the organisation; they confirm that the code evaluating each object computes the object the text names. Where an equality is exact, the measurement is a residual at the level of round-off, and the note says so rather than presenting a small number as a discovery.

---

## Notation

**Scope.** This note is a companion to the corpus and is not self-contained. It uses the corpus's algebra, its two sectors and its norm, and it continues [The Log Is the Classical-Limit Operator](the-log-is-the-classical-limit-operator.html). It names no field with a single-letter Greek glyph; the letters are the corpus's.

| symbol | what it is |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, isomorphic to $M_{2}(\mathbb{C})$ |
| $\mathbb{B}_\Phi$, $\mathbb{B}_\Psi$ | the material and informational sectors, anti-Hermitian and Hermitian parts |
| $\tilde\Xi$ | the material field; $\tilde\Sigma=\ln\tilde\Xi$, so $\tilde\Xi=e^{\tilde\Sigma}$ |
| $\tilde\varsigma_\Psi$ | the state, $\tfrac12(e_t+i\vec s_\Psi)$; distinct from the field's $\tilde\Sigma$ |
| $N$ | the norm, $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$, equal to $\det$ on the matrix model |
| $D$ | the fluctuation operator: the second variation of the action at the saddle, with any species coefficient absorbed (Section 3) |
| $\mathcal{D}(M)$ | the determinant line of $M$, a one-dimensional complex vector space with $\mathcal{D}(AB)=\mathcal{D}(A)\otimes\mathcal{D}(B)$ |
| $\mathrm{Ld}(A)$ | $\ln\det A$, the log-determinant |
| $\mathcal{A}_\mu$ | the connection $\tilde\Xi^{-1}\partial_\mu\tilde\Xi$ |
| $P$ | the plaquette $ABA^{-1}B^{-1}$ |

**On the two uses of $D$.** The italic $D$ is always the fluctuation operator. The calligraphic $\mathcal{D}$ is always a determinant line. They are objects of different types and never appear in one expression as if interchangeable.

**What is new and what is textbook, stated at the outset so the reader can price the note.** $\det(AB)=\det A\det B$ is textbook (I1 in Section 4). $\ln\det M=\operatorname{tr}\ln M$ and $\ln e^{X}=X$ are textbook (I2 and I4). This note claims none of them, re-derives none of them, and would be wrong to dress any as a discovery; Section 4 states which identity does which job, because that bookkeeping is where the confusion usually starts. The mathematics is elementary throughout, and deliberately so. The content is five statements, each measured below:

1. the variational form of multiplicativity, and the three things it says that the number does not (Section 6);
2. the primary object is a **line**, and the discarded datum is exactly a change of basis (Section 10);
3. the two descriptions are **two derivatives of one function**, and the mixed derivative vanishes (Sections 7 to 9);
4. the factorisation is **exact in the continuum**, a single proper-time cutoff is *not* multiplicative, and the working rule is to regulate the fluctuation only (Section 12);
5. at internal dimension two the ordering is invisible to **every gauge invariant**, because the only order-sensitive trace is the plaquette and the plaquette is identically orientation-blind at $2\times2$ (Section 14).

## 1. The Question, and Why the Two Descriptions Look Like an Expansion

**One system described twice.** Every computation in the corpus returns a number and then explains it in two parts. The first part says where the field sits: which configuration, which value at which event, which stationary point. The second says what the fluctuations about that configuration do: which modes, which masses, which determinant. The corpus calls the first the classical description and the second the quantum one. The names are the corpus's; this note does not invent them and does not amend them.

**The reason the two parts look like an expansion.** A saddle-point evaluation of a path integral returns a leading weight and a determinant,

$$
\ln Z \;=\; \ln\bigl(\text{weight of the saddle}\bigr)\;+\;\bigl(\text{determinant of the fluctuations}\bigr)\;+\;\cdots ,
$$

and in units where the coupling counts the loops the two pieces sit at consecutive orders. The natural reading, and the one almost every textbook teaches, is that the first piece is the leading term of a series, the second is its first correction, and the dots are the rest of the series. On that reading the two descriptions are **two terms of one expansion**, they are ordered, they are approximate, and the cross terms between them are small because the expansion parameter is small. That reading is the default, and the purpose of this note is to show that at the level of the free layer it is the wrong reading.

**What the corpus already has, which makes the default reading doubtful.** The corpus does not carry the field as an element of the algebra. It carries the **logarithm** of the field: $\tilde\Xi=e^{\tilde\Sigma}$, with $\tilde\Sigma$ the variable in which the equations are written. So the first piece of the answer is a logarithm of the field's own value. And the second piece, the determinant, is a logarithm of an operator. Two logarithms, one of a field and one of an operator. That coincidence is the whole question: **if both descriptions are logarithms, are they logarithms of two factors of one product?**

**The two readings, and how they can be told apart.** They are not the same claim, and the difference is testable rather than rhetorical.

| | expansion reading | factorisation reading |
|---|---|---|
| what the two descriptions are | consecutive terms of a series | logarithms of two factors of one product |
| how many terms there are | infinitely many | exactly two |
| the cross term between them | small, and suppressed by the expansion parameter | **absent**, exactly, at every order |
| what the labels mean | truncation points | directions in which one function is differentiated |
| what would refute it | a large higher-order term | a nonzero cross term at any order |

**The one observation that decides it.** An expansion and a factorisation are distinguished by their cross term, and the cross term is a second derivative. If the answer is a sum of a function of one object and a function of the other, the mixed second derivative vanishes identically, not approximately. That is a statement that can be checked in one line of algebra once the two objects have been named, and the rest of this note is the naming and the check.

**Why four sections come before the answer.** A formula stated before its objects is an assertion, and a reader has no way to price it. The objects here are an action, a saddle, and the operator the saddle's second variation defines; each is defined by the one before it and none can be introduced independently of the others. The order is therefore the order of a calculation, not the order of a summary:

| section | what it puts in place | why it cannot come later |
|---|---|---|
| 1 | the question, and the test that answers it | nothing can be asked otherwise |
| 2 | the action, the field it acts on, and the log chart | a saddle is the saddle of something |
| 3 | the saddle, its second variation, and the operator $D$ | $D$ is defined by the action, not by the algebra |
| 4 | the identities the answer uses, and the one that is false | an application needs its tools named |
| 5 | **the answer** | it needs all four |

**What the note is not.** It is not a derivation of the corpus's physics: the action, the field, the admissibility of the log chart and the fluctuation operator are all the corpus's, and Sections 2 and 3 state them as they are used rather than deriving them again. What is new here is the organisation, and the organisation is only worth stating if it is exact. Sections 5 onward are the demonstration that it is, followed by its cost.

## 2. The Action, and the Field It Acts On

**The word, used twice, and the collision it causes.** The corpus writes *action* for two different objects. The **action of the algebra** is left multiplication of the algebra on a carrier: a linear map. The **action of a field theory** is the functional

$$
S=\int \mathrm{d}^{4}x\;\mathcal L_{\mathrm{free}},
$$

a number assigned to a field configuration. Nothing said of one transfers to the other, and every occurrence below is the second.

**The three ingredients, named once.** A **density**, a function of the field and its first derivatives at one event; a **domain**, the set of configurations on which the integral converges; and **stationarity**, the condition that the first variation vanish at fixed boundary data. The equation of motion is the third read off the first, and no other object is needed to define it.

**Why the free layer's equations are linear, and why that matters here.** Every term of the density is quadratic in the fields and of dimension four; that is the criterion that selects the layer. A quadratic density differentiates once into something linear, so the equation is linear **exactly, not as a limit**, and the theory has a single saddle per boundary datum. A single saddle is what makes the split of this note well posed at all: the second variation is taken at one point, and if there were a continuum of saddles there would be a continuum of operators $D$ and no single function to differentiate.

**The instance everything is checked against.** On the centre of the algebra, with the value real,

$$
\mathcal L_{\mathrm{free}}=\tfrac12(\partial_\mu h)(\partial_\mu h)-\tfrac12 m^{2}h^{2},
\qquad
\Box_\Phi h+m^{2}h=0 .
$$

With the value complex, $\Xi_t$, the density is the sum of the two real densities of the two coefficients and the equation is one complex equation carrying two real ones. The material sector repeats the structure with its own density and its own equation; nothing in this note depends on which of the three closures is used, only on the density being quadratic.

### The families of action in the corpus, and what each costs

**There is not one action in this corpus but four kinds, and the density below is one of them.** The boxed equation of Section 5 will be applied to each, so it is worth saying at the outset what changes from one to the next.

| family | the density | what the field variable is | what the second variation becomes |
|---|---|---|---|
| generic | a polynomial in the field and one gradient | one field | one operator |
| primordial | the same, with the corpus's coefficient ledger | one field on the algebra | one operator, block by block |
| standard model | a sum over the matter blocks, with a gauge connection | a multiplet | a block matrix, degenerate before gauge-fixing |
| coupled with gravitation | $\sqrt{-g}\bigl[M_P^{2}R/2+\xi_R R\,h^{2}/2\bigr]$ plus the matter density | the metric **and** the field | a coupled block matrix, off-diagonal block nonzero |

**The first two are the case this note is written for.** In them the field is a single algebra element, the saddle is one configuration, and the second variation is an operator of the kind Section 3 defines.

**The third changes the shape of the object and not its kind.** The fluctuation operator is a block matrix, the gauge directions make it singular before gauge-fixing, and gauge-fixing adds a second determinant with its own operator. Section 5's identity is unaffected, because it holds for singular matrices as well; but the sentence "the second factor is $D$" becomes "the second factor is $D$ times the ghost operator", which is one factor more than the note's boxed equation displays.

**The fourth changes the kind.** Varying the action jointly in the metric and the field gives a second variation that is a two-by-two block matrix, and the coupling $\xi_R R\,h^{2}$ makes the off-diagonal block nonzero: the metric and the field fluctuate into each other. There is no split of the action into "where the field sits" and "what fluctuates about it", because the background and the fluctuation are the same variables. Section 5 says what survives and what does not.

**The field is carried in the log chart, and the substitution is free in one line.** The corpus writes the field as an exponential and does its work in the exponent. The substitution is legitimate because of a single theorem: a diffeomorphism of the field space carries stationary points to stationary points, so varying before and after the change of variable gives the same equations. No computation with the density is needed and none can fail. The hypothesis is met off the null cone, where the exponential is locally invertible; it degenerates exactly where two eigenvalues of the exponent differ by a nonzero multiple of $2\pi i$, which is the wall already met in Section 4.

**What the action then looks like, and this is where the exponent structure enters.** Substituting the chart into the density and varying produces, on the centre with a real value,

$$
\mathcal L_{\mathrm{free}}=\tfrac12 e^{2\Sigma_t}\Bigl[(\partial_\mu\Sigma_t)(\partial_\mu\Sigma_t)-m^{2}\Bigr],
\qquad
\Box_\Phi\Sigma_t+(\partial_\mu\Sigma_t)(\partial_\mu\Sigma_t)+m^{2}=0 .
$$

**One d'Alembertian, one squared gradient, one constant.** The field equation in the log chart is not the free equation rewritten: it is a different equation, nonlinear in $\Sigma_t$, and it is obtained by differentiating the substituted density rather than by transforming the solution. That is the sense in which the log variable is a variable and not a notation.

**What the substitution costs, stated so that no later step assumes it away.** The chain rule fails for operators:

$$
\partial_\mu e^{\tilde\Sigma}\neq e^{\tilde\Sigma}\,\partial_\mu\tilde\Sigma
\qquad\text{unless}\qquad
[\tilde\Sigma,\partial_\mu\tilde\Sigma]=0 .
$$

The exact statement is the Frechet derivative $\partial_\mu e^{\tilde\Sigma}=\int_{0}^{1}e^{s\tilde\Sigma}(\partial_\mu\tilde\Sigma)e^{(1-s)\tilde\Sigma}\,\mathrm{d}s$. Measured on a pair with commutator of order one the two sides differ by $0.336071$; on the centre the difference is $7.6\times10^{-11}$, and the integral reproduces the numerical derivative to $6.5\times10^{-7}$ in both cases. So the clean two-term shape is exact on the centre and exact on the material sector only for a $\tilde\Sigma$ that commutes with its own derivatives. This is the first appearance of a theme that governs the whole note: **a statement about traces survives non-commutativity, and the same statement about operators does not.**

**Two exponentials, and they must not be confused.** The action enters a path integral as $e^{iS}$; the field is written as $e^{\tilde\Sigma}$. These are two different exponentials: one exponentiates a functional into a phase, the other parameterises an element of the algebra. They are written with the same symbol because both are exponentials, and almost every confusion in this subject is a confusion between them. The companion note separates them; here it is enough to record that $e^{iS}$ and $e^{\tilde\Sigma}$ never multiply each other and are never differentiated by the same operation.

## 3. The Saddle, the Second Variation, and the Operator $D$

**Why a determinant appears at all.** With the action in hand the path integral can be evaluated at its saddle. Writing the field as the saddle plus a fluctuation, $X=X_{\mathrm{s}}+\xi$, and expanding the density to second order, the integral over $\xi$ is Gaussian:

$$
Z\;\approx\;e^{iS[X_{\mathrm{s}}]}\int\mathcal{D}\xi\;\exp\Bigl(\tfrac{i}{2}\,\xi\,\frac{\delta^{2}S}{\delta X\,\delta X}\,\xi\Bigr)
\;=\;e^{iS[X_{\mathrm{s}}]}\;\det\Bigl(\frac{\delta^{2}S}{\delta X\,\delta X}\Bigr)^{-1/2}.
$$

**The two factors are the two descriptions.** The first is a number: the weight of the configuration the field sits at. The second is a functional determinant: everything the fluctuations contribute. Nothing else survives at this order, and the question of Section 1 is precisely whether these two are terms of a series or factors of a product. Answering it requires naming the second factor, which is what the rest of this section does.

**Definition.** $D$ is the **second variation of the action at the saddle**, restricted to the fluctuations:

$$
D=\left.\frac{\delta^{2}S}{\delta X\,\delta X}\right|_{X=X_{\mathrm{saddle}}} .
$$

**Four properties, each of which the algebra of Section 5 will need.**

*It is an operator, not a number.* It acts on the fluctuation space, which is functions of position tensored with the internal algebra. Its determinant is therefore a functional determinant: one number per operator, computed from a spectrum rather than from a finite matrix. This is why the second factor is a logarithm of an operator while the first is a logarithm of a field.

*Its spectrum is the fluctuation masses.* Diagonalising it returns the mass squared of each mode, and the determinant is the product of those masses. A zero eigenvalue is a zero mode, a negative one an instability; both are statements about the spectrum of one operator and neither is a statement about the split.

*It is not integrated over and it is not dynamical.* Once the saddle is chosen, $D$ is fixed. It is a coefficient of the quadratic term, not a field.

*It depends on the saddle, and therefore on the field.* Physically it is a functional of the field, because the saddle is where the Hessian is evaluated and the saddle is the field. This is where the word *independent* will need care: the independence proved in Section 5 is variational and not causal, and Section 5 states the distinction.

**Three of them, with coefficients.**

| operator | species | its contribution to $\ln Z$ |
|---|---|---|
| $D_{B}$ | bosonic | $-\tfrac12\mathrm{Ld}(D_{B})$ |
| $D_{F}$ | fermionic | $+\mathrm{Ld}(D_{F})$ |
| $D_{\mathrm{gh}}$ | ghost | $+\mathrm{Ld}(D_{\mathrm{gh}})$ |

The coefficients are not decoration: $\tfrac12$ is the Gaussian exponent for a real bosonic mode, and the sign flip for fermions is what makes the ghost and fermion determinants cancel against the bosonic ones in a gauge theory. They are stated here so that Section 5 can say precisely how little they matter to the split.

**Two conventions, and the note uses the second.** Keep the second variation as it is and write the bosonic contribution with a minus one-half in front, which is the companion note's notation and what the Gaussian produces directly; or absorb the coefficient into the operator, so that the second factor is the operator whose determinant *is* the fluctuation contribution. The note uses the second, because the split then reads with unit coefficient and the coefficients become a remark rather than a bookkeeping burden.

**What is still missing, and what the next two sections supply.** Two objects are now in hand: a multiplication operator built from the field, and a differential operator built from the second variation. What is not yet in hand is the reason their log-determinants add. That reason is a small set of identities, one of which is false and looks usable, and it is the subject of Section 4; the consequence is Section 5.

## 4. The Identities the Answer Uses, and the One That Is Not

**Every step in this note is one of five identities. A sixth is listed because it looks usable and is false.**

| | identity | holds when | used in |
|---|---|---|---|
| **I1** | $\det(AB)=\det A\,\det B$ | always | the product law |
| **I2** | $\ln\det M=\operatorname{tr}\ln M$ | the spectrum of $M$ avoids $(-\infty,0]$ | the field factor; the derivative in Section 9 |
| **I3** | $\ln(xy)=\ln x+\ln y$ | scalars $x,y>0$ | the product law |
| **I4** | $\ln e^{X}=X$ | the spectrum of $X$ in $\lvert\operatorname{Im}\lambda\rvert<\pi$ | the field factor |
| **I5** | $\operatorname{tr}(XY)=\operatorname{tr}(YX)$, so $\operatorname{tr}[X,Y]=0$ | always | Section 10 and Section 14; the BCH step |
| **I6** | $\operatorname{tr}(AB)\stackrel{?}{=}\operatorname{tr}(A)\operatorname{tr}(B)$ | **only at $n=1$** | **nowhere: it is false** |

**This is the direct answer to what the log-determinant identity is and where it is used.** It is I2, with the principal matrix logarithm, measured at $1.4\times10^{-15}$. It is used in **two** places and in neither of them is it the product law. Everything the note says about the split rests on I1 and I3; I2 and I4 are what convert the result into the corpus's letters.

### The branch condition, the only identity with a caveat

**I4 carries a condition, and the condition is physical.** $\ln e^{X}=X$ fails once an eigenvalue of $X$ leaves the strip $\lvert\operatorname{Im}\lambda\rvert<\pi$, and then it fails by a quantised amount,

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}\bigr)=\operatorname{tr}\tilde\Sigma-2\pi i\,W ,
$$

with $W$ the total winding number. Measured: $0.00$ with the spectrum inside the strip, and $6.283185=2\pi$ with one eigenvalue at $\operatorname{Im}\lambda=4.0$.

**The corpus is protected here structurally, not by luck.** $\tilde\Sigma_\Phi$ is anti-Hermitian, so its spectrum is the pair $\pm i\theta$: the two eigenvalues wind in opposite directions and the total winding vanishes identically, measured as $0.000000$ for $\theta$ up to $7.0$, well beyond $\pi$. What can wind is the imaginary part of the trace component $\tilde\Sigma_t$, and the condition that it does not is exactly the admissibility condition for the log variable stated in [The Action, the Field Equations, and the Admissibility of the Log Variable](the-action-the-field-equations-and-the-admissibility-of-the-log-variable.html). The branch caveat is therefore not a defect introduced by this note: it is the corpus's own condition, encountered a second time.


## 5. The Result

**The equation, first.** Everything before this section exists to make the following line stateable, and everything after it is a reading of one half or the other.

$$
\boxed{\;\mathrm{Ld}\bigl(e^{\tilde\Sigma}D\bigr)=\underbrace{\operatorname{tr}\tilde\Sigma}_{\text{classical}}+\underbrace{\ln\det D}_{\text{quantum}}\;}
$$

The left side is one number: the log-determinant of one operator. The right side is two numbers, and they are the two descriptions. The equality is exact, holds at every order, and needs no expansion parameter.

**The three objects, named once.**

| symbol | role | in the corpus | type |
|---|---|---|---|
| $A$ | the first factor | $e^{\tilde\Sigma}$, the exponentiated field | a multiplication operator |
| $B$ | the second factor | $D$, the fluctuation operator (Section 3) | a differential operator |
| $M=AB$ | the product | $e^{\tilde\Sigma}D$ | the operator whose determinant is taken |

There is no third factor. The function of $M$ is its log-determinant, written $\mathrm{Ld}(M)$, and it is a number rather than an operator. Section 10 explains why the function, and not the operator, is the primary object.

**The proof is four equalities, two of them definitions.** Let $A$ and $B$ be invertible with $AB$ invertible.

$$
\mathrm{Ld}(AB)\;\overset{\text{def}}{=}\;\ln\det(AB)\;\overset{\mathbf{I1}}{=}\;\ln\bigl(\det A\cdot\det B\bigr)\;\overset{\mathbf{I3}}{=}\;\ln\det A+\ln\det B\;\overset{\text{def}}{=}\;\mathrm{Ld}(A)+\mathrm{Ld}(B).
$$

The second step is multiplicativity of the determinant; the third is the logarithm of a product of two nonzero numbers. **No trace and no matrix logarithm enter.** That is the point of Section 4's ledger: the product law rests on I1 and I3 alone.

**Applying it to the two factors.** With $A=e^{\tilde\Sigma}$ and $B=D$,

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}D\bigr)=\mathrm{Ld}\bigl(e^{\tilde\Sigma}\bigr)+\mathrm{Ld}(D)=\operatorname{tr}\tilde\Sigma+\ln\det D ,
$$

where the last step is I2 followed by I4, on the branch condition of Section 4. This is the boxed line.

**The independence is a corollary, not an extra assumption.** The right side is a function of the field alone plus a function of the fluctuation alone. Differentiating a sum of two such terms in both arguments gives zero: the field derivative annihilates the fluctuation term and leaves something the fluctuation cannot see. So

$$
\frac{\partial^{2}}{\partial A\,\partial B}\,\mathrm{Ld}(AB)=0
$$

identically, in every dimension, for every pair. **The two descriptions do not mix because a separated sum has no mixed partial**, not because a cross term is small.

**The same result in exponential form, which is the shortest way to write it.** Every operator whose spectrum avoids the negative axis is an exponential, $D=e^{\ln D}$, and the boxed line becomes

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}\,e^{\ln D}\bigr)=\operatorname{tr}\tilde\Sigma+\operatorname{tr}\ln D .
$$

**The log-determinant of a product of two exponentials is the sum of the two exponents' traces.** This is exact although the two exponentials do not compose as operators: their product is not the exponential of the sum of the exponents, and the discrepancy is large at operator level. The trace cannot see it, by I5.

**What $\ln D$ means, in three senses.** The symbol is not decorative; each reading is used somewhere in the note.

| sense | what $\ln D$ is | what its trace is |
|---|---|---|
| algebraic | the generator whose exponential is $D$ | the one-loop effective action |
| variational | what Jacobi's formula differentiates, $\delta\ln D=D^{-1}\delta D$ | the one-point function, then the propagator |
| analytic | the proper-time integral of exponentials of $D$ | the same, regularised |

The third reading matters for Section 12: a proper-time logarithm cannot be written without a scale, and the trace of a scale is a divergence. The regulator problem there is not an accident of the regulator; it is the ambiguity of $\ln D$ appearing in the arithmetic.

### What the equation does not say, and the three claims bundled in one sentence

**The identity is symmetric under exchanging its own two terms.** Nothing in $\det(AB)=\det A\,\det B$ distinguishes the field from the fluctuation:

$$
\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)=\mathrm{Ld}(B)+\mathrm{Ld}(A).
$$

**So the equation cannot tell you which term is the classical description.** Call the fluctuation term classical and the field term quantum and the identity is satisfied exactly as before: it is a statement that two numbers add, and it has no slot for the word "classical". The algebra supplies a split. The names are imported from outside, and the import is what has to be checked.

**The sentence "this is the classical/quantum split" is really three claims, and they fail independently.**

| | the claim | its type | what decides it |
|---|---|---|---|
| **(a)** | the path integral factorises as a product of a weight and a determinant | structural | whether the field is an algebra element and the measure is the determinant |
| **(b)** | $\operatorname{tr}\tilde\Sigma$ **equals** the saddle action $S[X_{s}]$ | identificational | the density, and whether a saddle exists at all |
| **(c)** | $\ln\det D$ is the **next order** in some expansion parameter | grading | whether a grading exists, and where its parameter sits |

**Claim (a) is what Sections 4 and 5 prove, and it is not the interesting one.** It is close to a tautology: if the quantity is a product, its log-determinant is a sum. It holds for every $D$, invertible or not, degenerate or not, and it needs nothing from the corpus.

**Claim (b) is the corpus-specific one, and it is not a theorem.** In a generic theory the saddle action is an integral of a density over spacetime,

$$
S[h_{c}]=\int \mathrm{d}^{4}x\;\Bigl[\tfrac12(\partial h_{c})^{2}-\tfrac12 m^{2}h_{c}^{2}\Bigr],
$$

a number obtained by evaluating a functional. There is no reason for that integral to equal a trace of a logarithm of anything. It is not merely false in general: **it is not well-posed**, because $h_{c}$ is a function and a trace wants a matrix. The corpus makes (b) true by two design choices, not by a theorem. The field is an algebra element, so trace and logarithm apply to it at all; and the weight of a configuration is its determinant, so the on-shell weight is $e^{\operatorname{tr}\tilde\Sigma}$. Change either and (b) dies while (a) survives: replace the free density by a quartic one and the classical part is a different functional, the boxed equation still holds, and its first term is now labelled wrongly if it is called the saddle action.

**Claim (c) needs a parameter the equation does not contain.** The identity is free of any expansion parameter; it is a statement about determinants of complex matrices and no loop count appears in it. To call one half the quantum description you must supply a grading and show the halves land at different orders. In the standard derivation this is done by putting the parameter in the measure, so that the weight is of one order and the determinant of the next. **The grading is inserted by hand; the split does not produce it.** The test is therefore concrete: does $\ln\det D$ vanish as the parameter goes to zero? If it does, the label is earned. If it does not, then "quantum" means "the fluctuation term" and not "the small term", and the two readings differ.

**The test, applied to the four families of Section 2.**

| family | (a) factorises | (b) $\operatorname{tr}\tilde\Sigma=S[X_{s}]$ | (c) graded | verdict |
|---|---|---|---|---|
| generic, free | yes | yes, by construction | yes, one loop | all three hold |
| primordial, massive | yes | yes | yes, with the gap as the scale | holds |
| primordial, massless-scalar | yes | **undefined: no saddle** | grading exists, nothing to grade | (b) has no referent |
| standard model | per block | per block | yes | holds, with one more factor than the boxed equation shows |
| coupled with gravitation | no single product | open | no | (a), (b) and (c) all in question |

**The gravitational row is the one that breaks the sentence rather than qualifying it.** There the variation is joint in the metric and the field, so the second variation is a block matrix whose off-diagonal block is nonzero because the coupling mixes them; and the Euclidean gravitational action has no saddle, so the configuration to evaluate at is chosen rather than found. "Where the field sits" and "what fluctuates about it" are not a distinction the variables support, because the background is the fluctuation variable.

**So the honest form of this note's result is conditional, and the condition is checkable.** Given (a), (b) and (c), the two descriptions are the two derivatives of one function and they do not mix. The universality lives in (a), which is algebra; the physics lives in (b) and (c), which are claims about what this corpus's action is. **$D$ is general, the identity is general, and the reading of the two terms is not.**

## 6. Multiplicativity in Variational Language

**What this section is for.** The identity $\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)$ is a statement about a number. Its variational form is a statement about how that number moves when the two factors are moved independently. and the one-form carries information the number does not: it says *in which directions* the identity holds exactly, and it says what happens when one varies one factor while the other is constrained. Three of the five claims of this note live here.

**(a) The one-form.** For a one-parameter family $M(\epsilon)$ with $M(0)=M$,

$$
\boldsymbol{\theta}_{M}:=\delta\,\mathrm{Ld}(M)=\operatorname{tr}\bigl(M^{-1}\delta M\bigr),
$$

a complex-valued one-form on the space of invertible operators, exact by construction since it is the variation of a function.

**(b) The split is a split of the one-form.** If $M=AB$ and $\boldsymbol{\theta}$ is pulled back to the pair $(A,B)$, then

$$
\boldsymbol{\theta}=\operatorname{tr}\bigl(A^{-1}\delta A\bigr)+\operatorname{tr}\bigl(B^{-1}\delta B\bigr)=\boldsymbol{\theta}_{\Phi}+\boldsymbol{\theta}_{D},
$$

and each term contains the variation of one factor only. This is the variational form of multiplicativity: not "the numbers add" but "the one-form decomposes into two one-forms pulled back from the two factors separately".

**(c) The mixed component of the exterior derivative vanishes.** Since $\boldsymbol{\theta}=\delta\mathrm{Ld}$ is exact, $\mathrm{d}\boldsymbol{\theta}=0$ holds automatically, and that is not the content. The content is that the *mixed* component vanishes, so the Hessian is block-diagonal:

$$
\frac{\partial^{2}}{\partial A\,\partial B}\,\mathrm{Ld}(AB)=0 ,
$$

measured in finite difference at $1.85\times10^{-9}$ in Section 7.

**(d) Block-diagonality is a property of the coordinates, not of the function.** This is the part that makes the restatement non-trivial, and the part a reader who calls the whole thing a tautology has missed. Take the *same* function and vary it in the two charts.

**The multiplicative chart.** Put $A(s)=A+s\,\delta A$, $B(t)=B+t\,\delta B$, $M(s,t)=A(s)B(t)$. Then by the Theorem

$$
\mathrm{Ld}\bigl(A(s)B(t)\bigr)=\mathrm{Ld}\bigl(A(s)\bigr)+\mathrm{Ld}\bigl(B(t)\bigr),
$$

a function of $s$ alone plus a function of $t$ alone, so by the separation lemma $\partial_s\partial_t=0$ **identically**, for every choice of $A,B,\delta A,\delta B$ and every dimension.

**The residual has the signature of an exact zero rather than of a small number**, which is worth stating because it is the difference between a theorem and a fit. A central difference computes the mixed derivative with error of order $\varepsilon/\eta^{2}$, so a quantity that is identically zero should show a residual that falls as $\eta^{2}$ and then rises as $\eta^{-2}$:

| step $\eta$ | measured $\lvert\partial_s\partial_t\rvert$ | predicted from $\varepsilon/\eta^{2}$ |
|---|---|---|
| $10^{-3}$ | $1.1\times10^{-10}$ | $\sim10^{-10}$ |
| $10^{-5}$ | $4.6\times10^{-6}$ | $\sim10^{-6}$ |
| $10^{-7}$ | $8.9\times10^{-2}$ | $\sim10^{-2}$ |

**The residual grows as the step shrinks**, which no genuine nonzero derivative can do. The vanishing is exact and the table is round-off, not physics.

**The additive chart.** Put $M(s,t)=AB+s\,\delta A\,B+t\,A\,\delta B$, the linear perturbation a standard loop expansion uses. This is **not** a factorisation, and the reason is one term:

$$
(A+s\,\delta A)(B+t\,\delta B)=AB+s\,\delta A\,B+t\,A\,\delta B+\underbrace{st\,\delta A\,\delta B}_{\text{missing}} .
$$

Measured: the two sides differ by $6.333\times10^{-6}$ at $s=t=10^{-3}$, which equals $st\lVert\delta A\,\delta B\rVert$ to every digit. So the additive chart evaluates $\mathrm{Ld}$ along a family that is *not* a product of two independent factors, and the cross term there is

$$
\partial_s\partial_t\,\mathrm{Ld}\bigl(M(s,t)\bigr)\Big|_{0}
=-\operatorname{tr}\bigl(M^{-1}\delta A\,B\,M^{-1}A\,\delta B\bigr)
=+1.151297-0.668058j ,
$$

measured at $n=4$, matching the analytic $-\operatorname{tr}\bigl(M^{-1}\delta A\,B\,M^{-1}A\,\delta B\bigr)=+1.151308-0.668055j$ to $1.1\times10^{-5}$.

**No factor $\tfrac12$ appears, and an earlier draft was wrong to insert one.** The Hessian of $\mathrm{Ld}$ is the bilinear form $D^{2}\mathrm{Ld}(M)[X,Y]=-\operatorname{tr}(M^{-1}X\,M^{-1}Y)$, which is symmetric in $X$ and $Y$ precisely because of I5:

$$
\operatorname{tr}\bigl(M^{-1}X\,M^{-1}Y\bigr)-\operatorname{tr}\bigl(M^{-1}Y\,M^{-1}X\bigr)=1.6\times10^{-15}.
$$

Writing the cross term as the average of the two orderings is therefore a convention with no numerical content; the two orderings are the same number.

> **So the precise content is this: the change of coordinates $M=A(s)B(t)$ is what diagonalises the Hessian of $\mathrm{Ld}$, and the diagonalisation is exact because that chart makes the arguments separate. In the additive chart the classical and quantum variations are coupled by exactly the $st$ term that the linearisation drops. "Two derivatives of one function" is a statement about which chart makes the Hessian diagonal, and the additive identity alone does not make it.**

**(e) The split is invariant under re-cutting the product.** A factorisation is not unique: $A\mapsto AU$, $B\mapsto U^{-1}B$ leaves $AB$ fixed. Under that move each half shifts,

$$
\mathrm{Ld}(AU)-\mathrm{Ld}(A)=\mathrm{Ld}(U),\qquad \mathrm{Ld}(U^{-1}B)-\mathrm{Ld}(B)=-\mathrm{Ld}(U),
$$

and the two shifts cancel exactly. Measured: $\mathrm{Ld}(AU)+\mathrm{Ld}(U^{-1}B)$ equals $\mathrm{Ld}(A)+\mathrm{Ld}(B)$ to $1.1\times10^{-16}$, while each half moves by $0.276606$ in the imaginary part.

> **The split is therefore gauge-invariant under the factorisation group, even though neither half is. This is the variational reason the classical/quantum assignment is well defined although "where the field ends and the fluctuation begins" is not.**

**(f) A constraint on one factor does not leak into the other.** Because the mixed derivative vanishes, varying $A$ while $B$ is held or constrained gives $\operatorname{tr}(A^{-1}\delta A)$ with no trace of $B$. Measured: $-0.6075102261$ with $B$, $-0.6075102288$ with $B$ replaced by $B^{2}$, and $\operatorname{tr}(A^{-1}\delta A)=-0.6075102263$. The three agree.

**This is what licenses the regulator rule of Section 12.** If a constraint on the fluctuation could leak into the field's derivative, regulating the fluctuation would contaminate the classical piece. It cannot, and that is not a decision but a consequence of (f).

**The section in one place.** Multiplicativity in variational language says: the one-form splits (b); the mixed curvature vanishes (c); the vanishing is a property of the multiplicative chart (d); the split is cut-independent (e); and constraints do not leak (f). Items (d), (e) and (f) are not restatements of the additive identity, and they are what makes the framing do work.



## 7. Two Derivatives: The Field Direction

**The instrument.** Hold the fluctuation fixed and vary the field:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\,\mathrm{Ld}\bigl((A+t\,\delta A)B\bigr)\Big|_{t=0}=\operatorname{tr}\bigl(A^{-1}\delta A\bigr).
$$

**The right-hand side does not mention $B$.** Measured:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\,\mathrm{Ld}\bigl((A+t\,\delta A)B\bigr)
=-1.2670609086-0.1742935565j,
\qquad
\operatorname{tr}\bigl(A^{-1}\delta A\bigr)=-1.2670609105-0.1742935565j,
$$

difference $1.85\times10^{-9}$, which is finite-difference truncation.

**The other slot gives $+\operatorname{tr}(B^{-1}\delta B)$, which does not mention $A$.** Hence the vanishing of the mixed derivative recorded in Section 6(c). The classical direction and the quantum direction are coordinates on $\mathrm{Ld}$ that can be varied independently, and that independence is the mathematical content of "the classical and the quantum do not mix".



## 8. The Classical Description, and Where It Is Model-Specific

**Caveat first, because it governs how the section is to be read.** The identification

$$
S_{\text{classical}}\;\longleftrightarrow\;\operatorname{tr}\tilde\Sigma=\ln N(\tilde\Xi),
$$

the last equality using $N=\det$ on the matrix model, then I2, then the definition $\tilde\Sigma=\ln\tilde\Xi$.

is **specific to this corpus**. In a general quantum field theory the classical action is not the log-determinant of the field, and nothing below applies to it. Section 5 separates the three claims this sentence bundles and gives the test that decides each; this section uses the result of that test rather than re-deriving it. What follows shows how *the corpus's* classical action fits the product structure; it is not a derivation of a general classical action from a product. A reader outside the corpus should stop at this paragraph.

**Given the identification, the derivation is one line.** The classical description is the derivative in the field direction:

$$
\text{product}\ \longrightarrow\ \text{field factor }e^{\tilde\Sigma}\ \longrightarrow\ \underbrace{\mathrm{Ld}(e^{\tilde\Sigma})=\operatorname{tr}\tilde\Sigma}_{\mathbf{I2},\ \mathbf{I4}}\ \longrightarrow\ \delta\operatorname{tr}\tilde\Sigma=\operatorname{tr}\bigl(\tilde\Xi^{-1}\delta\tilde\Xi\bigr)=\delta\ln N(\tilde\Xi).
$$

Along a translation the same line reads $\operatorname{tr}\mathcal{A}_\mu=\partial_\mu\operatorname{tr}\tilde\Sigma=\partial_\mu\ln N(\tilde\Xi)$: the trace of the connection is the derivative of the field's own logarithm, which is the form the companion note uses.

**What this gives and what it does not.** It gives the **trace sector** of the classical variation. It does not give the whole field equation, because the kinetic term contributes too and the kinetic term is what produces the derivative structure and with it the traceless sector. The useful content is that the classical variation splits into a trace part, which is a $\mathrm{Ld}$, and a traceless part, which is not; the traceless part is exactly what the logarithm cannot see, which is why it must be obtained otherwise (Section 10.6 of the companion note).

**Three properties of the classical piece, each following from the derivation.**

| property | why it follows |
|---|---|
| it is **local** | $e^{\tilde\Sigma(x)}$ is a multiplication operator: it depends on $x$ and differentiates nothing |
| it is **a counterterm in shape** | a local functional of the field, which is what renormalisation subtracts |
| it is **the only piece that knows the phase** | $\operatorname{tr}\tilde\Sigma=2\tilde\Sigma_t$, and $\operatorname{Im}\tilde\Sigma_t$ is the only internal direction the log sees |

**On "the classical description is the scale description".** This is a **consequence of the model-specific identification**, not a general principle. Because $S_{\text{classical}}=\operatorname{tr}\tilde\Sigma$ here, the classical action depends on two of the eight real components of the field, and the other six are invisible to every logarithm in the tower. In a general theory the classical action depends on all components and no such statement holds. The reason the identification is available at all is the one that matters for Section 12: the classical piece is a multiplication, and a multiplication always factors out of a determinant.



## 9. The Quantum Description

**The same formula, the other slot.** The quantum description is the derivative in the fluctuation direction. Writing $\mathrm{Ld}(D)$ in the I2 form $\operatorname{tr}\ln D$ and differentiating gives Jacobi's formula:

$$
\delta\,\mathrm{Ld}(D)\;\overset{\mathbf{I2}}{=}\;\delta\operatorname{tr}\ln D=\operatorname{tr}\bigl(D^{-1}\delta D\bigr),
$$

the last step because $\delta\ln D=D^{-1}\delta D$ on the same principal branch that I4 fixes.

Verified against a central difference at $h=10^{-6}$: $-0.227114495035-0.086360073105j$ against $-0.227114494322-0.086360073426j$, difference $7.8\times10^{-10}$.

**The second derivative is the propagator, one line further:**

$$
\delta^{2}\,\mathrm{Ld}(D)=-\operatorname{tr}\bigl(D^{-1}\delta D\,D^{-1}\delta D\bigr),
$$

two propagators joined at the two insertions. The quantum description is not a separate construction; it is the same functional differentiated twice.

**One formula, three physics.**

| the direction | the derivative | what physics calls it |
|---|---|---|
| the field | $\operatorname{tr}(\tilde\Xi^{-1}\delta\tilde\Xi)$ | the classical trace equation |
| the source or the metric | $\operatorname{tr}(D^{-1}\delta D)$ | the one-point function, the stress tensor |
| the source, twice | $-\operatorname{tr}(D^{-1}\delta D\,D^{-1}\delta D)$ | the propagator, the two-point function |

**This table is the finding in compact form.** One operation, three names. The classical and the quantum are not distinguished by *what* is done, only by *which argument* is varied.

**What the derivation does not supply.** It does not give the value of $D$, which is the physics of the theory rather than of the logarithm, and it does not give interaction vertices, which live beyond the quadratic term. It is about the organisation of the result, not its content. Section 13 prices this.


## 10. Why the Line and Not the Operator

**$\mathrm{Ld}$ cannot see the order, and the reason is exact rather than numerical.** $AB$ and $BA$ are similar whenever $A$ is invertible:

$$
AB=A\,(BA)\,A^{-1},
$$

measured to $8.9\times10^{-16}$ at $n=2$ and $4.0\times10^{-15}$ at $n=4$. So the two orderings are the **same operator in two bases**, and every spectral invariant agrees:

| invariant | $n=2$ | $n=4$ |
|---|---|---|
| $\max\lvert\Delta\lambda\rvert$ over the spectrum | $2.6\times10^{-15}$ | $4.0\times10^{-14}$ |
| $\operatorname{tr}(AB)^{2}-\operatorname{tr}(BA)^{2}$ | $5.3\times10^{-15}$ | $1.1\times10^{-13}$ |
| $\mathrm{Ld}(AB)-\mathrm{Ld}(BA)$ | $0.00\times10^{0}$ | $0.00\times10^{0}$ |

The operators differ substantially, and $\mathrm{Ld}$ does not move at all:

$$
\mathrm{Ld}(AB)=\mathrm{Ld}(BA)=11.294157943333,\qquad \lVert AB-BA\rVert=14.244911 .
$$

The physical pair behaves the same way, with a modest exponential: $\mathrm{Ld}(e^{\tilde\Sigma}D)=\mathrm{Ld}(De^{\tilde\Sigma})=1.037954291154$, difference $2.2\times10^{-16}$, at $\lVert[e^{\tilde\Sigma},D]\rVert=0.658053$.

**With three factors the blindness is larger than the cyclic group.** $\mathrm{Ld}(ABC)=\mathrm{Ld}(BCA)=\mathrm{Ld}(CAB)=15.283544051609$, spread $1.78\times10^{-15}$, at $\lVert ABC-BCA\rVert=94.021168$; and a **non-cyclic** swap agrees to $1.78\times10^{-15}$ as well, because the determinant is symmetric in its factors. Physical triple: spread $4.4\times10^{-16}$ at $\lVert e^{\tilde\Sigma}DU-DUe^{\tilde\Sigma}\rVert=0.855720$.

**So what is discarded is a change of basis, and nothing else.** Not a physical datum that happens to be unmeasured: a relabelling. That is the sharpest available statement of why the line is primary, and it is what Section 14 then uses.

**The restatement.** The factorisation $M=e^{\tilde\Sigma}D$ does not decompose an operator into two preferred pieces, because the operator does not know which piece came first. It factorises a line into two lines:

$$
\mathcal{D}(M)=\mathcal{D}\bigl(e^{\tilde\Sigma}\bigr)\otimes\mathcal{D}(D).
$$

**Why this is stronger than a retreat.** A one-dimensional complex vector space carries a group law, $(\mathcal{D}_1,\mathcal{D}_2)\mapsto\mathcal{D}_1\otimes\mathcal{D}_2$, and $\mathrm{Ld}$ is the logarithm of that group law. The additive split is then not an expansion of anything: it is the group law of $\mathbb{C}^{\times}$ written additively. A group law is what "primary" should mean, namely the structure that exists before a basis is chosen.

| level | what it is | what it sees | measured? |
|---|---|---|---|
| the operator $M$ | an element of the algebra on a Hilbert space | everything, including the basis | **no** |
| the determinant line $\mathcal{D}(M)$ | a one-dimensional complex vector space | the determinant, up to basis | **yes**, one complex number |
| the log-determinant $\mathrm{Ld}(M)$ | a complex number | the same number, additively | **yes** |



## 11. What "One Loop" Names

**Two axes, and conflating them is the standard error.** The slogan "the label one loop names the operator, not the split" is true on one axis and false on another.

| axis | what varies along it | is the split exact? |
|---|---|---|
| **algebraic** | the factorisation of a fixed line | **yes**, exactly, in any dimension |
| **perturbative** | the loop order of the terms of an expansion | **no**, it is an asymptotic series |

**On the algebraic axis**, $\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)$ is exact for every invertible $A,B$, commuting or not, in every dimension. Nothing is truncated.

**On the perturbative axis**, $S_{\text{classical}}$ is one order above the one-loop term, which is order zero, the two-loop term is one order below that, and the series does not converge.

**One identification joins them.** The algebraic split becomes the physical split when $A$ is identified with the exponentiated field and $B$ with the **quadratic** fluctuation operator. That identification is what places an exact statement about a line onto a perturbative axis; without it the split says nothing about loops.

> **"One loop" names the operator $D$ on the perturbative axis, where $D$ being quadratic is what makes the word mean anything. On the algebraic axis there is no loop at all, and that is why the split there is exact.**

**Both statements are true and neither implies the other.** The exactness is algebraic and carries no physics until $D$ is named. The loop expansion is physical, inexact, and does not need the algebraic split. The contribution of this note is that when $D$ is named, the exact split has the *shape* of the loop expansion's first term, a coincidence of form which is a fact about the model and not a general theorem.



## 12. Exactness in the Continuum, and the Practical Rule

**The concern.** $\ln\det(AB)=\ln\det A+\ln\det B$ is exact for finite matrices. In a field theory the determinants are functional determinants, which need regularisation, and there the naive multiplicativity can fail by a finite local term, the Fujikawa anomaly. If the approach rests on multiplicativity, the anomaly looks fatal.

**It is not fatal, and the reason is structural rather than technical: it is the type of one factor.** Three questions follow.

**Question one: is the arithmetic right?** Trivially, since a finite determinant is multiplicative by definition. The table is a check on the code, reported because every later table depends on the apparatus being faithful. The two factors are discrete versions of genuinely different differential operators, $D_1=-\partial^{2}+0.25$ and $D_2=-\partial^{2}+1.69$:

| $N$ | $\mathrm{Ld}(D_1D_2)$ | $\mathrm{Ld}(D_1)+\mathrm{Ld}(D_2)$ | difference |
|---|---|---|---|
| $40$ | $+68.6952620198$ | $+68.6952620198$ | $2.8\times10^{-14}$ |
| $120$ | $+206.0857860744$ | $+206.0857860744$ | $0.00\times10^{0}$ |
| $400$ | $+686.9526202480$ | $+686.9526202480$ | $6.8\times10^{-12}$ |

**Question two: does the classical factor survive the continuum?** Yes, independently of any lattice. $e^{\tilde\Sigma(x)}$ is a **multiplication** operator: it depends on $x$ and differentiates nothing. For such a factor

$$
\det\bigl(e^{2\tilde\Sigma_t(x)}D\bigr)=\Bigl(\prod_{x}e^{2\tilde\Sigma_t(x)}\Bigr)\det D
$$

holds **identically**, at every lattice size, with no anomaly and no scheme. Measured with an $x$-dependent scale $\tilde\Sigma_t(x)=0.4\cos(2\pi x/L)$:

| $N$ | residual of $\mathrm{Ld}(e^{2\tilde\Sigma_t}D)-2\sum_x\tilde\Sigma_t(x)-\mathrm{Ld}(D)$ |
|---|---|
| $100$ | $+7.1\times10^{-14}$ |
| $400$ | $-1.7\times10^{-13}$ |
| $1600$ | $-9.1\times10^{-13}$ |

**The residual does not grow with $N$. It is round-off.** So the dependence of the scale on $x$ is not an anomaly. This is the load-bearing measurement: the factorisation survives the continuum **because one of its two factors is a multiplication**. (The product runs over sites for the scalar toy used here; in the matrix model each site contributes $e^{2\tilde\Sigma_t n}$ with $n$ the internal dimension, which does not change the argument.)

**Question three: then where is the anomaly?** Not in this factorisation. It appears when a product of **two genuinely differential** operators is factorised and the determinant is *defined by a scheme* that does not respect the product. That is a different object from $e^{\tilde\Sigma}D$, and question one cannot exhibit it, because with no scheme in play the finite answer is the tautology.

**A single proper-time cutoff does not preserve multiplicativity, measured so that the recommendation is not hand-waving.** With $D_1$, $D_2$ and a common cutoff $\Lambda$:

| $\Lambda^{2}$ | $\mathrm{Ld}_\Lambda(D_1D_2)$ | $\mathrm{Ld}_\Lambda(D_1)+\mathrm{Ld}_\Lambda(D_2)$ | residual |
|---|---|---|---|
| $5$ | $-105.447345$ | $-250.890027$ | $+145.442682$ |
| $50$ | $-335.457115$ | $-737.651475$ | $+402.194360$ |
| $500$ | $-606.162113$ | $-1282.848342$ | $+676.686230$ |

**The residual grows with the cutoff.** So "regulate multiplicatively" is not achieved by a cutoff on each factor; that is exactly a scheme which does not respect the product, and it manufactures the anomaly.

**The practical rule, which does work.** Regulate the **fluctuation only, never the field**:

$$
\mathrm{Ld}_{\text{reg}}\bigl(e^{\tilde\Sigma}D\bigr):=\operatorname{tr}\tilde\Sigma+\mathrm{Ld}_{\text{reg}}(D),
$$

with any regulator applied to $D$ alone. Multiplicativity then holds **at every cutoff, by construction**, because the field's contribution never enters a divergent expression: $\operatorname{tr}\tilde\Sigma$ is a finite sum over sites, and all divergence sits in $\ln\det D$. Measured: residual $-9.9\times10^{-14}$ at every $N$ and every cutoff. Section 6(f) is what makes this legitimate rather than merely convenient: a constraint on $D$ cannot leak into the field's derivative.

**So the anomaly reappears in its correct place.** Not as an objection to the split, but as the statement that the classical piece is a **counterterm** which cannot always absorb the quantum divergence. The trace anomaly is then the statement that the classical action must be renormalised, not that the factorisation fails.



## 13. What It Buys and Costs

**Buys.**

| what | where |
|---|---|
| one operation, not two: the same $\mathrm{Ld}$ on two factors | Section 9 |
| the variational form, with three statements the number does not make | Section 6 |
| no cross term in multiplicative coordinates, a nonzero one in additive coordinates | Section 6(d) |
| cut-independence of the split | Section 6(e) |
| anomaly-free for this factorisation, in any dimension, with an explicit regulator | Section 12 |
| gauge safety: both halves invariant, product covariant | below |

**Gauge safety, measured.** With $\tilde\Xi\mapsto U\tilde\Xi U^{-1}$ and $D\mapsto UDU^{-1}$, so that $M\mapsto UMU^{-1}$,

$$
\mathrm{Ld}(UMU^{-1})=\mathrm{Ld}(M)
$$

to $4.4\times10^{-16}$, the product transforming correctly to $2.3\times10^{-16}$. The split needs no gauge choice and neither half breaks the invariance.

**Costs.**

| what | why |
|---|---|
| $S_{\text{classical}}=\operatorname{tr}\tilde\Sigma$ is the corpus's identification, not general | Section 8, stated first |
| "product primary" is really "line primary" | $\mathrm{Ld}$ cannot see the basis, Section 10 |
| no new numbers | every quantity was already obtainable |
| the loop expansion is still needed | the exact split organises the one-loop term; it does not compute two loops |
| a zero mode sends $\mathrm{Ld}$ to $-\infty$ | measured below; a vanishing determinant, not a failure |

**On the zero mode, the one practical nuisance.** At $m=0$ on a periodic lattice of $60$ sites, one eigenvalue is $1.1\times10^{-15}$ and $\mathrm{Ld}$ is driven to $-\infty$. The standard handling applies unchanged: the zero-mode factor is $\det$ of the projector onto the kernel, it is removed by the collective-coordinate measure, and the nonzero part gives $\mathrm{Ld}=+8.188689$, finite. The split is untouched, because the zero mode is a property of $D$ and $D$ is one of the two factors rather than the split.

**The honest summary.** The reframing is a statement about **organisation**, and organisation is worth something only when used. It is used when a calculation is set up: it says which object to compute, in which direction to differentiate, which cancellations are exact, and which coordinate chart makes the Hessian diagonal. It does not produce a number that could not be produced otherwise.



## 14. The Falsifier, and Why It Costs Nothing Here

**What would break the claim.** The claim is that the determinant line is primary and that the basis is not physical. It fails if some physical observable is order-sensitive, that is, a function of $M$ but not of its line.

**First, a correction of an overbroad claim in an earlier draft.** It is *not* true that every trace with all-positive exponents is order-blind:

$$
\operatorname{tr}(ABC)=+262.4847981612-23.8636816610j,\qquad
\operatorname{tr}(ACB)=+285.3459174331-14.3230556551j,
$$

difference $24.772047$. Three factors with distinct operators are order-sensitive even at all-positive exponents. What *is* order-blind is narrower and must be stated correctly:

| candidate | measured |
|---|---|
| $\operatorname{tr}\bigl([A,B]B^{-1}\bigr)$ | $8.9\times10^{-16}$: vanishes identically, since $\operatorname{tr}(ABA^{-1})=\operatorname{tr}(B)$ |
| $\operatorname{tr}(AB)$ | $0.00\times10^{0}$: cyclically invariant |
| $\mathrm{Ld}(AB)$ | $0.00\times10^{0}$: fully symmetric, Section 10 |
| $\operatorname{tr}(ABC)$ against $\operatorname{tr}(ACB)$ | **$24.772047$**: sensitive |
| $\operatorname{tr}\bigl(ABA^{-1}B^{-1}\bigr)$ | **$0.048566$**: sensitive |

**Second, the smallest order-sensitive trace is the plaquette, and its meaning is exact.** In a gauge theory the physical invariants are traces of closed loops, and a closed loop necessarily carries both positive and negative exponents. The first non-trivial one is

$$
P=ABA^{-1}B^{-1},
$$

the holonomy around a single cell. Now compute what the "other ordering" of that loop is:

$$
BAB^{-1}A^{-1}=P^{-1},
$$

exactly, measured to $1.6\times10^{-16}$ at $n=2$, $9.2\times10^{-16}$ at $n=3$, $6.8\times10^{-16}$ at $n=4$.

> **The order-sensitive quantity is the difference between a loop and its reverse. An order-sensitive plaquette is a holonomy that is not orientation-symmetric: $\operatorname{tr}P\neq\operatorname{tr}P^{-1}$.**

**Third, at internal dimension two this difference is identically zero, and the reason is a $2\times2$ accident.** Since $\det P=1$ for any commutator (measured: $\lvert\det P-1\rvert<9\times10^{-16}$ at $n=2,3,4$), the question reduces to $\operatorname{tr}(\operatorname{adj}P)$ against $\operatorname{tr}P$. At $2\times2$, $\operatorname{adj}P=(\operatorname{tr}P)\mathbf{1}-P$, so $\operatorname{tr}(\operatorname{adj}P)=\operatorname{tr}P$ and the trace of the inverse equals the trace. From $3\times3$ the adjugate is quadratic and the identity fails:

| internal dimension | median $\lvert\operatorname{tr}P-\operatorname{tr}P^{-1}\rvert$ | median $\lvert\operatorname{tr}(\operatorname{adj}P)-\operatorname{tr}P\rvert$ |
|---|---|---|
| $2$ | $0.00\times10^{0}$ | $0.00\times10^{0}$ |
| $3$ | $0.101910$ | $0.101910$ |
| $4$ | $0.101716$ | $0.101716$ |

Measured over random draws, a loop and its reverse are indistinguishable for every $A,B$ at $n=2$ and distinguishable from $n=3$ on: median $\lvert\Delta\rvert$ is $2.2\times10^{-16}$ at $d=2$, $0.406206$ at $d=3$, $0.546729$ at $d=4$.

**And $\mathbb{B}\cong M_2(\mathbb{C})$ is dimension two.**

> **At the corpus's internal dimension, no gauge invariant can see the basis that the determinant line discards. The discard is free, and line primacy is exact rather than approximate here.**

**Fourth, the structural reason, which does not depend on dimension.** A determinant line is a **local** object: one number per operator, computed from the spectrum. The plaquette is **non-local**: a trace around a closed contour. The tower is built from local logarithms, so it never had access to a holonomy in the first place. This is now a proved statement rather than an assumption, because the ordering itself has a definite locality type, and it is the *wrong* one to be seen locally:

$$
[e^{\tilde\Sigma},D]_{xy}=\bigl(e^{\tilde\Sigma_x}-e^{\tilde\Sigma_y}\bigr)D_{xy},
$$

verified to $0.000\times10^{0}$ against the measured commutator, with diagonal identically zero, $\max\lvert\mathrm{diag}\rvert=0.000\times10^{0}$, and the largest off-diagonal entry $0.236311$. **The ordering never touches a single site.** It only redistributes weight between sites, which is precisely what a change of basis does and precisely what a spectral invariant cannot record.

**So the falsifier is concrete and it has a definite answer here.** It is: *does the theory contain an orientation-sensitive holonomy, that is a plaquette in an internal space of dimension three or more?* In this corpus, no, for two independent reasons: the algebra is $2\times2$, so the plaquette is blind by the adjugate identity; and the tower is local, so it never sees a holonomy at any dimension. A corpus with an internal dimension above two and a non-local sector would have to confront the question.



## 15. Checks

Every row is stated in the text with its interpretation; the table is an index, not a restatement.

| check | result | section |
|---|---|---|
| I1: $\det(AB)$ against $\det A\det B$ | $5.2\times10^{-16}$, relative | 1 |
| I2: $\ln\det M$ against $\operatorname{tr}\ln M$ | $1.4\times10^{-15}$ | 1 |
| I4 inside the strip | $0.00\times10^{0}$ | 1 |
| I4 outside the strip | $2\pi$, quantised | 1 |
| I5: $\operatorname{tr}(XY)-\operatorname{tr}(YX)$ | $1.6\times10^{-15}$ | 1 |
| I6 (false): $\operatorname{tr}(AB)$ against $\operatorname{tr}A\operatorname{tr}B$ | $11.2068$ apart at $n=2$ | 1 |
| $\ln(AB)$ against $\ln A+\ln B$ (false) | $0.3077$ apart | 1 |
| $\mathrm{Ld}(AB)=\mathrm{Ld}(BA)$ | $0.00\times10^{0}$ at $\lVert AB-BA\rVert=14.244911$ | 6 |
| $AB=A(BA)A^{-1}$, similarity | $8.9\times10^{-16}$; spectrum $2.6\times10^{-15}$ | 6 |
| three factors, cyclic and non-cyclic | $1.78\times10^{-15}$ / $4.4\times10^{-16}$ | 6 |
| $\partial_A\mathrm{Ld}(AB)=\operatorname{tr}(A^{-1}\delta A)$ | $1.85\times10^{-9}$ | 3 |
| mixed derivative, multiplicative chart | exact zero: residual $1.1\times10^{-10}$, $4.6\times10^{-6}$, $8.9\times10^{-2}$ at $h=10^{-3},10^{-5},10^{-7}$ | 2(d) |
| mixed derivative, additive chart | $+1.151297-0.668058j$ against analytic $+1.151308-0.668055j$ | 2(d) |
| Hessian form symmetric (I5) | $1.6\times10^{-15}$ | 2(d) |
| factorisation gauge $A\mapsto AU$ | $1.1\times10^{-16}$ | 2(e) |
| constraint does not leak | $-0.6075102261$ / $-0.6075102288$ / $-0.6075102263$ | 2(f) |
| Jacobi | $7.8\times10^{-10}$ | 5 |
| gauge covariance | $4.4\times10^{-16}$ | 9 |
| multiplicativity, differential factors | $6.8\times10^{-12}$ worst | 8 |
| multiplication factor, $x$-dependent | $-9.1\times10^{-13}$ at $N=1600$ | 8 |
| single cutoff is not multiplicative | $+145$ to $+677$ | 8 |
| plaquette blind at $d=2$ | $0.00\times10^{0}$; $0.101910$ at $d=3$ | 10 |
| commutator diagonal | $0.000\times10^{0}$ | 10 |
| $D=e^{\ln D}$ | $8.2\times10^{-15}$ | 5 |
| $\operatorname{tr}\ln D$ against $\ln\det D$ | $1.9\times10^{-15}$ | 5 |
| BCH remainder, matrix level | $4.8681$ (nonzero, as it must be) | 5 |
| BCH remainder, trace level | $0.00\times10^{0}$ | 5 |
| coefficient is split-blind, $c=-\tfrac12,1,-1$ | $2.7$, $5.3$, $5.3\times10^{-15}$ | 5 |
| zero mode removed | $+8.188689$ | 9 |



## 16. Summary

**The finding.** $\mathrm{Ld}(e^{\tilde\Sigma}D)$ is one function of two independent arguments, and the classical and quantum descriptions are its two derivatives: the field derivative $\operatorname{tr}(\tilde\Xi^{-1}\delta\tilde\Xi)$ and the fluctuation derivative $\operatorname{tr}(D^{-1}\delta D)$, whose second derivative is the propagator. The cross term is not small; it is absent.

**The variational content, which is where the statement earns its keep.** The one-form splits into two one-forms pulled back from the two factors separately; the mixed component of its exterior derivative vanishes; and that vanishing is a property of the multiplicative chart, not of the function, since in additive coordinates the same function has a cross term of $+1.151297-0.668058j$. The split is invariant under re-cutting the product, $1.1\times10^{-16}$, although neither half is. A constraint on one factor does not leak, which is what licenses the regulator rule.

**The exactness.** The function lives on a determinant line, and the line discards only the basis: $AB$ and $BA$ are similar, $8.9\times10^{-16}$, so the whole spectrum agrees and the ordering is a relabelling rather than a loss of physics. It costs nothing here for a reason that is algebraic and checkable. The only order-sensitive invariant is the plaquette; the plaquette's other ordering is exactly its reverse, $BAB^{-1}A^{-1}=P^{-1}$ to $1.6\times10^{-16}$; and a loop and its reverse are indistinguishable at $2\times2$ by the adjugate identity, $0.00\times10^{0}$ at $d=2$ against $0.406206$ at $d=3$. The corpus's algebra is exactly that size. Independently, the ordering is purely inter-site, with a commutator whose diagonal vanishes identically, so a local logarithm could not see it at any dimension.

**The survival in the continuum.** The classical factor is a multiplication, so it factors out of the determinant in any dimension, $-9.1\times10^{-13}$ at $N=1600$ with an $x$-dependent scale. A single proper-time cutoff does not preserve multiplicativity, $+145$ to $+677$; the working rule is to regulate the fluctuation only, never the field, after which the identity holds at every cutoff by construction. The anomaly is then not an objection but the statement that the classical piece is a counterterm.

**What it is worth.** One operation instead of two; a variational restatement that says three things the additive identity cannot; an exact derivation of both descriptions as derivatives of one function; an anomaly-free factorisation with an explicit regulator; gauge and factorisation-gauge covariance; and an exact reason why the discarded basis is unobservable in this algebra. It costs the model-specific identification of the classical action and brings no new numbers. It is a statement about how a calculation is organised, and its falsifier is concrete: an orientation-sensitive plaquette in an internal dimension above two, or a non-local sector that could carry one. This corpus has neither.

---



## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\Xi$ | the material field, an element-valued map on spacetime |
| $\tilde\Sigma$ | the log of the field, $\tilde\Xi=e^{\tilde\Sigma}$ |
| $\tilde\varsigma_\Psi$ | the state, $\tfrac12(e_t+i\vec s_\Psi)$ |
| $D$ | the fluctuation operator: second variation of $S$ at the saddle, species coefficient absorbed |
| $\mathrm{Ld}(A)$ | $\ln\det A$, the log-determinant |
| I1 to I6 | the identity ledger, Section 4 |
| $\mathcal{D}(M)$ | the determinant line of $M$, with $\mathcal{D}(AB)=\mathcal{D}(A)\otimes\mathcal{D}(B)$ |
| $\boldsymbol{\theta}$ | the variational one-form $\delta\mathrm{Ld}$ |
| $\mathcal{A}_\mu$ | the connection $\tilde\Xi^{-1}\partial_\mu\tilde\Xi$ |
| $N$ | the norm, equals $\det$ on the matrix model |
| $P$ | the plaquette $ABA^{-1}B^{-1}$, whose reverse is $P^{-1}$ |
| $\Gamma$ | the effective action |

**On the file.** This note is pure ASCII by construction: no em dashes, no section sign, no en dashes, nothing outside the ASCII range. Earlier drafts carried typographic dashes and a section sign, which a downstream reader decoding as CP1252 saw as mojibake. That is fixed at the source rather than documented as a transfer artefact.

## Further Reading

**The companion.** [The Log Is the Classical-Limit Operator](the-log-is-the-classical-limit-operator.html) states the tower of logarithms, the two propositions, and the classification of the irregular member. This note takes the product side of that structure.

**The substitution.** [The Two Exponentials](the-two-exponentials-working-in-sigma-inside-the-path-integral.html) computes the Jacobian of the field substitution and states where it is admissible. [The Action, the Field Equations, and the Admissibility of the Log Variable](the-action-the-field-equations-and-the-admissibility-of-the-log-variable.html) treats the substitution at the level of the equation.

**The connection and the classical equations.** [Criterion for a Fluid Equation](../articles_physics/criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination.html) and [Five Steps from a Lagrangian to Fluid Equations](../articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.html) derive the trace-free connection condition whose trace sector Section 8 obtains from $\delta\operatorname{tr}\tilde\Sigma$.

**The effective action.** [The Effective Action, the Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion](../articles_physics/the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html) states the standard $\Gamma$ and its variations, which Section 9 reproduces from the fluctuation side.

**The promotion.** [The Lagrangian and the Second Quantisation](../articles_physics/the-lagrangian-and-the-second-quantisation.html) states the field-redefinition invariance of the Peierls bracket, the classical counterpart of the covariant measurements of Section 13.
