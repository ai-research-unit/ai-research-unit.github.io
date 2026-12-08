# __The Traceless Yukawa: The Mass Matrix, the Factor Three and the Trace That Does Not Enter__

----> <a href="../articles_physics_simplified/the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The case's fermion equation has one mass insertion, $y\Xi_{0}$. What spectrum does it produce, where does the factor three come from, and why does the trace coordinate not appear in any ratio?

**The answer.**

$$
\boxed{\;\mathbb M=y\,\Xi_{0}=yvD,\quad \operatorname{eig}\mathbb M=\bigl(-3yv,\;+yv,\;+yv,\;+yv\bigr),\quad \text{signed ratio }-3,\quad \text{physical ratio }3,\quad \operatorname{tr}\mathbb M=0 .\;}
$$

**Three statements, and the article keeps them apart.** The first is algebraic: the projector removes the trace, so on $\Xi=t\mathbb 1+vD$ the mass matrix is $yvD$ and the coordinate $t$ is absent. The second is a counting fact about traceless $4\times4$ matrices: one entry against three equal ones forces the ratio $-3$, and no value of $y$, $v$ or $t$ can move it. The third is the case's exposure: the same projector is what the corpus's Yukawa block article does *not* use when it writes $m_{\ell}=y(t-3v)$, and the two readings cannot both be right.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The direction $D$ is a reference direction in the scalar's field space and not a vacuum expectation value; the matrix $\mathbb M$ is field-dependent and the number is its ratio on that direction. No mass is computed in the phase.

**Position.** The solutions stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*, and the category's central article. It carries the category's one quantitative statement, and it states the fork that the corpus has to settle. It cites the parent's dispersions and does not re-derive them.

## The Matrix

**The projector.** With $\Xi$ Hermitian and $\operatorname{tr}\mathbb 1=4$,

$$
\Xi_{0}=\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
\operatorname{tr}\Xi_{0}=0,
\qquad
\Xi_{0}^{\dagger}=\Xi_{0},
\qquad
(\Xi_{0})_{0}=\Xi_{0}.
$$

The last line is the projector property: taking the traceless part twice changes nothing, because the traceless part has no trace to remove. Sixteen real components go to fifteen, and the one that leaves is the direction $\mathbb 1$.

**The mass matrix.** The fermion equation of [the field-equation article](the-field-equation-of-the-traceless-yukawa-case.html) is $\bigl(\mathbf{D}+y\Xi_{0}\bigr)\xi=0$, so the mass insertion is

$$
\mathbb M(\Xi)=y\,\Xi_{0}.
$$

It is Hermitian, it is traceless, and it is linear in the scalar. At $\Xi=0$ it vanishes and the eight Weyl fields are massless. Nothing about it is a vacuum statement: it is the coefficient of $\bar\xi\xi$ in the quadratic part of the action at a point of field space.

**On the reference direction.** Write

$$
\Xi=t\,\mathbb 1+vD,
\qquad
D=\operatorname{diag}(-3,1,1,1),
\qquad
\operatorname{tr}D=0,
\qquad
\operatorname{tr}D^{2}=12 .
$$

Because $\operatorname{tr}\Xi=4t$ and $\operatorname{tr}\mathbb 1=4$,

$$
\Xi_{0}=\bigl(t\mathbb 1+vD\bigr)-t\,\mathbb 1=vD,
$$

and therefore

$$
\mathbb M=y\,vD
=yv\operatorname{diag}(-3,1,1,1),
\qquad
\operatorname{eig}\mathbb M=\bigl(-3yv,\;+yv,\;+yv,\;+yv\bigr).
$$

The coordinate $t$ has cancelled identically. It has not been set to zero, and it has not been assumed small: the projector removes it for every value.

## The Two Ratios

**Signed.** The eigenvalues give the signed ratio

$$
\frac{-3yv}{+yv}=-3,
\qquad y\neq0,\quad v\neq0 .
$$

**Physical.** The masses are the absolute values of the eigenvalues, $3\lvert y\rvert v$ and $\lvert y\rvert v$, so the physical-mass ratio is $3$.

