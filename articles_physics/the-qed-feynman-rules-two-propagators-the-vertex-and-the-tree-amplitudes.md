# __The QED Feynman Rules: Two Propagators, the Vertex, and the Tree Amplitudes__

----> <a href="../articles_physics_simplified/the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this article is.** The diagram slot of *Biquaternion Universe Quantum Electrodynamics*. It reads the Feynman rules off
the density, and it lists the tree amplitudes they produce.

**The claim.** The rules are two propagators and one vertex, plus a second vertex if the scalar is kept. The tree
amplitudes are Compton, Bhabha, Møller, Coulomb and pair annihilation, and crossing makes them one analytic function
of the Mandelstam variables. The rules are exact at the order they are written, and they contain no loop.

**The answer.** With the action dimensionless in these units — so that the covariant derivative is
$\partial_{\imath}+i2\sqrt{2}\,\pi e A_{\imath}$ — the rules are

$$
\boxed{\;
\text{photon}:\ \frac{-i}{k^{2}+i\epsilon}\Bigl(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\Bigr),
\qquad
\text{fermion}:\ \frac{i}{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon},
\qquad
\text{vertex}:\ 2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q
\;}
$$

with $u,\bar u,v,\bar v$ on the fermion legs and $\epsilon_{\imath}(k)$ on the photon's.

| the object | the factor |
|---|---|
| photon line | $\dfrac{-i}{k^{2}+i\epsilon}\Bigl(\delta_{\imath\jmath}-(1-\xi)\dfrac{k_{\imath} k_{\jmath}}{k^{2}}\Bigr)$ |
| fermion line | $\dfrac{i}{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon}$ |
| vertex | $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$ |
| incoming fermion | $u(p)$ |
| outgoing fermion | $\bar u(p)$ |
| incoming antifermion | $\bar v(p)$ |
| outgoing antifermion | $v(p)$ |
| external photon | $\epsilon_{\imath}(k)$ |

The angle's $2\pi$ multiplies every vertex and no propagator; the article prints the rules in one
form and states the counting once.

**What it does not do.** It does not evaluate a loop, and it does not renormalise. The regulator slot does both. The
rules are the category's tree.

**Standing.** The metric is $\delta_{\imath\jmath}$ with four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the
charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), the rationalized amplitude factor is $2\sqrt{2}\,\pi e$, and the action enters only through the angle $\theta=2\pi S$. The charge matrix is $Q=\mathrm{diag}(\tfrac23,\tfrac23,\tfrac23;-\tfrac13,-\tfrac13,-\tfrac13;-1,-1,-1)$,
with the neutrinos' zero entries omitted.

## The Input

The density is split into a quadratic part and an interaction part,

$$
\mathcal L_{\mathrm{em}}=\mathcal L_{\mathrm{free}}+\mathcal L_{\mathrm{int}},
\qquad
\mathcal L_{\mathrm{free}}=-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}
-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)} - m\bar{\tilde{Ξ}}\tilde{Ξ} ,
\qquad
\mathcal L_{\mathrm{int}}=-2\sqrt{2}\,\pi i e\bar{\tilde{Ξ}}\,\vec e_{\imath}\,A_{\imath} Q\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)} .
$$

The split is the truncation's: the fields slot kept dimension four, so the quadratic part is the two kinetic terms and
the interaction part is the one vertex. [The Action as Input](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html)
states the split for the corpus, and [The Lagrangian Method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html)
turns it into diagrams.

**Why the split is not a choice.** Any term quadratic in the fields belongs to the propagator and any term with three
or more belongs to a vertex. The abelian sector has exactly one term of the second kind, which is why the rules are
short. The census of [The Census Rule](the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html)
counts one curvature row, two rows per fermion and one vertex row, and the vertex row is the interaction above.

## The Rules

**The photon line.** The inverse of the quadratic Maxwell operator in a general gauge,

$$
D_{\imath\jmath}(k)=\frac{-i}{k^{2}+i\epsilon}\left(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\right),
$$

with $\xi$ the gauge parameter. Physical amplitudes are independent of $\xi$ when the external photons are transverse
and the current is conserved.

**The fermion line.** The inverse of the free Dirac operator,

$$
S(p)=\frac{i}{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon}.
$$

**The vertex.** The interaction term is one vertex,

$$
2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q ,
$$

with $Q$ the charge matrix and the same $2\sqrt{2}\,\pi e$ that sits in the derivative. In the units the density slot prints,
the vertex is $4\sqrt{2}\,\pi^{2}e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$; the two displays are one rule, the first with the angle's $2\pi$ absorbed.

