# __Foldy–Wouthuysen Without a Field: The Four Terms That Survive and the Three That Do Not__

----> <a href="../articles_physics_simplified/foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Foldy–Wouthuysen transformation is the standard route from the Dirac equation to the
non-relativistic Pauli equation. It is usually presented with a field switched on, because that is where its
interesting terms live. What does it do with the field switched off? Which terms of its output survive, which vanish,
and what does the answer say about the corner?

**The claim.** The free reduction keeps four terms: the mass, the kinetic term and the two relativistic corrections
$p^{4}/8m^{3}$ and $p^{6}/16m^{5}$. The Darwin term, the spin–orbit term and the magnetic-moment term all carry
$\mathbf E$ or $\mathbf B$ and vanish identically. The corner keeps the kinetic tower and loses every term through
which the reduction would touch the spin.

**The answer.**

$$
\boxed{\;H_{\mathrm{FW}}=\beta\sqrt{m^{2}+p^{2}}
=\beta\left(m+\frac{p^{2}}{2m}-\frac{p^{4}}{8m^{3}}+\frac{p^{6}}{16m^{5}}-\cdots\right),
\qquad
\text{no spin term at any order}.\;}
$$

**The four parts.** (1) The corner is $v\to0$; the coordinate is the carrier's speed. (2) The terms it keeps are the
odd–odd parts of the free Hamiltonian; the terms it deletes are the field-dependent ones — Darwin
$(e/8m^{2})\nabla\cdot\mathbf E$, spin–orbit $(e/4m^{2})\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$ and magnetic
$-(e/2m)\boldsymbol\sigma\cdot\mathbf B$. (3) The number it prints is the tower's coefficients, $1$, $\tfrac12$,
$-\tfrac18$, $\tfrac1{16}$, with no value attached — the first correction is $v^{2}/4$. (4) What it refuses is a
spin-dependent non-relativistic Hamiltonian: without a field there is none.

**Standing.** The carrier is one of the twelve Dirac fields with mass $m_f$; the result is the same for all twelve
and for the antiparticle. The expansion parameter is $v$, and the two corrections are the first two terms of the
tower above $p^{2}/2m$. The field-dependent terms are stated with their display coefficients so that their vanishing
is visible term by term.

## The Solutions

The free Dirac Hamiltonian is block diagonalisable in closed form, and the closed form is the whole of the free
reduction.

**The Hamiltonian.** In the Dirac representation

$$
H=\boldsymbol\alpha\cdot\mathbf p+\beta m,
\qquad
\beta=\mathrm{diag}(1,1,-1,-1),
$$

and the part $\boldsymbol\alpha\cdot\mathbf p$ is off-diagonal in the same grading: it is the "odd" part. The
Foldy–Wouthuysen transformation is the unitary $U$ that removes it. For the free case it can be written down exactly:

$$
U=\frac{E+m+\beta\boldsymbol\alpha\cdot\mathbf p}{\sqrt{2E(E+m)}},
\qquad E=\sqrt{m^{2}+p^{2}} .
$$

**The transformed Hamiltonian.** A direct multiplication gives

$$
UHU^{\dagger}=\beta E=\beta\sqrt{m^{2}+p^{2}} .
$$

The result is proportional to the identity in spin space. That single fact is the article: the reduced Hamiltonian
has no $\boldsymbol\sigma$ in it, so every spin-dependent term of the general reduction must have come from the field.

**The expansion.** Expanding $\sqrt{m^{2}+p^{2}}$ in powers of $p^{2}/m^{2}$ gives

$$
H_{\mathrm{FW}}=\beta m\left(1+\frac{p^{2}}{2m^{2}}-\frac{p^{4}}{8m^{4}}
+\frac{p^{6}}{16m^{6}}-\frac{5p^{8}}{128m^{8}}+\cdots\right).
$$

The first four terms are the ones the corner keeps; the fifth and beyond are the tower's tail, and they are also kept
in principle. The word "four" in the title counts the terms through the order at which the plan stops, not a
truncation of the exact square root.

**The spectrum.** The eigenvalues are $\pm E$, each doubly degenerate. The degeneracy is the spin: the two spin
states have the same energy at every order, because the Hamiltonian does not contain the operator that would split
them. In a field the degeneracy is lifted by the spin–orbit and magnetic terms; here it is exact.

## Fields, Representations and Admissible Terms

The three terms that vanish are the three ways the reduction can couple to a field, and each is a term of the
display's density that this layer does not have.

**The Darwin term.** In the display the reduction produces

$$
H_{\mathrm{Darwin}}=\frac{e}{8m^{2}}\nabla\cdot\mathbf E ,
$$

which is a contact interaction between the charge and the field's divergence. It comes from the elimination of the
small component in a position-dependent potential. With $\mathbf E=0$ it is zero; more precisely, with no gauge
field there is no $\mathbf E$ to diverge, and no $e$ to multiply it.

**The spin–orbit term.** The reduction produces

$$
H_{\mathrm{so}}=\frac{e}{4m^{2}}\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p),
$$

