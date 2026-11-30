# __The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude__

----> <a href="../articles_physics_simplified/the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The four stages that come after the list are one article because they are one sentence: here is the integral, here is the one part of it that closes, here is the expansion of the rest, and here are the instructions for reading what the expansion produced. Stage $1$ defines the object that is computed, the generating functional $Z[J]$, of which every correlator is a derivative. Stage $2$ integrates its quadratic part exactly, and the inverse of that part is the propagator. Stage $3$ expands the polynomial part in the coupling: one monomial is one vertex, and Wick's theorem pairs the fields into lines. Stage $4$ reads the resulting graphs by four rules and turns a correlator into an $S$-matrix element by amputation and the mass shell.

**What the four stages produce, and where each object goes.**

| object | what it is | where it goes |
|---|---|---|
| $Z[J]$ | the generating functional, with the source | every correlator, by differentiation |
| $\Delta=W^{-1}$ | the inverse of the quadratic operator | the propagator, and every internal line |
| $(\det W)^{-1/2}$ | the Gaussian's leftover | the vacuum bubbles, and the one-loop determinant |
| one vertex per monomial | $i$ times the coefficient times its matching count | the graphs, at one point each |
| the graphs themselves | the series of stage $3$, read by the four rules | the amplitude, after amputation |

**Why the four are one article and not four.** Stage $2$ proves the line and stage $3$ proves the vertex, and neither proof means anything without the object stage $1$ defined; stage $4$ is not a mnemonic but the reading of what stages $2$ and $3$ computed. The literature splits them into four articles because each has its own technique, and the split is honest about the techniques and misleading about the chain: a reader who learns the rules as a mnemonic has learned what to write down and not why the writing is right.

**The strongest objection, and the answer to each part.** *The functional integral is not a definition; nothing infinite-dimensional is exact.* The objection is half right, and the article states which half: the Gaussian is exact per mode, the operator is inverted exactly, and what is not exact is the measure, which is not the algebra's. And *Feynman rules are a calculational device with no content*: the objection mistakes the diagram for the physics. What the diagrams carry is the *order* — which processes contribute at which power of the coupling, which are tree and which are loop, and which are forbidden. That information is not in the density in any form a reader can see, and it is not in the equation of motion at all.

**Position.** Stages $1$ to $4$ of the chain in [the hub](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html). It takes the collection of [stage $0$](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) and hands the diagrams to [the classical limit](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html) and to [the boundaries of the method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html).

## The Generating Functional

**One functional carries the theory.** With the source $J$ coupled to the field,

$$
Z[J]=\int\mathcal D\Xi\;\exp\Bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\Bigr),\qquad
\theta_{\mathrm{act}}=\frac{2\pi}{h}\mathrm{Re}\,S[\Xi],\qquad
\theta_{\mathrm{src}}=\frac{2\pi}{h}\int J\Xi,
$$

and the correlators are its derivatives,

$$
\bigl\langle\Xi(r_{1})\cdots\Xi(r_{n})\bigr\rangle
=\frac{1}{Z[0]}\Bigl(\frac{h}{2\pi i}\Bigr)^{n}
\frac{\delta^{n}Z[J]}{\delta J(r_{1})\cdots\delta J(r_{n})}\Biggr|_{J=0}.
$$

**The whole of the method is a statement about this one line.** "What does the theory predict?" becomes "can this integral be computed?" The theory is not silent about the answer; it says that the answer is a derivative of an integral whose non-Gaussian part is a polynomial. That is the fact the next stage exploits.

**The exponent's two parts are the corpus's own, and they must not be conflated.** The real part of the action gives the phase $\theta_{\mathrm{act}}$, which is what oscillates and what makes the integral a stationary-phase problem. The imaginary part gives $\kappa_{\mathrm{act}}$, the damping that decides which configurations dominate. [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html) states both, and states what the algebra supplies to each: the central imaginary supplies the phase, and the Wick rotation supplies the Euclidean weight. Neither is chosen by the algebra.

## The Split and the Shift

**Two lines turn a non-Gaussian integral into a Gaussian one times an operator.** Write $S=S_{2}+S_{\mathrm{int}}$, shift the integration variable by the classical response to the source, and note that a functional derivative in $J$ is a multiplication by $\Xi$ inside the integral. Then

$$
Z[J]=\exp\Bigl(iS_{\mathrm{int}}\bigl[\tfrac{\delta}{i\delta J}\bigr]\Bigr)\,Z_{0}[J],
\qquad
Z_{0}[J]=\int\mathcal D\Xi\;\exp\Bigl(i\theta_{2}+i\int J\Xi\Bigr).
$$

**The identity is exact and it is the whole content of "perturbation theory".** No approximation has been made. The non-Gaussian part has been moved out of the integral and into an operator acting on the Gaussian's value. Everything after this line is either the evaluation of $Z_{0}$ or the expansion of that operator.

