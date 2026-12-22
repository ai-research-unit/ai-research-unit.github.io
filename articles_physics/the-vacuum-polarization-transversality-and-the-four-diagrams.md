# __The Vacuum Polarization: Transversality and the Four Diagrams__

----> <a href="../articles_physics_simplified/the-vacuum-polarization-transversality-and-the-four-diagrams_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The one-loop correction to the gauge field's two-point function looks like a tensor with every structure the momenta and the metric allow; gauge invariance reduces it to one number, and the number is what the coefficient is made of. This article states the reduction, lists the four diagrams that produce the number, computes the gauge and ghost sectors, and shows that the ghost's sign is the one place a reader is likely to lose the $\frac{11}{3}$.

**The standing.** Standard theory in the corpus's notation. The only framework content is the notation itself and the statement that this computation, being a dimensional-regularisation computation, is not an object of the algebra — [the counterterm article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html)'s scheme paragraph applies here without change.

**What is computed and what is quoted.** The transversality theorem is derived. The gauge-plus-ghost coefficient is computed in the Feynman gauge and quoted as one number, $-\frac53C_A$ in the normalisation $\Sigma_{\imath\jmath}=\frac{g^{2}}{16\pi^{2}}\delta_{ab}(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath})\pi/\bar\epsilon$. The matter diagrams are [the next article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html)'s, and the assembly is [the one after](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html)'s. What this article refuses to do is attribute a definite fraction of the $\frac{11}{3}$ to the three-gluon loop, a definite fraction to the seagull, and a definite fraction to the ghost: those attributions move under a change of gauge and under a change of intermediate bookkeeping, and only the sum is invariant.

## The Object

**The two-point function.** Write the gauge field's one-loop self-energy as $\Sigma_{\imath\jmath,ab}(q)$, the sum of the one-particle-irreducible diagrams with two external gauge legs, external momentum $q$, and colour indices $a,b$. The full propagator is the inverse of the tree-level operator plus this correction, so the correction's divergent part is what a field-strength counterterm must cancel.

**The structures available.** Lorentz invariance and the conservation of the external current allow only two tensors built from $q$ and the metric, $q_{\imath}q_{\jmath}$ and $q^{2}\delta_{\imath\jmath}$; colour invariance allows only $\delta_{ab}$ for a simple group, since the only invariant two-index tensor is the Killing form. Hence

$$
\Sigma_{\imath\jmath,ab}(q)=\delta_{ab}\left[\left(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}\right)\Sigma(q^{2})+q_{\imath}q_{\jmath}\,\Sigma_{\mathrm{long}}(q^{2})\right],
$$

with two scalar functions, not eleven.

**Gauge invariance fixes the second.** The Slavnov–Taylor identity — the Ward identity of the gauge symmetry, in the form that survives the gauge fixing — states

$$
q_{\imath}\Sigma_{\imath\jmath,ab}(q)=0 ,
$$

and applying $q_{\imath}$ to the decomposition gives $q_{\jmath}q^{2}\Sigma_{\mathrm{long}}=0$, so $\Sigma_{\mathrm{long}}=0$ for $q^{2}\neq0$. The whole one-loop self-energy is therefore one function of one variable:

$$
\boxed{\;\Sigma_{\imath\jmath,ab}(q)=\delta_{ab}\left(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}\right)\Sigma(q^{2})\;}
$$

**What transversality means physically.** A term proportional to $q_{\imath}q_{\jmath}$ in the self-energy is, after the propagator is resummed, a shift of the gauge field's mass: the gauge field would acquire a mass term of the form $\frac12m^{2}A^{2}$ with $m^{2}\propto\Sigma_{\mathrm{long}}(0)$. Transversality is the statement that the mass stays zero, and it is not automatic: it is a consequence of the symmetry, and a regulator that breaks the symmetry breaks it. That is the sharpest reason [the counterterm article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) uses dimensional regularisation, and the sharpest reason a cutoff computation of this diagram has to restore the identity by hand before it can quote a coefficient.

**Why the divergence does not depend on the external momentum.** The pole is a property of the loop integral's ultraviolet region, where $k\gg q$; in that region the integrand is the same for every $q$, so the residue is $q$-independent and multiplies the transverse tensor. That is why one number, and not a function, is what a counterterm needs.

## The Four Diagrams

**The list.** At one loop the gauge two-point function is the sum of four diagrams, grouped by what runs in the loop:

| diagram | loop content | group weight | computed |
| --- | --- | --- | --- |
| three-gluon | one gauge field, two three-point vertices | $C_A$ | here, as part of a sum |
| seagull | one gauge field, one four-point vertex | $C_A$ | here, as part of a sum |
| ghost | the Faddeev–Popov field, two ghost–gauge vertices | $C_A$ | here, as part of a sum |
| matter | fermion or scalar, two gauge vertices | $T_R$ | [the next article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) |

Three carry $C_A$ and one carries the matter index. That split is the origin of the formula's shape: the gauge sector's contribution is proportional to the adjoint's Casimir, the matter sector's to the index of whatever it is that runs.

