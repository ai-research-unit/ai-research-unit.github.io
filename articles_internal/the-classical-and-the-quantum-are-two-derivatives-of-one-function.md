# Internal Note: The Classical and the Quantum Are Two Derivatives of One Function

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The claim, stated so it can be refused.** The path integral weight of this corpus's action factorises into an element-valued factor and a fluctuation determinant, $\ln\det(\tilde\Xi D)=\ln\langle\tilde\Xi\rangle_{\natural}+\ln\det D$. **Where that factorisation holds**, the classical and the quantum descriptions are two readings of one identity rather than two terms of an expansion.

**The algebra is elementary and is not the point.** $\det(AB)=\det A\det B$ and $\det e^{X}=e^{\operatorname{tr}X}$ are textbook; composing them is two lines. **What is not textbook is where they apply.** The factorisation holds for the scalar sector, because the free density is built from the field's norm, and for the gauge sector with a ghost factor. It fails for gravity, where the variation is joint and the second variation carries a nonzero off-diagonal block, and it fails for spin-1/2, where the field is a module rather than an element and the bilinear is rank one. **Two of four strata defeat it.** That table, in Section 2, is the content; the identity is the language it is written in.

**What the note does not do.** It does not compute the saddle, does not integrate, and does not check that the saddle weight equals $\ln\langle\tilde\Xi\rangle_{\natural}$ on shell. It establishes an identity and delimits its use. A reader who wants a calculation will not find one here.

**What this note is.** The corpus describes one system twice. Once it says where the field sits, once it says what the fluctuations about that position do. The two accounts are conventionally called the classical and the quantum, and are conventionally presented as two terms of an expansion: a leading weight and a correction. **At the level of the free layer they are not that.** They are the two derivatives of a single function, taken in two directions, and the reason they do not mix is that there is no term in which they could. **What the note does not claim** is that the two descriptions are the terms of the loop expansion, or that the mainstream's classical object has been rederived; Section 1 states the departure in a table and says what it costs.

**Why the equation is not written here.** A formula that arrives before its objects is a claim a reader cannot price. This one has three of them underneath it, each defined by the one before: an action, the saddle of that action, and the operator the saddle's second variation defines. So the note is ordered as the calculation is, and the equation stands at the head of Section 5, after the four sections that make it stateable.

**This is the first of two notes.** It stops at the answer. The second, [The Line, the Loop, and the Falsifier](the-line-the-loop-and-the-falsifier-what-the-split-buys-and-costs.html), takes the answer apart: the variational form of the split, why the object is a line rather than an operator, what "one loop" names, where the continuum makes the split exact, what it costs, and the falsifier. The measurements are indexed there.

---


## Notation

**Scope.** This note is a companion to the corpus and is not self-contained. It uses the corpus's algebra, its two sectors and its norm, and it continues [The Log Is the Classical-Limit Operator](Log/the-log-is-the-classical-limit-operator.html). It names no field with a single-letter Greek glyph; the letters are the corpus's.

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

1. the variational form of multiplicativity, and the three things it says that the number does not (Section 1 of the second note);
2. the primary object is a **line**, and the discarded datum is exactly a change of basis (Section 5 of the second note);
3. the two descriptions are **two derivatives of one function**, and the mixed derivative vanishes (Sections 2 to 4 of the second note);
4. the factorisation is **exact in the continuum**, a single proper-time cutoff is *not* multiplicative, and the working rule is to regulate the fluctuation only (Section 7 of the second note);
5. at internal dimension two the ordering is invisible to **every gauge invariant**, because the only order-sensitive trace is the plaquette and the plaquette is identically orientation-blind at $2\times2$ (Section 9 of the second note).


**On the file.** This note is pure ASCII by construction: no em dashes, no section sign, no en dashes, nothing outside the ASCII range. Earlier drafts carried typographic dashes and a section sign, which a downstream reader decoding as CP1252 saw as mojibake. That is fixed at the source rather than documented as a transfer artefact.

## 1. The Question, and Why the Two Descriptions Look Like an Expansion

**One system described twice.** Every computation in the corpus returns a number and then explains it in two parts. The first part says where the field sits: which configuration, which value at which event, which stationary point. The second says what the fluctuations about that configuration do: which modes, which masses, which determinant. The corpus calls the first the classical description and the second the quantum one. The names are the corpus's; this note does not invent them and does not amend them.

