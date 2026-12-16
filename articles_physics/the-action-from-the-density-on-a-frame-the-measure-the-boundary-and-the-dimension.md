# __The Action From the Density on a Frame: The Measure, the Boundary and the Dimension__

----> <a href="../articles_physics_simplified/the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html) writes one integral, $S=\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L$, and proves five things about it: it is linear, so no count of the integrand changes; its dimension is fixed twice over, by the density and by the measure; it is the first object in the chain that sees more than one point; the boundary is data and the zero of the action is a convention; and the density's order is a property of the integrand and never of the integral. Every one of the five is a statement about a measure of four lengths. **What becomes of them when the arena is a frame?**

The question is not idle, because [the two minimal-coupling articles](minimal-coupling-and-the-total-action-with-the-standard-model.html) answer it in passing and in two different places: they write $S=\int d^{4}x\sqrt{|g|}[\cdots]$ and they say the measure is one and not many, that $\det E=\sqrt{|g|}$ for a frame whose Gram matrix is $g$, and that the frame variation is a pointwise variation. What no article states is the object itself — the frame's version of *The Complete Action*, with its measure, its dimension, its boundary and its zero — and this article is that object.

**The answer, in one line.** The integral gains exactly one factor and changes in exactly one respect:

$$
\boxed{\;S\equiv\int_{\Omega}d^{4}r_{\Phi}\;\sqrt{|g|}\,\mathcal L,
\qquad
[S]=ML^{3}T^{-2}=1,
\qquad
d^{4}r_{\Phi}\ \text{unchanged},\qquad
\sqrt{|g|}\ \text{dimensionless}\;}
$$

one factor, because the frame's Gram matrix is built from frame legs that carry no length, and one respect, because a measure that varies from point to point makes the boundary term compulsory rather than optional.

**Four results, and only the last is new to the corpus.**

The measure is the flat one times a dimensionless weight, and the weight is $1$ at the corpus's own flat signature. $\sqrt{|\det\digamma_{\mathrm{met}}|}=\sqrt{|-1|}=1$, so the frame action *reduces* to the flat action exactly and not up to a convention — which is the check that the factor is dimensionless and cannot be otherwise.

The dimension is fixed by the same two counts as before, and the interesting content is what the fix says about the coefficients. Because $\sqrt{|g|}$ carries no dimension, no coupling acquires one from the measure, so the curvature couplings' dimensions are entirely $[R]=L^{-2}$ written out: $\xi$ dimensionless, $\xi_{R}$ of dimension one, $\Lambda$ of energy density. The ledger's table of nine additions is a table of dimensions, and the dimensions come from the measure's being neutral.

The boundary is not a convention on a frame. In flat space *The Complete Action* can say that the boundary terms fall off or are kept; on a frame the variation of $R$ produces a surface term identically, so a variational principle that gives the Einstein equation needs the Gibbons–Hawking–York term, and its coefficient is fixed at half the bulk's. This is the one addition the integral makes to the chain that the flat article has no occasion to state.

And the surprise: **the zero of the action is not conventional on a frame.** In flat space a constant added to $\mathcal L$ changes the action by a constant times the volume and changes no equation of motion, so the zero is declared. The same constant on a frame is $\Lambda\sqrt{|g|}$, it gravitates, and its value is measured. The flat freedom and the cosmological constant are one freedom, and the frame is what makes it visible — which is why the cosmological constant problem has no flat-space analogue and why it is entry one of every power-counting menu the corpus writes.

## Conventions

The conventions are *The Complete Action*'s and the frame articles', and none is redefined. Every quantity is a dimensionless ratio in the Original Planck Units: the unit speed, the constant of action and the gravitational constant are all one, so an action is a pure number. Time, length and mass keep their three names, $M$, $L$ and $T$, as a bookkeeping of exponents, and each name is the number one, so every dimension chain below closes at one; the constant of action is written $\frac{1}{2\pi}$ and never given a private name.

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$; the material sector $\mathbb{B}_{\Phi}$ with $e_{0}=ie_{t}$, $e_{1}=\vec e_{x}$, $e_{2}=\vec e_{y}$, $e_{3}=\vec e_{z}$; the pairing $\langle\tilde Q_{1},\tilde Q_{2}\rangle_{\natural}=\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2}^{\natural})$; and the flat array $(\digamma_{\mathrm{met}})_{ab}=\mathrm{diag}(-1,1,1,1)$.

