# __The Phase Has a Screening Length After All__

----> <a href="../articles_physics_simplified/the-phase-has-a-screening-length-after-all_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The corpus says the primordial phase has no Debye length. The statement is short, it is repeated,
and it is wrong as a statement about the phase. What exactly does it say, and what appears when the condition it
silently assumes is dropped?

**The claim.** The corpus's "no Debye length above $M_{\mathrm{VR}}$" is a statement about $g_4=0$. The free
connection gas has no screening because screening is a response to a coupling, and with the coupling zero there is no
response. At $g_4\neq0$ and $T\gg\mu_\Xi$ a Debye mass appears, $m_D^{2}\propto g_4^{2}T^{2}$, and with it a length
$\lambda_D\sim1/(g_4T)$: the only length the phase has besides the Compton wavelength. Its endpoint, at temperatures
above every mass, is a three-dimensional effective theory.

**The answer.**

$$
\boxed{\;m_D^{2}=\Bigl(\tfrac13 C_A+\cdots\Bigr)g_4^{2}T^{2},\quad C_A=4,
\qquad
\lambda_D=\frac{1}{\sqrt{\tfrac13 C_A+\cdots}\,g_4T}\sim\frac{1}{g_4T},\qquad
\lambda_D\approx8\times10^{-22}\ \mathrm{m}\ \text{at }T=M_{\mathrm{VR}}\;}
$$

The number is the adjoint contribution alone, evaluated at $g_4=0.854$ and $T=250\ \mathrm{TeV}$; the fermion and
scalar terms add to the coefficient under the root and shorten the length a little.

**What this article is not.** It is not a computation of the full Debye mass in this model; the coefficient is given
by its adjoint part and the matter terms are named as additions. It is not a claim that the phase screens
magnetically, which it does not, and it is not the plasma-frequency article, which is the same physics at
$\omega\neq0$. It is a correction of one sentence and a statement of what replaces it.

**Standing.** Eleven rows, seven vertex types, ten constants. The only constant with a value is $g_4$, imported at
$M_X$; the two scalar masses have no values, but the limit $T\gg\mu_\Xi$ uses only the inequality, so the article
needs no number for $\mu_\Xi$. The temperature is a process quantity and is not a parameter of the density. The
count 46 massless components of 62 is exact, and it is the reason the screening is strong.

## What the Corpus Actually Says

The sentence in question is about the free connection gas.

**Its content.** At $g_4=0$ the fifteen connections are fifteen independent free fields. A free field has no
self-interaction, so a test charge placed in the gas polarises nothing: there is no induced charge density, no
screened potential, and no screening length. The statement is true, and it is a statement about the force-free case,
which is a case and not the phase.

**What it leaves out.** The phase's $g_4$ is not zero. It is $0.854$ at $M_X$ and $0.412$ at $M_P$, and the whole
coupling article is about how it runs. At any nonzero coupling the temporal component of the connection acquires a
thermal mass, and the thermal mass is the screening length's inverse.

| case | $g_4$ | screening? | why |
|---|---|---|---|
| force-free | $0$ | no | no response: a free field does not polarise |
| the phase | $0.854$ at $M_X$ | yes | the temporal mode gets a thermal mass |
| the phase at $T\ll\mu_\Xi$ | $0.854$ | Boltzmann-suppressed | the carriers are heavy |
| the phase at $T\gg\mu_\Xi$ | $0.854$ | yes, and classical | $\lambda_D\gg$ the interparticle spacing |

The third row is the one the corpus's sentence is really about, read the other way: at temperatures below the scalar
mass the scalars are Boltzmann-suppressed and only the massless 46 screen, which is still screening. The fourth row
is the corner.

**Why the sentence survives in the corpus.** It is a statement about the *free* theory, and the free theory is a case
the corpus takes seriously. The error is not the sentence's truth; it is its scope. Written as "the phase has no
screening length", it says more than it means. Written as "the free connection gas has no screening length", it is
correct and uninteresting.

## The Debye Mass From the Temporal Mode

Screening in a gauge theory at finite temperature is the physics of the static mode of $A_0$.

**The Matsubara picture.** At temperature $T$ the Euclidean time is compact with circumference $1/T$, and each field
is expanded in Matsubara frequencies. The connection's temporal component has frequencies $2\pi nT$; the $n=0$ mode
is static and the $n\neq0$ modes are heavy, with masses of order $T$. Screening is a property of the static mode, and
the heavy modes are what generate its mass.

**The mass.** The static mode's self-energy at one loop is proportional to $g_4^{2}T^{2}$ times a group factor. The
group factor is positive, so the mass is real and the potential is screened:

$$
m_D^{2}=g_4^{2}T^{2}\Bigl(\tfrac13 C_A+\tfrac16 N_f+\cdots\Bigr),
\qquad
C_A=4,\quad N_f=4 .
$$

The $\tfrac13C_A$ is the adjoint's contribution — the connections screening themselves — and it is the largest term.
The $\tfrac16N_f$ is the fundamental fermions'; the scalars add a further term of the same order. Every contribution
is positive, because every species with a coupling to $A_0$ screens it.

**The length.** The Debye length is the inverse of the screening wavenumber.

$$
\lambda_D=\frac{1}{m_D}=\frac{1}{\sqrt{\tfrac13C_A+\cdots}\,g_4T}.
$$

At $T=M_{\mathrm{VR}}=250\ \mathrm{TeV}$ and $g_4=0.854$, the adjoint term alone gives
$\lambda_D\approx8\times10^{-22}\ \mathrm{m}$. It is a length built from $g_4$ and $T$ and from no mass.

**Why the coefficient is not printed exactly.** The matter terms require the scalar Dynkin index and the fermion
multiplicity, both of which the corpus has, but the full one-loop coefficient also depends on the renormalisation
scheme and on which heavy modes are kept. The article's claim is the scaling, $m_D^{2}\propto g_4^{2}T^{2}$, and the
scaling is scheme independent. The number $8\times10^{-22}\ \mathrm{m}$ is the adjoint term's, and it is labelled as
such.

## What Screens

Screening is a count of charged carriers, and the phase has a large one.

| sector | states | representation | mass at $T\gg\mu_\Xi$ | screens $A_0$? |
|---|---|---|---|---|
| connections | $30$ | adjoint $\mathbf{15}$ | $0$ | yes, and it is the largest term |
| Weyl fields | $16$ | $\mathbf4\oplus\bar{\mathbf4}$ | $0$ | yes |
| scalars | $16$ | $\mathbf{15}\oplus\mathbf1$ | $\approx0$ | yes |

Forty-six of the phase's 62 real components are massless, and the remaining sixteen have a mass $\mu_\Xi$ that the
limit $T\gg\mu_\Xi$ makes negligible. So at the corner every component of the phase screens, and the Debye mass is
built from the entire content.

**The contrast with the corpus's other count.** The same 46-of-62 count appears in the refusal of $v/c\to0$: a
massless population moves at $c$ and has nothing to slow down. Here the same count does the opposite work: a massless
population screens, and the more of it there is the shorter the screening length. One count, two consequences, and
neither is a coincidence. The massless carriers are the reason the phase is hard to slow *and* the reason it screens
well.

**What does not screen.** Nothing in the phase is neutral under the one group, because $\mathrm{SU}(4)$ is simple and
every field is in a nontrivial representation except the trace direction of the scalar, which is a singlet and does
not screen at leading order. That is the only exception, and it is one component of sixteen.

## One Number, Two Lengths

The phase has two lengths at the corner, and they behave oppositely.

| length | formula | depends on | as $T$ rises |
|---|---|---|---|
| Compton | $\bar\lambda_C=h/2\pi\mu_\Xi c$ | the mass alone | fixed |
| Debye | $\lambda_D\sim1/(g_4T)$ | the temperature and the coupling | falls as $1/T$ |

**Where they cross.** Set $\lambda_D=\bar\lambda_C$:
$\sqrt{\tfrac13C_A}\,g_4T=\mu_\Xi$, so the crossing is at $T\sim\mu_\Xi/(\sqrt{\tfrac13C_A}\,g_4)\approx\mu_\Xi$. The
crossing sits at the corner's own boundary, which is the limit's consistency condition $T\gg\mu_\Xi$. That is not an
accident: the Debye length is shorter than the Compton wavelength exactly when the temperature is above the mass, and
that is exactly when the heavy scalars can be treated as light carriers.

**Why this is the only second length.** A length needs a scale. The phase's scales are $\mu_\Xi$ (the Compton length)
and $T$ (the Debye length). Above $M_{\mathrm{VR}}$ there is no other: the coupling is dimensionless, the quartics are
dimensionless, and the only other scale in the problem is the cut-off $\Lambda$, which is not a parameter of the
phase. So the phase has one intrinsic length and one thermal length, and the thermal one is the subject of this
article.

**What the corpus's other length statements are.** The Compton wavelength is quoted at $M_{\mathrm{VR}}$ as
$5.0\times10^{-21}\ \mathrm{m}$; the Casimir length of the free layer is an apparatus length and not a phase length;
the confinement scale does not exist because nothing confines. The Debye length fills the one slot that was empty.

## The Endpoint Is Three-Dimensional

The high-temperature corner's endpoint is not a limit of the four-dimensional theory's Feynman rules. It is a
different theory in three dimensions, and the dictionary is short.

