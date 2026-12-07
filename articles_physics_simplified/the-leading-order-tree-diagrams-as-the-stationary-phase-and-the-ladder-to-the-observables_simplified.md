# __The Leading Order: Tree Diagrams as the Stationary Phase, and the Ladder to the Observables (simplified)__

----> <a href="../articles_physics/the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The leading term of the diagram series is the field equation: evaluating the path integral by stationary phase gives $\delta S=0$ at order zero, the Gaussian about the saddle gives $\det S^{(2)}$ (the one-loop term), and the expansion about the saddle reproduces the tree diagrams order by order in the coupling — so the tree diagrams are the perturbative classical solution, and each closed loop is one power of the action quantum $\frac{1}{2\pi}$ — while the series is converted into an observable only by a four-rung ladder whose order is not negotiable.

## The Load-Bearing Ideas

### 1. Stationary phase, and the powers of the action quantum

$$
Z[J]=\int\mathcal{D}\Xi\exp\Bigl(\frac{2\pi i}{h}S[\Xi]+\frac{2\pi i}{h}\int J\Xi\Bigr)=\int\mathcal{D}\Xi\exp\Bigl(\frac{2\pi i}{h}\bigl(S[\Xi]+\int J\Xi\bigr)\Bigr).
$$

The stationary points solve $\frac{\delta S}{\delta\Xi}+J=0$ — the Euler–Lagrange equation with the source; at $J=0$ the condition is $\delta S=0$, the classical equation. Writing $\Xi=\Xi_{\mathrm{c}}+\eta$ and expanding,

$$
S[\Xi]=S[\Xi_{\mathrm{c}}]+\tfrac12\bigl\langle\eta,S^{(2)}[\Xi_{\mathrm{c}}]\eta\bigr\rangle+O(\eta^{3}),
$$

so the leading term is the classical action and the first correction is the determinant of the second variation $S^{(2)}$ — stage $2$'s leftover, the one-loop term. The expansion parameter is $\frac{1}{2\pi}$, and this is where a factor is easily lost: the corpus's exponent is $\frac{2\pi}{h}S$, so a term of order $(\frac{1}{2\pi})^{L}$ carries $L$ closed loops. Writing the parameter as $h$ alone is wrong by $2\pi$ in a comparison of numerical coefficients, so the article counts in $\frac{1}{2\pi}$ and calls it the action quantum. The loop count is the graph's cycle rank, $L=I-V+1$ ($I$ internal lines, $V$ vertices):

| order in $\frac{1}{2\pi}$ | the object | what it is |
|---|---|---|
| $0$ | the tree diagrams | the perturbative classical solution |
| $1$ | the determinant of $S^{(2)}$ | the one-loop effective action, $\tfrac12\mathrm{Tr}\log S^{(2)}$ |
| $L$ | the $L$-loop diagrams | the $L$-th semiclassical correction |

### 2. The tree series is the classical solution, order by order

With $S=S_{2}+gS_{\mathrm{int}}$ and $\Xi_{\mathrm{c}}=\Xi_{0}+g\Xi_{1}+g^{2}\Xi_{2}+\cdots$,

$$
S^{(2)}\Xi_{1}=-S_{\mathrm{int}}^{(1)}[\Xi_{0}],\qquad S^{(2)}\Xi_{2}=-S_{\mathrm{int}}^{(2)}[\Xi_{0},\Xi_{1}],\quad\dots
$$

Each equation has the free operator acting on the next term, with a source built from the previous terms — which is the whole correspondence: the free operator's inverse is the propagator, and the source built from earlier terms is a vertex with earlier fields on its legs. So $\Xi_{1}=\Delta*(\text{one vertex with }\Xi_{0}\text{'s})$, and the tree diagram at order $g$ is $\Xi_{1}$ amputated. For the quartic the first-order equation is $(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2})\Xi_{1}=\varpi_{\mathrm{cpl}}N_{0}\Xi_{0}$, so $\Xi_{1}$ is the propagator applied to that source, and amputating and putting on shell returns exactly the tree vertex.

The correspondence was checked where both sides are computable to machine precision. In the zero-dimensional truncation with $m^{2}x+\lambda x^{3}=J$ as the classical equation and $x=J/m^{2}-\lambda(J/m^{2})^{3}/m^{2}-\cdots$ as the tree series, take $m=1$, $\lambda=1$, $J=0.225$: the classical root is $x_{\mathrm{c}}=0.21505$, and iterating $x\mapsto(J-\lambda x^{3})/m^{2}$ gave errors $9.95\times10^{-3}$, $1.45\times10^{-3}$, $1.99\times10^{-4}$, $2.77\times10^{-5}$, $3.84\times10^{-6}$, $5.32\times10^{-7}$ at orders zero to five. The ratio of successive errors settled at $0.1387$, which is $\lambda\cdot3x_{\mathrm{c}}^{2}/m^{2}=0.1387$ to four figures: each iteration multiplies the error by the derivative of the classical map at its fixed point, and the tree series is the classical solution's Taylor series.

