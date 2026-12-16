# __The One-Loop Coefficient: One Formula, Four Inputs, and the Groups It Serves__

----> <a href="../articles_physics_simplified/the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The standing of this article.** Everything below is standard quantum field theory, written in the corpus's notation. The *framework* is imported: the algebra $\mathbb{B}$ supplies the symbols and the central-scalar regulator that [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) already fixed, and it supplies nothing else. The *coefficients* are not imported, and that distinction is the section's whole structure — five of its fourteen articles are the derivation, and this one states the result they reach. This is the same standing [the QCD article](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) claims for its Lagrangian and [the asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) claims for its data, and it is stated first so that no later number can be mistaken for a framework result.

**Why the section exists.** Three articles point at the same hole and none of them fills it. [The renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) derives the *sign* of the beta function from a Wilsonian shell and states in as many words that the scheme which makes the coefficient group-theoretic — dimensional regularisation in $\overline{\mathrm{MS}}$ — is not an object of the algebra. [The QCD article](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) hands over $C_A=3$ and $T_R=\tfrac12$ and names the split of $b_0$ into a gluon–ghost part and a matter part without computing either. [The asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) opens by saying that the coefficient "is the formula of the renormalization-group article, and it is not re-derived here". This section is that re-derivation, once, for a general group.

**The formula, and what it is a formula about.** With $b_0$ defined by

$$
\beta_{g}\equiv\mu\frac{d g}{d\mu}=-\frac{g^{3}}{16\pi^{2}}\,b_{0},
$$

the one-loop coefficient of a non-Abelian gauge theory is

$$
\boxed{\;b_{0}=\frac{11}{3}C_{A}-\frac{4}{3}T_{R}N_{f}-\frac{1}{6}T_{S}n_{s}\;}
\qquad
T_{S}n_{s}\equiv\sum_{\text{real scalars }i}T(R_{i}).
$$

It is not specific to $\mathrm{SU}(4)$, and that is the reason this section stands where it does. The formula holds for any non-Abelian gauge theory in dimensional regularisation with $\overline{\mathrm{MS}}$ subtraction, with the group-theory factors evaluated in that group. The only inputs are $C_A$, $T_R$, $N_f$ and $T_Sn_s$: the adjoint Casimir, the matter index, the number of Dirac fermions, and the summed index of the real scalars. Change the group and the four inputs change; change the content and three of them change; the three coefficients $\frac{11}{3}$, $-\frac43$, $-\frac16$ never do.

**What the formula owes, and where each debt is paid.** A formula with three unexplained numbers in it is a quotation, and a section that quotes is not a section that computes. The three coefficients are therefore not left as imports: the arc that follows derives each one, and the derivation is of three different kinds, which is worth stating before it is read.

| number | how the section obtains it | where |
| --- | --- | --- |
| $\frac43$ | an integral: the Dirac trace's $4$, the projector's $2$, $\int_0^1x(1-x)dx=\frac16$ | [the fermion loop](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html) |
| $\frac16$ | an integral: the numerator's $\frac4d$, the same projector, the same sixth, and the seagull's vanishing | [the scalar loop](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html) |
| $\frac{11}{3}$ | a subtraction: the exact $\mathcal{N}=1$ value $3C_A$ less the computed adjoint-Weyl $\frac23C_A$ | [the NSVZ article](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html) |

Each of the three is obtained twice. The matter coefficients come from explicit Feynman-parameter integrals *and* from the calibration rows that a measured or textbook number fixes — QED's $-\frac43$ and the Standard Model's $\frac{19}{6}$. The gauge coefficient comes from the exact supersymmetric theorem *and* from the ordinary and background-field self-energies, which give $-\frac53C_A$ and $\frac{11}{3}C_A$ and differ by the vertex's $2C_A$. Three unknowns, six determinations, no slack: that over-determination is the sense in which the formula is *established* here rather than quoted, and it is the section's answer to a reader who asks why a formula should be believed because four articles restate it.

**What the article claims.** Three sentences, and the rest of the section is their support.

