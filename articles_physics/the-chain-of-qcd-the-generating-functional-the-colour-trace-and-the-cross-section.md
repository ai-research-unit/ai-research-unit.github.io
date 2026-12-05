# __The Chain of QCD: The Generating Functional, the Colour Trace, and the Cross Section__

----> <a href="../articles_physics_simplified/the-chain-of-qcd-the-generating-functional-the-colour-trace-and-the-cross-section_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The chain from a density to a number is the same chain in every category — generating functional,
connected functional, one-particle-irreducible functional, S-matrix, cross section — and this category's only addition
to it is a colour trace. This article states the chain in the QCD notation, states where the trace enters, and points to
the generic articles that own each link.

**Why a short article.** Because no step of the chain is different here. A reader who has read the electromagnetic
chain has read the QCD chain; what changes is that every propagator carries an adjoint or triplet pair, so every closed
loop produces a trace the abelian theory does not have.

**The one-line statement.** One functional, three dependent ones, and a trace per closed colour line.

## The Functional and Its Legendre Transforms

**The generating functional.**

$$
Z[J,\bar\eta,\eta]=\int\mathcal D G\,\mathcal D q\,\mathcal D\bar q\,\det M[A]\;
e^{\,iS_{\mathrm{gf}}+i\int(\bar\eta q+\bar q\eta+JG)},
$$

with $S_{\mathrm{gf}}$ the gauge-fixed action of the promotion article and $\det M[A]$ the Faddeev–Popov determinant,
which is reproduced by the Grassmann integral of $e^{iS_{\mathrm{gh}}}$: the determinant *is* that integral and is not
an extra term in the exponent. This is the abelian functional with two additions: the
determinant, and the structure constants inside the action.

**The connected functional.** $W=-i\ln Z$, whose derivatives give the connected Green functions. Every one of them
carries the colour indices of its external legs and the colour factors of its closed loops.

**The one-particle-irreducible functional.** $\Gamma$, the Legendre transform of $W$, whose derivatives give the
vertices. The statement that $\Gamma$ is the sum of one-particle-irreducible diagrams is the same statement as in the
abelian case; what differs is that the Slavnov–Taylor identities relate its derivatives rather than the Ward identity
relating them, and the relations involve the ghost.

**The classical limit.** $\Gamma$ at tree level is the gauge-fixed action, so the whole of the tree approximation is a
statement that the functional's expansion stops at its first term.

## The Colour Trace

**Where it enters.** Every closed colour line contributes a trace: $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$ for a
quark loop, $f_{acd}f_{bcd}=C_A\delta_{ab}$ for a gluon or ghost loop, and the appropriate tensor for a loop with more
external legs.

**What it factorises.** The amplitude for a process with fixed external colours is a colour factor times a kinematic
amplitude. Averaging over initial colours and summing over final ones gives a colour weight — $C_F$, $C_A$, $T_R$, or a
combination — multiplying the squared kinematic amplitude. This factorisation is what makes the arithmetic of section
10 reusable across processes.

**What it forbids.** A process whose colour factor vanishes is absent, not small. The classic case is the
$q\bar q\to gg$ amplitude with the two gluons in the *antisymmetric* octet: its colour weight is the structure-constant
combination $f_{abc}$, while the quark loop's $\mathrm{Tr}(T_aT_b)$ is symmetric in $a,b$, so the antisymmetric part
vanishes identically. The vanishing is a group-theoretic fact and it is why the colour factor is worth computing before
the integrals.

## The Two Crossings of the Chain

**The S-matrix.** The LSZ reduction, which amputates the external propagators and puts the momenta on shell. The
statement that the external states are coloured is the perturbative statement of the previous articles; the physical
states are the singlets, and the gap between them is where the infrared structure lives.

**The cross section.** The squared amplitude, the flux factor, the phase space, and the sum over unobserved colours.
Each factor is the same as in the abelian case, and the sum is the trace of the previous section.

