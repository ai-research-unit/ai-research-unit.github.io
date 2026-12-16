# __The Beta Function as the Residue of a Counterterm: Scheme Dependence and the Running Coupling__


----> <a href="../articles_physics_simplified/the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A beta function is not a separate object computed beside a theory; it is the statement that the bare coupling is scale-independent. One line of algebra turns that statement into a derivative, and the derivative is fixed by a single residue — the coefficient of a pole in $d=4-2\epsilon$. This article performs that line, states what the residue is, and derives the two relations the rest of the section uses: $b_0=-2c$ between the beta function and the coupling's counterterm, and $b_0=2C_A-\pi$ between the beta function and the transverse vacuum polarisation.

**The standing.** Standard field theory in the corpus's notation; dimensional regularisation with $\overline{\mathrm{MS}}$. Nothing here is a framework result, and nothing here is new. It is written out because the corpus's running articles quote the line and never show where the line comes from.

**Why the pole and nothing else.** The renormalised coupling is defined by subtracting a divergence, and the divergence in $d=4-2\epsilon$ is a simple pole. The finite part of the two-point function depends on masses, on external momenta, and on the subtraction convention, and none of those may enter a statement about the scale. The residue does not: it is a pure number times the group's index. That is the whole reason a beta function is computable once and reused everywhere.

## The Bare Coupling and the One Identity

**The definitions.** In $d=4-2\epsilon$ the gauge coupling carries engineering dimension $\epsilon$, so the bare and renormalised couplings are related by a factor of the scale:

$$
g_{0}=\mu^{\epsilon}Z_{g}\,g,
\qquad
Z_{g}=1+c\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}+O(g^{4}),
\qquad
\frac{1}{\bar\epsilon}\equiv\frac{1}{\epsilon}-\gamma_{E}+\ln4\pi .
$$

The constant $c$ is what a one-loop computation produces; everything in this article is the map from $c$ to $b_0$ and from a loop diagram to $c$.

**The identity.** The bare coupling does not know about $\mu$, so

$$
0=\mu\frac{d}{d\mu}g_{0}=\mu^{\epsilon}\left[\epsilon Z_{g}g+\beta_{g}\left(Z_{g}+g\,\partial_{g}Z_{g}\right)\right],
\qquad
\beta_{g}\equiv\mu\frac{dg}{d\mu},
$$

and therefore

$$
\beta_{g}=-\epsilon g\,\frac{Z_{g}}{Z_{g}+g\,\partial_{g}Z_{g}} .
$$

**The expansion, done once.** With $Z_{g}=1+ca$ and $a\equiv\frac{g^{2}}{16\pi^{2}\bar\epsilon}$, one has $g\,\partial_{g}Z_{g}=2ca$, so

$$
\beta_{g}=-\epsilon g\,\frac{1+ca}{1+3ca}
=-\epsilon g\left(1-2ca\right)+O(a^{2})
=-\epsilon g+\frac{2c\,g^{3}}{16\pi^{2}}+O(g^{5}),
$$

where the last step uses $\epsilon\,a\to\frac{g^{2}}{16\pi^{2}}$ as $\epsilon\to0$, since $\epsilon/\bar\epsilon\to1$. Comparing with the definition

$$
\beta_{g}=-\epsilon g-\frac{g^{3}}{16\pi^{2}}b_{0}+O(g^{5})
$$

gives the first relation of the article:

$$
\boxed{\;b_{0}=-2c\;}
$$

**What the factor of two is.** It is not a convention and it is not a symmetry factor. It is the difference between the residue of the coupling's counterterm and the residue of the *field's* counterterm: the coupling sits at a vertex with three fields, and the field strength's square root contributes half of the coupling's exponent. A reader who drops it gets every coefficient wrong by a factor of two, which is the most common arithmetic failure in this subject and the reason [the fermion-counting article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) insists on the same factor in the matter sector.

**The QED calibration.** Quantum electrodynamics is the case where every constant is independently known, so it is the place to fix the sign conventions. Write the residue of the gauge field's constant as $\pi$, so that $Z_{3}=1-\pi a$; the Ward identity gives $Z_{1}=Z_{2}$, hence $Z_{g}=Z_{3}^{-1/2}=1+\frac12\pi a$ and $c=+\frac12\pi$. One Dirac fermion of unit charge has $\pi=+\frac43$, so

$$
c=+\tfrac23,\qquad b_{0}=-2c=-\tfrac43 ,
$$

which is right: QED's coupling grows in the infrared, and $b_0<0$ is what that means. The chain is worth stating as a rule, because it fixes every sign that follows:

$$
Z_{3}=1-\pi a,\qquad c=+\tfrac12\pi,\qquad b_{0}=-\pi .
$$

The rule is checked in the opposite direction immediately below: the same $\pi$ with the non-Abelian vertex contribution added gives $b_0=2C_A-\pi$, and at $C_A=3$, $N_f=0$ that is $6+5=11$.

## The Transverse Coefficient, and the Second Relation

**What $\pi$ is.** The one-loop two-point function of the gauge field, after the Slavnov–Taylor identity has removed everything but the transverse part, is a single number times the transverse projector:

$$
\Pi_{\imath\jmath,ab}(q)=\frac{g^{2}}{16\pi^{2}}\,\delta_{ab}\left(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}\right)\pi\,\frac{1}{\bar\epsilon},
\qquad
Z_{3}=1-\pi a .
$$

Transversality is [the vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html)'s subject; here it is only the statement that $\pi$ is a number.

**The relation.** With $Z_{g}=Z_{1}Z_{2}^{-1}Z_{3}^{-1/2}$ written as $1+(\delta_{1}-\delta_{2})a+\frac12\pi a$ and $b_{0}=-2c$,

$$
b_{0}=2C_{A}-\pi ,
$$

where the $2C_{A}$ is the net effect of the vertex and fermion-field constants. In the Feynman gauge, where the transverse coefficient is

$$
\pi=-\frac53 C_{A}+\frac43 T_{R}N_{f}+\frac16 T_{S}n_{s},
$$

the relation gives

$$
b_{0}=2C_{A}-\pi=\left(2+\frac53\right)C_{A}-\frac43T_{R}N_{f}-\frac16T_{S}n_{s}
=\frac{11}{3}C_{A}-\frac43T_{R}N_{f}-\frac16T_{S}n_{s},
$$

which is [the hub article](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html)'s formula. The decomposition is worth reading twice: **the self-energy knows $\frac53C_A$ and the beta function knows $\frac{11}{3}C_A$, and the difference $2C_A$ is supplied by the vertex and the field strength**, not by any further loop.

**What the relation buys.** It says precisely where a reader may and may not stop. A self-energy computation alone is not a beta function in a non-Abelian theory; in QED it is, because $Z_{1}=Z_{2}$ makes the vertex and field constants cancel. That is the technical content of the sentence "the ghost and the vertex matter" and it is the reason [the vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html) computes $\pi$ and [the assembly article](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) tests $b_0$.

## Scheme: What the Subtraction Buys and What It Does Not

**The three subtractions.** Dimensional regularisation produces $\frac{1}{\epsilon}$, $\gamma_{E}$ and $\ln4\pi$ together. Minimal subtraction removes the pole and leaves $\gamma_{E}$ and $\ln4\pi$; modified minimal subtraction removes all three, and it is the corpus's scheme because it leaves the coefficients free of the two constants that would otherwise depend on the regularisation's bookkeeping. The residue $c$ is the same in both; the finite parts are not.

**What is scheme-independent.** $b_0$ and $b_1$ are the same in every mass-independent scheme, and that is a theorem rather than an accident: a change of scheme $g\to g'=g(1+\kappa g^2+\ldots)$ changes the beta function first at order $g^7$ — not at $g^3$ or $g^5$ — because a redefinition whose first term is $\kappa g^{2}$ shifts each coefficient only once the next one in the series is present. [The second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) states it precisely; here it is the licence for quoting $b_0$ as a physical number.

**What is not.** The two-loop coefficient $b_2$, the value of $\alpha$ at a scale, the location of a Landau pole in a specific scheme, and every threshold correction. A reader who compares a $b_0$ from one source with an $\alpha(M_Z)$ from another is comparing a scheme-independent number with a scheme-dependent one, and the comparison is legitimate only if the second is quoted in the first's scheme.

**The price, restated.** The scheme is a four-dimensional-limit construction: the loop momentum's dimension is continued, and the algebra $\mathbb{B}$ has a fixed four-dimensional frame. [The renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) states this as the framework's regulator gap, and this article does not close it. What it does is make the imported object precise, so that the import can be checked.

## The Line, and Two Numbers

**The line.** Integrating the definition at one loop,

$$
\frac{1}{\alpha(\mu)}=\frac{1}{\alpha(\mu_{0})}+\frac{b_{0}}{2\pi}\ln\frac{\mu}{\mu_{0}},
\qquad
\alpha\equiv\frac{g^{2}}{4\pi},
$$

so the slope of $1/\alpha$ against $\ln\mu$ is $\frac{b_0}{2\pi}$ and nothing else. Deriving it takes one line: $\frac{d}{d\ln\mu}\frac{4\pi}{g^{2}}=-\frac{8\pi}{g^{3}}\beta_{g}=\frac{b_{0}}{2\pi}$.

