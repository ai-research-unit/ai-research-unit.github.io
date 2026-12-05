# __The Fluid Carries No Colour: Why the Large-$N$ Limit Forgets the Index__

----> <a href="../articles_physics_simplified/the-fluid-carries-no-colour-why-the-large-n-limit-forgets-the-index_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *From the Element to the Fluid Equations* sub-slot of the large-$N$ limit. The fluid
has one density and one velocity. Where did the colour index go?

**The claim.** The limit is taken at fixed $g_s^{2}N$ on singlet observables, so the colour index is summed before
the corner is reached and never appears in its result. The fluid has one density and one velocity and no colour,
which is why the corner cannot be asked a question whose answer depends on the index.

**The answer.**

$$
\boxed{\;
\lambda=g_s^{2}N\ \text{fixed},\quad N\to\infty;
\qquad
\text{fluid}:\ n,\ \mathbf u\ \text{only, no colour index}
\;}
$$

**What this article is not.** It is not a derivation of the large-$N$ limit; the corpus gives the counting in the
$SU(4)$ article. It is not a claim that colour is unphysical; it is a claim that the corner's variables do not
carry it. It is not a claim that the fluid is wrong at $N=3$; it is a claim about what the limit keeps.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The parameters
used are $N=3$, $g_s$ and $\lambda=g_s^{2}N$. The values assumed are $1/N=0.333$ and the colour factors
$C_F=4/3$, $C_A=3$.

## The Order of Operations

The limit has an order, and the order is the whole article.

**The observable.** Take a colour-singlet observable: a meson mass, a decay rate, a total cross section. It is a
colour-neutral number.

**The sum.** Sum over the colour indices inside the observable. For a singlet the sum is a trace, and the trace is a
number independent of the index.

**The limit.** Take $N\to\infty$ at fixed $\lambda=g_s^{2}N$. The summed observable has a finite limit, and the
limit is a function of $\lambda$ and the other parameters.

**Why the order matters.** If the limit were taken before the sum, the index would still be there and the result
would depend on it. The sum removes the index, and the limit then acts on a colourless number.

**Why the coupling is held fixed as $\lambda$ and not as $g_s$.** A planar diagram with $L$ loops and no quark loop
carries $N^{2}(g_s^{2}N)^{L}$. If $N$ grows at fixed $g_s$, the second factor grows without bound and every order
contributes equally; the limit is then a strongly coupled theory with no expansion at all. Holding $\lambda=g_s^{2}N$
fixed makes each loop cost the same $\lambda$ and leaves $N$ as the only large number, so the expansion is in $1/N$
with $\lambda$ as its coupling. That is 't Hooft's observation, and it is the reason the limit exists as a limit
rather than as a divergence.

## Singlet Observables

The corner is defined on singlets, and the restriction is not a technicality.

**What a singlet is.** An operator invariant under the colour group. The meson interpolating operator
$\bar q\gamma^{5}q$ summed over colour is a singlet; a single quark's colour charge is not.

**Why only singlets.** A non-singlet correlator at large $N$ either vanishes or grows with $N$, so its limit is not
a number. The corner has nothing to say about it.

**The example.** The colour-octet potential between a quark and an antiquark is not a singlet observable. Its
large-$N$ limit is not the fluid's potential; the fluid describes the singlet sector.

**The consequence.** The corner's domain is the singlet sector, and the colour index is summed on the way in. That
is why it never appears on the way out. So the corner has no colour charge to conserve and no colour continuity to lose: the current the fluid's continuity equation carries is a singlet current, and a non-singlet conservation law is a question the corner cannot be asked.

**Where $N$ appears as a number rather than an index.** The cleanest example is the ratio of hadronic to muonic
cross sections in electron–positron annihilation, $R=N_c\sum_f Q_f^{2}$. Above the bottom threshold the sum of squared
charges is $11/9$, so $R=11N_c/9$, which is $3.67$ for $N_c=3$ and is measured at that value. The index has become a
multiplicative number, and the number is what the fluid's normalisation absorbs. A reader who wants to know what
"forgetting the index" means in practice can look at $R$: the colour sum is a factor in front of a colourless
function.

## The Fluid's Variables

The fluid has five variables per point, and none of them carries colour.

**The density.** $n$ is a number density, summed over colour. It counts particles, not colours.

**The velocity.** $\mathbf u$ is a flow velocity, a colour singlet by construction.

**The energy density.** $\varepsilon_{\mathrm{den}}$ is a singlet. Every thermodynamic variable is a singlet, because
thermodynamics is defined on colour-averaged states.

**The comparison.** The colour-charge density $n^{a}$ would be a non-singlet variable, and the fluid does not have
it. The fluid's $n$ is the trace part; the adjoint part is not in the description.

**The table.** What the fluid keeps and what it sums.

| quantity | colour structure | in the fluid? |
|---|---|---|
| number density $n$ | singlet | yes |
| velocity $\mathbf u$ | singlet | yes |
| energy density $\varepsilon_{\mathrm{den}}$ | singlet | yes |
| colour charge $n^{a}$ | adjoint | no |
| octet potential | adjoint | no |

**The algebra of the sum.** The order of operations is a statement about traces, and the traces are worth writing once.

**The singlet projector.** A colour-singlet pair is projected by $\delta_{i}^{\ j}\delta_{k}^{\ l}/N$. The $1/N$ is
what makes the projection normalised, and it is the first place the index disappears.

**The quark loop.** A closed quark line contributes $N$ after the trace. The $N$ combines with $g_s^{2}$ to give
$\lambda=g_s^{2}N$, which is the coupling the limit holds fixed.