**Where the chain stops.** At a cross section for an infrared-safe observable. Before that point every step is exact;
after it, every step is a comparison with a measurement. And the chain never produces a hadron: the transition from
partons to hadrons is outside it, which is why section 6 needed a separate article and a separate caveat.

## The Generating Functional, Written

**The definition.** $Z[J,\bar\eta,\eta]=\int\mathcal DG\,\mathcal Dq\,\mathcal D\bar q\,
\exp\{iS_{\mathrm{gf}}+i\!\int\!\bigl(G_{a,\imath}J_{a,\imath}+\bar\eta q+\bar q\eta\bigr)\bigr\}$, with the sources
in the adjoint and the triplet respectively and $S_{\mathrm{gf}}$ the gauge-fixed action of the promotion article.

**The sources' index structure.** $J_{a,\imath}$ carries the same two indices as the gluon, so the source is an octet
of vectors; $\eta$ carries the triplet index and the spinor index. Every derivative of $Z$ with respect to a source
brings down a field with the same indices, which is why the Green functions' index structure is read off the sources
and never written twice.

**The gauge fixing, inside $Z$.** The integral over the connection must be restricted to one representative per orbit,
and the restriction is implemented by the Faddeev–Popov insert. The consequence for the chain is that $Z$ is the
functional of the *gauge-fixed* theory, and the physical content is extracted by the BRST cohomology rather than by the
functional alone.

**What the sources do.** Each derivative with respect to $J$ attaches a gluon line to the vacuum; each pair of
derivatives with respect to $\eta$ and $\bar\eta$ attaches a quark line. The functional is therefore the theory's
bookkeeping device: every Green function is a derivative, and every diagram is a term in the expansion of the
derivatives.

**The normalisation.** $Z[0]=1$ is the statement that the vacuum persists, and it fixes the overall constant. The
statement is not trivial in a gauge theory, because the vacuum's phase can carry $\theta$-dependence and the
normalisation must be fixed with the $\theta$-vacuum in place.

**What is absent from $Z$.** Any reference to a specific process. The functional knows the theory and not the
experiment; the process enters when the sources are chosen and the LSZ reduction is applied.

## The Connected and Irreducible Functionals, Derivative by Derivative

**The connected functional.** $W=-i\ln Z$ generates the connected Green functions:
$G^{(n)}_{\text{conn}}(x_1,\dots,x_n)=\dfrac{\delta^nW}{\delta J(x_1)\dots\delta J(x_n)}$. The logarithm is what
removes the disconnected pieces, and the removal is exact rather than order by order.

**The classical field.** $\phi_{a,\imath}=\dfrac{\delta W}{\delta J_{a,\imath}}$ is the expectation of the gluon field
in the presence of the source. It is the variable in which the effective action is expressed, and it is the closest
thing to a classical configuration the quantum theory has.

**The effective action.** $\Gamma[\phi]=W[J]-\int J\phi$ with $J$ eliminated in favour of $\phi$. Its derivatives are
the one-particle-irreducible vertices — the diagrams that cannot be cut in two by cutting one internal line — and the
sum of those diagrams is the object the Feynman-rules article's tables feed.

**Why irreducible and not connected.** Because the reducible diagrams are the propagators that connect the irreducible
blocks. Splitting the theory into blocks plus propagators is what makes the loop expansion a series in $\frac{h}{2\pi}$ with a
diagram per term, and the split is exact at every order.

**The tree-level identity.** $\Gamma$ at zeroth order in $\frac{h}{2\pi}$ is the gauge-fixed action with the fields replaced by
their expectations. This is the statement that the classical theory is the leading term of the effective action, and
it is why the field equation article's classical equations are the first approximation to the quantum ones.

**The two-loop lesson.** At one loop $\Gamma$ acquires a term $\tfrac{i}{2}\ln\det$ of the fluctuation operator; at two
loops the diagrams with two loops. The coefficient of the running, $b_0$, is the one-loop term's residue, which is why
the one-loop article can compute it from the self-energy alone.

## The Colour Trace, in Every Place It Appears

The trace is one line of algebra and it appears at four different points of the chain, each time with a different
interpretation.

