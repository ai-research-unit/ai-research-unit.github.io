# __The Lagrangian Method: From a Truncated Effective Lagrangian to the Feynman Diagram (simplified)__

----> <a href="../articles_physics/the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A truncation — a density cut at a stated degree — is turned into diagrams by one method with one input and four stages in a fixed order: stage $0$ writes the truncated density and splits it as $\mathcal{L}=\mathcal{L}_{2}+\mathcal{L}_{\ge3}$, stage $1$ defines the generating functional $Z[J]$, stage $2$ inverts the quadratic part exactly (the inverse $\Delta$ being the propagator), stage $3$ expands the rest in the coupling (one monomial, one vertex), stage $4$ contracts the expansion into diagrams — and the input is never one density but a *family* labelled by a cutoff, so that what was cut carries a quotable error.

## The Load-Bearing Ideas

### 1. The chain in one display

The input is $S[\Xi]=\int\mathrm{d}^{4}r\,\mathcal{L}(\Xi,\partial\Xi)$ with $\mathcal{L}=\mathcal{L}_{2}+\mathcal{L}_{\ge3}$. The four stages:

$$
Z[J]=\int\mathcal{D}\Xi\exp\bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\bigr),\qquad
\theta_{\mathrm{act}}=2\pi\mathrm{Re}\,S,\quad
\theta_{\mathrm{src}}=2\pi\int J\Xi;
$$

$$
Z[J]=e^{\,iS_{\mathrm{int}}[\delta/i\delta J]}Z_{0}[J],\qquad
Z_{0}[J]=(\det W)^{-1/2}\exp\Bigl(-\tfrac12\int J\Delta J\Bigr),\qquad
\Delta=iW^{-1};
$$

$$
e^{\,iS_{\mathrm{int}}[\delta/i\delta J]}=\sum_{n\ge0}\frac{1}{n!}\bigl(iS_{\mathrm{int}}\bigr)^{n},
\qquad\text{one monomial}\longrightarrow\text{one vertex at one point};
$$

and stage $4$ collects the terms into the diagrams, read by four rules, then amputates and puts legs on shell for an $S$-matrix element. ($Z_{0}$ and $\Delta$ in the second display use the Original Planck Units $h=1$, $\hbar=1/(2\pi)$.) The stages form one order and not a preference: stage $2$ follows $0$ because it inverts the part stage $0$ isolated; $3$ follows $2$ because it expands the exponential whose action on the Gaussian is known; $4$ follows $3$ because a contraction needs a series to contract. Any other order inverts what is not there or expands what has not been defined.

| stage | the job | the object built |
|---|---|---|
| $0$ | state the truncation, group the list | $\mathcal{L}=\mathcal{L}_{2}+\mathcal{L}_{\ge3}$ |
| $1$ | define what is computed | $Z[J]$ |
| $2$ | invert the quadratic part | $\Delta$, the propagator |
| $3$ | expand the polynomial part | one vertex per monomial |
| $4$ | contract and read | diagrams, the $S$-matrix |

The density is cut, and the cut is an input. No concrete $\mathcal{L}$ is complete; what the method requires is a *declared* incompleteness — which terms were cut, how large they are in the expansion parameter, and in which regime the estimate holds. A density supplied without those three statements is not an input but an assertion, and no later stage can supply the error bar it lacks.

### 2. The split is by field degree, the expansion by coupling

Four facts do the work:

| fact | consequence |
|---|---|
| $\mathcal{L}_{2}$ is quadratic in the field | its integral is Gaussian and exact, so the propagator is exact to all orders |
| $\mathcal{L}_{\ge3}$ is polynomial in the field | its monomials are local, so a vertex sits at one point |
| each factor of $S_{\mathrm{int}}$ costs one power of the coupling | the number of vertices is the order, so the series organises itself |
| the expansion parameter is the coupling, not the field degree | a quartic is one vertex at order $\lambda$, not fourth order |