**Two slopes, checked against the corpus's own numbers.**

| theory | $b_0$ | $b_0/2\pi$ | where the corpus uses it |
| --- | --- | --- | --- |
| primordial $\mathrm{SU}(4)$ | $\frac{34}{3}$ | $\frac{17}{3\pi}=1.8038$ | [the primordial coupling](the-primordial-coupling.html), which quotes $1.804$ |
| QCD at $N_f=5$ | $\frac{23}{3}$ | $\frac{23}{6\pi}=1.2202$ | [the asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html), which quotes $1.220$ |

The agreement to four digits in both rows is the check that the factor of two in $b_0=-2c$ and the factor of $2\pi$ in the slope have not been mislaid between them.

**Where the line ends.** $\beta_g$ has a zero of the one-loop line where $1/\alpha$ vanishes, at $\mu=\mu_{0}\exp(-2\pi/b_{0}\alpha(\mu_{0}))$; below that scale the truncated line is meaningless, not merely inaccurate. [The primordial coupling article](the-primordial-coupling.html) treats the case where that artefact sits inside the phase boundary and [the asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) treats the case where it does not. A Landau pole is a statement about the truncation, and this article's contribution to the discussion is the observation that the truncation is a one-loop truncation from the first line onward.

## Checks

1. **The exponent.** $g_{0}=\mu^{\epsilon}Z_{g}g$ reproduces the classical dimension $[g]=\epsilon$ at $Z_{g}=1$; setting $\epsilon=0$ returns the four-dimensional definition.
2. **The expansion.** $-\epsilon g\frac{1+ca}{1+3ca}=-\epsilon g+2c\,g^{3}/16\pi^{2}+\ldots$: the coefficient $3$ in the denominator is $1+2$, the $1$ from $Z_{g}$ and the $2$ from $g\partial_{g}Z_{g}$; dropping the second gives $\beta_{g}=-\epsilon g$ and no coefficient at all, which is why the check fails loudly.
3. **The QED limit.** $C_{A}=0$, one Dirac of unit charge: $\pi=+\frac43$, $c=+\frac23$, $b_{0}=-\frac43$, and the coupling grows — the observed sign.
4. **The QCD limit.** $C_{A}=3$, $N_{f}=0$: $\pi=-\frac53\cdot3=-5$, $b_{0}=2\cdot3+5=11$.
5. **Scheme independence of the residue.** The pole's coefficient is unchanged by the finite subtraction, which is why $\overline{\mathrm{MS}}$ can be chosen for convenience.
6. **Both slopes.** $17/(3\pi)=1.8038$ and $23/(6\pi)=1.2202$, against the corpus's $1.804$ and $1.220$.

## Summary

A beta function is the $\mu$-independence of the bare coupling written as a differential equation. Its one-loop value is the residue of the coupling's counterterm, $b_0=-2c$, with the factor of two coming from the vertex carrying three fields.

The residue is not the transverse self-energy's coefficient: $b_0=2C_A-\pi$, and the gap of $2C_A$ between the $\frac53C_A$ a self-energy computation returns and the $\frac{11}{3}C_A$ the beta function carries is supplied by the vertex and field-strength constants. In QED the gap closes because the Ward identity makes $Z_1=Z_2$, and that is why QED's beta function can be read off a single diagram while QCD's cannot.

Everything downstream is a line: $1/\alpha$ rises with slope $b_0/2\pi$, its zero is the one-loop Landau pole, and the scheme that makes $b_0$ universal is a four-dimensional-limit construction the algebra does not host.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $g_0$, $g$ | bare and renormalised coupling |
| $Z_g$ | the coupling's renormalisation constant, $1+c\,a$ |
| $Z_1,Z_2,Z_3$ | vertex, fermion-field and gauge-field constants |
| $c$ | the coefficient of $1/\bar\epsilon$ in $Z_g$; $b_0=-2c$ |
| $\pi$ | the coefficient of $1/\bar\epsilon$ in the transverse self-energy; $Z_3=1-\pi a$ |
| $a$ | $\dfrac{g^{2}}{16\pi^{2}}\dfrac{1}{\bar\epsilon}$ |
| $\bar\epsilon$ | $\epsilon^{-1}-\gamma_E+\ln4\pi$ |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The formula this article's $b_0$ fills in.
- [The Group Theory the Coefficient Needs](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). The indices that enter $\pi$.
- [The Vacuum Polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html). Where $\pi$ is computed and transversality derived.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). Scheme independence, precisely.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html). The flow, and the regulator gap this scheme occupies.