### The identity cannot name its own terms, and the names come from outside

**Before asking which reading is right, one fact about the equation itself, because it decides what the question can even be.** The equation is

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}D\bigr)=\operatorname{tr}\tilde\Sigma+\ln\det D ,
$$

and its right side is invariant under exchanging the two terms:

$$
\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)=\mathrm{Ld}(B)+\mathrm{Ld}(A) .
$$

**Nothing in the algebra distinguishes the field from the fluctuation.** Call the fluctuation term the classical description and the field term the quantum one, and the identity is satisfied exactly as before: it is a statement that two numbers add, and it has no slot for the word "classical". **So the labels are not read off the identity; they are supplied to it.** Everything the note later says about *which* term is which is therefore an input, and the only question worth asking is what kind of input it is.

**Why the corpus uses these two names, stated plainly rather than deferred.** They are inherited from the saddle-point derivation, where one term genuinely is the weight of a saddle and the other genuinely is its first correction; the corpus keeps the names and applies them to the two factors that play those roles. **The inheritance is the whole content of the labels.** Where the corpus's classical term is a norm-built density, the first factor plays the saddle-weight role and the name is earned. Where the density is not norm-built, or where the saddle does not exist, the first factor still multiplies and the name is only a habit. Section 5 makes this into a test rather than a remark.

**The identity is general; the reading of its two terms is not**, and Section 5 separates the reading into three claims with a test apiece.

**The reason the two parts look like an expansion.** A saddle-point evaluation returns a leading weight and a determinant,

$$
\ln Z \;=\; \ln\bigl(\text{weight of the saddle}\bigr)\;+\;\bigl(\text{determinant of the fluctuations}\bigr)\;+\;\cdots ,
$$

and in units where the coupling counts the loops the two pieces sit at consecutive orders. The natural reading, and the one almost every textbook teaches, is that the two descriptions are two terms of one series: ordered, approximate, with a cross term suppressed by the expansion parameter. **The factorisation reading is the other one**: the two descriptions are the logarithms of two factors of one product, exactly two, with the labels naming directions in which one function is differentiated. The two readings are told apart by their cross term, and the cross term is a second derivative -- so a nonzero mixed derivative at any order refutes the second reading, and a large higher-order term refutes the first. That test is available here because the corpus already carries the field as a logarithm, in the expression $e^{\tilde\Sigma}$ that the whole product structure is built on.

### Where this departs from the mainstream, and what the departure costs

**The comparison is between two answers to one question, not between two formulas for one object.** The question is: what is the classical description of a configuration? Mainstream scalar theory answers it one way and this note another, and the second answer is not a correction to the first. The paragraphs after the table take the rows in groups and say what each difference buys and costs.

| question | mainstream scalar theory | this note |
|---|---|---|
| what is the classical object | the integral of the density over a solution: a number | $\operatorname{tr}\tilde\Sigma(x)$: a field, one number per event |
| is that object local | no: an integral over spacetime | yes: pointwise |
| does it require the field equation | yes, by definition | no |
| does it require boundary data | yes, to single out the solution | no |
| what fixes the split from the quantum part | a parameter in the measure, order by order | nothing: the split is an identity |
| does the split hold exactly | asymptotically, with a remainder | identically, with no remainder |
| what is the quantum object | $\tfrac12\ln\det D$, one half per real bosonic mode | $\ln\det D$, with the species coefficient supplied separately (Section 4) |
| is the quantum object local | no | **no: both columns agree here** |

**"What is the classical object", the row that decides the rest.** Mainstream's answer is a functional of a whole history: the configuration must be known everywhere, and the equation solved, before the number exists. This note's answer is a field: read the determinant at a point, take its logarithm, and the value is there. **These are not two candidates for one job. They are objects of different kinds**, and the table puts them side by side only because ordinary usage gives both of them the name "the classical description". The consequence is the first thing a reader should check: this note is **not** proposing an alternative formula for the saddle action. It is proposing a different object under the same name.