The third row is the one usually misstated: the split is by field degree (which makes stage $2$ Gaussian and stage $3$ polynomial) while the expansion is by coupling, and the method works because the two gradings need not agree. The first row is the one usually overclaimed: exact means exact per mode — the operator is inverted exactly, and what the infinite product of eigenvalues means is the regularisation's business. Stage $2$ never approximates the quadratic part. The second row is what makes diagrams drawable: a non-local interaction has no single point at which to put a vertex, and the corpus's locality filters exclude such terms before stage $0$ begins.

### 3. The input is a family, and the name is the effective Lagrangian

Stage $0$ is handed a member, not *the* density:

$$
\mathcal{L}_{\Lambda}=\sum_{d_{i}\le d_{\max}(\Lambda)}g_{i}(\Lambda)\,\mathcal{O}_{i}[\Xi],\qquad d_{1}\le d_{2}\le\cdots
$$

with $\Lambda$ the label (the cutoff), $g_{i}(\Lambda)$ the coefficients (the Wilson coefficients), $d_{i}$ the degrees (the power counting) and $Q/\Lambda$ the small number the truncation is ordered by. The label is part of the definition, not a cut imposed from outside: symmetry and field content fix which operators *may* appear but not how many, since the admitted set is infinite once derivatives are allowed; the label is what turns it into a finite list. The coefficients depend on the label, and the dependence is not optional: a coefficient at one label absorbs the effect of the operators dropped at that label, so a coefficient quoted without its label is an incomplete statement, and translating between labels is a separate operation.

Five words change under the name — density cut at a degree $\to$ effective Lagrangian, $\Lambda\to$ cutoff, $g_{i}(\Lambda)\to$ Wilson coefficient, $d_{i}\to$ power counting, $Q/\Lambda\to$ expansion parameter — and no stage changes, because nothing in stages $1$–$4$ refers to a scale ratio. What the name adds is a statement about the input (the most general density consistent with the symmetries, cut where the accuracy requires) and one decision the stages do not contain: which admitted terms to keep for a stated accuracy.

Two expansions are at work and they are not the same. The *series* is the expansion of the exponential in the coupling, truncated by stages $3$ and $4$; the *family* is the expansion of the density in the ratio of the observable's scale to the cutoff, truncated by stage $0$. A calculation that declares one and not the other is ordered in one direction only, and the two orderings do not commute.

What the name carries is a theorem: the most general Lagrangian consistent with the symmetries of a low-energy theory reproduces the low-energy limit of every parent theory sharing those symmetries, the parent entering only through the coefficient values — the list is the symmetries', the numbers are the parent's. Such a density is not renormalisable in the old sense, since each order in $1/\Lambda$ brings new coefficients; that is a property of the construction, not a defect, and the count of coefficients at each order is the count of measurements the application must supply — which is why non-renormalisability is not filed among the method's boundaries. The label is also not a regularisation: a regularisation is removed at the end, the label stays because the coefficients depend on it while observables do not.

Two members $\mathcal{L}_{\Lambda}$ and $\mathcal{L}_{\Lambda'}$ ($\Lambda'$ the lower) agree to order $k$ if every observable computed from either differs by terms of order $k+1$ in the ordering parameter. Three consequences: agreement is about observables, not densities (two densities differing by an operator vanishing on the equations of motion agree at every order, so the family is an equivalence class of densities); agreement is order by order, so advancing a member is *restoring a term whose effect was previously estimated as small*, the estimate and the term being the same information read twice; and agreement is transitive only within the claimed order.

The degree read against the dimension of the base space sorts the list into three regimes: below the marginal degree operators grow (relevant — cannot be dropped at any order), at it they are stationary (marginal — unsuppressed, coefficients must be measured), above it they shrink (irrelevant — cut with controlled error). The sort is of the list and not of the physics: an irrelevant operator is not unphysical, it is one whose effect at the label in use is smaller than the quoted error, and raising the label makes it relevant. The corpus's own truncations sit at the marginal degree, a rung stopping at two derivatives because the third derivative's operator is irrelevant at the rung's label.

