# __Non Relativistic Approximation of Quantum Theory as a Particular Case of the SMEFT Lagrangian: The Tower That Grows, and the Deletion That Loses Nothing__

----> <a href="../articles_physics_simplified/non-relativistic-approximation-of-quantum-theory-as-a-particular-case-of-the-smeft-lagrangian-the-tower-that-grows-and-the-deletion-that-loses-nothing_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** This category is Case $4$ of the section *The Particular Cases and Approximations*: the velocity coordinate is cut and the loop coordinate is kept. The result is non-relativistic quantum theory — the Schrödinger equation, spin, and the whole apparatus of quantum information — and, for the electromagnetic sector, non-relativistic QED: electrons, photons and nuclei, with the positron **integrated out rather than dropped**, so that its content reappears inside matched coefficients.

**The answer.**

$$
\boxed{\;
\begin{aligned}
&\text{rows: } \text{a tower, not a subset} &&\text{higher-dimension operators, generated}\\
&\text{parameters: } \text{unchanged} &&\text{every new coefficient is matched, not free}\\
&\text{error: } e^{-2mr} &&\text{smaller than the expansion parameter}\\
&\frac{h}{2\pi}\colon\ \text{an axiom} &&[r_j,p_k]=i\frac{h}{2\pi}\,\delta_{jk}
\end{aligned}
\;}
$$

**Why this case is not the previous one, though both cut the velocity.** [Classical Non-Relativistic](classical-non-relativistic-planck-first-then-velocity.html) cuts the same coordinate and reaches a spin–orbit coefficient that is a **classical kinematic fact**, one half of the naive value. **Here the coefficient that multiplies the magnetic moment is $1+\alpha/\pi+\cdots$**, and the Lamb shift is a loop that survives the velocity cut. **Same coordinate, different order, different theory** — and this article's subject is what that difference does to the ledger.

**The three findings that make this corner unlike the other three quadrants.**

**First, it is the only corner whose operator count grows.** Case $2$ cut the loop and no row moved; Case $3$ cut both and generated one term. **Here the expansion generates an entire tower** — $\mathbf D^2/2m$, $\mathbf D^4/8m^3$, $c_F\,\boldsymbol\sigma\cdot\mathbf B/m$, $c_D\nabla\cdot\mathbf E/m^2$, and on — and every coefficient in it is **fixed by matching rather than chosen.** So the rows go up and the parameters do not, which inverts the section's pattern.

**Second, it is the only corner where a deleted field's physics survives as a number.** In Case $2$ the deleted loop left a zero: $a_e=0$. In Case $3$ the deleted pair left an exponential tail. **Here the pair is integrated out at the scale $2m$ and its whole content is compressed into $c_F$.** Deletion in this corner is **compression, not loss**, and that is the sharpest thing to say about it.

**Third, its error is smaller than its expansion parameter.** The discipline requires an error bar, and the section's corners all pay a power of their small parameter. **This one pays an exponential**, because it deletes a *field heavier than the inverse distance of interest* and not merely a coordinate. $e^{-2mr}$ at the Bohr radius is $e^{-2/\alpha}\approx e^{-274}$. **The corner is therefore the most accurate one in physics, and it is the lattice's single exception to its own error rule.**

**What the article does.** It fixes the quadrant and separates corner from category (§*The Corner and the Category*). It states why one cut here is the other half of a pair (§*One Cut, and the Other Half of It*). It gives the ledger and the tower (§*The Ledger That Goes Up*). It states the compression thesis (§*Deletion Is Not Loss*). It explains the exponential, and the discipline's exception (§*The Error Smaller Than Its Parameter*). It names the fourth failure mode of an error budget, the one no other corner exhibits (§*The Fourth Failure Mode*). It gives the status of $\frac{h}{2\pi}$ here, which is unique (§*$\frac{h}{2\pi}$ as an Axiom*). It says what the category cannot do (§*What the Category Cannot Do*). And it places the corners inside it (§*The Corners Inside It*).

## The Corner and the Category

**The four quadrants of the $(h,\,v/c)$ plane.**

| | $h$ kept | $h\to0$ |
|---|---|---|
| $v/c$ kept | *Relativistic Quantum Theory*, Case $1$ | *Relativistic Non Quantum Approximation*, Case $2$ |
| $v/c\to0$ | **this category**, Case $4$ | *Non Relativistic Non Quantum Approximation*, Case $3$ |

**Two checks, and the first is the one a reader is likely to get wrong.**

