# __The Fermion and Scalar Loops: Weyl, Dirac, Majorana and the Count of States (simplified)__

----> <a href="../articles_physics/the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The matter half of the coefficient is $+\frac43T_RN_f$ for fermions and $+\frac16T_Sn_s$ for scalars in the $\pi$ normalisation, and both come from a closed loop's sign, a trace over components and a factor of two between real and complex; the counting of states those numbers consume is where a silent factor of two enters, so it is fixed here once.

## The Load-Bearing Ideas

### 1. The fermion loop

Three factors: the closed loop of an anticommuting field gives the overall minus (screening), $\operatorname{tr}(t_at_b)=T_R\delta_{ab}$ gives the weight, and the Dirac trace's $4$ meets the tensor integral's $1/d=\frac14$ with a parametric $\frac16$ to give

$$
\pi_{\text{fermion}}=+\frac43T_RN_f .
$$

A positive $\pi$ screens, because $b_0=2C_A-\pi$ subtracts it.

### 2. Per Weyl field, the same number

$$
\frac43T_RN_f=\frac23\sum_{\text{Weyl}}T(R)\quad\Longrightarrow\quad \tfrac23\ \text{per Weyl}.
$$

The corpus's eight Weyl in the quartet: $-\frac23\cdot8\cdot\frac12=-\frac83$, which is $-\frac43\cdot\frac12\cdot4$. Both routes agree; [the assembly article](../articles_physics/assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) uses the agreement as a check.

### 3. Four counts

| field | Weyl fields | states |
| --- | --- | --- |
| Weyl | $1$ | $2$ |
| Dirac | $2$ | $4$ |
| Majorana | $1$ | $2$ |
| Dirac in a real rep | $2$ | $4$ |

$N_f$ counts Dirac fields, so a Weyl or Majorana field is worth $\frac12$. Colour is carried by $T_R$ and $N_f$ and is *not* multiplied into the state count: eight Weyl give sixteen states and $-\frac83$, not sixty-four states and $-\frac{32}{3}$.

### 4. The four failure signatures

| error | fermion | scalar | $b_0$ |
| --- | --- | --- | --- |
| none | $-\frac83$ | $-\frac23$ | $\frac{34}{3}$ |
| Weyl as Dirac, $N_f$ doubled | $-\frac{16}{3}$ | $-\frac23$ | $\frac{26}{3}$ |
| Dirac as Weyl, factor of two dropped | $-\frac43$ | $-\frac23$ | $\frac{38}{3}$ |
| colour into the states | $-\frac{32}{3}$ | $-\frac23$ | $\frac{10}{3}$ |
| scalar's dimension for its index | $-\frac83$ | $-\frac83$ | $\frac{28}{3}$ |

Two of these rows were this section's own answer in earlier drafts, which is why the table exists.

### 5. The scalar loop, and the complex doublet

$$
\pi_{\text{scalar}}=+\frac16T_Sn_s,\qquad T_Sn_s=\sum_{\text{real scalars}}T(R_i):
$$

$\frac16$ per real scalar, $\frac13$ per complex one. The corpus's $\mathbf{15}\oplus\mathbf1$ gives $T_Sn_s=4$ and $-\frac23$; a complex $\mathrm{SU}(2)$ doublet gives $1$ and $-\frac16$ — neither $2$ nor $\frac12$, and the Standard Model's $\frac{19}{6}$ is the verification.

Scalars screen by a quarter of a fermion's amount at equal index, which is why a scalar-heavy phase stays asymptotically free where a fermion-heavy one would not.

**Two signs, one product.** A closed loop carries a **statistics** sign (fermion $-1$, boson $+1$) and a **spin** sign from the trace over components ($-4$ for the Dirac trace, $+1$ for a scalar). The product is $+4$ and $+1$: **positive for both**, so a fermion loop and a boson loop **add and never cancel**, which is why the matter content of a beta function is a sum of positive weights. Neither sign is observable on its own; only the product is. The $4:1$ ratio is the trace's four components against one, the statistics signs having cancelled in the ratio — so "a scalar screens a quarter as much" is a statement about the spin and not about the statistics.

### 6. Three controls

$$
\text{QED: } -\tfrac43;\qquad
\text{SM }\mathrm{SU}(2)\text{: } \tfrac{22}{3}-4-\tfrac16=\tfrac{19}{6};\qquad
\text{SYM: } \tfrac{11}{3}C_A-\tfrac23C_A=3C_A .
$$

The super-Yang–Mills row is the sharpest: a Weyl field counted as a Dirac would give $\frac73C_A$ instead of $3C_A$, off by a third of the answer.

## Five-Sentence Summary

1. The fermion loop gives $+\frac43T_RN_f$ — a closed fermion loop screens — and equals $\frac23$ per Weyl field.
2. $N_f$ counts Dirac fields, so Weyl and Majorana fields count as halves, and a Dirac is two Weyl at four states.
3. Colour lives in $T_R$ and $N_f$ and not in the state count: eight Weyl give sixteen states and $-\frac83$.
4. The scalar loop gives $+\frac16T_Sn_s$, $\frac13$ per complex scalar, with the corpus's $\mathbf{15}\oplus\mathbf1$ at $T_Sn_s=4$.
5. QED, the Standard Model's $\frac{19}{6}$ and super-Yang–Mills's $3C_A$ fix the sign, the complex-scalar convention and the half-Dirac value of a Weyl field.

## One-Sentence Version

$+\frac43T_RN_f$ and $+\frac16T_Sn_s$, with a Weyl field worth half a Dirac and the colour never counted twice — the four ways of getting it wrong have four distinct $b_0$ signatures.

## What This Simplification Omits

- The diagram's explicit expression, the tensor-integral derivation in full, the scalar loop's seagull partner, the "why one article and not two" argument, and the notation table.
- The three worked scalar contents are reduced to two.
- The check list is folded into the six ideas and the three controls.

Kept: both matter coefficients with their signs and the screening interpretation; the per-Weyl identity with both routes to $-\frac83$; the four state counts; the corpus's convention and its colour warning; the four failure signatures with their four numbers; the complex-doublet convention with its verification; the scalar-to-fermion ratio of $4$; and all three controls including the NSVZ check.
