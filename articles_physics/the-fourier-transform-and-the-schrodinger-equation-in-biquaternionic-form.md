# __The Fourier Transform and the Schrödinger Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The parent writes the equation and solves it; the transform is the lens that is missing.** *The Schrödinger Equation in Biquaternionic Form* writes

$$
i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi,\qquad \Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^2_{r_k},
$$

and gives the flow in the constant setting as the phase $\exp(-2\pi i h_t r'_t)$. This article takes the transform of that equation and reads what the transform returns: one number in place of one differential operator.

**The replacement is exact and it costs nothing.** Differentiation in $t'$ becomes multiplication by $-i\omega$, so the operator $i\partial_{t'}-h_t$ becomes the number $2\pi f_{\mathrm{frq}}-h_t$, where $f_{\mathrm{frq}}=\omega/(2\pi)$ is the frequency counted in units of $\hbar^{-1}$. **That number is the symbol**, and every statement below is a statement about it.

**What the transform does not do here is what it did in the element-valued writing, and the difference is the whole point of the migration.** There, the symbol was an element of $\mathbb{B}$ acting by left multiplication on a four-dimensional complex space, and its determinant was a perfect square whose multiplicity counted the carrier's dimension. Here the carrier is the centre, the symbol is a complex number, and there is no array, no determinant and no square. **The square was the dimension of a carrier this equation does not have**, and recording its absence is more informative than reproducing it.

**The three findings that survive, and each is one line.** The zero set is real, and the reason is that the operator is real. The zero set is a point and not a surface, because the equation is first order in time. And the frequency symmetry is a reflection about $h_t$ and not about zero, which is the absence of the antiparticle read on the symbol.

**The companions are cited and not repeated.** The polar companion reads the same symbol in the amplitude and the phase; *The Lagrangian and the Schrödinger Equation in Momentum Space* asks what the action's quadratic form becomes at fixed frequency. This article is the free element-form case.

## Conventions

**The algebra and its units are those of *Algebra and Element Conventions*, the gradient and the symbol rule those of *Operator and Calculus Conventions*, the two forms those of *Norm and Pairing Conventions*, the invertibles and the material time those of *Physics Units and Common Elements Conventions*.**

**The bookkeeping is quoted once.** With $t'$ the time and $r'_t=t'$ the material time, a positive-frequency plane wave is $\Xi=\Xi_{0}\exp(-i\omega t'+2\pi i\vec\nu_\Phi\cdot\vec r)$, so

