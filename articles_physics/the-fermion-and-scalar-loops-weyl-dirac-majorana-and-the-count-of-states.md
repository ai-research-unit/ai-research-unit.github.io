# __The Fermion and Scalar Loops: Weyl, Dirac, Majorana and the Count of States__

----> <a href="../articles_physics_simplified/the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The matter half of the coefficient is two numbers, $+\frac43T_RN_f$ and $+\frac16T_Sn_s$, and both are fixed by the same arithmetic: a closed loop's minus sign, a trace over components, and a factor of two that distinguishes a real from a complex field. This article computes them, and then fixes the counting of states that the arithmetic consumes — Weyl against Dirac against Majorana, colour multiplied or not — because that counting is where a factor of two enters silently.

**The standing.** Standard theory. The fermion loop's $-\frac43$ is QED's vacuum polarisation, the best-measured loop in physics; nothing here is new except the bookkeeping, and the bookkeeping is the point.

**Why the article is one article and not two.** The fermion and the scalar loops differ by one constant and by one sign, and they share the same counting question: how many states, in what representation, counted how many times. Treating them apart is how a reader ends up with a consistent fermion count and an inconsistent scalar one, which is exactly the state this corpus was in.

## The Fermion Loop

**The diagram.** A fermion circling a loop with two external gauge legs. Its value is

$$
i\Pi_{\imath\jmath,ab}(q)=-\int d^{d}k\,\operatorname{tr}\left[(giL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a})\frac{im-\sum_{\rho}k_{\rho}L_{e_{\rho}}R_{\vec e_{\mathrm{spt}(\rho)}}}{k^{2}-m^{2}}(giL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}t_{b})\frac{im-\sum_{\rho}(k+q)_{\rho}L_{e_{\rho}}R_{\vec e_{\mathrm{spt}(\rho)}}}{(k+q)^{2}-m^{2}}\right],
$$

and the three factors in it are the whole computation:

| factor | what it is | what it gives |
| --- | --- | --- |
| the overall minus | a closed loop of an anticommuting field | screening, not antiscreening |
| $\operatorname{tr}(t_at_b)=T_R\delta_{ab}$ | the colour trace, one per fermion | the weight $T_R$ |
| the Dirac trace | $4$ at $d=4$, from $\operatorname{tr}\mathbb 1=4$ | the factor $4$ in $\frac43$ |

**The result.** Transverse projection, Feynman parametrisation and the pole give

$$
\pi_{\text{fermion}}=+\frac{4}{3}\,T_{R}N_{f},
$$

in the normalisation of [the vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html): $\pi$ is the coefficient of $1/\bar\epsilon$ in $Z_{3}=1-\pi a$, and a positive $\pi$ *screens*, because $b_{0}=2C_{A}-\pi$ subtracts it.

**Where the numbers in $\frac43$ come from.** Three ingredients, and no more. The numerator's Dirac trace produces $2k_{\imath}k_{\jmath}-\delta_{\imath\jmath}k^{2}$ times $4$. The $d$-dimensional tensor integral replaces $k_{\imath}k_{\jmath}$ by $\frac{1}{d}\delta_{\imath\jmath}k^{2}$, so the trace's $4$ meets the integral's $1/d=\frac14$ and the momentum dependence collapses onto $\delta_{\imath\jmath}$:

$$
\int d^{d}k\,\frac{k_{\imath}k_{\jmath}}{\left(k^{2}-\Delta\right)^{2}}
=\frac{i}{(4\pi)^{2}}\frac{\delta_{\imath\jmath}}{4}\left(\frac{2}{\bar\epsilon}+\ldots\right).
$$

The remaining dependence is on the Feynman parameter, through $\int_{0}^{1}dx\,x(1-x)=\frac16$, and the transverse projection supplies the last factor. The net is $\frac43$, and the reader who wants it term by term will find that every published derivation of QED's vacuum polarisation is this computation with $T_R=1$ and $C_A=0$.

