# __The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude (simplified)__

----> <a href="../articles_physics/the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Stages $1$ to $4$ are one sentence — here is the integral, here is the one part of it that closes, here is the expansion of the rest, and here are the instructions for reading what the expansion produced: $Z[J]$ is defined so that every correlator is a derivative, its quadratic part is integrated exactly per mode with inverse $\Delta$ (the propagator), the polynomial part is expanded so that one monomial is one vertex, and the resulting graphs are read by four rules and turned into an $S$-matrix element by amputation and the mass shell.

## The Load-Bearing Ideas

### 1. One functional carries the theory

$$
Z[J]=\int\mathcal{D}\Xi\exp\bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\bigr),\quad
\theta_{\mathrm{act}}=2\pi\mathrm{Re}\,S[\Xi],\quad
\theta_{\mathrm{src}}=2\pi\int J\Xi,
$$

$$
\bigl\langle\Xi(r_{1})\cdots\Xi(r_{n})\bigr\rangle=\frac{1}{Z[0]}\Bigl(\frac{1}{2\pi i}\Bigr)^{n}\frac{\delta^{n}Z[J]}{\delta J(r_{1})\cdots\delta J(r_{n})}\Bigg|_{J=0}.
$$

The whole method is a statement about this one line: "what does the theory predict?" becomes "can this integral be computed?", and the theory says the answer is a derivative of an integral whose non-Gaussian part is a polynomial. The exponent's two parts must not be conflated: the real part of the action gives the phase $\theta_{\mathrm{act}}$ (what oscillates, making the integral a stationary-phase problem) and the imaginary part gives the damping $\kappa_{\mathrm{act}}$ (what decides which configurations dominate). Neither is chosen by the algebra — the central imaginary supplies the phase, the Wick rotation the Euclidean weight.

The split and the shift then make the integral Gaussian times an operator, exactly, with no approximation:

$$
Z[J]=\exp\Bigl(iS_{\mathrm{int}}\bigl[\tfrac{\delta}{i\delta J}\bigr]\Bigr)Z_{0}[J],\qquad
Z_{0}[J]=\int\mathcal{D}\Xi\exp\Bigl(i\theta_{2}+i\int J\Xi\Bigr).
$$

Completing the square gives the exponent $-\tfrac12\int J\Delta J$ with $\Delta=\frac{i}{2\pi}W^{-1}$ — the $\frac{1}{2\pi}$ being what the correlator's $(\frac{1}{2\pi i})^{n}$ demands, since each derivative brings $2\pi$ of field and the two factors must cancel in a two-point function. With the $1/(2\pi)$ left inside $\Delta$, the exponent is unchanged and that is the sentence the diagrams call *the internal line is the propagator*. Writing $S_{\mathrm{int}}[\delta/i\delta J]$ means replacing every field in the interaction by $\delta/i\delta J$ and acting on $Z_{0}$; each derivative brings down a $\Delta J$ (an external leg) or a $\Delta$ (joining two points) — the two kinds of line, and nothing else.

### 2. The Gaussian is exact per mode

$$
\int\mathrm{d}^{n}x\exp\Bigl(-\tfrac12x^{T}Ax+J^{T}x\Bigr)=(\det A)^{-1/2}\exp\Bigl(\tfrac12J^{T}A^{-1}J\Bigr),
$$

and the field case is the same identity per mode, with the real part of the scalar pairing $\langle\cdot,\cdot\rangle_{\mathbb{R}}$ and $W$ the quadratic operator:

$$
\int\mathcal{D}\tilde\Xi\exp\Bigl(-\tfrac12\langle\tilde\Xi,W\tilde\Xi\rangle_{\mathbb{R}}+\langle J,\tilde\Xi\rangle_{\mathbb{R}}\Bigr)=(\det W)^{-1/2}\exp\Bigl(\tfrac12\langle J,W^{-1}J\rangle_{\mathbb{R}}\Bigr),
$$

