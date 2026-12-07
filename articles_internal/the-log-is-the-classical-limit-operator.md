# Internal Note: The Log Is the Classical-Limit Operator — Why Logarithms Proliferate as the Energy Falls, and the One Quantisation They Do Support

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Scope, Notation, and What Is New

**Scope.** This note is a companion to the corpus and is not self-contained. It uses the corpus's algebra, its two sectors, its state parametrisation and its one norm. It is written in the corpus's letters and it does not restate what the corpus states; the conventions articles are the reference, and §*Summary of Notation* at the end lists every symbol this note spends.

**The six things a reader needs, stated once.**

| symbol | what it is |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, real dimension $8$, complex dimension $4$, isomorphic to $M_{2}(\mathbb{C})$ |
| $\mathbb{B}_\Phi$ | the **material** sector, the anti-Hermitian part: where $\tilde\Xi$ lives |
| $\mathbb{B}_\Psi$ | the **informational** sector, the Hermitian part: where $\tilde\varsigma_\Psi$ lives |
| $\tilde\Xi$ | the material field, an element-valued map on spacetime |
| $\tilde\varsigma_\Psi$ | the state, $\tfrac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert\le1$ |
| $N$ | the norm, $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$, whose value on the matrix model is $\det$ |

**$N$ is one function and not two.** The corpus writes the same norm for every element, and this note follows it. The reviewer's objection that $N$ is overloaded is well taken as a reading hazard and wrong as a matter of notation: $N(\tilde\Xi)$ and $N(\tilde\varsigma_\Psi)$ are one function evaluated at two elements. Where the distinction matters this note writes the argument in full.

**What this note claims that is new.** Three things, and nothing else.

1. **A criterion** for when the logarithmic chart of a field is admissible, and the reason it fails: not the loss of the mode expansion, which is a consequence, but **the log leaving the sector and the spectrum being complex** (§9).
2. **The exactness of the classical/quantum split** as a decomposition of log-determinants, $\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)$ without commutativity, so that "one loop" names the operator and not the truncation (§10.2).
3. **A classification** with a count: the tower of logarithms has exactly one member that is not a log-determinant, and it is the field's own logarithm (§10.7).

**What this note does not claim.** It does not claim $\mathrm{Ld}=\ln\det$ is new; it is textbook. It does not claim a logarithmic second quantisation exists; it claims the opposite, with a reason. It does not claim the phrase *classical-limit operator* is more than a shorthand — §2 states the alternatives.

**A note on the file.** The article is plain UTF-8 with em dashes, en dashes and section signs, as the rest of the corpus is. If a copy displays `‚Äî` where an em dash belongs, the copy was decoded as CP1252; the file itself is clean.

## The Question

**The observation that started it.** The deeper one goes toward fundamental physics, the more logarithms one meets: $\ln Z$ in thermodynamics, $\ln\det$ in the one-loop effective action, $\ln\tilde\varsigma_\Psi$ in entropy, $\ln U$ in a gauge connection, $\ln\Lambda$ in the renormalisation group, $\ln a$ in cosmology. If the logarithm is that ubiquitous, it looks as if a formulation built on it should exist, and perhaps even a second quantisation built on it.

**The result, stated first, because it is uncomfortable.** The logarithm is not a fundamental operation. It is the operator that passes from a multiplicative object to an additive one — from the quantum object to its classical or thermodynamic shadow. Every logarithm in the list above performs exactly that passage. So the ubiquity is real and it has one cause, and the cause forbids the programme: **second quantisation creates the multiplicative structure that the logarithm removes.** The two are inverse, not allied.

**What does exist, and it is the constructive half.** The logarithm fails on the field and succeeds on the **state**. On the material sector its chart is a diffeomorphism onto an open dense set that nevertheless leaves the sector and needs a branch; on the informational sector the chart is a self-map of the sector and branch-free, and there the entropy is *linear* in it. The one quantisation the logarithm supports is therefore a thermodynamic one, not a particle one. §§5–8 give it, with numbers.

## 1. The Theorem: One Cluster In, All Clusters Out

**The statement.** For a generating functional $Z$, the logarithm keeps the connected part and discards everything built from products of two or more clusters:

$$
\ln Z[J]\ \text{contains the connected correlators;}\qquad Z[J]\ \text{contains all correlators.}
$$

**The measurement, on a Gaussian.** With $\langle x^2\rangle=1/a$,

$$
\langle x^2\rangle=0.768583,\qquad \langle x^4\rangle=1.770938,\qquad 3\langle x^2\rangle^{2}=1.772157,\qquad \langle x^4\rangle_{c}=-0.001219\to0 .
$$

The connected four-point function vanishes, so $\ln Z[J]=J^{2}/(2a)+\text{const}$ has one term and no quartic. The quartic term of $Z$ exists and equals $3\langle x^2\rangle^{2}$ — it is the product of two pairs. **The logarithm deleted exactly the product-of-pairs contribution, and that contribution is the two-particle content.**

**The reason, in one line.** Independent subsystems multiply: $Z_{12}=Z_{1}Z_{2}$, verified as $\ln Z(ab)=+0.0471553397=\ln Z_{1}+\ln Z_{2}$. The logarithm is what turns that product into a sum, and a sum is what a cumulant expansion, an extensive free energy, and a Legendre transform all need.

| object | multiplicative or additive | what the log does to it |
|---|---|---|
| $Z$ | multiplicative over subsystems | makes it additive |
| $S$-matrix | multiplicative (composition of scatterings) | gives the eikonal phase |
| group element $\tilde U$ | multiplicative (composition of transports) | gives the connection |
| determinant $\det D$ | multiplicative over factors | gives the trace |
| a product of e-folds | multiplicative | gives $N=\ln a$, additive |

**The conclusion that governs everything below.** A quantisation built on logarithms would have to be a quantisation that never forms a product of clusters — that is, one that never has two particles. That is not a second quantisation. It is something else, and §5 identifies it.

## 2. Why the List Is Long: The Log Is the Interface

**The pattern.** Each entry of the census is the unique additive coordinate on a multiplicative structure, and multiplicative structures are exactly where physics composes:

| logarithm | multiplicative object | additive image |
|---|---|---|
| $\ln Z$ | partition function over independent parts | free energy, cumulants |
| $\ln\det D$ | one-loop determinant over modes | the effective action |
| $\ln\rho$ | the state | the entropy |
| $\ln\tilde U$ | the transport | the connection $\mathcal A_\imath=\ln\tilde U_\imath/(ia\kappa)$ |
| $\ln S$ | the $S$-matrix | the eikonal phase |
| $\ln a$ | the scale factor | e-folds $N$ |
| $\ln\mu$ | the scale | the $\beta$ function |
| $\ln(\Lambda/\mu)=-c/g^{2}$ | transmutation | the inverse coupling |
| $\ln(T+\bar T)$ | the Kähler factor | $K$, with $g_{T\bar T}=\partial_T\partial_{\bar T}K$ |
| $\ln W$ | the number of configurations | the Boltzmann exponent |

**The reading.** No number is read off $Z$ without a logarithm: every observable in the cumulant basis is a derivative of $\ln Z$. So the logarithms are not a sign that the fundamental level is logarithmic — they are a sign that **almost everything we ever say is said at the interface** between the quantum object and its classical description. The fundamental expression is $e^{iS}$, un-logged; the logarithms appear the moment anything is asked of it.

**This is the answer to the observation that started the enquiry.** The density of logarithms rises as the energy falls not because the logarithm is more fundamental at low energy, but because **at low energy one is almost always at the interface**: thermodynamic, effective, collective, coarse-grained. At the fundamental level there is one exponential and no logarithm.

**On the phrase in the title, which is a shorthand and not a theorem.** "The log is the classical-limit operator" is one of three true descriptions of the same map, and the other two are worth naming so that the title is not mistaken for a unique identification:

| description | what it emphasises | where it is the better word |
|---|---|---|
| the **classical-limit** operator | one cluster survives, the rest are deleted; orders of the action separate | when the comparison is quantum against classical |
| the **thermodynamic** operator | $-k_{\mathrm B}\ln p$ is the entropy; $\ln Z$ is the free energy | when the comparison is micro against macro |
| the **coarse-graining** operator | the trace over unobserved degrees of freedom | when the comparison is a subsystem against its environment |

All three describe the same map, because all three are the same passage from a product to a sum. The note uses the first because its subject is quantisation; nothing in the argument depends on that choice, and the third is arguably the most general.

## 3. The Two Charts and Their Trade, in One Table

| | chart $\tilde\Xi$ (amplitude) | chart $\tilde\Sigma=\ln\tilde\Xi$ |
|---|---|---|
| the action | quadratic | non-polynomial |
| the measure | flat by declaration | $e^{4\Sigma_t}\bigl(\sin B/B\bigr)^{2}$ |
| composition | multiplication | addition |
| a plane wave | one mode | an infinite harmonic tower |
| particle count | finite | not defined |
| the entropy | a nonlinear functional | a linear one |

**And the trade is not symmetric between the sectors.** That asymmetry is the subject of the rest of this note, and it is where the earlier notes stopped short.

## 4. The State and Its Eigenvalues

**The corpus's state.** The informational sector writes the state as

$$
\tilde\varsigma_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr),\qquad \lvert\vec s_\Psi\rvert\le1,
$$

with three real parameters and the Bloch ball as its domain. In the matrix model its eigenvalues are

$$
\lambda_\pm=\tfrac12\bigl(1\mp\lvert\vec s_\Psi\rvert\bigr),
$$

verified against a numerical spectrum at four values of $\lvert\vec s_\Psi\rvert$ with agreement to better than $10^{-12}$.

**Two consequences follow at once, and they are the whole of the argument.**

1. The norm is $N(\tilde\varsigma_\Psi)=\lambda_+\lambda_-=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)$, verified exactly.
2. Therefore $N>0$ on the **open** ball and $N=0$ on its **boundary**.

**So pure states are precisely the null elements.** $\lvert\vec s_\Psi\rvert=1$ gives $\lambda_-=0$, hence $N=0$, hence a rank-one projector. The pure state is the null cone, and this is the same rank-one defect that was already measured on the spinor ideal $S_+$, where $N\equiv0$ identically.

**And the log is defined exactly where $N\neq0$.** So:

> **The logarithm of a state exists exactly on the mixed states, and fails exactly on the pure ones.**

That one line is the answer to the whole question. A log-based formulation of the state cannot describe a pure state, and therefore cannot be a Fock formulation; but it describes *every mixed state*, which is every state that has an entropy at all.

## 5. The Log Chart of the State Is Closed

**Unlike the material sector, the logarithm stays inside the sector.**

| sector | the element | $\ln$ of it | does the log stay inside? |
|---|---|---|---|
| $\mathbb{B}_\Phi$ | $\tilde\Xi$ material | anti-Hermitian | **no** — the chart exits the algebra |
| $\mathbb{B}_\Psi$ | $\tilde\varsigma_\Psi$ Hermitian positive | Hermitian | **yes** — $\lVert\ln\tilde\varsigma_\Psi-\ln\tilde\varsigma_\Psi^{\dagger}\rVert=0$ |

Measured: $\lVert L-L^{\dagger}\rVert=0$, $1.2\times10^{-16}$, $8.9\times10^{-16}$ at $\lvert\vec s_\Psi\rvert=0,0.4,0.85$. A Hermitian positive element has a real spectrum, so the logarithm is defined by spectral calculus with no branch to choose; and the logarithm of a Hermitian element is Hermitian, so the chart is a map from the sector to itself.

**This is the structural difference, and it is decisive.** In the material sector the logarithm is a chart on a space, and using it means leaving the algebra. In the informational sector it is a chart that closes, and using it costs nothing but the boundary.

## 6. Entropy Is Linear in the Log

**The identity.**

$$
S=-\operatorname{tr}\bigl(\tilde\varsigma_\Psi\ln\tilde\varsigma_\Psi\bigr)=-\operatorname{tr}\bigl(\tilde\varsigma_\Psi\tilde\Sigma_\Psi\bigr)=-\bigl\langle\tilde\Sigma_\Psi\bigr\rangle_{\!\tilde\varsigma_\Psi},
\qquad
\tilde\Sigma_\Psi=\ln\tilde\varsigma_\Psi .
$$