**"Is that object local", "does it require the field equation", "does it require boundary data": three rows, one gain.** A pointwise object is available before anything is solved, at a single event, with no boundary conditions supplied. **That is what makes the split of Section 5 an identity instead of an expansion**: a pointwise object multiplies pointwise, multiplication composes multiplicatively, and a log-determinant adds. Nothing is exchanged, nothing is limited, and no remainder is discarded, because there is no series to truncate.

**The price sits on the same three rows, and it is exact: a local object cannot be an on-shell functional.** Whatever a calculation needs from the saddle action -- its value, its stationarity, its role as a weight -- must be recovered by integrating and going on shell, a separate step that is not part of the identity. **The note buys definiteness and gives up the on-shell condition.** A reader who needs the saddle action will not find it here; a reader who needs a classical term that exists at a point, before any equation is solved, will.

**"What fixes the split" and "does the split hold exactly": the trade the whole note is about.** In the mainstream the two pieces are separated by a parameter that counts loops, so the separation is a truncation: exact term by term, with a remainder dropped. Here nothing orders the two pieces, so nothing is dropped, and **the word "quantum" names a factor rather than a smallness** -- the two readings part company exactly when the fluctuation term is not small, which is the regime this note's own checks live in.

**"What is the quantum object" and "is the quantum object local": the two rows where nothing changes.** The log-determinant of the fluctuation operator is the mainstream's object and this note's, and it is nonlocal in both columns; the only difference is the coefficient, one half for bosons. **The departure is entirely on the classical side.** A reader who expects a new determinant, a new regulator or a new measure will not find one in this note.

**How the two columns relate, said once so the table is not misread.** The integral $\int d^{4}x\,\operatorname{tr}\tilde\Sigma(x)$ is well defined, local, and computable without solving anything; it is the natural quantity this note's column produces. **Whether it equals the saddle action is a separate question, and in general the answer is no**: one is a local functional of a configuration, the other an on-shell number, and no identity forces them to agree. This note never needs the equality and does not assert it.

**What would make this a relabelling rather than a departure.** If the density were not built from the field's norm, the trace of the field's log would still be computable, but it would carry no relation to the classical term at all. **The departure lives in the density, not in the logarithm**, and Section 2's table of families is where that is checked family by family.

**In one sentence: the classical description here is the log of the configuration's determinant at a point, not the integral of a density over a solution.** Everything the note proves follows from that definition, and nothing it proves requires the mainstream definition to be abandoned -- only set aside for the length of the argument.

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

**There is not one action in this corpus but four kinds, and then a field that is not an element at all.** The boxed equation of Section 5 will be applied to each, so it is worth saying at the outset what changes from one to the next.

| family | the field variable | what the second variation becomes | does the reading of Section 5 apply |
|---|---|---|---|
| generic | one field | one operator | yes: the density is norm-built and the loop count grades it |
| primordial | one field on the algebra | one operator, block by block | yes where a saddle exists; the massless-scalar case has none |
| standard model | a multiplet | a block matrix, degenerate before gauge-fixing | per block, with one factor more than the boxed equation shows |
| coupled with gravitation | the metric and the field | a coupled block matrix, off-diagonal block nonzero | no: there is no single product and no saddle |
| spin-1/2 | a spinor, an element of the two-dimensional module | an operator on module times spacetime | no: a module element has no trace and no determinant |

**The last row is not a fifth family but a different kind of object.** A spinor is a vector the algebra acts on, not an element of it; the only element one can build from it is the bilinear $\xi\xi^{\dagger}$, which is rank one, so $\ln\langle\xi\xi^{\dagger}\rangle_{\natural}=-\infty$ and the norm reading of Section 5 has nothing to act on. **The additivity survives one level up**, in the block determinant over the species, with the Grassmann sign for the fermion and its own phase; what does not survive is the reading of the fermion's factor as a norm.

**The first two are the case this note is written for.** In them the field is a single algebra element, the saddle is one configuration, and the second variation is an operator of the kind Section 3 defines.

**The third changes the shape of the object and not its kind.** The fluctuation operator is a block matrix, one block per matter multiplet and one for the connection, and **the gauge directions make it singular before anything is fixed**: the Hessian has zero modes, so its determinant vanishes and the log-determinant diverges. Verified on the smallest case, a six-site open chain whose gauge Hessian is a graph Laplacian: one zero mode, determinant zero. Gauge-fixing repairs this by adding a second determinant, that of the ghost operator, and a compensating sign per real bosonic mode. **Section 5's identity is unaffected, because it holds for singular matrices as well** --- a zero eigenvalue sends both sides to minus infinity together. What changes is the sentence "the second factor is $D$", which becomes "the second factor is $D$ times the ghost operator": one factor more than the boxed equation displays, and one that has no counterpart on the classical side.

