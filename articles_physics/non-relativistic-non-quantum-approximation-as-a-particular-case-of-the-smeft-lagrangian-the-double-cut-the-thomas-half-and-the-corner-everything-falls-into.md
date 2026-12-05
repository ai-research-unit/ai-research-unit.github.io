# __Non Relativistic Non Quantum Approximation as a Particular Case of the SMEFT Lagrangian: The Double Cut, the Thomas Half, and the Corner Everything Falls Into__

----> <a href="../articles_physics_simplified/non-relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-double-cut-the-thomas-half-and-the-corner-everything-falls-into_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** This band is the Standard Model's composite corner — the corner that cuts $\varepsilon_{\mathrm{cls}}\equiv\frac{h/(2\pi)}{S}\to0$ first and $v/c\to0$ second — and it is the only corner defined as an **ordered composition**: $\varepsilon_{\mathrm{cls}}\to0$ first, then $v/c\to0$. Move the two coordinates the other way round and the result is a different theory — Newtonian mechanics with a Galilean spin that does not precess — so the corner's content is not "both limits" but "both limits in this order". The result is the ground floor: $p^2/2m+V$ with a spin, and a spin–orbit coupling of one half the value a naive substitution gives.

**The answer.**

$$
\boxed{\;
\begin{aligned}
&\varepsilon_{\mathrm{cls}}\to0\ \text{then}\ v/c\to0 &&\text{the order is the case}\\
&H=\frac{p^{2}}{2m}+V(r)+\frac{1}{2m^{2}c^{2}}\frac1r\frac{dV}{dr}\,\mathbf L\cdot\mathbf S &&\text{the Thomas half}\\
&\text{three collapses: one spinor component, electrostatics, no loops} &&\text{the ledger}\\
&\text{every other category lands here in a limit} &&\text{the corner is the floor}
\end{aligned}
\;}
$$

The difficulty, and it is the same one the neighbouring quadrant has. The section writes the move as a limit on the constant; the corpus writes it as $\varepsilon_{\mathrm{cls}}\to0$, the action in units of the quantum, because a dimensionful constant has no small value of its own. The corpus's own article on the passage — [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html) — states why a limit on the constant alone is not the operation: at fixed mass it sends $\nu_m=mc/h\to\infty$ and *deepens* the mass term, and at fixed wavelength it collapses the shell onto $\beta\to0$, which is a member of the velocity family and not a second limit. The ratio repairs both readings: $\varepsilon_{\mathrm{cls}}=1/(2\pi\nu_\Phi L)$ is a cut on the amplitude's gradient, and the second move is the ratio $\beta=v/c$ that the corpus states as $\tilde V_\Phi=\gamma(ic\,e_t+\vec v)$ truncated by its own coefficients.

The reconciliation in one sentence. The category is Case $3$ in the section's coordinate language and a **two-parameter truncation** in the corpus's own: $\varepsilon_{\mathrm{cls}}$ for the amplitude and $\beta$ for the velocity, applied in that order, with the second unable to erase a term the first made visible.

**What the article does.** It fixes the quadrant and separates the corner from the category (§*The Corner and the Category*). It states why the order is the content, and gives both routes to the same theory (§*Two Moves, and Why the Order Is the Content*). It shows that this is the section's only **terminal** corner — the one the other seven land on (§*The Corner Everything Falls Into*). It gives the ledger as three collapses (§*The Three Collapses*). It states the structural oddity that the corner's characteristic term is **not a row of the census** (§*A Term the Display Does Not Have*). It separates what is derived from what is imported, including the one number usually thought to be quantum and is not (§*What Is Derived and What Is Imported*). It says what the category cannot do (§*What the Category Cannot Do*). It gives the three error bars and names the one that dominates (§*Three Error Bars and the One That Dominates*). And it places the corners that live *inside* this one (§*The Corners Inside It*).

## The Corner and the Category