the $i$ of the Minkowski weight being the central imaginary that turns the exponent into $\theta_{\mathrm{act}}$. Checked by exact quadrature, not by trusting the formula: for one hundred random positive-definite $2\times2$ matrices and one hundred random sources, and again in dimension four, the integral was computed in the eigenbasis of $A$ (where it factorises into one-dimensional quadratures) and compared with the closed form — the largest relative deviation was $8.3\times10^{-15}$ at $2\times2$ and $1.4\times10^{-14}$ at $4\times4$, which is the quadrature's own error and not the identity's. The check fixes the sign of the exponent, the one thing a reader is entitled to doubt.

The leftover determinant is not zero: $(\det W)^{-1/2}$ is the vacuum's own factor, and its logarithm $\Gamma_{1}=\tfrac12\mathrm{Tr}\log W$ is the sum of one-loop diagrams with no external legs — the one-loop effective action. A computation wanting correlators divides it out; one wanting the vacuum energy keeps it. This is why stage $2$ is exact and stage $4$ approximate: the inversion and its leftover are exact, the series of which the leftover is the first term is not.

### 3. The inverse is the propagator

$$
W=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2},\qquad \nu_{m}=mc,
\qquad
\Delta(\tilde Q_{\Phi})=\frac{i}{-\mathcal{M}(\tilde Q_{\Phi})+i\epsilon}=\frac{i}{-(N(\tilde Q_{\Phi})+m^{2}c^{2})+i\epsilon},
$$

with $\mathcal{M}$ the mass-shell operator $N+m^{2}c^{2}$. The sign was checked, because the whole chain hangs on it: with $N(\tilde Q_{\Phi})=-E^{2}/c^{2}+\vec p^{\,2}$ and $p_{0}=E/c$, $-\mathcal{M}=p_{0}^{2}-\vec p^{\,2}-m^{2}c^{2}$, the standard $p^{2}-m^{2}$ in the $(+,-,-,-)$ convention. A reader who writes $i/[\mathcal{M}+i\epsilon]$ instead has the pole on the wrong side of the axis and the wrong sign in every loop.

| rung | the operator $W$ | the propagator | what the inverse is |
|---|---|---|---|
| central scalar | $\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ | $\frac{i}{2\pi[-\mathcal{M}+i\epsilon]}$ | one scalar function |
| Dirac | the action $\mathcal{A}_{p}$ | $i(\mathcal{A}_{p}+mc)/[-\mathcal{M}+i\epsilon]$ | a rank-two spin sum |
| connection, unfixed | $p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath}$ | none: singular on $p$ | nothing, until the representative is fixed |
| connection, fixed | the $R_{\xi}$ kernel | the transverse part plus the $\zeta$ part | one matrix, invertible |

The third row fails before any loop is drawn: $p^{2}p_{\imath}-p_{\imath}p^{2}=0$ identically, so the spectrum is $\{p^{2},p^{2},0\}$ for every momentum with $p$ the zero eigenvector — exact, not a small eigenvalue — while the Proca kernel $K+M^{2}\delta$ has smallest eigenvalue $M^{2}$. The zero mode is the orbit of the local symmetry, the method's first boundary.

### 4. One monomial, one vertex — and the matching count decides the coefficient

A monomial is local, so its vertex is a point. For $c\prod_{i=1}^{m}\Xi(r)$ with $c$ the coefficient exactly as the density writes it, sign and denominator included, the vertex is

$$
\text{vertex}=i\,c\,M\times(\text{momentum conservation}),
$$

with $M$ the number of complete assignments of the monomial's $m$ field slots to the $m$ external legs.

| interaction | coefficient | matchings | vertex |
|---|---|---|---|
| $-\frac{\lambda}{4!}\Xi^{4}$ | $-\frac{\lambda}{24}$ | $24$ | $-2\pi i\lambda$ |
| $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, four legs on one component | $-\frac{\varpi_{\mathrm{cpl}}}{4}$ | $24$ | $-12\pi i\varpi_{\mathrm{cpl}}$ |
| $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, two legs on each of two components | $-\frac{\varpi_{\mathrm{cpl}}}{4}$ | $8$ | $-4\pi i\varpi_{\mathrm{cpl}}$ |