Verified on six random states: max $\lvert-\operatorname{tr}(\tilde\varsigma_\Psi\tilde\Sigma_\Psi)-S\rvert=4.4\times10^{-16}$.

**What this means, and it is not a rewrite.** The entropy is normally defined as a nonlinear functional of the state. In the log chart it is the **expectation value of a linear coordinate**. So the entropy is not a functional of $\tilde\Sigma_\Psi$ at all — it is a pairing, and a pairing is the cheapest object in the theory.

**The closed form on the ball.** With $\lambda_\pm=\tfrac12(1\mp r)$ and $r=\lvert\vec s_\Psi\rvert$,

$$
S(r)=-\tfrac{1-r}{2}\ln\tfrac{1-r}{2}-\tfrac{1+r}{2}\ln\tfrac{1+r}{2},
$$

giving $S=0.67301167$ at $r=0.2$, $0.56233514$ at $r=0.5$, $0.32508297$ at $r=0.8$, $0.11690685$ at $r=0.95$, and $0$ at $r=1$ where the chart ends.

**The consequence for the Legendre structure.** Since $S$ is linear in $\tilde\Sigma_\Psi$, the entropy is its own Legendre dual up to the constraint: temperature is the multiplier on a **linear** constraint, and the variational problem that selects equilibrium is linear in the log chart. In the amplitude chart the same problem is a nonlinear eigenvalue problem.

## 7. Equilibrium Is a Straight Line

**The statement.** The Gibbs state has

$$
\ln\tilde\varsigma_\Psi=-\beta\tilde H_\Psi-\ln Z,
$$

so $\tilde\Sigma_\Psi$ is **affine** in the Hamiltonian. A straight line in the chart where the action is exponential.

**The check.** $S=\beta\langle H\rangle+\ln Z$ against $-\sum_n p_n\ln p_n$ for a harmonic mode at $\omega=1.7$:

| $\beta$ | $\beta\langle H\rangle+\ln Z$ | $-\sum p_n\ln p_n$ | difference |
|---|---|---|---|
| $0.5$ | $1.192089539401$ | $1.192089539401$ | $2.2\times10^{-16}$ |
| $1.3$ | $0.388508664933$ | $0.388508664933$ | $1.7\times10^{-16}$ |
| $3.0$ | $0.037399546562$ | $0.037399546562$ | $2.8\times10^{-17}$ |

**The reading.** The equilibrium condition is *definitional* — the Gibbs form is what equilibrium means — but its content is that the physical state is the unique affine section of a convex set. In the log chart the thermal family is a set of parallel planes; in the amplitude chart it is a one-parameter family of exponentials. One of those two descriptions can be drawn on a sheet of paper.

## 8. The Most Probable State Is the Constant Field

**The maximisation.** Maximising $S$ at $\operatorname{tr}\tilde\varsigma_\Psi=1$ gives $\tilde\varsigma_\Psi=\tfrac1n I$, hence

$$
\tilde\Sigma_\Psi=-\ln n\ \text{on every diagonal entry},
$$

with $-\ln 3=-1.098612$ at $n=3$ and $-\ln 6=-1.791759$ at $n=6$.

**What this buys.** The maximally mixed state is the **flat density matrix** in one chart and the **constant field** in the other. A condition stated as "the field is constant" is geometric, and geometric conditions are what variational principles and boundary-value problems are written for. Stated as an occupation-number distribution it is an infinite sum, and an infinite sum is not a condition.

## 9. Why the Chart Is Admissible Here and Only Here

**A claim in an earlier draft, withdrawn.** That draft said the material physical locus is the shell $\lvert N\rvert=1$, so that the log chart there is measure-zero and therefore disqualified. **The premise is false and the conclusion does not follow.** The corpus places no unit-norm constraint on $\tilde\Xi$; the material field ranges over the algebra, and the only distinguished material set is the zero-divisor cone $N(\tilde\Xi)=0$, where the polar decomposition fails and the field has no density. So $\exp$ is a diffeomorphism from $\mathbb{B}$ onto $\{N\neq0\}$, which is **open and dense**, with a complement of measure zero. By measure alone the material chart is as good as the informational one. The withdrawal is recorded here rather than silently corrected.

**The criterion is therefore not measure.** Both sectors exclude a measure-zero set, and in both the excluded set is the dynamically central one: the material excluded set contains the null and pure-spinor configurations — the light-like ones, the domain-wall cores, the topological defects — and the informational excluded set is the pure sphere, the extremal states that quantum mechanics is about. A criterion that ranks two measure-zero sets by their size ranks nothing.

**The criterion is two properties, and they are measured.**

| property | $\mathbb{B}_\Phi$: the field $\tilde\Xi$ | $\mathbb{B}_\Psi$: the state $\tilde\varsigma_\Psi$ |
|---|---|---|
| spectrum of the element | **complex**, two complex eigenvalues | **real, positive**: $\tfrac12(1\mp\lvert\vec s_\Psi\rvert)$ |
| is the logarithm canonical? | **no**: ambiguous by $2\pi i$ per eigenvalue | **yes**: the principal branch is unique |
| is the log inside the sector? | **no**: $\ln\tilde\Xi$ is not anti-Hermitian | **yes**: $\ln\tilde\varsigma_\Psi$ is Hermitian |
| what the chart costs | the mode expansion | nothing |

**Branch-freeness, measured.** The state's spectrum is real and positive at every $\lvert\vec s_\Psi\rvert$ checked — $0.5,0.5$; $0.25,0.75$; $0.05,0.95$ — so its principal logarithm is unique. A material element has a complex spectrum: at $\tilde\Sigma_t=0.3+0.4j$ with spatial part $(0.5,-0.2,0.1)$ the eigenvalues are $0.3\pm0.947723j$ and $0.3\mp0.147723j$. Adding $2\pi i$ to one eigenvalue's logarithm leaves the element unchanged ($\lVert e^{A_1}-e^{A_2}\rVert=1.3\times10^{-15}$) while changing the logarithm by $\lVert A_1-A_2\rVert=3.715166$. **The material log has no canonical branch, and no choice of branch removes the ambiguity.**