**The gluon line.** In the double-line notation a gluon is a pair of colour lines, and a planar diagram's colour
factor is $N^{2}$. A non-planar diagram's factor is $N^{0}$.

**The table.** The counting of diagram topologies.

| topology | colour factor | in the limit |
|---|---|---|
| planar, no quark loop | $N^{2}$ | leading |
| planar, one quark loop | $N$ | leading at fixed $\lambda$ |
| non-planar | $N^{0}$ | suppressed by $1/N^{2}$ |

**The reading.** The leading colour factor is a power of $N$ multiplying a function of $\lambda$. The index has
become a power of $N$, which the normalisation absorbs.

**The consequence for the fluid.** The fluid's variables are the leading colour factor's coefficients, and the
coefficients are colourless. The algebra has turned the index into a number.

**The size of what is dropped.** Non-planar diagrams are suppressed by $1/N^{2}$, and the leading correction to a
singlet observable is $1/N$. For $N=3$ that is $33\%$: not a small correction, and the reason the corpus calls the
$1/N$ expansion a warning rather than an error bar. Meson widths scale as $1/N$, so the same $33\%$ appears in the
width-to-mass ratio, which the corpus already quotes at $2.7\times10^{-2}$ for the $Z$ and would quote at order $1/3$
for a large-$N$ meson. The dropped terms are not a formality.

## Questions the Corner Cannot Answer

The corner's silence on the index is a real limitation, and the article should name it.

**The colour distribution.** A question about how colour charge is distributed inside a hadron has no answer in the
fluid. The fluid has summed the index.

**The octet potential.** The potential between a colour-octet pair is not a singlet observable. The fluid's potential
is the singlet one.

**Colour conductivity.** A transport coefficient for colour charge requires the adjoint density, which the fluid
lacks.

**String breaking.** The breaking of the flux tube is a singlet phenomenon, but its description involves the colour
structure of the created pair. The fluid can describe the endpoints, not the colour bookkeeping.

**The honest statement.** The corner answers singlet questions and is silent on the rest. That is not a defect of
the calculation; it is the definition of the limit.

## What the Summing Costs

The index is not lost for free. It reappears at the next order.

**The $1/N$ corrections.** At finite $N$ the summed observables have corrections in $1/N$. Those corrections carry
the index structure that the leading term summed away.

**The example.** The ratio of colour factors $C_F/C_A=4/9$ appears in the $1/N$ corrections, not in the leading
term.

**The reading.** The leading term is colourless; the corrections are where colour lives. The corner's exactness is
the exactness of the leading term, not of the theory.

**The table's moral.** The fluid is a leading-order description, and the colour index is a subleading effect. The
corner forgets the index because the index is $1/N$-suppressed in every singlet observable.

**Where the index comes back.** It comes back wherever the description is coupled to something coloured: a heavy
quark in the fluid, a Wilson loop, a colour-octet source. None of those is a singlet observable, and each is outside
the corner's domain. The index also comes back in the deconfinement transition, where the relevant order parameter is
a colour-singlet Polyakov loop and the colour structure is what makes the transition a transition. The corner's
silence is therefore a statement about its domain, not about the theory: the theory has the index, the fluid has
summed it away.

## The Refusal

The corner refuses three questions.

**It refuses "what is the colour charge density".** The fluid has no such variable, because the limit summed it.

**It refuses "what is the octet potential".** The octet is not a singlet, and the limit is defined on singlets.

**It refuses "the fluid is a full description".** It is the leading term in $1/N$ on singlets. The index returns in
the corrections.

**What remains.** One density, one velocity, one energy density, and a colour index that was summed before the limit
was taken. That is the fluid's content.

**A check the count passes.** Three independent numbers see the same index: the ratio $R=3.67$, the $\pi^0\to\gamma\gamma$
rate, which goes as $N_c^{2}$ through the anomaly, and the $Z$ width's hadronic branching, which counts three
neutrino species and three colours. All three are singlet observables, all three give $N_c=3$, and all three are
computed by summing the index before comparing. That is what the article means by the order of operations being
physics and not bookkeeping: the same sum is performed in three different processes, and it produces the same number
each time.

## What This Article Adds

The corpus derives the fluid equations in the polar-action articles and counts the colours in the $SU(4)$ article.
What is not already there is the statement that the index is summed before the limit, so the fluid's variables carry
no colour, and that the corner is therefore silent on colour-dependent questions. The one thing this article adds is
that order-of-operations statement and the list of questions it forbids.

## Notation

| symbol | meaning |
|---|---|
| $N$ | the number of colours |
| $g_s$ | the strong coupling |
| $\lambda$ | $g_s^{2}N$, held fixed |
| $C_F$, $C_A$ | the fundamental and adjoint Casimirs, $4/3$ and $3$ |

## Further Reading

- [$SU(4)$ Fluid Equations From the Primordial Action](../articles_physics/su4-fluid-equations-from-the-primordial-action.html). The counting at the group level.
- [Five Steps From a Lagrangian to Fluid Equations](../articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.html). The projection that produces the five variables.
- [The Classical Scalar Fluid: A Perfect Fluid Whose Density Is the Energy and Whose Flow Is the Gradient](../articles_physics/the-classical-scalar-fluid-a-perfect-fluid-whose-density-is-the-energy-and-whose-flow-is-the-gradient.html). The colourless fluid in its simplest form.
- [Three Is Not an Approximation: The Only Count No Experiment Can Move](../articles_physics/three-is-not-an-approximation-the-only-count-no-experiment-can-move.html). What $N=3$ means for the limit.