- **One formula, four inputs.** A group enters the coefficient only through $C_A$ and through the index of whatever matter sits in it. Nothing about the dynamics, the spectrum at low energy, or the representation's dimension enters except through those four numbers.
- **Three universal coefficients.** The numbers $\frac{11}{3}$, $-\frac{4}{3}$ and $-\frac16$ are properties of the *spins* $1$, $\frac12$ and $0$ in a gauge theory, in this normalisation. They are the same in every group, and each is derived in this section rather than quoted: two from written-out integrals, one from an exact theorem. That is why one line covers QCD, the Standard Model, super-Yang–Mills, and the primordial phase.
- **The primordial phase is one row.** $b_0=\frac{34}{3}$ follows from $C_A=4$, four Dirac fermions in the quartet, and one Hermitian $4\times4$ scalar. [The primordial coupling article](the-primordial-coupling.html) evaluates the formula; it does not derive it, and the number it quotes is a number this formula produces.

**How the section is built.** Fourteen articles, and the shape is a proof followed by a check. The first four set up the object: [the counterterm and the scale](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) defines it — a pole in $d=4-2\epsilon$ and a $\mu$-independence that turns it into a derivative, with $b_0=-2$; [the group theory](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html) supplies the four inputs and the one identity, $T(\text{adjoint})=C_A$, on which the scalar term rests; [the vacuum polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html) establishes that the gauge sector has one function of one variable and four diagrams to produce it; [the fermion and scalar loops](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) states what the matter terms are and fixes the counting of states once, for the whole corpus.

The next five are the derivation, coefficient by coefficient. [The gluon and ghost loops](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html) performs the transverse projection and computes the ghost's $\frac16C_A$. [The fermion loop](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html) and [the scalar loop](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html) are the two integrals, written out: the trace, the shift, the projector, the two pole integrals, and the number. [The gauge coefficient from NSVZ](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html) obtains $\frac{11}{3}C_A$ from the exact $\mathcal{N}=1$ offset, and [the background field](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html) explains why the same coefficient is one self-energy there and a self-energy plus a vertex here.

Then the checks. [Assembling the coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) adds the three terms and tests the sum against seven contents whose answers are known independently. [The second coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) says what survives at two loops and what the corpus's two-loop remark rests on. [Several factors](several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html) states the edge of "any non-Abelian group": one coefficient per simple factor and none between. [The coefficient across $\mathrm{SU}(n)$](the-coefficient-across-su-n-a-table-at-seven-group-ranks.html) is the particular-cases page, with the seven ranks of the corpus's own family.

**What the section does not do.** It does not derive the formula from $\mathbb{B}$: no step below uses a biquaternion identity, and the honest statement is that dimensional regularisation is a four-dimensional-limit construction the algebra does not host. It does not compute two-loop coefficients beyond the one that matters for scheme independence. It does not treat a product group in the body: that is one article, near the end, and the corpus's phase is one simple factor, so nothing in the model depends on it. And it does not replace [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html), which treats the *flow* — fixed points, the Wilsonian shell, the two-sector question — while this section treats the *coefficient* of that flow.

## The Four Inputs

**What a group can contribute.** A gauge theory built on a group $G$ with matter in representations $R_i$ contributes to $b_0$ through exactly four numbers:

| input | definition | what it counts |
| --- | --- | --- |
| $C_A$ | $f_{acd}f_{bcd}=C_A\delta_{ab}$ | the gauge field's own charge: the adjoint Casimir |
| $T_R$ | $\operatorname{tr}(t_at_b)=T_R\delta_{ab}$ | the index of one matter multiplet, in the normalisation the generators are written in |
| $N_f$ | counted | how many Dirac fermions carry that index |
| $T_Sn_s$ | $\sum_{\text{real scalars}}T(R_i)$ | the same index, summed over the real scalar fields |

**The normalisation is a convention and the coefficient is not.** $T_R$ depends on how the generators are normalised: rescaling $t_a\to\lambda t_a$ rescales $T_R$ and $C_A$ by $\lambda^{2}$ and changes the *numbers* while leaving $\beta_g$ unchanged, because $g$ rescales oppositely. The corpus's convention is the standard one, $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ for the fundamental of $\mathrm{SU}(N)$, and under it

$$
C_A=N,\qquad T_R=\tfrac12,\qquad C_F=\frac{N^{2}-1}{2N},\qquad T(\text{adjoint})=C_A=N .
$$

The last of these four is not an independent fact and is the reason the scalar term is a Casimir in disguise; [the group-theory article](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html) derives it.

**Two ways of writing the same fermion term.** A Dirac fermion is two Weyl fields, so

$$
\frac{4}{3}T_{R}N_{f}=\frac{2}{3}\sum_{\text{Weyl fields}}T(R),
$$