**Closure, measured.** $\lVert\ln\tilde\varsigma_\Psi-(\ln\tilde\varsigma_\Psi)^{\dagger}\rVert=4.4\times10^{-16}$: the state's log is Hermitian, so the chart is a map from the sector into itself. For the field, $\lVert\ln\tilde\Xi-(\ln\tilde\Xi)^{\dagger}\rVert=1.692844$: the log is not in the sector the field came from, so the chart is a map out of it, and a second chart is needed to get back.

**So the asymmetry is real, and it is algebraic.** The logarithm is the natural chart of an element whose spectrum is real and positive, because there the principal branch exists and the log stays in the same sector. It is an expedient chart of an element with complex spectrum, because there the branch must be chosen and the result is a different kind of object. That is a statement about the two sectors and not about taste, and it explains why the logarithm belongs to the information side without appealing to a measure that does not discriminate.

**And the mode expansion follows from the same fact.** The infinite harmonic tower of §3 is a consequence, not an independent defect: a plane wave is an eigenvector of the amplitude chart's translation action, and the log chart does not commute with it. The primary statement is the spectrum; the tower is its shadow.

## 10. The Nested-Log Structure

**What the earlier draft left undone.** It wrote one identity and read a picture into it. The identity is stronger than a picture: it can be proved, and the proof needs one intermediary step that the statement was missing. This section supplies the step, proves the structure, and draws four consequences that the earlier notes did not have — including, at §10.4, the benefit that the earlier search for a log-based formulation failed to find.

### 10.1 The Missing Step: Every Trace Is a Logarithm of a Determinant

**One operator, defined once.**

$$
\mathrm{Ld}(A):=\ln\det A,
$$

for a square operator $A$ with $0\notin\operatorname{spec}A$. Every logarithm in the tower above the field is an instance of this one symbol.

**Proposition one.** $\operatorname{tr}A=\mathrm{Ld}(e^{A})$.

**Proof.** $\det e^{A}=e^{\operatorname{tr}A}$ for every square matrix over $\mathbb{C}$; take the logarithm of both sides.

**So the trace term of the earlier section was never a trace.** In the corpus's letters, $\operatorname{tr}\tilde\Sigma=\mathrm{Ld}(e^{\tilde\Sigma})=\mathrm{Ld}(\tilde\Xi)=\ln N(\tilde\Xi)$. Verified at $\tilde\Sigma_t=0.3+0.4j$:

$$
\operatorname{tr}\tilde\Sigma=+0.6000000000+0.8000000000j,
\qquad
\ln\det e^{\tilde\Sigma}=+0.6000000000+0.8000000000j,
\qquad
\ln N(\tilde\Xi)=+0.6000000000+0.8000000000j .
$$

**What the step changes.** Without it the identity looks like a decomposition of a trace-plus-determinant into a trace and a determinant, and a trace and a determinant look like two different kinds of object. With it, the identity is a decomposition of **one** $\mathrm{Ld}$ into **two** $\mathrm{Ld}$'s:

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}D\bigr)
=\mathrm{Ld}\bigl(e^{\tilde\Sigma}\bigr)+\mathrm{Ld}(D)
=\operatorname{tr}\tilde\Sigma+\mathrm{Ld}(D).
$$

The left side is one logarithm of one determinant; the right side is the same operation applied to the two factors. **There was never a trace.** That is the step the earlier statement was missing, and it is what makes the structure a theorem rather than a coincidence.

**Where the identification is model-specific, stated so that no reader over-generalises.** The identity $\operatorname{tr}\tilde\Sigma=\mathrm{Ld}(e^{\tilde\Sigma})$ is general — it is $\det e^{A}=e^{\operatorname{tr}A}$ and holds in any matrix algebra. What is specific to this corpus is the further step that the **classical action is that logarithm**: in the corpus's model the classical term is built from $\ln N(\tilde\Xi)$, so $S_{\mathrm{cl}}=\operatorname{tr}\tilde\Sigma$ up to the kinetic normalisation. In a general theory the same decomposition holds with $S_{\mathrm{cl}}$ in place of $\operatorname{tr}\tilde\Sigma$, and then $S_{\mathrm{cl}}$ is a log-determinant of the field only if the action happens to be one. **The theorem is general; the identification of the classical action with the field's log-determinant is the corpus's.**

### 10.2 Multiplicativity: The Split Is Exact, Not an Expansion

**Proposition two.** $\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)$ for invertible square $A,B$.

**The proof is one line** — $\det(AB)=\det A\det B$ — and, decisively, **it does not require $A$ and $B$ to commute.** Verified on a random complex pair with $\lVert AB-BA\rVert=7.06$:

$$
\mathrm{Ld}(AB)=+3.161928561437-2.672601353229j,
\qquad
\mathrm{Ld}(A)+\mathrm{Ld}(B)=+3.161928561437-2.672601353229j,
$$

difference $2.5\times10^{-15}$.

**The consequence is the strongest statement in this note.** The classical/quantum split is **exact**:

$$
\mathrm{Ld}\bigl(e^{\tilde\Sigma}D\bigr)=\underbrace{\operatorname{tr}\tilde\Sigma}_{\text{classical}}+\underbrace{\mathrm{Ld}(D)}_{\text{quantum}} .
$$

It is not a truncation, not a perturbative expansion, and not an approximation. It is the multiplicativity of the determinant read through a logarithm. Therefore:

> **The label "one loop" names the operator $D$, not the split. The split is exact at every order, and it holds even when the field and the fluctuation operator do not commute.**

**Where the exactness stops, stated precisely.** What is approximate is the step that says $D$ *is* the quadratic fluctuation operator. That is the Gaussian truncation, and it is a statement about the physics, not about the logarithm. The exactness of the bookkeeping is exact; the loop expansion is the price of the interaction, and a theory whose path integral does not factorise has $\ln Z$ equal to a sum of $\mathrm{Ld}$'s only after the saddle-point expansion.

**And the order counting.** The classical term sits inside the action $S$ and is one order above the one-loop term, which is order zero, above the two-loop term at order one. So "each level one order below the last" is exact and not rhetorical — in the corpus's Original Planck Units the order is the loop count.

