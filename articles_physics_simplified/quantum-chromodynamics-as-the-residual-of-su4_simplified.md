# __Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated (simplified)__

----> <a href="../articles_physics/quantum-chromodynamics-as-the-residual-of-su4.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework reaches the general machinery of a Yang–Mills theory — connection, curvature with $[\mathcal{A},\mathcal{A}]$, adjoint law, Bianchi identity, invariant density — and stops before the strong group: no $SU(3)$, no triplet, and no confinement mechanism is available on the present construction, though the strong group is now a residual, $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(e_t)$, so the wall is restated and not removed.

Of the three obstructions the article records, only the dimension one moves, because $\dim\mathfrak{su}(3)=8<15=\dim\mathfrak{su}(4)$; the carrier obstruction stands, because $\mathfrak{su}(4)\cap\operatorname{Comm}L(\mathbb{H})=\mathfrak{su}(2)$ at the larger group exactly as at the smaller. Every low-energy statement — confinement, asymptotic freedom, the running — is untouched. The tier is T3.

What "unreachable" means, layer by layer: the three obstructions are Layer-A statements and remain exactly true — no strong-group generator is an element of $\mathbb{B}$, and none can act $\mathbb{B}$-linearly on a $\mathbb{B}$-module. The frame's claim is Layer B: $\mathrm{SU}(3)$ is $\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$ acting on a formal copy of the carrier, and its generators are endomorphisms of $\mathbb{B}$ and not elements of it — each of the eight is a sum of two or three Conway words $e_{\imath}[\,]e_{\jmath}$, two on the six off-diagonal and two or three on the Cartan, and none of them is a single product. So the group has an address and the algebra is not entered; *reached* in this article means *contained*.

The discipline: an article that quietly assumes a strong group has fabricated its premise. Wherever a standard QCD statement is written — $N_c=3$, $b_0=11-\tfrac23N_f$, the area law — it is flagged as standard input, not a framework result.

## The Load-Bearing Ideas

### 1. What the framework already reaches

The non-abelian construction: the vector part of the material sector, $\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$, closes under the commutator and is $\mathrm{SU}(2)$ in a non-standard normalisation,

$$
[e_a,e_b]=2\varepsilon_{abc}e_c,\qquad a,b,c=1,2,3,\qquad T_a=\tfrac12e_a,\quad [T_a,T_b]=\varepsilon_{abc}T_c,\quad 2\operatorname{Sc}(T_aT_b)=-\tfrac12\delta_{ab},
$$

with the symmetry group the unit real quaternions, $\mathrm{SU}(2)=\{\tilde U\in\mathbb{B}_H:\tilde U\bar{\tilde U}=e_t\}$, acting by left multiplication. A local transformation $\tilde U(\tilde Q)$ forces the connection

$$
\mathcal{A}_{2,\imath}=\tilde U\mathcal{A}_{\imath}\tilde U^{-1}+\frac{i}{\kappa}\frac{\partial\tilde U}{\partial R_{\imath}}\tilde U^{-1},
$$

reducing to the abelian law $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Lambda$ when $\tilde U=e^{i\theta_{\mathrm{cph}}}$, with the connection angle $\theta_{\mathrm{cph}}=\kappa\Lambda$ real — and the field strength

$$
F_{\imath\jmath}=\frac{\partial\mathcal{A}_{\jmath}}{\partial R_{\imath}}-\frac{\partial\mathcal{A}_{\imath}}{\partial R_{\jmath}}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}],\qquad F=d\mathcal{A}+i\kappa\mathcal{A}\wedge\mathcal{A},\qquad [D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath},
$$

is not invariant but transforms in the adjoint, $F_{2,\imath\jmath}=\tilde UF_{\imath\jmath}\tilde U^{-1}$, satisfies the Bianchi identity, and yields the invariant density $-\tfrac12\operatorname{Tr}(\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath})$, the trace taken on the $\mathrm{SU}(2)$ factor.