and the second form is the one that survives every content: it counts Weyl fields, which is what a model actually lists. The two agree at $N_f$ Dirac fields by construction, and they disagree by a factor of two the moment a reader forgets that a Weyl field is half a Dirac field. [The fermion and scalar loop article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) is where the factor is fixed once and used everywhere after.

**What a dimension contributes, which is nothing.** The dimension of a representation enters $b_0$ only through the index-dimension identity $T(R)\dim(\text{adjoint})=C_2(R)\dim R$, and never on its own. A fifteen-dimensional adjoint of $\mathrm{SU}(4)$ contributes $T=C_A=4$, not fifteen; a three-dimensional adjoint of $\mathrm{SU}(2)$ contributes $2$, not three. This is the single most common error in a first pass at the formula, and it is the error the corpus's own counting convention was corrected for: the dimension counts degrees of freedom, the index counts the coefficient, and the two numbers are different numbers.

## The Three Contributions, Named and Not Yet Computed

**The coefficient is a sum of three terms, one per spin.** Written as a table,

| sector | spin content | contribution to $b_0$ | in units of |
| --- | --- | --- | --- |
| gauge and ghost | one vector and one complex adjoint scalar of an anticommuting field | $+\dfrac{11}{3}$ | $C_A$ |
| fermion | $\tfrac12$ | $-\dfrac{4}{3}$ | $T_RN_f$ |
| scalar | $0$, real | $-\dfrac{1}{6}$ | $T_Sn_s$ |

That is the whole of the one-loop coefficient, and every table in the literature is a rearrangement of these three rows.

**Why the gauge row is not the gluon's row alone.** The ghost is a complex adjoint scalar built from an anticommuting field, and it contributes with the sign of *neither* a scalar nor a fermion but the sign of the product of the two minus signs: it adds to the gluon's antiscreening instead of screening. A reader who omits the ghost, or who includes it with a scalar's sign, does not get a slightly different $\frac{11}{3}$ — the value is wrong and the sign of the answer can be wrong with it. [The vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html) does the sign explicitly.

**How the row is split inside itself is not physics.** The three rows above are the physical decomposition, because they follow the spins. The finer split — how much of the $\frac{11}{3}C_A$ belongs to the three-gluon loop, to the four-gluon seagull, and to the ghost — is gauge- and bookkeeping-dependent: different intermediate reorganisations of the same diagrams attribute different amounts, and only the sum is invariant. The same is true of the transverse self-energy, whose Feynman-gauge coefficient is $\frac53C_A$ for the gauge-plus-ghost sector against the $\frac{11}{3}C_A$ of the coefficient; the difference $2C_A$ is supplied by the vertex and the field strength, as [the counterterm article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) derives. Nothing below uses a finer split as evidence, and every check in [the assembly article](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) tests a sum.

**Why these three coefficients and not others.** Each is fixed by the spin and by gauge invariance, in the following sense: the divergent part of a one-loop diagram with an external gauge field is constrained by the Ward–Slavnov–Taylor identity to be transverse, so only the coefficient of $(p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath})$ survives, and that coefficient is a pure number times the index. There is no freedom left in it. A reader who wants the derivation of the numbers rather than their names reads the next four articles; a reader who wants the physics of the sign reads the next section.

## The Scheme, and Why This One

**The scheme is not a detail.** The coefficients $\frac{11}{3}$, $-\frac43$, $-\frac16$ are the values in dimensional regularisation with modified minimal subtraction. In a cutoff scheme the same physics appears with different finite parts, different coefficients at two loops, and the same $b_0$ — but the *intermediate* steps differ, and a computation that mixes schemes produces a number that is neither.

**Why dimensional regularisation and not a cutoff.** Three reasons, in order of weight.

1. **It preserves the gauge symmetry.** A sharp momentum cutoff breaks the symmetry that makes the Ward–Slavnov–Taylor identity true, and the identity is what makes the transverse projection — and therefore the coefficient — well defined. A cutoff scheme reproduces $b_0$ only after a finite redefinition that restores the identity, which is a step the calculation then has to do explicitly.
2. **It makes the pole the whole answer.** In $d=4-2\epsilon$ the divergence is a single pole $\frac{1}{\bar\epsilon}=\frac{1}{\epsilon}-\gamma_{E}+\ln4\pi$, and the coefficient of the pole is the coefficient of the beta function with no admixture of finite terms. The $\overline{\mathrm{MS}}$ subtraction removes the $\gamma_E$ and $\ln4\pi$ with the pole, so that the surviving constants are the same in every theory.
3. **It keeps the massless limit meaningful.** A cutoff makes a massless theory's divergences depend on the ratio of the cutoff to the external momentum in a way that a massive theory's do not; dimensional regularisation sets scaleless integrals to zero and removes that dependence.