### 10.3 Levels Are Factors, and the Counting Rule

**The rule.** A level of the tower is **one factor** of the operator product; since $\mathrm{Ld}$ turns products into sums, the number of logarithms in a result equals the number of factors in the operator.

| the factor | its origin | its $\mathrm{Ld}$ |
|---|---|---|
| $e^{\tilde\Sigma}$ | the classical field, written in the log chart | $\operatorname{tr}\tilde\Sigma$ |
| the chart Jacobian | $e^{4\Sigma_t}\bigl(\sin B/B\bigr)^{2}$ | $4\Sigma_t+2\ln\bigl(\sin B/B\bigr)$ |
| $D_{B}$ | the bosonic fluctuation operator | $-\tfrac12\mathrm{Ld}(D_{B})$ |
| $D_{F}$ | the fermionic one | $+\mathrm{Ld}(D_{F})$ |
| $D_{\mathrm{gh}}$ | the ghost one | $+\mathrm{Ld}(D_{\mathrm{gh}})$ |

**The local case: the trace becomes a spacetime integral.** For an operator acting on spacetime as well as on the internal space the determinant is a functional determinant, and

$$
\mathrm{Ld}\bigl(e^{2\tilde\Sigma_t}D\bigr)=2\tilde\Sigma_t\,n+\mathrm{Ld}(D)
\quad\longrightarrow\quad
\int\mathrm{d}^{4}x\;2\,\tilde\Sigma_t(x)\,\operatorname{tr}\mathbf{1}+\mathrm{Ld}(D).
$$

Verified on a finite lattice with an $x$-dependent factor $M=\mathrm{diag}\,e^{2\sigma_i}$ and a $D$ that does not commute with it: $\mathrm{Ld}(MD)=+3.309767918205-1.737519831615j$ and $\sum_i 2\sigma_i+\mathrm{Ld}(D)$ identical to $9.2\times10^{-16}$.

**So the counting rule has two axes.** The number of logarithms equals the number of *factors* times the number of *spacetime points* in the local case — and it does not depend on the loop order. §10.8 states the test.

### 10.4 Statistics Is the Sign of the Coefficient

**The table.**

| field | the integral | coefficient of $\mathrm{Ld}$ |
|---|---|---|
| real scalar | $\int e^{-\frac12\chi A\chi}$ | $-\tfrac12$ |
| complex scalar | two real components | $-1$ |
| Dirac fermion | Berezin measure | $+1$ |
| gauge vector | $d-2$ degrees of freedom | $-\tfrac12$ per degree of freedom |
| ghost | Berezin measure | $+1$ |

Verified at the two ends. The bosonic Gaussian gives $\ln Z=+1.1017783556$ and $(n/2)\ln2\pi-\tfrac12\ln\det A=+1.1017783556$, coefficient $-\tfrac12$. The Berezin integral gives $\ln Z=+\ln\det A=+3.3100744879$, coefficient $+1$. The sign flips because the Gaussian integral of a commuting variable gives $\det^{-1/2}$ and the Berezin integral of an anticommuting pair gives $\det^{+1}$.

**The architectural consequence, and it is the benefit the earlier analysis failed to find.** In the amplitude chart the three sectors are structurally different: one commutes, one anticommutes, one is a quaternion and one is an exterior algebra. In the log chart **they differ by a number**:

$$
\text{coefficient}=(-1)^{2s}\times(\text{the multiplicity}).
$$

> **The log chart is the chart in which the three sectors look alike.** The whole distinction between boson, fermion and ghost collapses to the sign of one coefficient.

**And the benefit sits one level up.** The earlier notes searched for a log-based formulation at the *field* and found nothing but costs. The log is not useful there. It is useful **above** the field, and §10.4 is where the use is visible: the sector distinction, which is the hardest part of the amplitude chart to state compactly, becomes a sign.

### 10.5 The Nesting Parameter Is the Scale

**The proper-time representation.** For a positive operator,

$$
\mathrm{Ld}(D)=-\int_{0}^{\infty}\frac{\mathrm{d}s}{s}\Bigl[\operatorname{tr}e^{-sD}-\operatorname{tr}e^{-s}\Bigr].
$$

Verified: $+3.3100744879$ on both sides, difference $6.7\times10^{-12}$.

**So a log-determinant is an integral over a scale of a trace.** The nesting therefore has a parameter, and the parameter is the proper time $s$ — equivalently $\ln\mu$.

**Rescaling is one more factor.** $\mathrm{Ld}(cD)=n\ln c+\mathrm{Ld}(D)$, verified at $c=0.3$, $2$ and $7.5$ to ten digits ($-0.3018439250$, $+5.3895160296$, $+9.3547835496$). Every scale at which the operator is normalised contributes exactly $n\ln c$: one trace, one logarithm.

**The reading, and it disposes of the puzzle that started this note.** The tower is not indexed by depth in the Lagrangian. It is indexed by **scale**. A decade of energy contributes one logarithm per factor per degree of freedom.

> **"The deeper we dig, the more $\ln$" is a statement about the number of scales at which the theory is compared with itself.**

And the renormalisation group is literally the recursion of §10.2, $\mathrm{Ld}(\mu)=\mathrm{Ld}(\mu_0)+\mathrm{Ld}(\text{the rescaling})$; dimensional transmutation is the statement that this recursion's constant of integration is a scale, $\ln(\Lambda/\mu)=-c/g^{2}$.

### 10.6 What $\mathrm{Ld}$ Cannot See, and Why the Gauge Field Must Be Differentiated

**The measurement.** With $\tilde\Sigma=\tilde\Sigma_t e_t+\tilde\Sigma_x\vec e_x+\tilde\Sigma_y\vec e_y+\tilde\Sigma_z\vec e_z$,

$$
\mathrm{Ld}(e^{\tilde\Sigma})=2\tilde\Sigma_t
$$

**exactly**, for every value of the spatial part. Measured at $\tilde\Sigma_t=0.3+0.4j$ with the spatial part set to $(0.5,-0.2,0.1)$, then to $(0,0,0)$, then to $(-0.9,0.7,0.4)$: the result is $+0.600000000+0.800000000j$ in all three cases.

