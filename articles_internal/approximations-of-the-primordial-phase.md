# The Approximations of the Primordial Phase


Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, which does the same job below M_VR.
>
M_VR=8.17×10⁻¹⁵ is the restructuring temperature: above it the group is SU(4), the
vacuum is Ξ=0, and the density has eleven rows and ten constants. Nothing here crosses below it. The corpus's constant of
action is 1/2π once the Planck unit is the unit; h≠0 in the phase, and every "→0" below names a limit
and not a state.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.


The phase has almost no approximations, and the reason is counting rather than judgement. An approximation needs a
ratio: one quantity the process supplies, divided by one the theory supplies, taken small. Above M_VR the theory
supplies one scale, one coupling and one mass, so there is nothing for a process quantity to be small against. What
exists instead is five limits whose small parameter the process brings with it.

Of those five, exactly one prints a genuine error bar and one more prints a bound. The other three print a warning,
a symbol, or nothing at all. That is the whole note; the rest explains each clause and then lists what is refused.

## 1. Cases and approximations

The corpus separates two moves, and the separation is dimensional.

A **case** assigns a value to a coefficient. When the value is zero the row it owns is deleted, and what remains is
exactly a smaller display: no remainder, therefore no error bar, and the move is exact. Setting a fermion mass to
zero and deleting its Yukawa row is a case.

An **approximation** is a limit in a ratio. The content is held fixed, one ratio is sent to an endpoint, and the
error is the size of the first neglected term. It leaves the rows in place and reports a distance.

**The endpoint convention.** Every limit is written with its endpoint and its direction, because a ratio has three
possible destinations and they mean different things. Zero means the ratio is made small and the expansion runs in
it, and every corner in this note is written there. Infinity means the same statement with the ratio inverted, and
the one corner that naturally lands there — the strong-coupling limit — is written as its reciprocal so that it
sits beside the others without a special case. One means the ratio is of order one, so no expansion exists: a ratio
at 1 is not a corner but the diagnostic of a *void* failure.

**Why no strict approximation.** A strict approximation needs a ratio of two quantities of one dimension, and the
phase has nothing to divide. A mass limit m/E→0 needs a second scale and an energy to compare it with, and there is
one scale and no measured energy. A coupling ratio α₁/α₂→0 needs two couplings, and SU(4) is simple: one group, one
coupling, no proper ideal. A de-gauging ray g→0 at fixed gv needs a scale to hold, and the phase has none, so the
ray degenerates to its endpoint and becomes a case. That last point is worth keeping: the force-free case g₄=0
changes the algebra and keeps every row, it is a case and not an approximation, and it lives on the other axis.

## 2. The five limits

Five limits exist. Four are ordinary truncations; the fifth runs the other way.

| limit | small parameter | what it discards |
|---|---|---|
| classical limit | ε_cls → 0 | the running, the one-loop potential, the trace anomaly |
| short-wavelength limit | ε_ad → 0 | the amplitude's second derivative, and with it interference |
| low-energy limit | p/Λ → 0 | every operator above dimension four |
| mean-field limit | 1/N → 0 | the quantum potential, and with it the discrete spectrum |
| strong-coupling limit | 1/g₄ → 0 | the whole perturbative expansion, not a term of it |

**Classical limit.** A loop is a correction to a coefficient, not a term, so this limit deletes no row: eleven rows
before and after, seven types, ten constants. What it removes is the running with b₀=34/3, the one-loop potential
(9λ₁²-(1/4)y⁴)/(16π²) on ρ⁴lnρ², and the trace anomaly. At the endpoint it keeps the sixteen tree masses — fifteen
at μ_Ξ and the trace at μ_Ξ+4μ_s — the ratio g_AAAA=g_AAA² which is this phase's analogue of g=2, and the eighty
nonzero brackets fixing every cubic against every quartic.

The error is one power of α₄. Because b₀>0 the error *falls* as the energy rises: α₄/π=1.85% at M_X=2.33×10⁵ GeV and
0.43% at the Planck mass, as 1/α₄ climbs from 17.2 to 75.9. That is the opposite direction from the broken phase's
classical corner, and it is the phase's only genuine error bar.

**Short-wavelength limit.** It discards everything off the extremal path, keeping one fast phase and one slowly
varying amplitude — the corner the corpus calls WKB or eikonal. It applies only to the sixteen scalars, because the
scalars are the only field with an intrinsic length: their Compton wavelength, 5.0×10⁻²¹ m at M_VR. The eikonal
survives as χ=-2π/hv∫V dz with no potential to apply it to, since the only background that gives a connection a
potential breaks SU(4) and the identity direction exerts no force.

The corner loses the spin. All eight Weyl fields are massless, so the spin is the helicity, helicity is conserved by
the vector-like coupling, and the BMT equation has no rest frame in which to be written. The surviving half is not
new either: on a massive scalar the only available length is λ̅_C=1/m, so L=λ̅_C and ε_ad=λ̅_C/λ̅=m/p=1/(γβ) — the
mass-over-momentum ratio. The adiabatic ratio and the velocity ratio are the same number on the sixteen scalars, so
the corner states nothing the velocity ratio does not state.

