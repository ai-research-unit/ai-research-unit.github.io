# __The QCD Feynman Rules: Four Vertices, Three Propagators, and the Tree Amplitudes__

----> <a href="../articles_physics_simplified/the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Every number this category computes is a number in a diagram, and every diagram is assembled from
three propagators and four vertices. This article collects them in one place, with the sign conventions of the
category, and states the tree amplitudes they produce. It is a rewriting of the two previous articles — the density and
the promotion — into the form a calculation uses, and it adds nothing to them.

**Why it is worth a separate article.** Because the signs are not bookkeeping. A reader who takes the quark–gluon
vertex from a text written with the opposite sign in the covariant derivative gets every interference term wrong and
every squared amplitude right, which is the worst possible failure mode: the totals agree and the structure does not.
The conventions are stated once, here, and every amplitude below uses them.

**The convention, in one line.** Momenta incoming at every vertex; $D_\imath=\partial_\imath-ig_sG_{a,\imath}T_a$;
the quark–gluon vertex therefore carries $-ig_s\varepsilon_\imath\gamma_\imath T_a$.

## The Three Propagators

| Line | Factor |
|---|---|
| Gluon | $\dfrac{-i\delta_{ab}}{k^2+i\epsilon}\Big[\delta_{\imath\jmath}-(1-\zeta)\dfrac{k_\imath k_\jmath}{k^2}\Big]$ |
| Quark | $\dfrac{i\,(m_f-\sum_\imath\varepsilon_\imath\gamma_\imath k_\imath)_{ij}}{k^2-m_f^2+i\epsilon}$ |
| Ghost | $\dfrac{i\,\delta_{ab}}{k^2+i\epsilon}$ |

**What each carries.** The gluon carries an adjoint pair and the gauge parameter; the $\zeta$-dependent piece cancels
in any physical quantity, which is the Ward identity's content and the reason the parameter is not physical. The quark
carries a triplet pair and a flavour label, and the mass sits in the numerator with the sign that the corpus's
low-index contraction gives it. The ghost carries an adjoint pair, no spin, and the wrong statistics.

**The $i\epsilon$.** It is what selects the Feynman boundary condition: positive-frequency propagation forward in time,
negative backward, which is the statement that the vacuum is empty of excitations as $t\to-\infty$.

## The Four Vertices

| Vertex | Group factor | Lorentz structure |
|---|---|---|
| Quark–gluon | $T_{a,ij}$ | $-ig_s\varepsilon_\imath\gamma_\imath$ |
| Three-gluon | $g_sf_{abc}$ | $(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_\imath\delta_{\jmath\rho}+(p_3-p_1)_\jmath\delta_{\rho\imath}$ |
| Four-gluon | $-ig_s^2$ times the structure-constant combination | $\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}$ with the two permutations |
| Ghost–gluon | $-g_sf_{abc}$ | $p_\imath$, with $p$ the momentum of the incoming antighost |

**Why the three-gluon rule has no explicit $i$ and the four-gluon rule does.** The cubic term of the curvature square
carries one derivative, and a derivative in momentum space brings $-i$, which cancels the $i$ that every vertex
receives. The quartic term carries none and keeps it. Flipping $g_s\to-g_s$ flips the odd vertices and leaves the even
ones alone, which is the check that the table is internally consistent.

**The four-gluon vertex in full.** With legs $(a,\imath)$, $(b,\jmath)$, $(c,\rho)$, $(d,\sigma)$,

$$
-ig_s^2\Big[f_{abe}f_{cde}\big(\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}\big)
+f_{ace}f_{bde}\big(\delta_{\imath\jmath}\delta_{\rho\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}\big)
+f_{ade}f_{bce}\big(\delta_{\imath\jmath}\delta_{\rho\sigma}-\delta_{\imath\rho}\delta_{\jmath\sigma}\big)\Big].
$$

**What is not in the table.** The seagull vertex of scalar electrodynamics has no counterpart here, because the
category has no scalar. The ghost's action is at most cubic — one gluon per vertex — so there is no four-point ghost
vertex to write, and a ghost never appears on an external line. And there is no four-quark vertex: the only
four-fermion operators are dimension six and belong to the tower.

## The Colour Factors

Every closed colour line contributes a trace, and three traces exhaust the arithmetic.