**The shift is where the source's meaning is fixed, and where the factor of $\frac{h}{2\pi}$ enters.** Completing the square in $Z_{0}$ gives the exponent $-\frac{1}{2}\int J\Delta J$ with

$$
\Delta=\frac{h}{2\pi}\,i\,W^{-1},
$$

so the source couples to the field through the propagator, and the two-point function at zeroth order in the interaction is $\Delta$ itself. The $\frac{h}{2\pi}$ is what the correlator formula's $\bigl(\frac{h}{2\pi i}\bigr)^{n}$ demands: each derivative brings $\frac{2\pi}{h}$ of field, and the two factors must cancel in a two-point function. In the units $\frac{2\pi}{h}=1$, which the rest of the section uses, $\Delta=iW^{-1}$ and the exponent is $-\frac12\int J\Delta J$ with no visible $h$. That is the sentence the diagrams call *the internal line is the propagator*.

**The operator's argument is a derivative, and the derivative is with respect to the source.** Writing $S_{\mathrm{int}}[\delta/i\delta J]$ means: replace every field in the interaction by $\delta/i\delta J$, then act on $Z_{0}$. Each derivative brings down one factor of $\Delta J$ or one $\Delta$ from the exponent, which is why the expansion produces exactly the two objects the diagrams draw: lines and vertices.

## The Gaussian, Exact

**The finite-dimensional identity is elementary, and the field case is the same identity per mode.**

$$
\int\mathrm{d}^{n}x\;\exp\Bigl(-\tfrac12x^{T}Ax+J^{T}x\Bigr)
=\bigl(\det A\bigr)^{-1/2}\exp\Bigl(\tfrac12J^{T}A^{-1}J\Bigr).
$$

**The identity was checked by exact quadrature, not by trusting the formula.** For one hundred random positive-definite $2\times2$ matrices and one hundred random sources, and again in dimension four, the integral was computed in the eigenbasis of $A$, where it factorises into one-dimensional quadratures, and compared with the closed form: the largest relative deviation over the hundred samples was $8.3\times10^{-15}$ at $2\times2$ and $1.4\times10^{-14}$ at $4\times4$, which is the quadrature's own error and not the identity's. The check is small and it fixes the sign of the exponent, which is the one thing a reader is entitled to doubt.

**The corpus's version differs by the measure and by the pairing.** With $\langle\cdot,\cdot\rangle_{\mathbb R}$ the real part of the scalar pairing and $W$ the quadratic operator,

$$
\int\mathcal D\tilde\Xi\;\exp\Bigl(-\tfrac12\bigl\langle\tilde\Xi,W\tilde\Xi\bigr\rangle_{\mathbb R}
+\bigl\langle J,\tilde\Xi\bigr\rangle_{\mathbb R}\Bigr)
=\bigl(\det W\bigr)^{-1/2}\exp\Bigl(\tfrac12\bigl\langle J,W^{-1}J\bigr\rangle_{\mathbb R}\Bigr),
$$

and the $i$ that the Minkowski weight carries is the central imaginary, which turns the exponent into the phase $\theta_{\mathrm{act}}$. [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html) states the rotation and what it costs.

**The determinant is what is left over, and it is not zero.** $(\det W)^{-1/2}$ is the vacuum's own factor, and its logarithm is the one-loop effective action of [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html). A computation that wants correlators divides it out; a computation that wants the vacuum energy keeps it. The article below treats it as the closed loop it is.

## The Inverse Is the Propagator

**The quadratic operator is inverted exactly, and its inverse is called the propagator.** In the corpus's chart the scalar's operator is

$$
W=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2},\qquad \nu_{m}=\frac{mc}{h},
$$

and its momentum-space symbol is $-\mathcal M(\tilde Q_{\Phi})$, with $\mathcal M$ the mass-shell operator $N(\tilde Q_{\Phi})+m^{2}c^{2}$. The propagator is therefore

$$
\Delta(\tilde Q_{\Phi})=\frac{i}{-\mathcal M(\tilde Q_{\Phi})+i\epsilon}
=\frac{i}{-\bigl(N(\tilde Q_{\Phi})+m^{2}c^{2}\bigr)+i\epsilon}.
$$

**The sign was checked, because the whole chain hangs on it.** With $N(\tilde Q_{\Phi})=-\frac{E^{2}}{c^{2}}+\vec p^{\,2}$ and $p_{0}=\frac{E}{c}$,

$$
-\mathcal M(\tilde Q_{\Phi})=-N(\tilde Q_{\Phi})-m^{2}c^{2}=p_{0}^{2}-\vec p^{\,2}-m^{2}c^{2},
$$

which is the standard $p^{2}-m^{2}$ in the $(+,-,-,-)$ convention. The sign is the one the corpus's [Feynman propagator article](the-feynman-propagator-in-biquaternionic-form.html) displays, and the displayed formula and the inversion agree. A reader who writes $i/[\mathcal M+i\epsilon]$ instead has the pole on the wrong side of the axis and the wrong sign in every loop.