The four quadrants of the $(\varepsilon_{\mathrm{cls}},\,v/c)$ plane, and this is the one with both coordinates cut.

| | $\varepsilon_{\mathrm{cls}}$ kept | $\varepsilon_{\mathrm{cls}}\to0$ |
|---|---|---|
| $v/c$ kept | *Relativistic Quantum Theory*, Case $1$ | *the classical limit*, Case $2$ |
| $v/c\to0$ | *the non-relativistic limit*, Case $4$ | this category, Case $3$ |

Two checks fix the row and the column, and the second is the one that matters.

*The column.* No article here carries an $\frac{h}{2\pi}$ anywhere except where a magnitude is imported from the quantum normalization. The anomalous moment is zero by construction, the loop is absent, and the fine structure is off by a relative $\alpha/2\pi$ for exactly that reason.

*The row.* No article here uses $\Box_\Phi$. The kinetic operator is $\mathbf p^2/2m$, the field equation for the gauge sector is $\tfrac12(\nabla A_0)^2$, and the position is a three-vector inside the material sector rather than a four-vector on the cone.

The corner and the category differ, as they do in every quadrant of this section, and the difference is easiest to see here. [Classical Non-Relativistic](../articles_internal/archives/Approximations/classical-non-relativistic-planck-first-then-velocity.html) states Case $3$ for the **fermion line of the display** and stops there: one row, expanded twice, giving the Hamiltonian above. This category takes the same corner into the rest of the physics — rigid bodies, central forces, the Kepler problem and its hidden $\mathrm{SO}(4)$, the Foucault pendulum, Larmor precession, the Einstein–de Haas and Barnett effects, the classical origin of $g=2$, the Euler and continuity equations with viscosity, the equation of state, and the reverse Madelung map. The corner article proves the order; this category is what the order is for.

## Two Moves, and Why the Order Is the Content

The two limits act on one row, and the second is the one that deletes rather than corrects.

$$
\bar{\tilde\Xi}\bigl(i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}D_{\mu}-m\bigr)\tilde\Xi
\;\xrightarrow{\ \varepsilon_{\mathrm{cls}}\to0\ }\;
\bar{\tilde\Xi}\bigl(i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}D_{\mu}-m\bigr)\tilde\Xi\Big|_{\text{tree}}
\;\xrightarrow{\ v/c\to0\ }\;
\tilde\Xi^\dagger\Bigl(\frac{\mathbf p^{2}}{2m}+V+\frac{1}{2m^{2}c^{2}}\frac1r\frac{dV}{dr}\,\mathbf L\cdot\mathbf S\Bigr)\tilde\Xi .
$$

The first arrow leaves a classical spinning particle: a worldline, a four-velocity, a spin four-vector with $s\cdot u=0$, and the BMT equation for its precession. The second expands the BMT equation and the spin into powers of $v/c$, and the precession splits into two pieces with different origins and opposite signs:

| Piece | Origin | Order |
|---|---|---|
| Larmor precession | the magnetic field in the particle's rest frame | $\mathcal O(v/c)$ |
| Thomas precession | the rotation of the comoving frame, i.e. the Wigner rotation | $\mathcal O(v^{2}/c^{2})$, opposite sign |

Their sum is one half the Larmor value, and that half is the whole reason the corner exists as a separate case.

The reversed order gives a different Hamiltonian, and the section's own table says so by writing "then". Read $\varepsilon_{\mathrm{cls}}\to0$ after $v/c\to0$ and the spin has become Galilean before the frame became non-relativistic: there is no comoving frame left to rotate, so there is no Thomas term, and the spin–orbit coefficient comes out twice too large.

Both routes are legitimate limits of the same Lagrangian and they do not reach the same number. That is not a remainder and not an error: it is the section's **exact demonstration** that two coordinates can fail to commute, and the difference is a physical term of the same order as the effect being computed. **The corpus's rule follows from it**: an article in this category must state which order produced its result, and this one is the order in which the spin is relativistic before the frame is.