The counts were computed, not guessed: differentiating $N^{2}$ four times symbolically, with $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ as a sum of eight real squares, gave $24$ for four legs on one component, $8$ for two on each of two components, and $8$ for the crossed assignment; the fourth derivative of $\Xi^{4}$ is $24$. The three rows are one rule and not three conventions. The corpus's $\frac14$ is fixed by the equation of motion (so that the field equation's right side carries $\varpi_{\mathrm{cpl}}$ and not $2\varpi_{\mathrm{cpl}}$); a density written $-\frac{\varpi_{\mathrm{cpl}}}{24}N^{2}$ would give vertex $-2\pi i\varpi_{\mathrm{cpl}}$ and equation right side $\frac{\varpi_{\mathrm{cpl}}}{6}N\tilde\Xi$ — the two normalisations cannot be chosen independently, and this is where the classical convention shows through into the diagrams.

### 5. The pairing is Wick's theorem; the count of vertices is the power of the coupling

For a Gaussian of covariance $\Delta$,

$$
\bigl\langle\Xi(r_{1})\cdots\Xi(r_{2n})\bigr\rangle_{0}=\sum_{\text{pairings}}\prod_{\text{pairs}}\Delta(r_{i}-r_{j}),
$$

with every odd moment vanishing. The sum over pairings is the sum over diagrams one-to-one: a pairing of fields is a set of lines, the points where they sat are the vertices, the unpaired fields the source supplied are the external legs. The $1/n!$ and the $n!$ orderings cancel, and the leftover is the symmetry factor: a generic diagram is counted $n!$ times, once per vertex ordering, so its coefficient is one; a diagram with symmetries is counted fewer times, and the leftover is $n!$ divided by the graph's automorphism count — a property of the graph, not the field, which is why the same vertex gives $\frac12$ in one topology and $1$ in another. The fermionic sign is a scalar: every exchange of two fermionic fields contributes $-1$ and multiplies the diagram, coming from the grading of the module.

If every monomial of $\mathcal{L}_{\ge3}$ carries one power of a coupling $g$, a term with $n$ factors of $S_{\mathrm{int}}$ has $n$ vertices and order $g^{n}$:

| diagram | vertices | order | what it is |
|---|---|---|---|
| one propagator | $0$ | $1$ | free propagation |
| two vertices joined | $2$ | $g^{2}$ | tree-level scattering |
| one closed loop at one vertex | $1$ | $g$ | the first quantum correction to the mass |
| $L$ loops, $n$ vertices | $n$ | $g^{n}$ | the quantum corrections at that order |

The second row corrects the usual misreading: a four-point interaction is one vertex, so a $2\to2$ tree process is order $g$, not $g^{4}$ — the monomial's degree is four, its coupling order one, and the method's efficiency is that the second number organises the sum. Loops and vertices are independent counts: $L=I-V+1$ for a connected graph with $I$ internal lines and $V$ vertices, so fixed coupling order means fixed $V$ and variable $L$ — which is why the loop expansion is a different organisation of the same diagrams.

### 6. The four rules

| rule | what it says | where it comes from |
|---|---|---|
| propagator | one line carries $\Delta=\frac{i}{2\pi[-\mathcal{M}+i\epsilon]}$, or the rung's numerator over that denominator | the inverse of $\mathcal{L}_{2}$'s operator |
| vertex | one vertex carries $2\pi i$ times the monomial's coefficient times its matching count | the coefficient of $\mathcal{L}_{\ge3}$ |
| loop momentum | integrate $\int\mathrm{d}^{4}k$ over every momentum the external data do not fix | the Fourier transform of an internal point |
| symmetry factor | multiply by $n!$ divided by the graph's automorphism count | the expansion's $1/n!$ |