*The column.* The loop is present, and its presence is measurable in three places: the Lamb shift at $1057.845\ \mathrm{MHz}$, the hyperfine splitting at $1420.405751\ \mathrm{MHz}$, and the anomalous moment to twelve digits, $a_e=1.15965218059(13)\times10^{-3}$. **A corner without the loop cannot produce any of the three** — Case $3$ produces none of them, and its fine structure is off by exactly the $\alpha/2\pi$ that this corner's $c_F$ carries.

*The row.* No article here uses $\Box_\Phi$. The kinetic operator is $\mathbf D^2/2m$ plus corrections, the field equation for the spin-$0$ sector is the Schrödinger equation, and time is a parameter rather than a coordinate on the cone.

**The corner and the category differ by scope, as in every quadrant, and the difference is largest here.** [Quantum Non-Relativistic](quantum-non-relativistic-velocity-alone-and-the-terms-that-survive.html) states Case $4$ for **the fermion row and the Maxwell row** and stops: that is NRQED, an effective theory of electrons, photons and nuclei. **This category is far larger than that** — spin $1$ with the generalised Bloch ball and the qutrit obstruction, spin $\tfrac12$ with Stern–Gerlach, resonance, Zeeman and Stark, geometric phases, Majorana, spin squeezing, angular-momentum addition and the Wigner–Eckart theorem, spin $0$ with the Schrödinger equation and its standard solved problems, and an information block on entropy, POVMs, contextuality, Bell, discord, no-cloning, decoherence, channels, gates and error correction.

**That scope is a consequence of the quadrant and not an accident of editorial history.** Quantum information is a **non-relativistic** subject: no protocol needs the antiparticle, and none needs a loop. **So the quadrant that keeps $\frac{h}{2\pi}$ and cuts $v/c$ is exactly the quadrant in which the information-theoretic content of the corpus lives**, and a category containing Bell, CHSH and no-cloning is the natural occupant of that quadrant rather than a departure from it.

## One Cut, and the Other Half of It

**The velocity cut acts on the fermion row and produces a two-component field; the antiparticle does not vanish, it is integrated out.**

$$
\bar{\tilde\Xi}\bigl(i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}D_{\mu}-m\bigr)\tilde\Xi
\;\xrightarrow{\ v/c\to0\ }\;
\tilde\Xi^\dagger\Bigl(iD_0+\frac{\mathbf D^{2}}{2m}+\frac{\mathbf D^{4}}{8m^{3}}
+c_F\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B
+c_D\frac{e}{8m^{2}}\nabla\cdot\mathbf E\Bigr)\tilde\Xi
$$

**with $D_0=\partial_0+ieA_0$ and $\mathbf D=\nabla-ie\mathbf A$.** The field row passes untouched, **because Maxwell's density is already velocity-free** — which is why the electromagnetic corner keeps its radiation while the matter corner loses its pairs.

**Three routes reach the same operator list, and they must agree.**

| Route | What it does |
|---|---|
| Foldy–Wouthuysen | block-diagonalises the Dirac Hamiltonian in powers of $1/m$ |
| elimination | solves for the small component, whose energy cost is $2m$, and substitutes |
| matching | writes every allowed operator and fixes its coefficient against full QED |

**The third route is the one that makes the corner predictive beyond its leading terms**, because it *produces* $c_F$ rather than assuming it. **And the second route is where the pair goes**: the small component is heavy, so removing it is an integration at $2m$, and the price is a set of contact terms. **The corner therefore does not delete the positron by fiat; it pays for the deletion with a tower of coefficients.**

**One consequence the section's discipline requires be stated.** "Deleting a field" and "deleting a coordinate" are different operations with different price structures, and the corner's accuracy follows from which one was done. **Here the deletion is of a field at a scale far above the physics of interest, and that is why the price is exponential** — the next section's subject.

## The Ledger That Goes Up

**This is the article's central result and it is the section's only ledger of its kind.**

| Case | Move | Rows | Parameters |
|---|---|---|---|
| $1$ | nothing cut | $49\to5$ (one carrier at a time) | $19\to4$ |
| $2$ | loop cut | $49\to49$ | $19\to19$ |
| $3$ | both cut, ordered | $49\to49$, **one term generated** | $19\to19$ |
| **$4$** | **velocity cut** | **rows generated: an infinite tower** | **$19\to19$, and no coefficient is free** |