**The reduction.** At $T\gg\mu_\Xi$ the nonzero Matsubara modes have masses of order $T$, so they are heavy and can be
integrated out. What remains is the static mode of every field, living in three dimensions. The temporal component of
the connection becomes a scalar in the adjoint, with a mass $m_D$; the spatial components remain a three-dimensional
connection; the fermions have no static mode at all, because their Matsubara frequencies are half-integers and none
is zero.

| four-dimensional object | three-dimensional image | coupling or mass |
|---|---|---|
| $A_{\imath}$, spatial | $A_{i}^{(3)}$ | $g_3^{2}=g_4^{2}T$ |
| $A_{0}$ | an adjoint scalar | $m_D^{2}\propto g_4^{2}T^{2}$ |
| $\Xi$ | a scalar | $\mu_3^{2}=\mu_\Xi^{2}+\cdots$ |
| quartic $\lambda$ | $\lambda_3=\lambda T$ | same $\lambda$, new dimension |
| Weyl fields | absent | no zero mode |

**What the dictionary says.** The three-dimensional theory is the phase's own content with the fermions removed and
the couplings rescaled by powers of $T$. It is a super-renormalisable theory with a dimensionful gauge coupling, and
its infrared behaviour is the phase's infrared behaviour at high temperature. The reduction is not an approximation
to the four-dimensional theory in the sense of a truncation of the density; it is the statement that the heavy modes
decouple, which is the same statement as the Debye mass's existence.

**Why the fermions leave.** A fermion's Matsubara frequencies are $(2n+1)\pi T$, so there is no $n=0$ mode. At
$T\gg\mu_\Xi$ the lightest fermion mode has mass $\pi T$, which is heavy, and the fermions are integrated out with the
other nonzero modes. The three-dimensional theory is bosonic. This is the one place in the phase where the fermion
content drops out for a reason other than the choice of zero mass.

**What the endpoint does not say.** It does not say the phase becomes three-dimensional in any dynamical sense. The
fourth dimension is still there; it is short. The reduced theory is the correct description of distances long
compared with $1/T$, and that is the regime the Debye length lives in.

## What This Article Adds

The corpus asserts that the phase has no screening length and never qualifies the assertion. This article qualifies
it: the statement is about $g_4=0$, and at the phase's actual coupling the temporal mode acquires
$m_D^{2}\propto g_4^{2}T^{2}$, giving $\lambda_D\sim1/(g_4T)$, about $8\times10^{-22}\ \mathrm{m}$ at
$T=M_{\mathrm{VR}}$ for the adjoint term alone. It is the only length the phase has besides the Compton wavelength,
the two cross at the corner's own boundary, and the corner's endpoint is a three-dimensional theory with the fermions
removed. The phase screens, and the sentence that said it did not was a sentence about the force-free case.

## Notation

| symbol | meaning |
|---|---|
| $m_D$ | the Debye mass, the thermal mass of the static $A_0$ |
| $\lambda_D$ | $1/m_D$, the Debye screening length |
| $C_A=4$ | the adjoint quadratic Casimir of $\mathrm{SU}(4)$ |
| $N_f=4$ | Dirac fermions, the eight Weyl fields paired |
| $T$ | the temperature; a process quantity, not a phase parameter |
| $g_3$ | the three-dimensional coupling, $g_4\sqrt{T}$ |
| $\bar\lambda_C$ | the reduced Compton wavelength of the scalars |

## Further Reading

- [Debye Screening: $\lambda_D$ and Where $h$ Re-enters a Classical Length](debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length.html). The classical screening length, and the degenerate crossover to the Thomas–Fermi length.
- [Electric Screening Without Magnetic Screening: The Corner's One Classical Length](electric-screening-without-magnetic-screening-the-corner-s-one-classical-length.html). Why only the electric sector screens, which is what makes $A_0$ the carrier here.
- [The Primordial Coupling: $b_0=34/3$, Asymptotic Freedom, and $\alpha_4$ Falling to $0.0135$](the-primordial-coupling.html). The value of $g_4$ used in the numerical estimate.
- [The Content Above $M_{\mathrm{VR}}$: Fifteen Connections, Eight Weyl Fields and One Hermitian Scalar](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The 62 components and the 46 massless ones that screen.
- [Forty-Six of Sixty-Two: Why $v/c\to0$ Has Nothing to Slow Down](forty-six-of-sixty-two-why-v-over-c-has-nothing-to-slow-down.html). The same count read as a refusal rather than as a screening length.
- [The Truncated Action Above $M_{\mathrm{VR}}$: Eleven Rows as a Ceiling, Four Operators Above It, and Three Kinds of Absence](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html). What the cut-off is, and why it is not a third length.
