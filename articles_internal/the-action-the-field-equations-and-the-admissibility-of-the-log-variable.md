# Internal Note: The Action, the Field Equations, and the Admissibility of the Log Variable

## The Answer

**The action is the only route, and the log variable is admissible on it.** The two statements are separate and both are true. The variation of the density produces the field equations, and a substitution $\tilde\Xi\mapsto\tilde\Sigma$ with $\tilde\Xi=\exp\tilde\Sigma$ is admissible exactly when $\exp$ is a chart on the field space — that is, exactly on the $N$-regular locus. On that locus the equations are produced and they are written below. Off it there is no substitution to make.

| question | answer | where |
|---|---|---|
| is the action the route to the equations? | **yes, and the only one used here** | §1, §2 |
| does the variation still produce equations after the substitution? | **yes** — stationarity is invariant under a diffeomorphism of the field space | §4 |
| is there a substitution at all? | **yes on the invertibles, no on the null cone** — and $\exp$ maps onto the invertibles | §5 |
| which closures admit it? | centre **yes**, first/second closure of spin one half **no**, material sector **yes but the variable leaves the sector** | §6, §7 |
| does the density stay admissible? | **no** — it leaves the quadratic class | §7.3 |
| are the equations the same? | **no** — a quadratic term appears in each | §6 |

**What the reader should take away.** The substitution costs nothing in stationarity and costs everything in bookkeeping. The equations exist, they are written in §6, and they are the ordinary equations of the substituted field; what is lost is the classification the free layer is built on, the sector label of the material field, and the positivity of the chart.

## 1. What "the action" Means Here, and the Word That Collides

**Two objects, one word.** The corpus uses *action* in two senses and this note keeps them apart. The **action of the algebra** is left multiplication of $\mathbb{B}$ on a carrier, $\Lambda_{\mathrm{id},a}=L_a$. The **action** of a field theory is the functional

$$
S=\int d^{4}x\;\mathcal L_{\mathrm{free}} .
$$

Everything in this note is the second. The first is a linear map; the second is a number assigned to a field; no statement about one transfers to the other.

**The three ingredients.** A density $\mathcal L_{\mathrm{free}}$, which is a function of the field and its first derivatives at one event; a domain, which is the set of field configurations on which the integral converges; and stationarity, which is the condition that the first variation vanish at fixed boundary data. The equation is the content of the third, and it is read off the first.

**The dimensions, stated once.** The algebra is $\mathbb{B}\cong M_2(\mathbb{C})$, real dimension $8$ and complex dimension $4$. Its three closures are the centre $\mathbb{C}e_t$ of real dimension $2$, the minimal left ideal $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ of real dimension $4$, and the material sector $\mathbb{B}_\Phi=\{X:X^{*}=-X\}$ of real dimension $4$. A field is a map from spacetime into one of the three, and the log variable is a map into $\mathbb{B}$.

## 2. How the Variation Produces the Equation

**The condition.** For a density that depends on the field and on its first derivatives, stationarity at fixed boundary data is

$$
\frac{\delta S}{\delta\tilde\Xi}=0
\quad\Longleftrightarrow\quad
\partial_\mu\!\left(\frac{\partial\mathcal L_{\mathrm{free}}}{\partial(\partial_\mu\tilde\Xi)}\right)-\frac{\partial\mathcal L_{\mathrm{free}}}{\partial\tilde\Xi}=0 .
$$

**The reason the free layer's equations are linear.** Every term of $\mathcal L_{\mathrm{free}}$ is quadratic, so the derivative in $\tilde\Xi$ is linear in $\tilde\Xi$ and the derivative in $\partial_\mu\tilde\Xi$ is linear in $\partial_\mu\tilde\Xi$. The equation is therefore linear in the field, and the linearity is exact rather than a limit. The roster that keeps the quadratic terms and deletes the rest is the criterion of the free layer: a term is admissible when it is quadratic in the fields and of dimension four.

**The instance that will be substituted.** On the centre, with the value real, the density and its equation are

$$
\mathcal L_{\mathrm{free}}=\tfrac12(\partial_\mu h)(\partial_\mu h)-\tfrac12 m^{2}h^{2},
\qquad
\Box_\Phi h+m^{2}h=0 ,
$$

and with the value complex, $\Xi_t$, the density is the sum of the two real densities of the two coefficients and the equation is one complex equation, two real ones.

## 3. The Substitution, and Why It Is Admissible Before Any Computation

**The theorem.** Let $S$ be a functional on a field space $\mathcal F$, and let $\Phi:\mathcal G\to\mathcal F$ be a diffeomorphism. Then