| Factor | Value | Where it appears |
|---|---|---|
| $\sum_aT_{a,ij}T_{a,kl}=C_F\big(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl}\big)$ | $C_F=\tfrac43$ | quark self-energy, quark–gluon vertex correction |
| $f_{abc}f_{dbc}=C_A\delta_{ad}$ | $C_A=3$ | gluon self-energy, three-gluon vertex, ghost loop |
| $T_R$ | $\tfrac12$ | quark loop in the gluon self-energy |
| $\mathrm{Tr}(T_aT_b)$ | $\tfrac12\delta_{ab}$ | every closed quark loop |

**The one identity worth remembering.** $C_A/C_F=2N_c^2/(N_c^2-1)$, which is $\tfrac94$ at $N_c=3$ and tends to
$2$ as $N_c\to\infty$: it is $N_c$ against $(N_c^2-1)/2N_c$, and a ratio above one is what makes the gluon's
antiscreening dominate the quark's screening. The one-loop article uses exactly this ratio.

## The Tree Amplitudes

**Four processes, one vertex each, and their crossings.** At tree level the theory's content is exhausted by
$q\bar q\to q\bar q$ (one gluon exchange in the $t$ and $u$ channels), $qg\to qg$ (Compton-like, $s$ and $u$),
$q\bar q\to gg$ (annihilation, $t$ and $u$), and $gg\to gg$ (four diagrams: $s$, $t$, $u$ and the four-gluon contact
term). Crossing relates them: one analytic function evaluated in four regions, exactly as the electromagnetic category's
tree amplitudes are.

**The $gg\to gg$ amplitude and the contact term.** This is the process that does not exist in electrodynamics, and its
amplitude is the sharpest statement of the category's non-abelianity: the contact term is required by gauge invariance
and its coefficient is fixed by the same $g_s$ as everything else. A calculation that omits it violates the Ward
identity, and the violation is not small at high energy.

**The squared amplitudes and the colour sum.** Averaging over initial colours and summing over final ones produces the
colour factors of the table above; the sum over colours and the sum over helicities factorise, which is why the colour
arithmetic can be done once and used everywhere.

## The Infrared Structure

**Two kinds of divergence.** A soft divergence appears when a gluon's momentum goes to zero and its emission
probability diverges as $1/\omega$; a collinear divergence appears when a massless particle splits into two parallel
massless ones. Both are present in every process with external coloured legs.

**They cancel, in the right combination.** The Bloch–Nordsieck and Kinoshita–Lee–Nauenberg theorems say that the
divergences cancel between real emission and virtual correction when the observable is insensitive to the unresolved
radiation. A cross section is therefore defined only for an *infrared-safe* observable: one whose value does not
change when a soft or collinear particle is added.

**What a jet is.** The operational answer to "insensitive to unresolved radiation": a jet algorithm groups the final
state into clusters whose number and momenta are stable under soft and collinear splittings. Everything this category
predicts about hadron colliders is a jet cross section, and the jet definition is part of the prediction, not a
convenience.

**The one place the infrared problem does not cancel.** The total cross section for a process with coloured initial
states, summed over all final states, is finite; a differential cross section at a fixed number of partons is not. The
difference is the statement that there is no such thing as an isolated quark, which is the perturbative shadow of
confinement.

## Summary

Three propagators, four vertices, three colour factors. The gluon propagator carries the gauge parameter and cancels
it; the three-gluon vertex has no explicit $i$ because its derivative supplies one; the four-gluon vertex does, and its
coefficient is fixed by gauge invariance. The tree amplitudes are four processes and their crossings, and the
infrared structure is the statement that a cross section exists only for an infrared-safe observable. Nothing in this
article is new physics: it is the density and the promotion, rewritten for use.

## Further Reading

- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet, and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) — the derivation of every rule in the tables above.
- [The Promotion of the Gluon–Quark System: Mode Expansions, the Gauge-Fixed Action, and the Ghost](the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html) — where the ghost's propagator and vertex come from.
- [Jets, the QCD Cross Section and the Infrared Structure](jets-the-qcd-cross-section-and-the-infrared-structure.html) — the infrared-safe observables in full.
- [The Parton Model and Deep Inelastic Scattering](the-parton-model-and-deep-inelastic-scattering.html) — the same rules read against data.
- [The Chain After the Action: From the Integral to the Cross Section](the-chain-after-the-action-from-the-integral-to-the-cross-section.html) — the general route from a functional to a number.
