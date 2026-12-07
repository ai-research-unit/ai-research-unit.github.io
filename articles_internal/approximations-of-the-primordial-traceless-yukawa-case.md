# The Approximations of the Primordial Traceless-Yukawa Case

Internal working note. No menu links it and no sitemap lists it. Third of the set: the parent's *The Approximations of
the Primordial Phase*, the force-free case's note, and this one.

The case is $y'=0$. That deletes row $11$, the trace-Yukawa structure $y'(\operatorname{tr}\Xi)\bar\xi\xi$, and the
counts move: eleven rows to ten, seven vertex types unchanged, ten constants to eight, five blocks to four. The
force-free case edited a value inside rows it kept; this case removes a row whole.

The deleted row enters the fermion mass matrix in one way only, and everything below is a consequence of it:

$$
y'(\operatorname{tr}\Xi)\mathbb 1=4y't\,\mathbb 1 ,
$$

since $\operatorname{tr}\mathbb 1=4$ and $\Xi=t\mathbb 1+\Xi_{0}$ with $\operatorname{tr}\Xi_{0}=0$. It is a
**uniform shift of all four Dirac masses, proportional to the trace coordinate**. It is not a splitting, not a
flavour coupling, and not a correction at $t=0$.

**A correction to this note's own first draft.** The first version said eight of the nine limits evaluate something
at $\operatorname{tr}\Xi=0$ and therefore cannot see the row. That was an assertion, not a derivation, and it is
false: the finite-temperature corner evaluates the bath wherever the field is, and the thermodynamics article says
in as many words that at $\operatorname{tr}\Xi\neq0$ the parent's fermionic pressure has a term the case does not
have at all. The honest count is six untouched, two reached by a shift, one reached by an absence.

## 1. Which corners can reach the row

**The rule.** The deletion changes a quantity if that quantity contains a fermion mass and is evaluated at
$\operatorname{tr}\Xi\neq0$, **or** if it counts the Yukawa structures. Two different mechanisms, and they do not
give the same kind of change.

**The first mechanism is a shift.** A quantity built from the four masses moves because $4y't$ moves them. The shift
is common, so anything depending only on mass *differences* is untouched, and anything depending on the common part
moves. This is why the spectrum's ratios survive and its position does not.

**The second mechanism is a count.** A quantity that asks *how many structures contribute* loses one, and the
change is discrete: the term is gone, not small.

**What neither mechanism touches.** Anything with no fermion in it — $b_{0}$, the scalar loop, the gauge loop, the
connection's sector — and anything built from the traceless part alone, because $t$ does not appear there.

## 2. The nine

| # | limit | parameter | at $y'=0$ | which mechanism |
|---|---|---|---|---|
| 1 | classical, $\varepsilon_{\mathrm{cls}}\to0$ | $\varepsilon_{\mathrm{cls}}$ | unchanged | none: the remainder is $\alpha_{4}/\pi$ and the scalar's $9\lambda_{1}^{2}$, and neither holds a Yukawa |
| 2 | short-wavelength, $\varepsilon_{\mathrm{ad}}\to0$ | $\varepsilon_{\mathrm{ad}}$ | unchanged | none: the ratio lives on the scalars |
| 3 | low-energy, $p/\Lambda\to0$ | $p/\Lambda$ | unchanged | none: the cut is the premise, and the row is inside the eleven, not above them |
| 4 | mean-field, $1/N\to0$ | $1/N$ | unchanged | none: $N=4$ is the group's |
| 5 | strong-coupling, $1/g_{4}\to0$ | $1/g_{4}$ | unchanged | none: $g_{4}$ and the connection's objects hold no Yukawa |
| 6 | decoupling, $E/\mu\to0$ | $E/\mu$ | **reached off the origin** | shift: the heavy mass is $3yv+4y't$, so the expansion's radius moves with $t$ |
| 7 | trace-mode, $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})\to0$ | the mass ratio | **reached, decisively** | shift: it is the limit that *is* the trace direction |
| 8 | high-temperature, $\mu_{\Xi}/T\to0$ | $\mu_{\Xi}/T$ | **reached by an absence** | count: the pressure loses the trace structure's term whole |
| 9 | homogeneous, $\partial^{2}/m^{2}\to0$ | $\partial^{2}/m^{2}$ | unchanged | none, and for the stronger reason: the fermion term is a function of $\Xi_{0}$ alone, so it is $t$-independent at every order |

**Six, two, one.** Six limits hold no Yukawa or hold only $\Xi_{0}$, so no value of $t$ can show them the row. Two
move by the common shift, and they are not independent: corner 6's radius and corner 7's rigidity are the same
derivative, $\partial_{t}\mathbb M=4y'\mathbb 1$. One moves by losing a term, and it is the only one of the nine
whose change is discrete.