$$
\delta S=0\ \text{on}\ \mathcal F
\quad\Longleftrightarrow\quad
\delta\bigl(S\circ\Phi\bigr)=0\ \text{on}\ \mathcal G .
$$

**The proof is one line.** The set of stationary points is the set where the first variation vanishes, and a diffeomorphism carries one set onto the other. No computation with the density is needed, and none can fail.

**The hypothesis, and how it is met.** The map must be a diffeomorphism, which for a pointwise map means that the differential of $\tilde\Sigma\mapsto\exp\tilde\Sigma$ is invertible. In the matrix model that differential is $X\mapsto\int_0^1e^{s\tilde\Sigma}Xe^{(1-s)\tilde\Sigma}ds$, whose determinant is $\prod_{i<j}\bigl((e^{\lambda_i}-e^{\lambda_j})/(\lambda_i-\lambda_j)\bigr)^{2}$ on the eigenvalues $\lambda_i$ of $\tilde\Sigma$. It vanishes exactly when the two eigenvalues differ by a nonzero multiple of $2\pi i$, so the exponential is a local diffeomorphism on the complement of those walls and a covering onto the invertibles, with discrete fibres. On each chamber the substitution is a chart and the theorem applies; across a wall the two charts are related by the same $2\pi$ that the double cover of the centre carries.

**What the theorem does not say.** It does not say the substituted density is admissible, that its equations have the same form, that the field space is the same, or that the two actions agree off shell. It says one thing: the stationary points correspond. Every other question is §6 and §7.

## 4. Where the Chart Is Defined, and Why It Is the Same Locus as the Polar Decomposition

**The exponential is onto the invertibles.** For $\mathbb{B}\cong M_2(\mathbb{C})$, every invertible element has a logarithm, so

$$
\exp:\mathbb{B}\longrightarrow \mathbb{B}^{\times}=\{\tilde Q:N(\tilde Q)\neq0\}
$$

is surjective, and its image misses exactly the null cone. Verified on four random $N$-regular elements: $\lVert\exp(\log\tilde Q)-\tilde Q\rVert$ at $3.1\times10^{-15}$ or better.

**The trace is the logarithm of the norm.** Since $N$ is the determinant of the matrix model, $\det\exp=\exp\operatorname{tr}$, so for $\tilde\Xi=\exp\tilde\Sigma$,

$$
N(\tilde\Xi)=e^{\operatorname{tr}\tilde\Sigma},\qquad \operatorname{tr}\log\tilde Q=\log N(\tilde Q).
$$

Verified: $N(\exp\tilde\Sigma)=-0.5056475608+2.1673377606i$ against $\exp(\operatorname{tr}\tilde\Sigma)=-0.5056475608+2.1673377606i$; and $\operatorname{tr}\log\tilde Q$ equal to $\log N(\tilde Q)$ on three of four random elements, the fourth differing by $2\pi i$ in the imaginary part, which is the branch.

**The consequence for the domain.** $\lvert N(\exp\tilde\Sigma)\rvert=e^{\operatorname{Re}\operatorname{tr}\tilde\Sigma}\neq0$ always, so no exponential is null. The log chart is therefore defined exactly on the complement of the null cone, which is the $N$-regular locus — and that is the locus on which the complete polar decomposition is stated. **The log chart and the polar decomposition have the same domain and fail together.**

**The split the trace gives.** Writing $\tilde\Sigma$ as its trace part and its traceless part is the polar decomposition of $\tilde\Xi$:

| slot of the polar word | where it sits in $\tilde\Sigma$ | real parameters |
|---|---|---|
| scale $\varrho$ | $\operatorname{Re}\operatorname{tr}\tilde\Sigma=2\ln\varrho$ | $1$ |
| phase $\theta_{\mathrm{pha}}$ | $\operatorname{Im}\operatorname{tr}\tilde\Sigma=2\theta_{\mathrm{pha}}$ | $1$ |
| boost and rotor | the traceless part | $6$ |

$1+1+6=8$. This is the one structural gain of the whole substitution, and it is exact: the logarithm linearises the polar decomposition into a sum.

## 5. The Equations in the Log Chart

**The centre, real value.** With $h=\exp\Sigma_t$ and $\Sigma_t$ real,

$$
\mathcal L_{\mathrm{free}}=\tfrac12 e^{2\Sigma_t}\Bigl[(\partial_\mu\Sigma_t)(\partial_\mu\Sigma_t)-m^{2}\Bigr],
\qquad
\boxed{\;\Box_\Phi\Sigma_t+(\partial_\mu\Sigma_t)(\partial_\mu\Sigma_t)+m^{2}=0\;}
$$