The frame is $\tilde E_{\Phi,\imath}$, its Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$, its inverse $G_{\imath\jmath}$, its dual $\tilde F_{\Phi,\imath}=G_{\imath\jmath}\tilde E_{\Phi,\jmath}$, and the volume density $\sqrt{|g|}$; the frame variation is the pointwise one of [Matter Into the Frame](matter-into-the-frame-the-variation-that-defines-the-source.html), $\delta S=\int d^{4}r_{\Phi}\sqrt{|g|}\,\Theta_{\imath\jmath}\langle\delta\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$. Every contraction is a sum with the weight $\sum_{\imath}$ and no index is raised. The source is $\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\partial\mathcal L/\partial g_{\imath\jmath}$; $\mathcal G_{\imath\jmath}$ is the Einstein tensor of the Gram metric; $G$ bare is Newton's constant.

The coordinates are the four lengths of the material four-position, $\tilde R_\Phi=ir'_{t}e_{t}+\vec r_\Phi$, with $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$. The region is $\Omega$ with boundary $\partial\Omega$; $h_{ab}$ is the induced Gram matrix of the boundary's three-frame and $K$ the trace of its extrinsic curvature.

One letter this article fixes, and it is the article's subject. $\Lambda$ is a constant of dimension energy density, and it is written $\Lambda$ rather than $\lambda$ because the corpus's $\lambda_{1}$–$\lambda_{4}$ are the potential's quartics and the two would otherwise be one symbol in one display.

## The Measure, and the One Factor It Gains

**The flat measure, in its one piece.** $d^{4}r_{\Phi}$ is four lengths, and the conversion that turns the temporal one into a time is one: $r'_{t}=t'$, so the fourth coordinate is the time and the rate is the identity. There is no factor in front to carry it, because there is no conversion left to perform, so the integral counts four factors of one kind and the seconds enter once, inside the measure. That is why *The Complete Action* writes the measure this way and why its dimension check is a count of four factors of one kind.

**The frame's measure.** On a frame the coordinates are still the four lengths of $\tilde R_\Phi$ and the region is still $\Omega$. The frame is a quadruple of elements $\tilde E_{\Phi,\imath}$ at each point, and a coordinate change moves them, so the product $d^{4}r_{\Phi}$ is no longer the volume the density is written against: it must be multiplied by the Jacobian that the frame's own Gram determinant supplies. The integral is therefore

$$
S=\int_{\Omega}d^{4}r_{\Phi}\;\sqrt{|g|}\,\mathcal L,
$$

and the display has exactly one new symbol: $d^{4}r_{\Phi}$ is untouched, and $\sqrt{|g|}$ is what a varying frame costs.

**The reduction, which is exact.** At the corpus's flat array $g=\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$, so

$$
\sqrt{\bigl|\det\digamma_{\mathrm{met}}\bigr|}=\sqrt{\left|-1\cdot1\cdot1\cdot1\right|}=1,
\qquad
S\Big|_{g=\digamma_{\mathrm{met}}}=\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L ,
$$

which is *The Complete Action*'s expression and not a new one. The check is not decoration. A frame action that failed it would be a different theory at flat curvature, and the corpus's whole flat programme — the five rungs, the counts, the densities — would be a limit that does not exist. It holds because the flat array has unit entries and because the determinant of a diagonal array is the product of its entries; there is nothing to choose.

**Why $\sqrt{|g|}$ carries no dimension, and cannot.** The Gram matrix is the pairing of two frame legs, $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$, so its dimension is the square of the legs'. The frame legs are *unit* elements of $\mathbb{B}_{\Phi}$ in every display the corpus writes — $e_{0}=ie_{t}$ and $e_{1}=\vec e_{x}$ are basis elements, and a frame is a quadruple of elements and not of displacement vectors — so $g_{\imath\jmath}$ is a pure number, $\det g$ is a pure number, and $\sqrt{|g|}$ is a pure number. The alternative is worth stating because it is the standard one and it is not this: in a text where the metric is $g_{\imath\jmath}$ with coordinates $x_{0}=ct$ the entries are dimensionless too, so the conclusion agrees, but for the reason that the *coordinates* carry the length. Here the coordinates carry the length as well, and the legs are dimensionless besides, so the conclusion is overdetermined and the measure is neutral for two reasons at once.

