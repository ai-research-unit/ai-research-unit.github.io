# __The Derivative Cut: What $p/\Lambda\to0$ Deletes, Why $\Lambda$ Is the One Symbol the Standard Model Cannot Value, and the Number It Would Print__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, whose row 5 this note expands, and to *Local and Low Energy: The Derivative Cut and the Fermi Theory*, whose
argument it extends without repeating.

## Introduction

**The subject.** The fifth corner, the decoupling limit, $p/\Lambda\to0$. It is the corner the whole Standard Model is written in, it is the
only one whose distance is unknown, and it is the only one whose error bar is a symbol rather than a number.

**The claim.** The cut does three things at once, and the corpus normally states only the first. It deletes every
operator of dimension five and above. It *produces* the eight lines, because the census condition $d\le4$ is the
truncation restated. And it leaves a blank: $\Lambda$ appears in none of the forty-nine rows and none of the nineteen
parameters, so the theory cannot value the scale it was cut at.

**The answer.**

$$
\boxed{\;\mathcal{L}=\mathcal{L}^{(4)}+\sum_{d\ge5}\frac{C_i}{\Lambda^{\,d-4}}\,\mathcal{O}_i\;\xrightarrow{\;p/\Lambda\to0\;}\;\mathcal{L}^{(4)},\qquad \Lambda\in\text{none of the 19}\;}
$$

**Why a note is needed.** The endpoint is zero and the arithmetic is trivial, so the corner looks like the easiest of
the seven. It is the hardest to state, for three reasons. First, it is a truncation of a truncation: the $d\le4$ part
is itself a truncation at leading order, and the residual $d\le4$ theory has a second, larger error bar from the
propagators it collapsed. Second, its scale is the one quantity in the note that is a symbol, so every claim about
its accuracy is conditional. Third, the same letter $\Lambda$ names a second, unrelated object — the transmuted QCD
scale — and the two are routinely confused.

**The plan.** §1 fixes the coordinate and the endpoint. §2 shows that the cut is the premise of the Lagrangian and
not a neighbour of it. §3 counts the tower. §4 is the arrow, with the Fermi theory as the archetype. §5 is the
blank. §6 separates the two $\Lambda$'s. §7 lists what the corner cannot do. §8 is fourteen worked examples with
numbers. §9 collects the bounds in one table. §10 says what one measurement would change. §11 is the checks.

## 1. The coordinate, the endpoint, the count

### 1.1 The definition

A process supplies a momentum $p$. The theory supplies no second scale below $M_{VR}$, so the only scale the tower
can be cut at is one the theory does not name. Write it $\Lambda$ and form

$$
\frac{p}{\Lambda}\;\longrightarrow\;0\qquad\text{equivalently}\qquad \Lambda\to\infty\ \text{at fixed }p .
$$

The endpoint is zero, so the corner sits beside the other six in the note's convention. Infinity is the same
statement with the ratio inverted, and it is written as $\Lambda\to\infty$ only when the sentence needs the tower's
own language.

**The dimension.** $p$ and $\Lambda$ are both momenta, so the ratio is a pure number. That is the first thing the
corner has that the short-wavelength row does not: a pure number, where that row's rejected writing was a length.

### 1.2 What the move leaves alone

The move holds the content and the couplings fixed. The gauge group stays the Standard Model's, the vacuum stays
broken by the doublet, and the nineteen parameters keep their values. What changes is the *class of terms* the
Lagrangian is allowed to contain.

| object | before the cut | after the cut |
|---|---|---|
| lines | 8 | 8 |
| rows | 49 | 49 |
| vertices | 53 | 53 |
| parameters | 19 | 19 |
| operators of dimension $\ge5$ | all of them | none |

**The count is the definition.** A corner leaves the count at nineteen; a move that changes the count lives on the
other axis, §8 of the note. This corner passes that test, which is why it is a corner and not a case.

### 1.3 The three statements the cut makes

The cut is usually stated as the first alone. The other two are consequences, and they are the ones that carry the
philosophical weight.

1. **Deletion.** Every operator of dimension five and above is removed. The Weinberg neutrino-mass term, the
   four-fermion contact terms, the dipole moments, the $H^\dagger H\,F_{\mu\nu}F_{\mu\nu}$ operators and the whole
   SMEFT tower go.
2. **Production.** The condition $d\le4$ is the truncation restated. The eight lines are not "the theory" with a
   tower attached; they are the tower's leading order, kept and named.