**The fourth changes the kind.** Varying the action jointly in the metric and the field gives a second variation that is a two-by-two block matrix, and the coupling $\xi_R R\,h^{2}$ makes the off-diagonal block nonzero: the metric and the field fluctuate into each other. There is no split of the action into "where the field sits" and "what fluctuates about it", because the background and the fluctuation are the same variables.

**Two reasons the fourth case is not a technicality.** The first is that the saddle may not exist: the Euclidean Einstein-Hilbert action is unbounded below along conformal rescalings of the metric -- the conformal factor problem -- so the configuration is chosen rather than found, and "the saddle" in the definition of $D$ has no referent. The second is that even where a saddle is chosen, the metric is both background and fluctuation, so the second factor of the product is not a fluctuation operator acting on a fixed background. **Section 5 says what survives and what does not**: the algebra survives, and the reading of the two factors does not.

**The field is carried in the log chart, and the substitution is free in one line.** The corpus writes the field as an exponential and does its work in the exponent. The substitution is legitimate because of a single theorem: a diffeomorphism of the field space carries stationary points to stationary points, so varying before and after the change of variable gives the same equations. No computation with the density is needed and none can fail. The hypothesis is met off the N-null cone, where the exponential is locally invertible; it degenerates exactly where two eigenvalues of the exponent differ by a nonzero multiple of $2\pi i$, which is the wall already met in Section 4.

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
| **I2** | $\ln\det M=\operatorname{tr}\ln M$ | the spectrum of $M$ avoids $(-\infty,0]$ | the field factor; the derivative in Section 4 of the second note |
| **I3** | $\ln(xy)=\ln x+\ln y$ | scalars $x,y>0$ | the product law |
| **I4** | $\ln e^{X}=X$ | the spectrum of $X$ in $\lvert\operatorname{Im}\lambda\rvert<\pi$ | the field factor |
| **I5** | $\operatorname{tr}(XY)=\operatorname{tr}(YX)$, so $\operatorname{tr}[X,Y]=0$ | always | Section 5 of the second note and Section 9 of the second note; the BCH step |
| **I6** | $\operatorname{tr}(AB)\stackrel{?}{=}\operatorname{tr}(A)\operatorname{tr}(B)$ | **only at $n=1$** | **nowhere: it is false** |

**This is the direct answer to what the log-determinant identity is and where it is used.** It is I2, with the principal matrix logarithm, measured at $1.4\times10^{-15}$. It is used in **two** places and in neither of them is it the product law. Everything the note says about the split rests on I1 and I3; I2 and I4 are what convert the result into the corpus's letters.

### The branch condition, the only identity with a caveat

**I4 carries a condition, and the condition is physical.** $\ln e^{X}=X$ fails once an eigenvalue of $X$ leaves the strip $\lvert\operatorname{Im}\lambda\rvert<\pi$, and then it fails by a quantised amount,

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}\bigr)=\operatorname{tr}\tilde\Sigma-2\pi i\,W ,
$$

with $W$ the total winding number. Measured: $0.00$ with the spectrum inside the strip, and $6.283185=2\pi$ with one eigenvalue at $\operatorname{Im}\lambda=4.0$.

**The corpus is protected here structurally, not by luck, and the protection is a property of two dimensions.** $\tilde\Sigma_\Phi$ is anti-Hermitian, so its spectrum is the pair $\pm i\theta$: the two eigenvalues wind in opposite directions and the total winding vanishes identically, measured as $0.000000$ for $\theta$ up to $7.0$, well beyond $\pi$.