**Why the vertex has the factor it has.** The exponent is $i\,2\pi S$, so expanding it to first order in the
interaction brings a factor $i\,2\pi$ times $\mathcal L_{\mathrm{int}}$; the $-i$ of the rule is that $i$ combined
with the minus sign of $\mathcal L_{\mathrm{int}}$. Three functional derivatives — one with respect to each field —
bring down the three fields and leave the coefficient $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$. Nothing else in the density is cubic,
so nothing else can produce a vertex.

**Why one $2\sqrt{2}\,\pi e$ and not one per leg.** The coupling sits in the covariant derivative once, and the vertex is the
derivative's expansion. Written as $i2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$ it is one number times one operator; written as a per-leg
coupling it would be three numbers that the gauge invariance ties together. The single $2\sqrt{2}\,\pi e$ is the statement
that the vertex is the kinetic term's cross term.

**The external legs.** A fermion line is closed by $u$, $\bar u$, $v$ or $\bar v$ according to whether it enters or
leaves and whether it is a particle or an antiparticle. A photon line is closed by $\epsilon_{\imath}$. The external leg
factors are the on-shell solutions of the free equations, which is why the $S$-matrix is their amputated product.

**The signs.** Every closed fermion loop carries $-1$, and every exchange of two fermion lines carries $-1$. The two
signs are one sign: the anticommutator's. In the abelian sector the second rule matters for Møller and Bhabha, where
two identical fermions are exchanged.

## The External Legs and the Spin Sums

**The on-shell conditions.** A fermion leg satisfies $(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)u(p)=0$ and
$\bar u(p)(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)=0$, with $p^{2}=m^{2}$; an antifermion leg satisfies the same equations with $v$ and
$\bar v$. A photon leg satisfies $k^{2}=0$ and $k_{\imath}\epsilon_{\imath}=0$. The last condition is the transversality that
makes the amplitude $\xi$-independent.

**The completeness relations.** The two spin sums close the fermion lines,

$$
\sum_s u_s(p)\bar u_s(p)=i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m,
\qquad
\sum_s v_s(p)\bar v_s(p)=i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m,
$$

so a squared amplitude's fermion line becomes a Dirac trace with the projection $\bigl(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m\bigr)$ in place of each
external pair. The photon's sum is $\sum_\lambda\epsilon_{\imath}\epsilon_{\jmath}\to-\delta_{\imath\jmath}$ in Feynman gauge, with
the longitudinal pieces dropping against the conserved current.

**The trace table.** A closed fermion line is a trace, and the four traces the tree amplitudes need are

$$
\mathrm{tr}\,\mathbf 1=4,\qquad
\mathrm{tr}\,\bigl(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr)=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}\,\bigl(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\,iL_{e_{2\pi\alpha_u}}R_{\vec e_{\mathrm{spt}(2\pi\alpha_u)}}\,iL_{e_{\beta}}R_{\vec e_{\mathrm{spt}(\beta)}}\bigr)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\alpha\delta_{\alpha\beta}
-\varepsilon_{\imath}\delta_{\imath\alpha}\varepsilon_{\jmath}\delta_{\jmath\beta}
+\varepsilon_{\imath}\delta_{\imath\beta}\varepsilon_{\jmath}\delta_{\jmath2\pi\alpha_u}\bigr),
$$

with every odd trace zero. The $4$ is the spinor dimension and the reason a closed loop is a trace of a $4\times4$
matrix; the table is the whole of the algebra the tree needs.

**The averaging.** An initial-state average divides by the number of spin states, $2$ per fermion and $2$ per photon,
because the initial state is unpolarised. The averaged square is the observable, and the division is the flux
factor's partner.

**What the vertex predicts at tree.** The vertex is $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and nothing else: there is no
$S_{\imath\jmath}q_{\jmath}$ term, so the tree-level magnetic moment is the Dirac one, $g=2$. A form factor
$F_2(q^{2})$ would be a second structure, and at dimension four the list has none: the Pauli term
$\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$ is dimension five, with a coefficient of inverse mass, and
[The Census Rule](the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html) puts it in the
tower. The one-loop correction generates it anyway, $F_2(0)=\alpha_u$, so
$g-2=2\alpha_u=0.0023193$; that number is not in this table, and
[The Anomalous Magnetic Moment](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html) computes it.

## The Second Vertex

If the scalar is kept, its kinetic term produces two more rules.