3. **Silence.** The cut names a scale and does not value it. The theory that results is complete at $d\le4$ and
   says nothing about where its own truncation sits.

**Why the third is not a defect of exposition.** It is a property of the density. A parameter is a coefficient the
Lagrangian carries; $\Lambda$ is a scale at which the Lagrangian is replaced. The forty-nine rows contain the first
kind and not the second, and no manipulation of the rows produces it.

## 2. The cut is the premise, not a neighbour

### 2.1 The census rule is the limit

The category admits a piece when it is a Lorentz scalar, invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{em}$,
built from the broken-phase fields, and of mass dimension at most four. The fourth condition is this corner, applied
once to every row.

**So the corner is prior to the list.** It is not a move performed on a finished Lagrangian; it is the rule that
decided which Lagrangian was written. That is why the note says this corner is the premise of the expression and not
merely a neighbour of it, and why the primordial note's version of the same sentence says the cut is arrived at
before the reader grants anything.

### 2.2 Renormalisability is the cut in another language

A renormalisable Lagrangian is a derivative cut taken at $\Lambda\to\infty$ and then truncated at dimension four.
The two phrases name one act.

**Proof, one line.** A coupling of an operator of dimension $d$ has dimension $4-d$. If $d\le4$, the coupling is
dimensionless or has positive mass dimension, and the theory is renormalisable in the standard counting. If $d\ge5$,
the coupling has negative mass dimension and the theory is non-renormalisable, which means the cut is at a finite
scale and the tower is the sequence of counterterms.

**What follows.** "The Standard Model is renormalisable" and "the Standard Model is an effective field theory at
leading order" are the same sentence. The first is the technical statement, the second is the physical one, and the
corner is the bridge.

### 2.3 The strongest objection

**Objection.** A renormalisable theory needs no $\Lambda$, so the cut is empty and the corner is a figure of speech.

**Answer.** The cut is not empty; it is a choice of which coefficients are zero. The most general Lagrangian of the
eight-line content contains every $d\ge5$ operator with an arbitrary coefficient. Renormalisability is the statement
that all of them vanish. A vanishing coefficient is a value like any other, and the value is not forced by the
symmetries: the Weinberg operator is invariant under the whole gauge group and is set to zero by hand in the minimal
model, which is exactly why neutrino mass is a prediction of the cut and not of the group.

**The test.** Add the Weinberg operator with coefficient one and $\Lambda=3.2676\times10^{-5}$. Nothing in the
gauge symmetry forbids it. The theory is still consistent. The only thing that changes is that neutrinos acquire
masses of the observed size. The cut, not the symmetry, is what made them massless.

### 2.4 The cut inside the cut

The $d\le4$ part is itself a truncation, and this is where the corner's bookkeeping becomes unusual.

The charged-current rows couple fermions to $W$ with strength $g/\sqrt2$. Exchanging a $W$ gives, at momentum
transfer $q$,

$$
\frac{g^{2}/2}{q^{2}-M_W^{2}}=-\frac{\hat g^2}{2M_W^2}\left(1+\frac{q^{2}}{M_W^{2}}+\cdots\right).
$$

Truncating at the leading term produces a four-fermion operator with no propagator. That is a derivative cut applied
*inside* the $d=4$ part, at the scale $M_W$ and not at $\Lambda$.

**So the corner has two error bars rather than one.** The tower contributes $(p/\Lambda)^{2}$; the propagator
contributes $p^{2}/M_W^{2}$. At every energy where the corner is used, the second is larger, because
$M_W<\Lambda$. The corner that is exact by construction in its derivative counting is therefore the one whose
accuracy is set by a mass ratio nobody chose.

| source | size at $p=3.2676\times10^{-21}$ | comment |
|---|---|---|
| the tower, $(p/\Lambda)^{2}$ with $\Lambda=M_W$ | $1.5\times10^{-6}$ | the cut's own error |
| the propagator, $p^{2}/M_W^{2}$ | $1.5\times10^{-6}$ | equal, because $\Lambda=M_W$ here |
| the tower with $\Lambda=3.2676\times10^{-16}$ | $1.0\times10^{-10}$ | negligible |
| the un-resummed logarithm | $\alpha_s\log(Q/m)$ | the real limitation at high $Q$ |

**The coincidence at $\Lambda=M_W$ is instructive.** If the new physics sits at the $W$ mass, the two error bars are
the same number, and the corner's accuracy is the electroweak scale's. If the new physics sits at $3.2676\times10^{-16}$,
the propagator dominates by four orders. Either way the tower's own contribution is not the leading error.

