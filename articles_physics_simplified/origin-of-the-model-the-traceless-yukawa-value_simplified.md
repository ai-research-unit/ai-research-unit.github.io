# __Origin of the Model: The Traceless-Yukawa Value (simplified)__

----> <a href="../articles_physics/origin-of-the-model-the-traceless-yukawa-value.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The traceless-Yukawa case is the primordial density read at $y'=0$. The coefficient $y'$ owns row $11$ whole, so the move deletes one row and touches no other: eleven rows become ten, the seven interaction types stay seven because both Yukawa rows share one type, the ten phase constants become eight, and the four blocks stay four. The surviving row carries the projector $\Xi_{0}$, so the fermion mass matrix is traceless and its ratio is $-3$ signed and $3$ in magnitude at every trace and every nonzero $y$.

## The Load-Bearing Ideas

### 1. A deletion, not a value

The parent's Yukawa block is two rows, one per singlet of $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$:

$$
\mathcal L_{10}=y\,\bar\xi\,\Xi_{0}\,\xi+\text{h.c.},
\qquad
\mathcal L_{11}=y'\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi+\text{h.c.}
$$

Row $10$ contracts the traceless part, which is the $\mathbf{15}$. Row $11$ contracts the trace, which is the singlet. Each coefficient owns its row. So $y'=0$ removes row $11$ and nothing else.

This is not the force-free move. There the coupling sits *inside* rows $1$, $2$ and $3$ and owns no row, so the value empties interiors and the row list stays eleven. Here the coefficient is an ordinary row coefficient, so the row list drops to ten.

### 2. The four counts, and the one that surprises

| count | parent | at $y'=0$ | why |
|---|---|---|---|
| written rows | $11$ | $10$ | row $11$ deleted |
| interaction types | $7$ | $7$ | rows $10$, $11$ share one type |
| phase constants | $10=1+2+4+3$ | $8=1+2+4+1$ | $\lvert y'\rvert$ and $\arg(y'/y)$ leave |
| constant blocks | $4$ | $4$ | the Yukawa block keeps $y$ |
| model ledger | $15=10+5$ | $9=8+1$ | $6=2+4$ |

The types do not move because the two rows are one vertex type: one fermion pair, one scalar. Eleven rows give seven types, and deleting one of a pair of rows leaves the type it shared.

### 3. The ledger is a separate line

The fifteen is ten phase parameters plus five that the doubling below $M_{\mathrm{VR}}$ writes. The five are two extra singular values plus the three numbers of the relative unitary. Deleting row $11$ removes the deleted structure's two phase numbers and four of the five doubling numbers, $2+4=6$, so $15-6=9=8+1$. The phase count and the ledger are never printed as one subtraction.

### 4. The number

On the reference direction $\Xi=t\mathbb 1+vD$ with $D=\operatorname{diag}(-3,1,1,1)$,

$$
\Xi_{0}=\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1=vD,
\qquad
\mathbb M=y\Xi_{0}=yvD,
\qquad
\operatorname{eig}\mathbb M=\bigl(-3yv,\,+yv,\,+yv,\,+yv\bigr).
$$

The signed ratio is $-3$. The physical masses are $3\lvert y\rvert v$ and $\lvert y\rvert v$, whose ratio is $3$; the sign of the lepton entry is a removable chiral phase. The ratio is independent of $t$ because the projector removes the trace, and independent of $y$ because $y$ multiplies all four lines. The matrix is traceless, so its eigenvalues sum to zero.

### 5. The fork

Row $10$ is printed with the projector, but the Yukawa block article's mass formulas use the matrix. The two operators differ by a quarter of the trace:

$$
y\,\bar\xi\,\Xi_{0}\,\xi
=y\,\bar\xi\,\Xi\,\xi-\frac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi .
$$

With $y'=0$ the printed row gives the fixed ratio $-3$; the matrix gives $\kappa=(t-3v)/(t+v)$, which moves with $\tau=t/v$. They agree at $\tau=0$ and nowhere else. A measurement of $m_{\ell}/m_{q}$ decides: the printed row gives $3$ in magnitude, the measured $m_{e}/m_{d}$ is $0.109$, a factor $27$ away, and the matrix's $\kappa$ survives only by tuning $\tau$.

### 6. What it is not

- **Not the tie.** $y'=\tfrac14y$ gives the one matrix $y\bar\xi\Xi\xi$; the case sets $y'=0$ and keeps the projector.
- **Not the trace-Yukawa case.** $y=0$ keeps row $11$, gives a degenerate mass matrix, and has no ratio.
- **Not the no-Yukawa case.** $y=y'=0$ deletes both rows.
- **Not the force-free case.** $g_{4}=0$ deletes no row and empties three interiors.
- **Not a limit and not a truncation.** No trajectory, no leading term, no error bar.

### 7. The gauge sector is untouched

$\mathrm{SU}(4)$ stays local, the eighty non-commuting pairs stay, the five connection-carrying interaction types stay, the ghosts stay, and the anomaly cancellation is unchanged. The deletion is in the matter sector alone.

## The Counts at a Glance

| count | parent, $y'\neq0$ | the case, $y'=0$ |
|---|---|---|
| written rows | $11$ | $10$ |
| interaction types | $7$ | $7$ |
| phase constants | $10=1+2+4+3$ | $8=1+2+4+1$ |
| constant blocks | $4$ | $4$ |
| model ledger | $15=10+5$ | $9=8+1$ |

The phase's eight counts parameters of the action. The ledger's nine counts parameters of the model once the doubling is written. The broken-phase count $16-8=8$ is a third object. The three are not added.