Why the half is kinematic, and why that matters for the ledger. It comes from the Lorentz group and not from the quantisation, so it is the same number whether the spin is a classical vector or a Pauli matrix. That is what makes the corner a corner of the display and not of the quantum theory: the coefficient survives the $\frac{h}{2\pi}$ cut, so a reader who re-quantises the same expanded Hamiltonian recovers the Pauli equation's spin–orbit term with the same factor.

## The Corner Everything Falls Into

This is the section's only terminal corner, and the property is worth stating as the corner's definition.

| Case | Its position in the section's arrows |
|---|---|
| $2$ | reached from $1$; feeds $3$ |
| $4$ | reached from $1$; feeds $3$ |
| $3$ | reached from $2$ and from $4$; feeds nothing |
| $5$, $6$, $7$, $8$ | reached from $1$ by coordinates of their own |

Cases $2$ and $4$ both flow into Case $3$, and Case $3$ flows nowhere. The category's internal summary states the consequence in its own words: this is the ground floor of the corpus, and every later category returns to it in a limit. So the category has a property no other has: its articles are not limits of anything. They are the destination.

That changes what a reader should expect from them. In Case $2$ the articles are each an arrow with a named truncation. Here many articles are the *end* of such arrows — the Kepler problem, the harmonic oscillator, the free particle, the Foucault pendulum — and their role is to be the thing the relativistic and quantum categories reduce to. An article titled *The Classical Coulomb Problem and Its Hidden $\mathrm{SO}(4)$ Symmetry* is not an approximation of anything: it is the exact statement of a degeneracy that the relativistic theory only breaks.

The floor is not a place where physics stops, and the $\mathrm{SO}(4)$ case is the cleanest proof. The Coulomb problem's hidden symmetry is a property of $1/r$ and holds exactly at this corner; the relativistic correction is what destroys it. So the ground floor can hold structure that the categories above it can only approximately reproduce, and a reader who treats the bottom corner as the least interesting has the ordering backwards.

## The Three Collapses

The ledger here is not a count, because the corner rewrites the display rather than deleting from it. Three structures collapse, and each collapse is a named loss.

| The display | At this corner | What the collapse costs |
|---|---|---|
| a four-component spinor, rows $13$–$24$ and $30$–$38$ | one component, the large one | the small component, hence the antiparticle |
| four curvatures, rows $1$–$4$ | one electrostatic term, $\tfrac12(\nabla A_0)^{2}$ | $\mathbf A$, hence the magnetic field as a dynamical object and all radiation |
| the loop sum, $\sum_{n}\varepsilon_{n} \frac{h_{n}}{2\pi}\mathcal L_n$ | struck | $a_e$, the running, the Lamb shift, $h\to\gamma\gamma$ |

The second collapse needs a qualification, and the qualification is the difference between two uses of a magnetic field. The corner has **no dynamical magnetic field**: there is no $\mathbf A$ to vary, no $\nabla\times\mathbf A$ to propagate, and no radiation. The corner does have a prescribed one — $\vec B$ is an induction the spin couples to through $-\vec\mu\cdot\vec B$ — and that is what Larmor precession, the Einstein–de Haas effect and the gyromagnetic factor are computed against. A field that is prescribed is not a field that propagates, and the corpus is entitled to both sentences.

The first collapse carries the corner's most-quoted refusal. With the small component gone, there is no pair to create and no antiparticle to find, and this is what the section's table means when it says Case $4$ cannot reproduce pairs. Case $3$ has the same refusal for the same reason and adds the loop's, having cut both coordinates.

One quantity survives the second collapse unchanged and it is worth naming, because it looks like an oversight. The speed $c$ does not vanish from the corner's equations: it appears in the coefficient $\frac{1}{2m^{2}c^{2}}$. The non-relativistic corner therefore carries $c$ in exactly the one place where the theory remembers having been relativistic, and the formula's structure is the mnemonic — the smaller the term, the larger the $c$ that suppresses it.

