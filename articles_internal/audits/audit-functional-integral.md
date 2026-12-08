# __Audit: *The Functional Integral in Biquaternionic Form*, and Ten Items of the Referee__

*Status of this file.* **Review only. No article was modified.** Every number below was recomputed in a throwaway script outside the repository.

*The article.* `articles_physics/the-functional-integral-in-biquaternionic-form.md`, 302 lines.

*What the file is for.* It checks the referee's ten items against the article and against the corpus conventions, classifies each as a genuine defect or as wording, records four defects the referee did not raise, and ends with a patch list and a decision.

## Introduction

**The verdict.** The referee is right on all ten items. Nine are genuine defects. The tenth, the mass notation, is a defect of units rather than of algebra, and it is shared with two companion articles. The referee's central diagnosis is correct: the article defines a $\mathbb{B}$-valued field with four complex coefficients and then counts its determinant as if the field had two.

**The article's best result survives.** The sector orthogonality is correct. Checked exhaustively over the sixteen basis pairs, $\max\lvert2\,\mathrm{Re}\,\mathrm{Sc}(a^{*}Wb)\rvert=0$ with $a\in\mathbb{B}_{\Phi}$, $b\in\mathbb{B}_{\Psi}$ and $W$ central real. The one-line proof is available and the article's sixteen-element check is redundant beside it.

**The finite-dimensional verification is correct.** Every number stands.

| claim | recomputation | outcome |
| --- | --- | --- |
| $\det A_{\mathrm{cph}}=3.12$ | cofactor expansion of the $3\times3$ | $3.1199999$ |
| $Z_0=8.9165$ | $(2\pi)^{3/2}(\det A)^{-1/2}$ | $8.91646$ |
| $Z[J]=23.964$ | $Z_0\exp(\tfrac12J^{T}A^{-1}J)$, $J=(0.4,-0.7,1.1)$ | $23.96362$, $J^{T}A^{-1}J=1.97728$ |
| $W[J]-W[0]=J^{2}/(2a)$ | $a=1.7$, $J=0.9$ | $0.238235$ |
| sector cross terms vanish | all $16$ basis pairs, $2\,\mathrm{Re}\,\mathrm{Sc}(a^{*}Wb)$ | exactly $0$ |
| $\langle\tilde Q,\tilde Q_1\rangle$ is Hilbert–Schmidt | $2\,\mathrm{Re}\,\mathrm{Sc}(Q^{*}Q_1)$ against $\mathrm{Re}\,\mathrm{tr}(\mathsf M(Q)^{\dagger}\mathsf M(Q_1))$ | equal, $-0.700000$ both |

**Everything in the referee's list is confirmed, and six items are worse than stated.** They are collected below in the order of the article, not in the order of the referee's list, because the first one decides the rest.

## Defect 1. The Field's Dimension (referee 1)

**The article carries two incompatible counts and states the correct one only twice.**

The correct statements are the corpus's. In $\mathbb{B}\cong M_2(\mathbb{C})$ an element has **four complex coefficients, eight real**. Each sector is **four-real-dimensional** and is *not* a complex subspace: *The Two Sectors* states that multiplication by $i$ exchanges the sectors and that no nontrivial complex subspace lies inside one of them. The corpus fixes the contrast in *The Spin-Half Bispinor Spaces*: two complex components is the ideal, the Weyl spinor; four is the algebra, the Dirac spinor.

The article's correct statements, line 179 and the summary, say four complex, eight real, four real per sector.

The article's wrong statements say two complex, four times:

| line | text | what it should say |
| --- | --- | --- |
| 102 | "exactly the counting that a biquaternion field's two-complex-dimensional mode supplies" | eight real per mode |
| 108 | "a field valued in $\mathbb{B}$ has, at each mode, two complex components — the dimension of the spinor module $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^{2}$" | four complex. $\mathbb{C}^2$ is the ideal, not the algebra |
| 113 | "each mode contributes its two complex dimensions" | four complex, eight real |
| 177 | "since the module has two complex dimensions the free determinant is $\prod(\dots)^{2}$ and the prefactor is $\prod(\dots)^{-1}$" | $\prod(\dots)^{8}$, prefactor $\prod(\dots)^{-4}$ |
| 228 | "four complex coefficients, two per sector" | four real per sector |

**The determinant power is not a matter of convention here, it is arithmetic.** With the article's own exponent $-\tfrac12\langle\tilde\Xi,K\tilde\Xi\rangle$ and $K$ central, the exponent is $-K\sum_{a=1}^{8}x_a^{2}$ on the eight real coordinates. Then

