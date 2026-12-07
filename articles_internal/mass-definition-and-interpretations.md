# __Mass: The Definition, the Representatives and the Limits__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The corpus has one definition of mass, and it is a value of the quaternionic norm taken on the material representative of the four-momentum:

$$
\boxed{\;m^{2}c^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}=-\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}\;}\ ,
$$

with $\tilde P_{\Phi}=i(E/c)e_t+\vec p_{\Phi}$. On an element off both sectors the norm is complex, its level sets have codimension two, and no real $m$ can be read. Everything else the corpus says about mass is a reading of that one value, and each reading names the representative it uses.

**Why the question is live.** Several articles write that the mass is Hermitian, or that it lies in $\mathbb{B}_{\Psi}$. Others put the mass shell on $\mathbb{B}_{\Phi}$ and write $\delta\big(N(\tilde Q_{\Phi})+m^{2}c^{2}\big)$. Read as two definitions, the two families contradict. Read as a value and a geometry, they agree, and this article shows the separation.

**What this article decides.** It fixes the canonical definition, shows why there is no whole-algebra version rather than a discarded rival, separates the value from the geometry, and tabulates the six readings the corpus gives of mass with the domain each one needs.

**What was recomputed.** The determinant identity $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$ and the multiplicativity $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ on one hundred random biquaternions, worst errors $3.7\times10^{-15}$ and $4.3\times10^{-14}$; the two on-shell values $N(\tilde P_{\Phi})=-m^{2}c^{2}$ and $N(i\tilde P_{\Phi})=+m^{2}c^{2}$; the spectra of both representatives; the failure of mass to compose on a pair of timelike material momenta; the multiplicativity of the modulus on the same pair; the connectivity of the complement of the zero-divisor set on one hundred pairs of invertible matrices; and the crossing of $N=0$ on a segment between a timelike and a spacelike material element.

## The Norm, and the Three Domains

**The norm is a complex number on the algebra.** For $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_{\imath}\in\mathbb{C}$,

$$
\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
\qquad
\mathsf M_2\bigl(\tilde Q\tilde Q^{\natural}\bigr)=N(\tilde Q)\,I_2 ,
$$

and $N(\tilde Q)$ is the determinant of the $2\times2$ image. The product $\tilde Q\tilde Q^{\natural}$ is always central, so the norm is the central coefficient of that product and not an element of a sector.

**On a sector the norm is real, and the two sectors give opposite signs.** The material coefficient is imaginary in the time slot and real in the three spatial slots; the informational one is the other way round. The unit metric $\delta_{{\imath}{\jmath}}=(1,1,1,1)$ holds throughout, and the single arithmetic $i^{2}=-1$ is applied once, to the time coefficient. The minus in the norm is the square of that $i$ and not a metric sign.

| domain | coefficients | $N$ | inertia | zero set |
| --- | --- | --- | --- | --- |
| all of $\mathbb{B}$ | $Q_{\imath}$ complex | complex in general | not defined | the singular set, real dimension $6$, codimension $2$ |
| $\mathbb{B}_{\Phi}$ | $Q_t$ imaginary, $Q_k$ real | real | $(3,1)$ | the light cone, real dimension $3$ |
| $\mathbb{B}_{\Psi}$ | $Q_t$ real, $Q_k$ imaginary | real | $(1,3)$ | the cone $Q_t^{2}=\lvert\vec Q\rvert^{2}$, real dimension $3$ |

**The third row is why the fourth column matters.** On the whole algebra the norm is one complex quadratic form, so $N=0$ is one complex equation, of real codimension two. The set is the singular set of the matrix model, of real dimension six. The two sector cones are three-dimensional slices of it.

## The Canonical Definition

**The definition is the boxed line, and it holds on the material representative.** *The Null Four-Momentum* states it in that form: mass is the negative of the norm of the four-momentum, up to the constant $c^{2}$. With $\tilde P_{\Phi}=i(E/c)e_t+p_x\vec e_x+p_y\vec e_y+p_z\vec e_z$,