**So every log-determinant in the tower is blind to six of the eight real components.** The phase is seen only through $\operatorname{Im}\tilde\Sigma_t$; the boost and the rotor are not seen at all.

**And the internal group acts trivially.** $\mathrm{Ld}(U\tilde\Xi U^{-1})=\mathrm{Ld}(\tilde\Xi)$, verified to $3.3\times10^{-16}$ on three random conjugations. The exponent of the log chart is invariant under the whole group, so the gauge structure is **absorbed by the chart** rather than carried by it.

**The consequence, and it is the tightest statement in this note.** Since $\mathrm{Ld}$ cannot see the traceless part, the traceless part cannot enter any level of the tower through a logarithm. It can enter only through a **derivative** of one:

$$
\partial_\mu\operatorname{tr}\tilde\Sigma
=\operatorname{tr}\bigl(\tilde\Xi^{-1}\partial_\mu\tilde\Xi\bigr)
=\partial_\mu\ln N(\tilde\Xi).
$$

And the corpus's own construction is exactly this: the kinetic term is the logarithmic derivative $\mathcal{A}_\imath=\tilde\Xi^{-1}\partial_\imath\tilde\Xi$, and the gauge field is $\mathcal{A}_\mu=\frac{1}{ig}\partial_\mu\ln U$.

> **The log-determinant tower is the scale tower. The dynamics is traceless, and it enters only through derivatives of logarithms — which is why every gauge field in physics is a logarithmic derivative and no gauge field is a logarithm.**

This sentence resolves the whole subject. The two observations the enquiry started from — that logarithms are everywhere, and that a gauge field is $\partial\ln U$ — are one observation: the log sees only the scale, so anything that is not a scale has to be differentiated out of it.

### 10.7 The Irregular Member

**The tower has four members and one function.**

$$
\underbrace{\ln\tilde\varsigma_\Psi}_{\text{element-valued}}\qquad
\underbrace{\operatorname{tr}\tilde\Sigma=\mathrm{Ld}(e^{\tilde\Sigma})}_{\text{classical}}\qquad
\underbrace{\mathrm{Ld}(D)}_{\text{one loop}}\qquad
\underbrace{\ln Z=\mathrm{Ld}(\cdot)+\text{const}}_{\text{all orders}}
$$

**Three of the four are $\mathrm{Ld}$.** The fourth is $\mathrm{Ld}$ up to an additive constant — the Gaussian normalisation $(n/2)\ln2\pi$, which is the only place in the tower where a *count* rather than a determinant appears. That is why degree-of-freedom counting appears to decouple from the logarithms: it enters in the constant and nowhere else.

**The first is not.** $\ln\tilde\varsigma_\Psi$ and $\ln\tilde\Xi$ take values in the algebra; $\mathrm{Ld}$ takes values in $\mathbb{C}$. And by §10.6, the trace of the element-valued logarithm recovers exactly $\mathrm{Ld}$. Therefore:

> **The traceless part of the field's logarithm is the only object in the whole tower that is not a log-determinant.**

**The general statement, so that the scope is exact.** For **any** element-valued logarithm $\ln A$ of an element of a matrix algebra, $\operatorname{tr}\ln A=\ln\det A$ is a log-determinant and the traceless part is not. So the irregularity is a property of every element-valued log, and not of this field in this model. What is specific to the corpus is narrower and it is the part that matters: **the field's logarithm is the only element-valued log that occurs in the tower at all.** Every other member is already a $\mathrm{Ld}$ of a matrix. So the classification is an inventory of this tower, and its general content is the one line *an element-valued log = a log-determinant plus a traceless remainder*.

**That one sentence explains every difficulty the earlier notes recorded.** The mode tower, the Jacobian, the branch problem, and the sector-exiting of the chart — all of them belong to that single irregular member and to nothing else. $\mathrm{Ld}$ has none of these defects: it is defined on any invertible operator, it needs no chart, it is invariant under the internal group, and it is additive over factors.

**So the correct programme is not "write the field as a logarithm".** It is: **the theory is already written in logarithms at every level above the field, and the field's own logarithm is the one member that does not fit.** The corpus is not missing a logarithmic formulation — it has one. The open question is what to do with the single member that is not a $\mathrm{Ld}$, and §10.6 answers it: differentiate it, which is what the corpus already does.

### 10.8 What This Predicts

**The counting prediction, scoped to one loop.** At one loop the effective action is exactly a sum of log-determinants, one per multiplet, with a coefficient fixed by the statistics:

$$
\Gamma_{1}=\sum_{\text{multiplets}}\ \pm\tfrac{1}{2}\ \text{or}\ \pm1\ \times\ \mathrm{Ld}\bigl(D_{\text{multiplet}}\bigr),
$$

and by §10.2 this sum is $\mathrm{Ld}$ of the **product** of the multiplets' operators, so it is a single $\mathrm{Ld}$ written in factored form. The number of logarithms is the number of factors, which is the number of multiplets, and it is not the loop order.

**What happens at two loops, stated so that the prediction is not overreached.** The claim does **not** extend naively. At two loops $\Gamma_{2}$ is a sum of integrals of products of propagators, and a product of propagators is not a log-determinant of a multiplet operator. There are three ways to say the same thing and it is worth choosing the right one:

| statement | true? |
|---|---|
| "the number of log-determinants equals the number of multiplets at every loop order" | **no** |
| "at one loop it does; beyond one loop the summands stop being multiplet log-determinants" | **yes** |
| "the whole of $\Gamma$ is a single $\mathrm{Ld}$, of a loop-corrected operator" | **only in a resummed scheme, and only for the two-particle-irreducible part** |

So the sharp form is: **the tower's factoring is a one-loop statement, and the loop expansion is what replaces it.** That is also why the earlier draft's phrasing was wrong and is corrected here: pushing to two loops does not add logarithms of multiplets, it changes the *kind* of object each term is.

**And the part of the prediction that survives at every order** is the sign: a bosonic contribution is negative and a fermionic or ghost contribution positive, at any loop order, because the coefficient's sign comes from the measure (the Gaussian against the Berezin integral) and not from the loop count. A bosonic term with a positive sign, or a fermionic term with a negative sign, is wrong before it is computed.