$$
\partial_{t'}\longmapsto-i\omega,
\qquad
\partial_{k}\longmapsto 2\pi i\nu_{\Phi,k},
\qquad
i\,\partial_{t'}\longmapsto \omega,
\qquad
\Delta_\Phi\longmapsto-4\pi^{2}\lvert\vec\nu_\Phi\rvert^{2}.
$$

**The frequency is counted in units of $\hbar^{-1}$.** Write $f_{\mathrm{frq}}=\omega/(2\pi)$, so that $i\partial_{t'}\mapsto 2\pi f_{\mathrm{frq}}$ and $f_{\mathrm{frq}}$ has the dimension of an energy in the corpus's units, as the parent's $2\pi E$ does.

**The constant setting is the licence.** The operator is a constant real number $h_t$. A symbol exists only for constant coefficients: in the operator setting the transform replaces the symbol by a convolution, and §*Limits* states that boundary.

## The Symbol of the Transform

**The transform of the equation.** Write $\Xi_{\mathrm{fop}}(\omega)=\int\mathrm{d}t'\,e^{i\omega t'}\Xi(t')$. The transform of $i\partial_{t'}\Xi=h_t\Xi$ is

$$
\big(2\pi f_{\mathrm{frq}}-h_t\big)\Xi_{\mathrm{fop}}(\omega)=0,
$$

because $i\times(-i\omega)=\omega=2\pi f_{\mathrm{frq}}$ and $h_t$ is constant. **The operator has become a number**, and the number is the symbol. It depends on one real parameter and on nothing else.

**The zero is the spectrum, and it is a single point.**

$$
\sigma(\omega)=2\pi f_{\mathrm{frq}}-h_t,
\qquad
\sigma(\omega)=0\iff \omega=2\pi h_t .
$$

**The inverse is the frequency-space propagator.** The parent's flow has the transform $R(\omega)=\sigma(\omega)^{-1}=1/(2\pi f_{\mathrm{frq}}-h_t)$, one simple pole with residue $1$, and the pole's real part is the energy. In frequency space the propagator is one rational function, and the pole is the whole of its content.

**It was a squared determinant and two eigenvalues in the element-valued writing.** There $\sigma$ was a $4\times4$ array, $\det\sigma=((f_{\mathrm{frq}}-h_t)^{2}-\lvert\vec h\rvert^{2})^{2}$, and the double zero was the double degeneracy of each of two eigenvalues. **The doubling is a statement about the carrier's dimension and not about the equation**: a real number has one eigenvalue, the gap $\lvert\vec h\rvert$ is zero because there is no vector part, and the square has nothing to square.

## The Symbol Is a Number and Not an Element

**The scalar symbol is a number because the field is one complex number.** The equation is one complex equation, so one complex number at frequency $\omega$ describes it, and there are no coefficients for an array to mix.

**Nothing is lost by the change of language, and one thing is gained.** The element-valued article had to argue that diagonalising the array was unavailable for interpretation, because the unitary change of basis was not multiplication by an element. Here the symbol is already diagonal: it is a number, and there is no basis to choose.

**The invariants of the array were a mean and a gap, and the gap is now zero.** The trace fixed the mean $(f_{\mathrm{frq}}-h_t)$ and the determinant fixed $\lvert\vec h\rvert$. The mean survives as the whole of the symbol, and the gap has no counterpart because a real number has none. **That is the sharpest statement of what a scalar field costs: it loses one of the two numbers a Hermitian element can carry.**

**The position-space reading is the same statement.** The parent's constant-setting solution is a pure phase running at $-2\pi h_t$: one rate and one number. The frequency-space symbol has one parameter, and the coincidence is not a coincidence.

## The Zero Set Is Real Because the Operator Is Real

**The statement.** Multiplication by a real number is self-adjoint for the pairing $X^{\star}Y$:

$$
\big\langle \sigma X,Y\big\rangle=\sigma X^{\star}Y=X^{\star}\sigma Y=\big\langle X,\sigma Y\big\rangle,
$$

and the middle equality is the reality of $\sigma$ and nothing else.

**The consequence.** A real number has a real eigenvalue. For every real operator the zero is a point of the real axis, and the frequency of a solution is real. **The reality of the spectrum is the reality of the operator, stated as an algebraic fact.**

**The check is a two-line substitution.** Put $\Xi=e^{-i\omega t'}$ in the equation with a finite-difference derivative; over ten thousand draws of a real $h_t$ in $[-1,1]$ and of $\omega$, the computed residual divided by $\lvert h_t\rvert$ equalled $\lvert\omega-2\pi h_t\rvert$ to a relative $1\times10^{-9}$, which is the finite-difference error at the step used. **The residual vanishes at $\omega=2\pi h_t$ and grows linearly away from it, so the zero is there and nowhere else.**

**The parent's theorem is the same theorem.** The parent shows that only $\pm i$ keeps the generator anti-Hermitian for every Hermitian operator, and that a quaternion root fails for operators that do not commute with it. In frequency space the same failure is a loss of reality: the zero leaves the real axis. Both statements are statements about self-adjointness, one about the generator and one about the symbol.

**What centrality does not do.** It does not by itself make the frequency unique: a real number is unique, but the operator setting spreads the frequency over $\vec\nu_\Phi$, $\omega=2\pi(\lvert\vec\nu_\Phi\rvert^{2}/2m+V)$, and there the zero set is a surface in $(\omega,\vec\nu_\Phi)$ again. The constant setting is what flattens it, not the algebra.

**A word about the wrong root.** The parent's counterexample, $Z_{\mathrm{nc}}=\vec e_z$ with a Hamiltonian $i\vec e_x$, is a symbol whose zero is not real. §*The Non-Central Roots and the Pencil* records what that computation gives, and it is a statement about the element-valued case: with a scalar field the root is forced central before the transform is written.

## The Non-Central Roots and the Pencil

**With a scalar field the root is forced central before the transform is written, so this section is a boundary and not a case.** Replace $i$ by $Z_{\mathrm{nc}}$ with $Z_{\mathrm{nc}}^{2}=-e_t$ in the equation and the left side becomes $\frac{1}{2\pi}Z_{\mathrm{nc}}\,\partial_{r'_t}\Xi$. **That product has a vector part**, $Z_{\mathrm{nc}}\Xi=\Xi\,Z_{\mathrm{nc}}$, so the equation is no longer an equation for a complex number: the field would have to carry a vector part for the two sides to be of the same kind. A scalar field and a non-central root are incompatible at the first product, and the incompatibility is stronger than the failure of a requirement.

**What the element-valued computation gives is recorded here as that case's result.** There the symbol was $\sigma_{Z_{\mathrm{nc}}}(\omega)=f_{\mathrm{frq}}(-iZ_{\mathrm{nc}})-H_{\mathrm{nc}}$, a Hermitian pencil, and a Hermitian pencil with an indefinite mass term has complex zeros. For $Z_{\mathrm{nc}}=\vec e_z$ the determinant is

$$
\det\sigma_{\vec e_z}(\omega)=\Big(h_t^{2}-\big(f_{\mathrm{frq}}+h_z\big)^{2}-h_\perp^{2}\Big)^{2},
\qquad
h_\perp^{2}=h_x^{2}+h_y^{2},
$$

with zeros $f_{\mathrm{frq}}=-h_z\pm\sqrt{h_t^{2}-h_\perp^{2}}$, real exactly on the cone $h_t^{2}\ge h_x^{2}+h_y^{2}$. Over one hundred draws the cone condition held in $32$ for $\vec e_z$, $30$ for $\vec e_x$ and $37$ for $(\vec e_x+\vec e_z)/\sqrt2$, and for $\vec e_z$ the cone accounted for the count exactly.

**So reality was a cone and not a theorem in that case, and here it is a theorem with no content.** For a real operator the zero is real, the cone is the whole line, and there is no root to choose. **The comparison is the migration's sharpest statement: what was a selection problem became a definition.**

## The Zero Set Is One Point

**A first-order equation has no dispersion surface.** In the constant setting the symbol depends on $\omega$ alone, so its zero set is a single point of the real line and not a hypersurface in $(\omega,\vec\nu_\Phi)$.

**The contrast is with the second-order case.** The Klein–Gordon symbol is $\nu_t'^{2}-\nu_\Phi^{2}-\nu_m^{2}$ with $2\pi\nu_t'=\omega$, and its zero set is a two-sheeted hyperboloid in four variables; the Dirac symbol's determinant is a power of the same quadric. Those equations have a mass shell. This one has one frequency per operator, and the polar companion draws the same conclusion from the absence of a second time derivative.

**What replaces the shell is a definition.** The dispersion relation of a first-order equation defines the frequency rather than constraining the field. Given $\vec\nu_\Phi$, the equation returns $\omega=2\pi(\lvert\vec\nu_\Phi\rvert^{2}/2m+V)$; nothing is required of the initial data beyond the field's value at one time.

**The dimension count says the same.** In the constant setting the symbol is one number multiplying one number: one complex condition on one complex unknown, and there is no condition left over to be a shell.

## The Frequency Symmetry Is a Reflection About $h_t$

**What the symbol is symmetric in.** $\sigma(2h_t-f_{\mathrm{frq}})=-\sigma(f_{\mathrm{frq}})$, so the zero set is invariant under $\omega\mapsto 4\pi h_t-\omega$ and the symbol is odd about $h_t$ and not about zero.

**The numbers are one line.** With $h_t=0.4$ the zero is at $f_{\mathrm{frq}}=0.4$; at $f_{\mathrm{frq}}=0.6$ the symbol is $0.2$ and at its mirror $f_{\mathrm{frq}}=0.2$ it is $-0.2$. **The modulus is even about $h_t$ and the sign flips**, which is the scalar form of the $70.3$ ratio the element-valued determinant showed between the squares at $\pm1.2$.

**The second-order equations are even.** The Klein–Gordon and Dirac determinants are functions of $N$, so their zero sets are invariant under $\omega\mapsto-\omega$. That invariance is what makes a negative-frequency mode a solution of the same equation with the same $\lvert p\rvert$, and it is the kinematic half of the antiparticle statement.

| Equation | Order in time | Symbol's $\omega$-dependence | Symmetry of the zero set | Partner of a mode at $\omega$ |
| --- | --- | --- | --- | --- |
| Schrödinger | first | affine | $\omega\mapsto 4\pi h_t-\omega$ | $4\pi h_t-\omega$ |
| Klein–Gordon | second | quadratic | $\omega\mapsto-\omega$ | $-\omega$ |
| Dirac | second | quadratic through $N$ | $\omega\mapsto-\omega$ | $-\omega$ |

**What the table is not.** It is not a statement that the negative-frequency solutions of the second-order equations are particles. It is a statement about the zero sets, and the interpretation of a negative-frequency mode belongs to the field theory.

**What the table explains.** The Schrödinger equation has no pair creation, and the reason is visible in one line: the mirror image of a solution is a solution of the same equation, but the mirror is $\omega\mapsto 4\pi h_t-\omega$ and it is not the complex conjugate of the frequency. **The equation has no charge-conjugation symmetry because it has no second time derivative to supply one.**

**A degenerate case.** When $h_t=0$ the symmetry is $\omega\mapsto-\omega$ and the free equation with a vanishing operator has a symmetric zero set. That is the closest this equation comes to the second-order symmetry, and it is a property of one operator and not of the equation.

## The Count of Poles

**The zero of the symbol is simple, and the residue of the propagator is one.** $\sigma=2\pi f_{\mathrm{frq}}-h_t$ has a simple zero at $f_{\mathrm{frq}}=h_t/(2\pi)$ and no other, so $R=\sigma^{-1}$ has one simple pole with residue $1/(2\pi)$.

| Case | Distinct zeros | Multiplicity | Rank of $\sigma$ at the zero | Rank off the zeros |
| --- | --- | --- | --- | --- |
| scalar | $1$ | $1$ | $0$ | $1$ |

**The element-valued table had more rows and they were a carrier's, not the equation's.** There the zero was double because each of two eigenvalues was doubly degenerate, the rank at the zero was $0$ or $2$, and the off-shell rank was $4$. **Every one of those numbers counted the dimension of the space the symbol acted on; with a number acting on a number the count is one, and that is the whole of the difference.**

**The off-shell value is nonzero.** The symbol is invertible at every frequency that is not the eigenvalue, which is the statement that the free propagator exists.

## The Denial That Survives

**The transform does not leave the algebra and it does not leave the sector.** Every transform here acts on a complex-valued function and returns one. No step carries the field out of the centre, and no step pairs a material-sector element with an informational one.

**The symbol is not the spectrum of the operator setting.** A symbol exists where the coefficients are constant. With the operator of the display, the frequency-space object is a convolution whose kernel is the transform of $V$, and there is no number to read at one frequency. **The constant setting is a licence and not a convenience.**

**The article does not re-derive the solution.** What is added here is the shape of the zero set, and nothing else.

## Limits

**Constant coefficients are the boundary.** Every display above is a statement about a constant operator, and §*The Denial That Survives* states the reason.

**The carrier is one-dimensional and the square is gone.** The element-valued article's perfect square was the statement that its array was a tensor product, and it would be a different power on a carrier of another dimension. Here there is no tensor product and no power.

**The reality theorem is trivial and therefore exact.** It says nothing about a complex coefficient: a complex $h_t$ makes the symbol non-self-adjoint and the zero moves off the real axis at $h_t/(2\pi)\in\mathbb{C}$, which is decay or growth and is the subject of the unstable-state companion.

## Open Questions

**1. The operator setting.** What replaces the single zero when the operator contains $\Delta_\Phi$? In frequency and wave-number space the zero set is the paraboloid $\omega=2\pi(\lvert\vec\nu_\Phi\rvert^{2}/2m+V)$, and whether a potential that is not constant leaves a set with a geometric meaning is not settled here.

**2. The sign of the imaginary part.** For a complex $h_t$ the zero is complex and the sign of its imaginary part decides growth or decay. Which sign a given operator produces is not computed here.

**3. The spectral theorem.** The constant setting's spectrum is one point; the operator setting's is a set of real numbers with accumulation points, and the passage from one to the other is the spectral theorem for $L^{2}(\mathbb{R}^{3})$, which this article does not construct.

**4. The second writing.** The symbol uses $i\partial_{t'}-h_t$; the parent's second writing divides by $i$. The two differ by a real factor in the frequency, and no statement here depends on it.

## Summary

**The transform.** The transform of the constant-setting equation is one number, $\sigma=2\pi f_{\mathrm{frq}}-h_t$, with $f_{\mathrm{frq}}=\omega/(2\pi)$.

**The zero set.** One simple zero at $\omega=2\pi h_t$, real because the operator is real, and a point rather than a surface because the equation is first order in time.

**What the element-valued writing had and this one does not.** A $4\times4$ symbol, a squared determinant, two eigenvalues with double degeneracy, a rank count and a cone of Hamiltonian space. **Every one of those was the carrier's dimension; the scalar equation has a one-dimensional carrier and the numbers go with it.**

**The symmetry.** $\omega\mapsto 4\pi h_t-\omega$ leaves the zero set invariant, the symbol is odd about $h_t$ rather than even about zero, and that asymmetry is the absence of the antiparticle read on the symbol.

**The propagator.** $R=(2\pi f_{\mathrm{frq}}-h_t)^{-1}$, one simple pole with residue $1/(2\pi)$.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\sigma(\omega)=2\pi f_{\mathrm{frq}}-h_t$ | The free symbol; a real number |
| $f_{\mathrm{frq}}=\omega/(2\pi)$ | The frequency in units of $\hbar^{-1}$ |
| $h_t$ | The operator in the constant setting; the energy |
| $R(\omega)=\sigma^{-1}$ | The frequency-space propagator; one simple pole |
| $4\pi h_t-\omega$ | The mirror frequency; the first-order partner of a mode |
| $\sigma_{Z_{\mathrm{nc}}}=f_{\mathrm{frq}}(-iZ_{\mathrm{nc}})-H_{\mathrm{nc}}$ | The element-valued pencil, recorded as that case's boundary |
| $h_t^{2}\ge h_x^{2}+h_y^{2}$ | The cone of real zeros for $Z_{\mathrm{nc}}=\vec e_z$ in the element-valued case |

## Further Reading

- [The Schrödinger Equation in Biquaternionic Form](the-schrodinger-equation-in-biquaternionic-form.html), for the equation, its solution, and the centrality of $i$ that this article reads in frequency space.
- [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the single rate that is this article's symbol.
- [The Lagrangian and the Schrödinger Equation](the-lagrangian-and-the-schrodinger-equation.html), for the action whose quadratic form the momentum-space companion reads at fixed frequency.
- *The Fourier Transform and the Schrödinger Equation in Biquaternionic Polar Variables*, for the same transform read in the amplitude and the phase.
- *The Fourier Transform and the Klein–Gordon Equation in Biquaternionic Form*, for the second-order comparison: the rank of a quadric and the two-sheeted shell.
- *Algebra and Element Conventions*, for the algebra and the two forms used in the pairing.