**Low-energy limit.** This one does not merely drop terms; it *produces* the density. Every one of the eleven rows
has dimension four or less, and the absence of a Pauli term, a ξ̅ξtr Ξ² at five, a four-fermion term and an F³ at
six are all results of cutting above dimension four. Its error is (E/Λ)², equal to 3.6×10⁻²⁸ if Λ is taken at the
Planck mass — but the corner cannot be paid, because Λ is not a parameter of the phase. It is the scale of whatever
completes the theory, and the corpus does not name it. This is the one coordinate whose endpoint is known and whose
distance is not.

**Mean-field limit.** N=4, so 1/N=25% is not small. The limit is useful: it turns the matrix model into a two-invariant
thermodynamic surface, with ρ-3p=2∑m_i²Ξ_i² as the trace identity and -h²/32π²m(∇ρ)²/ρ as the quantum potential it
drops. But its "error" is not the size of a neglected term — it is a statement that the expansion does not improve
with order. That is a fact about the theory and not a budget for a truncation, which is why the corpus labels it a
warning.

**The strong-coupling limit.** Here the series is not truncated, it diverges, so the corner has no first neglected term and
owes no error bar. What it has instead is a content: the instanton weight e^(-8π²/g₄²), equal to 9.0×10⁻⁴⁸ at M_X
and 7.4×10⁻²⁰³ at m_P, against QCD's 7.5×10⁻²⁴ at m_Z. The weight vanishes as 1/g₄→0, so the corner's own content is
a function that goes to zero with the parameter. The winding sectors exist, π₃(SU(4))=ℤ; the tunnelling between them
does not, because θ₄ is removable twice and multiplies a total derivative.

## 3. One error bar, one bound

The phase owns one number, α₄=g₄²/4π=0.058 at M_X and 0.0132 at m_P, with g₄ running from 0.854 to 0.407 and 1/g₄
from 1.17 to 2.43. That single number appears twice, and the two appearances are different instruments.

In the loop expansion it gives a **remainder**, α₄/π. A remainder answers "how large is the next term?" and is what
an error bar reports.

In the strong-coupling limit it gives a **bound**, e^(-8π²/g₄²). A bound answers "how large can this whole sector
be?" — an upper limit, which exists even where no series does. At 1/g₄→0 there is no series, so nothing is owed and
nothing can be truncated; the weight is the entire content of the corner. Calling it an error bar conflates a bound
with a remainder.

So the budget of the nine limits reads: one remainder, one bound, one warning (1/N), one duplicate (ε_ad, the velocity
ratio), one unpaid remainder ((E/Λ)², with Λ unnamed), and four symbols waiting on masses the corpus does not value.
Two printed numbers, and only one of them is an error.

The bound is worth having for a reason the remainder cannot supply: it holds at every scale in the window, while the
loop's remainder grows as the coupling grows. At strong coupling the loop is the weakest statement the phase can
make;
the weight is smallest exactly where the coupling is largest. That is why the fifth limit is at once the phase's
strongest corner and its emptiest.

## 4. Four more limits that pass the test and add no number

A candidate is admitted here only if a ratio exists, the density is held (no coefficient deleted, no parameter sent
to zero), and the endpoint is a known object. Four further candidates clear all three, and none of them changes a
figure.

**Decoupling limit**, E/μ_Ξ→0 at fixed μ_Ξ. The scalar masses are fifteen at μ_Ξ and one at μ_Ξ+4μ_s, so for μ_s>0 the
trace mode is the heavy one and decoupling happens in two steps: below μ_Ξ+4μ_s the trace direction freezes and
fifteen scalars remain, below μ_Ξ all sixteen go. For μ_s<0 the order reverses. The phase has no value for μ_s, so
which order it takes is unknown, but the statement that there are two thresholds is exact.

Its endpoint is the no-scalar case *plus the tower the matching generates*: two rows, three types and one constant
at leading order, with ξ̅ξξ̅ξ and the mixed operators at dimension six induced behind it. That is why it is a limit
and not a second theory. A new origin arrives with a new parameter list; this arrives with the same constants and a
remainder. It is the one limit of the nine whose *effective* field content differs from the density's, which is
exactly what a decoupling limit is for.

The sharpest objection to counting it is that the companion note refuses a ratio whose theory-side quantity is a
parameter, and refuses HQET because its origin is a different Lagrangian reached by matching. Decoupling looks like
both. Three answers. First, direction: E/μ_Ξ→0 sends μ_Ξ→∞, and a parameter sent to infinity leaves the count fixed,
where a parameter sent to zero deletes a row. The mass is present and large; the ten constants are the same ten.
Second, the HQET refusal above M_VR is a different count — there is no massive fermion — so the two notes never pass
opposite verdicts on the same move. Third, the endpoint is a case of this density: four rows deleted from the same
eleven, the same constants, the same algebra, with the induced tower as the remainder a corner owes. A matching that
produced a different parameter list would be a second origin; this produces a case plus a tower.

What remains true and is stated rather than hidden: the decoupling limit is the one of the nine whose effective content
differs from the density's, so it would fail a test written "the field list is held". That is the wrong test for a
corner — the low-energy limit deletes every heavy field's operators and the high-temperature corner deletes the
vacuum — and
the admission test above is written to say which part of the content is held.