**Which one is the statement.** The sign of the lepton entry is a phase of the Dirac pair. A chiral rotation of the lepton field, $\xi_{\ell}\to e^{i\alpha\mathsf{V}_{\mathrm{vol}}}\xi_{\ell}$ with $\mathsf{V}_{\mathrm{vol}}\equiv-iR_{\vec e_z}$ the chirality operator, flips the sign of its mass term and leaves every other term of the action invariant, because the kinetic row is chiral and the gauge row is vector-like. So the signed ratio $-3$ and the physical ratio $3$ carry the same information, and the physical form is the one a measurement compares against. The article writes the signed ratio where it is doing linear algebra and the physical ratio where it is doing physics.

**Why neither ratio moves with $t$.** $\Xi_{0}$ is a projector on the traceless part: the trace coordinate cancels in the subtraction. There is no expansion in $t/v$ and no remainder.

**Why neither ratio moves with $y$.** The coefficient multiplies all four entries. A common factor cancels in a ratio of two eigenvalues. The case therefore does not need a value for $y$ to state its number, and a reader who asks "for which $y$ is the ratio $-3$?" has asked a question with the answer "every nonzero $y$".

**Why the ratio is a property of four lines and not of $\mathrm{SU}(4)$.** Nothing in the computation uses the group. It uses that the matrix is $4\times4$, Hermitian, traceless, and diagonal on $D$ with one distinguished entry. The factor three is a consequence of the trace condition, as the next section shows.

## The Factor Three

**The lemma.** Let $M$ be a traceless diagonal $4\times4$ matrix whose three lower entries are equal and whose first entry is different. Then the first entry is minus three times the others.

*Proof.* Write $M=\operatorname{diag}(a,b,b,b)$ and impose $a+3b=0$. Then $a=-3b$, and the ratio is $a/b=-3$ for every $b\neq0$. $\square$

**What the lemma explains.** The factor three is not a number imported from the potential, from the coupling, or from the trace direction's normalization. It is what tracelessness does when one line is distinguished and three are not. The case has one fermion quartet, so the mass matrix has four entries; three of them are the quark lines, which the action treats identically; the fourth is the lepton line; and the vanishing trace then fixes the lepton entry at $-3$ times the quark entries.

**What the lemma does not explain.** It does not say why the three quark lines are degenerate. That is a statement about the direction $D$, which is chosen with three equal entries, and the action's flavour structure — the absence of a generator joining two lines — is what makes $D$ a natural direction to test. The lemma says: *given* one line against three, the ratio is $-3$. The flavour article says why the three are one orbit.

**The same three, seen twice.** $\operatorname{tr}D^{2}=12$ and $\operatorname{tr}D=0$ are the two invariants of $D$; the ratio $-3$ is the sign structure behind them. A reader who wants the number from an invariant rather than from a diagonal can take it from the characteristic polynomial, and it is the same $-3$.

## Tracelessness, and What Follows From It

**The spectral statement.** $\operatorname{tr}\mathbb M=0$ at every point of field space, so the four eigenvalues sum to zero at every point. On $D$: $-3yv+3yv=0$.

**What it forbids.** No direction of field space gives four equal nonzero masses in this case, because four equal masses have a nonzero trace. The trace-Yukawa case, which keeps $y'$ and deletes $y$, is the opposite: its mass matrix is proportional to the identity and its trace is $4y'(\operatorname{tr}\Xi)$. The two cases are the two ways a $4\times4$ Hermitian matrix can be built from a scalar: with the trace or without it.

**What it permits.** A reader may worry that a traceless mass matrix cannot describe the observed spectrum, where the top quark is far heavier than the electron. The worry is about the wrong object: $\mathbb M$ is the field-dependent mass matrix above $M_{\mathrm{VR}}$, and the observed spectrum is built below $M_{\mathrm{VR}}$, where the vacuum is taken and the doubling writes the five extra numbers. The case's tracelessness is a statement about the phase's operator, and it is compatible with any below-VR spectrum that the doubling can produce.