$$
\langle\tilde P_{\Phi}\rangle_{\natural}=-\frac{E^{2}}{c^{2}}+\lvert\vec p_{\Phi}\rvert^{2}=-m^{2}c^{2}
\quad\Longleftrightarrow\quad
\frac{E^{2}}{c^{2}}-\lvert\vec p_{\Phi}\rvert^{2}=m^{2}c^{2}.
$$

**The value is central and real, and the mass is the square root of it divided by $c$.** The on-shell value is a multiple of $e_t$, hence central, hence Hermitian. A norm carries the unit of momentum squared, so the value is not yet a mass:

$$
m=\frac{1}{c}\sqrt{-\langle\tilde P_{\Phi}\rangle_{\natural}}\ \ge 0 ,
$$

with the positive root taken by convention. The division by $c$ is not cosmetic. A corpus that carries $1/(2\pi)$ and $c$ everywhere cannot identify a momentum with a mass, and the two differ by $\mathrm{L}\,\mathrm{T}^{-1}$.

**The mirror representative gives the same mass with the opposite sign.** Multiplication by the central imaginary exchanges the sectors and flips the norm, $N(i\tilde Q)=-N(\tilde Q)$, so

$$
\langle i\tilde P_{\Phi}\rangle_{\natural}=+\frac{E^{2}}{c^{2}}-\lvert\vec p_{\Phi}\rvert^{2}=+m^{2}c^{2}.
$$

This is one element read in two sectors, the generator $\tilde P_{\Phi}$ and its informational reading $i\tilde P_{\Phi}$, the only four-momentum row *Physics Units and Common Elements Conventions* carries. The number $m$ is one number in both.

**The check.** The numbers are a scaling check with $c$ carried explicitly: $c=3.34\times10^{-8}$, $m=3.67\times10^{7}$, $\vec p_{\Phi}=(0.0611,0.1223,0.1834)$ — a slow speed, a macroscopic mass, and three small momenta, all in Planck units. The time coefficient on shell is $E/c=\sqrt{\lvert\vec p_{\Phi}\rvert^{2}+m^{2}c^{2}}$, and the computation gives $N(\tilde P_{\Phi})=-1.50=-m^{2}c^{2}$ and $N(i\tilde P_{\Phi})=+1.50=+m^{2}c^{2}$.

## Where the Corpus States It, and Where It Was Loose

**One article states the definition, and it now states its domain.** *The Null Four-Momentum* boxes $m^{2}c^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}$, calls the mass the value of the invariant, and adds that the equality defines a mass only on $\mathbb{B}_{\Phi}$: on the mirror the same number appears with the opposite sign, and off both sectors there is no value to read. No other article writes the definition in that form, and none writes the positive root.

**Two articles present the two signs as two conventions.** *The Null Cone* says the sign is the representative's, with $N=m^{2}c^{2}$ on the Hermitian representative and $N=-m^{2}c^{2}$ on the material one. *p-t and the Representation Labels* tabulates the same pair and works on the Hermitian side. Both are correct about $N$ and neither claims that the mass itself moves.

**Three sites called a different object "the mass", and each has been corrected.** The table records the audit.

| site | what it said | why it was loose | now |
| --- | --- | --- | --- |
| *The N Norm* | "the mass is the scale $r$", $m=\lvert N\rvert^{1/2}$, in units with $c=1$ | $r$ carries the unit of momentum, so $r=mc$ and $m=r/c$ | $r=mc$, $m=r/c$, $c$ restored |
| *The Four Forms and the Four Norms* | "the mass is the value of that product on the sector" | the product is $N$, of dimension momentum squared | $N=-m^{2}c^{2}$, $m=\sqrt{-N}/c$ |

**The remaining sites are operators or coefficients and are consistent.** *The Petiau System* promotes the mass to $\tilde m_{\mathrm{fld}}$ (written $\tilde E_{\Psi}$ when this audit was made; the sector letter was one of the defects removed afterwards), whose eigenvalues are the masses of a doublet; *The Pion* and the Yukawa article carry a Hermitian mass matrix whose spectrum is real and non-negative. Both are the mass operator, and a single mass is their central case. *The Euler and Continuity Equations* carries $\rho_{\mathrm{mass}}=m\rho_{\mathrm{num}}$, a real coefficient.