**Trace-mode limit**, μ_Ξ/(μ_Ξ+4μ_s)→0. This freezes one direction of the matrix at its minimum and lets the other
fifteen fluctuate: a Born–Oppenheimer split inside a single row, not a deletion. It gives the phase its only
internal mass ratio, the "one scale and one ratio" of the corpus's parameter list, and it is the one place a
hierarchy could be *stated* above M_VR without a measured value, since the ratio is a parameter and not a
measurement. Its other end, at ratio one, is μ_s=0: the degenerate-scalar case, all sixteen at μ_Ξ and the
accidental O(16) exact.

**High-temperature limit**, μ_Ξ/T→0. This is a Matsubara sum, not a truncation of the density, and it produces
something the phase otherwise lacks: a screening length. The corpus says the phase has none, because the free connection gas at g₄=0 has
no Debye length — but that is a property of g₄=0 and not of the phase. At g₄≠0 and T≫μ_Ξ a Debye mass appears,
m_D²∝g₄²T², hence λ_D∼1/(g₄T), the only length the phase has besides the Compton wavelength. Its endpoint is a
three-dimensional effective theory. It is the one limit whose small parameter is a property of a state rather than
of a process, and its most interesting number — the trace identity's high-temperature value — is a loop quantity, so
the corner inherits the loop's silence: at tree level the interaction measure is zero.

**Homogeneous limit**, ∂²/m²→0. This keeps V(ρ) to all orders — every power of ρ — and drops only Z(ρ), the
field-dependence of the kinetic normalisation. It is not the low-energy limit: that truncates at dimension four,
while this keeps the potential exact and truncates the field-dependence instead. It matters because the phase's one
computed quantum number, 0.0570λ₁² on ρ⁴lnρ², is a constant-background result: a Hessian at constant Ξ, with gauge
and ghost determinants field-independent because the identity commutes with all fifteen generators. The number is
exact inside this limit, and the error of the limit on that coefficient is nowhere stated — the one place in this
category where a corner does load-bearing work unnumbered.

Four limits, four structural facts — a named cutoff, an internal hierarchy, a screening length, a declared
truncation — and no new figure. A theory with one measured quantity absorbs any number of these.

## 5. Why v→0 is not one of them

The symbol carries two different limits, and only one of them is available.

On a **configuration**, v is the speed of a solution; the limit needs a rest frame and nothing else. It is
available, because the phase's backgrounds are static and a static configuration has v=0 at every temperature. It is
already counted: this is the *static* corner, used inside the mean-field trace identity and never named as a limit.
It is the velocity coordinate's leading term on the sixteen scalars, the sector that does have a rest frame.

On a **population**, v is the mean speed of an occupation, √(T/m), and the limit needs a bath with a temperature.
This one fails, three times over.

Composition kills it first: 46 of the phase's 62 real components are massless — fifteen connections and eight Weyl
fields — and a massless population moves at c exactly, at every temperature. There is nothing to slow down.

Temperature kills it second: the sixteen scalars do have a mass, but it is μ_Ξ, and above M_VR the bath sits at
T≳M_VR, so T/μ_Ξ≳1 and the inequality points the wrong way. This assumes μ_Ξ≲M_VR, the consistency condition the
count needs; if it fails, the scalars are already integrated out at the restructuring scale, the content is five
rows and not eleven, and the count is stronger rather than weaker.

Equation of state kills it third: a pressureless population needs w→0, and the corpus's w reaches 1/3 only when a
bath equipartitions the modes. w→0 needs m≫T, which is the second count again.

**The clock.** Taking the content's g_*=60 — fifteen connections at 2, eight Weyl at 7/8×2, sixteen scalars at 1 —
and radiation domination with ρ=π²g_*T⁴/30, T∝1/a and t=1/(2H), the phase above M_VR lasts t=1.9×10⁻² g_*^(-1/2)T⁻²=3.7×10²⁵ at T=M_VR=8.17×10⁻¹⁵. The duration is short because the phase is hot, t∝T⁻²; a non-relativistic
population needs the universe to cool through its own mass, and the phase ends before any such cooling happens
inside it. The corpus supplies no temperature and no cosmic time, so this is an inference of the note and not a
quotation, and it rests on three assumptions: radiation domination from the Planck time down, a constant g_*=60 not
recomputed as T falls, and standard cosmology with no reheating. If any of those failed the duration would move by
powers of the ratio and the conclusion would stand anyway, because it is fixed by the count of massless components.

## 6. Four that pass in form and are unlicensed

Four more limits have a formula and no licensed application. They are worth naming because each is a place a reader
might expect a corner and find a slot.

**Fugacity**, z=e^(μ/T)→0, would give the first virial coefficient with error z². μ and T are supplied by the
short-wavelength corner, but the density is not a variable of the phase.

**Static**, v→0 on a configuration, would give the trace identity's static form, ρ-3p=2∑m_i²Ξ_i². It is available
and already used — the phase's backgrounds are static — and it is the honest member of this group: what it lacks is
the observable that would make it a corner of the lattice, because Thomas precession needs spin.