What that is: the general machinery of a Yang–Mills theory, everything depending only on a compact simple factor and a non-commuting connection. What it is not: a strong-interaction theory, because the factor it uses is $\mathrm{SU}(2)$ and the connection is $\mathrm{SU}(2)$-valued.

The ceiling: the material sector decomposes under the commutator as

$$
\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),
$$

so the compact algebra present is $\mathrm{U}(1)\oplus\mathrm{SU}(2)=\mathrm{U}(2)$, of real dimension $4$ — exactly the anti-Hermitian subspace of $\mathbb{B}\cong M_2(\mathbb{C})$, with the Cartan decomposition

$$
\mathrm{GL}(2,\mathbb{C})=\mathrm{U}(2)\oplus i\,\mathrm{U}(2),\qquad \dim_{\mathbb{R}}=4+4=8,
$$

and $[\mathrm{U}(2),\mathrm{U}(2)]\subseteq\mathrm{U}(2)$, $[\mathrm{U}(2),i\mathrm{U}(2)]\subseteq i\mathrm{U}(2)$, checked on a basis. Because every compact subalgebra of a real Lie algebra lies in a maximal compact subalgebra, and the maximal compact subalgebra of $\mathrm{GL}(2,\mathbb{C})$ is $\mathrm{U}(2)$, any compact algebra that is a subalgebra of $\mathbb{B}$ under the commutator has real dimension at most $4$. And the matter side matches: $\mathbb{B}\cong M_2(\mathbb{C})$ is simple and Artinian, so every module is a sum of copies of the unique simple module $\mathbb{C}^2$, hence every $\mathbb{B}$-module has complex dimension divisible by two — a triplet is not a $\mathbb{B}$-module.

The chiral-fermion issue, inherited unchanged: $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ with $L$ of value $-1$ and $R$ of value $+1$; the dynamics is the chiral pair