**The same number per Weyl field.** A Dirac field is two Weyl fields, so

$$
\frac{4}{3}T_{R}N_{f}=\frac{2}{3}\sum_{\text{Weyl}}T(R),
$$

and the per-Weyl coefficient is $\frac23$. This is the single most useful identity in the article, because every model in this corpus lists Weyl fields and computes coefficients: $8$ Weyl in the quartet give $-\frac23\cdot8\cdot\frac12=-\frac83$, which is $-\frac43\cdot\frac12\cdot4$ with $N_f=4$ — the same number by both routes, and the two routes are what [the assembly article](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) uses as a cross-check.

## Weyl, Dirac, Majorana, and the States

**The four counts.** One Weyl field carries two on-shell states: its helicity and the conjugate helicity of its antiparticle. From that one fact:

| field | Weyl fields | on-shell states | when it exists |
| --- | --- | --- | --- |
| Weyl | $1$ | $2$ | always |
| Dirac | $2$ | $4$ | the representation admits a mass term, or the fermion is massless and the pairing is a choice |
| Majorana | $1$ | $2$ | the representation is real or pseudo-real |
| Dirac in a real rep | $2$ | $4$ | equivalently, two Majorana |

**What the coefficient counts.** $N_f$ counts Dirac fields, so a Majorana field is worth $\frac12$ and a Weyl field is worth $\frac12$: the formula's $N_f$ and the census's state count are two different numbers and the relation between them is the factor of two above. Any model that lists Weyl fields must halve them before they enter $N_f$, and any model that lists states must quarter them.

**The corpus's convention, stated once.** In this corpus the representation index is carried by $T_R$ and $N_f$, and **not** multiplied into the state count a second time. Eight Weyl fields in the quartet therefore contribute sixteen on-shell states and a fermion term $-\frac83$: sixteen states from eight fields at two each, and the quartet's colour already inside $T_R=\frac12$. Multiplying the colour into the state count would give $64$ states and a fermion term $-\frac{32}{3}$, and $b_0=\frac{44}{3}-\frac{32}{3}-\frac{2}{3}=\frac{10}{3}$ in place of $\frac{34}{3}$.

**The failure signatures, tabulated.** Because the errors are all factors of two, each has a distinct signature in $b_0$:

| error | fermion term | scalar term | $b_0$ | correct |
| --- | --- | --- | --- | --- |
| none | $-\frac83$ | $-\frac23$ | $\frac{34}{3}=11.333$ | ✓ |
| a Weyl counted as a Dirac ($N_f$ doubled) | $-\frac{16}{3}$ | $-\frac23$ | $\frac{26}{3}=8.667$ | ✗ |
| a Dirac counted as a Weyl (the factor of two dropped) | $-\frac43$ | $-\frac23$ | $\frac{38}{3}=12.667$ | ✗ |
| colour multiplied into the states | $-\frac{32}{3}$ | $-\frac23$ | $\frac{10}{3}=3.333$ | ✗ |
| the scalar's dimension used for its index | $-\frac83$ | $-\frac83$ | $\frac{28}{3}=9.333$ | ✗ |

**Why this table is in a physics article.** Because every entry is a factor of two, the table is the map from a wrong $b_0$ to the mistake that produces it: a reader who obtains one of these numbers reads off which count went wrong, without a second calculation.

## The Scalar Loop

**The diagram and the result.** A scalar circling the loop, with the quartic seagull's partner diagram included (the scalar-gauge four-point vertex that gauge invariance requires, exactly as in [the gauge sector](the-vacuum-polarization-transversality-and-the-four-diagrams.html)), gives

$$
\pi_{\text{scalar}}=+\frac{1}{6}\,T_{S}n_{s},
\qquad
T_{S}n_{s}\equiv\sum_{\text{real scalars}}T(R_{i}).
$$

**The three factors.** The trace over a real scalar's components gives $1$ and not $4$ — a scalar has no spinor index — the loop's minus sign is absent (boson), and the parametric integral gives $\frac16$: hence $\frac16$ per real scalar, $\frac13$ per complex scalar, and $\frac16T_Sn_s$ for a collection.