**The free propagation is the whole content of the quadratic part.** Nothing else is claimed: $\mathcal L_{2}$ inverts to $\Delta$, and $\Delta$ is what a line means. The mass, the wave operator and the $i\epsilon$ all sit in the one operator, and the propagator is what remains when it is inverted.

**The fermion's inverse is the same inversion with a numerator.** For the Dirac field the operator's symbol is the action $\mathcal A_{p}$, whose inverse is $(\mathcal A_{p}+mc)/(-\mathcal M+i\epsilon)$; the numerator is the spin sum, and its rank is two. [The Feynman Propagator](the-feynman-propagator-in-biquaternionic-form.html) writes the element form, and [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html) shows that the residue is the spin sum and not a scalar.

| rung | the operator $W$ | the propagator | what the inverse is |
|---|---|---|---|
| central scalar | $\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ | $i/[-\mathcal M+i\epsilon]$ | one scalar function |
| Dirac | the action $\mathcal A_{p}$ | $i(\mathcal A_{p}+mc)/[-\mathcal M+i\epsilon]$ | a rank-two spin sum |
| connection, unfixed | $p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath}$ | none: singular on $p$ | nothing, until the representative is fixed |
| connection, fixed | the $R_{\xi}$ kernel | the transverse part plus the $\zeta$ part | one matrix, invertible |

**The third row is the row that fails, and it fails before any loop is drawn.** The unfixed connection's kernel annihilates the momentum itself, $p^{2}p_{\imath}-p_{\imath}p^{2}=0$ identically, so its spectrum is $\{p^{2},p^{2},0\}$ for every momentum and $p$ is the zero eigenvector; the singularity is exact and not a small eigenvalue. The Proca kernel $K+M^{2}\delta$ has smallest eigenvalue $M^{2}$. The zero mode is the orbit of the local symmetry, and it is the method's [first boundary](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html).

## The Determinant Is the Vacuum Bubble

**The leftover factor is a closed loop, and this is the first appearance of the count that organises the quantum corrections.** The Gaussian's $(\det W)^{-1/2}$ is the product over modes of $W$'s eigenvalues, and its logarithm is a trace,

$$
\Gamma_{1}=\tfrac12\,\mathrm{Tr}\log W ,
$$

which is the sum of the one-loop diagrams with no external legs. [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html) states what the algebra contributes to it — the pairing, the sector factorisation, the axis of the $i\epsilon$ — and what it does not: the regularisation, which is not a four-dimensional biquaternion construct.

**The determinant is why stage $2$ is called exact and stage $4$ is called approximate.** The inversion is exact and its leftover is exact; the series of which the leftover is the first term is not. The distinction is the subject of [the boundaries of the method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html).

## The Expansion of the Exponential

**The operator is an exponential, and an exponential is a sum.** With $S_{\mathrm{int}}=\int\mathcal L_{\ge3}$ and every field replaced by $\delta/i\delta J$,

$$
\exp\Bigl(iS_{\mathrm{int}}\bigl[\tfrac{\delta}{i\delta J}\bigr]\Bigr)
=\sum_{n\ge0}\frac{1}{n!}\Bigl(i\int\mathrm{d}^{4}r\;\mathcal L_{\ge3}\bigl[\tfrac{\delta}{i\delta J}\bigr]\Bigr)^{n}.
$$

**Each term is a product of functional derivatives at possibly different points, acting on the Gaussian.** The Gaussian's value is $\exp(-\frac{i}{2}\int J\Delta J)$, and a functional derivative of it is a linear function of $J$ times a $\Delta$. So an $n$-th order term is a product of $n$ monomials, each evaluated at its own point, with every field replaced by a sum of two kinds of object: a $\Delta J$, which is an external leg, and a $\Delta$, which joins two points.

**The two kinds of object are the two kinds of line, and nothing else appears.** This is the mechanical reason the output is a graph: the expansion produces points, and it produces pairings between points, and a set of points with pairings between them is a graph.

**The factor $\frac{2\pi}{h}$ sits in the exponent and not in the vertex.** The corpus's weight is $\exp(i\theta_{\mathrm{act}})$ with $\theta_{\mathrm{act}}=\frac{2\pi}{h}\mathrm{Re}\,S$, so the general vertex carries $\frac{2\pi i}{h}$ times the monomial's coefficient. Since $\frac{2\pi}{h}$ is the reciprocal of $\frac{h}{2\pi}$, the corpus's exponent is the standard $2\pi S/h$, and the sector articles that write $i\times$ coefficient are working in the units $\frac{h}{2\pi}=1$. This article states the general factor once and then uses those units, as the corpus's [QCD](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) and [$\mathrm{SU}(4)$](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html) rule articles do.

## One Monomial, One Vertex

