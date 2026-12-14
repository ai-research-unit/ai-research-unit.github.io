# __The Ledger of Two Collapses: Which Two of the Four Terms Survive__

----> <a href="../articles_physics_simplified/the-ledger-of-two-collapses-which-two-of-the-four-terms-survive_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *Density and the Action from the Force* slot of the composite corner, and its question
is what is left of the interaction when the two limits are taken in order. Corner 3 is not a new coordinate: it is
the composition $\varepsilon_{\mathrm{cls}}\to0$ followed by $v\to0$. The article keeps the ledger of what the first collapse leaves,
what the second removes, and what remains when both have been paid.

**The claim.** The double limit keeps two of the four interaction terms: the instantaneous Coulomb term and the
$v^{2}$ current–current term. The charge–current term is odd in $v$ and vanishes; the longitudinal current–current
term is absorbed into the Coulomb term's $O(v^{2})$ correction. The two losses are of different kinds and at
different orders: the loop cut deletes the magnetic field's own dynamics exactly — with no loop there is no
correction to the $\frac12|\nabla\times\mathbf A|^{2}$ coefficient and none to the $\frac12(\nabla A_0)^{2}$ one, and the
deletion is exact — while the velocity cut deletes the transverse current–current term only to leading order, at
$O(v^{2})$, and its deletion is the one that carries the $(2\pi Z\alpha_u)^{2}$ price. The remainder is therefore one exact
number, the spin label $\frac12$, and one series, $(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$. No other corner can draw the
distinction, because elsewhere a deletion is either exact or approximate and never both.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{D}}=\sum_a\frac12m_av_a^{2}
+\frac{e^{2}}{8\pi}\frac{\mathbf v_1\cdot\mathbf v_2+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)}{r},
\qquad
\text{two terms survive, two do not}
\;}
$$

**What this article is not.** It is not the Darwin Lagrangian's derivation, which is the next article's; it is not
the non-relativistic corner's reduction, which removes the antiparticle in one step; and it is not a new corner of
the density. It is the composition of two corners already taken, and the ledger of the double deletion.

**Standing.** The charge is $e$, the masses $m_a$, and the two limits are $\varepsilon_{\mathrm{cls}}\to0$ and $v\to0$. The
$(2\pi Z\alpha_u)^{4}$ remainder is $2.8\times10^{-9}$ of $m_e$, and the spin label is exactly $\frac12$. The
interaction is expanded to order $v^{2}$; the terms beyond it are the next order's.

## The Density and the Action from the Force

The two collapses are operations on different objects, and the order matters.

**The first collapse.** $\varepsilon_{\mathrm{cls}}\to0$ removes the loop. The field becomes a classical Dirac field, the pair channel
closes, and the coefficients of the effective action lose their $2\pi\alpha_u$ series. The first collapse changes the
*content*: what diagrams exist.

**The second collapse.** $v\to0$ removes the small component. The Dirac field becomes a two-component Pauli field,
the antiparticle leaves the spectrum if it had not already, and the interaction's expansion begins. The second
collapse changes the *representation*: which components exist.

**Why the order is fixed.** The two collapses do not commute in their bookkeeping. If $v\to0$ is taken first, the
theory is still quantum and the reduction's coefficients carry the loop's $2\alpha_u$; if $\varepsilon_{\mathrm{cls}}\to0$ is taken
first, the coefficients are exactly one and the reduction is the classical Darwin one. The corpus takes the
classical limit first, and the ledger is written for that order. The composition's remainder is therefore the
classical one, $(2\pi Z\alpha_u)^{4}$, and not the quantum one, which would carry $2\alpha_u$.

**What the order buys.** A ledger with no loop in it. Every entry is a classical term of the interaction's $v$
expansion, and the entries can be counted exactly. That is the point of the composite corner: it is the one place
where the interaction's expansion is the whole story.

## The Ledger

The interaction is expanded in $v$, and at order $v^{2}$ there are four structures. The ledger's four entries are
these, and only two survive.

**The Coulomb term.** The instantaneous scalar interaction,
$-\frac{e^{2}}{r}$, is the $v^{0}$ term. It survives: the second collapse keeps it, and it is the largest
term of the interaction.

**The charge–current term.** The term $\mathbf j\cdot\mathbf A$ with the vector potential of a moving charge is odd in
$v$: it changes sign when the current is reversed. For a static pair it vanishes, and the second collapse removes
it. Its absence is the statement that a static charge does not couple to the other's vector potential at this order.

**The transverse current–current term.** The magnetic interaction between two current elements is even in $v$ and
of order $v^{2}$. It survives: it is the term that the Darwin Lagrangian carries, and it is the one that the next
article computes exactly at its order.