**The mass sum rule.** On $D$ the four masses satisfy $m_{\ell}+3m_{q}=0$ in signed units, and $\lvert m_{\ell}\rvert=3\lvert m_{q}\rvert$ in physical units. The first is a linear relation among the eigenvalues, the second a ratio. A measurement can test the second; the first is a statement about signs and is testable only through a phase-sensitive observable.

## The Tie, and What the Trace Does There

**The tie.** At $y'=\tfrac14y$ — in the census normalization, where row $11$ is $y'(\operatorname{tr}\Xi)\bar\xi\xi$ — the two rows combine into one:

$$
y\,\bar\xi\,\Xi_{0}\,\xi+\tfrac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi
=y\,\bar\xi\,\Xi\,\xi .
$$

The tied model is therefore the one-matrix model, and its mass matrix on $D$ is

$$
\mathbb M_{\mathrm{tie}}=y\,\Xi=y\bigl(t\mathbb 1+vD\bigr)
=y\operatorname{diag}(t-3v,\;t+v,\;t+v,\;t+v).
$$

**Its ratio.** The eigenvalues are $y(t-3v)$ and $y(t+v)$ three times, so the signed ratio is

$$
\kappa=\frac{t-3v}{t+v}=\frac{\tau-3}{\tau+1},
\qquad
\tau=\frac{t}{v},
$$

and the trace does enter: $\kappa$ moves with $\tau$.

**Where the two agree.** At $\tau=0$ the trace vanishes, $\Xi_{0}=\Xi=vD$, and $\kappa=-3$: the tie and the case coincide. In magnitude they also agree at $\tau=-3$, where $\kappa=\tfrac{-6}{-2}=3$; there the tie's lepton entry is $-6yv$ and its quark entry $-2yv$, so the matrix is $-2yv$ times $D$ — the same direction, a different normalization. Those are the only two values of $\tau$ at which the tie reproduces the case's ratio, and the second is a coincidence of magnitudes and not of matrices.

**What the tie is not.** It is not a fourth leaf of the Yukawa branch. It is a coefficient relation inside the parent, and it has no independent row count: it writes one row of the parent's eleven, with the second row's coefficient fixed by the first's.

## The Fork at Full Strength

**The two operators.** Row $10$ is printed with the projector. The parent's Yukawa block writes masses from the matrix. The relation between them is exact:

$$
y\,\bar\xi\,\Xi_{0}\,\xi
=y\,\bar\xi\,\Xi\,\xi-\frac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi .
$$

At $y'=0$ the two readings give

$$
\mathbb M_{\text{printed}}=y\Xi_{0}=yvD\ \Rightarrow\ -3\ \text{signed},\ 3\ \text{physical},
$$

$$
m_{\ell}=y(t-3v),\quad m_{q}=y(t+v)\ \Rightarrow\ \kappa=\frac{\tau-3}{\tau+1}.
$$

The first is independent of $\tau$; the second is not. They agree at $\tau=0$ and nowhere else except in magnitude at $\tau=-3$.

**The normalization difference, kept separate.** The census writes row $11$ as $y'(\operatorname{tr}\Xi)\bar\xi\xi$; the Yukawa block writes $y'\,\tfrac14(\operatorname{tr}\Xi)\bar\xi\xi$. The two differ by $y'_{\mathrm{block}}=4y'_{\mathrm{census}}$, a convention and not a physical disagreement. With that normalization the tie is $y'=y$ and the case is $y'=0$, and at $y'=0$ the factor is immaterial. The fork is in row $10$ and not in $y'$, and the article says so because a reader who finds the factor four will otherwise attribute the fork to it.

**The measurement that decides.** The corpus quotes $m_{e}/m_{d}=0.109$. The printed projector gives magnitude $3$, a factor $27$ away. The matrix operator gives $\lvert\kappa\rvert$, which can be tuned to $0.109$ by choosing $\tau$ — but the potential does not choose that $\tau$: The Trace Direction of the Condensate places the minimum at $\tau<0$ with $\lvert\kappa\rvert\ge2.1$. So the measurement excludes the printed ratio and does not rescue the matrix either, and the two statements — the fork and the falsification — are separate.

**What this article does.** It states both readings, states that they cannot both describe the same $y'=0$ model, states which measurement decides, and patches neither. A correction to the Yukawa block article is a decision about the corpus that this article does not take, and it records the two forms the decision can take.