the coupling of the spin to the electric field in the carrier's rest frame. It needs both a field and a momentum; the
free layer has the momentum and not the field.

**The magnetic-moment term.** The reduction produces

$$
H_{\mathrm{mag}}=-\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B ,
$$

the Pauli moment with $g=2$. It is the term through which a magnetic field measures the spin; with $\mathbf B=0$ it
measures nothing.

**The pattern.** Each of the three is a product of a spin operator, a field strength and a power of $1/m$. The free
layer has the spin operator and the mass and not the field strength, so each product is zero. The pattern is
exactly the statement that the reduction's spin dependence is a coupling effect, not a kinematic one.

## The Density and the Action from the Force

The free density is where the vanishing is decided, and it is decided by the absence of the gauge rows' cross terms.

**What the density has.** The Dirac row is $-\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)} - m\bar{\tilde{Ξ}}\tilde{Ξ}$; the gauge rows are the four
curvature squares. There is no row that multiplies a fermion bilinear by a curvature, because such a row is a vertex
and the ray deleted all fifty-three of them.

**What the reduction needs.** The Darwin, spin–orbit and magnetic terms are generated by the minimal coupling
$i\partial_{\imath}\to i\partial_{\imath}-eA_{\imath}$ followed by the elimination of the small component. Without the
substitution there is no $A_{\imath}$ in the fermion row, so the elimination produces no field-dependent term. The three
terms are not "small" in the free layer; they are absent from the operator that would generate them.

**The order of the two operations.** This is the one place the article has to be careful. The corner $v\to0$ and
the ray $e\to0$ are different operations, and they do not commute in an interacting theory: the reduction of the
coupled Dirac equation produces the three terms, and then $e\to0$ removes them; the free reduction never produces
them. The results agree here because both routes end at zero, but the agreement is a coincidence of the endpoint and
not a theorem. The coincidence is the reason the free layer can state the corner cleanly at all.

**What the density still fixes.** The kinetic tower. The coefficients $1$, $\tfrac12$, $-\tfrac18$, $\tfrac1{16}$ are
fixed by the square root, which is fixed by the Dirac row's normalisation. They are not free parameters, and they are
not among the ten: they are the expansion of $\sqrt{1+p^{2}/m^{2}}$.

## The Applications

The free reduction is applied wherever a slow carrier's kinetic energy is needed and its spin is not, and the
applications make the boundary visible.

**The non-relativistic free gas.** The energy levels are $E_p=m+p^{2}/2m-p^{4}/8m^{3}+\cdots$, and the
thermodynamics of [the free gases](../articles_physics/the-free-gases-three-statistics-and-one-temperature.html) uses
the first two terms at low temperature. The corrections are the tower's, and they are the same for both spin states
because the Hamiltonian is spin-blind.

**The precision tests that are not available.** The hydrogen fine structure needs the spin–orbit and Darwin terms;
positronium's hyperfine structure needs the magnetic term; the muon's $g-2$ needs the magnetic term at one loop. None
of the three is available here, not because the corner is bad but because the field that would supply it is absent.

**The carrier comparison.** All twelve Dirac fields reduce by the same formula, so the tower's coefficients are
universal. What differs between carriers is the value of $v$ at a given energy, which is [the nine-masses
article](../articles_physics/the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.html)'s subject.

**The one term the corner keeps that is spin-dependent.** None. The exact square root is $\beta E$ times the
identity, and every spin-dependent term in the general reduction is a field term. The corner's cleanliness is the
statement that the free Dirac Hamiltonian's spin dependence is entirely in the degeneracy of its spectrum.

## The Field Equation

The reduction is a rotation, and in the free case the rotation is available in closed form. That is what makes the
corner's four surviving terms exact rather than approximate.

**The rotation.** Write the free Hamiltonian as $H=m\beta+\boldsymbol\alpha\cdot\mathbf p$. The two operators $\beta$
and $\boldsymbol\alpha\cdot\vec u_p$ anticommute and square to one, so they span a plane, and a rotation in
that plane diagonalises $H$:

$$
U=\exp\!\left(-\tfrac{\theta}{2}\,\beta\,\boldsymbol\alpha\cdot\vec u_p\right),
\qquad
\tan\theta=\frac{|\mathbf p|}{m},
\qquad
UHU^{\dagger}=\beta\sqrt{m^{2}+\mathbf p^{2}} .
$$

The transformed Hamiltonian is diagonal in the Dirac index and even in $\beta$: the large and small components are
separated exactly, with no remainder. A field would spoil this, because a field's potential carries $\beta$-odd
pieces the rotation cannot remove at any finite order; the free case is the one case where the series terminates.

**The angle is the corner.** $\theta=\arctan(|\mathbf p|/m)$ is small exactly when the momentum is small, and at small
momentum $\theta\approx|\mathbf p|/m=\operatorname{artanh}v\approx v$, with $\sinh\theta_{\mathrm{rap}}=\gamma v$ and $\tanh\theta_{\mathrm{rap}}=v$ the readings of the rapidity. So the Foldy–Wouthuysen angle *is* the corner's
coordinate, and the expansion of $\beta\sqrt{m^{2}+\mathbf p^{2}}$ in powers of $\mathbf p/m$ is the expansion in
$v$. The corner $\theta\to0$ is the identity transformation: at rest the Dirac Hamiltonian is already
$\beta m$ and nothing needs rotating.

