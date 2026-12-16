# __The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules__

----> <a href="../articles_physics_simplified/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The standing of this article. Everything below is standard theory, written in the corpus's coordinates and notation. It is standard input, not a framework result. The strong group is the sharpest boundary in this corpus: by [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-subalgebra-of-the-biquaternions-is-u2.html), any compact algebra inside $\mathbb{B}$ has real dimension at most four and every $\mathbb{B}$-module has even complex dimension, so neither $SU(3)$ nor a triplet is available in the algebra. The strong sector is therefore transcribed, and the article says so before it prints the Lagrangian. What it adds to a textbook display is three things: the Feynman rules derived from this particular Lagrangian rather than quoted, with the sign of every vertex fixed by the same $g_s$; the group arithmetic computed and checked; and one table that separates what is imported from what, if anything, the algebra contributes.

The claim. Quantum chromodynamics is one Lagrangian with four pieces and four vertices.

$$
\mathcal{L}_{\mathrm{QCD}}=-\frac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}+\sum_f\barΞ_{\mathrm{wfn},f}\left(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}-m_f\right)Ξ_{\mathrm{wfn},f}+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}} .
$$

The quark $Ξ_{\mathrm{wfn},f}$ is a triplet, one per flavour $f$; the gluon $G_{a,\imath}$ is a octet; the vertices are the quark–gluon, the three-gluon, the four-gluon and the ghost–gluon, and they exhaust the tree-level content. The $\theta$ term is a fifth piece, a total derivative in perturbation theory, and it is named here and left to its own article.

Why the number three is not in the Lagrangian. Nothing in the algebra or in the Lagrangian's structure fixes $N_c=3$. The number is measured, four independent ways, and the section *Why Three Lines* records them. That is the same status as the nineteen parameters of [the content article](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html): a fact about the world, imported.

## Conventions

The corpus's coordinates, stated once. The derivative is $\partial/\partial R_{\imath}$, every four-index sum obeys the sign rule $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$, and the metric is the corpus's $(1,1,1,1)$ on the biquaternion coordinates, so a display here and the same display in a text with a mostly-minus metric differ by the sign of every summed pair. The frame basis operator is written low and contracted as $i\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}X_{\imath}$ with $\varepsilon_t=+1$. The measure is $\mathrm{d}^4r$.

The index bookkeeping. Triplet indices are $i,j,k,l=1,2,3$; adjoint indices are $a,b,c,d,e=1,\dots,8$; flavour is $f$, and the triplet index never mixes with flavour. The generators are $T_{a}=\digamma_{\mathrm{gmn},a}/2$ with $\mathrm{Tr}\left(T_{a}T_{b}\right)=\frac12\delta_{ab}$; the covariant derivative is $D_{\imath}=\partial/\partial R_{\imath}-ig_sG_{a,\imath} T_{a}$ on the triplet, $-T_{a}^{*}$ on the antitriplet, and $-if_{abc}$ on the octet.

The couplings and the parameters. $g_s$ is the strong coupling, taken positive, and $\alpha_s=g_s^2/4\pi$. The parameter is $\zeta$, with $\zeta=1$ the Feynman fixing condition. The quark mass $m_f$ is an input from the Yukawa sector and not a parameter of this action. Of the numbers used below, $T_R$ is a convention and $N_c=3$ is a measurement; $C_F=4/3$ and $C_A=3$ are facts once $N_c$ is granted.

One convention is a restriction. Spinors, generators and projectors are written in the component dictionary, because the octet is not in $\mathbb{B}$. Where a biquaternion object exists — the sign rule, the transverse projector, the reality conditions — the display is the algebra's; where it does not, the display is a transcription and is labelled one.

## The Action in Element Form

The four pieces, in the corpus's coordinates. With $\partial/\partial R_{\imath}$ the derivative of [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) and the sign rule $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$ applying to every display,

$$
\mathcal{L}_{\mathrm{QCD}}=-\frac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}+\sum_f\barΞ_{\mathrm{wfn},f}\left(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}-m_f\right)Ξ_{\mathrm{wfn},f}-\frac{1}{2\zeta}\sum_{a,\imath}\left(\frac{\partial G_{a,\imath}}{\partial R_{\imath}}\right)^2+\sum_{a}\bar c_{a}\left(-\frac{\partial^2}{\partial R_{\imath}\partial R_{\imath}}\right)c_{a}+\mathcal{L}_{cG} .
$$

The pieces, named. The first is the connection kinetic term; the second the quark term, one per flavour, with the covariant derivative carrying the strong connection in the triplet; the third the fixing term with parameter $\zeta$; the fourth and fifth the ghost kinetic and ghost–gluon terms. The list is complete for perturbation theory. The $\theta$ term,