## A Term the Display Does Not Have

The corner's characteristic piece is not a row of the census, and this is the sharpest structural difference between this case and its neighbour.

Rows $1$–$49$ contain no spin–orbit term. The display is written at dimension four, and a spin–orbit coupling is what appears when the fermion row is expanded to order $v^{2}/c^{2}$: it is a derived correction inside a row and not a piece added to the list. So Case $3$ produces a term the display does not carry as a row, while Case $2$ produced none at all.

Compare the two ledgers, which is the section's own way of telling the moves apart.

| Case | Kind of move | Its ledger |
|---|---|---|
| $2$ | expansion, one coordinate | rows $49\to49$; nothing added, nothing removed |
| $3$ | expansion, two coordinates in order | one row expanded, and one derived term becomes the corner's content |
| the projection | specialisation | rows $49\to20$ |
| the restriction | restriction | rows $49\to5$ |

The second row is the interesting one, and its lesson is that an expansion can be *generative*. Cutting a coefficient cannot create a term; cutting a coordinate can, because the expansion of one row generates terms the row did not display. The Thomas half is the corpus's clearest example, and it is why the corner is not simply a subset of the display.

There is a rule this does not violate, and the corpus states it separately. [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html) gives the selection rule for the quantum cut: *a limit cannot admit a potential that the full action did not have, and the full action's potential is the mass term alone.* The Thomas term is not a potential and not an addition — it is a piece of a row that the row itself supplies once expanded, which is why the rule and the generation are consistent.

One consequence for a reader auditing the category. A term in an article here is not necessarily a term in the census, and the two absences are different: an absent row is a piece of physics the category does not have, while an absent census entry may be a piece the category derived. The first is a refusal and the second is a generation, and the corpus's articles assume the reader can tell them apart.

## What Is Derived and What Is Imported

The corner derives one number that is widely believed to require quantisation, and imports the one that actually does.

$g=2$ is derived, as a ratio, and the derivation is algebraic. [The Classical Origin of $g=2$](larmor-precession-and-the-classical-magnetic-moment-in-biquaternionic-form.html) fixes the factor two as the double-cover factor of the biquaternion rotation rotor: the electromagnetic coupling is the phase of the central $\mathrm U(1)$ and acts with weight one, while the angular momentum couples to the rotation and acts with weight one half on an intrinsic spin and weight one on an orbital vector. The gyromagnetic ratio is the ratio of the two weights, and the ratio is two. Nothing in the argument uses $\frac{h}{2\pi}$, and the argument is present in the algebra before any quantisation.

The magnitude is imported, and the import is $\frac{h}{2\pi}$. The moment's *size* — one Bohr magneton, $\mu_B=ec/(4\pi\nu_{m_e})$ — is not fixed by the classical algebra, which **has no $\frac{h}{2\pi}$**; it is taken from the quantum normalization. So the corner has the shape of the moment and not its scale, and the two claims are separate in the corpus's own accounting rather than collapsed into one.

| Quantity | At this corner |
|---|---|
| the ratio $g$ | derived: the double-cover factor, $2$ |
| the magnitude $\mu_B$ | imported: needs $\frac{h}{2\pi}$, absent here |
| the mass $m$ | a parameter, as everywhere |
| the charge $q$ | a parameter, inherited from the projection |
| $c$ | a conversion, surviving only inside $\frac{1}{2m^{2}c^{2}}$ |

A reader should take the first row as the category's headline claim and the second as its honesty. The claim is that a number usually tabulated as a triumph of quantum field theory — $g\approx2$ — is a property of the rotation group, and the corpus's independent relativistic route agrees with it because both routes compute the same double-cover factor: the Dirac route dynamically, this one algebraically. The honesty is that the number's value is not the number's size, and only the second needs the quantum theory.