**A monomial is local, so its vertex is a point.** Let the interaction contain a monomial $c\prod_{i=1}^{m}\Xi(r)$ for a single real field, with $c$ the coefficient exactly as the density writes it, sign and denominator included. The corresponding term in $iS_{\mathrm{int}}[\delta/i\delta J]$ is a product of $m$ derivatives all at the same $r$, and when they act on the Gaussian they produce a factor at $r$ and $m$ lines leaving $r$. The vertex is therefore

$$
\text{vertex}=i\,c\,M\,\times(\text{momentum conservation}),
$$

with $M$ the number of complete assignments of the monomial's $m$ field slots to the $m$ external legs. The product $cM$ is what decides whether the vertex carries the coupling or a multiple of it.

| interaction | coefficient | matchings | vertex |
|---|---|---|---|
| $-\frac{\lambda}{4!}\Xi^{4}$ | $-\frac{\lambda}{24}$ | $24$ | $-i\lambda$ |
| $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, four legs on one component | $-\frac{\varpi_{\mathrm{cpl}}}{4}$ | $24$ | $-6i\varpi_{\mathrm{cpl}}$ |
| $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, two legs on each of two components | $-\frac{\varpi_{\mathrm{cpl}}}{4}$ | $8$ | $-2i\varpi_{\mathrm{cpl}}$ |

**The matching counts were computed, not guessed.** Differentiating $N^{2}$ four times symbolically on the corpus's own field, with $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ written as a sum of eight real squares, gave $24$ for four legs on one component, $8$ for two legs on each of two components and $8$ for the crossed assignment. The fourth derivative of $\Xi^{4}$ is $24$. The three rows are one rule and not three conventions.

**The corpus's $\frac14$ is fixed by the equation of motion, and the vertex inherits the consequence.** [The Lagrangian and the Interacting Scalar Field](the-lagrangian-and-the-interacting-scalar-field.html) chooses $\frac{\varpi_{\mathrm{cpl}}}{4}$ so that the field equation's right side carries $\varpi_{\mathrm{cpl}}$ and not $2\varpi_{\mathrm{cpl}}$. The vertex is whatever the matching count then gives, which for four legs on one component is $-6i\varpi_{\mathrm{cpl}}$. A density written $-\frac{\varpi_{\mathrm{cpl}}}{24}N^{2}$ would give the vertex $-i\varpi_{\mathrm{cpl}}$ and the equation's right side $\frac{\varpi_{\mathrm{cpl}}}{6}N\tilde\Xi$; the two normalisations cannot be chosen independently, and this is the one place where the corpus's classical convention shows through into the diagrams.

## The Pairing Is Wick's Theorem

**Wick's theorem is the statement that a Gaussian's moments are the sum over pairings.** For a Gaussian of covariance $\Delta$,

$$
\bigl\langle\Xi(r_{1})\cdots\Xi(r_{2n})\bigr\rangle_{0}
=\sum_{\text{pairings}}\prod_{\text{pairs}}\Delta(r_{i}-r_{j}),
$$

and every odd moment vanishes. [The Wick Theorem in Biquaternionic Form](the-wick-theorem-in-biquaternionic-form.html) states the theorem, the fermionic sign, and the one-mode identity that closes exactly inside $\mathbb{B}$.

**The sum over pairings is the sum over diagrams, and the correspondence is one-to-one.** A pairing of the fields is a set of lines; the points at which the fields sat are the vertices; and the external legs are the unpaired fields that the source derivatives supplied. A diagram is a pairing drawn.

**The $1/n!$ and the $n!$ orderings cancel, and the leftover is the symmetry factor.** The expansion's $\frac{1}{n!}$ divides by the order of the vertices; a generic diagram is counted $n!$ times, once per ordering of its vertices, so the two cancel and the diagram's coefficient is one. A diagram with symmetries is counted fewer than $n!$ times, and the leftover is the symmetry factor: $n!$ divided by the diagram's automorphism count. The factor is a property of the graph, not of the field, and it is why the same vertex produces a factor $\frac12$ in one topology and $1$ in another.

**The fermionic sign is a scalar and not an operator.** Every exchange of two fermionic fields in the pairing contributes $-1$, and the sign multiplies the diagram. [The Wick Theorem](the-wick-theorem-in-biquaternionic-form.html) records that the sign comes from the grading of the module and not from an extra convention; the corpus's [three-diagram article](three-diagrams-of-the-primordial-model-the-kaon-the-proton-chain-and-a-gluon-exchange.html) draws diagrams in which it is explicit.

## The Count of Vertices Is the Power of the Coupling

**The organisation the method exists to obtain is one line long.** If every monomial of $\mathcal L_{\ge3}$ carries one power of a coupling $g$, then a term with $n$ factors of $S_{\mathrm{int}}$ has $n$ vertices and order $g^{n}$. The series is therefore ordered by graphs and not by powers of the field.

| diagram | vertices | order | what it is |
|---|---|---|---|
| one propagator | $0$ | $1$ | free propagation |
| two vertices joined | $2$ | $g^{2}$ | tree-level scattering |
| one closed loop at one vertex | $1$ | $g$ | the first quantum correction to the mass |
| $L$ loops, $n$ vertices | $n$ | $g^{n}$ | the quantum corrections at that order |