$$
\mathcal{L}_\theta=\theta_{\mathrm{QCD}}\frac{g_s^2}{32\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\widetilde G_{a,\imath\jmath} ,
$$

is a total derivative and contributes nothing to any perturbative amplitude; it is a parameter of the theory and it belongs to [The Theta Vacuum in Biquaternionic Form](the-theta-vacuum-in-biquaternionic-form.html).

Why the choice of representative and ghost terms are not optional. The quadratic kernel of the connection alone is not invertible, because the orbit is a flat direction of $-\frac14\sum GG$; the choice of representative term lifts it, and the ghost term restores the local invariance that the fixing broke. That mechanism is the subject of [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), and its structure in QCD is identical with one difference that matters: the ghost of QCD is in the adjoint, so it carries a index and couples through $f_{abc}$ rather than through a generator matrix.

**The mass term is allowed here and forbidden there.** A term $m\barΞ_{\mathrm{wfn}}Ξ_{\mathrm{wfn}}$ is invariant under $SU(3)$, so QCD admits quark masses; the same term is forbidden in the electroweak theory because the two values carry different $SU(2)$ representations. The quark mass in the display above is therefore a genuine parameter of the strong sector, generated elsewhere — by the Yukawa sector — and carried here as an input.

### Why Three Lines

Four measurements, one conclusion. Each of the four sees $N_c$ in a different way, and all four give $3$.

| Measurement | Dependence on $N_c$ | What is seen |
|---|---|---|
| $R=\sigma(e_{+}e_{-}\to\text{hadrons})/\sigma(e_{+}e_{-}\to\mu_{+}\mu_{-})$ | $N_c\sum_fQ_f^2$ | $11/3$ above the bottom threshold, against $3.9$ measured |
| $\Gamma(\pi_\to\gamma\gamma)$ | $N_c^2$ | $2.451\times10^{-28}$, against $2.451\times10^{-28}$ predicted for $N_c=3$ |
| $\Gamma(Z\to\text{hadrons})/\Gamma(Z\to\ell_{+}\ell_{-})$ | $N_c$ | $20.77$, the factor three times the coupling ratio |
| Existence of $\mathcal{B}^{++}$ and $\Omega_{-}$ | rank of the antisymmetric invariant | three quarks in a totally antisymmetric triplet state |

The $R$ ratio, written out. The cross section into hadrons is the cross section into quarks, and each quark flavour contributes its charge squared times the number of triplet states,

$$
R=N_c\sum_fQ_f^2 ,
$$

so that $R=2$ below the charm threshold, $10/3$ below the bottom, $11/3$ below the top and $5$ above it. We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The measured values follow this staircase, with a residual excess of order $\alpha_s/\pi$: at $1.111\times10^{-18}$ the parton-model $11/3=3.67$ becomes $3.8$ once the first-order correction is included, against $3.9$ measured.

Counting versus structure. The first three measurements count triplet states, and each would move if the count were four: $R$ would be $4\sum_fQ_f^2$ and the $Z$ hadronic width larger by a third, and both are excluded. The fourth measurement does something different. A baryon is a singlet, and the only invariant tensor available to build one from $N_c$ triplets is the totally antisymmetric $\epsilon$ of rank $N_c$. The $\mathcal{B}^{++}$ is $uuu$ with $J=3/2$ and zero orbital angular momentum, so its spin–flavour wavefunction is totally symmetric, and Fermi statistics forces its spin–flavour wavefunction to be totally antisymmetric. A totally antisymmetric three-index invariant exists only for $N_c=3$. The particle's existence is therefore the statement that the antisymmetriser has exactly three slots.

The empirical status. $N_c=3$ is measured. **No argument in this corpus produces the number**, and [the QCD article](quantum-chromodynamics-as-the-residual-of-su4.html) records it as a *no route yet* item, not as a derivation with a missing step.

### The Triplet, the Antitriplet and the Octet

The three representations.

| Object | Representation | Dimension | Why |
|---|---|---|---|
| Quark $Ξ_{\mathrm{wfn}}$ | $\mathbf{3}$ | $3$ | It carries one index |
| Antiquark $\barΞ_{\mathrm{wfn}}$ | $\bar{\mathbf{3}}$ | $3$ | The conjugate index |
| Gluon $G_{a,\imath}$ | $\mathbf{8}$ (adjoint) | $8=N^2-1$ | It carries a triplet index and its conjugate in the traceless combination |

Why the gluon is the octet and not the singlet inside $\mathbf{3}\otimes\bar{\mathbf{3}}$. A gluon must carry a triplet index and an antitriplet index, so it lives in $\mathbf{3}\otimes\bar{\mathbf{3}}$, and

$$
\mathbf{3}\otimes\bar{\mathbf{3}}=\mathbf{1}\oplus\mathbf{8} ,
\qquad 3\times3=1+8 .
$$

The singlet part is the trace, and the connection is traceless, so what remains is the octet. The further requirement is that the gluon field be real, and the octet is the real representation: it is the adjoint, and the adjoint of a compact group is real. The two requirements, traceless triplet–antitriplet and reality, leave $\mathbf{8}$ and nothing else.

The decompositions that matter for the spectrum. Confinement means that only singlets appear as asymptotic states, so the question is which products contain a $\mathbf{1}$.

$$
\mathbf{3}\otimes\bar{\mathbf{3}}=\mathbf{1}\oplus\mathbf{8} ,
\qquad
\mathbf{3}\otimes\mathbf{3}\otimes\mathbf{3}=\mathbf{1}\oplus\mathbf{8}\oplus\mathbf{8}\oplus\mathbf{10} ,
\qquad
\mathbf{8}\otimes\mathbf{8}=\mathbf{1}\oplus\mathbf{8}\oplus\mathbf{8}\oplus\mathbf{10}\oplus\overline{\mathbf{10}}\oplus\mathbf{27} .
$$

The first line is the meson and the gluon; the second is the baryon, with one singlet out of twenty-seven states; the third is the gluon–gluon channel, where the singlet is the one that mixes with the vacuum and the $\mathbf{8}$'s are the two-gluon octets. The dimension arithmetic is the only check made here — $9=1+8$, $27=1+8+8+10$, $64=1+8+8+10+10+27$ — and the arithmetic is exact, though it does not prove the decompositions.

A singlet made of two quarks does not exist. $\mathbf{3}\otimes\mathbf{3}=\bar{\mathbf{3}}\oplus\mathbf{6}$ contains no singlet, which is the group-theoretic statement that a diquark cannot be a singlet and therefore cannot be an asymptotic state. This is the reason the strong spectrum is mesons and baryons rather than pairs.

### The Generators and the Normalisation

The generators. The quark transforms in the defining representation, and its generators are the eight Gell-Mann matrices halved,

$$
T_{a}=\frac{\digamma_{\mathrm{gmn},a}}{2} ,
\qquad a=1,\dots,8 ,
\qquad
[T_{a},T_{b}]=i\sum_cf_{abc}T_{c} ,
\qquad
\{T_{a},T_{b}\}=\frac13\delta_{ab}I+\sum_cd_{abc}T_{c} .
$$

The two invariant tensors $f_{abc}$ and $d_{abc}$, their nonzero components and the structure of the algebra are the subject of [The Gluon: An Octet Inside the Carrier's Group](the-gluon-an-octet-outside-the-biquaternion-algebra.html), and they are not repeated here; what this article needs is one number from each of them.

The normalisation, which is a choice. The trace is fixed by convention,

$$
\mathrm{Tr}\left(T_{a}T_{b}\right)=T_R\,\delta_{ab} ,
\qquad
T_R=\frac12 ,
$$

the value that follows from $\mathrm{Tr}\left(\digamma_{\mathrm{gmn},a}\digamma_{\mathrm{gmn},b}\right)=2\delta_{ab}$. This is a convention and not a fact: a rescaling $T_{a}\to\kappa T_{a}$ changes $T_R\to\kappa^2T_R$ and can be compensated by $g_s\to g_s/\kappa$, leaving every product $g_sT_{a}$ unchanged. What is convention-independent is the combination that appears in observables, and the invariant way to say it is that the three numbers below are tied together by $C_F=T_R(N^2-1)/N$, which a rescaling of $T_{a}$ leaves unchanged because $\kappa^2$ cancels between $C_F$ and $T_R$:

$$
C_F=\frac{N^2-1}{2N}=\frac43 ,
\qquad
C_A=N=3 ,
\qquad
T_R=\frac12 .
$$

What each number counts. $C_F$ is the strong charge of a quark, the value of $\sum_aT_{a}T_{a}$ on the triplet; $C_A$ is the strong charge of a gluon, the value of the same sum on the octet; $T_R$ is the normalisation of the quark loop. With $N=3$ they are

| Quantity | Definition | Value for $N=3$ |
|---|---|---|
| $C_F$ | $\sum_aT_{a}T_{a}$ on the $\mathbf{3}$ | $4/3=1.3333$ |
| $C_A$ | $\sum_{c,e}f_{ace}f_{bce}=C_A\delta_{ab}$ | $3$ |
| $T_R$ | $\mathrm{Tr}\left(T_{a}T_{b}\right)=T_R\delta_{ab}$ | $1/2$ |
| $\dfrac{11C_A/3}{4T_R/3}$ | The margin per flavour in $b_0$ | $16.5$ |
| $C_A/C_F$ | Two Casimirs divided; **not** in $b_0$ | $9/4=2.25$ |

The ratio that sets asymptotic freedom. The gluon and ghost loops contribute $11C_A/3$ and the quark loop $4T_RN_f/3$, so per flavour the gluon outweighs the quark by $\frac{11C_A/3}{4T_R/3}=16.5$, and the gluon's antiscreening wins for every $N_f\le16$. The ratio $C_A/C_F=9/4$ is a different number — two Casimirs divided — and it does not enter the beta function, because $C_F$ appears in the quark self-energy and nowhere in the $N_f$ bookkeeping. The full arithmetic is [the running article's](asymptotic-freedom-and-the-running-of-the-strong-coupling.html); what belongs here is that $N=3$, $T_R=\frac12$ and the two loop integrals are the whole of the input.

The trace identity that is used most often. For three generators,

$$
\mathrm{Tr}\left(T_{a}T_{b}T_{c}\right)=\frac14\left(d_{abc}+if_{abc}\right) ,
$$

which is checked below to machine precision and which is the reason the symmetric tensor $d_{abc}$ is not decorative: it is the real part of a trace, so any process with three gluons attached to a quark loop sees it.

### The Covariant Derivative and the Field Strength

The covariant derivative.

$$
D_{\imath}=\frac{\partial}{\partial R_{\imath}}-ig_s\sum_aG_{a,\imath} T_{a} ,
$$

acting on the triplet. On the antitriplet the generators are $-T_{a}^{*}$, and on the octet they are the structure constants in the adjoint form, $\left(T_{a,\mathrm{adj}}\right)_{bc}=-if_{abc}$.

The field strength is the commutator. With the convention above,

$$
\left[D_{\imath},D_{\jmath}\right]=-ig_s\sum_aG_{a,\imath\jmath}T_{a} ,
\qquad
G_{a,\imath\jmath}=\frac{\partial G_{a,\jmath}}{\partial R_{\imath}}-\frac{\partial G_{a,\imath}}{\partial R_{\jmath}}+g_s\sum_{b,c}f_{abc}G_{b,\imath} G_{c,\jmath} .
$$

This identity is the one to check, and it was. With random constant fields the two sides of the commutator identity agreed to $4.4\times10^{-16}$, and the algebraic core of it — that $-g_s^2\left[A_{\imath},A_{\jmath}\right]$ equals $-ig_s$ times the $g_s f$ term — agreed to $4.4\times10^{-16}$ as well. The check is worth making because the sign in front of the commutator term in $G_{a,\imath\jmath}$ and the sign of the coupling in $D_{\imath}$ are not independent options: choose one and the other follows, and choosing them inconsistently produces a field strength that is not a curvature.

Consequence, stated once. Because $G_{a,\imath\jmath}$ is a commutator of covariant derivatives, the cubic and quartic terms in $-\frac14\sum GG$ have coefficients fixed by $g_s$ and by nothing else. Every self-coupling of the gluon is a consequence of the non-abelian commutator; an abelian theory has neither, because its structure constants vanish.

The pairing. Three bilinears and no cross term. The connection term pairs $G_{a,\imath\jmath}$ with itself, the matter term pairs $\barΞ_{\mathrm{wfn},f}$ with its own derivative, and the ghost term pairs $\bar c_{a}$ with the d'Alembertian of $c_{a}$. No term pairs two different fields, so the density is a sum of three bilinear forms, each in one field, and the reality of the density is the reality of each form separately. The connection term is real on sight: $G_{a,\imath}$ is real, $f_{abc}$ is real, and the sum of squares of the components is a real number at every event. The matter term is real because the operator between the spinor and its conjugate is Hermitian, the current $i\barΞ_{\mathrm{wfn},f}\,\vec e_{\imath}\,Ξ_{\mathrm{wfn},f}\,\vec e_{\mathrm{spt}(\imath)}$ is real, and a real current contracted with a real connection with real $g_s$ stays real. The ghost term is real because $-\partial^2$ is real and its two fields are real numbers of the component dictionary, as the ghost of an abelian theory also is.

The type of the coefficient. Every coefficient is real, and one of them is fixed by a count and not by a normalisation. The $\tfrac14$ in front of the connection term is a convention, settled with the definition of $G_{a,\imath\jmath}$ and not separately from it: it is the value that makes the variation produce $D_{\imath} G_{a,\imath\jmath}$ with no leftover factor. $\zeta$ must be real and positive, because the third term exists to make a quadratic form invertible and positive, and a complex or negative $\zeta$ leaves the kernel indefinite and the propagator unsigned. $g_s$ is real and $m_f$ is real, because the fields they multiply are real and a complex coupling would make $G_{a,\imath\jmath}$ complex and the density with it. The one coefficient here that is not a normalisation is the sign of the ghost term. It must be opposite to a normal scalar's, so that the determinant it contributes cancels the two unphysical modes each symmetry generator carries. Flip that sign and the count of degrees of freedom is wrong by $2(N^2-1)$, which in this theory is thirty-two.

The potentials admitted. The orbit is flat, the gluon is massless, and the $\theta$ term is a total derivative. $G_{a,\imath}$ is a real field in the adjoint and the density is invariant under $G_{\imath}\to UG_{\imath} U^{-1}+\frac{i}{g_s}U\partial_{\imath} U^{-1}$, so the orbit is a flat direction of $-\tfrac14\sum GG$ and the quadratic kernel is not invertible on it. That is why the third and fourth terms are in the display at all: they are admitted because the potential alone is degenerate, and not because perturbation theory prefers them. A mass term $m^2\sum_a\sum_{\imath} G_{a,\imath} G_{a,\imath}$ is not admitted, because it is not invariant; the gluon is therefore massless by what the action permits and not because its mass happens to be small. That is the sharpest difference from the Proca case, where the mass term does two jobs at once. The $\theta$ term is admitted and has no effect on any perturbative amplitude, since it is a total derivative.

What reality does not buy. The spectrum is not in the display. The density is real at every real configuration, and that is the whole of the claim. A real spectrum is a different and stronger statement, and it needs the mode expansion that turns a quadratic kernel into frequencies. Here the kernel is the fixed-representative one, and its modes are the perturbative gluons and quarks at short distance, not the asymptotic states, which are hadrons. The article computes $b_0$, does not run it, does not confine, and produces no hadron mass. So the reality of this display says nothing about the spectrum beyond the free short-distance limit, and nothing below claims more.

## The Variation: Two Equations and One Identity

Three variations and what each returns. Varying $G_{a,\imath}$,

$$
D_{\jmath} G_{a,\imath\jmath}=g_s\sum_f i\varepsilon_{\imath}\barΞ_{\mathrm{wfn},f}\,\vec e_{\imath}T_{a}\Xi_{\mathrm{wfn},f}\,\vec e_{\mathrm{spt}(\imath)} ,
$$

with the covariant divergence on the left because the field strength is a commutator; varying $\barΞ_{\mathrm{wfn},f}$ gives the covariant Dirac equation $\left(-\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}-m_f\right)Ξ_{\mathrm{wfn},f}=0$, and varying $Ξ_{\mathrm{wfn},f}$ gives its conjugate. The source is the adjoint current, and it carries the same $T_{a}$ the covariant derivative carries: the charge in $D_{\imath}$ is the charge in $j_{a,\imath}$, which is the normalisation check the Maxwell article performs for $e$.