**The three worked contents.**

| content | $T_Sn_s$ | $\pi$ | to $b_0$ |
| --- | --- | --- | --- |
| Hermitian $4\times4$ of $\mathrm{SU}(4)$, $\mathbf{15}\oplus\mathbf1$ | $4$ | $+\frac23$ | $-\frac23$ |
| complex doublet of $\mathrm{SU}(2)$ | $1$ | $+\frac16$ | $-\frac16$ |
| real adjoint of $\mathrm{SU}(2)$, $\mathbf3$ | $2$ | $+\frac13$ | $-\frac13$ |

**The complex doublet, carefully.** Four real components, which for a pseudo-real fundamental form two real doublets of real dimension two and index $T=\frac12$ each: $T_Sn_s=2\cdot\frac12=1$. It is neither $2$ (four real components, each taken to carry index $\frac12$) nor $\frac12$ (the complex doublet taken as one real field). The check is the Standard Model's $\mathrm{SU}(2)$ coefficient below, which comes out at $\frac{19}{6}$ only with $T_Sn_s=1$.

**Two signs from two places, and only the product is physical.** A closed loop carries two independent signs and they are usually written as one. The first is **statistics**: a closed fermion loop takes a minus, a closed boson loop does not. The second is **spin**, entering as the trace over components: four with a sign $(-4)$ for the Dirac trace, one with a sign $(+1)$ for the scalar's. Their product is the number that reaches the coefficient.

| carrier | statistics sign | spin sign | product |
| --- | --- | --- | --- |
| fermion | $-1$ | $-4$ | $+4$ |
| real scalar | $+1$ | $+1$ | $+1$ |

**The consequence is worth stating because it is the reason the matter sum is a sum.** The product is **positive for both**, so a fermion loop and a boson loop **add** and never cancel — a beta function's matter content is a signed sum of positive weights, and no assignment of a boson can subtract from a fermion's screening. **Statistics and spin are separately invisible**: nothing measures the minus of the fermion loop on its own, and the only place either could be seen separately is a process with one loop and no trace, which does not exist. Only the product is physical, and the product is the same sign twice.

**And the $4:1$ ratio is the spin sign's magnitude, not the screening's.** The ratio of a Dirac's contribution to a complex scalar's is four, and the four is the trace's four components against the scalar's one — the statistics signs have cancelled in the ratio. So "a scalar screens a quarter as much" is a statement about the trace and not about the statistics, and the two facts that look like one are being kept apart here because the ratio is used as a check in several calculations that do not repeat the derivation.

**Scalars screen, and by less than fermions.** A complex scalar contributes $-\frac13T$ where a Dirac contributes $-\frac43T$: the ratio is $4$. That ratio is why the corpus's sixteen-component scalar moves $b_0$ by only $\frac23$ while eight Weyl fields move it by $\frac83$, and it is the reason a scalar-heavy phase can remain asymptotically free where a fermion-heavy one cannot.

## Three Controls

**QED.** $C_A=0$, one Dirac of unit charge ($T_R=1$ in the abelian normalisation): $\pi=+\frac43$, $b_{0}=-\frac43$. The coupling grows; the measured running agrees; this is the loop that fixes the sign conventions of the whole section.

**The Standard Model's $\mathrm{SU}(2)$.** $C_A=2$, twelve Weyl doublets ($N_f=6$ Dirac, $T_R=\frac12$) and one complex Higgs doublet ($T_Sn_s=1$):

$$
b_{0}=\frac{11}{3}\cdot2-\frac{4}{3}\cdot\frac{1}{2}\cdot6-\frac{1}{6}\cdot1=\frac{22}{3}-4-\frac{1}{6}=\frac{19}{6}=3.1667 ,
$$

which is the textbook value. The three inputs are the group's, the twelve doublets are the spectrum's, and the $1$ is the article's convention for a complex doublet.