**One measure and not two.** A reader trained on the tetrad formalism expects a second factor, $\det e$, beside $\sqrt{|g|}$, because there the vierbein is an independent object with its own determinant and the spinor's measure carries it. Here the frame is the primitive and the Gram matrix is its shadow, so $\det E=\sqrt{|g|}$ by the definition of $g$ and the second factor is the first one. The minimal-coupling articles say this in one sentence each; the statement belongs here, with the measure, and it is the sense in which the frame's bookkeeping is cheaper than the tetrad's: **the object general relativity bolts on to write a spinor is here the object the measure was built from.**

## The Dimension, Checked Twice

**The two-way count.** *The Complete Action* fixes the dimension of $S$ twice: by the density, which is an energy per volume, and by the measure, which is four lengths. On a frame the two counts stand and the factor between them is one:

$$
[S]=\underbrace{\left[\mathcal L\right]}_{ML^{-1}T^{-2}}\cdot\underbrace{\left[d^{4}r_{\Phi}\right]}_{L^{4}}\cdot\underbrace{\left[\sqrt{|g|}\right]}_{1}
=ML^{3}T^{-2}=1.
$$

The exponent of $L$ closes as $-1+4=3$, the exponent of $T$ as $-2$, and the exponent of $M$ as one; and $ML^{3}T^{-2}$ is an action times a velocity, $ML^{2}T^{-1}\cdot LT^{-1}$, with the velocity one. A frame cannot move any of the three, because it is the one factor whose dimension is zero — and that is the whole content of the previous section read as arithmetic.

**The dimensions the neutrality fixes.** Because $\sqrt{|g|}$ contributes nothing, every coefficient's dimension on a frame is the dimension it has in flat space *plus* whatever the operator it multiplies carries, and the operator's dimension is now a curvature statement. The chain is one substitution, $[R]=L^{-2}$, applied five times:

| operator | dimension | why | coefficient's dimension |
| --- | --- | --- | --- |
| $\sqrt{\lvert g\rvert}$ | $L^{0}$ | a determinant of a dimensionless array | — |
| $R$ | $L^{-2}$ | $\Gamma$ carries $L^{-1}$, so $\partial\Gamma$ and $\Gamma^{2}$ do | $1/16\pi G$, i.e. $ML^{-3}T^{2}$, which is $L^{-2}$ |
| $\Lambda$ | — | the constant itself | $ML^{-1}T^{-2}$, an energy density |
| $R\operatorname{tr}\Xi^{2}$ | $L^{-4}$ | $R$ (two derivatives) times $\operatorname{tr}\Xi^{2}$ (two) | $\xi_{1}$, dimensionless |
| $R\operatorname{tr}\Xi$ | $L^{-3}$ | $R$ times $\operatorname{tr}\Xi$ (one derivative) | $\xi_{R}$, of dimension one |
| $RF^{2}$ | $L^{-6}$ | $R$ times $F^{2}$ (four derivatives) | suppressed by $(E/M_{\mathrm{VR}})^{2}$ |

The second row is the one worth checking, because the Einstein–Hilbert normalisation is the corpus's one place where a dimension is easy to get wrong by four. $[G]=M^{-1}L^{3}T^{-2}$, which is $L^{2}$ once the three names are one, so

$$
\left[\frac{1}{G}\right]=ML^{-3}T^{2}=L^{-2},
$$

and $L^{-2}\cdot L^{-2}=L^{-4}$, an energy density, which is what multiplying $\mathcal L$ requires. The Einstein equation inherits the check: $[\mathcal G]=L^{-2}$ and $[8\pi G]=L^{2}$, so $[8\pi G\Theta]=L^{-2}$ for $\Theta$ of dimension energy density, exactly. One convention is worth naming here, because the corpus writes the same coefficient twice. [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) writes the bulk as $\frac{1}{16\pi G}\int d^{4}x\sqrt{|g|}R$ and its boundary term as $\frac{1}{8\pi G}\int d^{3}x\sqrt{|\det h|}K$: one coefficient, in two places, differing by the factor two the boundary requires and by nothing else. The bulk term is $\int d^{4}r_{\Phi}\sqrt{|g|}\,\frac{1}{16\pi G}R$, which is the same statement and the one this article uses.