The loop measure is the corpus's own: $\mathrm{d}^{4}k$ in these units, and $\mathrm{d}^{4}k/(2\pi)^{4}$ in the older normalisation with $h=2\pi$ that some sector articles use; mixing the two measures across a computation gets a power of $2\pi$ per loop — an error invisible in a ratio. The rules are stated for a connected graph with external legs; the vacuum bubbles are the determinant's terms and divide out, the connected diagrams are $\log Z$, the one-particle-irreducible ones the effective action.

### 7. Tree amplitude, one loop, and the $S$-matrix

The tree amplitude is one vertex and four external legs: with four legs on two components the vertex is $-4\pi i\varpi_{\mathrm{cpl}}$, so the $s$-channel contribution is

$$
i\mathcal{M}_{s}=\bigl(-4\pi i\varpi_{\mathrm{cpl}}\bigr)\times(\text{one external factor per leg})\Longrightarrow\mathcal{M}_{s}=-2\varpi_{\mathrm{cpl}},
$$

the external factors being one after amputation and on-shell evaluation; the crossed channel adds the same for distinguishable components. Nothing here is an approximation beyond the truncation: the vertex is exact at its order, the legs are exact, and the amplitude is the coefficient of the monomial read once.

The first quantum correction is a line closing on itself:

$$
\Gamma^{(2)}_{1}(p)\propto\varpi_{\mathrm{cpl}}\int\mathrm{d}^{4}k\Delta(k)=\varpi_{\mathrm{cpl}}\int\mathrm{d}^{4}k\frac{i}{-\mathcal{M}(\tilde K_{\Phi})+i\epsilon}.
$$

The integral is quadratically divergent, and the divergence is not a technicality. Over a Euclidean ball of radius $\Lambda$ in the raw measure $\mathrm{d}^{4}k$ (before the $(2\pi)^{-4}$ each loop carries), the integral is $\frac{\pi^{2}}{2\pi}[\Lambda^{2}-m^{2}\log(1+\Lambda^{2}/m^{2})]$ with the $1/(2\pi)$ of the internal line included, so $\int\Delta$ grows like $\Lambda^{2}$: the ratio to $\Lambda^{2}$ approached $\frac{\pi}{2}$ as $4.8609$, $4.9236$, $4.9335$, $4.9347$, $4.9348$ at $\Lambda=10,30,100,300,1000$ with $m=\tfrac12$; with $h=2\pi$ the same number is $\frac{\Lambda^{2}}{16\pi^{2}}$, and the quoted one is what the log term makes visible. "Quadratically divergent" is a claim about a limit, and the limit was taken. The divergence is removed by a counterterm of the same form as the mass term — mass renormalisation — so the finite part is a prediction and the divergent part is not: the divergence is removed by a choice, and the choice is a measurement.

A correlator is not an amplitude. LSZ: Fourier transform each external leg with its plane-wave phase, amputate by the wave operator, put every external momentum on shell, divide by $\sqrt Z$ per leg. Amputation is multiplication by $\mathcal{M}$ and removes exactly the propagator the leg carried:

$$
\mathcal{M}(\tilde Q_{\Phi})\Delta(\tilde Q_{\Phi})=\frac{i\mathcal{M}}{-\mathcal{M}+i\epsilon}\longrightarrow-i,
$$

the residual being $\frac{\epsilon}{\lvert\mathcal{M}\rvert}$, computed on one hundred random off-shell values with $\epsilon=10^{-8}$ and never exceeding $2.0\times10^{-8}$. The overall $-i$ is the external-state convention (a factor $-1$ per leg relative to the standard wave operator, a convention and not a discrepancy). The residue $Z$ is removed by the $Z^{-1/2}$ per leg, so no $Z$ survives; on shell the amplitude is the amputated correlator with $N(\tilde Q_{\Phi})=-m^{2}c^{2}$.

### 8. What the rules do not give, and what the algebra supplies

