# __Three Orders of One Expansion: Darwin, Spin–Orbit and the Magnetic Moment__

----> <a href="../articles_physics_simplified/three-orders-of-one-expansion-darwin-spin-orbit-and-the-magnetic-moment_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Field Equation* slot of the non-relativistic corner, and its question is what order
means in a non-relativistic expansion. The corner's operators are not all of one order: the magnetic term is
$1/m$, the Darwin and spin–orbit terms are $1/m^{2}$, and the relativistic kinetic correction is $1/m^{3}$. The
article reads the same series at three consecutive orders and asks which measurement tests each.

**The claim.** $p^{4}/8m^{3}$ sits at $1/m^{3}$, $\nabla\!\cdot\!\mathbf E$ and $\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$
sit at $1/m^{2}$, and $\boldsymbol\sigma\cdot\mathbf B$ sits at $1/m$. They are one expansion in three orders, and
they are measured by three different quantities: the fine structure, the Lamb shift and the anomalous moment. One
series, three orders, three experiments.

**The answer.**

$$
\boxed{\;
H=\frac{p^{2}}{2m}-\frac{p^{4}}{8m^{3}}
+\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B
+\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E
+\frac{e}{4m^{2}}\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)
+\cdots,
\qquad
\frac{\text{order }1/m^{2}}{\text{order }1/m}\sim(2\pi Z\alpha_u)^{2}
\;}
$$