**What the check says about the ledger.** The companion articles' table of nine additions on a frame is a table of dimensions and not a list of options, and its integers are this table's powers at two derivatives to the $L^{-2}$: $\Lambda$ is dimension zero in the power-counting sense and one in the parameter count; $R$ is two; $\xi_{R}R\operatorname{tr}\Xi$ is three, and it is the only relevant one; the two $\xi R\operatorname{tr}\Xi^{2}$ channels are four; $R\bar\xi\xi$ is five; $RF^{2}$ is six; the two curvature squares are four. Each dimension follows from $[R]=L^{-2}$ and from nothing else, and the statement that $\xi_{R}$ is the *only* relevant matter–curvature coupling is the statement that it is the only one whose dimension is below four. That is a fact about the measure's neutrality: if $\sqrt{|g|}$ carried a dimension, all nine would shift together and the "only relevant one" would be an accident of the shift.

**The gauge kinetic term, unchanged.** $\sum_m G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn}$ has the dimension of $\mathcal L$'s gauge row with no factor from the measure, which is why the gauge coupling $g_{4}$ is dimensionless above $M_{\mathrm{VR}}$ and why the running is logarithmic. On a frame the $G$'s are dimensionless and the antisymmetrised derivative needs no Christoffel symbol, so nothing moves.

**The divergences, and where they land.** The table has a consequence that the one-loop articles spend: a loop's divergences must be absorbed by terms of the density, and which term absorbs which divergence is a dimension statement and not a choice. The quartic divergence is a pure number times the measure, so it lands on $\Lambda$; the quadratic one is a curvature, so it lands on $1/16\pi G$ and renormalises $1/G$; the logarithmic ones land on the marginal coefficients, $\xi$ among them. Nothing else in the ledger can absorb anything — a term of dimension six is not available to a quadratic divergence — and that is why the two companions' vacuum energies are computations of $\Lambda$ and of the running of $1/G$ and of nothing else.

## What the Integral Adds, on a Frame

**The five, inherited.** *The Complete Action* lists what the integral adds and the density does not have: the functional, the variational principle, the phase, the boundary data, and the dimension. On a frame all five stand unchanged in kind. $S$ is a functional of the frame and the fields; stationarity is a statement about a region; the phase is $2\pi S$; the boundary is data; and the dimension is the display above. Nothing in the frame changes what an integral *is*.

**The sixth, which the frame forces.** The flat article can write the variation and let the boundary terms fall off, because its densities carry first derivatives and the surface terms are one integration by parts away. The frame's gravitational term does not have that option. $R$ carries second derivatives of the Gram matrix, so its variation produces a surface term identically — the normal-derivative piece of $\delta g$ — and a variational principle that is to give $\mathcal G_{\imath\jmath}$ must cancel it. The term that cancels it is the Gibbons–Hawking–York one, and it is not optional:

$$
S_{\mathrm{GHY}}=\frac{1}{8\pi G}\int_{\partial\Omega}d^{3}r_{\Phi}\;\sqrt{|h|}\,K ,
\qquad
[S_{\mathrm{GHY}}]=1,
$$

with $h_{ab}$ the induced Gram matrix of the boundary's three-frame and $K$ the trace of the extrinsic curvature.

**Three things about that display.** Its coefficient is $1/8\pi G$ where the bulk's is $1/16\pi G$, and the factor two is exact: the boundary term must supply exactly half of what the bulk's variation produces, and the half is the one the second-derivative structure fixes. Its dimension is the action's, by the same two-way count, with $[K]=L^{-1}$ and $[d^{3}r_{\Phi}]=L^{3}$. And its sign is the one that makes the variation vanish rather than double, which is the statement [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) records along with the corpus's admission that the functional whose frame variation *is* $\mathcal G_{\imath\jmath}$ is absent.

**The boundary's own frame.** A frame's boundary is not a set of points with a normal; it is a three-frame, with its own Gram matrix $h_{ab}=\langle\tilde E_{\Phi,a},\tilde E_{\Phi,b}\rangle_{\natural}$ for $a,b$ running over the three directions tangent to $\partial\Omega$. So the boundary data the integral requires are richer on a frame than in flat space: a metric, an extrinsic curvature, and — for a matter sector — the pullback of the frame's legs. The flat article's "boundary data" is one item; here it is a three-frame, and the reason is the same one that made the measure vary.