**The centre, complex value.** With $\Xi_t=\exp\Sigma_t=\varrho e^{i\theta_{\mathrm{pha}}}$ and $\Sigma_t=\sigma+i\theta_{\mathrm{pha}}$, one complex equation, two real ones:

$$
\boxed{\;\Box_\Phi\sigma+(\partial\sigma)^{2}-(\partial\theta_{\mathrm{pha}})^{2}+m^{2}=0,\qquad
\Box_\Phi\theta_{\mathrm{pha}}+2(\partial_\mu\sigma)(\partial_\mu\theta_{\mathrm{pha}})=0\;}
$$

**The shape, on the centre.** One d'Alembertian, one quadratic derivative term, one constant. The derivation is the same three lines in each case: differentiate the density with respect to the field, differentiate it with respect to the derivative, subtract. Both equations above are read off the density directly, not rewritten from the linear equation, which is the point of §3.

**The material sector, where the shape is not transferable.** For $\tilde\Xi_\Phi=ia\,e_t+\vec v$ the logarithm exists off the cone, and the mass term has the same form, since $N(\tilde\Xi_\Phi)=e^{\operatorname{tr}\tilde\Sigma}$ with $\operatorname{tr}\tilde\Sigma=2(\ln\varrho+i\theta_{\mathrm{pha}})$. The kinetic term does not transfer, and the reason is not the sector: it is that

$$
\partial_\mu e^{\tilde\Sigma}\neq e^{\tilde\Sigma}\,\partial_\mu\tilde\Sigma
\qquad\text{unless}\qquad [\tilde\Sigma,\partial_\mu\tilde\Sigma]=0 .
$$

The exact statement is the Fréchet derivative $\partial_\mu e^{\tilde\Sigma}=\int_0^1e^{s\tilde\Sigma}(\partial_\mu\tilde\Sigma)e^{(1-s)\tilde\Sigma}ds$. Measured on a pair with commutator of order one, the difference between the two sides is $0.336071$; on the centre it is $7.6\times10^{-11}$, and the integral formula reproduces the numeric derivative to $6.5\times10^{-7}$ in both cases. So the two-term shape $\Box\tilde\Sigma+N(\vec\nabla\tilde\Sigma)+\text{mass}$ is exact on the centre, and on the material sector it is exact only for a $\tilde\Sigma$ that commutes with its own derivatives.

**The sector, separately.** For $\tilde\Xi_\Phi=2i\,e_t+1.2\vec e_z$ the log variable is

$$
\tilde\Sigma=\bigl(\ln\varrho\bigr)e_t\oplus i\tfrac{\pi}{2}e_t\oplus\tfrac{\xi_{\mathrm{pot}}}{2}(-\vec e_z),
\qquad \ln\varrho=+0.470004 ,
$$

whose Hermitian defect is $\pi$ — it is not anti-Hermitian. Verified: $\exp\tilde\Sigma=2i\,e_t+1.2\vec e_z$ at $7.2\times10^{-16}$, and $\tilde\Sigma-\tilde\Sigma^{*}$ nonzero. So in the material sector the field is anti-Hermitian and the variable is not, and the sector label is lost.

**The first closure of spin one half, where the chart is empty.** Every element of $S_+$ is null, $N\equiv0$, so no element of $S_+$ is invertible and none has a logarithm. The substitution is not defined anywhere on that closure. This is the same total isotropy that makes the algebraic polar word fail there, and the two failures are one failure.

## 6. The Four Conditions the Substitution Must Meet

### 6.1 Invertibility: the null cone is excluded

$\exp$ misses the null cone and nothing else. Per closure:

| closure | null cone | what the chart misses |
|---|---|---|
| $\mathbb{C}e_t$ | $\Xi_t=0$ | the vacuum, and only the vacuum |
| $\mathbb{R}e_t$ | $h=0$ | **all $h<0$**: the real exponential is positive |
| $S_+$ | the whole closure | everything |
| $\mathbb{B}_\Phi$ | $\lvert\vec v\rvert=\lvert a\rvert$ | the light cone |

The real line is the damaging row, and it is not a branch artefact. The free density is even in $h$, so $h$ and $-h$ are distinct configurations with identical dynamics; the real exponential describes one of each pair.

### 6.2 Sector closure: the variable leaves the material sector

**The sharpening.** If the log variable is confined to the sector, the field is confined to the unit shell:

$$
\tilde\Sigma\in\mathbb{B}_\Phi\ \Longrightarrow\ \bigl\lvert N\bigl(\exp\tilde\Sigma\bigr)\bigr\rvert=1 ,
$$

because $\tilde\Sigma^{*}=-\tilde\Sigma$ gives $\bigl(\exp\tilde\Sigma\bigr)^{*}=\exp(-\tilde\Sigma)$, so $\exp\tilde\Sigma$ is unitary and a unitary element has norm of modulus one. Verified on four random anti-Hermitian generators: $\lvert N(\exp\tilde\Sigma)\rvert=1.000000000000$ in each.

**What that costs.** A material field of modulus-one norm has $\varrho=1$ and $N$ real. It is a Lorentz rotor and nothing else: no scale, no mass. So the material log variable confined to its own sector describes the Lorentz group, and the scale must be carried by the central $e_t$ direction, which leaves the sector.

### 6.3 Quadraticity: the density leaves the admissible class

The criterion of the free layer is that a term be quadratic and of dimension four. Under the substitution,

$$
e^{2\Sigma_t}=1+2\Sigma_t+2\Sigma_t^{2}+\tfrac43\Sigma_t^{3}+\cdots
$$

so the density contains $\Sigma_t^{2}(\partial\Sigma_t)^{2}$ of dimension $6$, $\Sigma_t^{3}(\partial\Sigma_t)^{2}$ of dimension $7$, and every higher term. The substituted density is admissible on the dimension clause and fails the quadratic clause, with an infinite tower of terms. Since every coefficient in that tower is fixed by the exponential, the free layer's ledger of parameters does not apply to it at all.

### 6.4 Measure: the Jacobian

If the promotion is a functional integral rather than a canonical quantisation, the chart brings

$$
\mathcal D\tilde\Xi=\exp\!\left(\int d^{4}x\;\operatorname{tr}\tilde\Sigma(x)\right)\mathcal D\tilde\Sigma ,
$$

a linear term in the exponent and not a constant. Under the corpus's canonical quantisation no field integral is taken, so the term is inert today; it is not inert in principle, and it is the term that would appear first in the promotion.

## 7. The Ledger

| item | quadratic chart | log chart |
|---|---|---|
| stationarity | the criterion | **identical set** |
| equation | linear | quadratic in the derivatives of the variable |
| density admissible | yes | **no**: infinite tower |
| parameter count | closed | not closed |
| chart global | yes on the closure | **no**: null cone excluded |
| sector label of the field | carried by the field | **lost**: variable leaves the sector |
| scale | $\varrho$ free | $\varrho$ free in $\mathbb{C}e_t$; **frozen at $1$** if confined to $\mathbb{B}_\Phi$ |
| polar decomposition | a product | **a sum**: trace plus traceless |
| measure | trivial | $e^{\int\operatorname{tr}\tilde\Sigma}$ |

## 8. The Strongest Objection

**"Then the substitution is a loss with no gain, and the answer should be no."** The gain is the last row of the table and it is not decorative: the logarithm turns the polar word from a product of four factors into a sum of two pieces, and the two pieces are the two scalar quantities of the theory — the scale and the phase — read as the trace of one element. Every statement about the polar decomposition becomes a statement about a linear decomposition, and the statements about the trace survive the substitution while the statements about the product do not.

**The answer to the objection, in one sentence.** The substitution is admissible and produces the equations; what it costs is the classification, and the classification is the free layer's entire content. A writer who substitutes should say so in the same paragraph and should not carry the free layer's claims across the substitution.

## 9. The Checks

| check | result |
|---|---|
| $\exp$ onto the invertibles: $\exp(\log\tilde Q)=\tilde Q$ | $3.1\times10^{-15}$ or better, four elements |
| $N(\exp\tilde\Sigma)=\exp(\operatorname{tr}\tilde\Sigma)$ | exact to all printed digits |
| $\operatorname{tr}\log\tilde Q=\log N(\tilde Q)$ | $3$ of $4$; the fourth off by $2\pi i$ |
| anti-Hermitian generator gives $\lvert N\rvert=1$ | $1.000000000000$, four generators |
| material log is not anti-Hermitian | Hermitian defect $\pi$ |
| $\exp\tilde\Sigma$ reproduces the material element | $7.2\times10^{-16}$ |
| $\Box_\Phi e^{\Sigma}=e^{\Sigma}\bigl[\Box_\Phi\Sigma+(\partial\Sigma)^{2}\bigr]$ | difference exactly $0$ |
| the real-scalar equation from the density | $\Box_\Phi\Sigma_t+(\partial\Sigma_t)^{2}+m^{2}=0$, by symbolics |
| the complex-scalar pair from the density | the two equations of §5, by symbolics |
| null-graded and harmonic $\Sigma$ keeps $\Box_\Phi$ vanishing | $\Box_\Phi e^{\Sigma}=0$ |
| requires $[\tilde\Sigma,\partial_\mu\tilde\Sigma]=0$ off the centre | difference $0.336071$ against $7.6\times10^{-11}$ on the centre |
| the Fréchet derivative reproduces $\partial_\mu e^{\tilde\Sigma}$ | $6.5\times10^{-7}$ |

