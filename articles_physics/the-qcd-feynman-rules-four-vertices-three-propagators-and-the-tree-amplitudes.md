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

**The convention, in one line.** Momenta incoming at every vertex; $D_{\imath}=\partial_{\imath}-ig_sG_{a,\imath}T_a$;
the quark–gluon vertex therefore carries $g_s\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}} T_a$.

## The Three Propagators

| Line | Factor |
|---|---|
| Gluon | $\dfrac{-i\delta_{ab}}{k^2+i\epsilon}\Big[\delta_{\imath\jmath}-(1-\zeta)\dfrac{k_{\imath} k_{\jmath}}{k^2}\Big]$ |
| Quark | $\dfrac{i\,(m_f-i\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}} k_{\imath})_{ij}}{k^2-m_f^2+i\epsilon}$ |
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
| Quark–gluon | $T_{a,ij}$ | $g_s\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ |
| Three-gluon | $g_sf_{abc}$ | $(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\delta_{\rho\imath}$ |
| Four-gluon | $-ig_s^2$ times the structure-constant combination | $\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}$ with the two permutations |
| Ghost–gluon | $-g_sf_{abc}$ | $p_{\imath}$, with $p$ the momentum of the incoming antighost |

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

## The Propagators, with Their Denominators

**The gluon.**

$$
\Delta_{ab,\imath\jmath}(k)=\frac{-i\delta_{ab}}{k^2+i\epsilon}\left[\eta_{\imath\jmath}-(1-\zeta)\frac{k_{\imath} k_{\jmath}}{k^2+i\epsilon}\right],
$$

with $\zeta=1$ Feynman gauge and $\zeta=0$ Landau gauge. The colour factor is $\delta_{ab}$: the propagator does not mix
generators, which is the statement that the quadratic part has a colour-diagonal kernel.

**The quark.**

$$
S_{ij,f}(k)=\frac{i\delta_{ij}}{i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m_f+i\epsilon},
$$

with the triplet index carried by $\delta_{ij}$ and the flavour by $m_f$. One propagator per flavour, and the six
flavours differ only in the mass.

**The ghost.**

$$
D_{ab}(k)=\frac{i\delta_{ab}}{k^2+i\epsilon},
$$

a scalar propagator with the colour factor of the adjoint. Its simplicity is the reason the ghost loop is easy to
compute and easy to get wrong: the vertex is what carries the structure constants.

**Why the denominators are the free ones.** Because the promotion's gauge-fixed action has a quadratic part that is the
free action's, and the interaction is in the cubic and quartic terms. A reader who expects a modified denominator from
the self-interaction has confused the propagator with the full two-point function, which is the propagator plus the
loops.

**The sign convention for the ghost's loop.** A closed ghost loop contributes a minus sign, as a closed fermion loop
does, because the ghost's statistics are fermionic. The minus sign is what makes the gluon's and ghost's contributions
add rather than cancel in the beta function.

**What the $i\epsilon$ does in a non-abelian theory.** It selects the Feynman boundary condition exactly as in QED. The
difference is that the ghosts' poles must be treated with the same prescription, and a reader who drops them gets
inconsistent results at one loop.

## The Four-Gluon Vertex, in Its Two Colour Structures

**The full vertex.** With legs $(a,\imath)$, $(b,\jmath)$, $(c,\rho)$, $(d,\sigma)$ and all momenta incoming,

$$
V_{abcd,\imath\jmath\rho\sigma}=-ig_s^2\Bigl[f_{abe}f_{cde}\bigl(\eta_{\imath\rho}\eta_{\jmath\sigma}
-\eta_{\imath\sigma}\eta_{\jmath\rho}\bigr)+\text{two permutations}\Bigr].
$$

**The permutation structure.** The three terms correspond to the three ways of pairing the four legs into two pairs;
the antisymmetry of $f_{abc}$ makes one linear combination of the three vanish, so there are two independent colour
structures and not three.

**The two structures, named.** In the trace basis the vertex is a sum of products of two traces,
$\mathrm{Tr}(T_aT_bT_cT_d)$ and $\mathrm{Tr}(T_aT_bT_dT_c)$ and their permutations, and the two structures' coefficients
are $1$ and $-1/N_c$ after Fierz. The $1/N_c$ term is the one that distinguishes the gluon's self-coupling from a
generic four-vector coupling, and it is the term a large-$N_c$ counting drops.