## 3. The tower, counted

### 3.1 Dimension five

One operator per flavour structure:

$$
\mathcal{O}_{5}=\left(L H\right)^{T}C\left(L H\right),\qquad \mathcal{L}\supset\frac{C_{5}}{\Lambda}\,\mathcal{O}_{5},
$$

with $L$ the lepton doublet and $H$ the Higgs doublet. After electroweak symmetry breaking it gives a Majorana mass

$$
m_{\nu}=C_{5}\frac{v^{2}}{\Lambda},\qquad v=8.0455\times10^{-18}.
$$

**The count.** $C_{5}$ is a symmetric $3\times3$ matrix in flavour, so six complex coefficients. The operator
violates lepton number by two. It is the only $d=5$ operator, and its uniqueness is a theorem: there is no other
gauge-invariant scalar of dimension five built from the Standard Model fields.

### 3.2 Dimension six

The basis is large and completely classified. In the one-generation counting it has fifty-nine baryon-conserving
operators, and four more that violate baryon number. With three generations the baryon-conserving count rises to
2499.

| class | examples | what it does |
|---|---|---|
| four-fermion, charged | $(\bar q\mathbf{g}_{\mu} q)(\bar q\mathbf{g}_{\mu} q)$ | contact interactions, proton decay (with leptons) |
| four-fermion, neutral | $(\bar\ell\gamma\ell)(\bar\ell\gamma\ell)$ | compositeness bounds |
| dipoles | $\bar qS_{\mu\nu}q\,G_{\mu\nu}$, $\bar\ell S_{\mu\nu}\ell\,B_{\mu\nu}$ | anomalous moments, electric dipole moments |
| Higgs–gauge | $H^\dagger H\,B_{\mu\nu}B_{\mu\nu}$ | shifts $h\to\gamma\gamma$, $h\to ZZ$ |
| Higgs–fermion | $H^\dagger H\,\bar L H e_R$ | shifts Yukawa couplings |
| pure Higgs | $\left(H^\dagger H\right)^{3}$ | shifts the trilinear and quartic |

**The size, and why it matters.** The coefficients are unknown. A theory that keeps them all has thousands of free
numbers and no predictions. The cut is therefore not a convenience; it is the condition under which the model has
content.

### 3.3 Dimension seven and beyond

Each step adds one power of $1/\Lambda$ and a larger basis. The $d=7$ list is not needed for the Standard Model's
own phenomenology, because every $d=7$ operator is suppressed by $1/\Lambda^{3}$ against $d=5$'s $1/\Lambda$, and the
observed neutrino masses already require $\Lambda$ far above the electroweak scale.

**The general statement.** A tower truncated at $d_{\max}$ has an error of order $(p/\Lambda)^{d_{\max}-3}$ relative
to the leading term. The Standard Model's choice $d_{\max}=4$ gives an error of order $p/\Lambda$, and the choice is
the whole content of the corner.

## 4. The arrow: integrate out, then match

### 4.1 The W propagator

The charged-current rows couple fermions to $W$ with strength $g/\sqrt2$. At $q\ll M_W$,

$$
\frac{g^{2}/2}{q^{2}-M_W^{2}}\;\longrightarrow\;-\frac{\hat g^2}{2M_W^2}.
$$

The leading piece is a contact term with no propagator, and its coefficient defines the Fermi constant:

$$
\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}.
$$

**The numbers.** $G_F=1.0924\times10^{34}$, $M_W=2.6265\times10^{-18}$, so
$1/M_W^{2}=1.4498\times10^{35}$ and

$$
g^{2}=8M_W^{2}\frac{G_F}{\sqrt2}=0.4263,\qquad \hat g=0.653.
$$

The value agrees with the one extracted from the $W$ width, which is the check that the matching is right.

### 4.2 The muon lifetime

The corner gives

$$
\Gamma_{\mu}=\frac{G_F^{2}m_{\mu}^{5}}{192\pi^{3}},\qquad
\tau_{\mu}=\frac{96\pi^{2}}{G_F^{2}m_{\mu}^{5}}.
$$

With $m_{\mu}=3.4525\times10^{-21}$ and the action one,

$$
\tau_{\mu}=1.6185\times10^{37}
$$

against the measured $1.6258\times10^{37}$. The difference is $0.45\%$, and it is the radiative correction,
which the corner does not contain.