**Why this is the integral's addition and not the gravitational action's.** The GHY term is not a term of the model; it is what the integral of a second-order density costs when the region has a boundary. That is why it belongs in this article and not in a model's row list: on a frame every model's action has it, it is the same for all of them, and its coefficient is the bulk's halved. A reader who meets it first in a model article will read it as a model's decision; it is the integral's.

## What It Leaves Alone

**Linearity, on a frame.** For a finite set of rows $\mathcal L=\sum_{k}\mathcal L^{(k)}$,

$$
S=\int_{\Omega}d^{4}r_{\Phi}\sqrt{|g|}\sum_{k}\mathcal L^{(k)}=\sum_{k}\int_{\Omega}d^{4}r_{\Phi}\sqrt{|g|}\,\mathcal L^{(k)}=\sum_{k}S^{(k)},
$$

so the integration adds no coefficient, removes no row and reorders nothing. The counts of the model articles are counts of the integrand on a frame exactly as they are counts of the integrand in flat space, and a reader who counts on the action counts on the same rows.

**What the frame does grow is the integrand, and not the integral.** The primordial content's census counts nineteen candidates at dimension four or below and writes eleven, in a flat frame, so it contains no $R$; on a frame the ledger adds nine, five of them matter–curvature. The SM's power counting adds four. The growth is a property of the *density* — a curvature coupling is a term of $\mathcal L$ — and the integral inherits it without contributing to it. The distinction is the article's bookkeeping: **the measure decides the dimension, the integrand decides the count, and a frame changes neither of them by being a frame.**

**The source dictionary's measure factor.** The frame variation is $\delta S=\int d^{4}r_{\Phi}\sqrt{|g|}\,\Theta_{\imath\jmath}\langle\delta\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$, with the weight inside and $\Theta$ defined per term of $\mathcal L$. Because $\sqrt{|g|}$ is dimensionless, no term of $\Theta$ acquires a scale from it, and the assembled source's dimension is the density's: an energy density, which is what sources $\mathcal G_{\imath\jmath}$ at the dimension the Einstein equation requires. That is the arithmetic behind the parents' remark that the dictionary is pointwise: a pointwise variation is blind to total derivatives, and a weightless measure adds nothing to take a derivative of.

**The ten charges, and where the boundary enters.** The improvement's $\Delta\Theta_{\imath\jmath}=\xi(\digamma_{\mathrm{met},\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath})\xi_{\mathrm{scl}}^{2}$ integrates to zero because it is a spatial divergence, so the charges are unchanged. On a frame that argument needs the boundary: the divergence integrates to a surface term on $\partial\Omega$, and "the charge is unchanged" is the statement that the surface term vanishes with the fall-off. So the parents' exact statement is a statement about a region whose boundary is at infinity or on which the data vanish — and [Conservation as a Consequence](conservation-as-a-consequence.html) is where the two divergences are told apart. Nothing here contradicts it; the boundary term is what the statement was always assuming.

## The One Term the Measure Cannot Touch

**The fact.** Every term of a frame action carries $\sqrt{|g|}$ except the topological one, and the exception is not an oversight. The $\theta$ term is a density of weight one already:

$$
\mathcal L_{\theta}=\theta_{4}\,\frac{g_{4}^{2}}{32\pi^{2}}\sum_{\imath\jmath mn}\varepsilon_{\imath\jmath mn}\operatorname{tr}\bigl(F_{\imath\jmath}F_{mn}\bigr),
$$

with $\varepsilon$ the alternating symbol. Under a change of coordinates $d^{4}r_{\Phi}$ carries the Jacobian and $\varepsilon$ carries its inverse, so their product is invariant and no $\sqrt{|g|}$ is wanted; inserting one would make the term coordinate-dependent. In the same way the fermion's measure is not a second factor, because $\det E=\sqrt{|g|}$ — the two statements are the same statement, that the frame's bookkeeping supplies one weight per term and that a term which already has a weight must not be given another.

**The consequence.** The coefficient $\theta_{4}$ does not move when the content is put on a frame: it is the one parameter of the ledger whose dimension and whose invariance are both settled by the density and not by the metric. The primordial chain's $\theta_{4}$ and the broken phase's $\theta_{\mathrm{QCD}}$ therefore survive the substitution untouched, and the corpus's remark that the $\theta$ term is a total derivative while its integral is not zero is a statement about $\partial\Omega$ and not about $g$.