**A note on corner 9.** It is the strongest of the six, not the weakest. The one-loop fermion term depends on
$\Xi_{0}$ only — the corpus states $\partial_{t}V_{1}^{\xi}=0$ — so the homogeneous limit's object is independent of
the coordinate the deletion acts on at *every* order, not merely at the leading one.

## 3. The books: what the case prints and what the parent prints

| printed number | source | depends on the row? |
|---|---|---|
| $b_{0}=34/3$ | $\tfrac{11}{3}C_{A}-\tfrac43T_{R}N_{f}-\tfrac16T_{S}n_{s}$: representations and counts | no |
| $\alpha_{4}/\pi=1.85\%$ | $b_{0}$ and the imported $\alpha_{4}=0.0581$ | no |
| $0.0570\lambda_{1}^{2}$ | the scalar loop $9\lambda_{1}^{2}/64\pi^{2}$ | no: the **scalar** loop holds no Yukawa |
| $84y^{4}v^{4}$ | $\operatorname{tr}(y\Xi_{0})^{4}$ on $D$ | no: $\Xi_{0}$ is $t$-independent |
| $81:3$ and $-126$ | $3^{4}$ against $3\cdot1^{4}$, and $84\cdot\tfrac32$ | no: same reason |
| $y<2.449\sqrt{\lambda_{1}}$ | $y^{4}$ against $36\lambda_{1}^{2}$ | **yes, in its form** |

**The last row is the subtle one, and it moves by the second mechanism.** The threshold's value, $2.449=\sqrt 6$,
does not change. What changes is the sum: in the parent the fermion side is a competition between $\lambda_{1}$ and
**two** structures, $y$ and $y'$; in the case it is between $\lambda_{1}$ and **one**. The change is in how many
terms stand against the scalar, not in any term's value.

**Why the third column needs two different reasons, and why saying so matters.** $0.0570\lambda_{1}^{2}$ is quoted
on the parent's identity background, where $t\neq0$; it is untouched because the scalar loop has no Yukawa, not
because it sits at the origin. $84y^{4}v^{4}$ is untouched because $\Xi_{0}$, not $t$. A ledger that silently uses
one justification for both would be right about the answers and wrong about why, which is the error this note exists
to prevent.

**The count that matters.** Ten rows against eleven, eight constants against ten, four blocks against five, one
modulus fewer — and six printed numbers identical. The case is a different model whose measurements, at the points
where they are made, are its parent's.

## 4. Where the deletion is not a perturbation

**Corner 7 stops at a potential the deletion never entered.** The trace-mode limit freezes the trace direction. It
finds $\partial_{t}V_{1}^{\xi}=0$ — the one-loop fermion term is built from $y\Xi_{0}$ and is $t$-independent — and
a tree tilt that is the quartic's: $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}=-96\lambda_{1}v^{3}t$ on the reference
direction, which with $\lambda_{5}=0$ is the trace-direction article's $-96(\lambda_{1}+\lambda_{5})v^{3}$. Neither
term contains $y'$. **The corner leaves the origin and finds a potential in which the deleted row does not appear.**

**What it does find is rigidity.** On $\Xi=t\mathbb 1+vD$ the parent's masses are $y(t-3v)+4y't$ once and
$y(t+v)+4y't$ three times; the case's are the same with the last term deleted. The splitting is $4yv$ in both. The
difference is that in the parent all four masses translate together as $t$ varies and in the case they do not. So
the case is **rigid along the trace direction where the parent is displaceable**, and the rigidity is a property of
the spectrum that no printed number of the category records.

**Corner 8 is where the deletion stops being a shift and becomes an absence.** The thermodynamics article states
that the case's identity is the parent's "with one substitution, and the substitution changes no coefficient of the
identity's structure" — and then, one section later, that this "does not mean the equation of state is the parent's
with a small correction. The trace structure's contribution is absent, not small: at $\operatorname{tr}\Xi\neq0$
the parent's fermionic pressure has a term the case does not have at all."

**Why that sentence is the second article.** It is the corpus admitting that the two models differ by a *term* at
finite temperature, not by a correction — and it says so in the same category that begins by reporting that the
trace identity "changes no coefficient". Both statements are true, and together they say something the articles do
not: **the identity's structure is unchanged while the function it is an identity about has lost a piece**, so an
error bar computed on one model does not transfer to the other. At $T\to\infty$ both reduce to the same
Stefan–Boltzmann count, and the difference reappears as soon as the bath resolves the masses. The corner's small
parameter $\mu_{\Xi}/T$ is the same in both models; the object it expands is not.

**And the corpus says where the two coincide.** "At $\operatorname{tr}\Xi=0$ the two mass structures coincide … so
the case's equation of state equals the parent's on the traceless surface. That is the same coincidence the mass
ratio records at $\tau=0$, seen at the level of the bath." That is the origin again, and it is why the thermal
corner is the one that must be written: it is the only corner of the nine that leaves the origin and finds a
difference of *kind* rather than of size.