**What the success means.** The prediction uses no $W$ and no $M_W$. The corner has one number, $G_F$, and it is
measured in the same decay. The check is therefore on the corrections, not on the leading term, and those are known
to two loops.

### 4.3 The other thresholds

The same arrow, four times.

| integrated field | matching condition | corner's content |
|---|---|---|
| $W$ | $G_F/\sqrt2=\hat g^2/(8M_W^2)$ | charged-current contact term |
| $Z$ | $G_F/\sqrt2=\left(g^{2}+g_Y^{2}\right)/8M_Z^{2}$ at tree level | neutral-current contact term |
| top | $m_t$-dependent shifts of $h\gamma\gamma$, $hgg$, oblique parameters | coefficient shifts |
| Higgs | $M_W=\hat g\,v/2$, $m_f=y_fv/\sqrt2$ | masses as matching conditions |

**Each is a coefficient, and none is a row.** That sentence is the corner's signature: integrating out does not
change the count of rows, it changes the values of the coefficients and the class of operators retained.

## 5. The blank

### 5.1 $\Lambda$ is not one of the nineteen

The note's rule: a coordinate's theory-side quantity is never one of the nineteen. $\Lambda$ is not a parameter,
$4\pi$ is not a parameter, and $N=3$ is a fact about the group.

**The test, applied.** Look for $\Lambda$ in the forty-nine rows. It is absent. Look for it in the nineteen
parameters. It is absent. Look for it in the fifty-three vertices. It is absent. The theory has a cut and no value
for the cut.

**The comparison with the other coordinates.** Five of the six coordinates print a theory-side value: $\alpha_s$,
$2\pi\alpha_u$, $2\pi Z\alpha_u$, $N=3$, and the loop weight $\alpha_s/\pi$. The sixth, $p/\Lambda$, prints a symbol. That is the
one structural asymmetry of the table.

### 5.2 What the blank costs

**R6 fails.** The note's six requirements for a useful corner include R6: the ratio has a value, or can be shown to
have one. Six corners pass, and corner 5 prints a symbol. It survives as a corner with a symbolic error, which is
the note's careful distinction between a corner failing R1 to R5 (not a corner at all) and a corner failing R6 or
R7 (a corner with a deficient budget).

**Every accuracy claim is conditional.** "The corner is good to a part in $10^{6}$" is not a sentence about the
theory. It is a sentence about the theory *given* $\Lambda=M_W$. Change the assumption and the number changes by
twelve orders, §8.

**The corner cannot be improved by calculation.** Every other corner has an error that a higher order reduces. This
one has an error that only a measurement reduces, because the missing quantity is a scale and not a coefficient of a
known series.

### 5.3 What would fill it

One measurement of a $d\ge5$ coefficient at a known momentum transfer fixes a combination of $C_i/\Lambda^{d-4}$.
Two measurements at different energies separate the coefficient from the scale, because the energy dependence is
fixed by the operator's dimension.

**The number of measurements.** A $d=6$ coefficient enters as $C/\Lambda^{2}$, so one measurement gives one number
$C/\Lambda^{2}$ and not $\Lambda$. Separating them needs a second operator with the same coefficient structure at a
different dimension, or a theoretical prior $C\sim1$. That is why the literature quotes bounds as "$\Lambda$ at
coefficient one" and not as measurements of $\Lambda$.

## 6. Two objects named $\Lambda$

The same letter names two unrelated quantities, and the confusion is common enough to be worth a section.

| | $\Lambda$ of the derivative cut | $\Lambda_{QCD}$ of transmutation |
|---|---|---|
| what it is | the scale of omitted new physics | the scale at which $\alpha_s$ reaches order one |
| where it comes from | outside the eight lines | a function of $\alpha_s$ and $b_0$ |
| is it a parameter? | no, and it is not valued | no, and it is computed from a parameter |
| its value | unknown; bounded below at a few $\times10^{-16}$ by contact terms, $3.2676\times10^{-5}$ by neutrino mass | $6.862\times10^{-21}$ measured; $2.8755\times10^{-21}$ at one loop |
| what it cuts | operators of dimension five and above | the perturbative expansion itself |

**Why the confusion is tempting.** Both are scales at which "new physics" appears, both are written $\Lambda$, and
both are absent from the nineteen. But one is a cut on the *operator list* and the other is a cut on the *series*.
The first is this corner; the second is row 7.