**Why the exception is worth a section.** A reader who applies "multiply by $\sqrt{|g|}$" as a rule will multiply the $\theta$ term too, and the error is invisible in any computation that never changes coordinates. The rule is not "multiply by $\sqrt{|g|}$"; it is **each term of the density must be a scalar density of weight one**, and the measure is the factor that makes it so. For every term whose weight is zero the factor is $\sqrt{|g|}$; for the one term whose weight is already one the factor is nothing. That is the precise form of the substitution, and the minimal-coupling articles' shorthand is what it abbreviates.

## The Constant, Which Flat Space Cannot See

**The flat statement.** *The Complete Action* has a section on the zero of the action, and its content is that adding a constant to $\mathcal L$ changes $S$ by a constant times the volume and changes no equation of motion:

$$
\mathcal L\longrightarrow\mathcal L-\Lambda,
\qquad
S\longrightarrow S-\Lambda\int_{\Omega}d^{4}r_{\Phi},
\qquad
\frac{\delta S}{\delta\tilde\Xi}\ \text{unchanged},
$$

because a constant has no field in it. On a flat arena with fall-off, the added term is an infinite constant and nothing else, so the zero of the action is a convention — the corpus says so, and the statement is correct.

**The frame statement.** The same shift is not a constant on a frame. $\mathcal L\to\mathcal L-\Lambda$ becomes $\sqrt{|g|}\mathcal L\to\sqrt{|g|}\mathcal L-\Lambda\sqrt{|g|}$, and $\Lambda\sqrt{|g|}$ is a term of the density with a metric in it, so it enters $\Theta$ and it gravitates:

$$
\Theta_{\imath\jmath}\supset-\Lambda\,g_{\imath\jmath},
\qquad
\mathcal G_{\imath\jmath}=8\pi G\,\Theta_{\imath\jmath}
\;\Longrightarrow\;
\mathcal G_{\imath\jmath}+8\pi G\,\Lambda\,g_{\imath\jmath}=8\pi G\,\Theta^{(\mathrm{matter})}_{\imath\jmath},
$$

and the "constant" is the cosmological term. The two statements are one statement read on two arenas: **the freedom to shift the density by a constant is the freedom to choose $\Lambda$, and a frame is what turns a convention into a measurement.**

**Why this is the article's punchline and not a remark.** Three of the corpus's own results become one sentence under it. (i) $\Lambda$ is entry one of thirteen in the SM's power counting and entry one of nine on the frame's ledger, and it is the only entry *measured* with no explanation — because it is the only entry that flat space cannot see at all. (ii) The primordial phase has $V(0)=0$ at its minimum, so its classical $\Lambda$ is exactly zero and the whole of it is quantum; the broken phase has $V_{\min}<0$, so its classical $\Lambda$ is a definite negative number. The sign flip at the restructuring is a sign flip in the one coefficient whose flat-space value is a convention. (iii) The one-loop vacuum energies of the two companion articles — $\frac{1}{64\pi^{2}}M_{\mathrm{VR}}^{4}$ and the top's $\frac{12}{64\pi^{2}}m_{t}^{4}$ — are computations of $\Lambda$'s quantum part, and the measured density is the boundary condition the same freedom fixes.

**The dimension, once more.** $[\Lambda]=ML^{-1}T^{-2}$, the density's own, which is why the shift is available at all: the only constant that can be added to a density is one of the density's dimension, and there is exactly one such constant per rung of the derivative expansion — $\Lambda$ at zero derivatives, $R$ at two.

## The Two Rungs and the Four Instances

**The pair of rungs, on both arenas.**

| step | flat arena | frame |
| --- | --- | --- |
| the density | $\mathcal L$, energy per volume, one real scalar | $\sqrt{\lvert g\rvert}\mathcal L$, weight one, one factor |
| the integral | $\int_{\Omega}d^{4}r_{\Phi}\mathcal L$ | $\int_{\Omega}d^{4}r_{\Phi}\sqrt{\lvert g\rvert}\mathcal L$ |
| the dimension | $ML^{3}T^{-2}=1$, fixed twice | the same, and $\sqrt{\lvert g\rvert}$ contributes nothing |
| the boundary | fall-off, or kept | compulsory: GHY at $1/8\pi G$, on a three-frame $h_{ab}$ |
| the zero | a convention | $\Lambda$, measured |
| the variation | the Euler–Lagrange equation | $\mathcal G_{\imath\jmath}=8\pi G\Theta_{\imath\jmath}$, with the surface term cancelled |