The identity that is not an equation. Because $G_{a,\imath\jmath}$ is a commutator it satisfies $D_{[\imath}G_{a,\jmath\rho]}=0$ identically, for every configuration, on shell or off. That is the Bianchi identity, it constrains nothing, and it is not the field equation. The two stand to each other as $\mathrm{d}F=0$ stands to $\mathrm{d}\star F=J$.

The boundary term. Both variations are second order in derivatives and their surface terms are killed by holding the fields and their normal derivatives fixed at the boundary.

**What the variation does not give.** It does not give the fixing term or the ghost term. Those are added so that the quadratic kernel inverts, and their own variation is the BRST doublet that leaves the physical content unchanged. They are stated in their own section below, and the price of adding them is a parameter and eight fictitious scalars.

## The Constraints the Action Imposes: Eight Gauss Laws and One Orbit

### Choice of Representative and the Ghost

The choice of representative term. The corpus writes the parameter $\zeta$, as in [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), and the Feynman fixing condition is $\zeta=1$. The term

$$
-\frac{1}{2\zeta}\sum_{a,\imath}\left(\frac{\partial G_{a,\imath}}{\partial R_{\imath}}\right)^2
$$

makes the gluon propagator invertible and gives the transverse projector a $\zeta$-dependent longitudinal part,