**Ultralocal**, (∂Ξ)²/V→0 on a stated configuration class, would give the potential's algebra without the kinetic
term. The ratio is a property of a configuration and not of a process, and no value licenses λ₁ large.

**Sudden**, ε_ad→∞, would give frozen amplitudes, the complement of the short-wavelength limit. No time-dependent background exists above
M_VR, so the corner has a formula and nothing to apply it to.

## 7. Thirteen that fail by a count

Each of these is a limit the Standard Model's category has, and each dies above M_VR on a fact that can be printed
rather than on a taste.

The **chiral** limit needs m_π/4πf_π, and there is no condensate: ⟨Ξ⟩=0, so no Goldstones and no f_π. The
**heavy-fermion** limit needs Λ_QCD/m_Q, and there is no massive fermion: all eight Weyl fields are massless. The
**thin-wall** limit needs a wall width over a radius, and there is one vacuum: Ξ=0 is the only stationary point, so
no bubble. The **instanton gas** needs e^(-2π/α₄) *and* a degeneracy; the weight exists, the degeneracy does not,
because θ₄ is removable twice. The **parton** limit needs m²/Q², and there is no hard scale Q — the same missing
energy that leaves the low-energy limit unpaid. The **Knudsen** limit needs a mean free path, and the corpus states
the fluid's gradient expansion is "nowhere above M_VR": the fluid's variables are the fields, and there is no
distribution function to expand. The **critical** limit needs 4-d, and the dimension is four, so its endpoint is the
massless-scalar case. The **de-gauging ray** needs g₄→0 at fixed g₄v, and there is no scale to hold, so it
degenerates to the force-free case. The **electromagnetic projection** needs α₁/α₂, and one simple group has no
proper ideal. **Classical relativity** is not a separate corner: the corpus uses that name for the ε_cls→0 corner,
which is §2's first row, and it carries no metric. **Thomas–Fermi** needs a many-fermion limit, and eight Weyl fields is
not one. **Large N_f** needs 1/N_f, and N_f=4 Dirac fields, eight Weyl, is fixed by the algebra. The
**non-relativistic** limit on a population is §5, refused on three counts.

Two of the thirteen are not failures but cases in disguise. The critical endpoint is the massless-scalar case, and
the de-gauging ray's endpoint is the force-free case. Both are exact above M_VR precisely because the ratio has
nowhere to go: a ray with no scale is a point.

One of the thirteen is the corpus's own refusal, and it is the model to follow. The Knudsen corner is not merely
absent; the corpus says the fluid's gradient expansion over a mean free path is nowhere available. Name the count,
not the absence.

## 8. The four failures, applied

The corpus lists four ways a limit fails to be a corner: one-sided, void, swallowed and reversed. Run against the
nine, they are diagnostic.

The classical limit risks none: the limit exists, the domain is h>0, and the error sits below the correction. The
short-wavelength limit is partly void, since the surviving half duplicates the velocity ratio and the new half has no
carrier. The low-energy limit is void in its second form, because p/Λ is never stated as small when Λ has no value.
The mean-field limit sits at the edge of swallowed: 1/N=0.25 and the next term is 1/16, a quarter of the leading term.
The strong-coupling limit is void in its first form — the endpoint exists but no series in it does, and the weight is
the answer. The decoupling limit risks none: the ratio is small, μ_Ξ is owned, the error is below the correction.
The trace-mode limit is clean at the small end; its ratio at one is the degenerate case and not a corner. The
high-temperature limit is unpaid like the low-energy one: the ratio is small and the endpoint is a
three-dimensional theory, but the gauge remainder needs a value. The homogeneous limit is void in the second form:
the truncation is used and its error is never stated as small.

**Reversed appears nowhere.** Neither non-commuting pair of the lattice has a carrier above M_VR: the Thomas half
needs a massive spin-1/2 field and a comoving frame, the anomalous moment needs a loop correction to a magnetic
moment, and no massive fermion means neither exists. **One-sided appears nowhere either.** Every ratio here is
positive by construction and none is continued through a singularity.

## 9. Six requirements the phase fails

The refusals are cheaper stated as requirements, because each requirement removes one corner and each removal is a
count.

A **mass to compare with an energy** would give a velocity coordinate; it fails because 46 of 62 components are
massless and the sixteen scalars sit at T≫μ_Ξ given μ_Ξ≲M_VR, and the corner is the mirror of the thermal one. **Two
couplings** would give a coupling ratio and an electromagnetic projection; it fails because the group is simple and
𝔰𝔲(4) has no proper ideal. **Measured masses and angles** would give an expansion in a hierarchy; the two masses are
one scale and one ratio, and the corpus has neither value. **A particle below the cut-off** would give a tower
floor; the content is complete by construction. **A rest frame for a spin** would give the BMT equation; the
fermions are massless. **A product of coupling and scale** would give the de-gauging ray; there is no scale, so the
ray degenerates to the force-free case.

The scalar's exception needs stating precisely, because it looks like an omission and is not. The scalars *do* have
a mass, so a non-relativistic reading of the sixteen exists as a formula. What is missing is the term that defines
the lattice's non-relativistic corners — spin–orbit and Thomas — because a scalar has no spin and a massless fermion
has no frame. The corner is not forbidden; its defining observable has no carrier.