**The gap the audit found.** Positivity, $m\ge 0$, is stated nowhere except in the Yukawa decomposition. The definition returns $m^{2}$, and the choice of the positive root is a convention that no article writes down; this article states it.

## Why There Is No Definition on the Whole Algebra

**The question is why the sector appears in the definition of the mass.** The answer is a dimension count on the level sets of $N$.

**A shell is a boundary, and a boundary in $n$ dimensions has $n-1$.** Mass is the label of a shell, so the definition is available exactly when the level sets of the norm are hypersurfaces that separate momentum space into an on-shell side and an off-shell side. Whether they do is a fact about the level sets and not a choice of wording.

**On $\mathbb{B}$ the level sets have codimension two.** The coefficients are complex, so the real space is eight dimensional, and $N=\lambda$ is one complex equation, that is two real equations. The set $\{N=0\}$ is six dimensional. Its complement is the set of invertible elements, and that set is connected: any two invertible matrices are joined by a path on which $\lvert\det\rvert$ stays away from zero, verified on one hundred pairs with the smallest $\lvert\det\rvert$ along the paths $0.4095$.

**A codimension-two set separates nothing.** The complement of the zero-divisor set is one connected piece, so there is no inside and no outside of a mass shell in $\mathbb{B}$, and no region that a value of $N$ could label. The massless condition on $\mathbb{B}$ is not a wall but an obstacle that can be walked around.

**Inside a sector the level sets have codimension one.** There the four coefficients are real and $N$ is real, so $\{N(\tilde Q_{\Phi})=-m^{2}c^{2}\}$ is one real equation in four real variables, a three-dimensional surface. It separates: a straight line from the timelike element with $N=-24$ to the spacelike one with $N=+15$ crosses $N=0$. That is a shell, and a shell can carry a label.

**The shell and its operator.** A level set is described by the function that vanishes on it, and in the corpus that function is the mass-shell operator. Write it with both arguments visible:
$$
\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+m^{2}c^{2},
$$
where $\tilde Q_{\Phi}$ is a free element of $\mathbb{B}_{\Phi}$ and $\tilde P_{\Phi}=m\tilde V_{\Phi}$ is the particle's own momentum, held fixed with $N(\tilde P_{\Phi})=-m^{2}c^{2}$. The two terms are one function read at two elements, which is why the operator is a difference of norms and not a norm of a difference: $N$ is multiplicative and never additive. At $\tilde Q_{\Phi}=\tilde P_{\Phi}$ it returns $N(\tilde P_{\Phi})-N(\tilde P_{\Phi})=0$, and that equality is the whole of the statement that the shell is a level set. Were $m$ replaced by a function of $\tilde Q_{\Phi}$, through $m^{2}c^{2}=-N(\tilde Q_{\Phi})$, the same formula would return zero at every element and would describe nothing; the definition keeps $m$ fixed precisely so that the zero set stays one equation in four unknowns.

**So the sector is what makes $m$ a number.** A real $m$ labels a surface, and the surface must separate. Inside a sector it does; on the complex level sets it does not.

**The six failures are six faces of the same count.** Each is one way the mass stops being a number when $N$ is complex.

| the phrase would require | what happens | why there is no referent |
| --- | --- | --- |
| a real $m^{2}$ | $N=(1+i)^{2}=2i$ on $(1+i)e_t$, so $m^{2}=-2i/c^{2}$ | a complex mass has no order and no root |
| a positive $m^{2}$ on $\mathbb{B}_{\Psi}$ | $N>0$ there, so $m^{2}=-N/c^{2}<0$ | the mirror of a particle would carry an imaginary mass |
| masslessness as a wall | $\{N=0\}$ has codimension two and does not separate | no light cone on $\mathbb{B}$, two cones inside the sectors |
| composition | $N=-8$ and $N=-12$ multiply to $N=+96$ | the sign flips, so the composite leaves the sector |
| a shell measure | $\delta\big(N(\tilde Q_{\Phi})+m^{2}c^{2}\big)$ needs a real argument and a real zero | a delta on a complex argument is undefined |
| a spectrum to read | the eigenvalues of $\tilde P_{\Phi}$ are $i(E/c\pm\lvert\vec p_{\Phi}\rvert)$ | purely imaginary; the real spectrum is on $i\tilde P_{\Phi}$ |