**The longitudinal current–current term.** The piece of the current–current interaction along the separation
combines with the $O(v^{2})$ correction to the Coulomb term. It does not disappear; it merges. The merged object is
the Darwin interaction,
$\frac{e^{2}}{8\pi r}[\mathbf v_1\cdot\mathbf v_2+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)]$,
and it is the second survivor.

**The ledger in one table.**

| term | order | under $v\to0$ | fate |
|---|---|---|---|
| Coulomb | $v^{0}$ | kept | survives |
| charge–current | $v^{1}$ | odd in $v$ | vanishes |
| transverse current–current | $v^{2}$ | even | survives |
| longitudinal current–current | $v^{2}$ | even | merges with Coulomb's $O(v^{2})$ |

**Why "two of four" is the right count.** Two structures survive as independent terms — the Coulomb and the Darwin
combination — one vanishes, and one is absorbed into a survivor. The count of independent survivors is two, and the
count of deleted structures is one with one merger. The article states both counts because the ledger is a
bookkeeping and the bookkeeping must be exact.

## The Field Equation

The double limit's field equations are the Coulomb and Ampère system, and the next article prices the missing
displacement current.

**The matter's equation.** The charges obey Newton's law with the Coulomb and Darwin forces:

$$
m_a\mathbf a_a=\sum_{b\neq a}\Bigl[-e^{2}\frac{\vec u_{r,ab}}{r_{ab}^{2}}
+\frac{e^{2}}{8\pi}\frac{\mathrm d}{\mathrm dt}\frac{\mathbf v_a+\mathbf v_b-(\mathbf v_a\cdot\vec u_r)\vec u_r}{r_{ab}}\Bigr]+\cdots .
$$

**The field's equation.** The scalar potential is the instantaneous Coulomb potential, and the vector potential is
the instantaneous Ampère potential of the currents. There is no displacement current, and the next article shows
what that costs.

**The equation's symmetry.** The system is Galilean, not Lorentz, invariant: the Darwin Lagrangian is the
Galilean-invariant $v^{2}$ approximation of the relativistic interaction, and its invariance group is the Galilean
group with $v$ as a parameter. The second collapse has changed the symmetry group, and the change is exact at the
order kept.