$$
\int e^{-K\sum x_a^{2}}\prod_{a}dx_a=\Big(\frac{\pi}{K}\Big)^{4},
$$

so the prefactor per mode is $K^{-4}$, equivalently $(\det W)^{-1/2}$ with $\det$ on the eight real dimensions. Per sector it is $K^{-2}$, and the product of the two sectors is $K^{-4}$, which agrees with the factorisation. The article's $K^{-1}$ is short by $K^{-3}$.

**The article contradicts itself on this.** Line 245 states the formula with $(2\pi)^{N/2}(\det A_{\mathrm{cph}})^{-1/2}$ and "$N$ the real dimension of the module". That formula is right, and with $N=8$ it gives $K^{-4}$. Line 177 gives $K^{-1}$. One of the two must go.

**Repair.** Keep the $\mathbb{B}$-valued field. It is what the definition, the summary, and the corpus's Dirac spinor say. Delete the four "two complex" statements, state the count once at the definition, and put the determinant power at $K^{-4}$ per mode and $K^{-2}$ per sector.

## Defect 2. The Action and the Exponent (referee 2)

**The action is twice the quadratic form in the exponent.** Line 80 and line 264 define $S=\int\langle\tilde\Xi,W\tilde\Xi\rangle$, with the pairing $2\,\mathrm{Re}\,\mathrm{Sc}$. The Gaussian at line 110 weighs $\exp(-\tfrac12\langle\tilde\Xi,K\tilde\Xi\rangle)$. So the weight is $\exp(-S/2)$, not $\exp(-S)$. Line 120 half-admits it: "the classical action of the free field up to the factor $\tfrac12$".