**An element off both sectors has no mass, and not a complex one.** Its norm is complex, and $N=\lambda$ cuts a surface of real dimension six that bounds nothing. Mass labels a boundary, so there is nothing to label.

## The Value Is Not a Sector Element

**The centre is two real dimensional, and its two halves are the two sectors.** From *The Centre of the Biquaternion Algebra as the Classical Sector*,

$$
Z(\mathbb{B})=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\},
\qquad
Z(\mathbb{B})\cap\mathbb{B}_{\Psi}=\mathbb{R}e_t,
\qquad
Z(\mathbb{B})\cap\mathbb{B}_{\Phi}=\mathbb{R}\,ie_t .
$$

A real scalar is central and Hermitian, so it lies in $\mathbb{B}_{\Psi}$. An imaginary scalar is central and anti-Hermitian, so it lies in $\mathbb{B}_{\Phi}$. Both statements are forced by the arithmetic, and neither is a choice.

| written form | central | Hermitian | sector | norm on shell |
| --- | --- | --- | --- | --- |
| $mc\,e_t$ | yes | yes | $\mathbb{B}_{\Psi}$ | $+m^{2}c^{2}$ |
| $imc\,e_t$ | yes | no | $\mathbb{B}_{\Phi}$ | $-m^{2}c^{2}$ |

**This is the whole content of "the mass is Hermitian".** The sentence says that $m$ is real, because a real multiple of $e_t$ is fixed by the involution. Every real number is in $\mathbb{B}_{\Psi}$ under that rule: $2$, $\pi$ and a coupling constant as well. The sentence is true and carries no information about mass in particular.

**So "the mass lies in $\mathbb{B}_{\Phi}$" is false as written.** What lies in $\mathbb{B}_{\Phi}$ is $imc\,e_t$, the mass term of the material equation, and the $i$ is what puts it there. The corpus's own sentence is exact on this point: the framework's external parameters — $1/(2\pi)$, $c$, a mass $m$, a coupling constant — enter the equations as real multiples of $e_t$, hence as central elements. Central and real, therefore Hermitian, therefore on the informational side of the centre.

**The consequence for wording.** "Mass is defined on $\mathbb{B}_{\Psi}$" should not be written as a definition. It reports that the number is real. The definition is the boxed line, taken on $\tilde P_{\Phi}$; and the reason the definition is not circular is that the norm there is real and its value is a number.

## The Six Readings and the Domain Each Needs

**The corpus reads mass in six ways, and they are one value seen from six places.** Each row names the object and the domain the reading requires.

| reading | display | domain | article |
| --- | --- | --- | --- |
| shell value | $m^{2}c^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}$ | $\mathbb{B}_{\Phi}$, $N$ real | *The Null Four-Momentum* |
| informational reading | $\langle i\tilde P_{\Phi}\rangle_{\natural}=+m^{2}c^{2}$ | $\mathbb{B}_{\Psi}$, $N$ real | *Physics Units and Common Elements Conventions* |
| mass operator | $\tilde m_{\mathrm{fld}}$, masses $=$ eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$ | $\mathbb{B}$, no sector letter, real spectrum | *The Petiau System* |
| modulus | $r=\lvert N\rvert^{1/2}$ | any element; the only reading that survives on $\mathbb{B}$ | *The N Norm* |
| density | $\rho_{\mathrm{mass}}=m\,\rho_{\mathrm{num}}$ | a continuum field, real central coefficient | *The Euler and Continuity Equations* |
| massless limit | $N=0$ on $\mathbb{B}_{\Phi}$, the light cone | $\mathbb{B}_{\Phi}$ | *The Null Cone*, *Conformal Invariance* |

**The mass operator is the only reading where mass is an element rather than a number.** In *The Petiau System* the scalar mass is promoted to a biquaternion $\tilde m_{\mathrm{fld}}$ acting on the field from the right, and the two masses of a doublet are the eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$. Its first case is $\tilde m_{\mathrm{fld}}=s\,e_t$: then $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}=s^{2}e_t$ is central and both eigenvalues equal $s^{2}$. A single mass is therefore the degenerate mass operator, and the operator reading contains the value reading as its central case.