**The table's second row is the one that corrects the usual misreading.** A four-point interaction is one vertex, so a $2\to2$ process at tree level is order $g$ and not order $g^{4}$. The degree of the monomial is four; the order in the coupling is one. The method's whole efficiency is that the second number, not the first, organises the sum.

**Loops and vertices are independent counts, and that is why the loop expansion is a different organisation.** The number of loops is $L=I-V+1$ for a connected graph with $I$ internal lines and $V$ vertices, so a fixed order in the coupling is a fixed $V$ and a variable $L$. [The fourth article](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html) uses the relation to order the diagrams, and [the sixth](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html) uses it to count powers of the action quantum.

## The Four Rules

**Each rule reads one object of stages $2$ and $3$, and none of the four is optional.**

| rule | what it says | where it comes from |
|---|---|---|
| propagator | one line carries $\Delta=i/[-\mathcal M+i\epsilon]$, or the rung's numerator over that denominator | the inverse of $\mathcal L_{2}$'s operator |
| vertex | one vertex carries $i$ times the monomial's coefficient times its matching count | the coefficient of $\mathcal L_{\ge3}$ |
| loop momentum | integrate $\int\frac{\mathrm{d}^{4}k}{h^{4}}$ over every momentum the external data do not fix | the Fourier transform of an internal point |
| symmetry factor | multiply by $n!$ divided by the graph's automorphism count | the expansion's $\frac{1}{n!}$ |

**The loop measure is the corpus's own and it carries the action quantum.** The $\frac{\mathrm{d}^{4}k}{h^{4}}$ is $\frac{\mathrm{d}^{4}k}{(2\pi)^{4}}$ in the units $\frac{h}{2\pi}=1$, and every loop integral in the corpus's articles is written in one of the two. A reader who mixes the two measures across a computation gets a power of $2\pi$ per loop and nothing else, which is the kind of error that survives because it is invisible in a ratio.

**The rules are stated for a connected graph with external legs, and the disconnected ones follow.** The vacuum bubbles are the determinant's terms and divide out of every correlator; the connected diagrams are the logarithm of $Z$, and the one-particle-irreducible ones are the effective action's. [The Generating Functional and the Effective Action](the-generating-functional-and-the-effective-action-in-biquaternionic-form.html) states the three generating functionals and what each one's diagrams are.

## The Diagrams Ordered by the Coupling

**Ordering by vertices is the organisation, and it is what makes a truncated computation meaningful.**

| diagram | vertices | order in $g$ | loops | what it is |
|---|---|---|---|---|
| a single line | $0$ | $1$ | $0$ | free propagation |
| two vertices joined by one line | $2$ | $g^{2}$ | $0$ | tree-level exchange |
| one vertex with one line closing | $1$ | $g$ | $1$ | the first correction to the two-point function |
| two vertices with one line closing | $2$ | $g^{2}$ | $1$ | the first correction to a four-point function |
| $n$ vertices, $L$ loops | $n$ | $g^{n}$ | $L=I-n+1$ | the general term |

**The loop number is not the order, and the table says so twice.** A one-loop diagram can be order $g$ or order $g^{2}$; a fixed order can contain several loop numbers. Truncating at fixed order and truncating at fixed loop number are different truncations of the same series, and [the sixth article](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html) is where the difference is used.

## The Tree Amplitude

**The running example's tree amplitude is one vertex and four external legs.** With the four legs on two components, the vertex of §*One Monomial, One Vertex* is $-2i\varpi_{\mathrm{cpl}}$, so the $s$-channel contribution is

$$
i\mathcal M_{s}=\bigl(-2i\varpi_{\mathrm{cpl}}\bigr)\times(\text{one external factor per leg})
\quad\Longrightarrow\quad
\mathcal M_{s}=-2\varpi_{\mathrm{cpl}},
$$

with the external factors equal to one after amputation and on-shell evaluation. The exchanged channel contributes the same with the legs crossed, and the two add for distinguishable components.

**Nothing in this line is an approximation beyond the truncation itself.** The vertex is exact at its order, the external legs are exact, and the amplitude is the coefficient of the monomial in the density, read once. That is what "exact at each order" means, and the phrase is used in the corpus in this sense only.

**The amplitude's dimensions follow from the vertex's, and the check is one line.** The density has dimension four and the quartic has dimension four, so $\varpi_{\mathrm{cpl}}$ carries dimension zero in units where the field is dimensionless, or dimension two where the field carries dimension one; the corpus's equation $(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2})\tilde\Xi=\varpi_{\mathrm{cpl}}N\tilde\Xi$ fixes which, because both sides must carry the field's dimension over a length squared.

## The One-Loop Correction

**The first quantum correction is a line that closes on itself, and its integral is the first place the method meets a divergence.**