**The price, stated plainly.** Dimensional regularisation is not a four-dimensional object. It continues the dimension of the loop momentum, and the algebra $\mathbb{B}$ is four-dimensional with a fixed frame; the regulator is therefore outside the framework, exactly as [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) says. This section uses it because the alternative is not a scheme but a different set of coefficients, and the corpus's readers are owed the numbers the literature quotes.

**What $\overline{\mathrm{MS}}$ does and does not fix.** It fixes the finite constants that accompany the pole. It does not fix the definition of the coupling at a scale, which is why a matching value must always be imported: $b_0$ tells you how $\alpha$ moves, never where it starts. [The primordial coupling article](the-primordial-coupling.html) is the corpus's worked instance of that division of labour, and it is the reason every running article in the corpus carries one imported number.

## The Sign, Which Is the Physics

**Positive $b_0$ is asymptotic freedom.** The solution of the one-loop equation is

$$
\frac{1}{\alpha(\mu)}=\frac{1}{\alpha(\mu_{0})}+\frac{b_{0}}{2\pi}\ln\frac{\mu}{\mu_{0}},
$$

so $b_0>0$ makes the coupling fall as the scale rises and $b_0<0$ makes it grow. That is the whole content of asymptotic freedom at this order: a sign, and a line.

**What the sign is made of.** The gauge term $\frac{11}{3}C_A$ is positive and grows with the size of the adjoint; the matter terms are negative and grow with the amount of matter. A theory is asymptotically free when

$$
\frac{11}{3}C_{A}>\frac{4}{3}T_{R}N_{f}+\frac{1}{6}T_{S}n_{s},
$$

which for $\mathrm{SU}(N)$ with $N_f$ fundamentals and one adjoint scalar reads $N_f<15.75$ at $N=3$ and $N_f<21$ at $N=4$. The corpus's phase has four at $N=4$: a margin of five.

**Why the gauge term wins, in one sentence.** A gauge field couples to itself with strength $C_A$ while matter couples to it with the index $T_R$, and the adjoint index exceeds the fundamental's by the factor $2N$; the antiscreening therefore beats the screening unless the matter content is enormous.

**The failure mode, stated.** $b_0<0$ is not a breakdown of the formula, it is the formula reporting a Landau pole: the coupling grows, the one-loop line crosses infinity at a finite scale, and the truncation has already failed before that scale is reached. [The asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) treats the case where the line is used below its own pole.

## What the Formula Decides and What It Does Not

**Decides.** The sign of the running, given the content. The slope of $1/\alpha$ against $\ln\mu$, given the content and the normalisation. The existence and location of a one-loop Landau pole, given a starting value. The number of flavours at which asymptotic freedom is lost in a given group.

**Does not decide.** Where the coupling starts: that is a measurement or a matching condition, and in this corpus it is an import. What happens at two loops: the coefficient $b_1$ is the next article's subject, and it is scheme-independent too, but the truncation error is not. Whether the theory confines: confinement is a statement about the infrared, and $b_0>0$ is a statement about the ultraviolet; [the confinement articles](confinement-and-the-loss-of-partonic-information-in-biquaternionic-form.html) are where that gap is treated. Whether the coupling is small at a given scale: $b_0>0$ says it falls, not that it has fallen far enough to justify the truncation, and the two statements are different.

**The one-line summary of the section.** A gauge theory's one-loop coefficient is four inputs and three universal coefficients; the corpus's $\frac{34}{3}$ is those seven numbers multiplied out.

## Checks