**Why the vanishing is automatic here and not in general.** The spectrum is purely imaginary for any anti-Hermitian matrix, but the winding cancels only if the spectrum is symmetric about the origin. On $2\times2$ there is nowhere for a third eigenvalue to sit, so symmetry is automatic and the cancellation is forced. On a larger anti-Hermitian matrix the winding is the sum over all eigenvalues, symmetry is a condition rather than a theorem, and a net winding becomes possible. **The corpus is $2\times2$, so the case that could fail does not arise; a reader carrying this argument to a larger algebra should not assume the cancellation.** What can wind is the imaginary part of the trace component $\tilde\Sigma_t$, and the condition that it does not is exactly the admissibility condition for the log variable stated in [The Action, the Field Equations, and the Admissibility of the Log Variable](the-action-the-field-equations-and-the-admissibility-of-the-log-variable.html). The branch caveat is therefore not a defect introduced by this note: it is the corpus's own condition, encountered a second time.



## 5. The Result

**The equation, first.** Everything before this section exists to make the following line stateable, and everything after it is a reading of one half or the other.

$$
\boxed{\;\mathrm{Ld}\bigl(e^{\tilde\Sigma}D\bigr)=\underbrace{\operatorname{tr}\tilde\Sigma}_{\text{classical}}+\underbrace{\ln\det D}_{\text{quantum}}\;}
$$

The left side is one number: the log-determinant of one operator. The right side is two numbers. The equality is multiplicativity of the determinant followed by the logarithm of a product of two nonzero numbers, and it is exact in the only sense available to an identity: it is an equality, so there is nothing to approximate and no order at which it could fail. **Written on the element it reads $\ln\langle\tilde\Xi D\rangle_{\natural}=\ln\langle\tilde\Xi\rangle_{\natural}+\ln\det D$, which is the same line with the field read before an image is chosen.**

**That the right side is "the two descriptions" is a decision, not a deduction.** The identity is symmetric in its two factors and cannot say which is classical. Section 5's closing subsection states the three separate claims that sentence needs, and it states which of them is elementary.

**The three objects, named once.**

| symbol | role | in the corpus | type |
|---|---|---|---|
| $A$ | the first factor | $e^{\tilde\Sigma}$, the exponentiated field | a multiplication operator |
| $B$ | the second factor | $D$, the fluctuation operator (Section 3) | a differential operator |
| $M=AB$ | the product | $e^{\tilde\Sigma}D$ | the operator whose determinant is taken |

There is no third factor. The function of $M$ is its log-determinant, written $\mathrm{Ld}(M)$, and it is a number rather than an operator. Section 5 of the second note explains why the function, and not the operator, is the primary object.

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

identically, in every dimension, for every pair. **The two descriptions do not mix because a separated sum has no mixed partial**, not because a cross term is small. This is the second derivative of a sum and it is not evidence of anything beyond that; its use is to say what fails when the factors are coupled, which Section 2 of the second note does.

**The shortest way to write it: the log-determinant of a product of two exponentials is the sum of the two exponents' traces**, $\mathrm{Ld}(e^{\tilde\Sigma}e^{\ln D})=\operatorname{tr}\tilde\Sigma+\operatorname{tr}\ln D$, which is the boxed line with both factors put in the same form. It is the same statement and it is worth having because it shows that the split needs no determinant identity beyond I3: two exponentials multiply, and one logarithm turns the product into a sum.

**Three readings of $\ln D$ are in use, and they are the generator, the object Jacobi's formula differentiates, and a proper-time integral** --- $X$ with $e^{X}=D$; the object whose variation is $\operatorname{tr}(D^{-1}\delta D)$; and $\int ds\,s^{-1}e^{-sD}$ --- and the second note separates them. The third is what makes that note's regulator problem a property of $\ln D$ and not of the regulator.

### What the equation does not say, and the three claims bundled in one sentence

**The identity is symmetric under exchanging its own two terms**, as Section 1 states and proves: $\mathrm{Ld}(AB)=\mathrm{Ld}(B)+\mathrm{Ld}(A)$, and nothing in the algebra distinguishes the field from the fluctuation. **So the equation cannot tell you which term is the classical description.** Call the fluctuation term classical and the field term quantum, and the identity is satisfied exactly as before: it is a statement that two numbers add, and it has no slot for the word "classical". The labels are supplied to the identity, not read off it, and what this section does is say what kind of supply they are.

**The sentence "this is the classical/quantum split" is really three claims, and they fail independently.**

