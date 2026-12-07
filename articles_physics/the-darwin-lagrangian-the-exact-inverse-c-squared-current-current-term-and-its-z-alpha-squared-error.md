# __The Darwin Lagrangian: The Exact $(v/c)^{2}$ Current–Current Term and Its $(Z\alpha)^2$ Error__

----> <a href="../articles_physics_simplified/the-darwin-lagrangian-the-exact-inverse-c-squared-current-current-term-and-its-z-alpha-squared-error_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Density and the Action from the Force* slot of the composite corner, read as a
statement about one term. The Darwin Lagrangian's $(v/c)^{2}$ current–current term is exact at its order: the
coefficient has no free parameter and no loop. The article asks what "exact at its order" means, and what the
term's own error is.

**The claim.** The $(v/c)^{2}$ current–current term is exact at its order — the Liénard–Wiechert expansion's
coefficient is fixed by the charge and current densities with no freedom — and its error is $(Z\alpha)^{2}$ relative
to itself, because the omitted $(v/c)^{4}$ terms are smaller by $(v/c)^{2}$.

**The answer.**

$$
\boxed{\;
L_{\mathrm{int}}=\frac{e^{2}}{8\pi}\frac{\mathbf v_1\cdot\mathbf v_2
+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)}{r},
\qquad
\frac{\delta L_{\mathrm{int}}}{L_{\mathrm{int}}}\sim\Bigl(\frac{v}{c}\Bigr)^{2}=(Z\alpha)^{2}=5.3\times10^{-5}
\;}
$$

**What this article is not.** It is not the ledger of which terms survive, which is the previous article's; it is
not the non-relativistic reduction's Darwin *term* in the hydrogen Hamiltonian, which is a different object with the
same name; and it is not a calculation of the fine structure, which belongs to the bound-state article. It is one
term, its exactness and its error.

**Standing.** The charge is $e$, the masses $m_a$, and the separation $r$. The expansion parameter is $v/c\sim Z\alpha$,
so $(Z\alpha)^{2}=5.3\times10^{-5}$; for hydrogen the $(v/c)^{2}$ correction to the binding is of that relative size,
about $2.3527\times10^{-32}$. The coefficient $\alpha/2$ is $e^{2}/8\pi$ in the units of the box.

## The Density and the Action from the Force

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The Darwin term is what the interaction's $(v/c)^{2}$ coefficient is, and the coefficient's exactness is a statement
about the expansion.

**The starting point.** The interaction of two charges is
$L_{\mathrm{int}}=-\rho\varphi+\mathbf j\cdot\mathbf A$ with the Liénard–Wiechert potentials. Expanding the potentials
in $v/c$ and keeping the terms that contribute at order $(v/c)^{2}$ to the Lagrangian gives the Darwin term.

**What "exact at its order" means.** At order $(v/c)^{2}$ the coefficient is fixed by the charge density and the
current density; there is no undetermined constant, no counterterm and no loop. The word "exact" is therefore not a
claim that the term is the whole interaction — it is a claim that the term's coefficient at its order is not
approximate. The distinction matters because the corner's other terms are approximate in the stronger sense: they
have free coefficients that only matching can fix.

**The two pieces.** The term has a $\mathbf v_1\cdot\mathbf v_2$ piece and a $(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)$
piece. The first is the magnetic interaction of two current elements at right angles to the separation; the second
is the longitudinal piece that the previous article found merged with the Coulomb correction. Their sum is the
Darwin interaction, and the relative weight $1:1$ is exact.

**Why the weight is $1:1$.** The transverse and longitudinal pieces come from the same vector potential, and the
longitudinal piece's weight is fixed by the continuity equation that the Coulomb correction also satisfies. The
$1:1$ is therefore not a fit: it is the statement that the interaction is the minimal coupling's, expanded.

**The error.** The omitted terms are $(v/c)^{4}$, and their size relative to the Darwin term is $(v/c)^{2}$, which at
the atomic scale is $(Z\alpha)^{2}=5.3\times10^{-5}$. That is the term's own error, and the article states it as a
relative error because the term is itself a relative correction.

## The Field Equation

The Darwin Lagrangian's equations of motion are Newton's law with the Darwin force.