## The Eigenvectors and the Flavour Basis

**On $D$ the matrix is already diagonal, and that is a property of the direction and not of the case.** The four eigenvectors are the four flavour lines, the eigenvalues are $-3yv$ and $+yv$ three times, and no rotation is needed. The mass matrix's diagonal form is the same statement as the direction's: $D$ is diagonal in the flavour basis, so $y v D$ is too.

**Off $D$ the matrix needs a rotation.** For a general traceless Hermitian $\Xi_{0}$ the eigenvalues are the roots of $\lambda^{4}-c_{2}\lambda^{2}-c_{3}\lambda+c_{4}=0$ with $c_{2}=\tfrac12\operatorname{tr}\Xi_{0}^{2}$, $c_{3}=\tfrac13\operatorname{tr}\Xi_{0}^{3}$ and $c_{4}=\det\Xi_{0}$, and the eigenvectors are a unitary rotation $U_{\mathrm{f}}$ of the flavour basis. The trace's vanishing removes the cubic term from the characteristic polynomial — that is what tracelessness does algebraically — but it does not fix the ratio: only the direction $D$ does.

**Why the article states the ratio on $D$ and not in general.** Because in general there is no ratio to state: four eigenvalue functions of three invariants have no common ratio, and a number would require a further choice. The case's number is a number on a direction, and the direction is the one the flavour structure singles out — three lines in one orbit and one outside it.

**What a reader should not infer.** That the case predicts degenerate quarks. The degeneracy is the direction's, and the direction is a coordinate choice in field space; the observed spectrum is built below the rung, where the doubling's five numbers split the lines. The case's statement is the ratio the traceless matrix forces *given* the orbit structure.

## The Ratio Under the Symmetries

**Under the trace shift it is invariant, and this is the definition.** $\Xi\to\Xi+\mathbb 1$ leaves $\Xi_{0}$ fixed, so it leaves the mass matrix fixed and the ratio fixed. A reader who wants a one-line proof of the case's central claim can take this one: the ratio cannot depend on $t$ because the mass matrix does not.

**Under the chiral rotation the sign flips.** $\xi_{\ell}\to e^{i\alpha\mathsf{V}_{\mathrm{vol}}}\xi_{\ell}$ flips the lepton entry's sign and leaves the three quark entries' signs alone, because only the lepton field is rotated. So $-3\mapsto+3$ and the physical ratio is unchanged. The symmetry is what makes "signed" and "physical" two names for one number.

**Under $CP$ the same thing happens.** The mass matrix's phases are the $CP$-odd data, and a single matrix with a real spectrum has none: $\mathbb M=yvD$ is real, so $CP$ acts on it as complex conjugation and leaves it fixed. The sign of the lepton entry is a convention fixed by the chiral rotation and not a $CP$ phase — which is why the case has no matter $CP$ violation, as the gauge-identity article states.

**Under a flavour rotation it moves, and that is the caveat.** A unitary rotation of the quartet sends $\Xi_{0}$ to $U\Xi_{0}U^{\dagger}$ and the eigenvalues are unchanged, but the *identification* of "the lepton line" changes: the distinguished entry moves. So the number is attached to the orbit structure — one line against three — and not to a labelling. A reader who measures a ratio measures the orbit structure.

## What a Different Number of Lines Would Do

**The general lemma.** If a traceless Hermitian matrix of size $N$ has one distinguished entry and $N-1$ equal ones, the distinguished entry is $-(N-1)$ times the others. The case is $N=4$, so the ratio is $-3$.

**Why the arithmetic is worth printing.** Because it shows where the number comes from and where it does not. It comes from the size of the quartet: four lines, one outside the orbit. It does not come from $y$, from $v$, from the potential, from the coupling, or from any measured quantity. A theory with a triplet would give $-2$; a theory with a quintet would give $-4$. The Standard Model's three colours sit inside the quartet's three degenerate entries, and a reader who confuses the colour triplet with the counting will get $-2$ and be wrong about the object.