**The falsifier.** An observable whose logarithm is not a sum of $\mathrm{Ld}$'s. There is exactly one candidate in this note — the traceless part of the field's log, §10.7 — and §10.6 says why it cannot be cured. If a second candidate turns up, the theorem fails.

**What the theorem does not predict.** The magnitudes of the coefficients beyond their signs, and the couplings. Those are the content of the theory and not of the logarithm.

## 11. The Quantisation the Logarithm Does Support

**It is not a quantisation of the field. It is a quantisation of the state, and the corpus already has its state space.**

| | Fock route | log/state route |
|---|---|---|
| the primary object | the field on a mode basis | the state, or $\tilde\Sigma_\Psi=\ln\tilde\varsigma_\Psi$ |
| what is counted | occupation numbers | nothing |
| the vacuum | a mode condition, $\lvert 0\rangle$ | the constant field, $\tilde\Sigma_\Psi=-\ln n$ |
| the thermal state | a sum over modes | one affine plane |
| the entropy | $-\operatorname{tr}\tilde\varsigma_\Psi\ln\tilde\varsigma_\Psi$, nonlinear | $-\langle\tilde\Sigma_\Psi\rangle$, **linear** |
| the chart needed | linear | **this one** |
| what it cannot do | nothing, at the cost of the other chart | describe a pure state |

**This is the honest trade.** The log chart cannot expand modes; a formulation that never needs modes is the one it is built for. Entropy, temperature, equilibrium, the maximally mixed state and the second law are all objects of that kind. Particles, scattering and the $S$-matrix are not.

**What it would say that Fock does not.** That thermal equilibrium is a **plane** in the informational sector rather than a weighted sum over modes; that the maximally mixed state is a **constant field** rather than a distribution; that the entropy is a **pairing** rather than a functional. Those three are structural claims, and each is checkable against the corpus's existing thermodynamic articles, which currently reach the same numbers by Matsubara sums.

## 12. What This Note Does Not Claim

**It does not claim a logarithmic second quantisation exists.** It claims the opposite, with a proof sketch: $\ln Z$ keeps one cluster, second quantisation creates all of them, and the two operations are inverse.

**It does not claim the logarithms are fundamental.** It claims they are the interface, and that the interface is where almost all physics is stated.

**It does not claim the state chart replaces the Fock chart.** It claims they are complementary and that the boundary between them is the set of pure states.

**It does not claim the corpus already says this.** The linearity of the entropy in $\ln\tilde\varsigma_\Psi$ follows from the corpus's state parametrisation and is not stated in the informational sector's articles, which compute the entropy chain in the amplitude chart. Whether to add it there is a separate decision.

**It retracts one earlier claim.** An earlier draft argued that the material log chart is inadmissible because the physical locus is a unit-norm shell and the chart is therefore measure-zero. That premise is not in the corpus and is false; §9 withdraws it on the record and replaces the measure criterion with the algebraic one — complex spectrum, branch ambiguity, and the log leaving the sector.

**It does not claim $\mathrm{Ld}$ is new mathematics.** $\mathrm{Ld}=\ln\det$ is the standard log-determinant of the functional-integral literature. What is new here is the claim of §10.7: that the tower of logarithms in the corpus has exactly one member which is not a $\mathrm{Ld}$, that this member is the field's own logarithm, and that every difficulty the log chart has shown therefore belongs to a single object.

## 13. The Checks

| check | result |
|---|---|
| the log keeps one cluster | $\langle x^4\rangle_c=-0.001219\to0$ |
| $\ln Z$ additive over subsystems | $+0.0471553397$ both ways |
| eigenvalues of $\tilde\varsigma_\Psi$ | $\tfrac12(1\mp\lvert\vec s_\Psi\rvert)$, agreement $<10^{-12}$ |
| $N(\tilde\varsigma_\Psi)$ | $\tfrac14(1-\lvert\vec s_\Psi\rvert^{2})$, exact |
| pure state is null | $N=0$ at $\lvert\vec s_\Psi\rvert=1$ |
| $\ln$ of the state is Hermitian | $\lVert L-L^{\dagger}\rVert\le8.9\times10^{-16}$ |
| $S$ linear in $\tilde\Sigma_\Psi$ | $4.4\times10^{-16}$ |
| Gibbs affine, $S=\beta\langle H\rangle+\ln Z$ | $2.8\times10^{-17}$ to $2.2\times10^{-16}$ |
| maximally mixed is the constant field | $-\ln n$, exact |
| $\operatorname{tr}\tilde\Sigma=\mathrm{Ld}(e^{\tilde\Sigma})=\ln N$ | $+0.6000000000+0.8000000000j$, exact |
| $\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)$, non-commuting | $2.5\times10^{-15}$ at $\lVert AB-BA\rVert=7.06$ |
| local $\mathrm{Ld}(MD)=\sum 2\sigma_i+\mathrm{Ld}D$ | $9.2\times10^{-16}$ |
| statistics is the sign | boson $+1.1017783556$ at $-\tfrac12$; fermion $+3.3100744879$ at $+1$ |
| proper time, $\mathrm{Ld}$ as a scale integral | $6.7\times10^{-12}$ |
| rescaling $\mathrm{Ld}(cD)=n\ln c+\mathrm{Ld}D$ | exact at $c=0.3,2,7.5$ |
| $\mathrm{Ld}(e^{\tilde\Sigma})=2\tilde\Sigma_t$, spatial part invisible | identical to nine digits on three spatial values |
| conjugation invariance, $\mathrm{Ld}(U\tilde\Xi U^{-1})$ | $3.3\times10^{-16}$ |
| state spectrum real and positive | $0.05,0.95$ at $\lvert\vec s_\Psi\rvert=0.9$; principal log unique |
| material spectrum complex | $0.3\pm0.947723j$, $0.3\mp0.147723j$ |
| log branch ambiguity, material | same element to $1.3\times10^{-15}$, logs differ by $3.715166$ |
| log stays in the sector, state | $\lVert L_\Psi-L_\Psi^{\dagger}\rVert=4.4\times10^{-16}$ |
| log leaves the sector, field | $\lVert L_\Phi-L_\Phi^{\dagger}\rVert=1.692844$ |