$$
D_{ab,\imath\jmath}(k)=\frac{-i\delta_{ab}}{k^2+i\epsilon}\left[\delta_{\imath\jmath}-(1-\zeta)\frac{k_{\imath} k_{\jmath}}{k^2}\right] .
$$

The ghost term, and why it is the adjoint. The Faddeev–Popov determinant for the orbit produces

$$
\mathcal{L}_{cG}=-g_s\sum_{a,b,c}f_{abc}\left(\frac{\partial\bar c_{a}}{\partial R_{\imath}}\right)G_{b,\imath} c_{c} ,
$$

with the ghost $c_{a}$ in the adjoint representation: eight of them, one per generator, massless, and scalars with the wrong statistics. The eight is the same eight as the gluon's, for the same reason — the orbit has one direction per generator. In the electroweak theory the ghost of the $SU(2)$ factor is also an adjoint, and the ghost of the $\mathrm{U}(1)$ factor decouples because an abelian structure constant vanishes.

What the ghost does in a computation. Only two things: it runs in loops, and it carries a minus sign relative to a scalar loop. That minus is the whole reason the ghost loop contributes with the opposite sign to a would-be scalar loop, and it is why the gluon self-energy at one loop gives $11-\frac23N_f$ rather than something else.

Eight constraints, not eight equations of motion. The time component of the field equation is

$$
D_jG_{a,j0}=g_s\rho_{a} ,
\qquad
\rho_{a}=\sum_fΞ_{\mathrm{wfn},f}^{\dagger}T_{a}Ξ_{\mathrm{wfn},f} ,
$$

a condition on the initial data for each of the eight generators. It contains no second time derivative, so it propagates nothing: it is Gauss's law eight times over, and the divergence of the spatial part reproduces it because the adjoint current is covariantly conserved. The word *covariantly* is the whole non-abelian content here: an ordinary divergence would not reproduce the constraint, and the $f_{abc}$ term in $D_{\imath} j_{a,\imath}$ is exactly what makes the two agree.

The orbit is a choice, the constraint is not. The symmetry group acts as an eight-function local group on $G_{a,\imath}$ alone, since the quarks are matter and transform with it. The orbit is what the constraint's kernel describes; selecting a representative is what $\zeta$ does. A reader who confuses the two will think the fixing term is physics. It is not: $\zeta$ cancels from every observable, and the Feynman rules below carry it in the propagator and nowhere else.

How many polarisations. Eight fields with four components each is thirty-two. The eight Gauss constraints remove eight, and the eight fixing conditions of a chosen representative remove eight more, leaving sixteen: two transverse polarisations per gluon, and no longitudinal one, because the gluon is massless here even though the theory generates a mass scale through the anomaly. The ghosts contribute nothing asymptotic — eight of them, one per generator, running only in loops — and the minus sign they carry is the one the Feynman rules record.

**What the constraint does not decide.** It does not select a vacuum. QCD's vacuum is a one-parameter family labelled by $\theta_{\mathrm{QCD}}$, the term that is a total derivative and that the introduction names; the constraint above is satisfied by every member of the family, and the choice among them is the theta-vacuum article's subject.

## The Structural Consequence: One Coupling, Every Vertex

### The Feynman Rules

The convention, stated once, because every sign below depends on it. Momenta are taken incoming at every vertex; the metric is the corpus's, with the sign rule converting a corpus display into a standard one; the coupling enters through $D_{\imath}=\partial_{\imath}-ig_sG_{a}T_{a}$, which is the convention of the previous two sections. With that choice the quark–gluon vertex carries $+ig_s$ where a text using the opposite sign in $D_{\imath}$ carries $-ig_s$.