**The test that separates them.** Ask whether the scale changes the number of rows. The derivative cut does not.
$\Lambda_{QCD}$ does not either, but it changes the convergence of the expansion rather than the content of the
Lagrangian. Neither is a parameter; both are scales; they are still different objects.

## 7. What the corner cannot do

**No resonance.** Above its threshold the $W$ is a propagating field with a width and a Breit–Wigner shape. The
corner has a contact term, and a contact term has no resonance. The $W$ width, $6.8129\times10^{-20}$, is a matching
condition here and a process in row 1.

**No resummed logarithm.** A process at $3.2676\times10^{-16}$ in a theory matched at $M_Z$ has logs of
$3.2676\times10^{-16}/M_Z$. The corner cannot generate them; they must be resummed by the renormalisation group. A
corner without resummation is accurate to one logarithm and no further.

**No loop-induced vertex at tree level.** $h\to\gamma\gamma$ is a contact term in the corner, with a coefficient
computed by matching. Set that coefficient to its tree-level value, which is zero, and the corner predicts zero. This
is the failure that makes the derivative cut and the loop cut non-commuting.

**No parameter values.** The nineteen numbers are matching coefficients of the local expansion, and the corner says
nothing about their values. A reader who expects the corner to explain $m_{\mu}/m_e=206.77$ has mistaken the corner
for the origin.

**No neutrino mass at $d=4$.** The minimal content has no right-handed neutrino and no $d=4$ mass term. The corner
sets the $d=5$ operator to zero, so it predicts massless neutrinos. That prediction is false, and the operator that
falsifies it is the tower's first term.

**No $\theta$ angle.** $\theta\,G\tilde G$ is a total derivative and can be integrated away at $d=4$. It becomes
physical only in row 7, where instantons make the integral an integer.

**No gravity.** There is no quantum gravity in the corpus, so there is no expression to expand. $E/m_P\to0$ is
refused in §9 of the note, and the refusal is structural.

## 8. Fourteen worked examples

Each states the momentum transfer, the ratio, the corner's error, and what the example proves. Numbers are computed.

### 8.1 The Fermi constant itself

At $q\ll M_W$ the matching gives $G_F/\sqrt2=\hat g^2/(8M_W^2)$. With $\hat g=0.653$ and $M_W=2.6265\times10^{-18}$,

$$
\frac{G_F}{\sqrt2}=\frac{0.4263}{8\times6460.8}=7.7249\times10^{33},
$$

so $G_F=1.092\times10^{34}$. **This is the arrow's calibration point**: one measurement fixes
the coefficient, and every later four-fermion process uses it.

### 8.2 Muon decay, $q\sim m_{\mu}$

$$
\frac{p}{\Lambda}=\frac{0.10566}{80.379}=1.31\times10^{-3},\qquad \left(\frac{p}{\Lambda}\right)^{2}=1.73\times10^{-6}.
$$

The corner's error is $1.7\times10^{-6}$, and it is the first $d=6$ coefficient. The measured lifetime agrees with
the leading term to $0.45\%$ after radiative corrections. **The example proves the error is real and small.**

### 8.3 Neutron $\beta$ decay, $q\sim 3.2676\times10^{-23}$

$$
\frac{p}{\Lambda}=\frac{10^{-3}}{80.379}=1.24\times10^{-5},\qquad \left(\frac{p}{\Lambda}\right)^{2}=1.55\times10^{-10}.
$$

The corner is good to a part in $10^{10}$, and it is the language in which nuclear physics was written before the
$W$ was seen. **The example proves the corner's radius is not one number**: the same theory, at a lower momentum, is
four orders more accurate.

### 8.4 Pion decay, $q=m_{\pi}$

$\pi\to\mu\nu$ has

$$
\frac{p}{\Lambda}=\frac{0.1396}{80.379}=1.74\times10^{-3}.
$$

The decay rate carries the helicity suppression $m_{\mu}^{2}/m_{\pi}^{2}=0.573$, and the corner reproduces it,
because the suppression comes from the Dirac structure of the four-fermion operator and not from the $W$.
**The example proves the corner keeps the chiral structure of the interaction it collapsed.**

### 8.5 Kaon mixing, $q\sim m_K$

$K_{0}$–$\bar K_{0}$ mixing is a box diagram, and below $M_W$ it is a four-fermion operator with coefficient
$G_F^{2}m_c^{2}$ times a loop function. With $p=1.626\times10^{-20}$,