**Both companions use the other convention.** *The Generating Functional* writes $W[\tilde J]=\tfrac12\langle\tilde J,W^{-1}\tilde J\rangle$ and $\Gamma=\tfrac12\langle\tilde\Xi,W\tilde\Xi\rangle$. *The Lagrangian and the Klein–Gordon Equation* fixes the action as $\int\mathrm{Sc}[(\partial\tilde\Xi)^{*}\partial\tilde\Xi-4\pi^{2}\nu_m^{2}\tilde\Xi^{*}\tilde\Xi]$, which is $\tfrac12\int\langle\tilde\Xi,(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi\rangle$ with the same real form.

**Repair.** $S[\tilde\Xi]=\tfrac12\int d^{4}r\,\langle\tilde\Xi,W_{\mathrm{kinetic}}\tilde\Xi\rangle=\int d^{4}r\,\mathrm{Sc}(\tilde\Xi^{*}W_{\mathrm{kinetic}}\tilde\Xi)$, at lines 56, 80, 264, 291. Then $\exp(-S)$ is the weight, the free scalar section's $\tfrac12$ is the same $\tfrac12$, and the statement "reproduces the classical action" loses its caveat.

**This also settles $A_{\mathrm{cph}}$.** In $-\tfrac12\langle\tilde\Xi,K\tilde\Xi\rangle$ the matrix is $2K$; in $-\tfrac12\langle\tilde\Xi,W\tilde\Xi\rangle$ with $S$ defined as above, the matrix is $W$. The boxed formula's $(\det W)^{-1/2}$ is then correct and $A_{\mathrm{cph}}=W_{\mathrm{kinetic}}$. Write that; $A_{\mathrm{cph}}$ is used at nine sites (36, 100, 102, 104, 117, 118, 120, 245, 274) and defined at none.

## Defect 3. $\mathrm{Sc}$ and $2\,\mathrm{Re}\,\mathrm{Sc}$ (referee 3), and Two $\natural$ for $^{*}$

**The referee asked for $\mathrm{Sc}$ to become $2\,\mathrm{Re}\,\mathrm{Sc}$. The real defect is worse: two displays use the quaternion conjugate $\natural$, not the star.** Line 243 writes the established action as $\int\mathrm{Sc}(\tilde\Xi^{\natural}W\tilde\Xi)$. Line 196 writes the Euclidean action as $\int\mathrm{Sc}(\tilde\Xi^{\natural}(-\Box_\Phi+m^{2})\tilde\Xi)$.

**The corpus settles the pairing, and says why.** *The Lagrangian and the Klein–Gordon Equation*: "the kinetic term of that action is the Hermitian bilinear $\mathrm{Sc}(\cdot^{*}\cdot)$, not the quaternionic bilinear $\mathrm{Sc}(\cdot^{\natural}\cdot)$; the second is complex and indefinite, and the difference is the first computation of the article", with $\mathrm{Sc}(A^{*}A)=\sum_{\imath}\lvert a_{\imath}\rvert^{2}$ and $\mathrm{Sc}(A^{\natural}A)=\sum_{\imath}a_{\imath}^{2}$.

**Computed on a random field** $\tilde\Xi=(1+2i,\,0.3-1.1i,\,-0.7+0.2i,\,1.4+0.5i)$, with central real $W=0.7$:

$$
\mathrm{Sc}(\tilde\Xi^{*}W\tilde\Xi)=6.328\quad(\text{real}),
\qquad
\mathrm{Sc}(\tilde\Xi^{\natural}W\tilde\Xi)=-1.372+3.122\,i .
$$

So the $\natural$ displays are complex, and line 198's "for the free theory $S_E\ge0$" is false as written. With $^{*}$ it is true: the Euclidean integrand is $K\sum\lvert Q_{\imath}\rvert^{2}$.

**Line 243 is self-contradictory in one sentence.** It says "the Hermitian form, read through the trace, is the scalar extraction" and then writes $\mathrm{Sc}(\tilde\Xi^{\natural}W\tilde\Xi)$.

**Repair.** Replace $\natural$ by $^{*}$ at lines 196, 243 and 244. No $\mathrm{Re}$ is then needed, because $\mathrm{Sc}(\tilde\Xi^{*}W\tilde\Xi)$ is real for central real $W$; the real part is what remains, and it is already real. If the author prefers the explicit real form, write $2\,\mathrm{Re}\,\mathrm{Sc}(\tilde\Xi^{*}W\tilde\Xi)$, consistently, and keep it at every site.

## Defect 4. The Gaussian Formulae (referee 4), and a Factor Two the Referee Did Not See

**The complex display is wrong by a factor two in the source exponent, not only in the free energy.** Line 99 gives

$$
\int d^{n}\xi\,\exp(-\tfrac12\xi^{\dagger}K\xi+J^{\dagger}\xi+\xi^{\dagger}J)
=\frac{(2\pi)^{n}}{\det A}\exp(J^{\dagger}A^{-1}J).
$$

**Checked numerically**, $n=1$, $k=1.2$, $J=0.5$, by quadrature on a $4000^{2}$ grid: the integral is $7.94245$. The right-hand side with $\exp(2J^{\dagger}K^{-1}J)$ is $7.94245$. The display's $\exp(J^{\dagger}K^{-1}J)$ is $6.44877$. The factor $\tfrac12$ in the exponent doubles the source term; it does not leave it alone.

**So the three statements must be separated.**

$$
\int d^{n}\xi\,e^{-\xi^{\dagger}K\xi+J^{\dagger}\xi+\xi^{\dagger}J}=\frac{(2\pi)^{n}}{\det K}e^{J^{\dagger}K^{-1}J},
\qquad W-W_0=J^{\dagger}K^{-1}J ,
$$

$$
\int d^{n}x\,e^{-\frac12 x^{T}Kx+J^{T}x}=(2\pi)^{n/2}(\det K)^{-1/2}e^{\frac12J^{T}K^{-1}J},
\qquad W-W_0=\tfrac12J^{T}K^{-1}J .
$$

**The biquaternion field takes the real form**, because its quadratic form is built from a real pairing. So $\tfrac12$ is right for the biquaternion Gaussian and for lines 111, 245 and 294. Lines 99-105 carry the complex display with a real-field free energy, and that is the mixing the referee names.

**Repair.** Print the two formulas apart, with their own free energies, and say in one clause that the biquaternion integral is the real one. Keep $\tfrac12$ in the biquaternion box.

## Defect 5. The Measure (referee 5), and a Duplicated Index

**The measure displays one differential per complex coefficient.** Line 224 writes $\prod_{x}\prod_{\imath}d\Xi_{\imath}(x)$ with $\Xi_{\imath}$ complex. The regulated measure on a complex coefficient is two real differentials:

$$
\mathcal{D}\tilde\Xi=\prod_{x}\prod_{\imath}d(\mathrm{Re}\,\Xi_{\imath})\,d(\mathrm{Im}\,\Xi_{\imath})
=\prod_{x}\prod_{\imath}d\Xi_{\imath}\,d\Xi_{\imath}^{*} .
$$

**The mode-space product has a duplicated index.** Line 226 writes $\prod_{\imath\in\{x,y,z\}}\prod_{\imath\in\{t,x,y,z\}}d\Xi_{\imath}(k)$: the same letter $\imath$ is bound twice in nested products, and the first product is not over modes. It should be $\prod_{k}\prod_{\imath}$.

**Repair.** Both, and one clause that the number of real differentials is eight per site, four per sector.

## Defect 6. The Fermionic Sign (referee 6), and Three Corrupted Matrices

**The sign is wrong against the corpus.** Line 234 writes $\exp(+\tilde\Xi^{\dagger}iR\,\mathcal{F}\tilde\Xi)=\det\mathcal{F}$. *The Fermionic Path Integral* boxes the convention $\int\prod d\tilde\Xi^{\dagger}d\tilde\Xi\,\exp(-\tilde\Xi^{\dagger}M\tilde\Xi)=\det M$, verified there for a general complex $2\times2$ matrix. With the plus sign the result is $\det(-iR\mathcal{F})$, which is $\det\mathcal{F}$ only after the constant is restored. Since $R$ is an involution, the clean repair is to write the minus sign and keep $\det\mathcal{F}$.

**Three matrices are corrupted.** Lines 117, 236 and 298 separate rows with one backslash followed by a space instead of `\\`. This is the fault class of `audit-damaged-formulas.md`: "a matrix whose rows are separated by one backslash parses without complaint and renders as one row". The $3\times3$ $A_{\mathrm{cph}}$ published in the verification, and both copies of $\mathcal{F}$, currently render as a single row. The verification's numbers are right; its display of the matrix is not.

**Repair.** `\\` in all three, and a row-count check before the article is declared final.

## Defect 7. Causal Completeness (referee 7)

**The equivalence is not true, and the article leans on it twice.** Line 208: "equivalently, when the boundary data on $\partial O$ determine the field throughout the region". Line 210: "Because $O_{\mathrm{cc}}=O$, the boundary data propagate to a definite interior configuration".

**The first is a property of the causal complement; the second is a property of the field equation.** $O_{\mathrm{cc}}=O$ says nothing about a well-posed Cauchy or characteristic problem. Determinism needs global hyperbolicity and a Cauchy surface, or a characteristic initial value problem on the null boundary. A double cone and a wedge are both causally complete and both globally hyperbolic, so the two coincide in the article's two examples; they do not coincide in general.

**It also crosses the article's own boundary.** The article's thesis is that the algebra supplies the interval and microcausality, while the region, the measure and the net are transcribed. Determinism from boundary data is a statement about the dynamics, so it is transcribed too, and the article should not present it as a consequence of $O_{\mathrm{cc}}=O$.

**Repair.** Replace "equivalently" by "in the two examples here, which are also globally hyperbolic, the boundary data fix the field"; and change line 210 to "the composition law is the path-integral statement, and it presupposes that the field equation has a well-posed boundary-value problem on $O$."

## Defect 8. Units (referee 8)

**Three mass symbols stand within four lines.** Line 160 uses $m^{2}$; line 163 uses $4\pi^{2}\nu_{\mathrm{eu}}^{2}+m^{2}$ and then $m^{2}c^{2}$; line 113 and line 293 use $m^{2}c^{2}$; the operator everywhere else uses $4\pi^{2}\nu_m^{2}$.

**With the corpus's units they are not the same number.** The corpus measures length in $r'_t=ct$ and fixes $\nu_m=mc$, so $4\pi^{2}\nu_m^{2}=(mc/\frac{1}{2\pi})^{2}$ has dimensions of inverse length squared, and $m^{2}$ does not, unless $\frac{1}{2\pi}=c=1$. The article declares $\nu_m=mc$ at line 91 and never declares natural units.

**Repair.** Write $4\pi^{2}\nu_m^{2}$ in the Lorentzian displays and $4\pi^{2}\nu_{\mathrm{eu}}^{2}$ in the Euclidean ones, and drop $m^{2}$ and $m^{2}c^{2}$. If natural units are wanted, say so once; the corpus does not.

**The same slip is in *The Functional Determinant*, whose one-loop display uses $m^{2}c^{2}$ beside $\tilde P_\Phi\tilde P_\Phi^{\natural}$.** One decision covers both.

## Defect 9. Notation (referee 9 and 10)

**Two symbols carry four definitions in one article.**

| site | definition | corpus |
| --- | --- | --- |
| 22, 288 | $\langle\tilde Q,\tilde Q_1\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_1)$ | $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, *Product and Form Conventions* |
| 78 | $\langle\tilde Q,\tilde Q_1\rangle_{*}=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_1)$ | $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ |
| 300 | $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | agrees with the corpus |
| 300 | $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | agrees with the corpus, and contradicts 288 |