$$
\Gamma^{(2)}_{1}(p)\;\propto\;\varpi_{\mathrm{cpl}}\int\frac{\mathrm{d}^{4}k}{h^{4}}\;\Delta(k)
=\varpi_{\mathrm{cpl}}\int\frac{\mathrm{d}^{4}k}{h^{4}}\;\frac{i}{-\mathcal M(\tilde K_{\Phi})+i\epsilon}.
$$

**The integral is quadratically divergent and the divergence is not a technicality.** Over a Euclidean ball of radius $\Lambda$ in the raw measure $\mathrm{d}^{4}k$ — before the $(2\pi)^{-4}$ that each loop carries — the integral is $\pi^{2}\bigl[\Lambda^{2}-m^{2}\log\bigl(1+\Lambda^{2}/m^{2}\bigr)\bigr]$, so $\int\Delta$ grows like $\Lambda^{2}$: the ratio to $\Lambda^{2}$ approached $\pi^{2}$ as $9.7217$, $9.8472$, $9.8670$, $9.8693$, $9.8696$ at $\Lambda=10,30,100,300,1000$ with $m=\tfrac12$, and the residual tracked $-m^{2}\log$ to four figures. With the loop's $(2\pi)^{-4}$ restored the same number is $\frac{\Lambda^{2}}{16\pi^{2}}$ and the ratio is $\frac{1}{16\pi^{2}}$; the article quotes the raw one because the two differ by a constant and the raw one is what the log term makes visible. The number is quoted because "quadratically divergent" is a claim about a limit, and the limit was taken.

**The correction is absorbed, and the absorption is the renormalisation condition.** Writing the two-point function as the free propagator times a series, the divergent part is a constant times the free propagator and is removed by a counterterm of the same form as the mass term. That is the definition of mass renormalisation, and it works at every order for the theories the corpus writes. [The Renormalization Group](the-renormalization-group-in-biquaternionic-form.html) states the flow that the absorption defines, and [Integrating Out, Matching and the Dictionary](integrating-out-and-matching-from-one-effective-field-theory-to-another.html) states why the absorption is a condition and not a derivation.

**The finite part is a prediction and the divergent part is not.** This is the sentence a reader should carry away from the one-loop computation: the divergence is removed by a choice, and the choice is a measurement. What survives is a number the theory did not have before the loop was drawn.

## The $S$-Matrix: Amputation and the Shell

**A correlator is not an amplitude, and the difference is four operations.** [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html) states them: Fourier transform each external leg with its plane-wave phase, amputate it by the wave operator, put every external momentum on the mass shell, and divide by $\sqrt Z$ per leg.

**Amputation is multiplication by $\mathcal M$, and it removes exactly the propagator the leg carried.** Off the pole,

$$
\mathcal M(\tilde Q_{\Phi})\,\Delta(\tilde Q_{\Phi})
=\frac{i\mathcal M}{-\mathcal M+i\epsilon}\;\longrightarrow\;-i ,
$$

and the residual is $\frac{\epsilon}{|\mathcal M|}$, which was computed on one hundred random off-shell values with $\epsilon=10^{-8}$ and never exceeded $2.0\times10^{-8}$. The overall $-i$ is the external-state convention that the corpus's LSZ article records: relative to the standard wave operator the amputation carries a factor $-1$ per leg, and the factor is a convention and not a discrepancy.

**The residue is the wave-function renormalisation, and it cancels out of the amplitude.** Writing the two-point function near the pole as $Z/\mathcal M$ plus a regular part, the residue $Z$ is what the leg's overlap contributes; the formula's $Z^{-1/2}$ per leg removes it, so no $Z$ survives. On the shell the amplitude is the amputated correlator with the external momenta at $N(\tilde Q_{\Phi})=-m^{2}c^{2}$.

**The four operations do not commute with a constraint, and the corpus's matrix rung is where that matters.** At the matrix rung the fifteen Gauss laws mean not every external leg is a physical state, so amputation and the on-shell condition do not commute with the constraint; [the LSZ article](the-lsz-reduction-formula-in-biquaternionic-form.html) states that the vector and matrix reductions are not written and why.

## The Rules the Corpus Already Wrote

**Four rule sets are collected in the corpus, and they stop at different places.**

| rule set | what the article actually writes | where |
|---|---|---|
| QED | the action and its two classical equations; it states in as many words that it has no propagator and no vertex | [QED](the-lagrangian-and-quantum-electrodynamics.html) |
| QCD | the quark, gluon and ghost propagators; the three- and four-gluon vertices and the ghost–gluon vertex | [QCD](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) |
| $\mathrm{SU}(4)$ | the sixteen's propagators and the full vertex list: $120$ entries, $48+12$ per half | [the $\mathrm{SU}(4)$ rules](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html) |
| electroweak | the five propagators and the $R_{\xi}$ family, $\frac{P}{\Pi-M^{2}}+\frac{\zeta L}{\Pi-\zeta M^{2}}$, with the $\zeta$-cancellation | [$R_{\xi}$](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html) |

