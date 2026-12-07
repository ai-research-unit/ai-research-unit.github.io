# __The Leading Order: Tree Diagrams as the Stationary Phase, and the Ladder to the Observables__

----> <a href="../articles_physics_simplified/the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The diagram series has a leading term, and the leading term is the field equation. Evaluating the path integral by stationary phase gives $\delta S=0$ at leading order; the Gaussian about the stationary point gives the determinant; and the expansion about that point reproduces the tree diagrams order by order in the coupling. The tree diagrams are the perturbative solution of the classical equation, and each loop is one power of the action quantum on top of it. The two routes — solve the equation, or draw the diagrams — are one computation organised two ways.

And the series is not yet an observable. The method produces one object, the generating functional, and every observable is obtained from it by a fixed sequence of reductions. The sequence is the *ladder*: differentiate to obtain a correlator, amputate the external lines, put the external momenta on the shell, and read the residue. Each rung is a definite algebraic operation, and each discards something. The article states the ladder once, because the commonest error in reading a perturbative result is a comparison made at the wrong rung.

Why the two halves belong in one article. They are the two ends of one chain and the chain is short: the tree series is what the stationary phase returns, and the ladder is what converts the series into a number. An article that stopped at the trees would stop at a formal series, and a formal series is not an observable; an article that began at the ladder would have nothing to reduce. The dependence that the ladder removes — the wave-function normalisation, the source, the off-shell continuation — is the dependence a reader must know is unphysical before he can interpret any number in the corpus, and the identification of trees with the classical solution is what tells him the series he is reducing came from a variation.

Why the identification is not decorative. It tells a reader where to put a computation that solves an equation and where a computation that draws a diagram. A tree amplitude can be checked against a solution of the field equation, which is a different calculation with different error modes. And it tells a reader what the loop expansion is: the semiclassical expansion of one integral, not a second perturbation theory.

The strongest objection, and the answer to each half. *Tree diagrams and the classical solution are different objects, because the classical solution is not a diagram.* The objection is right at finite coupling and wrong order by order. The classical solution is a series in the coupling; its $n$-th term is the sum of the tree diagrams with $n$ vertices; the two are equal term by term. What is not equal is the sum, because the sum need not converge. The article states the identification order by order and states the gap. And *the ladder is standard, and each of its rungs already has its own article*: it is standard, and the articles exist — [the functional integral](the-functional-integral-in-biquaternionic-form.html), [the generating functional](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), [the $S$-matrix](the-s-matrix-in-biquaternionic-form.html) and [the LSZ reduction](the-lsz-reduction-formula-in-biquaternionic-form.html). What none of them states is the *order* — which subtraction happens at which rung, and which of the discarded quantities is unphysical and which is physical but unmeasured. This article states the order and adds no derivation to the four.

**Position.** After [stage $4$](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html) in the section [The Diagram and the Cross Section](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html), and the section's last constructive article before [the limits](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html). It ties the section back to the variation that produces the field equation, consumes the diagrams of stage $4$, and produces the quantities that the limits apply to.

## The Stationary Phase

The path integral is an oscillating integral with a large parameter, so its leading behaviour is its saddle. With the corpus's weight,

$$
Z[J]=\int\mathcal D\Xi\;\exp\Bigl(\frac{2\pi i}{h}S[\Xi]+\frac{2\pi i}{h}\int J\Xi\Bigr)
=\int\mathcal D\Xi\;\exp\Bigl(\frac{2\pi i}{h}\bigl(S[\Xi]+\!\int J\Xi\bigr)\Bigr),
$$

the stationary points solve

$$
\frac{\delta S}{\delta\Xi}+J=0 ,
$$

which is the Euler–Lagrange equation with the source. At $J=0$ the condition is $\delta S=0$, the classical equation of the corpus's [Klein–Gordon derivation](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-lagrangian-and-the-klein-gordon-equation.html).