**The expansion.** Expanding the exact eigenvalue gives

$$
\beta\sqrt{m^{2}+\mathbf p^{2}}=\beta\left(m+\frac{\mathbf p^{2}}{2m}-\frac{\mathbf p^{4}}{8m^{3}}
+\frac{\mathbf p^{6}}{16m^{5}}-\cdots\right),
$$

and the signs alternate because the expansion is that of a square root. The first three terms are what the article
keeps; the fourth is $O(v^{6})$ and is not kept. No term of this series carries a spin matrix, because
$U$ commutes with the spin operator $\boldsymbol\Sigma$: the rotation mixes upper and lower components and leaves the
spin direction alone. That is the structural reason the corner can keep a kinetic tower and lose every spin term at
once.

**What the equation refuses.** A Darwin term, a spin–orbit term or a magnetic-moment term. Each of the three is
built from a $\beta$-odd operator times a field, and with the field absent each is identically zero rather than
merely small — a distinction the next section takes up.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Checks

1. The square root. $\sqrt{m^{2}+p^{2}}=m(1+p^{2}/2m^{2}-p^{4}/8m^{4}+p^{6}/16m^{6}-\cdots)$, so the coefficients
   are $1,\tfrac12,-\tfrac18,\tfrac1{16}$.
2. The first correction's size. At $3.27\times10^{-29}$ kinetic energy the electron has $v=1.98\times10^{-3}$, so
   $p^{2}/4m^{2}=v^{2}/4=9.8\times10^{-7}$.
3. The second correction. $p^{6}/16m^{5}$ relative to $p^{2}/2m$ is $p^{4}/8m^{4}=v^{4}/8=1.9\times10^{-12}$.
4. The Darwin term. $(e/8m^{2})\nabla\cdot\mathbf E$; with $\mathbf E=0$ and $e=0$ it is zero twice over.
5. The spin–orbit term. $(e/4m^{2})\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$; the cross product vanishes with
   $\mathbf E$.
6. The magnetic term. $-(e/2m)\boldsymbol\sigma\cdot\mathbf B$; it vanishes with $\mathbf B$, so the free spectrum is
   exactly two-fold degenerate.

## Summary

The free Foldy–Wouthuysen transformation is a closed-form rotation, and its output is $\beta\sqrt{m^{2}+p^{2}}$. The
expansion of the square root gives the mass, the kinetic term and the tower $p^{4}/8m^{3}$, $p^{6}/16m^{5}$ and
beyond. The general reduction's three field terms — Darwin, spin–orbit and magnetic — are absent identically,
because each carries a field strength the layer does not have.

The corner therefore keeps the kinetic tower and loses every term through which the reduction would touch the spin.
The reduced Hamiltonian is proportional to the identity in spin space, and the spin survives only as the exact
two-fold degeneracy of the spectrum.

That is the cleanest statement of what the non-relativistic corner does in a free theory: it is a reduction of the
energy and not of the spin.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H_{\mathrm{FW}}$ | the Foldy–Wouthuysen Hamiltonian |
| $U$ | the free Foldy–Wouthuysen rotation |
| $E$ | $\sqrt{m^{2}+p^{2}}$, the free energy |
| $\mathbf E,\mathbf B$ | the electric and magnetic fields, both zero here |
| $e$ | the charge, zero in the layer |
| $m$ | the carrier mass, one of the ten |
| $\theta$ | the Foldy–Wouthuysen angle, $\arctan(\lvert\mathbf p\rvert/m)$ |
| $U$ | the rotation that diagonalises the free Hamiltonian |
| $\boldsymbol\Sigma$ | the spin operator, untouched by $U$ |

## Further Reading

- [The Dirac Equation in the Non-Quantum Limit](../articles_physics/the-dirac-equation-in-the-non-quantum-limit.html). The same reduction stated as an equation.
- [The Lagrangian and the Pauli Equation](../articles_physics/the-lagrangian-and-the-pauli-equation.html). The two-component form the reduction produces when a field is present.
- [The Galilean Limit of a Dirac Field Is the Lévy-Leblond Field](../articles_physics/the-galilean-limit-of-a-dirac-field-is-the-levy-leblond-field.html). The same corner stated without eliminating the small component.
- [The Nine Masses and the One Ratio: Which Carrier Obeys the Corner](../articles_physics/the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.html). Where the expansion parameter comes from.
- [The Corner With No Theory-Side Number: $v^2/4$ and Nothing Else](../articles_physics/the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else.html). What the coefficients can and cannot be priced at.
- [Two Second-Order Forms from One Dirac Equation: Where the Half Comes From](../articles_physics/two-second-order-forms-from-one-dirac-equation-where-the-half-comes-from.html). The same reduction written as a pair of second-order equations.