**The expansion.** With $D_{\imath}\Xi=\partial_{\imath}\Xi+i2\sqrt{2}\,\pi e QA_{\imath}\Xi$, the kinetic term is

$$
(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)
=(\partial_{\imath}\Xi)^{\natural}(\partial_{\imath}\Xi)
+i2\sqrt{2}\,\pi e QA_{\imath}\bigl(\Xi^{\natural}\partial_{\imath}\Xi-\partial_{\imath}\Xi^{\natural}\,\Xi\bigr)
+8\pi^{2}e^{2}Q^{2}A_{\imath} A_{\imath}\,\Xi^{\natural}\Xi ,
$$

so the connection appears once and twice, and each appearance is a rule.

**The scalar-photon vertex.** From the linear term,

$$
-i2\sqrt{2}\,\pi e\,(p+p')_{\imath} Q ,
$$

with $p$ and $p'$ the incoming and outgoing scalar momenta and $Q=\pm1$ for the charged singlet. The $(p+p')$ is the
derivative acting on the two external legs, and it is the scalar's counterpart of the fermion's $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$.

**The seagull.** From the same term's $A_{\imath} A_{\imath}$ piece,

$$
16i\pi^{2}e^{2}\delta_{\imath\jmath}Q^{2}.
$$

The factor $2$ is the two ways the two photons attach, and the $\delta_{\imath\jmath}$ is the metric contracting the two
connections.

The seagull is the price of a charged scalar: the two-photon vertex exists because the scalar's kinetic term is
quadratic in the connection. The fermion sector alone has one vertex;
[Scalar Electrodynamics at Tree Level](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html)
computes the two and fixes their signs.

**Why the photon has no seagull.** The Maxwell term is quadratic in derivatives of $A_{\imath}$ and has no $A^{2}$ piece,
so the photon couples to nothing at two points. The absence is the same abelian theorem as the absence of the $AA$
vertex, read in the diagram language.

**Why the scalar has one and the fermion does not.** The scalar's kinetic term is quadratic in $D_{\imath}$, so squaring
the derivative produces $A_{\imath} A_{\imath}$; the fermion's is linear in $i\sum_{\imath}\varepsilon_{\imath}D_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, so the connection appears once
and no second-order term exists to produce a seagull. The difference is the operator's order and not the charge's.

## The Worked Amplitude: $e_{+}e_{-}\to\mu_{+}\mu_{-}$

**The one diagram.** The process has a single $s$-channel photon, so the rules give it in one line:

$$
i\mathcal M=i8\pi^{2}e^{2}\left(i\bar v(p_2)\,\vec e_{\imath}\,u(p_1)\,\vec e_{\mathrm{spt}(\imath)}\right)\;\frac{1}{s}\left(i\bar u(p_3)\,\vec e_{\imath}\,v(p_4)\,\vec e_{\mathrm{spt}(\imath)}\right),
$$

with $s=(p_1+p_2)^{2}$ and the two vertex factors and the propagator multiplied together. The structure is the one
every tree amplitude has: a coupling squared, a spinor string, a propagator.

**The spin sum.** Two traces replace the four spin sums, one for the electron line and one for the muon line, and the
contraction of the two gives

$$
\sum_{\mathrm{spins}}\lvert\mathcal M\rvert^{2}
=\frac{512\pi^{4}e^{4}(t^{2}+u^{2})}{s^{2}},
$$

with $t=(p_1-p_3)^{2}$ and $u=(p_1-p_4)^{2}$. Dividing by the four initial spin states,

$$
\overline{\lvert\mathcal M\rvert^{2}}
=\frac{128\pi^{4}e^{4}(t^{2}+u^{2})}{s^{2}}
=64\pi^{4}e^{4}\bigl(1+\cos^{2}\theta\bigr),
$$

the last equality using $t=-s(1-\cos\theta)/2$, $u=-s(1+\cos\theta)/2$, so that
$t^{2}+u^{2}=s^{2}(1+\cos^{2}\theta)/2$.

**The cross section.** With $\mathrm d\sigma/\mathrm d\Omega=\overline{\lvert\mathcal M\rvert^{2}}/(64\pi^{2}s)$ and
$64\pi^{4}e^{4}=16\pi^{2}(2\pi\alpha_u)^{2}$,

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi\alpha_u)^{2}}{4s}\bigl(1+\cos^{2}\theta\bigr),
\qquad
\sigma=\frac{16\pi^3\alpha_u^{2}}{3s},
$$

and the total into all the charged species multiplies by $\sum_fQ_f^{2}=14/3$,
$56\pi(2\pi\alpha_u)^{2}/(9s)$.