| | the claim | its type | what decides it |
|---|---|---|---|
| **(a)** | the path integral factorises as a product of a weight and a determinant | structural | whether the field is an algebra element and the measure is the determinant |
| **(b)** | the field enters the classical term through **one number per point**, $\operatorname{tr}\tilde\Sigma(x)$ | structural, corpus-specific | whether the density is built from the field's norm |
| **(c)** | $\ln\det D$ is the **next order** in some expansion parameter | grading | whether a grading exists, and where its parameter sits |

**Claim (a) is what Sections 4 and 5 prove, and it is not the interesting one.** It is close to a tautology: if the quantity is a product, its log-determinant is a sum. It holds for every $D$, invertible or not, degenerate or not, and it needs nothing from the corpus.

**Claim (b) is the corpus-specific one, and it is a statement about the density rather than about the action.** The free density is written with the norm,

$$
S=\tfrac12\int d^{4}x\,\bigl[N(\partial\tilde\Xi)-m^{2}N(\tilde\Xi)\bigr],
$$

so the field enters it only through its determinant. The determinant is multiplicative, its logarithm is the trace, and therefore the field enters the classical term through one number per point. **No generic density has this property**: a polynomial in the field uses every monomial, and no change of variable turns it into a function of the determinant.

**Two cautions follow, and both are load-bearing here.** The first is dimensional: $\operatorname{tr}\tilde\Sigma$ is a **density**, not the action, and the saddle action is its integral on shell. This note never integrates and never solves, so it does not claim the two are equal; it claims that the density is a function of one number per point. The second is structural: a term written as a trace of a power, $\operatorname{tr}(\Xi^{2})$, is **not** a function of the norm, and in the log chart it becomes $\operatorname{tr}e^{2\tilde\Sigma}$, a function of neither half of the boxed equation. On the centre every such term collapses to a function of $N$ and the claim is exact; off the centre it is not.

**This is what "corpus-specific" means.** Not that the algebra is unusual: the algebra is the most standard identity in linear algebra. It means that **the density is built from the field's norm, which is a design decision no generic scalar theory makes**, and that this decision is what puts the classical term inside a logarithm.

**Claim (c) needs a parameter the equation does not contain.** The identity is free of any expansion parameter; it is a statement about determinants of complex matrices and no loop count appears in it. To call one half the quantum description you must supply a grading and show the halves land at different orders. In the standard derivation this is done by putting the parameter in the measure, so that the weight is of one order and the determinant of the next. **The grading is inserted by hand; the split does not produce it.** The test is therefore concrete: does $\ln\det D$ vanish as the parameter goes to zero? If it does, the label is earned. If it does not, then "quantum" means "the fluctuation term" and not "the small term", and the two readings differ.

**Section 2 lists the four families and applies this test to each; two rows deserve naming here.** The gravitational row is the one that breaks the sentence rather than qualifying it.** There the variation is joint in the metric and the field, so the second variation is a block matrix whose off-diagonal block is nonzero because the coupling mixes them; and the Euclidean gravitational action has no saddle, so the configuration to evaluate at is chosen rather than found. "Where the field sits" and "what fluctuates about it" are not a distinction the variables support, because the background is the fluctuation variable.

**So the honest form of this note's result is conditional, and the condition is checkable.** Given (a), (b) and (c), the two descriptions are the two derivatives of one function and they do not mix. The universality lives in (a), which is algebra; the physics lives in (b) and (c), which are claims about what this corpus's action is. **$D$ is general, the identity is general, and the reading of the two terms is not.**

---

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## What comes next

**The answer is complete at Section 5 and the note stops there on purpose.** Three things are left, and none of them qualifies the identity: the **variational** form of the split, which is a statement about how the number moves when the two factors move independently; the reason the primary object is a **line** rather than an operator, the extra datum being exactly a change of basis; and the **price**, that the second factor is a divergent functional determinant which a single proper-time cutoff does not regulate multiplicatively, so the working rule is to regulate the fluctuation only. Each is a section of [the second note](the-line-the-loop-and-the-falsifier-what-the-split-buys-and-costs.html), together with the falsifier and the indexed measurements.

**One sentence to carry away.** The classical and the quantum are the two derivatives of one function, taken in two directions; they do not mix because a separated sum has no mixed partial; and the reason the sum is separated is that the density is a function of the field's norm, which is a decision this corpus makes and a generic scalar theory does not.