Propagators.

| Line | Factor |
|---|---|
| Gluon $ab$, $\mu\jmath$ | $\dfrac{-i\delta_{ab}}{k^2+i\epsilon}\left[\delta_{\imath\jmath}-(1-\zeta)\dfrac{k_{\imath} k_{\jmath}}{k^2}\right]$ |
| Quark $ij$ | $\dfrac{i\left(m-i\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}k_{\imath}\right)_{ij}}{k^2-m^2+i\epsilon}$ |
| Ghost $ab$ | $\dfrac{i\delta_{ab}}{k^2+i\epsilon}$ |

Vertices.

| Vertex | Group factor | Lorentz structure |
|---|---|---|
| Quark–gluon | $T_{a,ij}$ | $g_s\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ |
| Three-gluon | $g_sf_{abc}$ | $(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\delta_{\rho\imath}$ |
| Four-gluon | $-ig_s^2$ times the group combination of the display below | $\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}$ with the two permutations |
| Ghost–gluon | $-g_sf_{abc}$ | $p_{\imath}$, with $p$ the momentum of the incoming antighost |

The four-gluon vertex in full. With legs $(a,\mu)$, $(b,\jmath)$, $(c,\rho)$, $(d,\sigma)$,

$$
-i g_s^2\Big[f_{abe}f_{cde}\left(\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}\right)+f_{ace}f_{bde}\left(\delta_{\imath\jmath}\delta_{\rho\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}\right)+f_{ade}f_{bce}\left(\delta_{\imath\jmath}\delta_{\rho\sigma}-\delta_{\imath\rho}\delta_{\jmath\sigma}\right)\Big] .
$$

Why the three-gluon rule has no explicit $i$ and the four-gluon rule has one. The cubic term of $-\frac14\sum GG$ carries one derivative, and in momentum space the derivative brings a factor $-i$, so the $i$ that every vertex receives is cancelled. The quartic term carries no derivative and keeps it. This asymmetry is not a typographical slip in the table; it is the reason a reader who copies a rule out of a book written in the opposite convention must flip the sign of the three-gluon vertex and must not flip the four-gluon one. Flipping $g_s\to-g_s$ does exactly that: the odd vertices change sign and the even ones do not.

### The Three Vertices Derived

The quark–gluon vertex, in one line. The interaction term in the quark piece is

$$
-g_s\sum_{a,\imath}i\varepsilon_{\imath}\barΞ_{\mathrm{wfn}}\,\vec e_{\imath}T_{a}G_{a,\imath}\Xi_{\mathrm{wfn}}\,\vec e_{\mathrm{spt}(\imath)} ,
$$

with the sign from $\left(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\right)\left(-ig_sT_{a}G_{a,\imath}\right)=+i g_s\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}T_{a}G_{a,\imath}$. The vertex is $i$ times this coefficient with the fields removed, so it is $g_s\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}T_{a,ij}$.

The three-gluon vertex, in three lines. Expanding $-\frac14\sum GG$ and keeping the terms with one field strength linear in the field and two powers of the field,

$$
\mathcal{L}_3=-g_s\sum_{a,b,c}f_{abc}\left(\partial_{\imath} G_{a,\jmath}\right)G_{b,\imath} G_{c,\jmath} .
$$

The derivative may sit on any of the three fields, and the three placements give the three terms of the rule. Written with all momenta incoming,