**The fourth row's two entries do not move together, and that is the point.** A reader who has absorbed the section's pattern expects rows and parameters to move together — de-gauging takes $49$ to $29$ and $19$ to $10$; the restriction takes $49$ to $5$ and $19$ to $4$. **Case $4$ breaks the pattern by growing rows while adding no parameter**, and the mechanism is matching.

**What matching does, in one sentence.** Every operator allowed by Hermiticity, rotational invariance, parity, charge conjugation and the residual $\mathrm U(1)$ is written down with an arbitrary coefficient; **the coefficients are then fixed by requiring the corner and full QED to agree on one observable each.** So the tower's entries are **determined functions of $\alpha$ and $\log(m/\mu)$**, not independent numbers.

**The consequence is the sharpest form of the corner's honesty.** The tower is not a list of new physics with new knobs; **it is a faithful compression of the physics that was cut**, ordered by the power of $v/c$ at which it acts. **A reader counting parameters finds nineteen; a reader counting operators finds infinitely many.** Both counts are correct, and their disagreement is what an effective field theory *is*.

**And the tower terminates in practice, which is the section's own truncation rule applied here.** The expansion is in $v/c$ and in $1/m$, so the tower is ordered and a finite prefix is a calculation with a stated remainder. **The corner is therefore not an infinite-parameter theory in use; it is an ordered series whose every term is computable and whose every coefficient is known.**

## Deletion Is Not Loss

**Four corners delete something, and only one of them keeps what it deleted.**

| Case | What is deleted | What remains of it |
|---|---|---|
| $2$ | the loop sum | **nothing**: $a_e=0$, constant couplings, no $h\to\gamma\gamma$ |
| $3$ | the pair, the dynamical $\mathbf B$ | **an exponential tail**, $e^{-2mr}$, and a coefficient $1/2m^{2}c^{2}$ recording the removed relativity |
| **$4$** | **the pair, as an external state** | **its whole content, in $c_F$, $c_D$ and the rest** |

**The third row is the thesis, and the corner article states it in one line**: *$c_F=1+\frac{\alpha}{\pi}+\cdots$ is where the antiparticle went.* **It is not absent from the corner — it is inside a coefficient.**

**This is what distinguishes a corner from a truncation**, and the distinction is the section's own. A **truncation** drops terms and pays a remainder. **An effective theory integrates out a scale and pays with coefficients**, so that no information about the deleted physics is lost at the order computed. **Case $2$ is a truncation and its refusals are permanent; Case $4$ is an integration and its refusals are boundaries** — the physics above $2m_e$ is not wrong here, it is *elsewhere*, in the corner that keeps the $W$.

**The test a reader can apply.** Ask whether a deleted effect is recoverable from the corner's own coefficients at higher order. **If yes, the corner is an effective theory and the deletion was an integration. If no, it was a truncation.** $a_e$ is not recoverable in Case $2$ at any order; the positron's magnetic moment contribution is $c_F$'s first correction in Case $4$.

**One boundary follows and should be stated plainly.** In Case $4$ the pair is deleted as an **external state**, not as an internal line. **Positronium is outside, and $e^{+}e^{-}\to\ldots$ is outside**, while the pair's virtual effects are inside by construction. That is a scope, and it is the cleanest example in the section of a limit that is a boundary rather than a loss.

## The Error Smaller Than Its Parameter

**The discipline requires an error bar, and the section's rule is that the error is the first neglected term.** This corner obeys the rule and its number is nevertheless far below the rule's estimate, and the reason is worth stating because it is the lattice's one exception.

| Source | Size | Note |
|---|---|---|
| the non-relativistic expansion | $(Z\alpha)^{2}=5.3\times10^{-5}$ | the truncation of the $1/m$ series |
| the omitted pair terms | $e^{-2mr}$ | $e^{-2/\alpha}\approx e^{-274}$ at the Bohr radius |
| the matching coefficients | $\mathcal O(\alpha^{n})$ | known to high order |
| external inputs | the proton radius | **the actual limitation** |

**The second row is the exception.** A corner that deletes a field **heavier than the inverse distance of interest** does not pay a power of its small parameter; **it pays an exponential**, because the deleted field's propagator at distance $r$ carries $e^{-2mr}$. **So the corner's accuracy is not set by $v/c$ at all** — it is set by the ratio of a mass to an inverse length, which is a different smallness with a different power law.

**The consequence for the lattice is exact and it corrects a natural misreading.** The eight-corner table lists coordinates, and a reader will assume a corner's error is a power of the coordinate it moved. **That is true of the seven corners that cut a coordinate and false of the one that deletes a field.** Case $4$ cuts $v/c$ and its error is exponential in $mr$; **the coordinate and the error are not the same smallness.**