1. **The formula's shape.** Three terms: one per spin, each a coefficient times an index. No term depends on the representation's dimension, on the rank, or on the group's name.
2. **The gauge term's normalisation.** For $\mathrm{SU}(N)$ with no matter, $b_0=\frac{11}{3}N$: $22/3$ at $N=2$, $11$ at $N=3$, $44/3$ at $N=4$.
3. **The fermion term's factor.** Four Dirac in the quartet give $-\frac43\cdot\frac12\cdot4=-\frac83$, and eight Weyl fields give $-\frac23\cdot8\cdot\frac12=-\frac83$: the same number by both routes.
4. **The scalar term's identity.** $T(\text{adjoint})=C_A=4$ at $\mathrm{SU}(4)$, so one Hermitian $4\times4$ gives $-\frac16\cdot4=-\frac23$ and not $-\frac16\cdot16$.
5. **The sum at the corpus's content.** $\frac{44}{3}-\frac83-\frac23=\frac{34}{3}=11.333$, positive, and the coupling falls.
6. **One line across four theories.** QCD's $11-\frac23N_f$ is the $\mathrm{SU}(3)$ row, the Standard Model's $\frac{19}{6}$ is the $\mathrm{SU}(2)$ row with its Higgs, super-Yang–Mills's $3C_A$ is the adjoint-fermion row, and the primordial $\frac{34}{3}$ is the $\mathrm{SU}(4)$ row: four theories, one formula, seven checks in [the assembly article](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html).

## Summary

The one-loop coefficient of any non-Abelian gauge theory is $b_0=\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$ in dimensional regularisation with $\overline{\mathrm{MS}}$. The three coefficients are properties of the three spins; the four inputs are properties of the group and its content; nothing else enters.

The framework is imported and the coefficients are not. Dimensional regularisation with $\overline{\mathrm{MS}}$ is a construction the algebra $\mathbb{B}$ does not host, and the group theory is standard; the section says both before it says anything else. What the section adds is the derivation: $\frac43$ and $\frac16$ from two written-out integrals, $\frac{11}{3}$ from an exact theorem minus a computed term, all three cross-checked against $\frac53C_A$ in the ordinary quantisation and $\frac{11}{3}C_A$ in the background field. Fourteen articles, three numbers, six independent determinations.

The arc, in one sentence: the object and its residue; the four inputs; the gauge sector's one function; the matter sector's counting; then the five derivation articles — the projection, the two integrals, the exact theorem, the background field — and then the four checks, ending with the table at seven ranks in which the corpus's $\frac{34}{3}$ is one spacing of a family.

**What the number is for.** The section that follows, *What the Coefficient Is For*, takes the coefficient as established and reads it at six jobs: the symbols in the formula, the sign and the limits of what it licenses, the integrated line and its single measurement, the trace anomaly, the pole and the phase's non-confinement, and the content meter beside the truncation. None of them re-derives $b_0$; all of them use it.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_0$ | the one-loop coefficient, $\beta_g=-g^3b_0/16\pi^2$ |
| $C_A$ | the adjoint Casimir, $f_{acd}f_{bcd}=C_A\delta_{ab}$; equals $N$ at $\mathrm{SU}(N)$ |
| $T_R$ | the matter index, $\operatorname{tr}(t_at_b)=T_R\delta_{ab}$; $\tfrac12$ for the fundamental |
| $N_f$ | the number of Dirac fermions carrying $T_R$ |
| $T_Sn_s$ | $\sum_{\text{real scalars}}T(R_i)$ |
| $\bar\epsilon$ | $\epsilon^{-1}-\gamma_E+\ln4\pi$, the $\overline{\mathrm{MS}}$ pole |
| $\mu$ | the renormalisation scale |

## Further Reading

- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). What a beta function is, and why the pole is the whole answer.
- [The Group Theory the Coefficient Needs](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). The four inputs, the one identity, and the values at seven ranks.
- [The Vacuum Polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html). Transversality, and the gauge and ghost loops.
- [The Fermion and Scalar Loops](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html). Weyl, Dirac, Majorana, and the counting of states.
- [The Gluon and Ghost Loops](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html). The transverse projection, and the ghost's $\frac16C_A$ computed.
- [The Fermion Loop](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html). The $\frac43$ written out: trace, projector, parameter integral.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). The $\frac16$ written out, and the quarter against a fermion.
- [The Gauge Coefficient from NSVZ](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html). The $\frac{11}{3}$ from an exact theorem, and the $\mathcal{N}=2$ check.
- [The Background Field](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html). Why one self-energy suffices there, and what the $2C_A$ gap is.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The sum, and seven contents whose answers are known.
- [Several Factors](several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html). One coefficient per group, and none between.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). What survives at two loops.
- [The Coefficient Across $\mathrm{SU}(n)$](the-coefficient-across-su-n-a-table-at-seven-group-ranks.html). The table at seven ranks.
- [The Symbols in the Running](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html). What $g$ and $\mu$ are, where $16\pi^{2}$ comes from, and the bare coupling that never runs.
- [The Primordial Coupling](the-primordial-coupling.html). The evaluation at the corpus's own content.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html). The flow this coefficient belongs to.