**So the table contradicts itself**: row 288 and row 300 define the same glyph differently, and the two differ by the factor $2$ and by a real part. The corpus has one convention for each of the four brackets, and the article's line 22 and line 78 both depart from it. Note also that the corpus's Hermitian form puts the star on the second slot, and the article's real form puts it on the first; they agree in value only by cyclicity plus the real part.

**The word "plain" is used for the wrong object, twice.** Line 56 and line 87: "The plain form, read as the plain pairing, is what makes the exponent a number". The corpus's plain pairing is $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, which is complex; it is exactly what does *not* produce a real action. The operation the article means is the Hermitian pairing, $2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_1)$.

**Repair.** One subscript for the real form, used everywhere, for example $\langle\cdot,\cdot\rangle_{\mathbb{R}}$, defined once as $2\,\mathrm{Re}\,\mathrm{Sc}(\tilde\Xi^{*}\cdot)$; the plain bracket left to the corpus's meaning; and "the real part of the Hermitian pairing" in place of "the plain form" at 56, 87 and 20. Add $A_{\mathrm{cph}}$ to the table, or replace it by $W_{\mathrm{kinetic}}$ everywhere.

## Four Further Defects

**A. Line 244 states a false vanishing.** "For a central kinetic operator the cross terms $\mathrm{Sc}(\tilde\Xi^{\natural}_-\tilde\Xi_{+})$ vanish identically over the sector bases." They do not. On the basis pair $\tilde\Xi_-=ie_t$, $\tilde\Xi_+=e_t$ the value is $iW$, and the maximum over the sixteen pairs is $0.7i$ in the check above. Only the real part vanishes, which is what the summary at line 268 says. The sentence must read "$2\,\mathrm{Re}\,\mathrm{Sc}(\tilde\Xi^{*}_-\tilde\Xi_{+})$ vanishes", and then line 268's "leftover complex cross part is purely imaginary" is the same statement made once.

