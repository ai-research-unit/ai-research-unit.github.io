# __The Deleted $F^4$ Tower: Euler–Heisenberg as the Only Piece the Classical Limit Removes__ (simplified)

----> <a href="../articles_physics/the-deleted-f-four-tower-euler-heisenberg-as-the-only-piece-the-classical-limit-removes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** $\varepsilon_{\mathrm{cls}}\to0$ deletes no term of the fixed density but removes the whole loop-induced $F^{4}$ tower, whose leading rung is the Euler–Heisenberg Lagrangian with coefficient $2(2\pi\alpha_u)^{2}/45m_e^{4}$. At $1.16\times10^{-53}$ the leading rung is $2.4\times10^{-25}$ of the Maxwell term.

$$
\boxed{\;
\mathcal L_{\mathrm{EH}}=\frac{2(2\pi\alpha_u)^{2}}{45m_e^{4}}\Bigl[\bigl(E^{2}-B^{2}\bigr)^{2}+7\bigl(\mathbf E\cdot\mathbf B\bigr)^{2}\Bigr],
\qquad
\frac{\mathcal L_{\mathrm{EH}}}{S}=\frac{4(2\pi\alpha_u)^{2}}{45}\Bigl(\frac{B}{B_{\mathrm c}}\Bigr)^{2}=2.4\times10^{-25}\ \text{at }1.16\times10^{-53}
\;}
$$

## The Load-Bearing Ideas

### 1. The term is not in the density; the loop puts it there

The density is dimension four and renormalisable, so no dimension-eight operator appears in it. Expanding the fermion determinant in the background field gives, at second variation, the polarisation (dimension four, absorbed by $Z_3$), and at fourth variation a dimension-eight operator that nothing absorbs. That finite remainder is Euler–Heisenberg.

$$
\mathcal L_{\mathrm{EH}}=\frac{2(2\pi\alpha_u)^{2}}{45m_e^{4}}\Bigl[\bigl(E^{2}-B^{2}\bigr)^{2}+7\bigl(\mathbf E\cdot\mathbf B\bigr)^{2}\Bigr]
=\frac{8(2\pi\alpha_u)^{2}}{45m_e^{4}}S^{2}+\frac{14(2\pi\alpha_u)^{2}}{45m_e^{4}}P^{2},
$$

with $S=\tfrac12(E^{2}-B^{2})$ and $P=\mathbf E\cdot\mathbf B$. The coefficients stand in the ratio $4:7$; the $7$ is the trace's count of spin states.

### 2. Why the whole tower goes

Every operator the determinant generates and no dimension-four counterterm absorbs carries at least four field strengths or two derivatives more than Maxwell, and one factor of $2\pi\alpha_u$ per loop. Sending $\varepsilon_{\mathrm{cls}}\to0$ sends every such factor to zero, so the corner deletes the tower as a whole and not one rung of it. There is no other loop-induced structure, because there is no other interaction.

### 3. The size at a laboratory field

$$
\frac{\mathcal L_{\mathrm{EH}}}{S}=\frac{4(2\pi\alpha_u)^{2}}{45}\Bigl(\frac{B}{B_{\mathrm c}}\Bigr)^{2},
\qquad
B_{\mathrm c}=5.12\times10^{-44},
\qquad
\frac{B}{B_{\mathrm c}}\Big|_{1.16\times10^{-53}}=2.27\times10^{-10}.
$$

Then $(B/B_{\mathrm c})^{2}=5.16\times10^{-20}$ and the ratio is $2.4\times10^{-25}$: one part in $4\times10^{24}$. At $1.16\times10^{-51}$ it is $2.4\times10^{-21}$; at the magnetar field $1.16\times10^{-42}$ it is $2.4\times10^{-7}$.

### 4. The two readings of the plan's number

The plan quotes the deleted piece as $(2\pi\alpha_u)^{2}(F/F_{\mathrm c})^{4}$. The squared reading gives $2.4\times10^{-25}$; the fourth-power reading gives $(2\pi\alpha_u)^{2}(B/B_{\mathrm c})^{4}=1.4\times10^{-43}$. The rounded $10^{-48}$ is not reproduced by either with the corpus's $B_{\mathrm c}$, and the article quotes the computed pair. Both readings agree that the deletion is unobservably small at laboratory fields.