## 10. Summary

The action produces the equations, and the substitution is admissible because stationarity is invariant under a diffeomorphism of the field space. The equations in the log chart are §5: one d'Alembertian, one squared gradient, one mass. The substitution is defined exactly where the field is $N$-regular, which is exactly where the complete polar decomposition is defined, and it fails on the three closures for the reasons those closures already give: the centre loses only the vacuum, the real line loses half its field space, the first closure of spin one half loses everything, and the material sector keeps the field but not the variable.

---

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, real dimension $8$, complex dimension $4$, $\cong M_2(\mathbb{C})$ |
| $\mathbb{C}e_t$ | the centre, the spin-zero closure, real dimension $2$ |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ | the first closure of spin one half, real dimension $4$ |
| $\mathbb{B}_\Phi$ | the material sector, anti-Hermitian, real dimension $4$ |
| $\tilde\Xi$ | the field, an element-valued map on spacetime |
| $\Xi_t$ | the central coefficient of a spin-zero field, $\tilde\Xi=\Xi_t e_t$ |
| $\tilde\Xi_{\mathrm{sp}}$ | the spinor field, a point of $S_+$ |
| $\tilde\Xi_\Phi$ | the material field, $ia\,e_t+\vec v$ with $a,\vec v$ real |
| $\tilde\Sigma$ | the log variable, $\tilde\Xi=\exp\tilde\Sigma$ |
| $\Sigma_t$ | the central log variable, $\Sigma_t=\sigma+i\theta_{\mathrm{pha}}$ |
| $\varrho$, $\theta_{\mathrm{pha}}$ | the scale and the phase, $\Xi_t=\varrho e^{i\theta_{\mathrm{pha}}}$ |
| $\xi_{\mathrm{pot}}$ | the boost rapidity |
| $N$, $B$ | the norm and its polar form |
| $\operatorname{tr}$ | the trace of the matrix model, $N=\det$ |
| $\Box_\Phi$ | the central second-order operator |
| $\mathcal L_{\mathrm{free}}$ | the density of the free layer |
| $S$ | the action, $\int d^{4}x\,\mathcal L_{\mathrm{free}}$ |

## Further Reading

**The route.** [The Density and the Action of the Free Layer](../articles_physics/the-density-and-the-action-of-the-free-layer.html) assembles the density and the action. [The Field Equation of the Free Layer](../articles_physics/the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html) varies it and solves the result. [The Fields and Admissible Terms of the Free Layer](../articles_physics/the-fields-and-admissible-terms-of-the-free-layer.html) states the quadratic-and-dimension-four criterion the substitution breaks.

**The competing route, recorded and not adopted here.** [The Differentiable Field: One Primary Equation and the Linear Sector](../articles_physics/the-differentiable-field-one-primary-equation-and-the-linear-sector.html) derives the wave equation from a differentiability condition with no action at all. This note uses the action, as asked; the two routes share the eikonal and differ on the wave equation.

**The locus.** [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html) states the decomposition on the same locus that this note's chart occupies. [Algebra and Element Conventions](../articles_maths/algebra-and-element-conventions.html) fixes the polar word and the glyphs. [Index and Notation Conventions](../articles_maths/index-and-notation-conventions.html) fixes the role labels used above.

**The closures.** [The Carriers, the Representation, the Spin and the Closure](../articles_maths/the-carriers-the-representation-the-spin-and-the-closure.html) for the list of three and the closure rules; [The Spin-Zero Centre Subspace](../articles_physics/the-spin-zero-centre-subspace.html), [The Spin-Half Bispinor Spaces](../articles_physics/the-spin-half-bispinor-spaces.html) and [The Spin-One Anti-Hermitian Subspace](../articles_physics/the-spin-one-anti-hermitian-subspace.html) for the form of the field and the polar decomposition in each case.