## 10. Where the phase is the better side

Five places, and the companion note does not dispute any of them.

The **strong-coupling limit is bounded rather than uncontrolled**: asymptotic freedom puts the smallest coupling
where the description is best, so the weight is tiny at both ends of the window, and a corner that is empty is
easier to be honest about than one that is large. The **low-energy limit is a premise rather than an add-on**: the
phase arrives already truncated, so the truncation is not a further assumption a reader must grant. The **scalar is
a matrix**, so the mean-field limit is richer — two invariants rather than one, and a two-dimensional thermodynamic
surface. The **angle is removable**: no CP violation at all rather than a suppressed one, and the strong CP problem
is created at M_VR rather than inherited from above it. And there is **no mixing matrix**, so an entire class of
small-angle fine-tuning questions does not arise.

## 11. Master table

| # | corner | the limit | endpoint | a property of | discarded | what it can state |
|---|---|---|---|---|---|---|
| 1 | classical limit | ε_cls → 0 | 0 | a solution's loops | running, one-loop potential, anomaly | α₄/π: 1.85% to 0.43% |
| 2 | short-wavelength limit | ε_ad → 0 | 0 | a solution's variation | the amplitude's second derivative | ε_ad², with ε_ad = 1/(γβ) |
| 3 | low-energy limit | p/Λ → 0 | 0 | a process's momentum | operators above dimension four | (E/Λ)², Λ unnamed |
| 4 | mean-field limit | 1/N → 0 | 0 | the group, N = 4 | the quantum potential | 1/N = 25%, a warning |
| 5 | strong-coupling limit | 1/g₄ → 0 | 0 | a number from the parameters | the expansion | 9.0×10⁻⁴⁸ to 7.4×10⁻²⁰³ |
| 6 | decoupling limit | E/μ_Ξ → 0 | 0 | a process's energy against an owned mass | the sixteen scalars, in two steps | (E/μ_Ξ)², symbolic |
| 7 | trace-mode limit | μ_Ξ/(μ_Ξ+4μ_s) → 0 | 0 | the one internal mass ratio | the trace direction's fluctuations | ratio powers, symbolic |
| 8 | high-temperature limit | μ_Ξ/T → 0 | 0 | a process's temperature | the vacuum, for a Matsubara sum | (m/T)², symbolic |
| 9 | homogeneous limit | ∂²/m² → 0 | 0 | a configuration's variation | Z(ρ), keeping V(ρ) | O(∂²/m²), symbolic |

Rows 1–5 are the corpus's five; rows 6–9 are this note's additions, none of which the corpus counts as a corner and
each of which changes no number. All nine end at 0, and the fifth reaches it as a reciprocal.

## 12. Against the Standard Model

| | primordial phase | Standard Model |
|---|---|---|
| scales the theory supplies | 1 | 2 (v, Λ_QCD) |
| expansion coordinates | 0 | 6 |
| limits | 5, or 9 with the additions | 7 |
| printed numbers | 1 error bar and 1 bound | 4 bars, 3 independent |
| moves on the other axis | 1 (force-free) | 3 |
| parameters with measured values | 0 | 19 |
| candidates refused by a count | 13 | 12 |

Five corners are shared — the loop, the short-wavelength ratio, the cut, the mean field and the strong coupling — and
they are enough to make the two lists the same taxonomy. What differs is where the numbers come from. The Standard Model
has more limits because it has coordinates; the phase has fewer because it has one scale, and its limits are
supplied by the process rather than by the theory. The Standard Model prints more numbers for the same reason: five
of its six coordinates carry measured values, and none of the phase's do.

The single line that carries the whole difference is v→0: refused above M_VR on a count, and two of the Standard
Model's seven limits below it.

## 13. What this note does not claim

It does not claim the phase has no approximations in any sense. It has five limits and it uses them; what it lacks
is a hierarchy of scales, so no limit has a small parameter the theory itself supplies.

It does not claim the four additions are wrong to make. They are right, and they change no number, which is the
honest way to add structure to a theory with one measured quantity.

It does not claim μ_Ξ has a value, or Λ, or μ_s, or the sign of μ_s. Every unprinted slot here is unprinted for that
reason and would be filled by a single measurement. It does not fix Λ either: the one number quoted for the cut is a
lower bound on the distance, obtained by putting Λ at the lightest scale new charged carriers could hide.

## 14. Which of the nine have any meaning

All nine. The question is what kind of meaning, and the kinds are not one.

**Five are written.** *Tree Level*, *WKB and Eikonal*, *Derivative Cut*, *Mean Field* and *Large-Coupling Corner*
are five categories of this menu, five articles each, twenty-five in all. Between them they print two numbers:
$\alpha_4/\pi=1.85\%$ at $M_X$ falling to $0.42\%$ at $m_P$, and $(E/\Lambda)^2=5.8\times10^{-29}$ at
$\Lambda=m_P$. The second is unpaid — the truncated-action article says in as many words that $\Lambda$ is "a scale
the phase does not name" and that its two evaluations are "the two ends of an ignorance and not a range" — and the
first is the phase's only genuine error bar. The mean-field category prints $1/N=25\%$ and $1/N^2=6.25\%$ and calls
the quarter a warning and not an error bar; the large-coupling category prints $9.0\times10^{-48}$ at $M_X$ and
calls the weight a weight.