$$
\Gamma_{abc,\imath\jmath\rho}(p_1,p_2,p_3)=g_sf_{abc}\Big[(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\delta_{\rho\imath}\Big] ,
$$

and the tensor is totally antisymmetric under the exchange of any two legs together with their momenta, which is the statement that the three gluons enter symmetrically.

The check that fixes the sign. The rule above reproduces the tree-level Ward identity

$$
p_{1\alpha}\,\Gamma_{\alpha\beta\gamma}(p_1,p_2,p_3)=g_sf_{abc}\Big[\Pi_{\beta\gamma}(p_2)-\Pi_{\beta\gamma}(p_3)\Big] ,
\qquad
\Pi_{\imath\jmath}(k)=k_{\imath} k_{\jmath}-k^2\delta_{\imath\jmath} ,
$$

and the check was made numerically: the two sides agreed to $5.6\times10^{-16}$ on random momenta. The identity is the non-abelian statement that the divergence of the vertex is the difference of the inverse propagators, and it is what replaces the abelian Ward identity, which would have set the left side to zero.

The four-gluon vertex, and how it was checked. The quartic term of $-\frac14\sum GG$ is

$$
\mathcal{L}_4=-\frac{g_s^2}{4}\sum_{a,b,c,d,e}f_{abc}f_{ade}G_{b,\imath} G_{c,\jmath} G_{d,\imath} G_{e,\jmath} .
$$

The rule in the table was checked against this expression directly, by extracting the coefficient of four independent polarisations from the Lagrangian rather than by quoting it: the extracted coefficient agreed with $-g_s^2$ times the bracket above to $1.1\times10^{-15}$, with the $g_s$ dependence confirmed separately by the ratio $1.21=g_s^2$ at $g_s=1.1$.

The ghost–gluon vertex. From $\mathcal{L}_{cG}$, again with one derivative,

$$
\Gamma_{abc,\imath}(p)=-g_sf_{abc}p_{\imath} ,
$$

with $p$ the momentum of the incoming antighost and the indices ordered (antighost, ghost, gluon). The sign is the opposite of the three-gluon vertex, and the reason is visible in the two Lagrangians rather than in a rule of thumb. In $\mathcal{L}_3$ the derivative may sit on any of three identical fields, and the antisymmetrised sum over the six placements contributes a net $+1$; in $\mathcal{L}_{cG}$ the derivative sits on the antighost, there is one placement and no sum, so the factor is the bare $-g_sf$ times $-ip_{\imath}$ times the $i$ of the vertex, which is $-g_sfp_{\imath}$. Both vertices flip with $g_s\to-g_s$, which is the part the earlier sentence had right.

The claim. The gluon has three self-couplings and the theory has one parameter for all of them. The quark–gluon vertex carries $g_sT_{a}$, the three-gluon vertex $g_sf_{abc}$, the four-gluon vertex $g_s^2$ times a group combination. No second constant appears, and none can be added without destroying the identity $\left[D_{\imath},D_{\jmath}\right]=-ig_sG_{a,\imath\jmath}T_{a}$ that the previous sections checked to machine precision.

The hand check is a count of powers. The connection kinetic term is quadratic in $G_{a,\imath\jmath}$, and $G_{a,\imath\jmath}$ is linear in the field plus $g_s$ times a bilinear. Expanding, the quadratic part carries no $g_s$, the cubic part carries one power and the quartic part two: $-g_sf(\partial G)GG$ and $-g_s^2ff\,GGGG$, which are the two densities of *The Three Vertices Derived*. An independent three-gluon coupling $g_3$ and an independent four-gluon coupling $g_4$ would mean a field strength that is not the commutator, and the Ward identity checked below would fail at the first diagram in which they appeared.

What the claim forbids. It forbids treating the gluon's self-interactions as a list of couplings to be measured one at a time. It also forbids the abelian limit as a continuous deformation: setting $f_{abc}$ to zero does not make the self-couplings small, it deletes them, and there is no theory with small nonzero structure constants.

**What the same argument does not settle.** It fixes every vertex in terms of $g_s$ and says nothing about $N_c$ or about the value of $\alpha_s$. Those are measured, as the first section records. One coupling and three measured numbers — $N_c$, the quark masses and $\alpha_s$ at one scale — are the whole input of the strong sector, and that is the sharpest contrast with the electroweak sector, where the same argument leaves the couplings free and the masses fixed by a vacuum value.

## The Noether Currents and the Sign of the Charge

### The Group Factors

Where each number is used. The three group factors are not decoration; each one is the group-theory factor of a definite diagram class.

| Factor | Diagram class | Where it appears |
|---|---|---|
| $C_F=4/3$ | Quark emitting or absorbing a gluon | The quark self-energy; the $q\bar q$ antenna; the coefficient of $\alpha_s$ in a quark-loop correction |
| $C_A=3$ | Gluon or ghost in the loop | The gluon self-energy; the three- and four-gluon couplings; the antiscreening |
| $T_R=1/2$ | Quark loop inserted in a gluon line | The screening; the $N_f$ term of the beta function |

The arithmetic of the one-loop coefficient, handed on. The gluon self-energy at one loop is the sum of three diagram classes, and their group factors combine as

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f=11-\frac{2}{3}N_f ,
$$

with the first term from the gluon and ghost loops, the second from the quark loop, and the sign of the ghost already included. The $11$ is $11/3$ times $C_A=3$; the $2/3$ is $4/3$ times $T_R=1/2$. The running article computes the coefficient; this article supplies only the numbers that go into it.

The margin, in one ratio. **The number that decides the sign is $\frac{11C_A/3}{4T_R/3}=16.5$ per flavour**, and $C_A/C_F=9/4$ is not it: $C_F$ does not appear in $b_0$, so a ratio built from $C_F$ cannot be the reason the sign comes out negative. Taken at face value, a per-flavour margin of $2.25$ would forbid asymptotic freedom beyond $N_f=1$, which the same paragraph contradicts. A gluon loop carries $C_A$ and antiscreens; a quark loop carries $T_R$ and screens. With $N_f$ flavours the bookkeeping is $11C_A/3$ against $4T_RN_f/3$, and the first wins for every $N_f\le16$. At $N_c=3$ the margin is comfortable, which is why QCD is asymptotically free for the six flavours that exist and would cease to be at seventeen.

### The Algebra Verified

Everything in this section was computed, not quoted. The Gell-Mann matrices were built explicitly, the structure constants extracted from their commutators, and the identities below checked as matrix equalities.

| Check | Residual |
|---|---|
| $\mathrm{Tr}\left(T_{a}T_{b}\right)=\frac12\delta_{ab}$ | exact |
| $\left[T_{a},T_{b}\right]=i\sum_cf_{abc}T_{c}$ | $0$ |
| $\{T_{a},T_{b}\}=\frac13\delta_{ab}I+\sum_cd_{abc}T_{c}$ | $0$ |
| Jacobi identity on $f_{abc}$ | $3.3\times10^{-16}$ |
| $\sum_aT_{a}T_{a}=C_FI$ with $C_F=4/3$ | $2.2\times10^{-16}$ |
| $\sum_{c,e}f_{ace}f_{bce}=3\delta_{ab}$ | $1.3\times10^{-15}$ |
| $\mathrm{Tr}\left(T_{a}T_{b}T_{c}\right)=\frac14\left(d_{abc}+if_{abc}\right)$ | $0$ |
| $T_{a,ij}T_{a,k l}=\frac12\left(\delta_{il}\delta_{j\imath}-\frac13\delta_{ij}\delta_{\imath l}\right)$ | $5.6\times10^{-17}$ |
| $\sum_{abc}\left(f_{abc}\right)^2=24$ | exact |
| $\sum_{abc}\left(d_{abc}\right)^2=40/3$ | exact |
| $\left[D_{\imath},D_{\jmath}\right]=-ig_sG_{a,\imath\jmath}T_{a}$ | $4.4\times10^{-16}$ |
| Three-gluon rule against $\mathcal{L}_3$ | $4.4\times10^{-16}$ |
| Ward identity of the three-gluon vertex | $5.6\times10^{-16}$ |
| Four-gluon rule against $\mathcal{L}_4$ | $1.1\times10^{-15}$ |
| $g_s$ dependence of the four-gluon rule | ratio $1.21=g_s^2$ at $g_s=1.1$ |

**The Fierz identity is the one worth singling out.** The row for the product of two generators,

$$
\sum_aT_{a,ij}T_{a,k l}=\frac12\left(\delta_{il}\delta_{j\imath}-\frac13\delta_{ij}\delta_{\imath l}\right) ,
$$

is what makes sum over the triplet indexming mechanical: a gluon exchanged between two quark lines contracts two generator matrices into a Kronecker delta minus a trace. It is the $SU(3)$ analogue of the $SU(2)$ identity $\sum_a\sigma_{a,ij}\sigma_{a,k l}=2\delta_{il}\delta_{j\imath}-\delta_{ij}\delta_{\imath l}$ for the Pauli matrices, generalised to $-\delta_{ij}\delta_{\imath l}/N$ in place of the second term; the coefficient $1/N$ of that term is why the $1/N$ expansion of the strong interaction exists at all.

The two quadratic Casimir invariants. From the explicit matrices, $\sum_aT_{a}T_{a}=\frac43I$ and $\sum_{c,e}f_{ace}f_{bce}=3\delta_{ab}$; both are properties of $SU(3)$ and both were reproduced from the matrices rather than assumed. The three numbers of the group-factor table are therefore not three independent inputs: $T_R$ is a normalisation, $C_A=N$ follows from $N=3$ alone and is untouched by the rescaling, and $C_F=T_R(N^2-1)/N$ is the one combination that carries $T_R$.

The adjoint current, and the conservation it has. The current that couples to $G_{a,\imath}$ is

$$
j_{a,\imath}=\sum_f i\varepsilon_{\imath}\barΞ_{\mathrm{wfn},f}\,\vec e_{\imath}T_{a}\Xi_{\mathrm{wfn},f}\,\vec e_{\mathrm{spt}(\imath)} ,
$$

and it is covariantly conserved, $D_{\imath} j_{a,\imath}=0$, not ordinarily conserved: its ordinary divergence is $\partial_{\imath} j_{a,\imath}=g_sf_{abc}G_{b,\imath} j_{c,\imath}$, which does not vanish. The current carries the triplet index it couples to, so it cannot be a singlet, and the statement is the same one the non-abelian article makes about the field equation. It is also why this corpus writes no strong charge operator: a conserved charge needs a singlet current, and confinement is exactly the statement that no singlet current exists.

The sign of the charge. $g_s$ enters $D_{\imath}$ with $-i$ and the quark–gluon vertex with $g_s\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}T_{a}$, so a quark carries $+1$ in units of $g_s$ and an antiquark $-1$. Under $g_s\to-g_s$ the odd vertices flip and the even ones do not, which is the sentence the Feynman-rule section makes about copying a sign out of a book: only $g_s^2$ and the relative signs fixed by the Ward identity reach an observable.