### 5. Two corners delete the same operator for two reasons

| | corner 1 | corner 5 |
|---|---|---|
| coordinate | $\varepsilon_{\mathrm{cls}}\to0$ | $p/\Lambda\to0$ |
| suppression | $(2\pi\alpha_u)^{2}=5.3\times10^{-5}$ | $(p/m_e)^{4}\le2.8\times10^{-9}$ |
| at $B\sim B_{\mathrm c}$, $p\sim m_e$ | $10^{-5}$ | $1$ |

The classical corner removes the coefficient; the low-energy corner keeps the operator and truncates the tower. At atomic momenta the derivative cut's suppression is the larger of the two, so corner 5's deletion of $F^{4}$ bites first. A statement that "$F^{4}$ is negligible" must say which small parameter it means.

### 6. A finite, unsubtracted deletion

No dimension-eight counterterm exists, so nothing subtracts the coefficient: it is a prediction of the one-loop determinant, scheme-independent at leading order, with the only scale dependence entering through the running of the $2\pi\alpha_u$ inside it. The corner's remainder is therefore not a renormalisation artefact. The boundary is $m_e\to0$, where the coefficient diverges and the tower is no longer suppressed; that is a case boundary, not a corner.

### 7. The chain, and where the deletion sits

Integrating the fermion out gives $\det(\mathbf{D}-m_e)$, whose logarithm expands in even powers of $F$ with $n-1$ powers of $1/m_e$; the first term is the $F^{4}$ operator, with weights $1/90$ and $7/360$ from the heat-kernel coefficient $a_2$. The deletion sits at the head of that chain, so every tree observable is untouched: one deletion accounts for the whole remainder, and no second is available. The same deletion removes the Schwinger pair-production exponent, so the weak-field tower and the strong-field absence are one absence.

## The Numbers

| quantity | value |
|---|---|
| leading coefficient | $2(2\pi\alpha_u)^{2}/45m_e^{4}$ |
| invariants' weights | $1/90$ and $7/360$ |
| ratio at $1$ T | $2.4\times10^{-25}$ |
| ratio at $10^{11}$ T | $2.4\times10^{-7}$ |
| dimension | $8$, coefficient $m^{-4}$ |

## What the Article Does Not Claim

- It does not derive the coefficient; the effective-theory article does, and this article uses it.
- It does not compute birefringence, light-by-light or the Casimir effect, which are that article's applications.
- It does not reproduce the plan's rounded $10^{-48}$; it quotes the two computed readings and says so.
- It does not claim the corner truncates the tower at a finite rung: the whole tower is deleted together.

## Five-Sentence Summary

1. The density has no $F^{4}$ term; the one-loop fermion determinant produces it as a finite dimension-eight operator.
2. Its coefficient is $2(2\pi\alpha_u)^{2}/45m_e^{4}$, with the invariants in the ratio $4:7$.
3. Its ratio to the Maxwell term is $\frac{4(2\pi\alpha_u)^{2}}{45}(B/B_{\mathrm c})^{2}$, which is $2.4\times10^{-25}$ at $1.16\times10^{-53}$.
4. Every rung of the tower carries a factor $2\pi\alpha_u$, so $\varepsilon_{\mathrm{cls}}\to0$ deletes the tower as a whole, cleanly and without a counterterm.
5. The same operator is deleted by corner 5 through $(p/m_e)^{4}$, a different small parameter and a larger suppression at atomic momenta.

## One-Sentence Version

The classical corner's only deletion is the loop-induced $F^{4}$ tower, whose leading Euler–Heisenberg rung is $2.4\times10^{-25}$ of the Maxwell term at one tesla, finite, unsubtracted and invisible in every laboratory field.

## What This Simplification Omits

- The conventions preamble, the determinant's variation-by-variation account, the scheme-dependence discussion, the tower's shape, the fifteen-item checks list, the notation table and the further reading.

Kept: the loop origin and the coefficient; the ratio $4:7$; the whole-tower argument; the one-tesla arithmetic and the two readings of the plan's figure; the corner-1 versus corner-5 comparison; the finiteness and the massless boundary.