**Super-Yang–Mills.** $C_A$ for the gauge sector and one adjoint fermion, which is a single Weyl field: $N_f=\frac12$ with $T_R=C_A$, so the fermion term is $-\frac43\cdot C_A\cdot\frac12=-\frac23C_A$ and

$$
b_{0}=\frac{11}{3}C_{A}-\frac{2}{3}C_{A}=3C_{A} .
$$

This is the case where the exact answer is known to all orders (the NSVZ beta function), and its one-loop term agreeing at $3C_A$ is the strongest single check available for the matter bookkeeping: a Weyl field counted as a Dirac would give $\frac{11}{3}-\frac43=\frac73C_A$, which is off by a third of the whole answer.

## Checks

1. **The per-Weyl coefficient.** $\frac43T_RN_f$ with $N_f=2$ per Dirac equals $\frac23\sum_{\text{Weyl}}T$ at $T=T_R$: both give $\frac43T_R$ for one Dirac.
2. **The corpus's fermion term.** $-\frac83$ by both routes: $-\frac43\cdot\frac12\cdot4$ and $-\frac23\cdot8\cdot\frac12$.
3. **The corpus's scalar term.** $-\frac16\cdot4=-\frac23$, and the identity $T(\text{adjoint})=C_A$ is what makes it $4$ and not $16$.
4. **The corpus's total.** $\frac{44}{3}-\frac83-\frac23=\frac{34}{3}=11.333$.
5. **QED.** $-\frac43$, the observed sign and magnitude.
6. **The Standard Model.** $\frac{19}{6}=3.1667$.
7. **Super-Yang–Mills.** $3C_A$, against the exact NSVZ coefficient.
8. **The error signatures.** $\frac{26}{3}$, $\frac{38}{3}$, $\frac{10}{3}$, $\frac{28}{3}$ for the four factor-of-two errors, each distinct and each identifiable.

## Summary

The matter half of the coefficient is a closed-loop sign, a trace over components, and a parametric integral: $+\frac43T_RN_f$ for fermions and $+\frac16T_Sn_s$ for scalars, in the $\pi$ normalisation where both screen.

The counting that the arithmetic consumes is stated once: a Weyl field has two states, a Dirac four, a Majorana two, and $N_f$ counts Dirac fields. The colour is carried by $T_R$ and $N_f$ and not multiplied into the states, which is the convention that gives sixteen fermion states and a fermion term $-\frac83$ for the corpus's phase.

Three controls — QED, the Standard Model's $\mathrm{SU}(2)$, and super-Yang–Mills — fix the signs, the complex-scalar convention, and the half-Dirac value of a Weyl field. The four factor-of-two errors have four distinct signatures in $b_0$, and the table of them is the article's most reusable object.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\pi_{\text{fermion}}$, $\pi_{\text{scalar}}$ | the matter contributions to the transverse coefficient |
| $N_f$ | the number of Dirac fields; a Weyl or Majorana field is $\frac12$ |
| $T_R$ | the index of the fermion's representation |
| $T_Sn_s$ | $\sum_{\text{real scalars}}T(R_i)$ |
| $\mathbf{15}\oplus\mathbf1$ | the corpus's Hermitian $4\times4$ scalar, index $4$ |
| NSVZ | the exact all-orders beta function of super-Yang–Mills, used as a control |

## Further Reading

- [The Vacuum Polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html). The gauge and ghost loops, and the $\pi$ normalisation used here.
- [The Group Theory the Coefficient Needs](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). The index, and why the adjoint's is its Casimir.
- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The corpus's own counting, and the convention this article states.
- [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](the-eight-weyl-fields-above-m-c.html). Why the phase's fermions are eight and not sixty-four states.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The sum and the seven contents.
- [Asymptotic Freedom and the Running of the Strong Coupling](asymptotic-freedom-and-the-running-of-the-strong-coupling.html). The same matter bookkeeping at $N=3$, with measured numbers.
