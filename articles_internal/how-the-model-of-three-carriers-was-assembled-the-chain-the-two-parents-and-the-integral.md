# __How the Model of Three Carriers Was Assembled: The Chain, the Two Parents, and the Integral__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


> **Internal note, 2026-12-02.** Not an article: no menu links it and no sitemap lists it, though it builds like a
> reference page in the internal collection. It exists because the two public articles that produce this object do not
> cite each other, and a reader who holds both in hand still has to reconstruct the step between them. The work is the
> reconstruction, written once.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The one symbol this note had to change is the reduced constant: it is $\frac{1}{2\pi}$ here, because the anchor is the action and not its reduced form. Where the pre-migration articles wrote the reduced constant as the action over $2\pi$, this note writes $\frac{1}{2\pi}$, which is the same statement with the constant evaluated.

**What this note answers.** *The Complete Action of the Standard Model: The Integral of the Density* writes one
integral and says what an integral does to any density. *The Model: One Lagrangian, Three Carriers, and One Charge*
writes one five-line density and does not say how it was selected, or what its integral is. The question is the step
between them: by what sequence of moves does the forty-nine-row Standard-Model density become this five-line density,
and which of the two articles owns which half of the resulting action?

**The answer in five sentences.** The five-line density is the Standard-Model density taken through four moves —
truncate the tower, specialise to the electromagnetic $\mathrm{U}(1)$, restrict to one species, restrict to one
carrier per spin — and then assembled as the union of two parents, the electromagnetic projection and the free layer.
The truncation comes first because the tower is coupling-blind; the specialisation cannot be replaced by a limit
because $e\le\min(g,g_{\mathrm Y})$; the two restrictions cannot be replaced by any limit because species are
discrete. The union is not derivable from either parent, and its one constructive step is a single covariant
derivative applied to all three carriers, which is what makes "one charge" a property of the object rather than an
assumption about the world. The integral of that density is the general display with $\mathcal L=\mathcal L_{\text{Model}}$
and $\mathrm{d}^4r=\mathrm{d}^4r_\Phi$: it preserves the five lines, three carriers and four numbers and raises the
dimension to $[h]$, adding the functional, the variational principle, the phase and the boundary and no row.

**What this note is not.** It is not a new derivation: every step below is quoted from an article that owns it, and
the note's only claim to originality is the assembly of the four legs into one sequence with the arithmetic shown.
It does not re-check the physics. It does not touch the public articles. And it does not build the site.

## 1. Two Public Articles, and the Gap Between Them

**The first article, and what it owns.** *The Complete Action of the Standard Model* is a general construction applied
to one density. It states the boxed result

$$
S\equiv\int d^{4}r_{\Phi}\;\mathcal L,
\qquad
[S]=\text{action}=\left[\frac{1}{2\pi}\right]=[h]=ML^{2}T^{-1},
$$

and it draws three consequences: the integral is linear, so every count of the density survives it; the dimension is
fixed twice over, by the density and by the measure; and the integral is not a convenience but the object that is
varied, exponentiated and continued. It also states what the integral *adds* — a functional, a variational principle,
a phase $e^{2\pi iS}$ and a boundary term — and what it does not add, which is a row. The article is explicitly an
instance of the more general *The Complete Action of a Model: The Integral of Any Density*, and it says so.

**The second article, and what it owns.** *The Model: One Lagrangian, Three Carriers, and One Charge* writes

$$
S=\int\mathrm{d}^{4}r\;\mathrm{Sc}\Bigl[-\tfrac14\tilde F\tilde F^{\natural}
+\bar\psi\,\bigl(i\tilde\nabla_{\mathrm{gco},\Phi}-2\pi\nu_{1/2}\bigr)\psi
+(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)^{\natural}(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)
-4\pi^{2}\nu_0^{2}\,\tilde\Xi^{\natural}\tilde\Xi
-\tfrac{\varpi_{\mathrm{cpl}}}{4}\bigl(\mathrm{Sc}(\tilde\Xi^{\natural}\tilde\Xi)\bigr)^{2}\Bigr],
$$

with $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$. It says of itself that it
is "the object the whole category is about, written once: one functional, five terms, three carriers, one abelian
charge, four free numbers". It derives the current, the field equation and the stress, and it lists its absences. It
states no measure convention beyond "$\mathrm{d}^4r$ is the four-volume element", no dimension of the action, and no
phase.