$$
\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L,\qquad (\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R,
$$

with $\nu_m=m$ the mass wave number, and eliminating one part gives $\Box_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$; the mass bilinear $B(\tilde\Xi)=\operatorname{Sc}(\tilde\Xi^*\tilde\Xi\,i\vec e_x)$ is odd under exchange of the two values, so a chiral abelian symmetry is consistent with a mass only when $\varkappa_L=\varkappa_R$ — the canonically available group is vector-like (a scalar action of the centre) and cannot be chiral, and the axial current has the divergence

$$
\sum_{\imath}\frac{\partial j_{5\imath}}{\partial R_{\imath}}=2im\,\operatorname{Sc}(\tilde\Xi^*\tilde\Xi\,\vec e_y),
$$

vanishing only at $m=0$.

The renormalisation group reaches the non-abelian case but is a transcription: it performs the shell integration, obtains

$$
\beta_g=-\frac{g^3}{16\pi^2}b_0,\qquad b_0=\frac{11}{3}C_2(G)-\frac{2}{3}\sum_{\text{Weyl}}T(r),
$$

recomputes $C_2(G)=N$ on both $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$, and reproduces $b_0=11-\tfrac23N_f$ for $\mathrm{SU}(3)$ with $N_f$ Dirac flavours, so $b_0>0$ for $N_f<\tfrac{33}{2}$, with the two-loop Banks–Zaks fixed point computed as well.

### 2. The strong group: nothing derives a three

QCD begins with a group: $SU(3)$, rank two, real dimension $8$, quarks in the complex three-dimensional $\mathbf{3}$ and gluons in the eight-dimensional adjoint — and nothing in the series supplies any of it.

The tempting identifications of "three" are all false leads: the three quaternion units span the adjoint of $\mathrm{SU}(2)$, the spin-one representation, not a complex triplet, and $\mathrm{SU}(2)$ has no complex three-dimensional representation; the two values, two sectors and two summands give a $\mathbb{Z}_2$, not a $\mathbb{Z}_3$; the three components of the complement of the light cone are a partition of a cone, not a group and not an internal quantum number; and the dimension count $8=8$ is a coincidence, since $\mathbb{B}$'s compact part is $\mathrm{U}(2)$ with a two-dimensional module.

Positing would not be deriving: one can write $\tilde\Xi\otimes c$ with $c\in\mathbb{C}^3$, let $SU(3)$ act on $c$ and $\mathbb{B}$ on $\tilde\Xi$ — that constructs *a* theory with the strong group on an enlarged carrier, but it adjoins the group rather than forcing it. The one candidate route is an enlargement the algebra forces: letting the carrier be the endomorphism algebra of a $\mathbb{B}$-module tensored with an internal space $X$ whose dimension the algebra determines.

What would settle it, either way: positively, an algebra-internal construction producing a rank-two compact algebra and a complex three-dimensional internal module together with a selection principle fixing $N_c=3$ (a construction without that principle leaves a continuum of strong groups); negatively, a no-go covering all $\mathbb{B}$-invariant enlargements, which relocates the question by making the strong group an input.

### 3. Confinement: no mechanism

The honest statement is stronger than "the mechanism is unproven": *no mechanism has been proposed* — an obstacle with no route yet, not a gap with a known one. Four things that would be needed are absent: a non-perturbative formulation (the renormalisation-group article is a perturbative one-loop shell integration, and asymptotic freedom is an ultraviolet statement while confinement is an infrared one); a Wilson loop $W(C)=\operatorname{Tr}\mathcal{P}\exp\oint_C\mathcal{A}$, whose large-loop behaviour $\langle W(C)\rangle\sim\exp(-\sigma A(C))$ is the area law with $\sigma$ the string tension, undefined anywhere in the series and undefinable without the measure the path-integral article places outside finite-dimensional $\mathbb{B}$; an invariant regulator, since the algebra's natural cutoff is central, sector-blind and breaks local invariance while dimensional regularisation leaves the four-dimensional algebra; and a principle fixing the representative, plus a mass gap, neither of which is established or even formulated.

The closest structures — the zero-divisor cone and the null four-vectors of $\mathbb{B}_\Phi$ — do not help: the light cone classifies momenta and propagation directions, while confinement is a statement about the energy of a configuration of triplet sources, a potential growing with separation; a null direction is not an area law. What would settle it: a biquaternionic Wilson loop on the enlarged carrier with computed large-loop asymptotics exhibiting $\sigma>0$; or a mass gap in the framework's spectrum; or a proof that no such object can be defined in $\mathbb{B}$, settling the question negatively.

### 4. The chiral-fermion issue and the quark couplings

The connection's blindness to the value is not itself a strong-group obstruction: the strong group is vector-like — $L$ and $R$ carry the *same* representation — so a strong-group transformation acts identically on $\tilde\Xi_L$ and $\tilde\Xi_R$, and the centre being scalar and vector-like is if anything what the strong group needs.

What does bear on QCD is the missing representation of the strong group of the quark: the chiral covariant derivative was constructed for an *abelian* phase, and the non-abelian article explicitly leaves the matter representation open, stating that for a non-abelian connection the left and right actions differ, that the representation must be specified, and that the non-abelian charge operator is not constructed.

A further, distinct obstacle is the global chiral sector: the quarks carry an approximate $SU(N_f)_L\times SU(N_f)_R$ spontaneously broken, with light Goldstone pions, the $\digamma_{\mathrm{mes,s}}$ mass, the axial anomaly and the theta vacuum — the framework supplies the two values, so a chiral global action is available, but at the price that the value is not a state label.

The anomaly is now partly supplied: the companion anomaly article writes the Adler–Bell–Jackiw divergence in the framework's own objects,

$$
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural}=\sum_{\imath}\frac{\partial j_{5\imath}}{\partial R_{\imath}}=2im\,\operatorname{Sc}(\tilde\Xi^*\tilde\Xi\,\vec e_y)-\alpha_u/2\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma},
$$