**B. "And central", line 268.** A complex scalar part is central in $\mathbb{B}$ by definition, so the clause adds nothing to the real-part argument, and it is the only clause in the article that suggests a nonzero cross term survives. Drop it, or say "purely imaginary, and therefore absent from the real action".

**C. The propagator display has no transform.** Line 171 writes $\langle\xi(x)\xi(y)\rangle=1/(4\pi^{2}\nu_{\mathrm{eu}}^{2}+m^{2})$. The left side depends on $x-y$; the right side is a momentum-space kernel. It should be the Fourier integral with the $i\epsilon$ in the Lorentzian continuation, as the referee says.

**D. Line 113's reason for the sign immunity.** "A sign that leaves the determinant unchanged on the two-complex-dimensional module." A sign flip leaves a determinant unchanged on any module of even dimension, real or complex. The clause is right and its reason is wrong; delete the reason.

## Where the Referee Is Right Without Qualification

- **The three established contributions are correctly separated** from the transcribed ones, and the gap sentence is honest. Nothing to change.
- **The path-integral versus functional-integral distinction** is correct, including the third kind, the boundary-value functional, and its restricted probability reading.
- **The sector-factorization statement is correct** and is the article's algebraic result. The proof can be shortened to one line: for $a\in\mathbb{B}_{\Phi}$ and $b\in\mathbb{B}_{\Psi}$, $(ab)^{*}=b^{*}a^{*}=-ba$, so $\mathrm{Sc}(ab)=-\overline{\mathrm{Sc}(ab)}$ is purely imaginary and its real part vanishes.
- **The Euclidean rotation section** is correct and consistent with *Interpretation of the Wick Rotation*.

## Conceptual Remarks, Not Defects

**The factorisation is weaker than its framing.** Once the action is the real form, the quadratic form is diagonal in the eight real coefficients, and the sectors are an orthogonal decomposition of $\mathbb{R}^{8}$ preserved by $W$. Block diagonality then holds for *any* orthogonal decomposition that $W$ preserves; the algebra's content is that $W$ is central, so it is scalar on every sector. The article's contrast with the non-central Dirac mass is the part that carries content, and it deserves the emphasis the referee asks for.

**The sectors are not independent fields, and the article says so.** Line 179 is right: $\mathbb{B}_{\Phi}=i\mathbb{B}_{\Psi}$, so $Z_0=Z_-Z_+$ is a change of variables in one integral, not a product over two fields. One clause at the boxed factorisation would prevent the misreading that the biquaternion scalar is two complex scalars.