$$
\frac{p}{\Lambda}=6.19\times10^{-3},\qquad \left(\frac{p}{\Lambda}\right)^{2}=3.83\times10^{-5}.
$$

The measured $\Delta m_K=1.1384\times10^{-34}$ fixes the combination of CKM elements and the charm mass.
**The example proves the corner is the standard language of flavour physics**: the CKM matrix is a set of
coefficients of four-fermion operators.

### 8.6 $B_s$ mixing, $q\sim m_b$

$$
\frac{p}{\Lambda}=\frac{4.18}{80.379}=5.20\times10^{-2},\qquad \left(\frac{p}{\Lambda}\right)^{2}=2.70\times10^{-3}.
$$

The measured $\Delta m_s=3.2937\times10^{32}$ is reproduced by the same box, and the corner's error is $0.27\%$.
**The example puts the corner's boundary in view**: at the bottom quark's mass the expansion is still good, and at
the top's it is not.

### 8.7 Top decay, $q\sim m_t$: the corner fails

$$
\frac{p}{\Lambda}=\frac{172.76}{80.379}=2.15.
$$

The ratio is larger than one, so the expansion is not available. The top decays through a real $W$, and the
four-fermion description is not an approximation to that process; it is a different process. **The example proves
the corner has a radius and that the radius is $M_W$**, not a matter of accuracy but of field content.

### 8.8 Neutrino mass, $d=5$

The Weinberg operator gives

$$
m_{\nu}=C_{5}\frac{v^{2}}{\Lambda}\qquad\Longrightarrow\qquad \Lambda=C_{5}\frac{v^{2}}{m_{\nu}}.
$$

With $v=8.0455\times10^{-18}$ and $m_{\nu}=1.6338\times10^{-30}=1.6338\times10^{-30}$,

$$
\Lambda=3.9538\times10^{-5}\quad\left(C_{5}=1\right),
$$

and with $m_{\nu}=2.6141\times10^{-31}$ it is $2.4834\times10^{-4}$. **The example proves the blank can be
filled by a coefficient one assumes, and that the answer is fourteen orders above the electroweak scale** — the
hierarchy problem in its sharpest form.

### 8.9 Proton decay, $d=6$

A $d=6$ four-fermion operator with three quarks and a lepton gives

$$
\Gamma_{p}\sim\frac{\alpha_{GUT}^{2}m_{p}^{5}}{\Lambda^{4}},\qquad
\tau_{p}\sim\frac{\Lambda^{4}}{\alpha_{GUT}^{2}m_{p}^{5}}\,\frac{1}{2\pi}.
$$

With $\Lambda=3.2676\times10^{-4}$, $\alpha_{GUT}=1/40$ and $m_p=3.065\times10^{-20}$,

$$
\tau_{p}=1.0738\times10^{86},
$$

against the Super-Kamiokande bound of $3.735\times10^{84}$ for $p\to e_{+}\pi_{0}$. **The example proves
the corner's blank has a lower bound from absence**: $\Lambda\gtrsim3.2676\times10^{-4}$ if the coefficient is one.

### 8.10 Muon anomalous moment, $d=6$ dipole

A dipole operator shifts $a_{\mu}$ by

$$
\Delta a_{\mu}\sim\frac{m_{\mu}^{2}}{\Lambda^{2}}.
$$

The measured discrepancy, if taken at $\Delta a_{\mu}=2.5\times10^{-9}$, gives

$$
\Lambda=\frac{m_{\mu}}{\sqrt{\Delta a_{\mu}}}=\frac{3.4539\times10^{-21}}{5.0\times10^{-5}}=6.862\times10^{-17}.
$$

**The example proves the corner's scale can be pushed up by a precision measurement**, and that the push is
quadratic: a factor ten in precision is a factor three in $\Lambda$.

### 8.11 The neutron electric dipole moment, $d=6$

The chromo-electric dipole operator $\bar qS_{\mu\nu}q\,G_{\mu\nu}$ contributes to $d_n$ at the scale
$e m_q/\Lambda^{2}$ times a QCD matrix element. The bound $d_n<4.44\times10^{6}\,e$ puts $\Lambda$ in
the few-TeV range for a coefficient of order one.

**The example proves the corner is tested by a quantity that is not a cross section**: an electric dipole moment is
a $P$- and $T$-odd observable, and its smallness is a statement about the tower's coefficients.

### 8.12 Higgs couplings, $d=6$

The operators $H^\dagger H\,|D_\mu H|^{2}$ and $H^\dagger H\,\bar f H f$ shift the Higgs couplings by