identifies the anomaly density with the second invariant $I_2=\vec E\cdot\vec B$, exhibits the 't Hooft vertex, and verifies the Standard Model's cancellation conditions generation by generation — while the coefficient is imported, quoted from standard field theory rather than derived, and the triangle coefficient $\operatorname{Tr}_R[T_a\{T_b,T_c\}]$ runs over the representation of whatever symmetry group is supplied, which for the strong group the framework does not own.

What would settle it, in order: the quark's representation of the strong group, constructed on the settled carrier with the covariant derivative acting on the internal index and covariance checked (known route, blocked on that carrier); the dressed anomaly, the triangle coefficient on a module carrying the triplet index and the flavour-singlet $\mathrm{U}(1)_A$ at $N_f$ flavours compared against the standard value (known route, blocked on the same carrier); and the mass interpretation, largely settled — the mass term being the linear chiral pair, the real-form expression of an ordinary Dirac mass, so the framework carries a conserved fermion number and the mass breaks the axial charge — with the separate question of the real structure $\flat$ and the single-field equation $\tilde\nabla_\Phi\tilde\Xi=2\pi\nu_m\tilde\Xi^{\flat}$ still open.

### 5. The running coupling and asymptotic freedom

This is the one obstacle for which the machinery is built and the non-abelian case reached, and the honest statement differs from the preceding two: the article records in its own words that this is a transcription — the effective action, the measure, the regulator, the symmetry group, the matter content and the value of the coupling are all inputs, and the beta functions are standard field theory written in biquaternion notation, which would not change if $\mathbb{B}$ were replaced by any other notation.

Two framework-specific limitations follow: the flow acts on central scalars — $\mu$, the couplings and the beta functions are real multiples of $e_t$, central, hence in $\mathbb{B}_\Psi$, so the flow rescales central coefficients and does not rotate one sector into the other, and gives no handle on the medium-dependent local complex structure $c=1/\sqrt{\epsilon\mu}$; and the regulator is external, the natural one breaking local invariance, with a biquaternionic invariant regulator an open problem — manageable for a perturbative one- and two-loop running, disabling for anything non-perturbative.

So the running and asymptotic freedom are an obstacle with a known route, the route being the standard one-loop computation carried out in the framework's notation, but its *inputs* are exactly the missing objects — the strong group and the quark content — and it reaches only the perturbative ultraviolet, saying nothing about confinement. What would settle it: fixing $C_2(G)$ and $T(r)$ for the framework's own group and matter, and supplying the $\mathbb{B}$-valued action, measure and invariant regulator, after which $\alpha_s(\mu)$ is fixed by the framework and the sign of the beta function becomes a computed prediction to be checked.

### 6. The ledger and what each row needs

The classification is three-way — established; obstacle with a known route; obstacle with no route yet — and the ledger sorts every item:

| item | status |
| --- | --- |
| non-abelian construction; $\mathrm{U}(2)$ as maximal compact subalgebra; the two values, vector-like centre, $\varkappa_L=\varkappa_R$; the mass term | established |
| no $\mathrm{SU}(3)$ subalgebra and no three-dimensional $\mathbb{B}$-module in the present construction | established (within the $\mathbb{B}$-valued construction) |
| strong group $SU(3)$ and $N_c=3$ | no route yet |
| triplet representation of the quark | known route, blocked on the carrier |
| confinement: area law, string tension, mass gap | no route yet |
| non-perturbative apparatus: action, measure, invariant regulator | no route yet |
| running coupling beyond transcription | known route, blocked on inputs |
| abelian axial anomaly: divergence, density $=I_2$, 't Hooft vertex, cancellation conditions | established as a formulation; coefficient quoted |
| triplet-dressed anomaly, flavour-singlet $\mathrm{U}(1)_A$, theta vacuum, strong CP | known route, blocked on the triplet carrier |
| an empirical prediction distinguishing the framework from standard QCD | no route yet |