**Why a four-point vertex appears in a two-point function.** The seagull has one vertex and one loop: both external legs and both loop legs meet at a single point. It exists because the gauge field's self-interaction includes a four-point term, and it is *required*: the Ward identity that makes the sum transverse is an identity between the three-point vertex, the propagator and the four-point vertex, and dropping the seagull breaks it. A computation that keeps only the three-gluon loop gets a non-transverse result and, if it projects naively, a wrong coefficient.

**What the seagull is in dimensional regularisation.** The seagull's loop integral is $\propto\int d^{d}k/k^{2}$ with no mass and no external momentum in the denominator: a scaleless integral, which dimensional regularisation sets to zero. Its contribution is therefore *zero* in this scheme, and the transversality of the remaining sum is automatic. This is a feature of the scheme and not of the physics: in a cutoff the same diagram is nonzero, its value is proportional to the cutoff squared, and it cancels a non-transverse piece of the three-gluon loop proportional to the same power. A reader who takes the vanishing as evidence that the diagram does not matter will be surprised by every cutoff computation in the literature.

**The three-gluon loop, in one paragraph.** Its numerator is built from two three-gluon vertices, each a sum of three momentum-and-index terms; the Dirac-like algebra is replaced by the colour algebra $\propto C_A\delta_{ab}$; and the integral reduces, after Feynman parametrisation and the $d$-dimensional momentum shift, to the standard scalar integrals $\int d^{d}k/(k^{2})^{n}((k+q)^{2})^{m}$. Only the $n=m=1$ integral diverges at $d=4$, and its pole is $\frac{1}{\bar\epsilon}$ times a rational number. The rational number is what the computation produces; the pole is what survives.

**The ghost loop, and the one sign that matters.** The Faddeev–Popov field is a complex scalar in the adjoint — two real components per generator, thirty real components at $\mathrm{SU}(4)$ — but it is *anticommuting*. Two facts about its loop therefore have to be kept apart:

- **complex**: a complex scalar's loop is the loop of two real scalars, so a complex adjoint scalar contributes $-\frac13C_A$ to the coefficient, twice the $-\frac16C_A$ of a real adjoint;
- **anticommuting**: a closed loop of a fermionic field carries an extra minus relative to a bosonic one, the same minus that makes a fermion loop screen;
- **one momentum**: the ghost-gluon vertex is $gf_{ab}k_{\imath}$ — *one* power of momentum, where a scalar's $ig(2k+q)_{\imath}$ carries the sum of the two momenta at the vertex — and the projected coefficient is therefore half a scalar's.

The product of the three is $(+2)\times(-1)\times(\frac12)=-1$: the ghost contributes $+\frac16C_A$ where a *real* adjoint scalar contributes $-\frac16C_A$, and $+\frac16$ against a complex adjoint scalar's $-\frac13$. It therefore adds to the antiscreening instead of screening, at half a scalar's rate. In the coefficient this is the statement that the ghost enters with the gluon's sign and half a scalar's size: an attribution that gives the ghost $+\frac16C_A$ and the gauge side the remaining $\frac{21}{6}C_A$ — of which $\frac32$ is the three-gluon loop and $2$ the vertex and field strength — is the conventional one, and like every other split of the $\frac{11}{3}$ it is a bookkeeping choice rather than a measurement. The sign and the total are the physics; the split is not. A reader who drops the ghost's minus and keeps its size — "a scalar, so it screens, at half strength" — obtains $\frac{10}{3}C_A$ in place of $\frac{11}{3}C_A$, and pure Yang–Mills fails its own check at $\mathrm{SU}(3)$: $10$ in place of $11$. A reader who also forgets the half, treating the ghost as a full complex adjoint scalar, obtains $\frac{19}{6}C_A$ and $9.5$.

**The general rule behind the two facts.** A closed loop contributes $(-1)^{2s}$ times the trace over the field's components, where $s$ is the spin: $+1$ for a scalar, $+1$ for a vector after the physical polarisations are counted, and $-1$ for a spinor. The ghost is a scalar with spinor statistics — the Faddeev–Popov determinant is a determinant, which is a fermionic object — and that mismatch is exactly what the two bullets above record. It is also why the corpus's census does not count the ghost at all: the thirty of the connections are the gauge field's two polarisations per generator, and the ghost's thirty real components are a bookkeeping device that leaves no on-shell state. [The content article](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html) states the same exclusion from the census's side.

## The Gauge Sector's Number

**The result.** In the Feynman gauge, with $\pi$ defined by $Z_{3}=1-\pi a$ and $a=\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}$,

$$
\pi_{\text{gauge+ghost}}=-\frac{5}{3}C_{A} .
$$

The sign is the physics: a negative $\pi$ means the gauge sector makes the coupling fall, which is antiscreening. The magnitude is what three diagrams and a symmetry produce between them.

**Where the $-\frac53$ sits relative to the coefficient.** [The counterterm article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) derived $b_{0}=2C_{A}-\pi$, so the gauge sector's contribution to the coefficient is

$$
2C_{A}-\left(-\frac{5}{3}C_{A}\right)=\frac{11}{3}C_{A} ,
$$