$$
\frac{\delta\kappa}{\kappa}\sim\frac{v^{2}}{\Lambda^{2}}.
$$

At $\Lambda=3.2676\times10^{-17}$ this is $6.1\%$; at $3.2676\times10^{-16}$ it is $6.1\times10^{-4}$.

**The example proves the corner's error and the new-physics scale are the same number**, which is why Higgs-coupling
measurements are quoted as bounds on $\Lambda$.

### 8.13 Drell–Yan contact terms, $q\sim 3.2676\times10^{-17}$

At the LHC, $q\sim3.2676\times10^{-17}$ and $\Lambda$ is being bounded. The ratio is

$$
\frac{p}{\Lambda}=\frac{3.2676\times10^{-17}}{\Lambda}.
$$

For $\Lambda=3.2676\times10^{-16}$ it is $0.1$ and the squared ratio is $0.01$: a one-per-cent distortion of the
high-mass tail. **The example proves the corner is used in the regime where its own error is a few per cent**, which
is the regime where the tower's first term is being measured rather than neglected.

### 8.14 Atomic parity violation, $q\sim 3.2676\times10^{-23}$

A $d=6$ four-electron–quark operator shifts the weak charge of a nucleus. With $p\sim3.2676\times10^{-23}$,

$$
\frac{p}{\Lambda}=1.24\times10^{-5},
$$

and the corner's error is $1.5\times10^{-10}$. The measured weak charge of caesium agrees with the $d=4$ prediction
to the accuracy of the atomic theory.

**The example proves the corner is tested at low momentum with high precision**, and that the two routes — low
momentum with high precision and high momentum with low precision — bound the same coefficients.

## 9. The bounds, in one table

Every entry assumes the operator's coefficient is one. Change the coefficient and the bound moves; that is the
blank's second consequence.

| process | operator class | momentum transfer | bound on $\Lambda$ |
|---|---|---|---|
| proton decay | $d=6$, $\Delta B=1$ | $m_p$ | $\gtrsim3.2676\times10^{-4}$ |
| neutrino mass | $d=5$ | $v$ | $\sim3.2676\times10^{-5}$ (not a bound: a value) |
| $K_{0}$–$\bar K_{0}$ mixing | $d=6$, $\Delta S=2$ | $m_K$ | $\gtrsim3.2676\times10^{-13}$ |
| neutron EDM | $d=6$ chromo-dipole | $3.2676\times10^{-20}$ | a few $10^{-19}$ |
| muon $g-2$ | $d=6$ dipole | $m_{\mu}$ | $\sim6.5352\times10^{-17}$ |
| Drell–Yan | $d=6$ four-fermion | $3.2676\times10^{-17}$ | $\gtrsim6.5352\times10^{-16}$ |
| atomic parity violation | $d=6$ four-fermion | $3.2676\times10^{-23}$ | $\sim3.2676\times10^{-16}$ |
| $B_s$ mixing | $d=6$, $\Delta B=2$ | $m_b$ | $\gtrsim3.2676\times10^{-16}$ |
| Higgs couplings | $d=6$ | $v$ | $\gtrsim3.2676\times10^{-17}$ |

**Read the spread.** The bounds span fifteen orders of magnitude, and they are bounds on different coefficients. The
note's single blank is therefore not one number: it is a vector of scales, one per operator class, and the theory
does not order them.

**The strongest and the weakest.** Proton decay and neutrino mass point at $10^{15}$–$3.2676\times10^{-4}$; the
Higgs and the muon moment point at $1$–$6.5352\times10^{-17}$. The gap is the hierarchy problem, stated as a property of
the blank rather than as a fine-tuning argument.

## 10. What one measurement would change

**The corner would print a number.** R6 would pass, and the note's budget would read five printed, one warning, one
none, with no blank. The change is not cosmetic: it would turn "the corner is good to a part in $10^{6}$ if
$\Lambda=M_W$" into a statement about the theory.

**Nothing else would move.** The count stays at nineteen. The other six corners are independent of the cut, because
their coordinates come from the couplings, the state, the group and the spectrum, and none of them is $\Lambda$.

**The one exception is the interplay with row 7.** If $\Lambda$ is measured and is far above $\Lambda_{QCD}$, the two
scales are cleanly separated and the corners compose. If it is measured near the electroweak scale, the tower's
first terms are the physics of row 7's neighbourhood, and the two cuts stop being independent.