The dependency chain is short: the quark's representation needs the carrier the strong-group question would settle; the running needs both plus the action and regulator; confinement needs the action and regulator and, to be about the strong group at all, the strong group. Two items are upstream of everything else: a derivation or justified fixing of the internal strong structure — either the group comes out of $\mathbb{B}$ with a principle selecting three, or it is adjoined as an independent factor, and either outcome converts the relation from *unknown* to *stated*; and a $\mathbb{B}$-valued action with an invariant regulator.

The standing caution: on every domain developed the framework is so far empirically equivalent to the standard theory it reformulates, so a biquaternionic strong-interaction theory would inherit that position unless it makes a prediction standard QCD does not — and a theory whose strong group, matter content, coupling and confinement mechanism are all imported has no prospect of doing so.

## Five-Sentence Summary

1. The framework has the general Yang–Mills machinery inside $\mathbb{B}$ — connection, adjoint curvature, Bianchi identity, invariant density — but its compact algebra is $\mathrm{U}(2)$ of dimension $4$ and every module has even complex dimension, so no triplet and no $\mathrm{SU}(3)$ live there.
2. The strong group is now a residual, $\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$, reached on a formal copy with generators that are sums of two or three Conway words; only the dimension obstruction moves, the carrier obstruction standing.
3. Nothing derives a three: the quaternion units span the $\mathrm{SU}(2)$ adjoint, the two values give $\mathbb{Z}_2$, the light-cone complement is not a group, and $8=8$ is a coincidence — positing $SU(3)$ is not a route.
4. Confinement has no mechanism proposed, since no Wilson loop, invariant regulator, representative principle or mass gap exists; the running and asymptotic freedom are transcribed, with $b_0=11-\tfrac23N_f$ and freedom for $N_f<\tfrac{33}{2}$, blocked on the same missing inputs.
5. The abelian anomaly is formulated with the density equal to $I_2$ and the coefficient quoted; what remains is the triplet-carrier representation and the dressed triangle coefficient, without which the framework has no strong-interaction theory and no distinguishing prediction.

## One-Sentence Version

The framework supplies the general non-abelian connection machinery and a residual address for $\mathrm{SU}(3)$ but neither the group, the triplet, confinement, nor a computed coupling, and every QCD statement it makes is a flagged transcription.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article list; the detailed read-list recapitulation of the chiral-fermion article's frame conventions and its tensor notation; the full discussion of the enlarged-carrier conjecture and the possible no-go; and the empirical-status article's wider argument.

Kept: the claim and the restated-wall paragraph with $8<15$ and $\mathfrak{su}(2)$; the Layer A/Layer B distinction with the Conway words and the meaning of *reached*; the fabricated-premise discipline with $N_c=3$, $b_0=11-\tfrac23N_f$ and the area law flagged; the non-abelian construction with the commutator normalisation, the unit-quaternion group, the gauge-field display with $\theta_{\mathrm{cph}}=\kappa\Lambda$, the curvature and adjoint law, the Bianchi identity and the invariant density; the machinery-versus-strong-theory distinction; the decomposition $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$; the Cartan decomposition with dimension $4+4=8$; the dimension-at-most-four and even-module arguments; the chiral pair with $\nu_m$, the mass bilinear and $\varkappa_L=\varkappa_R$; the axial-current divergence; the beta function with $C_2(G)=N$, $11-\tfrac23N_f$ and $N_f<\tfrac{33}{2}$; the four false leads for "three"; the positing-versus-deriving argument and the carrier route; both settling theorems for the strong group; all four missing confinement prerequisites with the Wilson loop display and $\sigma>0$; the vector-like point; the missing representation; the global chiral sector with $\digamma_{\mathrm{mes,s}}$; the anomaly display with $I_2$ and the quoted coefficient; the three settling computations; the transcription statement; the central-scalar and regulator limitations with $c=1/\sqrt{\epsilon\mu}$; the ledger table; the dependency chain and the two upstream items; and the empirical-equivalence caution.