Choosing the label is two-sided: from below it must be high enough that the cut operators are irrelevant *for the observables of interest*; from above it must be low enough that the retained marginal coefficients are measurable. The interval between is the domain in which the method is useful; when it is empty the remedy is not a better calculation but a different member, a different grading, or a different method. A member is reached top-down (from a known parent, coefficients computed order by order; the cost is a parent that must be known and calculable) or bottom-up (from symmetries and field content alone, every coefficient measured; the cost is one measurement per coefficient at one label). Neither is more fundamental: the bottom-up route cannot predict a coefficient, the top-down route cannot run without a parent, and where they meet they must agree — the strongest check the corpus has.

### 4. What the method is not

It is not a derivation of the quantisation (the promotion is a postulate, stated once and imported); not a derivation of any particular theory (the algebra's compact part is $\mathrm{U}(2)$ of dimension four with a two-dimensional module, and the strong and electroweak groups sit outside it, so when the density is the Standard Model's the corpus is transcribing); and not exact as a whole — stage $2$ is exact and each order is exact, the sum is not. It is also not the only route: a lattice evaluates the same integral without expanding. The claim is not that every question is answered by diagrams, but that the questions it answers are answered in one fixed order with the errors of truncation located.

### 5. The three boundaries

First, the quadratic part may not be invertible. For the connection the unfixed kernel is $p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath}$, which annihilates the momentum itself: $(p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath})p_{\jmath}=p^{2}p_{\imath}-p_{\imath}p^{2}=0$, so there is no inverse and no propagator. The statement is not numerical — the spectrum is $\{p^{2},p^{2},0\}$ exactly, since $p^{2}p_{\imath}-p_{\imath}(p\cdot p)=0$ identically, so $p$ is a zero eigenvector for every momentum. Adding $M^{2}\delta_{\imath\jmath}$ moves that eigenvalue to $M^{2}$ and leaves the other two at $p^{2}+M^{2}$, so the deformed kernel is invertible with smallest eigenvalue $M^{2}$. The zero mode is the orbit of the local symmetry seen at the level of the free theory. The repair is a fixing condition at the price of two new sectors: adding $-\tfrac{1}{2\zeta}(\partial\cdot A)^{2}$ makes the kernel invertible and the Faddeev–Popov identity supplies the ghost determinant that keeps unitarity, giving the $R_{\xi}$ family

$$
\frac{P}{p^{2}-M^{2}}+\frac{\zeta L}{p^{2}-\zeta M^{2}},
$$

with $\zeta=1$ the Feynman–'t Hooft choice (pole at the physical mass), $\zeta=0$ the Landau choice (transverse part alone) and $\zeta\to\infty$ the Proca propagator (unitary gauge, Goldstones removed). The boundary is structural, not the algebra's: the kernel is singular because the density is invariant under a local transformation, a property of any transcription; what the algebra adds is the axis of the deformation, not the existence of the zero mode.

Second, the series is asymptotic. The standard illustration is $\int_{-\infty}^{\infty}\mathrm{d}x\exp(-\tfrac12x^{2}-\lambda x^{4})$, whose expansion coefficients $a_{k}=(-1)^{k}(4k-1)!!\sqrt{2\pi}/k!$ grow factorially. Computed in logarithms to one hundred orders, $\lvert a_{k}\rvert^{1/k}$ equalled $49.49$, $106.12$, $279.78$ and $571.92$ at $k=10,20,50,100$ — rising like $16k/e$ — so the radius is zero: the coefficients outrun any exponential. At $\lambda=0.1$ the exact integral is $2.1497$ while the series' terms are $-0.752$, $1.316$, $-4.343$ and $21.17$, so the partial sums run $1.7546$, $3.0706$, $-1.2721$ and $19.8987$ — they do not approach the answer, they leave it. A fixed-order truncation is therefore an approximation whose error falls until an optimal order and then grows, and the optimal order is not known without a non-perturbative estimate. The honest statement: the method computes each order exactly and never computes the sum exactly. What is not a failure is the per-order exactness — the coefficient at order $n$ is right for all $n$ anyone computes; divergence is a statement about the limit, not about any term.