And a third constant is not a parameter at all here. The kinetic term's mass and the potential's constants are parameters; $c$ is a conversion; $\frac{h}{2\pi}$ is absent. A count of the category's parameters is therefore $m$, $q$ and the potential's coefficients, and the striking entry is that $g$ is not among them — a corner that is asked to explain the magnetic moment has the ratio for free.

## What the Category Cannot Do

Four refusals, and the first two are the same refusals the corner article states.

| Cannot produce | Why |
|---|---|
| the Lamb shift | a loop; absent at every order, because the degeneracy it breaks is a property of the exact relativistic spectrum |
| $a_e$ | a loop; $g=2$ exactly, so the fine structure is off by a relative $\alpha/2\pi$ |
| the antiparticle, and pair creation | the small component is gone |
| radiation, and a propagating magnetic field | the gauge sector is electrostatic |

Two further refusals belong to the algebra and not to the coordinates.

No interference and no phase information of the quantum kind. With $\frac{h}{2\pi}$ cut, the state is a ray and the classical class applies: a single ray is one partition carrying the excitation with no second to sort, which is the corpus's classical class. A superposition of two rays is two partitions, and two partitions are what the limit removed.

No scale for anything quantised. The corner cannot produce a moment's magnitude, a level spacing's absolute size, or a cross-section's absolute value; every such number arrives from a category above through an import, and the imports are named rather than hidden.

The list has a shape worth noticing: this is the smallest refusal list in the section. Case $2$ refuses five things and Case $1$ refuses none because it is the display. Case $3$ refuses four, and all four are consequences of two cuts — so the corner is the section's cleanest case of a refusal that is *counted* rather than *measured*.

## Three Error Bars and the One That Dominates

Three coordinates contribute to any number computed here, and the largest is not the one being discussed.

| Source | Size in hydrogen |
|---|---|
| the velocity expansion at $\mathcal O(v^{2}/c^{2})$ | $5.3\times10^{-5}$ |
| the next order, $\mathcal O(v^{4}/c^{4})$ | $2.8\times10^{-9}$ |
| the loop, absent by construction | $1.2\times10^{-3}$ |

The table is the category's most useful single statement, and it inverts the natural reading. A reader who takes this corner's fine structure as "hydrogen to $10^{-5}$" has quoted **the smallest of the three numbers**. The corner is a fine-structure calculation at $10^{-5}$ *of the fine structure*, and the loop correction it omits is a hundred times larger than the term it keeps beyond leading order.

The consequence for the lattice is the reason Case $4$ exists. An error budget whose dominant term is a coordinate the corner has just set to zero is a budget that says: keep the loop and drop the antiparticle instead. That is precisely [Quantum Non-Relativistic](../articles_internal/archives/Approximations/quantum-non-relativistic-velocity-alone-and-the-terms-that-survive.html), and the two corners are the section's clearest case of a choice made by arithmetic rather than by taste.

And the two coordinates are not independent in their errors. $\varepsilon_{\mathrm{cls}}$ and $\beta$ belong to one series — the velocity expansion — so their remainders do not add in quadrature; the lattice's rule is that errors from one coordinate do not, and the second row of the table is the continuation of the first rather than a separate budget line. **Only the loop is independent**, and it is the one that is absent.

## The Corners Inside It

The section's other cases appear inside this category, and the population is the richest of any quadrant — which follows from the corner being terminal.

| Inside this category | Its case | Where it sits |
|---|---|---|
| Hannay's angles, Pancharatnam's phase, Jones matrices | $5$: the adiabatic corner's classical face | *Generalities* |
| the Euler and continuity equations, vorticity, viscosity, the equation of state | $7$: large $N$ | the fluid subsections |
| the reverse Madelung map and the fluid–wave correspondence | $7$ into $1$: the map's two ends | the fluid subsections |
| the Gross–Pitaevskii equation, superfluids and BECs | the nonlinear reverse map | the fluid subsections |
| Larmor precession and $g=2$ | $2$ and $4$: the spin without radiation | *Effects with intrinsic magnetism* |