**The four instances.** This article is the general case of four, and each takes one thing from it.

[Minimal Coupling and the Total Action with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html) takes the measure, the one-factor rule and the weight-one test, and adds nothing to them: the primordial content's measure is the same measure, and the article's nine-row ledger is the integrand's growth, not the integral's.

[Minimal Coupling and the Total Action with the Standard Model](minimal-coupling-and-the-total-action-with-the-standard-model.html) takes the same three, and it is where the substitution is written as three rules because it needs no fourth — the fourth is the $\theta$ term's exception and it is stated here.

[Minimal Coupling at One Loop: The Primordial Model on a Frame](minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html) takes the zero-of-the-action section, because its vacuum-energy result is the statement that the one coefficient flat space cannot see is the one the phase fixes at zero classically and therefore measures entirely at one loop.

[Minimal Coupling at One Loop: The Standard Model on a Frame](minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html) takes the dimension table, because the one-loop determinant's divergences are local counterterms of the terms this article dimensions, and $\Lambda$'s dimension is what decides that the quartic divergence is absorbed by $\Lambda$ and the quadratic one by $1/G$.

**What the article does not do.** It does not vary the frame: it writes the integral that a variation acts on and states the boundary the variation needs, and the functional whose frame variation is $\mathcal G_{\imath\jmath}$ is still absent, as *The Exact Gravitational Action* records. It does not choose a model, and it does not quantise: the path integral is named only where the phase is. It does not derive the GHY term's sign convention beyond the statement that the variation must vanish, and it does not treat a boundary with corners, where the GHY term acquires a joint contribution the corpus nowhere needs.

## Checks

1. **The reduction**: $\sqrt{|\det\digamma_{\mathrm{met}}|}=\sqrt{|-1\cdot1\cdot1\cdot1|}=1$, so $S|_{g=\digamma_{\mathrm{met}}}=\int d^{4}r_{\Phi}\mathcal L$ exactly. $\checkmark$
2. **The dimension, two ways**: $ML^{-1}T^{-2}\cdot L^{4}\cdot1=ML^{3}T^{-2}$, an action times a velocity with the velocity one, so the product is $1$. $\checkmark$
3. **The Einstein–Hilbert normalisation**: $[1/G]=ML^{-3}T^{2}=L^{-2}$, and $L^{-2}\cdot L^{-2}=L^{-4}$, an energy density. $\checkmark$
4. **The Einstein equation's dimensions**: $[8\pi G]=L^{2}$, times an energy density gives $L^{-2}=[\mathcal G]$. $\checkmark$
5. **The GHY term**: $L^{-2}\cdot L^{-1}\cdot L^{3}=1$, an action, and its coefficient is half the bulk's. $\checkmark$
6. **The $\theta$ term's weight**: $d^{4}r_{\Phi}$ and $\varepsilon$ carry inverse Jacobians, so their product is invariant and no $\sqrt{|g|}$ enters; inserting one would break coordinate invariance. $\checkmark$
7. **The zero of the action**: shifting $\mathcal L$ by $-\Lambda$ leaves $\delta S/\delta\tilde\Xi$ unchanged and adds $-\Lambda g_{\imath\jmath}$ to $\Theta$, which is the cosmological term. $\checkmark$
8. **One measure**: $\det E=\sqrt{|g|}$ by the definition of the Gram matrix, so the fermionic measure carries no second factor — the parents' statement, checked against the definition. $\checkmark$

## Summary

The integral of a density on a frame gains one factor, $\sqrt{|g|}$, and changes in one respect. The factor is dimensionless because the frame's legs are unit elements of the algebra and the coordinates already carry the length, so the dimension of the action is the flat one, $ML^{3}T^{-2}=1$, fixed by the density and by the four lengths exactly as before; and the factor is $1$ at the corpus's own flat array, so the frame action reduces to *The Complete Action*'s expression exactly rather than by convention.

