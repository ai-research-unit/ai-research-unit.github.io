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