**In the amplitude.** Every closed colour line gives $\mathrm{Tr}(T_{a_1}\dots T_{a_n})$, and the trace is what makes
the amplitude a scalar in colour. For two generators the trace is $\tfrac12\delta_{ab}$; for three it is
$\tfrac14(d_{abc}+if_{abc})$; for four it is a combination of the two invariant tensors.

**In the squared amplitude.** Squaring and summing over colours produces $\sum_a\mathrm{Tr}(T_aXT_aY)$, which is the
colour factor of the exchange. The identity $\sum_aT_{a,ij}T_{a,kl}=C_F(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}
\delta_{kl})$ is what evaluates it, and the second term is the one that distinguishes $\mathrm{SU}(N_c)$ from
$\mathrm{U}(N_c)$.

**In the loop.** A closed gluon loop gives $\mathrm{Tr}(T_aT_b)=T_R\delta_{ab}$ with the trace over the adjoint
representation's generators, which is $C_A\delta_{ab}$. The two traces differ by a factor $2N_c$, and the difference is
why the gluon loop and the quark loop contribute with different weights to the beta function.

**In the vacuum.** The trace over colour of the identity is $N_c$, one per colour state, which is the factor that makes
the $R$ ratio three times the muon cross section. In the functional integral the same trace is the volume of the colour
orbit, and it is absorbed into the normalisation.

**The one trace that vanishes.** $\mathrm{Tr}(T_a)=0$: the generators are traceless, which is the statement that the
gluon carries no colour singlet piece. A theory with a $\mathrm{U}(1)$ factor would have a nonzero trace for the extra
generator and a corresponding extra singlet gauge field; QCD has neither.

**Why the trace is the chain's colour content.** Because every other colour object is built from it. The structure
constants are the trace of three generators, the Casimirs are traces of two, and the colour factors of all diagrams are
products of traces. A reader who knows the traces knows the colour bookkeeping, and the rest is index routing.

## The Cross Section, Assembled

**The steps.** The chain from $\Gamma$ to a number has five steps, and each is a formula the corpus writes once.

1. Amputate: replace each external leg's propagator by the on-shell spinor or polarisation vector.
2. Square: multiply the amplitude by its conjugate, with the colour and spin sums.
3. Average: divide by the number of initial colour and spin states, which for a gluon is $2(N_c^2-1)$ and for a quark
$2N_c$.
4. Phase space: multiply by the Lorentz-invariant measure for the final state.
5. Flux: divide by the initial flux, $4\sqrt{(p_1\cdot p_2)^2-m_1^2m_2^2}$.

**The colour average, in numbers.** A gluon's average is $\tfrac1{16}$ of the summed colour factor, a quark's is
$\tfrac16$. These two numbers appear in every cross section in the category and they are the reason the $R$ ratio is
three times the muon's cross section rather than nine.

**Where the running enters.** At the renormalisation scale $\mu$, which is the scale at which the coupling in the
amplitude is evaluated. The choice is free and the prediction is independent of it up to the truncation order, which is
the statement that the chain's steps commute with the renormalisation group.

**Where the truncation enters.** At the order in $\alpha_s$ at which the amplitude is computed. The chain does not fix
the order; the article that owns the process does, and the error bar is the first omitted term's size, estimated by
scale variation.

**Where the chain stops being a theorem.** At the hadron. The phase space is partonic, and the transition to hadrons is
the parton model's assumption, not a step of the chain. The category's cross sections are partonic, and the
hadronisation is a separate input.

## The Chain in the Other Categories, and What Is Different Here

**The same chain.** Electrodynamics, the Standard Model and this category all run the same five steps. The chain is a
property of quantum field theory and not of the strong sector, which is why the article can be short: nothing in the
chain is new.

**The three differences.** The colour average is a trace over a non-abelian representation; the amplitudes carry
colour factors that vanish for some processes; and the asymptotic states are not the fields' quanta. The first two are
bookkeeping and are handled by the trace section; the third is the category's central qualification.