So the five are not merely audited; they are paid for. What no corner category states is the sentence that makes the
payment intelligible: $\alpha_4$ is not a parameter of the phase. It is a number matched to $\alpha_s(M_Z)$, which is
why the phase can quote an error bar at all when the corpus also says that no approximation above $M_{\mathrm{VR}}$
can. That sentence, and the difference between a remainder and a bound, are the two articles this section owes for
the five.

**Four are not written.** The decoupling, trace-mode, high-temperature and homogeneous limits are §4 of this note.
No category lists them and no article states them, because each was found by asking what ratio the phase *could*
support rather than by reading a corner the corpus had already taken. Each prints a symbol, since $\mu_s$,
$\lambda_1$ and the tower's scale have no value; each nevertheless states a structural fact nothing else states: a
threshold that arrives in two steps, the only mass ratio the phase owns, the only screening length it has, and the
limit inside which its single computed quantum number is exact.

| # | limit | what it prints | a category of its own | the kind of meaning |
|---|---|---|---|---|
| 1 | classical, $\varepsilon_{\mathrm{cls}}\to0$ | $\alpha_4/\pi$: $1.85\%$ at $M_X$, $0.42\%$ at $m_P$ | *Tree Level*, five | an error bar on a borrowed number |
| 2 | short-wavelength, $\varepsilon_{\mathrm{ad}}\to0$ | $\varepsilon_{\mathrm{ad}}=1/(\gamma\beta)$ on the scalars | *WKB and Eikonal*, five | a name for another coordinate's number |
| 3 | low-energy, $p/\Lambda\to0$ | $(E/\Lambda)^2=5.8\times10^{-29}$, unpaid | *Derivative Cut*, five | the premise of the display, written |
| 4 | mean-field, $1/N\to0$ | $25\%$ and $6.25\%$ | *Mean Field*, five | a warning, written |
| 5 | strong-coupling, $1/g_4\to0$ | $9.0\times10^{-48}$ at $M_X$ | *Large-Coupling Corner*, five | a bound, not a remainder |
| 6 | decoupling, $E/\mu_\Xi\to0$ | $(E/\mu_\Xi)^2$, symbolic | none | two thresholds in one row |
| 7 | trace-mode, $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$ | ratio powers, symbolic | none | the only ratio the phase owns |
| 8 | high-temperature, $\mu_\Xi/T\to0$ | $(m/T)^2$, symbolic | none | the only screening length |
| 9 | homogeneous, $\partial^2/m^2\to0$ | $O(\partial^2/m^2)$, symbolic | none | where $0.0570\lambda_1^2$ is exact |

**The count.** Nine limits; five categories and twenty-five articles; four with nothing. Only two of the nine print
a number — $\alpha_4/\pi$ and $(E/\Lambda)^2$ — and of the remaining seven, one is a warning, one a bound, one a
duplicate of another coordinate's ratio, and four are symbols. That is §3's budget, and it is why the plan below is
ten titles and not forty-five. A corner that already owns five articles does not need a sixth that summarises them;
a corner that owns none needs the first.

## 15. The articles: ten

Ten articles, one claim each: *The Solutions* holds none and receives three, *The Applications* none and receives
two, *Neighbouring Objects* none and receives one, *The Effective Theory* two and receives one, *What the
Coefficient Is For* one and receives one, *The One-Loop Coefficient* one and receives one, *From the Element to the
Fluid Equations* one and receives one.

**A slot's capacity is not a reason to pack.** An earlier draft of this section said each article had to sit "in a
slot that holds two articles or fewer", and that sentence was a rule about shelves and not about claims. Read as a
constraint it does two kinds of damage: it caps the count before the corners have been audited, and it puts two
unrelated claims under one title that can name only one of them. The cases show what that costs — the Force-Free
article *The Improvement Was on the Wrong Background* carried both the mechanism by which the gauge loop disappears
and the two numbers of its replacement, and the Traceless-Yukawa article *Not a Correction, a Term* carried four
separate claims under a title naming one. The rule is withdrawn: a slot's existing load says nothing about how many
claims a corner holds, and the ten below are ten because that is what these nine corners contain, not because ten
fitted.