The fluid block is the section's most substantial example of one case living inside another. Nine articles on Euler, vorticity, viscosity, the barotropic condition, Clebsch potentials, the reverse Madelung map and its one-dimensional characteristics, and the Gross–Pitaevskii equation sit in a classical non-relativistic category. **Each is a Case-$7$ object** — a large-$N$, slowly-varying corner — **computed inside a Case-$3$ one**, and the corpus's placement of them here rather than in a category of their own is the statement that the fluid is the classical corner's own large-$N$ face.

The geometric-phase block is the opposite case and worth contrasting. Hannay's angles are the classical adiabatic phase, and their quantum counterpart is Berry's; placing them here makes the adiabatic corner's classical face available without a separate category, and the Jones-matrix articles carry the same structure in polarisation optics.

A reader should read these blocks as the answer to a question the lattice raises and does not settle. The lattice asks which corner a result belongs to; this category answers that a corner can be computed inside a category other than its own, provided the article says which corner it is — and the corpus's habit of grouping such articles under a heading that names the object rather than the case is that statement.

## Checks

1. The quadrant. Both coordinates cut, in the order $\frac{h}{2\pi}$ then $v/c$; the section's table writes "then", and this article is that order.
2. The corner. $H=p^{2}/2m+V+\frac{1}{2m^{2}c^{2}}\frac1r\frac{dV}{dr}\mathbf L\cdot\mathbf S$.
3. The two precessions. Larmor at $\mathcal O(v/c)$ and Thomas at $\mathcal O(v^{2}/c^{2})$, opposite in sign, summing to one half.
4. The order. Reversed, the spin is Galilean, there is no comoving frame, and the coefficient is twice too large.
5. The half is kinematic. It comes from the Lorentz group, so it is the same for a classical vector and a Pauli matrix.
6. The terminality. Cases $2$ and $4$ both flow in; Case $3$ flows nowhere.
7. The collapses. Spinor to one component; four curvatures to $\tfrac12(\nabla A_0)^{2}$; the loop sum struck.
8. The magnetic field. Prescribed and not dynamical: $\vec B$ enters $-\vec\mu\cdot\vec B$, and no $\mathbf A$ propagates.
9. The surviving $c$. It appears only in $\frac{1}{2m^{2}c^{2}}$, the term that records the removed relativity.
10. The generation. The spin–orbit term is not a row of the census; the expansion of one row produces it.
11. The rule. It is not a potential, so the selection rule against added potentials is not violated.
12. $g=2$. Derived as the double-cover ratio; $\mu_B$ imported, because it needs $\frac{h}{2\pi}$.
13. The refusals. The Lamb shift, $a_e$, the antiparticle, radiation — four, each counted from two cuts.
14. The budget. $5.3\times10^{-5}$ from $v^{2}/c^{2}$, $2.8\times10^{-9}$ from $v^{4}/c^{4}$, $1.2\times10^{-3}$ from the absent loop.
15. The quadrature. $\varepsilon_{\mathrm{cls}}$ and $\beta$ are one series and do not add in quadrature; the loop is independent and is absent.
16. The neighbouring objects. The fluid block at Case $7$, the geometric-phase block at Case $5$, Larmor and $g=2$ at Cases $2$ and $4$.

## Summary

This category is Case $3$: both coordinates cut, and cut in an order that is part of the case. $\varepsilon_{\mathrm{cls}}\to0$ first leaves a classical spinning particle; $v/c\to0$ second expands it into Newtonian mechanics with a spin, and the precession splits into Larmor and Thomas, which sum to one half the Larmor rate. Reversed, the spin is Galilean before the frame is non-relativistic, there is no comoving frame to rotate, and the coefficient is twice too large. Both orders are limits of the same Lagrangian and they do not reach the same Hamiltonian — the section's exact demonstration that the coordinates do not commute.