Third, strong coupling. The expansion parameter is the coupling, so $g\gtrsim1$ ends the method: the terms do not fall, the optimal truncation is at order zero, and the diagrams say nothing. Four classes of physics are then invisible order by order: confinement (a potential growing with separation, which no finite set of exchanged gluons produces), chiral symmetry breaking (the pseudoscalar octet's masslessness in the chiral limit being a property of the vacuum and not of any vertex), instantons and monopoles (classical solutions not connected to the perturbative vacuum, hence in no Taylor coefficient), and phase transitions (a non-analyticity, which a power series cannot represent). The corpus cites these rather than deriving them. The boundary is the method's, not the algebra's: nothing in $\mathbb{B}$ makes a coupling large or small; the coupling is a coefficient in a density, and the density is physics.

| failure | the symptom | the repair, or the regime |
|---|---|---|
| the quadratic part is not invertible | the kernel has a zero eigenvalue on the orbit | gauge fixing and ghosts; the $R_{\xi}$ family |
| the series is asymptotic | coefficients grow factorially; zero radius | truncate at the optimal order; the error there is of the order of the first omitted term |
| the coupling is large | the expansion parameter is of order one | a different method; diagrams say nothing |

The three are independent and a computation can meet two at once: QCD at low momentum meets the third and its consequences; QED meets only the second at accessible energies, and never the first or the third. All three are properties of the method and none of the algebra — the zero mode would be there in any transcription of the same integral. What the algebra changes is where each is *read* (the zero mode is the orbit in $\mathbb{B}_{\Phi}$; the coupling is a coefficient in a density built from the corpus's pairings), and it supplies the grading of the operators — the corpus's carriers have dimensions $1$, $2$ and $3$, so the monomial degrees are fixed — but not the label, which is where the list stops and is a choice made against a measurement.

## What the Article Does Not Claim

- It does not derive the quantisation: the promotion is a postulate, imported and not re-derived here.
- It does not derive any particular theory: with the Standard Model's density the method is the Standard Model's perturbation theory and the corpus is transcribing.
- It does not claim exactness as a whole: stage $2$ and each order are exact; the sum is not.
- It does not claim diagrams answer every question: a lattice evaluates the same integral without expanding.
- It does not claim the three boundaries are the algebra's, nor that the label follows from a derivation.

## Five-Sentence Summary

1. One truncated density, split into a quadratic and a polynomial part, is turned into diagrams by the fixed order: define $Z[J]$, invert the quadratic part for the propagator, expand the polynomial part into vertices, contract into graphs.
2. The input is a family labelled by a cutoff, so what was cut carries a quotable error, and the split is by field degree while the expansion is by coupling.
3. The name for the input is the effective Lagrangian and the method is the effective field theory, with cutoff, Wilson coefficients, power counting and $Q/\Lambda$ renaming the pieces without changing any stage.
4. Three boundaries are located — the singular quadratic kernel repaired by gauge fixing and ghosts, the asymptotic series truncated at its optimal order, and the large coupling where diagrams say nothing — and each is the method's, not the algebra's.
5. The method computes each order exactly and never the sum exactly, and the algebra supplies the operator grading but not the label.

## One-Sentence Version

The Lagrangian method is one input and four ordered stages — truncate and split, define $Z[J]$, invert the quadratic part, expand the rest into vertices, contract into diagrams — whose input is a cutoff-labelled family with a quotable truncation error and whose three failures (singular kernel, asymptotic series, strong coupling) are located properties of the method rather than of the biquaternion algebra.

## What This Simplification Omits

- The introduction's arguments against the two objections, the position statement, the survey of names for the process, the discussion of why the split is the right organisation in its full form, the two traps, the detailed two route comparison, the summary and notation sections, and the further reading.

Kept: the two displayed stages and the object table; the declared-incompleteness requirement; the four-fact split table with the coupling-versus-degree point; the family definition with label and coefficients and the rename table in prose; the two distinct expansions; the effective-field-theory theorem and non-renormalisability remark; the agreement definition and its three consequences; the three regimes; the two-sided label choice; the top-down/bottom-up routes; what the method is not; the singular kernel with the exact spectrum $\{p^{2},p^{2},0\}$ and the $R_{\xi}$ family with its three parameters; the asymptotic series with $49.49$, $106.12$, $279.78$, $571.92$ and the $\lambda=0.1$ numbers; strong coupling with its four classes; and the three-in-one table.