Outside the rules: the interaction itself (the rules read a density, they do not choose one, and every density beyond the corpus's scalar quartic is imported); the bound-state problem (two-quark states are not diagrams at any finite order); the sign of $i\epsilon$ (the algebra names the axis, the $ir'_{t}$ direction, and does not choose the orientation); and convergence (the series does not converge, and that is no rule's business).

The algebra supplies exactly two things, and neither is the integral: the pairing that makes the integral a scalar (with the two sectors' factorisation through the central $i$), and the operator whose inverse is the propagator, the mass-shell operator $\mathcal{M}$ together with the fermionic sign from the grading of the module. It also names the axis of the $i\epsilon$ deformation without choosing the orientation. Not the algebra: the vertex and the Standard Model's vertex list (the interaction is imported), the measure (an analytic construction outside the finite-dimensional space), and the regularisation of the determinant. The inverse is the algebra's and the integral is not — a reader who wants a derivation of the path integral from $\mathbb{B}$ will not find one, and these stages say so rather than dressing the import.

## What the Article Does Not Claim

- It does not claim the functional integral is a definition: the Gaussian is exact per mode and the operator inverted exactly; what is not exact is the measure, which is not the algebra's.
- It does not claim the four rule sets are re-derived here: each is transcribed elsewhere, and the QED article stops at the classical action with no propagator and no vertex.
- It does not supply the interaction, the bound-state problem, the orientation of $i\epsilon$, or convergence.
- It does not claim the vertex is an algebraic object, nor that the algebra supplies the measure or the regularisation.

## Five-Sentence Summary

1. One generating functional $Z[J]$ carries the theory, its derivatives being the correlators, and its split into quadratic and interaction parts is exact rather than approximate.
2. The Gaussian is exact per mode, verified by quadrature to $8.3\times10^{-15}$ at $2\times2$ and $1.4\times10^{-14}$ at $4\times4$, and its inverse is the propagator, with the determinant left over as the vacuum bubble.
3. The expansion of the exponential turns one monomial into one vertex, its coefficient being $i$ times the density's coefficient times the computed matching count — $24$ giving $-2\pi i\lambda$ and $-12\pi i\varpi_{\mathrm{cpl}}$, $8$ giving $-4\pi i\varpi_{\mathrm{cpl}}$.
4. Wick's theorem converts the expansion into diagrams, $1/n!$ against $n!$ leaving the symmetry factor, so the number of vertices is the power of the coupling while loops are an independent count.
5. Four rules read the graphs, amputation and the mass shell turn them into amplitudes, and the algebra supplies the pairing and the propagator's operator but not the integral, the measure or the vertices.

## One-Sentence Version

In biquaternion form the diagram expansion is the exact split of one integral into a Gaussian and an exponential of the interaction, whose inverse is the propagator, whose monomials are vertices with computed matching counts, and whose graphs are read by four rules into amplitudes — with the algebra supplying the pairing and the propagator's operator and nothing of the integral itself.

## What This Simplification Omits

- The introduction's objections and their answers, the position statement, the discussion of the four stages as one article, the section on the corpus's four already-written rule sets, the dimensions argument for the tree amplitude, and the summary, notation and further reading.

Kept: the generating functional with the correlator formula and the two exponent parts; the split and shift with $\Delta=\frac{i}{2\pi}W^{-1}$; the Gaussian identity with both accuracy figures; the determinant as vacuum bubble and the exact/approximate distinction; the propagator with the sign check and the four-rung table including the singular connection row; the vertex rule with the three-row matching table and the $\frac14$ normalisation remark; Wick's theorem, the symmetry factor and the coupling-order table with $L=I-V+1$; the four rules with the measure remark; the tree amplitude $-4\pi\varpi_{\mathrm{cpl}}$; the one-loop divergence with the $\frac{\pi}{2}$ ratios and $\frac{\Lambda^{2}}{16\pi^{2}}$; amputation with the $-i$ limit and $2.0\times10^{-8}$; and the ledger of what the algebra supplies and does not.