The dimension's neutrality is what makes the ledger a dimension table. Because the measure contributes nothing, $[R]=L^{-2}$ is the whole story: $\Lambda$ is an energy density, $\xi$ dimensionless, $\xi_{R}$ of dimension one and therefore the only relevant matter–curvature coupling, the curvature squares of dimension four. Nothing in that list is a choice of the frame; all of it is the measure's not having a dimension.

The respect in which the integral changes is the boundary. On a frame the variation of $R$ produces a surface term identically, so the Gibbons–Hawking–York term is compulsory, its coefficient is half the bulk's, and the boundary's data are a three-frame with its own Gram matrix. In flat space the boundary can fall off; on a frame it must be supplied.

And the last result is the one that could not be stated flat: the freedom to add a constant to the density, which flat space can only call a convention, on a frame is the freedom to choose $\Lambda$, and it is measured. The two statements are one statement on two arenas, and it is why the cosmological constant is entry one of every menu, why the primordial phase's is zero classically and wholly quantum, and why the broken phase's is a definite negative number. The zero of the action is a convention in flat space and a coefficient on a frame, and that is the sharpest thing the frame's measure does.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $d^{4}r_{\Phi}$ | $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$, four lengths |
| $\sqrt{\lvert g\rvert}$ | the volume density; dimensionless; $1$ at $\digamma_{\mathrm{met}}$ |
| $\tilde E_{\Phi,\imath}$, $g_{\imath\jmath}$, $G_{\imath\jmath}$ | frame, Gram matrix, inverse Gram matrix |
| $h_{ab}$, $K$ | the boundary's induced Gram matrix and the trace of its extrinsic curvature |
| $S_{\mathrm{GHY}}$ | $\frac{1}{8\pi G}\int_{\partial\Omega}d^{3}r_{\Phi}\sqrt{\lvert h\rvert}K$ |
| $\Lambda$ | a constant of dimension energy density; the shift of the density, on a frame |
| $\theta_{4}$, $\theta_{\mathrm{QCD}}$ | the $\theta$ coefficients; weight one without $\sqrt{\lvert g\rvert}$ |
| $\varepsilon_{\imath\jmath mn}$ | the alternating symbol; supplies the $\theta$ term's weight |
| $\Theta_{\imath\jmath}$ | the source, $G_{\imath\jmath}\mathcal L+2\partial\mathcal L/\partial g_{\imath\jmath}$ |
| $\mathcal G_{\imath\jmath}$ | the Einstein tensor of the Gram metric |

## Further Reading

- [The Complete Action of a Model: The Integral of Any Density](the-complete-action-of-a-model-the-integral-of-any-density.html), for the flat integral whose five statements this article carries to a frame.
- [The Lagrangian of a Model: Four Declarations Fix One Density](the-lagrangian-of-a-model-four-declarations-fix-one-density.html), for the density that is integrated here.
- [The Invariant Density: Which Pairing the Action Can Integrate](the-invariant-density-which-pairing-the-action-can-integrate.html), for the pairing that makes the density a scalar and the weight rule that the $\theta$ term tests.
- [Minimal Coupling and the Total Action with the Standard Model](minimal-coupling-and-the-total-action-with-the-standard-model.html) and [with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html), for the two densities this article's integral is taken of, and for the substitution written as three rules.
- [Minimal Coupling at One Loop: The Standard Model on a Frame](minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html) and [the Primordial Model on a Frame](minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html), for the one-loop use of the dimension table and of the zero of the action.
- [Matter Into the Frame: The Variation That Defines the Source](matter-into-the-frame-the-variation-that-defines-the-source.html), for the variation that acts on this integral and the dictionary that defines $\Theta$.
- [The Exact Gravitational Action: The Functional, the Boundary Term and the Variation](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html), for the absent functional and the Gibbons–Hawking–York term's derivation.
- [Power Counting on a Frame](power-counting-on-a-frame.html), for the operator menu whose dimensions this article's table supplies.
- [Conservation as a Consequence](conservation-as-a-consequence.html), for the two divergences and the boundary at which the charges are unchanged.
- [The Lagrangian and Linearised Gravity](the-lagrangian-and-linearised-gravity.html) and [The Newtonian Limit: Closing the Chain](the-newtonian-limit-closing-the-chain.html), for the quadratic action and the calibration of $G$ that the dimension check anticipates.
- [What the List Omits: Ghosts, the Theta Term, Neutrino Mass and Gravity](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html), for the $\theta$ term's standing as a Standard Model row.