**Why the vertex has no derivative.** Because the quartic term of the curvature square has no derivative: the
curvature's commutator term is $g_sfG G$ with no derivative, and squaring it gives four fields and no derivatives.
A reader who compares with the scalar's seagull, which also has no derivative, has the right analogy.

**The sign check.** The vertex's sign is fixed by the curvature square's overall $-\tfrac14$ and by the sign of the
commutator in the curvature's definition. Flipping either flips the vertex and simultaneously flips the three-gluon
vertex, so physical amplitudes are unchanged; the article's convention section fixes which is called positive.

**What the vertex does to the running.** The four-gluon vertex's loop corrections contribute at two loops, and their
colour weights are combinations of $C_A$ and $C_A^2$. At one loop only the three-gluon and ghost vertices enter, which is
why the one-loop coefficient can be computed from three diagrams.

## The Colour-Flow Basis

**The two bases.** The structure-constant basis writes amplitudes with $f_{abc}$'s and $d_{abc}$'s; the trace basis
writes them with products of traces of generators. The two are related by the completeness identities, and the choice is
a choice of bookkeeping.

**Why the trace basis is useful.** Because in the trace basis the colour factor of a planar diagram is a single trace,
and the non-planar diagrams carry extra $1/N_c$ suppressions. The large-$N_c$ limit is therefore the planar limit, and
the organisation is visible in the notation.

**The Fierz identity that does the work.**
$\sum_aT_{a,ij}T_{a,kl}=C_F(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl})$ is the gluon exchange's colour
factor in the $s$-channel, and its second term is the one that vanishes as $N_c\to\infty$.

**The colour factors of the three channels.** For $q\bar q\to q\bar q$: $\tfrac43$ in the singlet channel and
$-\tfrac16$ in the octet channel. For $gg\to gg$: $3$ for the symmetric and $0$ for the antisymmetric combination at
leading order. The zero is the statement that the antisymmetric colour channel's amplitude cancels between the $s$,
$t$ and $u$ channels — the same cancellation that the chain article mentions.

**Why the cancellation is exact.** Because of the Jacobi identity: the three diagrams' colour tensors are the three
terms of $f_{abe}f_{cde}+f_{bce}f_{ade}+f_{cae}f_{bde}=0$. The kinematic parts do not cancel, so the amplitude is not
zero; only its antisymmetric colour component is.

**What the basis buys a reader.** A way to check signs. Two computations of the same colour factor in different bases
must agree, and the Fierz identity is the translation. Every colour factor in the article's tables can be verified that
way.

## Two Differential Cross Sections, Assembled

**The $q\bar q\to q'\bar q'$ cross section.** With $s,t,u$ the Mandelstam variables and the colour-averaged squared
amplitude

$$
\overline{|\mathcal M|^2}=\frac{4g_s^4}{9}\left(\frac{t^2+u^2}{s^2}\right),
$$

the differential cross section is $\mathrm d\sigma/\mathrm dt=\overline{|\mathcal M|^2}/(16\pi s^2)$. The
$4/9=(C_F)^2/4$ is the colour factor of the single-gluon exchange after averaging, and it is the quantity the $R$
ratio's normalisation is built from.

**The $gg\to gg$ cross section.** The colour- and spin-averaged squared amplitude is

$$
\overline{|\mathcal M|^2}=\frac{9g_s^4}{2}\left(3-\frac{tu}{s^2}-\frac{su}{t^2}-\frac{st}{u^2}\right),
$$

with the leading $9/2$ from the colour sum and the three terms from the $s$, $t$ and $u$ channels. The $1/s^2$,
$1/t^2$, $1/u^2$ singularities are the collinear divergences the jet section's theorems cancel.

**What the two formulae share.** The $1/s$ scaling, the $g_s^4$ from two vertices, and the collinear poles. What they do
not share is the colour factor: $4/9$ versus $9/2$, a ratio of about ten, which is the quantitative statement that
gluon scattering is stronger than quark scattering. The ratio is the reason a hadron collider is a gluon collider at
high energy.

**The spin average.** $1/4$ for each initial quark and $1/(2(N_c^2-1))^2$ for two initial gluons, with the two
polarisations per gluon. The averages are the chain article's step three, and they are where the $16$'s and $6$'s of
the colour bookkeeping enter.