The corner is the section's **only terminal one**: Cases $2$ and $4$ both flow into it and it flows nowhere, and the corpus's summary calls it the ground floor to which every later category returns. So its articles are not limits of anything; they are the destination, and the Coulomb problem's exact $\mathrm{SO}(4)$ symmetry is the proof that the floor can hold structure the categories above it only approximate.

The ledger is three collapses rather than a count: one spinor component, electrostatics, and no loops — costing the antiparticle, the dynamical magnetic field and radiation, and every loop effect. And the corner's characteristic term, the Thomas half, is not a row of the census at all: it is generated by expanding one row, which is why an expansion can be generative where a specialisation can only delete.

Of the constants, $g=2$ is derived as the double-cover ratio of the rotor and the moment's magnitude is imported because it needs the $\frac{h}{2\pi}$ the corner does not have. The refusals are four and all are consequences of the two cuts. The error budget has three lines and the largest is the loop the corner set to zero — $10^{-3}$ against $10^{-5}$ against $10^{-9}$ — and that is arithmetic's own argument for the neighbouring corner, which keeps the loop and drops the antiparticle instead.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| Case $3$ | both coordinates cut, $\frac{h}{2\pi}$ then $v/c$; this category |
| $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$ | the quantum cut's realization, on the amplitude's gradient; equal to $\varepsilon_{\mathrm{cls}}$ on a free solution |
| $\beta=v/c$ | the velocity cut's ratio |
| Thomas precession | the Wigner rotation of the comoving frame, $-\tfrac12$ of Larmor |
| $g=2$ | the double-cover factor of the rotor; derived, not a parameter |
| $\mu_B=ec/(4\pi\nu_{m_e})$ | the moment's magnitude; imported, since it needs $\frac{h}{2\pi}$ |
| $\frac{1}{2m^{2}c^{2}}$ | the coefficient in which the corner's only $c$ survives |

## Further Reading

- [Classical Non-Relativistic: $\varepsilon_{\mathrm{cls}}\to0$ First, Then $v/c\to0$](../articles_internal/archives/Approximations/classical-non-relativistic-planck-first-then-velocity.html). The same corner for the display's fermion line: the two arrows, the Thomas half, and the three error bars.
- [Classical Relativity: The Corner with No Quanta](../articles_internal/archives/Approximations/classical-relativity-the-corner-with-no-quanta.html). Step one of this arrow, for the whole display.
- [Quantum Non-Relativistic: $v/c\to0$ Alone](../articles_internal/archives/Approximations/quantum-non-relativistic-velocity-alone-and-the-terms-that-survive.html). The other order, and the corner the error budget selects.
- [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html). Case $3$ among the eight, and the non-commutation this corner demonstrates.
- [Relativistic Non Quantum Approximation as a Particular Case of the SMEFT Lagrangian](relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-loop-cut-alone-the-amplitude-that-varies-slowly-and-the-ledger-that-does-not-move.html). The neighbouring quadrant, where the ledger does not move at all.
- [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html). Why the first cut is on a gradient and not on $\frac{h}{2\pi}$, and the selection rule that forbids added potentials.
- [The Classical Origin of $g=2$](larmor-precession-and-the-classical-magnetic-moment-in-biquaternionic-form.html). The ratio derived, the magnitude imported.
- [The Symplectic Form and the Biquaternion Norm Cone](the-symplectic-form-and-the-biquaternion-norm-cone.html). The metric and the symplectic form as the real and imaginary parts of one product.
- [Rigid-Body Dynamics and the Biquaternion Rotor](../articles_internal/archives/Standard Model Approximations/rigid-body-dynamics-and-the-biquaternion-rotor.html). Rotation as one rotor, with no Euler angles.
- [Hannay's Angles and the Classical Geometric Phase](hannays-angles-and-the-classical-geometric-phase-in-biquaternionic-form.html). The adiabatic corner's classical face, inside this category.
- [The Euler and Continuity Equations](the-euler-and-continuity-equations-in-biquaternionic-form.html). The large-$N$ corner's face, inside this category.