**This is why the corner is used rather than merely quoted.** NRQED is the theory in which the electron's moment is computed to twelve digits and the hydrogen spectrum to $10^{-15}$; **a corner whose error were $(Z\alpha)^{2}=5.3\times10^{-5}$ could do neither.** The exponential is what buys the digits, and it is bought by the *mass gap* and not by the velocity.

## The Fourth Failure Mode

**The section's corners have three ways to fail: a coordinate, a loop, an algebra. This one adds a fourth.**

| Mode | Example | Case |
|---|---|---|
| the moved coordinate | $5.3\times10^{-5}$ from $v^{2}/c^{2}$ | $3$, $4$ |
| the loop that is absent | $1.2\times10^{-3}$ | $2$, $3$ |
| the algebra refusing | no three-level system; the qutrit obstruction | $4$ |
| **an imported coefficient** | **the proton radius, $\sim4\%$ between two determinations** | **$4$** |

**The fourth is new and it is the one that limits this corner in practice.** The muonic-hydrogen Lamb shift is measured to $202.37\ \mathrm{meV}$ and the theory is limited by the proton charge radius, whose electronic-hydrogen and muonic-hydrogen determinations differ by about $4\%$ in the radius. **That discrepancy is not a failure of the corner**: it is the statement that the radius is a matching coefficient of a lower-energy theory, **and the corner is exactly as precise as the number fed to it.**

**The formula the corner article gives is the one to quote: the corner is not the limit — the limit is the radius.** A reader auditing the category should therefore expect the largest error term in a precision calculation to be **neither of the two coordinates**, and the discipline's requirement to be satisfied by an input's uncertainty rather than by a truncation's.

**The third row deserves a note because it is the section's only algebra-level refusal.** [The Qutrit Problem](the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra.html) shows that three-level systems sit **outside** the biquaternion algebra, with three obstructions and an absent dynamical structure. **So this category contains a negative result about its own framework** — not a limit's cost but the algebra's edge — and placing it beside the generalised Bloch ball for spin $1$ is the corpus's way of saying that the edge is part of the content.

## $\frac{h}{2\pi}$ as an Axiom

**Across the four quadrants, $\frac{h}{2\pi}$ has three different statuses, and this quadrant's is the strictest.**

| Case | The status of $\frac{h}{2\pi}$ |
|---|---|
| $1$ | **a unit**, not a parameter: it multiplies no row |
| $2$ | **absent**: the algebra carries no element for it |
| $3$ | **absent**, and imported where a magnitude is needed |
| **$4$** | **an axiom** |

**The axiom is stated and not derived, and the corpus says why.** $[r_j,p_k]=i\frac{h}{2\pi}\,\delta_{jk}$ is an **independent axiom**: the algebra supplies the generators and the products, **but identifying the position with a multiplication operator and the momentum with a derivative is a further step.** The imaginary unit in $i\frac{h}{2\pi}$ is the central one, and it is what makes the commutator anti-Hermitian and the group unitary.

**A reader should notice what this does and does not settle.** It does **not** derive $\frac{h}{2\pi}$ from the algebra, so the corpus's refusal to produce a quantum constant is consistent across all four quadrants — Case $1$ declines to call it a parameter, Cases $2$ and $3$ cannot represent it, and Case $4$ postulates it. **What it does** is make the quantum structure of this category **a choice of representation and not a consequence of the algebra**, which is the same verdict the corpus reaches in Case $1$ by a different route.

**The consequence is the category's identity.** Because $\frac{h}{2\pi}$ is an axiom rather than a limit, **the whole apparatus built on it survives here without approximation**: superposition, entanglement, the Born weight, the idempotents, the channels, no-cloning, the Bell bound. **These are not corners of anything** — they are what the axiomatic structure gives at any velocity — and it is why a category that has cut a coordinate can still contain the complete information theory of a qubit.

## What the Category Cannot Do

**Five refusals, and they are of three different kinds.**

| Cannot produce | Why | Kind |
|---|---|---|
| a pair as an external state; positronium | the antiparticle is integrated out, not kept | boundary |
| the running of $\alpha$ above $2m_e$ | a fixed coupling and a matching scale | boundary |
| the Uehling tail below $1/m$ | a contact term plus a series, valid only at long distance | boundary |
| a three-level system in the algebra | the qutrit obstruction | algebra |
| the proton radius, or any lower-scale coefficient | it is an input from a lower-energy theory | input |