**The force.** Varying the Lagrangian gives

$$
m_a\mathbf a_a=\sum_{b\neq a}\Bigl[-\frac{e^{2}}{4\pi}\frac{\vec u_{r,ab}}{r_{ab}^{2}}
+\frac{e^{2}}{8\pi}\frac{\mathrm d}{\mathrm dt}\frac{\mathbf v_a+\mathbf v_b-(\mathbf v_a\cdot\vec u_r)\vec u_r}{r_{ab}}\Bigr],
$$

and the second bracket is the Darwin force. It is velocity-dependent and depends on the relative acceleration through
the time derivative, which is why the Darwin Lagrangian is a Lagrangian and not a potential.

**The Hamiltonian.** The Legendre transform gives a Hamiltonian that is the sum of the kinetic energies plus the
Darwin interaction evaluated at the canonical momenta. The Hamiltonian is the quantity whose quantum version is the
hydrogen Hamiltonian's $(v/c)^{2}$ part, and the transcription is exact at the order kept.

**The invariance.** The Lagrangian is Galilean invariant at order $(v/c)^{2}$ up to total derivatives, and the
invariance is what fixes the $1:1$ weight between the transverse and longitudinal pieces a second time. A different
weight would break the Galilean invariance at the order kept, which is a check on the coefficient.

**The field's equation.** The potentials are the instantaneous Coulomb and Ampère potentials. There is no
displacement current in the field equation that produces them, and the next article shows the consequence.

## The Solutions

The solutions are the Darwin orbits, and their quantum transcription is the spin-independent fine structure.

**The classical orbits.** Two charges with the Darwin interaction have orbits whose $(v/c)^{2}$ corrections are the
relativistic precession and the magnetic interaction's contribution. The precession is the classical analogue of the
fine structure's $j$-dependence, without the spin.

**The bound state's spin-independent part.** The hydrogen Hamiltonian's $(v/c)^{2}$ terms are the relativistic kinetic
correction and the Darwin interaction's quantum transcription. Their expectation values give the spin-independent
part of the fine structure, which is the part the Dirac equation also gives and the part that does not need the
spin–orbit coupling.

**The spin-dependent part.** The spin–orbit term is not in the Darwin Lagrangian, because the Lagrangian's charges
are structureless. The corner's spin is the exact label $\frac12$ of the previous article, and the spin–orbit
coupling is put in by hand when the label is attached to the orbital motion.

**The contact piece.** The $(v/c)^{2}$ term has a piece that survives when the two currents are at the same point.
Expanding the current–current kernel about the separation and keeping the contact part gives
$\frac{e^{2}}{8m^{2}}\,\delta^{3}(\mathbf r_{12})$, and in the single-particle reduction — one charge moving in the
field of a fixed centre — the same coefficient appears as $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$. The contact
piece is therefore where the two objects of the next paragraph meet: it is the part of the current–current term
that has no $1/r$ tail, and it is the part the spectrum sees as a shift of $s$-states alone.

**The terminological trap.** The "Darwin term" of the hydrogen Hamiltonian is $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$,
a contact interaction at the origin. The "Darwin Lagrangian" is the $(v/c)^{2}$ current–current interaction of two
charges. They share a name and they are different objects: one is the two-body interaction's $(v/c)^{2}$ term, the
other is the single-particle reduction's $1/m^{2}$ term. They are related through the contact piece above, which is
the same coefficient read in the two settings, and not through an identity. The article states the trap because the
corpus contains both.

**The error's size in the spectrum.** The Darwin Lagrangian's omitted $(v/c)^{4}$ terms shift the levels by
$(Z\alpha)^{2}$ relative to the $(v/c)^{2}$ correction, which is $(Z\alpha)^{4}=2.8\times10^{-9}$ of $m_e$,
$4.7381\times10^{-32}$. That is the fine structure's order, and it is the previous article's series remainder.

## The Regulator and the Subtraction

The term has no divergence and therefore no subtraction, and that absence is worth stating because the corner's
other coefficients are matched.

**No counterterm.** The Darwin term is a finite coefficient of a classical expansion. There is no loop to cut off,
no $1/\varepsilon$ pole to absorb, and no matching constant. The corner's subtraction, which is the matching at
$m_e$, does not touch it.