**What the measurement would look like.** A deviation from the $d=4$ prediction in a four-fermion process, growing
as $p^{2}$, with a coefficient that does not run like a $d=4$ coupling. The growth with $p^{2}$ is the signature,
because a $d=4$ contact term does not grow.

## 11. Checks

1. The dimension. $p/\Lambda$ is a pure number. §1.1.
2. The count. Nineteen before and after; forty-nine rows before and after. §1.2.
3. The census. $d\le4$ is the truncation restated. §2.1.
4. Renormalisability. $d\le4$ is the derivative cut at infinity. §2.2.
5. The objection. A vanishing coefficient is a choice, and the Weinberg operator is the counterexample. §2.3.
6. The inner cut. $G_F/\sqrt2=\hat g^2/(8M_W^2)$, with $\hat g=0.653$. §4.1.
7. The lifetime. $1.6184\times10^{37}$ at leading order against $1.6258\times10^{37}$ measured. §4.2.
8. The two error bars. Tower $(p/\Lambda)^{2}$ and propagator $p^{2}/M_W^{2}$, with the second larger when
   $\Lambda>M_W$. §2.4.
9. The blank. $\Lambda$ in none of the nineteen, the forty-nine or the fifty-three. §5.1.
10. The two $\Lambda$'s. Derivative cut against transmutation, distinguished by what they cut. §6.
11. The tower counts. One $d=5$ operator, fifty-nine $d=6$ in one generation, 2499 in three. §3.
12. The numbers. Fourteen examples, each with $p/\Lambda$ printed. §8.
13. The bounds. Fifteen orders of spread, one per operator class. §9.
14. The prediction. A $p^{2}$-growing deviation is the signature. §10.

## Summary

The fifth corner is the decoupling limit. It deletes every operator of dimension five and above, it produces the
eight lines because $d\le4$ is the truncation restated, and it leaves a blank because $\Lambda$ is in none of the
forty-nine rows and none of the nineteen parameters.

The corner is a truncation of a truncation. The tower contributes $(p/\Lambda)^{2}$; the propagators of the collapsed
heavy fields contribute $p^{2}/M_W^{2}$, and the second is larger at every energy where the corner is used. Its
accuracy is therefore set by a mass ratio nobody chose, and its error is a symbol rather than a number.

At $3.2676\times10^{-21}$ with $\Lambda=M_W$ the ratio is $1.2\times10^{-3}$ and the squared ratio is
$1.5\times10^{-6}$. The same theory at $3.2676\times10^{-23}$ is good to $10^{-10}$, at $m_b$ to $3\times10^{-3}$, and at
$m_t$ it is not available at all.

The blank has a lower bound from absence and an upper hint from neutrino mass: $3.2676\times10^{-4}$ from proton
decay, $3.2676\times10^{-5}$ from $m_\nu$, a few TeV from the muon moment. The spread is fifteen orders and it is
one per operator class. The theory does not order them, and that is the hierarchy problem written as a property of
the cut.

One measurement would fill the blank, turn R6 into a pass, and change nothing else.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Lambda$ | the scale of omitted new physics; not a parameter, and not valued |
| $\Lambda_{QCD}$ | the transmuted QCD scale; a different object, §6 |
| $\mathcal{L}^{(4)}$ | the eight lines, forty-nine rows, nineteen parameters |
| $d$ | mass dimension of an operator |
| $C_i$ | a dimensionless Wilson coefficient |
| $p$ | the momentum transfer of the process |
| $G_F$ | the Fermi constant, $1.0924\times10^{34}$ |
| $v$ | the Higgs vacuum expectation value, $8.0455\times10^{-18}$ |
| $C_{5}$ | the Weinberg operator's coefficient, a symmetric $3\times3$ matrix |
| $\alpha_{GUT}$ | the coupling at the scale of proton-decay operators |

## Further Reading

- [Local and Low Energy: The Derivative Cut and the Fermi Theory](Archives/Approximations/local-and-low-energy-the-derivative-cut.html). The one-page statement of this corner, with the arrow and the exact islands.
- [The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners, of which this is row 5, and the budget in §6.
- [The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The same corner above $M_{VR}$, where the cut is the display's premise and not a further assumption.
- [The Adiabatic Corner: What One Wavelength Over One Scale Measures, in Fifteen Worked Examples](the-adiabatic-corner-what-one-wavelength-over-one-scale-measures-in-fifteen-worked-examples.html). Row 4, and the same warning about a ratio written in the wrong units.