The two expansions are different groupings of one series, and the difference was checked numerically. In a zero-dimensional model with $S=\tfrac12m^{2}x^{2}+\lambda x^{4}-Jx$, $m=1$, $\lambda=0.5$, $J=0.05$, the expectation $\langle x\rangle$ computed by quadrature at four values of the action quantum deviated from the classical $x_{\mathrm{c}}=0.049754$ by $-4.56\times10^{-3}$, $-2.54\times10^{-3}$, $-1.35\times10^{-3}$, $-6.99\times10^{-4}$ at $\varepsilon_{\mathrm{cls}}=0.02,0.01,0.005,0.0025$. Successive deviations have ratios $0.557$, $0.532$, $0.517$ — the deviation halves when the parameter halves, so it is linear: one power, one loop. The ratio of deviation to parameter drifted from $-0.228$ to $-0.280$ over the four values, converging on the analytic first-order coefficient $-\tfrac12S'''/S''^{2}=-0.290$; that drift is the $O((\frac{1}{2\pi})^{2})$ contamination, and the reason four values are quoted rather than one.

The equivalence is precise and it is bounded. The two expansions are the same diagrams grouped by loop number instead of by coupling power. Truncating at fixed loop order is not truncating at fixed coupling order: a fixed-order truncation contains finitely many loops, a fixed-loop truncation infinitely many orders — and a reader who treats them as interchangeable compares two different approximations and calls the difference a discrepancy.

### 3. The two routes are one

| the equation route | the diagram route |
|---|---|
| $\delta S=0$ | the stationary point, order $(\frac{1}{2\pi})^{0}$ |
| $\Xi_{\mathrm{c}}=\Xi_{0}+g\Xi_{1}+\cdots$ | the tree diagrams at $O(g^{n})$ |
| $S^{(2)}$ inverted once | the propagator, one line |
| the source built from earlier terms | the vertex, one point |
| the determinant of $S^{(2)}$ | the one-loop diagrams |
| the second variation about the one-loop field | the two-loop diagrams |

The classical route is the tree projection of the quantum one, and the quantum route is the classical one with its own corrections: a reader computing a tree amplitude by solving the equation and one computing it by drawing one vertex are doing the same multiplication, so either checks the other. What the identification does not say: it does not say the classical solution equals the *sum* of the trees (that sum is a series in the coupling and need not converge; where it converges the two agree, and where it does not the classical solution exists and the series does not describe it); not that the loops are small (each is one power of $\frac{1}{2\pi}$ and the coefficient may be large); and not that the classical solution exists globally (a nonlinear equation can have solutions no perturbative series reaches — the non-perturbative objects). The claim is one-directional and order by order: every tree diagram is a term of the classical solution's expansion and every term of that expansion is a tree diagram.

### 4. The ladder: four rungs, one direction

| rung | the operation | what it removes | what it leaves |
|---|---|---|---|
| $1$ | differentiate $Z[J]$ $n$ times, then set $J=0$ | the source | the $n$-point correlator, off shell |
| $2$ | multiply by the inverse propagators of the external legs | the external propagators | the amputated correlator |
| $3$ | put the external momenta on the shell | the off-shell continuation | the on-shell amplitude |
| $4$ | multiply by the residues | the field normalisation | the $S$-matrix element |

Only the fourth rung is directly comparable with a cross-section; everything above it is a statement about a quantity that depends on how the field was normalised. The order is not negotiable: amputating before differentiating removes the wrong object; putting on the shell before amputating leaves the external propagators' poles uncancelled; reading the residue before the shell is reached multiplies by the residue of something not yet on its pole — each misordering gives a finite, plausible, wrong number.

What each rung discards: rung $1$ the source, legitimately, because the source was a device so that differentiation would be possible — the correlator is the first object that is a property of the theory alone, though still off shell. Rung $2$ the external propagators, which are not physical: an external line carries the propagator of a virtual particle, and an asymptotic state is not a virtual particle, so amputation removes the artefact and leaves the sum of everything that can happen between the external points. Rung $3$ the off-shell continuation, and this rung requires a physical assumption — the correlator is defined at arbitrary external momenta while an asymptotic state has a definite one, and putting it on the shell is legitimate when the asymptotic states are well separated, the assumption under which the $S$-matrix is defined; where that fails (a bound state, a confining regime) the ladder produces no $S$-matrix, a boundary of the method and not of the algebra. Rung $4$ the field normalisation, and the discard is the residue: the residue converts a correlator, which depends on how the field was defined, into an $S$-matrix element, which does not — this is where a change of representation stops mattering, since two representations differing by a field rescaling differ at rungs $1$ to $3$ and agree at rung $4$.

### 5. The dependence that does not cancel

| dependence | removed at | what to do with it |
|---|---|---|
| the source | rung $1$ | nothing: it was a device |
| the external propagators | rung $2$ | nothing: they are artefacts |
| the field normalisation | rung $4$ | nothing: the residue absorbs it |
| the truncation label | never | quote it with the number |
| the scheme | never | quote it, or convert |
| the ordering parameter | never | quote the order |

The lower three are why a number in the corpus is quoted with its order: a result without its truncation label, scheme and order is not a prediction but a number whose dependence has been hidden. The ladder removes exactly the dependences that are unphysical, and it is the recurring error to assume it removes more. The middle of the table is the subtle case — a quantity depending on the scheme but not the label, or the label but not the scheme, has partly physical dependence, and separating the two is a different article's business.

The ladder is algebraic up to rung $3$ and physical at rung $3$. Rungs $1$, $2$ and $4$ can be performed for any theory, at any coupling, at any order, with nothing of the regime entering. Rung $3$ assumes that the states in and out are free at early and late times, and a theory with no such states gives no $S$-matrix at all. The consequence is that a correlator is more general than an $S$-matrix element: a correlator exists whenever the generating functional does, an $S$-matrix element only where the asymptotic assumption holds — and identifying the two restricts the method without saying so, which is what makes confinement look like a failure of the diagrams rather than a failure of rung $3$.

### 6. What the algebra supplies here

It supplies the vertices and propagators the correlators are built from, and nothing about the ladder: the rungs are operations on the generating functional and are the same operations in every transcription. What the corpus's representation changes is the *form* of the correlator at rung $1$ — the biquaternion field's components and their pairings — and by rung $4$ that difference has been divided out by the residues. This is the sense in which the corpus's $S$-matrix elements are the standard ones and its intermediate quantities are not.

## What the Article Does Not Claim

- It does not claim the classical solution equals the sum of the tree diagrams: the identification is order by order, and the sum need not converge.
- It does not claim the loops are small: each is one power of $\frac{1}{2\pi}$ and its coefficient may be large.
- It does not claim the classical solution exists globally: non-perturbative solutions exist that no perturbative series reaches.
- It does not claim fixed loop order and fixed coupling order are interchangeable truncations.
- It does not claim the ladder removes the truncation label, the scheme or the order; nor that rung $3$ is algebraic.

## Five-Sentence Summary

1. Stationary phase gives $\delta S=0$ at leading order, the determinant of the second variation next, and the expansion about the saddle reproduces the tree diagrams order by order.
2. Each closed loop is one power of the action quantum $\frac{1}{2\pi}$, with $L=I-V+1$, so the tree series is the perturbative classical solution and the loop expansion is the semiclassical expansion of the same integral.
3. The identification was checked in two zero-dimensional models — errors falling by $0.1387$ per order, and deviations halving as the action quantum halved — and it holds order by order, not as a statement about sums.
4. The series becomes an observable through four rungs — differentiate, amputate, put on the shell, read the residue — and only the last is comparable with a cross-section.
5. The ladder removes the source, the external propagators and the field normalisation, and only those; the label, the scheme and the order survive and must be quoted, with rung $3$ carrying the asymptotic assumption.

## One-Sentence Version

In biquaternion form the leading order of the diagram series is the classical field equation read as the stationary phase of the integral, with one power of $\frac{1}{2\pi}$ per closed loop, and the series becomes a measurable number only through the four ordered rungs of the ladder, the third of which is a physical assumption rather than algebra.

## What This Simplification Omits

- The introduction's objections and their answers, the position statement, the discussion of why the two halves belong in one article, and the summary, notation and further reading.

Kept: the stationary-phase display and the saddle condition; the expansion with $S^{(2)}$; the action-quantum counting with the $2\pi$ warning and $L=I-V+1$; the order table; the recursive tree equations with the quartic instance; both numerical checks with all quoted values and the $0.1387$ and $-0.290$ coefficients; the equation/diagram table; the three non-claims; the four-rung ladder table with the misordering warnings and the four discard paragraphs; the dependence table with the three that never cancel; the algebraic-versus-physical asymmetry with the correlator/$S$-matrix comparison; and the algebra ledger.