## 14. Summary

The logarithm is one operation seen in ten places: it turns a multiplicative object into an additive one. That is why it appears in the partition function, the one-loop determinant, the entropy, the connection, the eikonal phase, the e-folds, the $\beta$ function, transmutation, the Kähler potential and the Boltzmann factor — ten multiplicative structures, one additive coordinate each. And that is why a quantisation built on it is impossible in the sense asked: $\ln Z$ deletes the products of clusters that second quantisation exists to create, measured as a connected four-point function going to zero.

The tower of logarithms is a theorem and not an observation, and §10 proves it in two propositions. Proposition one, $\operatorname{tr}A=\mathrm{Ld}(e^{A})$, supplies the step the earlier draft was missing: the "classical trace term" was never a trace, it is a log-determinant of the exponentiated field, so the whole tower is one function $\mathrm{Ld}=\ln\det$ applied to successive factors. Proposition two, $\mathrm{Ld}(AB)=\mathrm{Ld}(A)+\mathrm{Ld}(B)$, holds without commutativity and makes the classical/quantum split **exact** rather than perturbative — the label "one loop" names the operator, not the split. Two consequences follow that the earlier notes did not have. The statistics of a sector is the **sign** of its $\mathrm{Ld}$ coefficient, so the log chart is the one chart in which boson, fermion and ghost look alike — which is the benefit the earlier search at the field level failed to find, and it sits one level above the field. And $\mathrm{Ld}(e^{\tilde\Sigma})=2\tilde\Sigma_t$ exactly, so every log-determinant in the tower is blind to the traceless part; the traceless part can therefore enter only through a derivative of a logarithm, which is why every gauge field in physics is $\partial\ln U$ and none of them is a logarithm.

What the logarithm does support is the state. On the informational sector the state $\tilde\varsigma_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ has eigenvalues $\tfrac12(1\mp\lvert\vec s_\Psi\rvert)$ and norm $\tfrac14(1-\lvert\vec s_\Psi\rvert^{2})$, so the pure states are exactly the null elements and the logarithm is defined exactly on the mixed ones. There the chart closes — $\ln\tilde\varsigma_\Psi$ is Hermitian and stays inside the sector — the entropy is a pairing rather than a functional, the Gibbs state is a straight line, and the maximally mixed state is a constant field. And the admissibility criterion is **not** measure, as §9 withdraws on the record: the corpus places no unit-norm constraint on $\tilde\Xi$, so the material chart also covers an open dense set. What separates the two sectors is that the state's spectrum is real and positive, so its principal logarithm is unique and stays in the sector, while the field's spectrum is complex, so its logarithm needs a branch and leaves the sector. The measure argument that an earlier draft used does not discriminate, and this note no longer uses it.

The profusion of logarithms as the energy falls is therefore explained and not exploited: low energy is the interface, and the interface is logarithmic. The one quantisation the logarithm supports is the thermodynamic one, and the corpus has its state space already. And the tower has exactly one irregular member — the traceless part of the field's own logarithm — which is the only object in the whole structure that is not a log-determinant, and which is therefore the only place where a chart, a measure or a branch can go wrong.

---

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\Xi$ | the material field, an element-valued map on spacetime |
| $\tilde\varsigma_\Psi$ | the state, $\tfrac12(e_t+i\vec s_\Psi)$, Hermitian positive of unit trace |
| $\tilde\Sigma$ | the log of the material field, $\tilde\Xi=\exp\tilde\Sigma$ |
| $\tilde\Sigma_\Psi$ | the log of the state, $\tilde\Sigma_\Psi=\ln\tilde\varsigma_\Psi$ |
| $\mathrm{Ld}(A)$ | the log-determinant $\ln\det A$, the one function of the tower |
| $L_\Phi$, $L_\Psi$ | the logarithms $\ln\tilde\Xi$ and $\ln\tilde\varsigma_\Psi$, used only in §13 |
| $\vec s_\Psi$ | the Bloch vector of the state |
| $N$ | the norm, $\lambda_+\lambda_-$; equals the determinant of the matrix model |
| $Z$, $\ln Z$ | the generating functional and its logarithm |
| $\Gamma$ | the effective action |
| $D$ | the quadratic operator of the action |
| $D_{B}$, $D_{F}$, $D_{\mathrm{gh}}$ | the bosonic, fermionic and ghost fluctuation operators |
| $S$ | the entropy, unless written $S[\cdot]$ for an action |
| $\lambda_\pm$ | the eigenvalues of the state |

## Further Reading

**The state space.** [States, Observables and the Born Weight](../articles_physics/states-observables-and-the-born-weight.html) fixes $\tilde\varsigma_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ and the Bloch ball. [The Informational Sector: Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-composition-entanglement-and-entropy.html) builds the entropy chain in the amplitude chart.

**The split.** [The Informational Sector in the Primordial Model: The Grading, the Gelfand Route, and the Three Densities](../articles_physics/the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html) states the involution and the grading. [The Two Sectors: The Hermitian Split and the Four Bridges](../articles_physics/the-two-sectors-the-hermitian-split-and-the-four-bridges.html) states the split itself.

**The field side.** [The Two Exponentials](the-two-exponentials-working-in-sigma-inside-the-path-integral.html) computes the Jacobian of the field substitution and states where it is admissible. [The Action, the Field Equations, and the Admissibility of the Log Variable](the-action-the-field-equations-and-the-admissibility-of-the-log-variable.html) treats the substitution at the level of the equation.

**The promotion.** [The Lagrangian and the Second Quantisation](../articles_physics/the-lagrangian-and-the-second-quantisation.html) states the four steps and the field-redefinition invariance of the Peierls bracket. [The Promotion of the Free Fields](../articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) states what each quantisation costs. [Fock Space and Creation/Annihilation Operators](../articles_physics/fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html) states the ladder.

**The thermodynamic route.** [Quantum Thermodynamics in Biquaternionic Form](../articles_physics/quantum-thermodynamics-in-biquaternionic-form.html) and [Black Hole Thermodynamics in Biquaternionic Form](../articles_physics/black-hole-thermodynamics-in-biquaternionic-form.html) are the corpus's existing computations in the amplitude chart.