**The gap, stated plainly.** The second article's display *is* the first article's display with $\mathcal L$ replaced
by the five-line expression and the measure written in the older notation. Neither article says so, and each is
complete without the other: the first is about the integral, the second about the integrand. The remaining sections
supply the missing sentence in both directions — what reduction produces the integrand, and what the integral does to
it.

**A note on the count of "articles".** The corpus now has three densities of this kind — the Standard Model's, the
primordial model's and this one — and the general article's §*Two Instances* names two. The third is not wrong; it is
unnamed. That is open point **O2** in §10.

## 2. The Two Objects, and the Dictionary Between Their Measures

**Density and action.** The density is a function of one point, an energy per volume, dimension $ML^{-1}T^{-2}$. The
action is a functional of a configuration over a region. Everything that needs more than one point — stationarity, the
boundary, the phase, the Legendre transform — begins at the integral. This is the first article's content and it is
not repeated here.

**The measure, in two writings.** The corpus integrates in $\mathrm{d}^{4}r_{\Phi}$, four lengths, with the conversion, which is one here, in front. The Model and QED write $\mathrm{d}^{4}r$, the four-volume, with no conversion in front. They are the
same number:

$$
\mathrm{d}^{4}r=\mathrm{d}t'\,\mathrm{d}^{3}r=\mathrm{d}r'_{t}\,\mathrm{d}^{3}r
=\mathrm{d}^{4}r_{\Phi},
\qquad
\int\mathrm{d}^{4}r\;\mathcal L=\int\mathrm{d}^{4}r_{\Phi}\;\mathcal L .
$$

So the Model's display is the general display with the conversion already divided out. This is worth stating because
the two articles write the same measure with two symbols, and a reader comparing them line by line will otherwise
think a conversion has been lost.

**Which object fixes what.** The division of labour is exact and worth a table, because it is the answer to "which
article owns which half".

| Question | Owner |
|---|---|
| which rows, which coefficients, how many terms | the Model article (and the census it quotes) |
| which measure, which conversion, which dimension | *The Complete Action of a Model: The Integral of Any Density* |
| the counts preserved by the integral | both, stated once each |
| the phase, the boundary, the tower | *The Complete Action* (the Model is silent) |
| the current, the field equation, the stress of this functional | the Model article (the action articles are silent) |

**The instance relation, in one line.** The Model is to *The Complete Action of the Standard Model* what
$S_{\mathrm{SM}}$ is to *The Complete Action of a Model*: an instance. The difference is that the instance is written
first and the general article never names it.

## 3. The Chain: Four Moves, Three Kinds

**The sequence.** The corpus states it in *Relativistic Quantum Theory: Nineteen Parameters to Four*, and the Model
article is its terminus:

$$
\mathcal L_{\mathrm{SMEFT}}
\;\xrightarrow[\ p/\Lambda\to0\ ]{\text{expansion}}\;
\mathcal L^{(4)}
\;\xrightarrow[\ \mathrm{U}(1)_{\mathrm{em}}\ ]{\text{specialisation}}\;
\mathcal L_{\mathrm{em}}
\;\xrightarrow[\ \text{one species}\ ]{\text{restriction}}\;
\mathcal L_{\text{QED}}
\;\xrightarrow[\ \text{three spins}\ ]{\text{restriction}}\;
\mathcal L_{\text{Model}} .
$$

**Four moves, and only three kinds.** The first arrow is an expansion, the second a specialisation, the third and
fourth restrictions. The distinction matters because only the first has an error bar: an expansion is a stopped
series, a specialisation sets a parameter's value, and a restriction changes the field list while holding every
parameter's value. The Model has no truncation ratio, so its error is the measurement's and its scope is a list.

| Arrow | Kind | What varies | What it removes | Why it is that kind |
|---|---|---|---|---|
| $1$ | expansion | $p/\Lambda$ | the tower, $d\ge5$ | the first neglected term is the error |
| $2$ | specialisation | the group, to $\mathrm{U}(1)_{\mathrm{em}}$ | gluon, $W$, $Z$; colour; $\mathrm{SU}(2)$ vertices | $e\le\min(g,g_{\mathrm Y})$ blocks a limit |
| $3$ | restriction | the species list | eleven fermion kinetics, eight masses, nine Yukawas, mixing | species are discrete |
| $4$ | restriction | the carrier list | nothing; one carrier per spin is kept | the three spins are kept, not cut |