**The one place the size enters elsewhere.** The trace's normalization: $\operatorname{tr}\mathbb 1=N$, so the projector is $\Xi-\tfrac1N(\operatorname{tr}\Xi)\mathbb 1$ and the identity's coefficient is $1/N$. The $4$ in $\tfrac14$ is the quartet's, and it is the same $4$ that makes the ratio $-(N-1)$ with $N=4$.

## What the Number Is and Is Not

**It is a conditional.** *If* the scalar sits on $D$, the physical ratio is $3$. The number is the operator's statement on a direction, and the direction is a coordinate choice in field space.

**It is not a prediction of the phase.** Above $M_{\mathrm{VR}}$ the vacuum is $\Xi=0$ and nothing takes it. A mass matrix at a point of field space is not a spectrum.

**It is not a fit.** The number contains no measured quantity. It is $-3$ because four lines are traceless, and any model with one line against three traceless lines has it.

**It is the model's one quantitative statement.** Every other statement of the case is a count or a non-change. This is the one place where the case says *a number*, and it is therefore the place where the case is exposed.

## Checks

1. $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ is Hermitian, traceless, and idempotent as a projector; it has fifteen real components.
2. On $\Xi=t\mathbb 1+vD$, $\operatorname{tr}\Xi=4t$ and $\Xi_{0}=vD$; the cancellation is exact.
3. $\mathbb M=yvD$ has eigenvalues $-3yv$ and $+yv$ three times; they sum to zero.
4. The signed ratio is $-3$ and the physical ratio is $3$; the sign is a chiral phase of the lepton line.
5. The ratio is independent of $t$ (projector) and of $y$ (common factor).
6. Tracelessness plus one line against three equal lines forces the factor three, by the lemma.
7. The tie's ratio is $\kappa=(\tau-3)/(\tau+1)$; it equals $-3$ at $\tau=0$ and has magnitude $3$ at $\tau=-3$.
8. The tie is $y'=\tfrac14y$ in the census normalization and $y'=y$ in the Yukawa block's; the two differ by a rescaling of $y'$.
9. The printed ratio $3$ is a factor $27$ from $m_{e}/m_{d}=0.109$; the potential's minimum gives $\lvert\kappa\rvert\ge2.1$.
10. The number is conditional on the direction and is not a mass computed in the phase.

## Summary

The case's mass matrix is the traceless part of the scalar times $y$. On the reference direction the trace coordinate cancels, and the matrix is $yvD$ with eigenvalues $-3yv$ and $+yv$ three times: signed ratio $-3$, physical ratio $3$, traceless at every point of field space. The factor three is not imported — it is what tracelessness does when one line is distinguished and three are equal. The tie, $y'=\tfrac14y$, restores the trace and gives $\kappa=(\tau-3)/(\tau+1)$, which coincides with $-3$ at $\tau=0$ and with $3$ in magnitude at $\tau=-3$. Row $10$ as printed and the Yukawa block's matrix operator therefore disagree at every other trace, and a measurement of $m_{\ell}/m_{q}$ decides between them. The article states both and patches neither.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $y$, $y'$ | the coefficients of rows $10$ and $11$; the case sets $y'=0$ |
| $\Xi$, $\Xi_{0}$ | the Hermitian scalar and its traceless part |
| $D$ | the reference direction $\operatorname{diag}(-3,1,1,1)$, $\operatorname{tr}D^{2}=12$ |
| $t$, $v$ | coordinates on $\Xi=t\mathbb 1+vD$, not a vacuum value |
| $\tau$ | $t/v$, the trace coordinate in units of $v$ |
| $\mathbb M$ | $y\Xi_{0}$, the field-dependent mass matrix |
| $\kappa$ | $(\tau-3)/(\tau+1)$, the tie's signed mass ratio |
| $y'_{\mathrm{block}}$ | $4y'_{\mathrm{census}}$, the row-$11$ normalization difference |

## Further Reading

- [The Field Equation of the Traceless-Yukawa Case](the-field-equation-of-the-traceless-yukawa-case.html). Where the mass matrix comes from.
- [The Particular Cases of the Traceless-Yukawa Case](the-particular-cases-of-the-traceless-yukawa-case.html). The tie and the corners, placed.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