**What this article is not.** It is not the derivation of the three operators, which the four-coefficient article
tabulates; it is not the calculation of the fine structure, which belongs to the bound-state article; and it is not
the Lamb shift's three terms, which are the next article's. It is the ordering itself, and the statement of which
measurement sits at which order.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Standing.** The charge is $e$, the mass $m_e=1.6698\times10^{-23}$, and the expansion parameter is $v\sim 2\pi Z\alpha_u$. The
orders differ by one factor of $(v)^{2}=(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$ each, because the expansion is in powers of
$p/m$ and the momenta are atomic. The fine-structure scale is $(2\pi Z\alpha_u)^{4}m_e=4.7381\times10^{-32}$, the
$2P$ splitting is one thirty-second of it, $1.4704\times10^{-33}$, and the Lamb splitting is
$1.4280\times10^{-34}$.

## Fields, Representations and Admissible Terms

The field is the two-component Pauli spinor, and the three operators are its three independent spin-dependent
structures at the orders listed.

**The $1/m$ term.** The magnetic term $\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B$ is the lowest-order spin
interaction. It is the term that survives the non-relativistic limit at leading order, and its coefficient is
$c_F=1+2\alpha_u$ at one loop. In the expansion of the energy in powers of $1/m$, it is the leading spin term.

**The $1/m^{2}$ terms.** There are two: the Darwin term $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$, which is a
contact interaction at the origin, and the spin–orbit term
$\frac{e}{4m^{2}}\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$, which couples the spin to the orbital motion. Both
are suppressed by one factor of $(v)^{2}$ relative to the magnetic term. The spin–orbit term's coefficient is
$c_S$; the Darwin's is $c_D$; both equal one at tree level and receive $2\alpha_u$ corrections at one loop.

**The $1/m^{3}$ term.** The relativistic kinetic correction $-\frac{p^{4}}{8m^{3}}$ is the first correction to the
kinetic energy. It carries no spin and no field, and it is suppressed by two factors of $(v)^{2}$ relative to the
leading kinetic term.

**Why the three are one series.** Each is the next term in the expansion of $\sqrt{p^{2}+m^{2}}$ and of the
Foldy–Wouthuysen transformation in powers of $p/m$. The expansion is not three expansions; it is one, read at three
consecutive orders.

## The Density and the Action from the Force

The action's non-relativistic form collects the three orders, and the coefficients are the table's.

**The counting.** A term with $2n$ fermion fields and $k$ derivatives has dimension $4-k$ in the non-relativistic
power counting, and its coefficient has dimension $k$; the factor of $1/m^{k}$ is the suppression. The magnetic term
has one derivative on the spin and one on the field, the Darwin term has one divergence, the spin–orbit has two
derivatives, and the relativistic kinetic has four.

**The orders' ratios.** The ratio of a $1/m^{2}$ term to a $1/m$ term is of order $p/m\sim 2\pi Z\alpha_u$ per derivative,
so the ratio of the coefficients' contributions is $(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$; the ratio of the $1/m^{3}$ term
to the $1/m$ term is $(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$. The three orders are therefore separated by two factors of
$(2\pi Z\alpha_u)^{2}$, which is what makes them separately measurable in a sufficiently precise experiment.

**The loop's place.** The loop corrections sit inside the coefficients, not in new operators: $c_F-1=2\alpha_u$,
$c_D-1$ and $c_S-1$ contain $2\alpha_u\ln(m_e/\mu)$. The loop is therefore not a fourth order; it is a
modification of the three orders' coefficients, and its size $2\alpha_u=2.32\times10^{-3}$ is larger than
$(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$, which is why the one-loop terms must be kept even at the non-relativistic corner's
accuracy.

**The remainder.** The corner's systematic error is $(2\pi Z\alpha_u)^{2}$ relative to the leading term for a general
observable, because the reduction truncates at $(v)^{2}$; for the energy, the three orders listed reach
$(v)^{4}$, and the next term is $(v)^{6}=(2\pi Z\alpha_u)^{6}=1.5\times10^{-13}$. The article states both numbers and
says which one is the corner's bar.

## The Field Equation

The field equation is the Schrödinger–Pauli equation with the three orders:

$$
i\partial_0\tilde{Ξ}_{\mathrm{sp}}=\Bigl[-\frac{\mathbf D^{2}}{2m}-\frac{\mathbf D^{4}}{8m^{3}}
-c_F\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B
-c_D\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E
-c_S\frac{e}{4m^{2}}\boldsymbol\sigma\cdot(\mathbf E\times\mathbf D)\Bigr]\tilde{Ξ}_{\mathrm{sp}} .
$$

**What each order does to a level.** The $p^{4}$ term shifts every level by an amount of order $(2\pi Z\alpha_u)^{4}m_e$
with an $n$- and $l$-dependent coefficient; the Darwin term shifts only the $s$-levels, because $\nabla\!\cdot\!\mathbf E$
is a delta function at the origin for a point Coulomb source; the spin–orbit term splits each $l\neq0$ level into
$j=l\pm\frac12$; the magnetic term splits the levels in an external field.

**The pattern.** Four operators, four distinct patterns of levels, and the patterns are what allow the three orders
to be separated: the $p^{4}$ and Darwin terms both shift the $s$-levels, so they are not separated by the $s$-level
shift alone; the spin–orbit splits the $p$-levels, so it is separated by the fine structure; the magnetic term is
separated by the field dependence. The article's table is the pattern.

## The Solutions

The solutions are the hydrogen levels at order $(2\pi Z\alpha_u)^{4}$, and the three orders contribute in a fixed
combination.

**The Dirac expansion.** The exact Dirac Coulomb energy, expanded in $(2\pi Z\alpha_u)^{2}$, gives

$$
E_{nj}=m_e-\frac{(2\pi Z\alpha_u)^{2}m_e}{2n^{2}}
-\frac{(2\pi Z\alpha_u)^{4}m_e}{2n^{3}}\Bigl(\frac{1}{j+\frac12}-\frac{3}{4n}\Bigr)+\cdots,
$$

and the second correction is the sum of the three orders' contributions: the $p^{4}$ term, the Darwin term and the
spin–orbit term. Their sum is what the Dirac equation gives, and the decomposition is the non-relativistic reading of
it.

**The $s$-level.** For $l=0$ the spin–orbit term vanishes and the Darwin term is non-zero; the $p^{4}$ term is
non-zero. The $s$-level's $(2\pi Z\alpha_u)^{4}$ shift is the sum of two of the three orders.

**The $p$-level.** For $l\neq0$ the Darwin term vanishes and the spin–orbit term is non-zero. The $p$-level's shift
is the sum of the other two.

**The fine structure.** The difference between the $p$-levels' two $j$ values is pure spin–orbit (the $p^{4}$ and
Darwin terms are $j$-independent for fixed $l$). That is why the fine-structure splitting isolates $c_S$ better than
any other measurement: the other two orders cancel in the difference. The $2P$ splitting is
$\frac{1}{32}(2\pi Z\alpha_u)^{4}m_e=1.4704\times10^{-33}$.

**The Lamb shift.** The $2S_{1/2}$–$2P_{1/2}$ difference is not pure spin–orbit, because the Dirac equation makes
the two levels degenerate. The difference is the Lamb shift, and its leading term is the loop's
$(2\pi Z\alpha_u)^{5}\ln$ term, with the Darwin coefficient's deviation from one as one of its parts.

## The Applications

The three orders are applied three ways, and each application is a measurement of one order.

**The anomalous moment.** A single electron in a Penning trap measures the $1/m$ coefficient to twelve digits:
$a_e=\alpha_u=1.1614\times10^{-3}$. No other order contributes to the spin frequency at that precision.

**The fine structure.** The $2P_{3/2}$–$2P_{1/2}$ splitting measures the $1/m^{2}$ spin–orbit coefficient, and the
$1S$–$2S$ difference measures the combination of $p^{4}$ and Darwin. The two together separate the $1/m^{2}$ and
$1/m^{3}$ orders in hydrogen.

**The Lamb shift.** The $2S_{1/2}$–$2P_{1/2}$ splitting measures the $1/m^{2}$ Darwin coefficient's deviation and
the loop's atomic effect, and the two are of the same order.

**The pattern of precision.** The three measurements sit at three levels: $10^{-3}$ for $a_e$'s own scale, $10^{-5}$
for the fine structure relative to the binding, and $10^{-6}$ for the Lamb shift relative to the binding. The orders'
sizes and the measurements' precisions are matched, which is why the corner is testable at all.

## The Chain

**One expansion, three orders.** The three operators are the $1/m$, $1/m^{2}$ and $1/m^{3}$ terms of a single
expansion of the Dirac Hamiltonian in $p/m$, and the expansion's parameter is the same for all three. Their orders
differ only because their operator structures differ, not because they come from different physics.

**The chain's link count.** Density, expansion, operator list, matrix element, level shift. The expansion truncates
and every later link inherits the truncation, so the corner's error is the next omitted order and nothing else.

**Where the loop sits.** The loop sits inside the coefficients and not in the operator list, so the chain's structure
is the same whether the coefficients are tree or one-loop. That is the economy of the two-component description and
the reason the article can treat the three orders together.

**The chain's test.** The chain's prediction is a set of level shifts with coefficients $1$, $1/8$ and $-1/8$, and the
test is that the measured splittings reproduce the ratios. The ratios are the corner's content; the overall scale is
$(2\pi Z\alpha_u)^{2}$ and is not.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to four components.** Keeping the small component restores the exact Dirac spectrum and with it the
negative-energy solutions. The deformation changes the spectrum's short-distance end and leaves the three operators
as the expansion's first terms, which is why the corner's fine structure is a limit of the exact result and not a
separate model.

**The deformation to a scalar coupling.** Replacing the magnetic term by a scalar potential's gradient removes the
spin–orbit coupling and the Darwin term together, and the $p^{4}$ term survives. The three operators are therefore
not independent: two of them are the spin's, one is the kinetic energy's, and a theory that changes the spin's
coupling changes two of the three.

**The branch not taken.** One could keep the exact Dirac spectrum and expand only the observables. That branch gives
the same numbers and loses the operator language, and it is the branch the corpus's exact-solution articles take.
The corner takes the other, and the price is the truncation the article has priced.

**The contrast with the Lamb shift.** The three operators shift levels by amounts fixed by the Coulomb
wavefunction's expectation values, and the shifts are $(2\pi Z\alpha_u)^{4}m_e$ in size. The Lamb shift is
$(2\pi Z\alpha_u)^{5}m_e\ln(1/(2\pi\alpha_u))$ and is not among them: it is the loop's, and the article that prices it is the
neighbour. The three orders and the logarithm are therefore two different bookkeepings, and the corner holds both
without confusing them.

**The contrast with the hyperfine structure.** The spin–spin interaction's coefficient is a further operator at
order $1/m^{4}$ in the two-component counting, and it is not one of the three because the proton's spin is an
external input. The corner's list closes only when the proton is treated as a point source with a fixed moment, and
the proton-radius article prices the closure's failure.

## Checks

1. The orders. $1/m$ magnetic, $1/m^{2}$ Darwin and spin–orbit, $1/m^{3}$ relativistic kinetic.
2. The successive ratio. One factor of $(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$ per order.
3. The $1/m^{3}$-to-$1/m$ ratio. $(2\pi Z\alpha_u)^{4}=2.8\times10^{-9}$.
4. The fine-structure scale. $(2\pi Z\alpha_u)^{4}m_e=4.7381\times10^{-32}$.
5. The $2P$ splitting. $\frac{1}{32}(2\pi Z\alpha_u)^{4}m_e=1.4704\times10^{-33}$.
6. The Lamb splitting. $1.4280\times10^{-34}$.
7. The tree coefficients. $c_F=c_D=c_S=1$.
8. The one-loop magnetic. $c_F-1=2\alpha_u=2.32\times10^{-3}$.
9. The loop's size against the order spacing. $2\alpha_u>(2\pi Z\alpha_u)^{2}$.
10. The Darwin term's support. A delta function at the origin; $s$-levels only.
11. The spin–orbit's effect. Splits $l\neq0$ levels into $j=l\pm\frac12$.
12. The $p^{4}$ term's effect. $n$- and $l$-dependent, spin-independent.
13. The two terms that mix in the $s$-level. $p^{4}$ and Darwin.
14. The two that mix in the $p$-level. $p^{4}$ and spin–orbit.
15. The remainder's two readings. $(2\pi Z\alpha_u)^{2}$ for a general observable; $(2\pi Z\alpha_u)^{6}=1.5\times10^{-13}$ for the energy after three orders.

## Summary

The corner's operators are three consecutive orders of one expansion in $p/m$. The magnetic term is $1/m$, the
Darwin and spin–orbit terms are $1/m^{2}$, and the relativistic kinetic term is $1/m^{3}$; each successive order is
smaller by $(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$. Three measurements isolate them: $a_e$ the first, the fine structure
the second and third, the Lamb shift the second.

| order | operator | size relative to $1/m$ | isolated by |
|---|---|---|---|
| $1/m$ | $\boldsymbol\sigma\cdot\mathbf B$ | $1$ | $a_e$ |
| $1/m^{2}$ | $\nabla\!\cdot\!\mathbf E$, $\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$ | $(2\pi Z\alpha_u)^{2}$ | Lamb, fine structure |
| $1/m^{3}$ | $p^{4}$ | $(2\pi Z\alpha_u)^{4}$ | fine structure |

The loop sits inside the coefficients and is larger than the order spacing, $2\alpha_u>(2\pi Z\alpha_u)^{2}$, which is why
the one-loop values cannot be omitted even at the corner's accuracy. The corner's bar is $(2\pi Z\alpha_u)^{2}$ for a
general observable and $(2\pi Z\alpha_u)^{6}$ for the energy after three orders.

## Summary of Notation

| symbol | meaning |
|---|---|
| $p^{4}/8m^{3}$ | the relativistic kinetic correction at order $1/m^{3}$ |
| $\nabla\!\cdot\!\mathbf E$ | the Darwin term's structure |
| $\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$ | the spin–orbit structure |
| $\boldsymbol\sigma\cdot\mathbf B$ | the magnetic structure at order $1/m$ |
| $c_F,c_D,c_S$ | the three coefficients |
| $(2\pi Z\alpha_u)^{2}$ | $5.3\times10^{-5}$, the order spacing |
| $1.4704\times10^{-33}$ | the $2P$ fine-structure splitting |

## Further Reading

- [Four Coefficients at the Electron Mass](four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term.html). The table this article orders.
- [The Hydrogen Atom in Biquaternionic Form](the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html). The levels the three orders shift.
- [The Lamb Shift in Three Terms](the-lamb-shift-in-three-terms-uehling-minus-three-point-six-four-eight-seven-times-ten-to-the-minus-thirty-six-vertex-plus-one-point-three-seven-four-four-times-ten-to-the-minus-thirty-four-and-the-sign-of-the-total.html). The $1/m^{2}$ order at its precision frontier.
- [The Positron Returned as a Coefficient](the-positron-returned-as-a-coefficient-what-the-antiparticle-costs-when-it-is-integrated-out.html). Why the loop inside the coefficients is larger than the order spacing.
- [The Lagrangian and the Pauli Equation](the-lagrangian-and-the-pauli-equation.html). The reduction whose series this article orders.
- [The Promotion of the Coupled Maxwell–Dirac System](the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space.html). The restoration that makes the loop inside the coefficients.