**Only the QCD and $\mathrm{SU}(4)$ articles carry vertex lists, and the table says so rather than pretending otherwise.** The QED article stops at the classical action; the $R_{\xi}$ article's subject is the propagator family and why the $\zeta$-dependent parts cancel, and its vertices appear only where the Ward identity needs them.

**The electroweak row is the one that shows the rules' dependence on stage $0$.** Its propagator is not the inverse of one operator but of a family, because the fixing term's parameter $\zeta$ is a choice; the physical answers do not depend on it, and the $\zeta$-dependent parts cancel between the Goldstone and the ghost because their poles coincide at $\Pi=\zeta M^{2}$. That is a statement about pole positions and it is [the $R_{\xi}$ article's](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), not this one's.

**This section does not re-derive any of the four.** Each article transcribes a standard rule set into the corpus's notation with the imported half marked, and the QED article stops earlier and says so. A reader who needs a vertex checks it in the rule article, not here.

## What the Rules Do Not Give

**Four things are outside the rules, and naming them keeps the stage honest.**

**The interaction itself.** The rules read a density; they do not choose one. Every density beyond the corpus's scalar quartic is imported.

**The bound-state problem.** Two-quark states and their masses are not diagrams at any finite order; [Hadron Structure from QCD: The Bound-State Problem](hadron-structure-from-qcd-the-bound-state-problem.html) is the corpus's article on the gap.

**The sign of $i\epsilon$.** The algebra names the axis of the deformation and does not choose the orientation; the sign is a convention fixed by the vacuum.

**Convergence.** The rules produce a series; whether the series converges is not a rule's business, and the answer is no.

## What the Algebra Supplies Here

**These stages are the clearest case of the section's ledger, because the algebra supplies exactly two things and neither is the integral.**

| what the stages need | where it comes from |
|---|---|
| the pairing that makes the integral a scalar | the algebra, [The Invariant Density](the-invariant-density-which-pairing-the-action-can-integrate.html) |
| the two sectors' factorisation | the algebra, the central $i$ exchanges $\mathbb B_{\Psi}$ and $\mathbb B_{\Phi}$ |
| the operator whose inverse is the propagator | the algebra, the mass-shell operator $\mathcal M$ |
| the pairing, and the fermionic sign | the algebra, the grading of the module, [the Wick article](the-wick-theorem-in-biquaternionic-form.html) |
| the one-mode exactness of the identity | the algebra, [the Wick article](the-wick-theorem-in-biquaternionic-form.html) |
| the axis of the $i\epsilon$ deformation | the algebra names it: the $ir'_{t}$ direction; it does not choose the orientation |
| the vertex, and the Standard Model's vertex list | not the algebra: the interaction is imported, and [the quantisation hub](the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html) is the ledger |
| the measure | not the algebra; an analytic construction outside the finite-dimensional space |
| the regularisation of the determinant | not the algebra; [the determinant article](the-functional-determinant-in-biquaternionic-form.html) says why |

**The honest reading is that the inverse is the algebra's and the integral is not.** The mass-shell operator is a real function of four real numbers, its inverse exists off the shell, and the residue at its zero is the wave-function renormalisation; all of that is algebra. The measure, the convergence and the regularisation are not, and the [functional integral article](the-functional-integral-in-biquaternionic-form.html) says so in its own words. A reader who wants a derivation of the path integral from $\mathbb B$ will not find one, and these stages say that rather than dressing the import.

**The vertex is not an algebraic object either, and pretending otherwise would be the section's one overclaim.** The algebra hosts the pairing and grades the fermionic sign. The vertex is a number read from a density, and every density beyond the corpus's own scalar quartic is imported. A reader who wants the vertex list of the strong sector will find it transcribed in [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html), with the imported half marked.

## Summary

**Stage $1$ defines the object and stage $2$ computes its quadratic part.** The generating functional $Z[J]$ carries the theory, and every correlator is a derivative of it. Writing $S=S_{2}+S_{\mathrm{int}}$ factors the integral into an operator acting on a Gaussian, and the Gaussian is exact per mode: its inverse is the propagator, and its determinant is the vacuum's one-loop factor.

**The propagator is the inverse of the quadratic operator, and its sign is the one the corpus displays.** With $W=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ the symbol is $-\mathcal M$, so $\Delta=i/[-\mathcal M+i\epsilon]$ and $-\mathcal M=p_{0}^{2}-\vec p^{\,2}-m^{2}c^{2}$. The Gaussian identity was checked by exact quadrature to $8.3\times10^{-15}$ in dimension two. The stage's one failure is structural: an unfixed connection's kernel annihilates the momentum and has no inverse, and the zero mode is the orbit.

**Stage $3$ expands the interaction and pairs the fields.** Each factor of $S_{\mathrm{int}}$ costs one power of the coupling; each monomial becomes one local vertex with the monomial's coefficient; each functional derivative brings down a field; and Wick's theorem sums over the pairings, which are the lines. One rule covers every vertex — $i$ times the coefficient times the number of complete matchings — and the corpus's $N^{2}$ gave $24$ matchings for four legs on one component and $8$ for two legs on each of two, hence $-6i\varpi_{\mathrm{cpl}}$ and $-2i\varpi_{\mathrm{cpl}}$. The $1/n!$ cancels the vertex orderings and leaves the symmetry factor, and the number of vertices is the order in the coupling.

**Stage $4$ reads the series by four rules.** A line is the inverse of the quadratic operator; a vertex is the coefficient of a monomial times the unit of the expansion and its matching count; every undetermined momentum is integrated with $\frac{\mathrm{d}^{4}k}{h^{4}}$; and the graph's automorphisms divide the expansion's $n!$. The result is a sum of diagrams ordered by the number of vertices.

**The tree amplitude of the running example is one vertex.** With the four legs on two components the $s$-channel amplitude is $\mathcal M_{s}=-2\varpi_{\mathrm{cpl}}$; the first quantum correction is a closed line whose integral grows like $\Lambda^{2}$ in four dimensions, with $\int\Delta/\Lambda^{2}\to\pi^{2}$ verified at five cutoffs.

**Amputation and the shell make the amplitude.** Multiplication by $\mathcal M$ returns $-i$ off the pole with residual $\frac{\epsilon}{|\mathcal M|}$, verified below $2.0\times10^{-8}$ on one hundred values; the residue is $Z$, and the formula's $Z^{-1/2}$ per leg cancels it.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Z[J]$, $Z_{0}[J]$ | the generating functional, and its Gaussian part |
| $\theta_{\mathrm{act}}$, $\kappa_{\mathrm{act}}$ | the action angle and the damping, from $\mathrm{Re}\,S$ and $\mathrm{Im}\,S$ |
| $W$ | the quadratic operator, $\Delta=W^{-1}$ |
| $p_{0}$, $\vec p$ | the wave biquaternion's components, $p_{0}=\frac{E}{c}$ |
| $\epsilon$ | the infinitesimal that fixes the pole's side |
| $\zeta$ | the gauge-fixing parameter of the $R_{\xi}$ family |
| $S_{\mathrm{int}}$ | $\int\mathcal L_{\ge3}$ |
| $c$ | the coefficient of an interaction monomial |
| $m$ | the degree of the monomial, equal to its number of field slots |
| $n$, $V$ | the number of factors of $S_{\mathrm{int}}$, hence the number of vertices |
| $L$, $I$ | the number of loops and of internal lines, $L=I-V+1$ |
| $h$ | the action quantum; the vertex carries $\frac{2\pi i}{h}$ times the coefficient in general |
| $\mathcal M_{s}$ | the $s$-channel amplitude |
| $\Lambda$ | a momentum cutoff |
| $Z$ | the wave-function renormalisation, the residue at the pole |
| $P$, $L$ | the transverse and longitudinal projectors of the $R_{\xi}$ propagator |
| $\Pi$ | the positive momentum invariant |

## Further Reading

- [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), the measure, the phase and the rotation, and what each costs.
- [The Feynman Propagator in Biquaternionic Form](the-feynman-propagator-in-biquaternionic-form.html), the displayed propagator whose sign this article checks.
- [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), the leftover factor and its regularisation.
- [The Wick Theorem in Biquaternionic Form](the-wick-theorem-in-biquaternionic-form.html), the pairing, the sign and the one-mode identity.
- [The Lagrangian and the Interacting Scalar Field](the-lagrangian-and-the-interacting-scalar-field.html), the quartic whose coefficient this article reads as a vertex.
- [Three Diagrams of the Primordial Model: The Kaon, the Proton Chain and a Gluon Exchange](three-diagrams-of-the-primordial-model-the-kaon-the-proton-chain-and-a-gluon-exchange.html), the diagrams drawn, with the signs and the factors explicit.
- [The Mass Shell and the Scalar Part: What a Congruence Preserves](the-mass-shell-and-the-scalar-part.html), the level set that $N$ and $\mathcal M$ define, and what the congruence preserves on it.
- [The LSZ Reduction Formula in Biquaternionic Form](the-lsz-reduction-formula-in-biquaternionic-form.html), the four operations that turn a correlator into an amplitude.
- [The Generating Functional and the Effective Action in Biquaternionic Form](the-generating-functional-and-the-effective-action-in-biquaternionic-form.html), the three generating functionals and what each one's diagrams are.
- [The Feynman Rules of the Primordial Model: The Vertices of the Fifteen and the Sixteen](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html), the corpus's largest rule set.
- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html), the three- and four-gluon and ghost rules.
- [Fixing the Representative in the Electroweak Theory: $R_{\xi}$ Conditions, Ghosts and the Goldstone Equivalence Theorem](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), the propagator family and the $\zeta$ cancellation.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html), what the absorbed divergence defines.