**Why the truncation comes first.** The tower above dimension four is coupling-blind: its coefficients are fixed by the
high-scale content and not by $g$ or $g_{\mathrm Y}$. A specialisation that removes a carrier removes part of what
fixes those coefficients, so truncating after the specialisation would give different coefficients for the terms that
remain. The order is forced, and it is the reason the Model is a case of the dimension-four truncation and not of the
full SMEFT.

**Why the projection is not a limit.** The charge is bounded by the couplings it is made of,
$e=g g_{\mathrm Y}/\sqrt{g^{2}+g_{\mathrm Y}^{2}}\le\min(g,g_{\mathrm Y})$. Every path in coupling space that
switches off a carrier switches off the charge with it. So the photon cannot be reached by any coupling limit, and the
projection is a separate move with no error bar.

**Why the two restrictions are not limits either.** There is no continuous parameter that interpolates between twelve
fermions and one: the muon either is in the theory or is not. The same holds for the carriers. Both restrictions are
exact, and they commute, because they act on independent coordinates of the same list — which is why the resulting
category factors into a spin-$\tfrac12$ family, a spin-$1$ family and a spin-$0$ family with no cross-terms.

## 4. What This Branch Keeps: 5 + 1 + 43

**The ledger, read from the census.** The census is the arbiter: a row that is not in its table is not a piece of the
display. Read one row at a time, the Model draws on it as follows.

| Row | Piece | Constant in the display | In this branch | Status |
|---|---|---|---|---|
| $2$ | $\tilde F\tilde F^{\natural}$ | $1$ | $1$ | kept |
| $5$ | scalar kinetic | $1$ | $1$ | kept in form; the carrier is complex |
| $19$ | one fermion kinetic | $1$ | $1$ | kept, one species |
| $26$ | the abelian vertex | $e$ | $q$ | kept, inside the derivative |
| $36$ | one fermion mass | $m_e$ | $m_{1/2}$ | kept, one species |
| $6$ | scalar mass | $m_h^{2}$, an image of $\lambda v^{2}$ | $m_0^{2}$ | borrowed; constant freed |
| $48$–$49$ | the two Proca masses | $\tfrac14\hat g^{2}v^{2}$, $\tfrac14(\hat g^{2}+\hat g_{\mathrm Y}^{2})v^{2}$ | $0$ | absent: the massless branch |

**The arithmetic.** Five rows are kept with their constants, one is borrowed in form with its constant freed, and
forty-three are absent:

$$
5+1+43=49 .
$$

**The sibling ledger, and why it differs.** *Nineteen Parameters to Four* prints $5+3+41=49$, because its branch keeps
the vector mass and sets the quartic to zero. The two ledgers differ by exactly rows $48$–$49$: borrowed there,
absent here. This is the branch choice of §5, and it is the only difference between the two accounts of the same
category. A reader who checks one against the other and finds a discrepancy has found the branch, not an error.

**The quartic is outside the census, and the ledger must not absorb it.** The census's quartic is row $12$, $h^{4}$ on
a *real* scalar. The Model's $-\tfrac{\varpi_{\mathrm{cpl}}}{4}(\mathrm{Sc}\,\tilde\Xi^{\natural}\tilde\Xi)^{2}$ is
the complex analogue: same role, different field content, no census row. The functional has five lines, and the quartic
sits inside the scalar line as the one structure in it that the census does not contain. The honest sentence is
therefore: *the census arithmetic is $5+1+43=49$; the quartic is a structure the functional carries and the census
does not.* A ledger that counted the quartic as a row of the display would be counting a row that is not there.

**The projection read one species at a time.** The projection keeps twenty rows: the curvature, nine charged
kinetics, the one abelian vertex and nine masses. One species takes one out of each family:

$$
20\;\longrightarrow\;1+(1+1)+1=4 ,
$$

and the Model's five are those four plus the scalar's kinetic row, which the projection does not supply because the
display's scalar is a doublet and the Model's is a charged singlet. That fifth row is the free layer's, and it is the
first appearance of the two-parent structure.

## 5. The Numbers: Five Coefficients, Four Printed

**The inventory.** Five numbers multiply rows of the functional; each branch prints four, because each sets one to
zero. The Model's branch sets the vector mass to zero and keeps the quartic.