| slot | corner | title | slug | the claim |
|---|---|---|---|---|
| What the Coefficient Is For | 1 | *The One Error Bar the Phase Cannot Own: $\alpha_4/\pi$ and the Number It Was Matched To* | `the-one-error-bar-the-phase-cannot-own` | the particular-cases article says no approximation above $M_{\mathrm{VR}}$ can quote an error, since no parameter has a measured value; the coupling article quotes $\alpha_4/\pi=1.85\%$ — and both are right, because $\alpha_4$ is not a phase parameter but a number matched to $\alpha_s(M_Z)$: the phase's only error bar is borrowed, and it exists exactly where the phase stops being the phase |
| The One-Loop Coefficient | 1 | *A Bound Is Not an Error Bar: The Weight at $1/\alpha_4\to0$* | `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling` | the phase holds two instruments on one coupling: the loop remainder $\alpha_4/\pi$, whose smallest term sits at order $1/\alpha_4=17$ against QCD's $8.5$, and the instanton weight $e^{-2\pi/\alpha_4}$, thirty-nine orders below it — a remainder answers how large the next term is, a bound answers how large the whole sector can be, and at $1/\alpha_4\to0$ only the second exists |
| The Solutions | 2 | *$\varepsilon_{\mathrm{ad}}$ Is $1/(\gamma\beta)$: The Corner That Prints Another Corner's Number* | `epsilon-is-one-over-gamma-beta-the-corner-that-prints-another-corner-s-number` | on the sixteen scalars the adiabatic ratio is mass over momentum, $\varepsilon_{\mathrm{ad}}=\bar\lambda_C/\lambda=m/p=1/(\gamma\beta)$, so the short-wavelength corner and the velocity ratio are one coordinate on the only field that has a length; the spin the corner would lose is already gone, because eight massless Weyl fields have helicity and no rest frame |
| The Applications | 6 | *Two Thresholds in One Row: The Decoupling Limit Above $M_{\mathrm{VR}}$* | `two-thresholds-in-one-row-the-decoupling-limit-above-m-vr` | the sixteen scalars sit at $\mu_\Xi$ fifteen times and at $\mu_\Xi+4\mu_s$ once, so $E/\mu_\Xi\to0$ decouples in two steps whose order is the sign of $\mu_s$ — a number the phase does not have — and the endpoint is the no-scalar case plus the tower the matching induces: the only one of the nine whose effective content differs from the density's |
| The Applications | 7 | *The Only Ratio the Phase Owns* | `the-only-ratio-the-phase-owns` | $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$ is the one limit of the nine whose small parameter is a parameter of the theory rather than a property of a process, and it is a ratio of the two masses $\mu_\Xi$ and $\mu_s$: it freezes one direction of the matrix and lets fifteen fluctuate, a Born–Oppenheimer split inside a single row, and its other end at ratio one is $\mu_s=0$, where an accidental $\mathrm{O}(16)$ appears |
| The Solutions | 8 | *The Phase Has a Screening Length After All* | `the-phase-has-a-screening-length-after-all` | the corpus's 'no Debye length above $M_{\mathrm{VR}}$' is a statement about $g_4=0$; at $g_4\neq0$ and $T\gg\mu_\Xi$ a Debye mass $m_D^2\propto g_4^2T^2$ appears, $\lambda_D\sim1/(g_4T)$, the only length the phase has besides the Compton wavelength, and the endpoint is a three-dimensional theory |
| The Effective Theory | 9 | *The Limit the One Computed Number Lives In* | `the-limit-the-one-computed-number-lives-in` | the homogeneous limit keeps $V(\rho)$ to all orders and drops only $Z(\rho)$, the field-dependence of the kinetic normalisation — not the derivative cut, which truncates at dimension four; the phase's single computed quantum number, $0.0570\lambda_1^2$ on $\rho^4\ln\rho^2$, is a constant-background result and therefore exact inside this limit, and the limit's error on that coefficient is nowhere stated |
| From the Element to the Fluid Equations | — | *Forty-Six of Sixty-Two: Why $v\to0$ Has Nothing to Slow Down* | `forty-six-of-sixty-two-why-v-over-c-has-nothing-to-slow-down` | 46 of the phase's 62 real components are massless — fifteen connections at two polarisations and eight Weyl fields at two components — and a massless population moves at the speed of light at every temperature, so the composition decides before the temperature does: $v\to0$ is missing not for want of a bath but for want of a carrier with a rest frame |
| Neighbouring Objects, Deformations and Branches Not Taken | — | *Thirteen Refusals, Thirteen Counts* | `thirteen-refusals-thirteen-counts` | every candidate the phase refuses dies on a printed count and not on a taste: $\langle\Xi\rangle=0$ kills the chiral limit, no massive fermion kills the heavy-quark and Thomas corners, one vacuum kills the thin-wall limit, and a simple group kills the coupling ratio and the electromagnetic projection — a refusal that can be printed is a theorem about the content |
| The Solutions | — | *The Static Corner, Used and Never Named* | `the-static-corner-used-and-never-named` | $v\to0$ on a configuration is available above $M_{\mathrm{VR}}$ — the backgrounds are static — and it is already inside the mean-field trace identity $\rho-3p=2\sum_i m_i^2\Xi_i^2$, yet no article counts it as a corner: what it lacks is not a formula but an observable, because Thomas precession needs spin and the fermions are massless |

**The two about the error bar.** *The One Error Bar the Phase Cannot Own* resolves a contradiction between two
corpus sentences: no parameter of the phase has a measured value, so no approximation above $M_{\mathrm{VR}}$ can
quote an error — and yet $\alpha_4/\pi=1.85\%$ is quoted. Both are true because $\alpha_4$ is matched to
$\alpha_s(M_Z)$, and the phase's single error bar is therefore evidence about the Standard Model that survives
above the restructuring. *A Bound Is Not an Error Bar* separates the two instruments the phase holds on that one
number: the remainder at order $1/\alpha_4=17$, where the series stops improving, and the weight $e^{-2\pi/\alpha_4}$
thirty-nine orders below it, which bounds the whole sector where no series exists.