**The Lorentzian sign.** With $W=\Box_\Phi-4\pi^{2}\nu_m^{2}$ and the Hermitian pairing, $\int\mathrm{Sc}(\tilde\Xi^{*}W\tilde\Xi)$ is minus the action of *The Lagrangian and the Klein–Gordon Equation*. The equation of motion is the same and the Euclidean weight is positive, so nothing breaks; but a reader comparing the two articles sees opposite overall signs, and one clause should say which sign convention the phase $\exp(i\theta_{\mathrm{act}})$ uses.

## What Propagates Beyond This Article

**Three items cannot be settled inside this article alone.**

1. **The determinant power.** The companion *The Functional Determinant* fixes $\det(\kappa e_t)|_{\text{module}}=\kappa^{2}$, $\Gamma_1=\tfrac12\sum\log(\tilde P_\Phi\tilde P_\Phi^{\natural}+m^{2}c^{2})^{2}=\sum\log(\dots)$, and a prefactor $\kappa^{-1}$. Those three are consistent with a module of **one** complex dimension. If the module is $\mathbb{C}^{2}$ (the ideal, four real), the prefactor is $\kappa^{-2}$ and $\Gamma_1=2\sum\log$. If the field is the algebra (eight real), it is $\kappa^{-4}$ and $4\sum\log$. The article under review follows the companion at $\kappa^{-1}$ and states the eight-real count at line 179. One of the two articles must move; the choice is the author's, and it changes no physics, only the normalisation of $Z_0$.

2. **The complex Gaussian at line 99** is used by *The Generating Functional* and *The Schwinger–Dyson Equations* through the same $A_{\mathrm{cph}}$. If it is corrected here, the same correction is due there, and $A_{\mathrm{cph}}$ should be defined once, in one article, and cited.

3. **The mass symbol.** See Defect 8.

## Strategy

| # | site | change | priority |
| --- | --- | --- | --- |
| 1 | 102, 108, 113, 177, 228 | one count: four complex, eight real, four real per sector; delete "two complex" and the spinor-module identification of the field | **required** |
| 2 | 56, 80, 264, 291 | $S=\tfrac12\int\langle\tilde\Xi,W\tilde\Xi\rangle=\int\mathrm{Sc}(\tilde\Xi^{*}W\tilde\Xi)$ | **required** |
| 3 | 196, 243, 244 | $\natural\mapsto{}^{*}$; then no $\mathrm{Re}$ is needed | **required** |
| 4 | 177, 245, 293 | determinant power $K^{-4}$ per mode, $K^{-2}$ per sector; make line 177 agree with line 245 | **required** |
| 5 | 99-106 | print the complex and the real Gaussian apart, with $J^{\dagger}K^{-1}J$ and $\tfrac12J^{T}K^{-1}J$ | **required** |
| 6 | 117, 236, 298 | `\\` for the row separators; row-count check | **required** |
| 7 | 234 | minus sign in the Grassmann exponent | **required** |
| 8 | 224-226 | two real differentials per complex coefficient; $\prod_{k}\prod_{\imath}$ | **required** |
| 9 | 208, 210 | "equivalently" out; determinism is a property of the field equation, not of $O_{\mathrm{cc}}=O$ | **required** |
| 10 | 244 | real part vanishes, not the complex value | **required** |
| 11 | 22, 78, 288, 300 | one subscript for the real form; leave the corpus's plain bracket alone | **required** |
| 12 | 56, 87, 20 | "the real part of the Hermitian pairing", not "the plain form" | advised |
| 13 | 160-163, 113, 293 | $4\pi^{2}\nu_m^{2}$ or $4\pi^{2}\nu_{\mathrm{eu}}^{2}$ everywhere; declare units once or not at all | advised |
| 14 | 171 | the Fourier integral and the $i\epsilon$ | advised |
| 15 | 68, 71, 134 | $\tilde\Xi_-\in\mathbb{B}_{\Phi}$, $\tilde\Xi_+\in\mathbb{B}_{\Psi}$ | advised |
| 16 | 113 | drop the "two-complex-dimensional" reason for the sign immunity | cosmetic |
| 17 | 268 | drop "and central" | cosmetic |

**Items 1 to 11 are corrections.** Items 1, 3, 4 and 6 change a displayed formula. Items 2 and 5 change a normalisation. No numerical check in the article changes; the verification's numbers (3.12, 8.9165, 23.964, 0.23824) are right as printed, and only the display of $A_{\mathrm{cph}}$ around them is damaged.

## Applied

The fixes were applied on the author's instruction. The decisions, and what they touched beyond this article:

1. **One count: the algebra.** The field is $\mathbb{B}$-valued — four complex coefficients, eight real, four per sector. The minimal left ideal $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^{2}$ is named as the chiral half and explicitly not the field. The per-mode prefactor is therefore $\kappa^{-4}$ for the field and $\kappa^{-2}$ per sector, and $\Gamma_1=4\sum_{\mathrm{modes}}\log\kappa$.
2. **The determinant companion moved with it.** *The Functional Determinant* was patched: $\det|_{\text{ideal}}=\kappa^{2}$, $\det|_{\mathbb{B}}=\kappa^{4}$; the Gaussian power is $\kappa^{-4}$; $\Gamma_1=\tfrac12\sum\log(\kappa^{8})=4\sum\log\kappa$; the mode product carries the exponent $8$; the Grassmann exponent carries its minus sign; the corrupted matrix rows are repaired. Its earlier hybrid — a complex determinant $\kappa^{2}$ raised to the real-field power $-\tfrac12$ — gave the count of one complex dimension, which is why the three of its numbers disagreed.
3. **The trace on the fibre.** *The Generating Functional* said the trace in $\mathrm{Tr}\log$ is the $2\times2$ image trace $2\,\mathrm{Sc}$ on a two-complex-dimensional fibre. It now reads four complex dimensions and $4\,\mathrm{Sc}$, the ideal's $2\,\mathrm{Sc}$ doubled, and its $A_{\mathrm{cph}}$ is defined at first use. A corrupted matrix row there is repaired as well.
4. **Units: no $\frac{1}{2\pi}$, no natural units.** Every mass term in this article is $4\pi^{2}\nu_m^{2}$, with $\nu_m=mc$; the Euclidean mode value is $4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_m^{2})$. The same sweep was made in *The Generating Functional* (its source kernel, its mass-shell operator $\mathcal{M}$, and its tree potential). Note what the rule does and does not forbid: $m^{2}c^{2}$ is not itself a violation — it is the mass in explicit $h$ and $c$ — but it may not stand in one display beside $4\pi^{2}\nu_m^{2}$ without the bridge $m^{2}c^{2}=h^{2}\nu_m^{2}$. About a hundred articles still contain $m^{2}c^{2}$; most are unproblematic for that reason, and the mixed displays among them (the *Renormalization Group*, the *Dirac Equation*, the *Conformal Anomaly*) are a separate sweep.
5. **Signs and rows.** The action is $\tfrac12\langle\cdot,\cdot\rangle_{\mathbb{R}}=\mathrm{Sc}(\tilde\Xi^{*}W\tilde\Xi)$ throughout; the real form carries the subscript $\mathbb{R}$; the sector projections are $\tilde\Xi_\mp=\tfrac12(\tilde\Xi\mp\tilde\Xi^{\flat})$ with $\tilde\Xi_-\in\mathbb{B}_\Phi$ (they were transposed); the Euclidean action and the established list use ${}^{*}$; the measure carries two real differentials; the three matrices have proper row separators; the Grassmann exponent is negative; causal completeness no longer claims to be equivalent to determinism.

**Checked after the patch.** The $\mathrm{Sc}$-identity and the vanishing of the sixteen cross terms were re-verified numerically, and the numbers $3.12$, $8.9165$, $23.964$, $0.23824$ and the generating-functional values $0.322647$, $0.58533264$ were recomputed and stand. Every display delimiter and every matrix row was checked mechanically.

**Not changed.** The complex Gaussian of *The Schwinger–Dyson Equations* and the $m^{2}c^{2}$ convention of the wider corpus are left as they were, for a separate sweep.

## The Functional Determinant, Second Referee Pass

The referee report on *The Functional Determinant* rehearsed the same module-dimension objection, plus five smaller ones. What was done:

| # | item | resolution |
| --- | --- | --- |
| 1 | module dimension and Gaussian convention | one count throughout: ideal $\kappa^{2}$ (two complex), fibre $\kappa^{4}$ (four complex), real determinant $\kappa^{8}$, Gaussian power $\kappa^{-4}$; both routes shown to agree, $(\det_\mathbb{R})^{-1/2}=\lvert\det_\mathbb{C}\rvert^{-1}$ |
| 2 | Grassmann sign | minus sign in the exponent, and the standard convention quoted beside it |
| 3 | null cone vs light cone | qualified: the full zero-divisor cone is six-real-dimensional, the light cone is its material-sector section |
| 4 | $m^{2}$ vs $m^{2}c^{2}$ | the Dirac operator now reads $\mathcal{F}=\tilde\nabla_\Phi+2\pi\nu_m$ with $\nu_m=mc$; no bare $m$ |
| 5 | eta invariant factor | convention stated: $\digamma_{\mathrm{fac}}=\zeta_{\mathcal F}(0)$ with signed zeta, $\det\mathcal F=\lvert\det\mathcal F\rvert e^{i\pi\eta/2}$ |
| 6 | Ray–Singer scope | restricted to the de Rham complex, alternating product, with the wider analytic-torsion reading named |
| 7 | anomaly coefficient | $a_{2}$ in $d=4$ identified as the $C^{2}$, $E$, $\Box R$ combination |