**Why this example.** It has one diagram, no identical-fermion sign and no photon in the final state, so the
structure is visible without the bookkeeping. The other four add one diagram, one sign or one polarisation sum.

## The Tree Amplitudes

**Compton scattering**, $\gamma e_{-}\to\gamma e_{-}$. Two diagrams, the $s$-channel and the $u$-channel fermion
exchange,

$$
i\mathcal M=-8\pi^{2}e^{2}\,\epsilon^{*}_{\imath}(k')\epsilon_{\jmath}(k)\;
\bar u(p')\left[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\frac{i}{i\sum_{\imath}\varepsilon_{\imath}(p+k)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m}iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}
+iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\frac{i}{i\sum_{\imath}\varepsilon_{\imath}(p-k')_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\right]u(p),
$$

and its spin-summed square is the Klein–Nishina cross section. At low energy it reduces to the Thomson value
$\sigma_{\mathrm T}=8\pi r_e^{2}/3$ with $r_e=e^{2}/m=\alpha_u/m=6.96\times10^{19}$ and
$\sigma_{\mathrm T}=4.05\times10^{40}$. [Thomson and Compton Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html)
carries the polarisation algebra.

**Bhabha scattering**, $e_{+}e_{-}\to e_{+}e_{-}$. The $s$-channel annihilation and the $t$-channel exchange, with a
relative sign. The $t$-channel's $1/t$ is the forward peak, and the $s$-channel's $1/s$ is the annihilation's.
[Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html) computes it.

**Møller scattering**, $e_{-}e_{-}\to e_{-}e_{-}$. The $t$- and $u$-channel exchange with the relative minus sign of
two identical fermions. The minus is the only difference from a distinguishable-fermion computation, and it reverses
the sign of the interference term between the two channels.
[Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) computes it.

**Coulomb scattering**, $e_{-}Z\to e_{-}Z$. The $t$-channel photon exchange in the static limit, whose
non-relativistic reduction is the Rutherford formula,

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi Z\alpha_u)^{2}}{16E_{\mathrm{kin}}^{2}\sin^{4}(\theta/2)},
$$

multiplied for a spin-$\tfrac12$ electron by the Mott factor $1-v^{2}\sin^{2}(\theta/2)$.
Coulomb Scattering and Rutherford's Formula
carries the limit.

**Pair annihilation**, $e_{+}e_{-}\to\gamma\gamma$. The $t$- and $u$-channel fermion exchange, the crossing of Compton.
Its threshold is $\sqrt s\geq2m$, and below it the amplitude has no on-shell phase space.
[The Tree Amplitudes of QED](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) states the
five together with one notation.

**The Mandelstam variables.** $s=(p_1+p_2)^{2}$, $t=(p_1-p_3)^{2}$, $u=(p_1-p_4)^{2}$ with $s+t+u=\sum_im_i^{2}$; in
the massless limit the sum is zero and the three variables are not independent. The five processes are one function of
the three, evaluated in five regions.

| process | channels | the denominator | the limit |
|---|---|---|---|
| Compton | $s$, $u$ | $s-m^{2}$, $u-m^{2}$ | Thomson, $8\pi r_e^{2}/3$ |
| Bhabha | $s$, $t$ | $s$, $t$ | forward peak from $1/t$ |
| Møller | $t$, $u$ | $t$, $u$ | minus sign, identical fermions |
| Coulomb | $t$ | $t$ | Rutherford |
| annihilation | $t$, $u$ | $t-m^{2}$, $u-m^{2}$ | threshold $\sqrt s=2m$ |

## Crossing

One amplitude is one analytic function of the Mandelstam variables. The $s$-channel diagram of one process, continued
past its pole, is the $t$-channel diagram of another, and the continuation is the statement that a particle crossing
to the final state with reversed quantum numbers is an antiparticle in the initial state.

**The operation.** Crossing replaces an outgoing momentum $p$ by an incoming $-p$ and flips the spinor's particle
label, $u\leftrightarrow v$. The amplitude does not change; only the region of the Mandelstam plane changes, from
$s>0$ to $t>0$ or $u>0$, and the region, not the formula, is what distinguishes the processes.

**What crossing does not do.** It does not change the coupling, the vertex or the propagator. It permutes the external
legs and continues the momentum, so one computation produces four processes.
[Crossing in Electrodynamics](crossing-in-electrodynamics-one-amplitude-four-processes.html) states the rule in the
abelian case.

## What the Rules Do Not Include

No loop, no counterterm, no running coupling and no resummed propagator. The vertex is the tree vertex; the
self-energy and the vacuum polarisation are the next slot's. The rules are the category's tree, and the tree is exact
at the order it is written.

**The boundary.** A reader who uses these rules at a loop and finds a divergence has used them outside their order.
The divergence is the regulator slot's subject, and the counterterms are not in this table.

**The three numbers the table does not contain.** The running of $2\pi\alpha_u$, the anomalous moment $g-2=2\alpha_u$, and
the Uehling correction to the Coulomb potential are all one-loop; each is a correction to a line or a vertex this
table fixes at tree, and none of them is a new rule.

## Checks

1. The propagators. Two, with the stated denominators and $i\epsilon$.
2. The vertex. $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$, the charge of the derivative.
3. The conversion. The angle's $2\pi$ multiplies each vertex.
4. The external legs. $u,\bar u,v,\bar v,\epsilon$; on shell, $p^{2}=m^{2}$ and $k\cdot\epsilon=0$.
5. The signs. $-1$ per closed fermion loop and per exchange.
6. The seagull. $16i\pi^{2}e^{2}\delta_{\imath\jmath}Q^{2}$ for the scalar only.
7. The Compton amplitude. Two diagrams, $s$ and $u$; Thomson at low energy, $4.05\times10^{40}$.
8. The Bhabha amplitude. $s$ and $t$; the $1/t$ forward peak.
9. The Møller amplitude. $t$ and $u$ with the relative minus.
10. The crossing. One function, five processes, one coupling.
11. The muon-pair amplitude. $s$-channel only; $\sum\lvert\mathcal M\rvert^{2}=512\pi^{4}e^{4}(t^{2}+u^{2})/s^{2}$.
12. The averaged square. $64\pi^{4}e^{4}(1+\cos^{2}\theta)$; $\mathrm d\sigma/\mathrm d\Omega=(2\pi\alpha_u)^{2}(1+\cos^{2}\theta)/(4s)$.
13. The rate. $\sigma=16\pi^3\alpha_u^{2}/(3s)$; $56\pi(2\pi\alpha_u)^{2}/(9s)$ for all species.
14. The vertex's moment. Tree $g=2$; one loop $g-2=2\alpha_u=0.0023193$, outside this table.

## Summary

Two propagators and one vertex, plus the scalar's two if the scalar is kept. The photon propagator carries the gauge
parameter; the fermion propagator is the free Dirac inverse; the vertex is $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$ in unit-action
units.

The tree amplitudes are Compton, Bhabha, Møller, Coulomb and pair annihilation, and crossing makes them one analytic
function of $s$, $t$ and $u$. The rules are exact at their order and contain no loop, no counterterm and no running.

The one amplitude written out in full, $e_{+}e_{-}\to\mu_{+}\mu_{-}$, fixes the pattern: two traces, one $1/s$, and a
result that is a polynomial in the Mandelstam variables divided by $s^{2}$. Every other tree amplitude is the same
pattern with one more diagram, one sign or one polarisation sum.

## Summary of Notation

| symbol | meaning |
|---|---|
| $D_{\imath\jmath}(k)$ | the photon propagator |
| $S(p)$ | the Dirac propagator |
| $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}Q$ | the vertex, unit-action units |
| $\xi$ | the gauge parameter |
| $Q$ | the charge matrix, entries $\tfrac23$, $-\tfrac13$, $-1$ |
| $s,t,u$ | the Mandelstam variables, $s+t+u=\sum_im_i^{2}$ |
| $u(p),\bar u(p)$ | incoming and outgoing fermion spinors |
| $v(p),\bar v(p)$ | incoming and outgoing antifermion spinors |
| $\epsilon_{\imath}(k)$ | the photon polarisation |
| $r_e$ | $e^{2}/m=\alpha_u/m$, the classical electron radius |

## Further Reading

- [The Tree Amplitudes of QED](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The five processes in one notation.
- [Crossing in Electrodynamics](crossing-in-electrodynamics-one-amplitude-four-processes.html). Why one function serves four processes.
- [Thomson and Compton Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The polarisation algebra of the Compton amplitude.
- [Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html). The $s$–$t$ pair.
- [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The identical-fermion sign.
- [Scalar Electrodynamics at Tree Level](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The second and third vertices.
- [The Feynman Rules and the Diagram Expansion](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html). The general rules.
- [The Chain of Electrodynamics](the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.html). The ladder these rules stand on.
- [The Lagrangian and Quantum Electrodynamics](the-lagrangian-and-the-electroweak-theory.html). The action these rules come from.