The next order is the Gaussian about the saddle, and the next is the determinant of its second variation. Writing $\Xi=\Xi_{\mathrm{c}}+\eta$ and expanding,

$$
S[\Xi]=S[\Xi_{\mathrm{c}}]+\tfrac12\bigl\langle\eta,\,S^{(2)}[\Xi_{\mathrm{c}}]\,\eta\bigr\rangle+O(\eta^{3}),
$$

so the leading term is the classical action and the first correction is the determinant of $S^{(2)}$. That determinant is [stage $2$'s leftover](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html), and it is the one-loop term.

The expansion parameter is $\frac{1}{2\pi}$, and this is where a factor is easily lost. The corpus's exponent is $\frac{2\pi}{h}S$, so a term of order $\bigl(\frac{1}{2\pi}\bigr)^{L}$ carries $L$ closed loops. Writing the parameter as $h$ alone is right up to the $2\pi$ and wrong by it in a comparison of numerical coefficients; the article therefore counts in $\frac{1}{2\pi}$ and calls it the action quantum.

## The Tree Series and the Classical Solution

Expand the classical field in the coupling and the equation solves itself order by order. With $S=S_{2}+gS_{\mathrm{int}}$ and $\Xi_{\mathrm{c}}=\Xi_{0}+g\Xi_{1}+g^{2}\Xi_{2}+\cdots$,

$$
S^{(2)}\Xi_{1}=-S_{\mathrm{int}}^{(1)}[\Xi_{0}],\qquad
S^{(2)}\Xi_{2}=-S_{\mathrm{int}}^{(2)}[\Xi_{0},\Xi_{1}],\qquad\dots
$$

Each equation is the free operator acting on the next term, with a source built from the previous terms. That sentence is the whole correspondence: the free operator's inverse is the propagator, and the source built from previous terms is a vertex with earlier fields on its legs. So $\Xi_{1}=\Delta\ast(\text{one vertex with }\Xi_{0}\text{'s})$, and the tree diagram at order $g$ is $\Xi_{1}$ amputated.

The running example makes the correspondence one line. For the quartic, the first-order equation is

$$
\bigl(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}\bigr)\Xi_{1}=\varpi_{\mathrm{cpl}}\,N_{0}\,\Xi_{0},
$$

so $\Xi_{1}$ is the propagator applied to the source $\varpi_{\mathrm{cpl}}N_{0}\Xi_{0}$. Amputating the external leg and putting it on the shell returns the tree vertex of [stage $3$](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html), and nothing else. The equation's solution *is* the tree diagram, written in position space.

The correspondence was checked on a model where both sides are computable to machine precision. In the zero-dimensional truncation of the same structure, with $m^{2}x+\lambda x^{3}=J$ as the classical equation and $x=J/m^{2}-\lambda(J/m^{2})^{3}/m^{2}-\cdots$ as the tree series, take $m=1$, $\lambda=1$, $J=0.225$. The classical root is $x_{\mathrm c}=0.21505$, and iterating $x\mapsto\bigl(J-\lambda x^{3}\bigr)/m^{2}$ gave errors $9.95\times10^{-3}$, $1.45\times10^{-3}$, $1.99\times10^{-4}$, $2.77\times10^{-5}$, $3.84\times10^{-6}$, $5.32\times10^{-7}$ at orders zero to five. The ratio of successive errors settled at $0.1387$, which is $\lambda\cdot3x_{\mathrm c}^{2}/m^{2}=0.1387$ to four figures: each iteration multiplies the error by the derivative of the classical map at its fixed point, and the tree series is the classical solution's Taylor series.

## The Loops Are the Powers of the Action Quantum

One closed loop is one order in $\frac{1}{2\pi}$, and the determinant is the first such term. The loop count is the graph's cycle rank,

$$
L=I-V+1 ,
$$

and the semiclassical expansion's $L$-th term is the $L$-th power of the action quantum. The tree diagrams are order zero; the determinant is order one; each additional closed line is one more.