**Why the third difference does not break the chain.** Because the chain is applied to partonic amplitudes, and the
partonic amplitudes are defined in perturbation theory whether or not the partons are asymptotic. The qualification is
about what the partonic cross section means, not about how it is computed.

**The one place the chain is used outside perturbation theory.** On the lattice, where the functional integral is
computed numerically and the cross section is extracted from correlation functions. The steps are the same and the
amplitudes are not; the lattice article states the substitution.

**What a reader should take from the comparison.** That the strong sector's difficulty is not in the chain — the chain
is generic — but in two places the chain does not reach: the spectrum and the hadronisation. The category's length is
in those two places, and this article's shortness is the statement that the chain is not one of them.

## Checks

**The normalisation of $Z$.** $Z[0]=1$ and $W[0]=0$, so the connected functions vanish at zero source except for the
vacuum's energy, which is $\Gamma[0]$. The check is the Legendre transform's consistency at zero.

**The derivative count.** $n$ derivatives of $W$ give the $n$-point connected function; $n$ derivatives of $\Gamma$ give
the $n$-point irreducible one. The counts match and the difference is the propagators that connect the blocks.

**The tree-level limit.** $\Gamma$ at order $\left(\frac{h}{2\pi}\right)^{0}$ equals the action. The check is dimensional: the action and
$\Gamma$ have the same dimension $\left(\frac{h}{2\pi}\right)^{0}$, and the loop terms carry powers of $\frac{h}{2\pi}$.

**The trace identities.** $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$, $\mathrm{Tr}(T_a)=0$,
$\mathrm{Tr}(T_aT_bT_c)=\tfrac14(d_{abc}+if_{abc})$, $\sum_aT_{a,ij}T_{a,kl}=C_F(\delta_{il}\delta_{jk}-\tfrac1{N_c}
\delta_{ij}\delta_{kl})$. Four identities, consistent with one another, and all four are used in the Feynman-rules
article.

**The average factors.** A gluon's $2(N_c^2-1)=16$, a quark's $2N_c=6$. The two numbers reproduce the $R$ ratio's
normalisation and the deep-inelastic cross section's, and both are checked in the applications article.

**The consistency check with the one-loop article.** The one-loop term of $\Gamma$ is $\tfrac{i}{2}\ln\det$ of the
fluctuation operator, whose divergent part is the coefficient $b_0$. The chain's fourth step and the coefficient
article's computation therefore agree by construction, and the agreement is the reason both articles can be short.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Z[J,\bar\eta,\eta]$ | generating functional |
| $W$ | connected functional, $-i\ln Z$ |
| $\Gamma$ | effective action, the Legendre transform |
| $\phi_{a,\imath}$ | the classical gluon field |
| $J_{a,\imath}$, $\eta$ | sources |
| $T_a$, $f_{abc}$ | generators and structure constants |
| $C_F$, $C_A$, $T_R$ | Casimirs and trace normalisation |
| $N_c$ | number of colours |

## Summary

The chain is the generic one: $Z$, then $W$, then $\Gamma$, then the S-matrix, then the cross section. This category
adds a colour trace per closed line, which factorises into a group weight multiplying a kinematic amplitude and which
makes some processes vanish identically. The chain stops at an infrared-safe cross section, and the step from partons
to hadrons is not in it.

## Further Reading

- [The Chain After the Action: From the Integral to the Cross Section](the-chain-after-the-action-from-the-integral-to-the-cross-section.html) — the generic chain, step by step.
- [The Generating Functional of the Standard Model: Sources, the Fixing, the Ghosts and the Angle](the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle.html) — the first link, with sources and the determinant.
- [The Connected Functional of the Standard Model: The Propagator Table and the Tree-Level Amplitude](the-connected-functional-of-the-standard-model-the-propagator-table-and-the-tree-level-amplitude.html) — the second and third links, in the parent's notation.
- [The Wick Theorem in Biquaternionic Form](the-wick-theorem-in-biquaternionic-form.html) — the combinatorics that turns the functional into diagrams.
- [The Promotion of the Gluon–Quark System](the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html) — the action the functional is built on, with the ghost determinant.