**The first three are boundaries and not defects, and the distinction is the compression thesis.** A boundary says *this corner is the wrong description here, and here is the corner that is right*; a defect says *this corner is wrong here and nothing repairs it*. **Case $2$'s five zeros are defects of its own series** — no order of it produces $h\to\gamma\gamma$. **Case $4$'s first three are boundaries**, and each names its successor.

**The fourth is the algebra's edge and it does not move with any coordinate.** The qutrit obstruction is a statement about $\mathbb B$, so it holds in every quadrant; **this category is merely the one where a reader notices it**, because spin $1$ is where three-level systems would live.

**The fifth is the honest one.** Every effective theory has inputs at its lower boundary, and this corner has one that is famously the limiting number in precision atomic physics.

## The Corners Inside It

**This category is the largest in the section and it holds the most other cases, which follows from keeping $\frac{h}{2\pi}$ while cutting $v/c$.**

| Inside this category | Its case | Where it sits |
|---|---|---|
| the Berry phase, the geometric phases of non-relativistic spin | $5$: the adiabatic corner's quantum face | *Spin $\tfrac12$*, *The applications* |
| the spin-$\tfrac12$ path integral | the sum over paths, the $\frac{h}{2\pi}$-kept counterpart of stationary phase | *Spin $\tfrac12$*, *The quantum apparatus* |
| the spin-1 condensate | $7$: large $N$, the mean field | *Spin $1$*, *The applications* |
| the whole information block | none: **what the axiom gives** | *Focus on informational aspects* |
| the polar form of the Schrödinger equation | $3$: the non-quantum limit's launching point | *Spin $0$* |

**The first and second rows are the section's cleanest case of a corner computed in both of its quadrants.** [Hannay's Angles](hannays-angles-and-the-classical-geometric-phase-in-biquaternionic-form.html) are the classical adiabatic phase and live one quadrant down in Case $3$; **the Berry phase is the same object with $h$ kept and lives here.** **Placing them in different categories is the corpus's statement that the adiabatic corner is not a single corner but a pair**, and the division between them is exactly the $\frac{h}{2\pi}$ coordinate.

**The fourth row is the one that has no case number, and the absence is informative.** Entropy, POVMs, contextuality, Bell, discord, no-cloning, decoherence, channels, gates and error correction are **not corners of the display**: they are consequences of the axiomatic structure of §*$\frac{h}{2\pi}$ as an Axiom*. **A reader looking for their place in the eight-corner table will not find one**, and that is correct — the table classifies truncations of the Lagrangian, and the information theory is not a truncation of anything.

**The fifth row is the category's most useful pointer.** The Schrödinger equation's polar form is where [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html) begins, and the two criteria the limit uses — $\epsilon=1/(2\pi\nu_\Phi L)$ and its square — are read off the polar form here and applied one quadrant down. **So this category supplies the instrument that the neighbouring quadrant cuts with**, which is the section's only case of a corner defining the operation that removes it.

## Checks

1. The quadrant. $v/c$ cut, the loop kept; the column is fixed by the Lamb shift, the hyperfine splitting and $a_e$ to twelve digits.
2. The order. The same coordinate as Case $3$ and a different theory, because $c_F=1+\alpha/\pi$ here and one half of the naive spin–orbit coefficient there.
3. The operator list. Four leading operators, with $\mathbf D^2/2m$ surviving with its minimal coupling intact, so the three- and four-point vertices remain.
4. The three routes. Foldy–Wouthuysen, elimination, matching, and they agree.
5. The tower. Rows grow without bound; the parameters do not.
6. The matching. No coefficient is free: each is a function of $\alpha$ and $\log(m/\mu)$.
7. The compression. $c_F$ is where the antiparticle went; deletion here is integration, not truncation.
8. The test. Recoverable at higher order means integration; unrecoverable means truncation.
9. The boundary. No external pair, no positronium, no running above $2m_e$ — scope and not defect.
10. The exponential. $e^{-2mr}$, $e^{-2/\alpha}\approx e^{-274}$ at the Bohr radius, so the error is not a power of $v/c$.
11. The exception. This is the lattice's only corner whose error is below its expansion parameter.
12. The fourth failure mode. The proton radius, $\sim4\%$ between two determinations, is the actual limit: the corner is not the limit, the radius is.
13. The axiom. $[r_j,p_k]=i\frac{h}{2\pi}\delta_{jk}$ is not derived; it is the step from generators to operators.
14. The information block. No case number, because it is what the axiom gives at any velocity.
15. The pairs of corners. Hannay here and in Case $3$; the Berry phase is the same object with $h$ kept.
16. The qutrit. Out of the algebra, so the refusal holds in every quadrant.