| Number | Multiplies | Dimension (corpus grading) | This branch |
|---|---|---|---|
| $q$ | every covariant derivative | $M^{1/2}L^{1/2}=[e]\,[h]$ | free, measured |
| $m_{1/2}$ | $\bar\psi\psi$, through $2\pi\nu_{1/2}$ | $M$ | free, measured |
| $m_0$ | $\tilde\Xi^{\natural}\tilde\Xi$, through $4\pi^{2}\nu_0^{2}$ | $M$ | free, unmeasured |
| $\varpi_{\mathrm{cpl}}$ | $(\mathrm{Sc}\,\tilde\Xi^{\natural}\tilde\Xi)^{2}$ | $M^{-1}L^{-3}T^{2}=2\pi$ | free; sign fixed positive |
| $m_1$ | $\tilde A\tilde A^{\natural}$ | $M$ | $0$ in this branch |

**Why four and not five.** The two branches are the two ways to print four from five. The Model keeps the quartic and
sets $m_1=0$, because its photon is the Maxwell field; the parent ledger keeps the vector mass and sets the quartic to
zero, because its scalar sector is a doublet. *Four Numbers, Two Units, and the Fifth Number the Other Branch Needs*
states both counts and the rule that produces them; the Model's article prints only its own.

**The two units.** $h$ multiplies no row and $c$ is one. $h$ appears in $2\pi q$ and in the mass frequencies $m$; $c$
is the conversion between $r'_{t}$ and $t'$. The census test is the one the action
articles use: a parameter multiplies a row's coefficient, a unit does not. So the functional has four parameters and
two unit conversions, and a count of six would be a count in the wrong kind.

**One charge, and its normalisation.** The Model's vertex coefficient is $2\pi q$; the Standard Model's is $e$. The
two symbols are the same physical coupling in two normalisations,

$$
2\pi q=e
\qquad\Longrightarrow\qquad
q=\frac{1}{2\pi}\,e ,
$$

which is why the Model's $q$ carries $[e][h]$ in the table above, the factor $2\pi$ being the reduced constant read backwards and why "one charge" is a statement about *one
constant*, not about a value shared with the display's $e$. This is open point **O3**: the relation is correct and
nowhere written, so a reader comparing "four numbers" with the parent ledger's "four" cannot tell whether the two
counts are comparable. They are: the conversion is the same for all three carriers, which is exactly what makes
universality a property of the object.

## 6. The Union of Two Parents

**What the electromagnetic projection supplies.** The charge, the field term $\tilde F\tilde F^{\natural}$, and the
Ward identity that comes with them — for one species. Restricted to one species this is QED exactly, and the Model
contains *The Lagrangian and Quantum Electrodynamics* as its spin-$\tfrac12$ block.

**What the free layer supplies.** The matter carriers with free masses. The display has no *abelian* charged scalar
and no *abelian* charged fermion as such: its $W$ is $\mathrm{SU}(2)$ and its $H$ a doublet. So the carriers the
projection needs are taken from the free layer, where they exist as free fields with free masses. De-gauging is the
move that produces that layer, and it is what frees the masses: once the vacuum is gone, nothing relates a vector's or
a scalar's mass to a coupling.

**Why neither parent is a limit of the other.** The projection approaches one species along $e\le\min(g,g_{\mathrm Y})$;
the free layer approaches by switching the couplings off entirely, which gives zero charge. The two approaches are
different limits, neither produces the other, and the functional is the union taken *after* both. That is the
category's own step: a consistent object that neither parent derives.

**The constructive step is one substitution.** The union is performed by applying one covariant derivative to all
three carriers:

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i q\tilde A_\Phi .
$$

**Why minimal coupling is the unique local choice.** Replace the phase locally,
$\tilde\Xi\mapsto e^{i\Lambda}\tilde\Xi$, $\psi\mapsto e^{i\Lambda}\psi$. The kinetic terms shift by a term in
$\partial\Lambda$, and the shift is cancelled exactly by
$\tilde A_\Phi\mapsto\tilde A_\Phi-\frac{1}{2\pi q}\partial\Lambda$. Nothing else cancels it: a coupling outside the
derivative would leave a term in $\partial\Lambda$ that no shift of $\tilde A_\Phi$ can absorb, because the shift can
only enter through the derivative; and a coupling with a different power of $\tilde A_\Phi$ would leave a mismatch at
order $q^{2}$. So the placement is forced, and $q$ is the constant in both the shift and the current.