which is the gauge row of [the hub's table](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The $2C_A$ is not part of the self-energy: it is the vertex's and the field strength's share, and this article's number is deliberately the smaller one.

**Why the split inside $-\frac53$ is not quoted.** Write $\pi_{\text{gauge+ghost}}=\pi_{3g}+\pi_{\text{seagull}}+\pi_{\text{ghost}}$. In dimensional regularisation $\pi_{\text{seagull}}=0$; in a cutoff it is nonzero and cancels against $\pi_{3g}$'s non-transverse part; in the background-field gauge the attribution changes again, because there the external leg's wavefunction is renormalised by a different combination. Three schemes, three splits, one sum. A numerical split would therefore be a statement about a scheme presented as a statement about the theory, and this article does not make it.

**The gauge parameter.** $Z_{3}$ depends on the gauge parameter $\xi$: the transverse self-energy in a general $R_\xi$ gauge carries a $\xi$-dependent piece. The beta function does not, because the vertex and ghost constants carry the opposite dependence and $b_{0}=2C_{A}-\pi$ is a sum of two $\xi$-dependent quantities whose dependence cancels. This is the reason the corpus quotes $b_0$ and never a self-energy: the first is a physical number, the second is a scheme's intermediate.

## What the Reduction Buys

**One number instead of many.** Four Lorentz structures, each with its own momentum dependence, would be four functions of $q^{2}$; transversality and simplicity leave one. The reduction is the reason a one-loop coefficient can be computed, quoted and reused rather than recomputed for each model.

**One check that costs nothing.** Because the transverse projection is the identity's consequence, any candidate coefficient can be tested by asking whether the associated self-energy is transverse. A computation that fails transversality has made an algebra error or dropped the seagull, and the test catches it without a second diagram.

**One warning that matters for the corpus.** The number this article quotes is $-\frac53C_A$ and the number the corpus's coefficient needs is $+\frac{11}{3}C_A$; both are right, and a reader who conflates them will think the corpus's $\frac{34}{3}$ is off by a factor. The next two articles are the ones that put them together.

## Checks

1. **The tensor count.** Two Lorentz structures, one colour structure, and transversality kills one Lorentz structure: one function.
2. **The Ward identity.** $q_{\imath}(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath})=q_{\jmath}q^{2}-q^{2}q_{\jmath}=0$: the transverse tensor is annihilated identically, so the surviving term is the one the identity permits.
3. **The ghost's sign.** A complex anticommuting loop has one minus; it adds to antiscreening, and giving it a scalar's sign instead gives $3C_A$ — $9$ at $\mathrm{SU}(3)$ — in place of $\frac{11}{3}C_A$ — $11$: a check that fails loudly.
4. **The gauge coefficient.** $\pi_{\text{gauge+ghost}}=-\frac53C_A$; $b_{0}=2C_A-\pi=\frac{11}{3}C_A$ at $C_A=3$ gives $11$.
5. **The seagull.** Scaleless in dimensional regularisation, nonzero in a cutoff, required by the Ward identity in both: the three statements are consistent and the article states them separately.
6. **The matter's absence.** $\pi$ as quoted contains no $T_R$: the matter diagrams are the next article's, and the corpus's check that they are missing is that the QED limit of this article's number is zero.

## Summary

The gauge field's one-loop self-energy is one function of one variable, because gauge invariance forbids the longitudinal part and simplicity forbids a second colour structure. The function is a sum of four diagrams; three carry $C_A$ and one carries the matter index; and the gauge-plus-ghost sum is $-\frac53C_A$ in the Feynman gauge, with the ghost's anticommuting sign making it add rather than subtract.

The self-energy's $-\frac53C_A$ and the coefficient's $+\frac{11}{3}C_A$ differ by $2C_A$, which the vertex and the field strength supply. That difference is the article's most useful sentence: it is why a self-energy is not a beta function, why QED's is, and why the corpus's $\frac{34}{3}$ is not off by a factor of two.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{\imath\jmath,ab}(q)$ | the one-loop gauge self-energy |
| $\Sigma(q^{2})$ | its single transverse function |
| $\pi$ | the coefficient of $1/\bar\epsilon$ in $\Sigma$, in units of $\frac{g^{2}}{16\pi^{2}}$; $Z_3=1-\pi a$ |
| $\pi_{3g},\pi_{\text{seagull}},\pi_{\text{ghost}}$ | the three gauge-sector pieces, scheme-dependent individually |
| $\xi$ | the gauge parameter of $R_\xi$; $\xi=1$ is Feynman gauge |
| $C_A$ | the adjoint Casimir, the weight of all three gauge-sector diagrams |

## Further Reading

- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). $b_0=-2$ and $b_0=2C_A-\pi$.
- [The Fermion and Scalar Loops](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html). The fourth diagram.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The sum, and the checks it must pass.
- [The Yang–Mills Path Integral and the Faddeev–Popov Procedure](the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html). Where the ghost field comes from.
- [The Schwinger–Dyson Equations and the Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html). The identity used here, in general form.