**The modulus is the only reading that needs no sector.** It is defined on the whole algebra because a modulus is a non-negative real number whatever the phase of $N$ is. It is also the only reading that composes, as the fourth consequence above shows. The corpus pays for that universality with a loss: the modulus forgets the sign, so it cannot distinguish a timelike from a spacelike element.

**The density is a coefficient and not an element.** In fluid physics the mass density is $\rho_{\mathrm{mass}}=m\rho_{\mathrm{num}}$, a real central scalar multiplying a material current. It is not in $\mathbb{B}_{\Phi}$ for the same reason $m$ is not: it is real, hence Hermitian, hence on the informational side of the centre. What carries the material character is the current it multiplies.

**The massless limit is the boundary of the shell and not a limiting value.** On $\mathbb{B}_{\Phi}$ the condition $N=0$ is $E=c\lvert\vec p_{\Phi}\rvert$, the light cone. Two other uses of the same limit are consistent with this reading: the conformal dilation sends $\nu_m$ to $\nu_m/\lambda$, so no finite dilation returns a massive equation, and the Proca field's massless limit is the point where the two constraints become first class and the count of polarizations drops from three to two. Both are statements about the shell at $N=0$, not about a value of $-N/c^{2}$.

## The Strongest Objection

**The objection is that the definition is asymmetric.** Why should the minus belong to the material representative and the plus to the informational one, if mass is one number?

**The answer is that the minus is arithmetic and not a choice.** The two representatives differ by the central $i$, and $i^{2}=-1$ is applied once, to the time coefficient. Move the $i$ from the time slot to the three spatial slots and the sign of the norm follows. There is one metric, $\delta_{{\imath}{\jmath}}=(1,1,1,1)$, with four coefficients $+1$, and there is one arithmetic. No second metric and no second arithmetic enter, and no convention of the corpus is available to reverse the sign.

**A second objection is that the corpus then has two masses.** The shell sits on $\mathbb{B}_{\Phi}$ and the observable on $\mathbb{B}_{\Psi}$, so it seems to have a geometric mass and an observable mass.

**The answer is that a level set is not a value.** The shell is a surface, and a surface has no sector until a representative is chosen; the mass is the number that labels the surface. $\tilde P_{\Phi}$ and $i\tilde P_{\Phi}$ are one element, so the surface and the spectrum are two descriptions of that one element. The number that labels both is $m$, and it is one number because $i\tilde P_{\Phi}$ is a multiplication by a unit.

**A third objection is that the boxed definition still mentions $c$.** If mass were an algebraic invariant, it would not need a constant.

**The answer is that the constant is a unit conversion and the invariant is the norm.** The algebraic invariant is $\langle\tilde P_{\Phi}\rangle_{\natural}$, of dimension momentum squared; $c^{2}$ carries it to mass squared. Writing $m^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}$ would identify a mass squared with a momentum squared inside a definition, and the two carry different units.

## Summary

**One definition.** Mass is the value $m^{2}c^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}$, taken on the material representative, with $m$ the non-negative root divided by $c$.

**One element, two representatives.** The $i$-multiple gives $\langle i\tilde P_{\Phi}\rangle_{\natural}=+m^{2}c^{2}$, and the difference of sign is the square of the central $i$ moved from the time coefficient to the spatial ones.

**No whole-algebra version, and none is missing.** A shell is a boundary, and on $\mathbb{B}$ the level sets of $N$ have codimension two and separate nothing; inside a sector they have codimension one and separate. An element off both sectors has no shell, hence no mass, which is not the same as a complex mass.

**The centre is not a sector assignment.** A real scalar is central and Hermitian, hence on the informational side; an imaginary scalar is central and anti-Hermitian, hence on the material side. "The mass is Hermitian" says the number is real. It does not define the mass, and "mass is defined on $\mathbb{B}_{\Psi}$" is a misstatement of it.

**Six readings, one value.** Shell value, mirror value, mass operator, modulus, density and massless limit. The operator reading contains the value as its central case; the modulus is the only reading that needs no sector and the only one that composes.

## Summary of Notation