**The expansion as the only error.** The term's error is the truncation of the $v/c$ series, and the truncation is
not a scheme: it is the omission of the $(v/c)^{4}$ terms. The article therefore states the error as $(v/c)^{2}$
relative rather than as a range of a parameter.

**The check against the quantum reduction.** The quantum Hamiltonian's $1/m^{2}$ terms, reduced from the Dirac
equation, reproduce the Darwin interaction's quantum transcription with unit coefficient. That reproduction is the
check that the classical coefficient and the quantum coefficient are the same number at this order, and it is the
only check the term needs.

## The Chain

**The chain's head.** The density's interaction, expanded in $v/c$ with the field eliminated by its own equation.
The elimination is what turns a field theory into a two-body Lagrangian, and it is exact at the order kept.

**The chain's coefficient.** The $(v/c)^{2}$ term's weight is fixed by the transverse and longitudinal pieces'
contributions, one from each, and the sum is $1:1$ rather than $1:2$ or $2:1$. The weight is the chain's one
nontrivial number and it is exact.

**The chain's output.** The Darwin Lagrangian, whose Euler–Lagrange equations are the two-body equations of motion
at order $(v/c)^{2}$. The output is closed: two positions, two velocities, no field.

**The chain's error.** The next term is $(v/c)^{4}$, and its matrix elements are $(Z\alpha)^{4}m_e$. The chain is
therefore exact at its order and short by the series' next term, which is the article's one error statement.

## The Applications

**The hydrogen fine structure.** The Darwin Lagrangian's $(v/c)^{2}$ terms give the relativistic kinetic correction, the
spin–orbit coupling and the contact term, and the three together produce the fine structure's $(Z\alpha)^{4}$
splitting. The coefficient's exactness is what makes the splitting a test of the expansion rather than of a fit.

**The two-electron atom.** The electron–electron interaction's $(v/c)^{2}$ terms give the magnetic and retardation
corrections to helium's levels, and their size is set by the same $(v/c)^{2}$. The application is the corner's
many-body face, and it uses the same coefficient.

**The muonic atom.** Replacing the electron by a muon multiplies the $(v/c)^{2}$ terms by the mass ratio and makes the
fine structure larger by the same factor. The application tests the coefficient at a different mass without changing
the Lagrangian.

**The bound-state QED comparison.** The Darwin Lagrangian's spectrum, compared with the exact Dirac Coulomb spectrum
expanded in $(Z\alpha)^{2}$, agrees term by term at order $(Z\alpha)^{4}$. The comparison is the article's check, and
it is exact at that order rather than approximate.

**The variational route.** Varying the Lagrangian with respect to the two positions gives the Lorentz force on each
charge plus the $(v/c)^{2}$ corrections, and the corrections are the magnetic attraction and the retardation's first
term. The route is the corner's replacement for the field equations, and it is why the corner can be written as a
two-body problem at all.

**The Hamiltonian's momentum.** The canonical momentum is $m\mathbf v$ plus a term of order $(v/c)^{2}$ from the vector
potential, so the Hamiltonian is not simply the energy in the velocities. The distinction matters for the spectrum,
where the $(v/c)^{2}$ kinetic correction is one of the three fine-structure terms.

**The spin's absence, stated precisely.** The Darwin Lagrangian has no spin because the Dirac spinor's spin is a
quantum label with no classical counterpart in a two-body Lagrangian of positions and velocities. The spin–orbit and
contact terms enter only when the quantum reduction is made, and the article that prices them is the fine-structure
one.

**The $(v/c)^{2}$ term's status.** It is exact at its order and it is not a correction to the Coulomb term: it is the
magnetic interaction's leading piece, and its coefficient's weight $1:1$ is what makes the two-body Lagrangian's
predictions testable without a free parameter.

**The force's two halves.** The $(v/c)^{2}$ term's variation gives a velocity-dependent force whose magnetic half is
the Lorentz force's $\mathbf v\times\mathbf B$ and whose other half is the retardation's. The two halves are the $1:1$
weight in the action, and separating them is what the corpus's magnetic-interaction article already does.