**The crossing symmetry.** $q\bar q\to gg$ is $gg\to q\bar q$ with $s\leftrightarrow t$, and the squared amplitude is
the same function with the variables relabelled. The category computes one and crosses to the other, and the
cancellation theorems are crossing-invariant.

**What is not printed.** The finite one-loop corrections, which are process-specific, and the hadronisation, which is
not partonic. The two omissions are the article's boundary, and the applications article states what replaces them.

## Where the Rules Come From, and What They Inherit

**From the density.** The propagators from the quadratic part, the vertices from the cubic and quartic parts, the
colour factors from the traces of the generators. Nothing in the tables is added by hand, and the check is that the
density's four pieces generate exactly four vertices.

**From the promotion.** The ghost's propagator and vertex, and the gauge parameter $\zeta$ in the gluon's propagator.
The ghost's rules are the Jacobian's, and they are the only rules that would be absent in an abelian theory.

**From the regulator.** The rules are the same in every scheme, and the divergences are scheme-dependent. The one-loop
article's coefficient is scheme-independent at one loop, which is why the rules' scheme dependence does not propagate
into the category's central number.

**From the axioms.** The rules' validity is the perturbation series' validity, and the series is asymptotic. A reader
who wants the non-perturbative content must leave the rules and go to the lattice, and the article says so.

**What the rules inherit from the group.** The three Casimirs and the trace normalisation. Every colour factor is a
product of these, and the ratios $C_A/C_F=9/4$ and $T_R/C_F=3/8$ are the numbers a reader should remember.

**What the rules inherit from the algebra.** The spinor structure and the derivative. The $\gamma$-matrix traces and
the momentum dependence are the algebra's, and they are the same as the electromagnetic ones. The colour is the only
new ingredient, and it is the only thing the rules add.

## Checks

**The vertex count.** Four: quark–gluon, three-gluon, four-gluon, ghost–gluon. The density's four pieces and the
promotion's ghost term produce exactly these, and the count is the article's first check.

**The colour-factor check.** $C_F=\tfrac43$, $C_A=3$, $T_R=\tfrac12$. The $q\bar q$ channel's $\tfrac49$ is $C_F^2/4$;
the $gg$ channel's $\tfrac92$ is $C_A^2/2$; the ratio $\tfrac{81}{8}$ is the squared ratio of the couplings' colour
weights.

**The trace-identity check.** $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$ and
$\sum_aT_{a,ij}T_{a,kl}=C_F(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl})$ reproduce every colour factor
in the article, and both are used in the chain article with the same normalisation.

**The Jacobi check.** $f_{abe}f_{cde}+f_{bce}f_{ade}+f_{cae}f_{bde}=0$ is the cancellation that makes one
antisymmetric colour channel vanish. The check is the identity's three-term structure and it is verified by
substituting the Gell-Mann matrices.

**The dimension check.** Each vertex's dimension is $4-n$ with $n$ the number of legs: $0$ for the three-point, $-1$ for
the four-point, consistent with a renormalisable theory in four dimensions.

**The infrared check.** Each of the $s$, $t$ and $u$ channel amplitudes has a collinear pole, and the sum with the
virtual correction is finite for an infrared-safe observable. The check is the KLN theorem's hypothesis and it is
satisfied by the jet definitions the applications article uses.

**The consistency check with the one-loop article.** The three-gluon and ghost vertices' colour weights,
$C_A$ in both, and the quark vertex's $T_R$, are the three numbers that enter $b_0$. The Feynman rules and the
coefficient agree, and the agreement is exact at one loop.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Delta_{ab,\imath\jmath}$ | gluon propagator |
| $S_{ij,f}$ | quark propagator |
| $D_{ab}$ | ghost propagator |
| $\zeta$ | gauge parameter |
| $V_{abcd}$ | four-gluon vertex |
| $f_{abc}$, $d_{abc}$ | structure constants and symmetric tensor |
| $C_F$, $C_A$, $T_R$ | Casimirs and trace normalisation |
| $s$, $t$, $u$ | Mandelstam variables |
| $\overline{\lvert\mathcal M\rvert^2}$ | colour- and spin-averaged squared amplitude |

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