**One arithmetic error found in the cross-checks.** Both articles said the free biquaternion scalar's one-loop free energy is "four times that of a real scalar and twice that of a complex one". The count is eight real components, so $\Gamma_1=4\log\kappa$ per mode against a real scalar's $\tfrac12\log\kappa$: the ratios are eight and four. Corrected in both articles.

**Also corrected in the determinant article.** Strictly, the Ray–Singer torsion is the alternating product over a de Rham complex, not the quotient of two Laplacians. The ratio sentence now says so, and the accompanying sentence now records that the fibre's dimension *cancels* in the ratio, which is why the scheme-independent content does not depend on the count. The notation table identifies $\mathcal{F}_R,\mathcal{F}_L$ as the derivative blocks $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$.

## The Renormalization Group, Referee Pass

The referee raised two blocking presentation defects and six minor ones. All were fixed in `the-renormalization-group-in-biquaternionic-form.md`.

| # | item | resolution |
| --- | --- | --- |
| 1 | $r'_t$ used for the RG time $\log(k/\Lambda)$, colliding with the corpus's time coordinate | RG time is now $\ell=\log(\Lambda/k)$ with $k\partial_k=-\partial_\ell$; the display uses the standard $k\partial_k$ form and never introduces an RG-time derivative |
| 2 | Wetterich equation written with $\mathrm{Sc}$ and no $\tfrac12$ | now $k\partial_k\Gamma_{\imath}=\tfrac12\,\mathrm{STr}[(\Gamma_{\imath}^{(2)}+R_{\imath})^{-1}k\partial_k R_{\imath}]$, and the text states that the $\tfrac12$ and the supertrace sign are standard, not algebraic |
| 3 | "doubled scalar part is a functional trace" | replaced: $\mathrm{STr}$ is the mode trace; $2\,\mathrm{Sc}$ is the trace over *one* minimal left ideal; $4\,\mathrm{Sc}$ is the complex trace over the fibre |

**A defect the referee did not list, found while fixing 1.** The article carried two opposite sign conventions for the flow parameter: $r'_t=\log(k/\Lambda)$ (UV-increasing) in the equation, and $\ell=\log(\Lambda_0/\Lambda)$ (IR-increasing) in the derivation of the quartic beta function. The two cannot both hold. Unified on $\ell=\log(\Lambda/k)$, IR-increasing, which is the convention the sign derivation already needed: $\delta\ell=\log b>0$, $\mu\,d/d\mu=k\,d/dk=-\partial_\ell$, and $d\varpi_{\mathrm{cpl}}/d\ell=-3\varpi_{\mathrm{cpl}}^{2}/(16\pi^2)$ gives $\beta=+3\varpi_{\mathrm{cpl}}^{2}/(16\pi^2)$. The Landau-pole location was checked to remain consistent under the unified convention.

**Also fixed.** Mandelstam $r'_t\to t$ in the $s,t,u$ channel list (the same symbol was doing third duty). Bare $m^{2}$ in the bubble replaced by $m_0^{2}\equiv4\pi^{2}\nu_m^{2}$, $\nu_m=mc$, with a notation-table row, per the no-bare-$m^{2}$ convention. The norm display now carries the reminder that plus signs come from squaring, not from positivity, and that the physical norm is $-E^{2}/c^{2}+\vec p^{\,2}$. The $N_f$ sign change is stated as "between $N_f=16$ and $N_f=17$", with $33/2$ named as the zero of the linear formula rather than a flavour number. The sector-triviality claim now carries its one-line proof ($\beta_i e_t\in\mathbb{R}e_t$ commutes with $P_\pm$). $k_{\mathrm{eu},0}=2\pi\nu_{\mathrm{eu},0}$ is defined once and used consistently; the definition is noted in the intro bullet and the table. The open question on a medium-dependent $c$ now records that the computations assume $c$ constant.