**The three appearances of $q$, and why they are one.** It appears in the derivative, in the conserved current that
varying $\tilde A_\Phi$ produces, and in each vertex when the derivative is expanded. The Model's §*The Current,
Derived* shows the variation producing one current with the same $2\pi q$, and §*The Field Equation and the
Conservation* shows $(\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi=0$ as an identity, not an equation of motion. The
equality of the three is the Ward identity at tree level.

## 7. The Five Lines, Their Ancestry, and What Changed in Form

**Line by line.** The Model's own introduction names the article that owns each term; the chain says why those and
only those are present. Both are needed, and this is the table that joins them.

| Line | Ancestry | Change of form in the assembly |
|---|---|---|
| $-\tfrac14\tilde F\tilde F^{\natural}$ | row $2$, the Maxwell article | sign and pairing are the Maxwell article's; nothing re-derived |
| $\bar\psi(i\tilde\nabla_{\mathrm{gco}}-2\pi\nu_{1/2})\psi$ | row $19$ + row $36$, the Dirac block | one species; the mass is $2\pi\nu$, a wave number, not $m$ |
| $(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)^{\natural}(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)$ | row $5$, the scalar article | the field is complex, so the $\tfrac12$ of the real row is absent |
| $-4\pi^{2}\nu_0^{2}\tilde\Xi^{\natural}\tilde\Xi$ | row $6$, the scalar article | the constant is freed: $m_0$ is a number, not $\lambda v^{2}$ |
| $-\tfrac{\varpi_{\mathrm{cpl}}}{4}(\mathrm{Sc}\,\tilde\Xi^{\natural}\tilde\Xi)^{2}$ | rows $11$–$12$ in role only | the display's $h^{3},h^{4}$ are on a real field; this is the complex analogue |

**Three of the changes are worth a sentence each, because each is a place a reader could think a term was invented.**

*The half.* Row $5$ of the display is $\tfrac12\partial h\partial h$ because $h$ is one real field. A complex field
has two real components, and the $\tfrac12$ is absorbed into the pair. The row is the same row; the coefficient is the
same coefficient; the degree-of-freedom count has doubled. That is open point **O4**, and it is the reason the
Model's scalar carries "the particle and its antiparticle" as two polarisations.

*The mass as a wave number.* $2\pi\nu_{1/2}$ and $4\pi^{2}\nu_0^{2}$ are $2\pi m_{1/2}$ and $(2\pi m_0)^{2}$. The
corpus refuses to name the reduced constant, and at $h=1$ it is the number $\frac{1}{2\pi}$, so naming it would print a
number where $2\pi$ already is: the mass enters as a frequency and the $2\pi$'s are carried explicitly. This is not a choice of units; it is the bookkeeping that makes $\bar\psi\psi$ — dimension $MT^{-2}$ in the
corpus's grading — close on an energy density when multiplied by an inverse length.

*The quartic's ancestry.* The display's row $12$ is $\lambda h^{4}$. The Model's quartic is
$(\tilde\Xi^{\natural}\tilde\Xi)^{2}$ on the complex carrier, which is the only renormalisable self-interaction
available to a complex scalar in four dimensions: $\tilde\Xi^{6}$ is dimension six and $\tilde\Xi^{3}$ is not
phase-invariant. So the quartic's presence and uniqueness are consequences of dimension and symmetry, and its
constant's *magnitude* is free while its *sign* is not: $\varpi_{\mathrm{cpl}}>0$ is required for the potential to be
bounded below, which the Model's §*The Stress and the Energy* states as the one constraint the count does not remove.

**One further vertex count, since the article prints none.** Expanding the derivative gives three vertex types and
only three: $\bar\psi\mathbf{g}_{\mu}\tilde A_{\mu}\psi$, $\tilde\Xi^{\natural}\tilde A\tilde\Xi$ and
$\tilde\Xi^{\natural}\tilde A\tilde A\tilde\Xi$, at orders $q^{1},q^{1},q^{2}$. There is no $q^{3}$ and no fourth
type, which is the statement that the coupling is minimal: every higher power of the connection is a power of the same
two terms and not a new structure.

## 8. The Integral Applied

**The display.** With $\mathcal L_{\text{Model}}$ the five-line expression and $\mathrm{d}^{4}r=\mathrm{d}^{4}r_\Phi$,

$$
S_{\text{Model}}=\int\mathrm{d}^{4}r\;\mathcal L_{\text{Model}}
=\int\mathrm{d}^{4}r_{\Phi}\;\mathcal L_{\text{Model}} .
$$

**What the integral preserves.** The five lines, the three carriers and the four printed numbers. Linearity forbids the
integral from adding or removing a term, and the sums over the three carriers and over the four numbers are finite, so
each sum commutes with the integral. A reader who counts on the action counts on the same five lines as a reader who
counts on the density.

**What the integral adds.** Four things, and the Model's own sections use three of them. The functional $S[\psi,\tilde\Xi,\tilde A_\Phi]$
is what §*The Current, Derived* varies; the variational principle is what returns the coupled Dirac, Klein–Gordon and
Maxwell equations; the boundary term is what makes the action, and not the density, the object that carries boundary
data. The fourth, the phase, the Model never writes — it belongs to the action articles, and the Model's silence is
correct but is the reason **O1** exists.

**The dimension, in the corpus's grading.** The density is an energy per volume, $ML^{-1}T^{-2}$; the measure and the
conversion together are $L^{3}T$; the product is $ML^{2}T^{-1}=[h]$. Nothing in the five-line expression is
dimensionally anomalous, and that is the statement that the functional is power-counting renormalisable in four
dimensions. The row-by-row check is the action article's and is not repeated here.

**The tower, named once.** The Model's functional is a truncation: above dimension four, operators of dimension $d$
enter with coefficients of dimension $4-d$, each term is a density of the same dimension, and the integral of each is
an action. The tower changes the *value* of $S$ and never its dimension. The Model does not print the tower, and the
article that does is *A Particular Case of the SMEFT Lagrangian*.

## 9. Checks

Each check is arithmetic a reader can repeat. All are made with $h$ carried.

1. **One constant of action, four disguises.** $2\pi\nu_{1/2}=2\pi m_{1/2}$,
   $4\pi^{2}\nu_0^{2}=(2\pi m_0)^{2}$, $2\pi q=2\pi q$, and the phase $e^{2\pi iS}=e^{2\pi iS}$. The Model writes
   every $2\pi$ explicitly and never names the reduced constant, which at $h=1$ is the number $\frac{1}{2\pi}$; naming
   it would replace a printed $2\pi$ by its own value. That is the corpus's convention and it is internally consistent —
   except in the phase, which is **O1**.
2. **The row arithmetic.** $5+1+43=49$, and the sibling ledger's $5+3+41=49$. The difference is rows $48$–$49$, which
   is the vector mass: borrowed there, absent here.
3. **The projection, one species at a time.** $1+(1+1)+1=4$ out of $20$. The four are the curvature, a kinetic with its
   mass, and the one vertex; the fifth row of the Model is the free layer's scalar kinetic.
4. **Five coefficients, four printed.** $m_{1/2}$, $m_0$, $q$, $\varpi_{\mathrm{cpl}}$ printed; $m_1=0$. The count is
   the count of parameters, and the two units are not in it.
5. **The arity in $q$.** $q^{0}$ free, $q^{1}$ three-point, $q^{2}$ seagull, and nothing higher. Three vertex types
   from one constant.
6. **The measure dictionary.** $\mathrm{d}^{4}r=\mathrm{d}^{4}r_\Phi$, so
   $\int\mathrm{d}^{4}r\,\mathcal L=\int\mathrm{d}^{4}r_\Phi\,\mathcal L$; the conversion stands once, and
   $[\mathrm{d}^{4}r]=L^{3}T$.
7. **The mass terms close.** $[\bar\psi\psi]=MT^{-2}$ and $[2\pi\nu]=L^{-1}$, so the row is $ML^{-1}T^{-2}$;
   $[\tilde\Xi^{\natural}\tilde\Xi]=MLT^{-2}$ and $[4\pi^{2}\nu^{2}]=L^{-2}$, so that row closes too.
8. **The quartic closes.** $[(\mathrm{Sc}\,\tilde\Xi^{\natural}\tilde\Xi)^{2}]=M^{2}L^{2}T^{-4}$ and
   $[\varpi_{\mathrm{cpl}}]=M^{-1}L^{-3}T^{2}=2\pi$, so the row is $ML^{-1}T^{-2}$.

## 10. Open Points

Each item is a small, checkable discrepancy or silence found while writing this note. None of them changes the physics
of the two articles. Their actions are one line each, and none is taken here.

**O1. The phase, missing its $2\pi$, in exactly two files.** The Model's §*The dimensions, term by term* writes the
exponential as $e^{iS}$; the action articles write $e^{2\pi iS}$. Counted over the physics folder, ten files write
the literal $e^{2\pi iS}$ and two write $e^{iS}$ — the Model and *Four Numbers*, which is the Model's companion.
With $h$ the Planck constant, as the same articles' $2\pi q$ implies, the two displays differ by a factor $2\pi$ in
the exponent, and the phase is wrong by a $2\pi$ in exactly the two files of one family. *Action:* one character in two
files, $e^{2\pi iS}$.

**O2. The instance is never named.** The Model does not cite *The Complete Action of the Standard Model* or the
general article, and the general article's §*Two Instances* names the Standard Model and the primordial model only. The
corpus therefore has three densities of this kind and a general article that lists two. *Action:* add the Model as a
third instance, and one Further Reading line in the Model article.

**O3. $q$ and $e$ are one coupling in two normalisations.** The Model's vertex is $2\pi q$, the display's is $e$, so
$q=\frac{1}{2\pi}e$. "One charge" is true and the count "four" is right, but a reader comparing the Model's four to the parent
ledger's four cannot see that the charge entries are the same number in two units. *Action:* one sentence in the
Model's Conventions giving the relation.

**O4. Row $5$ is a real row carried by a complex field.** The row count is unchanged (one row, one coefficient) but the
degree-of-freedom count doubles, and the $\tilde\Xi^{\natural}\tilde A\tilde\Xi$ piece that the row contains sits on the
eaten Goldstone in the covariant description — it is absent from the unitary-gauge display — and on the physical
charged scalar here. *Action:* one sentence in the ledger's "kept in form" column.

**O5. The quartic is not a census row.** See §4. The arithmetic $5+1+43=49$ is closed only if the quartic is left
outside the census. *Action:* say so, once, where the five lines are counted.

**O6. The quartic's dimension, recomputed.** *Four Numbers* gives $\varpi_{\mathrm{cpl}}$ the dimension
$(\text{field})^{-2}(\text{length})^{-4}$. With $[\tilde\Xi]=M^{1/2}L^{1/2}T^{-1}$ that is $M^{-1}L^{-5}T^{2}$, while
the monomial fixes $M^{-1}L^{-3}T^{2}=2\pi$ — a difference of $L^{-2}$. *Action:* confirm which is intended;
the monomial's value is the one the row check accepts.

**O7. Two fives, and they are different lists.** The Model's "five terms" counts lines; *Four Numbers*' "five
coefficients" counts numbers. The fermion line carries two coefficients ($1$ and $2\pi\nu_{1/2}$), so the fives are
not the same five. *Action:* one clause where each is introduced, so that a reader does not read the coincidence as a
claim.

## Notation, as Used Here

| Symbol | Meaning |
|---|---|
| $\mathcal L_{\text{Model}}$ | the five-line density of *The Model: One Lagrangian, Three Carriers, and One Charge* |
| $S_{\text{Model}}$ | its integral, $\int\mathrm{d}^{4}r_\Phi\,\mathcal L_{\text{Model}}$ |
| $\mathrm{d}^{4}r$ | the four-volume element of the Model's and QED's writing, $\mathrm{d}^{4}r_\Phi$, dimension $L^{3}T$ |
| $\mathrm{d}^{4}r_\Phi$ | the corpus's measure, four lengths, dimension $L^{4}$ |
| $\tilde\nabla_{\mathrm{gco},\Phi}$ | $\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$, the one covariant derivative |
| $\nu_{1/2},\ \nu_0$ | $m_{1/2}$, $m_0$; $2\pi\nu=m$ |
| $\varpi_{\mathrm{cpl}}$ | the quartic coupling, $2\pi$ in the corpus's grading |
| the reduced constant | $\frac{1}{2\pi}$; written as the action over $2\pi$ in the pre-migration articles and never named there |
| $5+1+43$ | the census arithmetic of this branch; the sibling's is $5+3+41$ |