## Summary

This category is Case $4$: the velocity cut, the loop kept, and the result non-relativistic quantum theory with non-relativistic QED as its electromagnetic sector. **It cuts the same coordinate as Case $3$ and reaches a different theory**, because the order is different and because $c_F=1+\alpha/\pi+\cdots$ carries the loop the other corner struck.

**Its ledger is the section's only one that grows.** The expansion generates a tower of higher-dimension operators, and **matching fixes every coefficient**, so the operator count rises without bound while the parameter count stays at nineteen. **That is what an effective field theory is**, and it is why the section's pattern — rows and parameters moving together — has exactly one exception.

**It is also the only corner where a deleted field's physics survives as a number.** Case $2$'s deleted loop left a zero; Case $3$'s deleted pair left an exponential tail; **here the pair is integrated out at $2m$ and its content is $c_F$.** So deletion is compression rather than loss, the refusals are boundaries rather than defects, and each names the corner that repairs it.

**And its error is smaller than its expansion parameter**, because it deletes a field heavier than the inverse distance of interest and pays $e^{-2mr}$ rather than a power of $v/c$. At the Bohr radius that is $e^{-274}$, which is why the corner holds the twelve-digit moment and the $10^{-15}$ transition — **and why the lattice's rule that a corner's error is a power of its coordinate has one exception.** Its actual limit is neither coordinate nor loop but an imported radius: **the corner is not the limit, the radius is.**

$\frac{h}{2\pi}$ is an **axiom** here, and that is what makes the category's information block possible: superposition, entanglement and the no-cloning bound are what the axiom gives at any velocity, **not corners of the display**, and the eight-corner table rightly has no row for them.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| Case $4$ | $v/c\to0$ alone; this category |
| NRQED | non-relativistic QED, the corner's electromagnetic sector |
| $c_F=1+\alpha/\pi+\cdots$ | the magnetic-moment coefficient; where the antiparticle went |
| $c_D$ | the Darwin coefficient, a matched number |
| matching | fixing a coefficient by requiring two theories to agree on one observable |
| $e^{-2mr}$ | the exponential cost of deleting a field of mass $m$ at distance $r$ |
| the tower | the ordered series of higher-dimension operators the expansion generates |

## Further Reading

- [Quantum Non-Relativistic: $v/c\to0$ Alone](quantum-non-relativistic-velocity-alone-and-the-terms-that-survive.html). The same corner for the display's fermion and Maxwell rows: NRQED, three routes, and the exponential.
- [Classical Non-Relativistic: $h\to0$ First, Then $v/c\to0$](classical-non-relativistic-planck-first-then-velocity.html). The same coordinate in the other order, and the Thomas half that the other order destroys.
- [Non Relativistic Non Quantum Approximation as a Particular Case of the SMEFT Lagrangian](non-relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-double-cut-the-thomas-half-and-the-corner-everything-falls-into.html). The neighbouring quadrant, and the corner borrowed here by arithmetic.
- [Relativistic Quantum Theory as a Particular Case of the SMEFT Lagrangian](relativistic-quantum-theory-as-a-particular-case-of-the-smeft-lagrangian-the-corner-with-nothing-cut-the-four-quadrants-and-the-union-of-two-parents.html). The quadrant above, and the parent this one cuts.
- [The Approximation Lattice](the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html). Case $4$ among the eight, and the non-commutation with Case $2$.
- [The Discipline of a Limit](the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html). The error rule this corner is the exception to.
- [Local and Low Energy: The Derivative Cut](local-and-low-energy-the-derivative-cut.html). The other corner that works by deleting a field, and the other place an exponential appears.
- [The Quantum–Classical Divide](the-quantum-classical-divide-in-the-biquaternion-framework.html). The criterion as a count of partitions, and why classicality is not $h\to0$.
- [The Biquaternion Framework and the Canonical Commutation Relation](the-biquaternion-framework-and-the-canonical-commutation-relation-an-independent-axiom.html). $\frac{h}{2\pi}$ as an axiom rather than a constant.
- [The Qutrit Problem](the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra.html). The algebra's edge, and the category's negative result about its own framework.