**The four the note adds.** *Two Thresholds in One Row*, *The Only Ratio the Phase Owns*, *The Phase Has a Screening
Length After All* and *The Limit the One Computed Number Lives In* are §4's four, and each is the first article to
state its limit anywhere in the corpus. The third also corrects a sentence: the phase's missing Debye length is a
property of $g_4=0$ and not of the phase, and at $g_4\neq0$ the phase has one.

**The four the count supplies.** *ε_ad Is 1/(γβ)* names the one limit of the nine that prints another corner's number.
*Forty-Six of Sixty-Two*, *Thirteen Refusals, Thirteen Counts* and *The Static Corner, Used and Never Named* are the
refusals and the near-miss, which belong in a category that has no article about what the phase cannot do.

## 16. Six claims this note does not propose, and the articles that already hold them

Each was drafted, checked against the 67 articles of the parent category and the 25 of the five corner categories,
and withdrawn. The last two were withdrawn on a second pass, after the first draft of this section.

| proposed | verdict | already held by |
|---|---|---|
| *$(E/\Lambda)^2$ With No $\Lambda$* | cut | *The Truncated Action Above $M_{\mathrm{VR}}$*: the number, the two ends of the ignorance, and "a scale the phase does not name" |
| *Twenty-Five Percent Is a Warning* | cut | *The Mean-Field Action Above $M_{\mathrm{VR}}$*: $25\%$, $6.25\%$, and "not an error bar on a prediction" |
| *The Truncation Is a Premise, Not an Assumption* | cut | *The Truncated Action Above $M_{\mathrm{VR}}$*: eleven rows as a ceiling, four operators above it |
| *Nine and Seven* | cut | *The Particular Cases in the Primordial Phase, and What the Standard Model Adds* draws the comparison; only the counts are absent, and a count is a table in a note and not an article |
| *The Error Points the Other Way* | cut, and wrong | the Standard Model's classical corner is priced by $\alpha_s/\pi$, which falls as $\alpha$ grows; the corrected claim is *Two Couplings, One Corner* |
| *Two Cases in Disguise* | cut | *The Particular Cases…* already states that the de-gauging ray degenerates to the force-free case, and the critical endpoint is a case in the case tree |

**Why the second pass cut them.** The first draft had eleven titles and two of them failed on inspection: one
asserted that the classical corner's error moves one way across $M_{\mathrm{VR}}$, which is false because below the
restructuring the corner has two remainders and the larger one falls; the other restated a sentence the corpus
already prints. The lesson is the section's own: a title is worth writing when the claim is neither already written
nor wrong, and eleven minus two is the honest count.

**The clock is also written.** §5's $t=3.7\times10^{25}$ is *The Duration of the Primordial Phase*, which states
the same three assumptions and the same conclusion. The note keeps the derivation because the article does not
derive it from the phase's own content, and the article keeps the number because a reader wants it there.

**What is left is the ten.** Two about the error bar, four additive, four about refusals and near-misses — and not
one of them restates a corner that already owns five articles.

## Notation

A **case** assigns a value to a coefficient, and a zero deletes the row it owns. An **approximation** is a limit in
a ratio, with the density held fixed, the effective content derived, and the first neglected term as its error. A
**corner** is such a limit with an endpoint and an error, and the error is a **remainder** where a series is
truncated and a **bound** where no series exists. A corner is **paid** if it can supply a number for its first
neglected term and **unpaid** if it cannot, and **licensed** or **unlicensed** by whether that number needs a
parameter value the corpus has. α₄=g₄²/4π is the one coupling; b₀=34/3 is the one-loop coefficient, positive, so α₄
falls as the energy rises; ε_ad is the short-wavelength ratio, also called the adiabatic ratio, equal to 1/(γβ) on the
sixteen scalars; N=4 is the number of colours of SU(4); μ_Ξ and μ_s are the two scalar masses, giving eigenvalues μ_Ξ
fifteen times and μ_Ξ+4μ_s once; and Λ is the tower's scale, a process's cut-off and not a parameter of the phase.

## Further reading

[The Approximations of the Standard Model](approximations-of-the-standard-model.html). The companion, and §12's other
column.

[Particular Cases and Approximations in the Primordial Phase](../articles_physics/the-particular-cases-in-the-primordial-phase-and-what-the-standard-model-adds.html).
The dimensional argument this note inherits.

[The Primordial Potential](../articles_physics/the-primordial-potential-one-symmetric-minimum-above-m-c.html). The
symmetric minimum, and why the chiral limit has no condensate.

[The Effective Action of the Primordial Model](../articles_physics/the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html).
The derivative expansion the constant-background limit declares.

[The One-Loop Effective Potential of the Scalar Matrix](../articles_physics/the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html).
The $0.0570\lambda_1^2$.

[The Discipline of a Limit](../articles_internal/Archives/Approximations/the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html).
Truncation, error bar, arrow and check.