| order in $\frac{1}{2\pi}$ | the object | what it is |
|---|---|---|
| $0$ | the tree diagrams | the perturbative classical solution |
| $1$ | the determinant of $S^{(2)}$ | the one-loop effective action, $\frac12\mathrm{Tr}\log S^{(2)}$ |
| $L$ | the $L$-loop diagrams | the $L$-th semiclassical correction |

The two expansions are different groupings of one series, and the difference was checked numerically. In a zero-dimensional model with $S=\tfrac12m^{2}x^{2}+\lambda x^{4}-Jx$ and $m=1$, $\lambda=0.5$, $J=0.05$, the expectation $\langle x\rangle$ was computed by quadrature at four values of the action quantum, and the deviation from the classical value $x_{\mathrm c}=0.049754$ was $-4.56\times10^{-3}$, $-2.54\times10^{-3}$, $-1.35\times10^{-3}$, $-6.99\times10^{-4}$ at $\varepsilon_{\mathrm{cls}}=0.02,0.01,0.005,0.0025$. Successive deviations have ratio $0.557$, $0.532$, $0.517$: the deviation halves when the parameter halves, so it is linear in the parameter — one power, one loop. The ratio of the deviation to the parameter drifted from $-0.228$ to $-0.280$ over the four values, converging on the analytic first-order coefficient $-\tfrac12 S'''/S''^{2}=-0.290$; that drift is the $O\bigl((\frac{1}{2\pi})^{2}\bigr)$ contamination and the reason four values are quoted rather than one.

The equivalence is precise and it is bounded. The two expansions are the same diagrams, grouped by loop number instead of by coupling power. Truncating at fixed loop order is not the same as truncating at fixed coupling order: a fixed-order truncation contains finitely many loops, and a fixed-loop truncation contains infinitely many orders. A reader who treats the two truncations as interchangeable will compare two different approximations and call the difference a discrepancy.

## The Two Routes Are One

Stated as a table, the identification is exact line by line.

| the equation route | the diagram route |
|---|---|
| $\delta S=0$ | the stationary point, order $\bigl(\frac{1}{2\pi}\bigr)^{0}$ |
| $\Xi_{\mathrm{c}}=\Xi_{0}+g\Xi_{1}+\cdots$ | the tree diagrams at $O(g^{n})$ |
| $S^{(2)}$ inverted once | the propagator, one line |
| the source built from earlier terms | the vertex, one point |
| the determinant of $S^{(2)}$ | the one-loop diagrams |
| the second variation about the one-loop field | the two-loop diagrams |

The classical route is the tree projection of the quantum one, and the quantum route is the classical one with its own corrections. A reader who computes a tree amplitude by solving the equation and a reader who computes it by drawing one vertex are doing the same multiplication, and the corpus states both so that either can check the other.

What the identification does not say. It does not say that the classical solution equals the sum of the trees. The sum of the trees is a series in the coupling and the series need not converge; where it converges the two agree, and where it does not the classical solution exists and the series does not describe it. It does not say that the loops are small: each loop is one power of $\frac{1}{2\pi}$ and the coefficient may be large. And it does not say that the classical solution exists globally: a nonlinear equation can have solutions that no perturbative series reaches, and those are the non-perturbative objects [the last article](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html) lists.

The claim is therefore one-directional and order by order. Every tree diagram is a term in the classical solution's expansion, and every term of that expansion is a tree diagram. That is enough to identify the two computations, and it is all that is claimed.

## The Ladder

The four stages produce diagrams, and a diagram is not yet a number an experiment can compare with. The ladder is the conversion, and it has four rungs, one direction, each a stated operation.

| rung | the operation | what it removes | what it leaves |
|---|---|---|---|
| $1$ | differentiate $Z[J]$ $n$ times, then set $J=0$ | the source | the $n$-point correlator, off shell |
| $2$ | multiply by the inverse propagators of the external legs | the external propagators | the amputated correlator |
| $3$ | put the external momenta on the shell | the off-shell continuation | the on-shell amplitude |
| $4$ | multiply by the residues | the field normalisation | the $S$-matrix element |

Only the fourth rung is directly comparable with a cross-section. Everything above it is a statement about a quantity that depends on how the field was normalised. This is the fact the ladder exists to make explicit, and it is why a reader comparing two loop amplitudes should first check that both were taken to the same rung.

The order is not negotiable. Amputating before differentiating removes the wrong object. Putting on the shell before amputating leaves the external propagators' poles uncancelled. Reading the residue before the shell is reached multiplies by the residue of something that is not yet on its pole. Each misordering produces a finite, plausible, wrong number.

## What Each Rung Discards

Rung $1$ discards the source, and the discard is legitimate because the source was a device. The generating functional is defined with a source so that differentiation is possible; no observable contains it. The correlator is therefore the first object in the ladder that is a property of the theory alone, and it is still not an observable, because it is off shell.

Rung $2$ discards the external propagators, and they are not physical. An external line of a diagram carries the propagator of a virtual particle, and an asymptotic state is not a virtual particle. Amputation removes the artefact. What remains is the sum of everything that can happen between the external points, and that is the object a vertex is a term of.

Rung $3$ discards the off-shell continuation, and this is the rung that requires a physical assumption. The correlator is defined at arbitrary external momenta; an asymptotic state has a definite one. Putting the momenta on the shell is legitimate when the asymptotic states are well separated, which is the assumption the $S$-matrix is defined under. Where the assumption fails — in a bound state, in a confining regime — the ladder does not produce an $S$-matrix, and that is a boundary of the method and not of the algebra. It is the fourth class of [the limits](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html).

Rung $4$ discards the field normalisation, and the discard is the residue. The residue at the pole is what converts a correlator, which depends on how the field was defined, into an $S$-matrix element, which does not. This is the rung at which a change of representation in [the dictionary](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html) stops mattering: two representations that differ by a field rescaling differ at rungs $1$ to $3$ and agree at rung $4$.

## The Dependence That Does Not Cancel

Three dependences are removed by the ladder, and three are not.

| dependence | removed at | what to do with it |
|---|---|---|
| the source | rung $1$ | nothing: it was a device |
| the external propagators | rung $2$ | nothing: they are artefacts |
| the field normalisation | rung $4$ | nothing: the residue absorbs it |
| the truncation label | never | quote it with the number |
| the scheme | never | quote it, or convert |
| the ordering parameter | never | quote the order |

The lower three are the reason a number in the corpus is quoted with its order. A result quoted without its truncation label, its scheme and its order is not a prediction; it is a number whose dependence has been hidden. The ladder removes exactly the dependences that are unphysical, and it is the community's recurring error to assume it removes more.

The middle of the table is the subtle one. A quantity that depends on the scheme but not on the label, or on the label but not on the scheme, is a quantity whose dependence is partly physical. [Renormalisation as an Operation](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html) is the article that separates the two dependencies, and this one only records that the ladder does not.

## The Reduction and the Physical Assumption

The ladder is algebraic up to rung $3$ and physical at rung $3$. This asymmetry is worth stating plainly, because it is where the method's scope is decided.

- Rungs $1$, $2$ and $4$ are algebraic. They can be performed for any theory, at any coupling, at any order. Nothing about the regime enters.
- Rung $3$ requires asymptotic separation. It is where the method assumes that the states in and out are free at early and late times, and where a theory with no such states gives no $S$-matrix at all.

The consequence is that a correlator is more general than an $S$-matrix element. A correlator exists whenever the generating functional does; an $S$-matrix element exists only where the asymptotic assumption holds. A reader who identifies the two has restricted the method without saying so, and it is the identification that makes confinement look like a failure of the diagrams rather than a failure of rung $3$.

The corpus's reduction articles state the assumption where they use it. [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html) states the asymptotic condition as a hypothesis, and [The $S$-Matrix](the-s-matrix-in-biquaternionic-form.html) states what follows from it. This article only places them on the ladder.

## What the Algebra Supplies Here

The algebra supplies the vertices and the propagators that the correlators are built from, and it supplies nothing about the ladder. The rungs are operations on the generating functional, and they are the same operations in every transcription. What the corpus's representation changes is the *form* of the correlator at rung $1$ — the biquaternion field's components and their pairings — and by rung $4$ that difference has been divided out by the residues. This is the sense in which the corpus's $S$-matrix elements are the standard ones, and the sense in which its intermediate quantities are not.

## Summary

The leading term of the diagram series is the stationary phase of the path integral. $\delta S=0$ gives the Euler–Lagrange equation; the Gaussian about the saddle gives the determinant; and the expansion about the saddle reproduces the tree diagrams order by order in the coupling. The tree diagrams are the perturbative classical solution, and each closed loop is one power of $\frac{1}{2\pi}$.

The identification was checked on a model where both sides are exact. The tree series matched the Newton solution with errors falling by $0.1387$ per order, and the deviation of the expectation from the classical value halved when the action quantum halved, as one power of it does.

The equivalence of the coupling and loop expansions is a regrouping of the same diagrams and nothing more. Truncating at fixed loop order is not truncating at fixed coupling order, and the identification of trees with the classical solution holds order by order and not as a statement about sums or convergence.

And the series is reduced to observables by a ladder of four rungs: differentiate, amputate, put on the shell, read the residue. Each rung is a stated operation; each discards something; and the order is not negotiable.

The ladder removes the source, the external propagators and the field normalisation — and only those. The truncation label, the scheme and the order survive to the end and must be quoted with any number.

Rung $3$ is where the ladder stops being algebraic. It assumes asymptotic separation, and where that assumption fails the method produces correlators and no $S$-matrix. That is a boundary of rung $3$ and not of the diagrams.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Xi_{\mathrm{c}}$, $\Xi_{n}$ | the classical field and its $n$-th term in the coupling |
| $S^{(2)}$ | the second variation, the quadratic operator of the fluctuation |
| $L=I-V+1$ | the loop number of a connected graph |
| $\frac{1}{2\pi}$ | the expansion parameter of the stationary-phase expansion |
| $\eta$ | the fluctuation about the stationary point |
| $Z[J]$ | the generating functional with source $J$ |
| $G^{(n)}$ | the $n$-point correlator, $Z$ differentiated $n$ times |
| $\Gamma^{(n)}$ | the amputated correlator, the one-particle-irreducible functional |
| $\mathcal M$ | the on-shell amplitude |
| $\mathcal S$ | the $S$-matrix element, the amplitude times the residues |

## Further Reading

- [The Lagrangian and the Klein–Gordon Equation](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-lagrangian-and-the-klein-gordon-equation.html), the variation that stationary phase returns, worked on the scalar.
- [The Feynman Rules and the Diagram Expansion: Propagators, Vertices, Loops and Symmetry Factors](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html), the diagrams whose trees this article identifies with the solution, and that the ladder reduces.
- [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), the one-loop term as a determinant.
- [The Limits of the Expansion: Gauge Fixing, Asymptotic Series and Strong Coupling](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html), the objects no finite order reaches, and the boundaries that apply to the numbers the ladder produces.
- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html), the classical route in the corpus's own fluid form.
- [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), the object the ladder starts from.
- [The Effective Action: The Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), rung $1$ and the Legendre transform to $\Gamma$.
- [The $S$-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), rung $4$ and what follows from it.
- [The LSZ Reduction Formula in Biquaternionic Form](the-lsz-reduction-formula-in-biquaternionic-form.html), rung $3$ and the asymptotic hypothesis it assumes.