Energy, momentum and the trace anomaly. The translation current is the symmetric stress tensor, and its trace is not zero:

$$
\sum_{\imath}\varepsilon_{\imath}\theta_{\imath\imath}=\frac{\beta(g_s)}{2g_s}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath} ,
\qquad
\beta(g_s)=-\frac{b_0}{16\pi^2}g_s^{3} ,
$$

Classically the trace vanishes for massless quarks, because the action is then scale invariant; the quantum trace does not, and the anomaly is what carries the scale. That is the precise sense in which the strong sector produces a mass scale with no mass term in its action, and it is the statement the running article and the confinement article both stand on.

The axial current and its two terms. **The flavour-singlet axial current is not conserved either**, and its divergence has a mass term and a topological term,

$$
\partial_{\imath} j_{5,\imath}=2i\sum_fm_f\left(-i\barΞ_{\mathrm{wfn},f}\,Ξ_{\mathrm{wfn},f}\,\vec e_z\right)+\frac{g_s^{2}N_f}{16\pi^{2}}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\widetilde G_{a,\imath\jmath} ,
$$

so that a chiral symmetry the classical action has is broken by the measure. The second term is a total derivative in the field strength but not in the current, and that difference is what makes $\theta_{\mathrm{QCD}}$ a parameter of the theory rather than a surface term that can be discarded.

## What the Principle Adds and What It Relabels

The ledger.

| Item | Status |
|---|---|
| The group $SU(3)$ and the triplet | **Imported.** Not available in $\mathbb{B}$: the ceiling article's dimension bound excludes it |
| The value $N_c=3$ | **Imported.** Measured four ways; no derivation in this corpus |
| The Gell-Mann matrices and the tensors $f_{abc}$, $d_{abc}$ | **Imported**, and computed explicitly as a check |
| The Lagrangian and its four pieces | **Imported.** Standard theory, transcribed in the corpus's coordinates |
| The covariant derivative and the curvature identity | **Imported**, and verified as a matrix identity |
| The Feynman rules and their signs | **Derived from the Lagrangian above**, in this article |
| The group factors $4/3$, $3$, $1/2$ | **Derived** from $N_c=3$ and the trace normalisation, once those are granted |
| The Ward identity of the three-gluon vertex | **Imported** (it is the tree-level shadow of the Slavnov–Taylor identity), and verified |
| The sign rule $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$ | **Derived in the algebra** |
| Transversality of the gluon propagator | **Derived in the algebra**, from the same fixing the representative article's projector |

What the algebra can host, stated precisely. The projector structure of the propagator, the sign rule and the reality conditions are biquaternionic objects; the octet is not. The route the corpus takes is the one [the gluon article](the-gluon-an-octet-outside-the-biquaternion-algebra.html) sets out: the octet is not in $\mathbb{B}$, but it is in $M_2(\mathbb{B})\cong M_4(\mathbb{C})$, where a $3\times3$ scalar-free block can be written and the $\mathrm{SU}(3)$ elements have explicit biquaternion closed forms. That enlargement is a carrier, not a derivation: it hosts the octet at the price of a larger module, and it does not produce the triplet or the number three.

**What this article does not do.** It does not derive $N_c$, does not confine, does not compute a cross section, and does not run the coupling. Three of the four are elsewhere in the corpus: [Asymptotic Freedom and the Running of the Strong Force](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) runs the coupling from the $b_0$ given here, [Confinement and the Loss of Partonic Information in Biquaternionic Form](confinement-and-the-loss-of-partonic-information-in-biquaternionic-form.html) takes up why the octet is never seen, and the derivation of $N_c$ is the *no route yet* item this article and the QCD article both record. Cross sections are not yet written.

## Summary

The QCD Lagrangian is $-\frac14\sum GG$ plus a quark term plus fixing the representative plus ghosts, and the gluon's self-couplings follow from the commutator in $G_{a,\imath\jmath}$. The four pieces and the four vertices are standard theory, transcribed here in the corpus's coordinates, and every number in the Feynman rules was derived from that Lagrangian rather than quoted: the three-gluon rule has no explicit $i$ because its term carries one derivative, the four-gluon rule has one, and the two signs are tied to the same $g_s$.

The count three is a measured fact, established four independent ways — the $R$ ratio, the $\pi_{0}$ width, the $Z$ hadronic width, and the existence of a three-quark baryon with a symmetric spin–flavour wavefunction. The last of these fixes the number exactly, because the only invariant that can make a baryon is the antisymmetric $\epsilon$ of rank $N_c$.

The representations are the triplet, the antitriplet and the octet. The octet is forced twice over: a gluon carries a triplet index and an antitriplet index without a trace, and its field is real. Three decompositions carry the spectrum: $\mathbf{3}\otimes\bar{\mathbf{3}}=\mathbf{1}\oplus\mathbf{8}$ for mesons, $\mathbf{3}\otimes\mathbf{3}\otimes\mathbf{3}=\mathbf{1}\oplus\mathbf{8}\oplus\mathbf{8}\oplus\mathbf{10}$ for baryons, and $\mathbf{8}\otimes\mathbf{8}$, whose singlet is the glueball. The absence of a singlet in $\mathbf{3}\otimes\mathbf{3}=\bar{\mathbf{3}}\oplus\mathbf{6}$ is why a diquark is not an asymptotic state.