**The remainder.** The terms beyond $v^{2}$ are of order $v^{4}$, and their size in the bound state is
$(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$ relative to $m_e$. That is the ledger's second entry: the expansion's next
order, which the double collapse omits.

## The Solutions

The solutions are the two-body orbits with the Darwin interaction, and they are the classical limit of the
hydrogen-like bound states.

**The two-body problem.** The Darwin Lagrangian is a function of the two positions and velocities, and its
Hamiltonian gives the orbits. The $v^{2}$ terms produce the fine structure of the classical orbits: the
relativistic correction to the kinetic energy and the magnetic interaction between the currents.

**The bound state.** For two charges of opposite sign the Darwin interaction is attractive in the Coulomb part and
repulsive in the magnetic part, and the net $v^{2}$ correction is the classical fine structure. The
spin-independent part of the quantum fine structure is this correction; the spin-dependent part is not in the
Lagrangian, because the spin is put in by hand.

**The exact number.** The spin label $\frac12$ is exact at every stage: the two-component field is a spin-$\frac12$
field, the representation is unchanged by either collapse, and the label is not renormalised by anything the double
limit does. That is the ledger's first entry, and it is the only entry that is an exact number rather than a series.

**The series' entry.** The energy's error is $(2\pi Z\alpha_u)^{4}m_e=4.74\times10^{-32}$, and the relative error is
$(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$. The double collapse's accuracy is therefore the fine structure's order, which is
why the corner is the natural home of the classical fine structure and not of the Lamb shift.

## The Chain

**The chain's head.** The fixed density, with the loop present and the small component present. The double corner
starts from the density and takes two limits in a fixed order, and the order is the chain's first link.

**The first link.** $\varepsilon_{\mathrm{cls}}\to0$ deletes the loop and leaves the field a classical one, with the four-fermion
interaction and the vacuum polarisation gone. The Dirac field survives with four components, so the second link has
something to act on.

**The second link.** $v\to0$ eliminates the small component and expands the interaction in $v$. The expansion
keeps the instantaneous Coulomb term and the $v^{2}$ current–current term, and it discards the terms that need the
field's retardation.

**The chain's output.** The Darwin Lagrangian: a function of two positions and two velocities, with the Coulomb and
magnetic interactions and no field of its own. The chain's output is a Lagrangian, and the ledger is the statement of
which of the density's four interaction structures survived the two links.

**The chain's error.** The omitted terms are $v^{4}$ and $(2\pi Z\alpha_u)^{4}m_e=2.8\times10^{-9}$ in the spectrum.
The chain's error is therefore a series' next term and not a coefficient's mistake, and the whole of the corner's
accuracy is that one number.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to $v^{4}$.** Keeping the next term adds the retardation's first correction and the
$(v)^{4}$ kinetic terms, and it makes the Lagrangian a function of accelerations unless the field is kept. The
deformation is legitimate and it costs the closed two-body form, which is why the corner stops where it does.

**The deformation that keeps the loop.** Restoring the action constant, $1/(2\pi)$, restores the vacuum polarisation and the anomalous
moment, and the Coulomb potential becomes a running one at short distances. The deformation's first effect is a
$(2\pi Z\alpha_u)^{2}2\pi\alpha_u$ correction to the levels, smaller than the corner's truncation by one power of $2\pi\alpha_u$.

**The branch with the collapses reversed.** Taking $v\to0$ first gives the non-relativistic corner with the loop
present, and then $\varepsilon_{\mathrm{cls}}\to0$ gives the same Darwin Lagrangian with the loop's coefficients frozen at their
one-loop values. The two orders agree on the terms and differ on the coefficients, which is the commutativity
statement the ledger's introduction makes.

**The branch not taken.** One could keep the field's degrees of freedom and expand only the matter, which gives a
theory of charges and a retarded field rather than a Lagrangian of two positions. The branch is the classical
electrodynamics the corpus already holds, and the corner takes the other to obtain a closed two-body problem.

**The two survivors' orders.** The Coulomb term is order $1$ in the $v$ counting and the current–current term is
order $v^{2}$, so the ledger's two entries are not of the same order. The count "two of four" counts structures,
not powers, and the two structures differ by two powers of $v$.

**The two casualties' orders.** The transverse retardation and the longitudinal current–current pieces are both order
$v^{2}$ in their coefficients and both require the field's propagation, so the velocity collapse removes them by
kinematics and not by order. That is why the ledger is a statement about which structures survive rather than about
which powers are large.

## Checks

1. The two limits. $\varepsilon_{\mathrm{cls}}\to0$ then $v\to0$.
2. The order's effect. Classical coefficients first, then the reduction; the remainder is classical.
3. The Coulomb term. $-\frac{e^{2}}{r}$, $v^{0}$, survives.
4. The charge–current term. Odd in $v$, vanishes for a static pair.
5. The transverse current–current term. Even, $v^{2}$, survives.
6. The longitudinal current–current term. Merges with the Coulomb $O(v^{2})$ correction.
7. The Darwin interaction. $\frac{e^{2}}{8\pi r}[\mathbf v_1\cdot\mathbf v_2+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)]$.
8. The independent survivors. Two.
9. The deleted structures. One vanished, one merged.
10. The remainder. $(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$.
11. The remainder in energy. $(2\pi Z\alpha_u)^{4}m_e=4.74\times10^{-32}$.
12. The exact number. The spin label $\frac12$, unchanged by either limit.
13. The symmetry. Galilean at order $v^{2}$.
14. The next order. $v^{4}$, omitted.
15. The corner's use. The classical fine structure, not the Lamb shift.

## Summary

The composite corner takes two collapses in a fixed order and keeps two of the interaction's four structures. The
Coulomb term survives, the charge–current term vanishes, the transverse current–current term survives, and the
longitudinal one merges with the Coulomb correction. The remainder is the exact spin label $\frac12$ and the series
$(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$.

| ledger entry | value |
|---|---|
| survivors | Coulomb, Darwin combination |
| vanished | charge–current |
| merged | longitudinal current–current |
| exact remainder | spin $\frac12$ |
| series remainder | $(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$ |
| symmetry | Galilean |

The ledger's use is to fix what the corner can be asked: the classical fine structure of a two-body system, with the
spin as an exact label and the next relativistic order as its error.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\varepsilon_{\mathrm{cls}}\to0$ | the first collapse |
| $v\to0$ | the second collapse |
| $\mathbf r_{ab}$ | the separation of charges $a$ and $b$ |
| $\vec u_r$ | the unit separation |
| Darwin interaction | the $v^{2}$ survivor |
| $(2\pi Z\alpha_u)^{4}$ | $2.8\times10^{-9}$ |

## Further Reading

- [The Darwin Lagrangian](the-darwin-lagrangian-the-exact-v-squared-current-current-term-and-its-z-alpha-squared-error.html). The survivor computed exactly at its order.
- [Ampère Without Maxwell's Addition](ampere-without-maxwells-addition-infinite-signal-speed-and-the-equation-it-changes.html). The field equation the double limit leaves.
- [The Plasma Frequency](the-plasma-frequency-the-corners-one-collective-mode-and-the-radiation-it-cannot-have.html). The corner's collective mode.
- [Debye Screening](debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length.html). The corner's other length.
- [The Lagrangian and the Pauli Equation](the-lagrangian-and-the-pauli-equation.html). The reduction taken without the classical limit first.
- [The Direction the Remainder Grows](the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z.html). What the other ordering's loop would add.