## 5. The two articles

Two, and they divide by mechanism rather than by corner: one about the bookkeeping at the origin, one about the
places the origin is left.

| slot | corners | title | slug | the claim |
|---|---|---|---|---|
| The Particular Cases | 1–5, 9 | *The Deleted Row Is Invisible Where the Numbers Are Taken* | `the-deleted-row-is-invisible-where-the-numbers-are-taken` | row $11$ enters the fermion mass matrix only as $4y't\,\mathbb 1$ and the one-loop fermion term only through $\Xi_{0}$, so the six limits that hold no Yukawa or hold only the traceless part cannot see it at any $t$; the case prints the parent's $b_{0}$, $\alpha_{4}/\pi$, $0.0570\lambda_{1}^{2}$ and $84y^{4}v^{4}$ unchanged, and the one printed number that moves — the $2.449\sqrt{\lambda_{1}}$ threshold — moves because the parent sums two Yukawa structures against $\lambda_{1}$ and the case one |
| The Applications | 6, 7, 8 | *Not a Correction, a Term* | `not-a-correction-a-term` | the three limits that leave $\operatorname{tr}\Xi=0$ find a difference of kind and not of size: the trace-mode limit arrives at a potential the deletion never entered and finds the spectrum rigid where the parent's translates; the high-temperature limit loses the trace structure's contribution to the pressure whole — "absent, not small" — so the trace identity keeps its structure while the function it governs loses a piece and no error bar transfers between the models |

**Why the first goes to the Particular Cases shelf.** Its subject is the case's books against its parent's, which is
that shelf's question, and the shelf already holds the twin statement that the branch is a choice of leaf.

**Why the second goes to the Applications shelf.** The three corners it covers are the ones a user of the case
would apply, and the claim is about what they deliver: a rigid spectrum, a missing thermal term, and no transferable
error bar.

**Why not one article.** They answer different questions — "what does the case print" and "what does the case do" —
and merging them produced a draft whose central table needed two incompatible justifications in one column.

## 6. What this note does not claim

It does not claim the case is the same model as its parent. Ten rows against eleven, eight constants against ten,
one modulus fewer, a rigid spectrum, and a thermal pressure missing a term.

It does not claim the six are insensitive in general. They are insensitive because they hold no Yukawa or hold only
$\Xi_{0}$; a limit that left the traceless surface and held a fermion would see the row, and corner 6 is exactly
that limit.

It does not claim to settle the category's open one-loop fork between $\operatorname{tr}(y\Xi_{0})^{4}$ and
$\operatorname{tr}(y\Xi)^{4}$. That is a choice about which operator the case computes, the corpus's to make; the
effective-theory article states both and leaves it.

It does not claim $-96y^{4}v^{3}$ from the naive reading is a discovery. The coefficient $-96$ is already the tree
tilt's, the coincidence is the same factor $4\times(-24)$, and it is exact and misleading.

It does not claim $\mu_{s}$ has a sign, or $\lambda_{1}$ or $y$ a value.

## Notation

A **case** assigns a value to a coefficient; here the value deletes a row. A **corner** is a limit in a ratio with
the density held. $y$ is the traceless Yukawa coupling and $y'$ the deleted trace one. $\Xi_{0}$ is the traceless
part of the Hermitian scalar, $t=\tfrac14\operatorname{tr}\Xi$ the trace coordinate, $\tau=t/v$ the dimensionless
one, $D=\operatorname{diag}(-3,1,1,1)$ a direction in field space and not a vacuum expectation value.
$\alpha_{4}=g_{4}^{2}/4\pi$, $b_{0}=34/3$, $N=4$. $\mu_{\Xi}$ and $\mu_{s}$ are the two scalar masses, fifteen and
one. "**Absent, not small**" is the corpus's phrase for a contribution that is zero rather than suppressed.

## Further reading

[The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The nine limits and their
budget one value over.

[The Approximations of the Primordial Force-Free Case](approximations-of-the-primordial-force-free-case.html). The
same nine for a case that edits a value instead of deleting a row.

[The Thermodynamics of the Traceless-Yukawa Case](../articles_physics/the-thermodynamics-of-the-traceless-yukawa-case.html).
The identity that keeps its structure, the pressure that loses a term, and the three regimes of the bath.

[The Effective Theory of the Traceless-Yukawa Case](../articles_physics/the-effective-theory-of-the-traceless-yukawa-case.html).
The $84$, the $81:3$ split, $\partial_{t}V_{1}^{\xi}=0$, and the fork left open.

[The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$](../articles_physics/the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html).
The tilt $-96(\lambda_{1}+\lambda_{5})v^{3}$.

[The Particular Cases of the Traceless-Yukawa Case](../articles_physics/the-particular-cases-of-the-traceless-yukawa-case.html).
The branch as a choice of leaf.