| symbol | reading |
| --- | --- |
| $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | the quaternionic norm; complex on $\mathbb{B}$, real on each sector; written $N$ |
| $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$ | the norm as the determinant of the $2\times2$ image |
| $\tilde P_{\Phi}=i(E/c)e_t+\vec p_{\Phi}$ | the material four-momentum; $N(\tilde P_{\Phi})=-m^{2}c^{2}$ on shell |
| $i\tilde P_{\Phi}$ | its informational reading, $-p_te_t+i\vec p_{\Phi}$ with $p_t=E/c$; $N(i\tilde P_{\Phi})=+m^{2}c^{2}$ on shell |
| $m^{2}c^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}$ | the canonical definition of the mass |
| $m=\frac{1}{c}\sqrt{-\langle\tilde P_{\Phi}\rangle_{\natural}}$ | the mass as a number, positive root, unit of mass |
| $r=\lvert N\rvert^{1/2}$ | the modulus reading; defined on all of $\mathbb{B}$ and multiplicative |
| $\delta\big(N(\tilde Q_{\Phi})+m^{2}c^{2}\big)$ | the shell measure; needs $N$ real, hence a sector |
| $Z(\mathbb{B})=\mathbb{R}e_t\oplus\mathbb{R}ie_t$ | the centre; real part on the informational sector, imaginary part on the material sector |
| $\tilde m_{\mathrm{fld}}$ | the mass operator; a single mass is its central case $s\,e_t$ |
| $\rho_{\mathrm{mass}}=m\rho_{\mathrm{num}}$ | the mass density; a real central coefficient of a material current |

## Further Reading

- [The Null Four-Momentum: What the Cone Derives and What Must Be Added](../articles_physics/the-null-four-momentum.html), for the boxed definition $m^{2}c^{2}=-\langle\tilde P_{\Phi}\rangle_{\natural}$ and the massless shell as the material part of the zero-divisor set.
- [The N Norm: Mass, Angle and the Cone](../articles_physics/the-n-norm-mass-angle-and-the-cone.html), for the mass as the modulus and the level sets as shells.
- [The Four Forms and the Four Norms](../articles_physics/the-four-forms-and-the-four-norms.html), for the statement that the mass is the value of the spectral product on the sector.
- [The Null Cone: The Massless Boundary](../articles_physics/the-null-cone-the-massless-boundary.html), for the two representative values and the sentence that the sign is the representative's.
- [Four-Vectors and the Interval](../articles_physics/four-vectors-and-the-interval.html), for the imaginary spectrum on $\mathbb{B}_{\Phi}$ and the Hermitian projectors on $\mathbb{B}_{\Psi}$.
- [The Petiau System and the Quantisation of Mass in Biquaternionic Form](../articles_physics/reading-an-extra-component-the-gursey-default-the-reversion-test-and-the-prior-art-warning.html), for the mass as an operator and the degenerate single-mass case.
- [The Centre of the Biquaternion Algebra as the Classical Sector](../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html), for $Z(\mathbb{B})=\mathbb{R}e_t\oplus\mathbb{R}ie_t$ and the parameters as real multiples of $e_t$.
- [The Unit Metric in the Biquaternion Universe](../articles_physics/the-unit-metric-in-the-biquaternion-universe.html), for the one metric and the sign carried by the coordinate.
- [The Invariant Measure on the Mass Shell](../articles_physics/the-invariant-measure-on-the-mass-shell.html), for $\delta\big(N(\tilde Q_{\Phi})+m^{2}c^{2}\big)$.
- [Conformal Invariance and the Massless Limit in Biquaternionic Form](../articles_physics/conformal-invariance-and-the-massless-limit-in-biquaternionic-form.html), for the dilation that rescales the mass.
- [Canonical Quantization of the Biquaternion Proca Field](../articles_internal/archives/Charged-Proca/canonical-quantization-of-the-biquaternion-proca-field.html), for the massless limit as the return of the local symmetry.
- [The Euler and Continuity Equations in Biquaternionic Form](../articles_physics/the-euler-and-continuity-equations-in-biquaternionic-form.html), for the mass density as a coefficient.
- [Common Elements Conventions](../articles_physics/common-elements-conventions.html), for the $\tilde P_{\Phi}$ row and its informational reading.