**The order's meaning in the spectrum.** A $(v/c)^{2}$ term in the Lagrangian is a $(v/c)^{2}$ correction to an energy
of order $m_e$, and in a Coulomb bound state $(v/c)^{2}$ is $(Z\alpha)^{2}$. The four fine-structure terms are
therefore one order in the Lagrangian's parameter and four structures in the spectrum.
## Checks

1. The term. $\frac{e^{2}}{8\pi\,r}[\mathbf v_1\cdot\mathbf v_2+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)]$.
2. The order. $(v/c)^{2}$.
3. The coefficient. $e^{2}/8\pi=\alpha/2$ in the article's units; no free parameter.
4. The exactness. Exact at its order; the $1:1$ weight is fixed by Galilean invariance and the continuity equation.
5. The error. $(v/c)^{2}=(Z\alpha)^{2}=5.3\times10^{-5}$ relative.
6. The omitted order. $(v/c)^{4}$.
7. The force. Newton's with the Darwin force, velocity- and acceleration-dependent.
8. The Hamiltonian. Kinetic plus the interaction at the canonical momenta.
9. The invariance. Galilean at order $(v/c)^{2}$.
10. The potential. Instantaneous Coulomb plus instantaneous Ampère.
11. The quantum transcription. The spin-independent fine structure.
12. The spin–orbit. Absent from the Lagrangian; the spin is a label.
13. The name trap. Darwin Lagrangian $\neq$ Darwin term $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$; the two meet
at the contact piece $\frac{e^{2}}{8m^{2}}\delta^{3}(\mathbf r_{12})$.
14. The spectral size. $(Z\alpha)^{2}$ of the $(v/c)^{2}$ correction $=4.7381\times10^{-32}$.
15. The corner's accuracy. The fine structure's order, not the Lamb shift's.

## Summary

The Darwin Lagrangian's $(v/c)^{2}$ current–current term is exact at its order: the coefficient is fixed, the $1:1$
weight is fixed by Galilean invariance, and there is no loop. Its error is $(Z\alpha)^{2}=5.3\times10^{-5}$ relative
to itself, which in the spectrum is $(Z\alpha)^{4}=2.8\times10^{-9}$ of $m_e$.

| quantity | value |
|---|---|
| the term | $\frac{e^{2}}{8\pi\,r}[\mathbf v_1\cdot\mathbf v_2+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)]$ |
| order | $(v/c)^{2}$ |
| coefficient | $e^{2}/8\pi$, no freedom |
| error | $(Z\alpha)^{2}=5.3\times10^{-5}$ relative |
| spectral size | $4.7381\times10^{-32}$ |
| symmetry | Galilean |

The term's exactness is the reason the composite corner is worth having: it is the one place where the interaction's
coefficient is not a matching parameter.

## Summary of Notation

| symbol | meaning |
|---|---|
| $L_{\mathrm{int}}$ | the Darwin interaction |
| $\vec u_r$ | the unit separation |
| $e^{2}/8\pi$ | the coefficient, $\alpha/2$ |
| $(Z\alpha)^{2}$ | $5.3\times10^{-5}$, the term's error |
| Darwin term | $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$, a different object |
| Darwin Lagrangian | the $(v/c)^{2}$ two-body interaction |

## Further Reading

- [The Ledger of Two Collapses](the-ledger-of-two-collapses-which-two-of-the-four-terms-survive.html). Which terms survive to make this one.
- [Ampère Without Maxwell's Addition](ampere-without-maxwells-addition-infinite-signal-speed-and-the-equation-it-changes.html). The field equation behind the instantaneous potentials.
- [The Lagrangian and the Pauli Equation](the-lagrangian-and-the-pauli-equation.html). The single-particle reduction and its Darwin term.
- [The Hydrogen Atom in Biquaternionic Form](the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html). The levels the term shifts.
- [Three Orders of One Expansion](three-orders-of-one-expansion-darwin-spin-orbit-and-the-magnetic-moment.html). The quantum bookkeeping of the same orders.
- [The Plasma Frequency](the-plasma-frequency-the-corners-one-collective-mode-and-the-radiation-it-cannot-have.html). The other use of the instantaneous interaction.