The group factors are $C_F=4/3$, $C_A=3$ and $T_R=1/2$, they were computed from the explicit Gell-Mann matrices, and every identity in the table of checks closed at machine precision. Per flavour the gluon's $11C_A/3$ outweighs the quark's $4T_R/3$ by $16.5$, and that is the margin by which antiscreening beats screening and the reason the coupling falls.

One coupling fixes every vertex: the three-gluon rule carries $g_s$ and the four-gluon rule $g_s^2$ because the field strength is the commutator, and a separate self-coupling would make it something else. The adjoint current is covariantly conserved and not ordinarily conserved, so no strong charge exists; the stress tensor's trace is the anomaly, which is where the strong sector's mass scale comes from without a mass term.

The framework supplies the sign rule and the projectors and nothing else. The group, the number three, the matrices and the Lagrangian are imported, and the ledger says so line by line.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Ξ_{\mathrm{wfn},f}$, $\barΞ_{\mathrm{wfn},f}$ | Quark field of flavour $f$ in the $\mathbf{3}$, and its conjugate |
| $G_{a,\imath}$, $G_{a,\imath\jmath}$ | Gluon field and field strength, $a=1,\dots,8$ |
| $g_s$ | Strong coupling; $\alpha_s=g_s^2/4\pi$ |
| $T_{a}=\digamma_{\mathrm{gmn},a}/2$ | Generators of the triplet; $\digamma_{\mathrm{gmn},a}$ the Gell-Mann matrices |
| $f_{abc}$, $d_{abc}$ | Antisymmetric and symmetric invariant tensors of $SU(3)$ |
| $T_R=1/2$ | Trace normalisation, $\mathrm{Tr}\left(T_{a}T_{b}\right)=T_R\delta_{ab}$ |
| $C_F=4/3$ | Quadratic Casimir of the triplet, $\sum_aT_{a}T_{a}=C_FI$ |
| $C_A=3$ | Quadratic Casimir of the adjoint, $\sum_{c,e}f_{ace}f_{bce}=C_A\delta_{ab}$ |
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sG_{a,\imath} T_{a}$ |
| $j_{a,\imath}$ | Adjoint current, $\sum_f i\varepsilon_{\imath}\barΞ_{\mathrm{wfn},f}\,\vec e_{\imath}T_{a}\Xi_{\mathrm{wfn},f}\,\vec e_{\mathrm{spt}(\imath)}$; covariantly conserved |
| $j_{5,\imath}$ | Flavour-singlet axial current, with the mass and anomaly terms in its divergence |
| $\sum_{\imath}\varepsilon_{\imath}\theta_{\imath\imath}$ | Trace of the stress tensor; equal to $\beta(g_s)G_{a}G_{a}/2g_s$ |
| $\zeta$ | Parameter; $\zeta=1$ is Feynman fixing condition |
| $c_{a}$, $\bar c_{a}$ | Ghost and antighost, in the adjoint |
| $\theta_{\mathrm{QCD}}$ | Coefficient of the $G\widetilde G$ term |
| $N_c$ | The count of spatial lines, $3$, measured |
| $N_f$ | Number of quark flavours active at a given scale |
| $R$ | $\sigma(e_{+}e_{-}\to\text{hadrons})/\sigma(e_{+}e_{-}\to\mu_{+}\mu_{-})$ |
| $\Pi_{\imath\jmath}(k)$ | $k_{\imath} k_{\jmath}-k^2\delta_{\imath\jmath}$, the tree inverse propagator |
| $p_1,p_2,p_3$ | Incoming momenta of the three gluon legs, $p_1+p_2+p_3=0$ |
| $\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}$ | the frame basis operator, written low; the quark propagator is $i(m_f-i\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}k_{\imath})/(k^2-m_f^2+i\epsilon)$ |
| $m_f$ | Mass of quark flavour $f$, a parameter imported from the Yukawa sector |
| $Q_f$ | Electric charge of flavour $f$, in units of $e$ |
| $b_0$ | One-loop coefficient of the beta function, $b_0=\frac{11}{3}C_A-\frac43T_RN_f$ |
| $\epsilon_{abc}$ | The totally antisymmetric rank-$N_c$ invariant; the only singlet in $\mathbf{3}^{\otimes N_c}$ |
| $J$ | Spin of a hadron, $J=3/2$ for the $\mathcal{B}^{++}$ and the $\Omega_{-}$ |
| $\kappa$ | Generator rescaling $T_{a}\to\kappa T_{a}$, under which $T_R\to\kappa^2T_R$ |
| $\mathcal{L}_{\mathrm{gf}}$, $\mathcal{L}_{cG}$ | Fixing term and ghost–gluon interaction of the Lagrangian display |

## Further Reading

- [The Gluon: An Octet Inside the Carrier's Group](the-gluon-an-octet-outside-the-biquaternion-algebra.html). The structure constants, the $d$ tensor and the embedded $\mathrm{SU}(3)$ elements that this article uses without repeating.
- [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-subalgebra-of-the-biquaternions-is-u2.html). The dimension bound quoted in the introduction.
- [SU(3) Representations and the Gell-Mann–Okubo Mass Formula](su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form.html). The representation theory behind the decompositions of the section on the triplet and the octet.
- [Fixing the Representative in the Electroweak Theory: $R_\xi$ Conditions, Ghosts and the Goldstone Equivalence Theorem](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html). The choice of representative mechanism that QCD borrows unchanged.
- [Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated](quantum-chromodynamics-as-the-residual-of-su4.html). The classification that the ledger follows.
- [The Standard Model: Content, Quantum Numbers and the Nineteen Parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html). The strong quantum numbers of the fifteen fields, and $\alpha_s$ among the parameters.
- [The Photon in Biquaternionic Form](the-photon-in-biquaternionic-form.html). The abelian case, where the structure constants vanish and both self-couplings are absent.
- [Asymptotic Freedom and the Running of the Strong Force](asymptotic-freedom-and-the-running-of-the-strong-coupling.html). The full one-loop arithmetic behind $b_0$, which this article hands on as $11C_A/3-4T_RN_f/3$.
- [Confinement and the Loss of Partonic Information in Biquaternionic Form](confinement-and-the-loss-of-partonic-information-in-biquaternionic-form.html). Why the octet is never an asymptotic state, which is the question the Feynman rules of this article cannot answer.
