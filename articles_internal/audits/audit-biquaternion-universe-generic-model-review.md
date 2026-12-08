# __Audit: Biquaternion Universe Generic Model — Review__


*Conventions.* We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
*Status of this file.* **Internal note, filed 2026-12-02, not an article.** It is the review record of the 136 articles of the `physics.md` category *Biquaternion Universe Generic Model* (fifteen menu subsections, lines 446–1660 of `physics.md`). Nothing in `articles_physics/` was changed by this review. Every item below is either a verified error, a convention inconsistency, or a check that passed; the distinction is stated per item. See `audit-appendix.md` for the rule that keeps review records out of the article count.

*Scope.* All 136 menu-linked articles, the menu text, the two hubs (`the-lagrangian-method-...`, `the-quantisation-hub-...`, `the-chain-after-the-action-...`), and the cross-references they make. Checks were run on the whole set: link resolution, required sections, H1/menu agreement, display balance, `\square`/`\blacksquare`, duplicate paragraphs, internal links, filename slugs, and `§*...*` section pointers.

*Verdict.* **Structurally complete; fourteen items, six of them errors of fact, arithmetic or dimension (A1–A6).** The category's architecture — roster, representation filter, term list, density, action, chain, regulator, coefficient, effective theory, promotion, fluids — is coherent and the cross-references resolve. The errors are local and repairable. The two that most affect the physics are **A1** (the carrier/closure table in *Particle Spins*) and **A2** (the $\mathcal N=2$ arithmetic in the NSVZ article). Neither is a framework-level failure; both are cases of one article using a count or a dimension from a different article's convention.

---

## A1. *Particle Spins* uses the closure list as the carrier list — **error of definition, high**

**Where.** `articles_physics/particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.md`, lines 10 and 26–30.

**The text.** The article opens its catalogue with

> "The three carriers are the centre, the ideals and the material sector's scalar-free part"

and its table gives

| Carrier | Set | Spin | Real dimension |
|---|---|---|---|
| centre | $\mathbb{C}e_t$ | $0$ | $2$ |
| ideals | $\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ | $\tfrac12$ | $4$ |
| vector part | $\mathfrak{k}$ | $1$ | $3$ |

Then line 10 says "the three dimensions are $3$, $2$, $1$".

**The contradiction.** The hub article `the-carrier-roster-three-spins-and-no-fourth.md` states the convention in one sentence (line 26):

> "The carrier dimensions are $1$, $2$, $3$ and the closure dimensions are $2$, $4$, $8$, $4$; the identity $2s+1=\dim_\mathbb R$ holds on the **carrier** column. The centre is not the spin-zero carrier — it is where that carrier closes. The material sector is not the spin-one carrier — $\mathfrak{k}$ is, and $\mathbb{B}_\Phi$ is what it closes into. And $S_+$ is not the spin-half carrier; the **plane** is."

So the three carriers are the **line** $\mathbb R e_t$ (real dim $1$), the **plane** $\Sigma(\vec u)=\mathbb C\tilde\Pi$ (real dim $2$), and the **vector part** $\mathfrak k$ (real dim $3$). The centre ($\dim_\mathbb R 2$) and the ideal $S_\pm$ ($\dim_\mathbb R 4$) are the *closures* of the first two. The table in *Particle Spins* lists closure dimensions for two rows and the carrier dimension for the third, and the text's "$3,2,1$" is a third list — the state count $2s+1$.

The same confusion is present, in a milder form, in `the-determination-of-the-possible-spins-in-biquaternionic-form.md` lines 49–55, whose "dimensions" column is the state count ($2,1,3$) but whose rows are labelled carriers. That article's text is consistent once "dimensions" is read as "states"; the *Particle Spins* table's header says **real dimension**, so its entries cannot be rescued by that reading.

**Why it matters.** The article's thesis is that the carrier is fixed before a group acts and that $2s+1$ is a carrier identity. If the carrier dimensions are $2,4,3$, the identity $2s+1=\dim_\mathbb R$ fails on the first two rows ($2\neq1$ and $4\neq2$), and the article's own sentence "the three dimensions are $3,2,1$" contradicts its table. A reader who takes the table as the definition will carry $2$ and $4$ into the acceptance table of *What a Group Can Accept*, which explicitly warns against exactly this.

**Fix.** Replace the table with the hub's three carriers — line ($1$), plane ($2$), vector part ($3$) — and add a fourth column for the closure (centre $2$, spinor space $4$ or bispinor $8$, material sector $4$). Keep the state count $2s+1$ in a separate column (or call it "states", not "real dimension"). The sentence on line 10 then reads "$1,2,3$", not "$3,2,1$".

---

## A2. $\mathcal N=2$ arithmetic: one adjoint Weyl is written where the multiplet has two — **arithmetic error, high**

**Where.** `articles_physics/the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.md`, lines 52–58, 62–64, and check 3 at line 76.

**The text.**

> "The $\mathcal N=2$ vector multiplet is one $\mathcal N=1$ vector plus one $\mathcal N=1$ chiral multiplet in the adjoint: one gauge field, **one adjoint Weyl fermion**, and one complex adjoint scalar."

and

$$
b_0^{\mathcal N=2}=\frac{11}{3}C_A-\frac23C_A-\frac13C_A=\frac83C_A=2C_A\ \checkmark
$$

with "the adjoint Weyl" contributing $-\frac23C_A$.

**The check.** An $\mathcal N=1$ vector multiplet contains a gauge field and **one** adjoint Weyl fermion. An $\mathcal N=1$ chiral multiplet contains **one** adjoint Weyl fermion and one complex adjoint scalar. The $\mathcal N=2$ vector multiplet is the sum, so it has **two** adjoint Weyl fermions, not one. The fermion term is therefore $2\cdot(-\frac23C_A)=-\frac43C_A$, and

$$
b_0^{\mathcal N=2}=\frac{11}{3}C_A-\frac43C_A-\frac13C_A
=\frac{11-4-1}{3}C_A=\frac63C_A=2C_A .
$$

The printed line is wrong twice: the coefficient of $C_A$ should be $-\frac43$, not $-\frac23$, and $\frac83\neq2$. The scalar term $-\frac13C_A$ (from $T_Sn_s=2C_A$) is correct.

**Why it matters.** The article's stated method is "two exact theorems and two integrals over-determine three numbers, and the redundancy closes". The $\mathcal N=2$ row is one of the two exact anchors; as printed, it does not close. A reader who checks the line finds the check failing exactly where the article says a failure would be caught.

**Fix.** "one gauge field, **two** adjoint Weyl fermions, and one complex adjoint scalar"; the display becomes $\frac{11}{3}-\frac43-\frac13=2$; check 3 becomes the same. The surrounding argument (the scalar's $-\frac13$ is predicted) is unchanged and becomes stronger.

---

## A3. Background-field split: the ghost's share is $\frac13C_A$, not $\frac16C_A$ — **arithmetic/bookkeeping error, high**

**Where.** `articles_physics/the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.md`, line 43, against check 4 at line 70.

**The text.** Line 43:

> "The ghost's share of it is $\frac16C_A$ — the gluon-and-ghost article computes it — and the remaining $\frac{21}{6}C_A$ is the quantum-gluon loops' and the vertex's."

Check 4, same article, line 70:

> "$\frac{10}{3}+\frac13=\frac{11}{3}$ in the background scheme's bookkeeping."

**The contradiction.** $\frac{10}{3}+\frac13=\frac{11}{3}$ is the standard background-field split: the quantum-gluon self-energy contributes $\frac{10}{3}C_A$ and the ghost loop $\frac13C_A$. Line 43 says the ghost is $\frac16C_A$ and the remainder $\frac{21}{6}=\frac72C_A$. Both cannot be true. The $\frac16$ is the **ordinary-quantisation** ghost share computed in `the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.md` (line 52: $-\frac{2}{3d}C_A\to-\frac16C_A$ at $d=4$); the background-field ghost has a different vertex and its share is $\frac13C_A$. The article has imported the ordinary number into the background split.

**Why it matters.** The article's whole point is that the background self-energy is one gauge-invariant object whose split is bookkeeping. A split that says $\frac16+\frac{21}{6}$ in one paragraph and $\frac13+\frac{10}{3}$ in its own check is not bookkeeping; it is two different splits under one name. The total $\frac{11}{3}$ is unaffected.

**Fix.** Line 43: "The ghost's share of it is $\frac13C_A$ ... and the remaining $\frac{10}{3}C_A$ is the quantum-gluon loops'." Add one clause distinguishing the background ghost ($\frac13$) from the ordinary ghost ($\frac16$), since the linked article computes the latter.

---

## A4. The acceptance table contradicts its own text for $\mathrm U(1)$ and $\mathrm{SU}(3)$ — **conceptual inconsistency, high**

**Where.** `articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md`, table at lines 28–33, text at lines 38–40.

**The text.** The table's electromagnetic row says the scalar and spinor carriers are **declined**:

| force | $n=1$ (spin 0) | $n=2$ (spin 1/2) | $n=3$ (spin 1) |
|---|---|---|---|
| strong $\mathrm{SU}(3)$ | declined — no fundamental singlet | accepted, triplet | accepted, octet |
| electromagnetic $\mathrm U(1)$ | declined | declined in the sector's own right | accepted |

The prose immediately below says the opposite for $\mathrm U(1)$:

> "Its matter — spin $0$ and spin $\tfrac12$ — is **not declined**, it is *external*: the charged scalar and the electron are other sectors' carriers carrying a $\mathrm U(1)$ charge."

And for $\mathrm{SU}(3)$:

> "Its four spin-$0$ actions are therefore *effective* ... **The spin-$\tfrac12$ slot is not declined** — the triplet accepts it."

**The contradiction.** The table's verdict and the paragraph's verdict are different for the same cells. The table says "declined"; the text says "not declined, external" (and for $\mathrm{SU}(3)$, "effective"). The article's own four-cause table later distinguishes "the group declines" from "the write cannot be made" and "the filing was not needed"; the acceptance table is supposed to be the first cause only. It is not: it mixes the first with the fourth.

There is a second, smaller error in the same row. "No fundamental singlet" is not a statement about $\mathrm{SU}(3)$: $\mathrm{SU}(3)$ *has* a singlet (the trivial representation, dimension $1$); what it does not have is a one-dimensional **fundamental** (its fundamental is the triplet, dimension $3$). A colour-singlet scalar is a perfectly admissible field; it is simply not coloured, so it is not a scalar *gluon*. The table's "$n=1$" column is the scalar carrier, and the matching condition as stated ("the group has a representation of dimension $n$") accepts it for every group.

**Why it matters.** This is the article that states the filter the rest of the category uses. If the table says $\mathrm U(1)$ declines the scalar and the text says it does not, the filter is not a function of the group alone; the reader cannot tell whether "declined" means "no representation" or "not written in this sector". The article's own thesis — "the group decides which carriers exist for it" — requires the first meaning.

**Fix.** Reserve **declined** for "no *irreducible* representation of that dimension and reality type exists" (e.g. $\mathrm U(1)$ has no two-dimensional irreducible representation, so the spinor is genuinely declined; a reducible pair of one-dimensional representations is two scalars, not one spinor). Mark the $\mathrm{SU}(3)$ scalar and the $\mathrm U(1)$ scalar as **external** or **not written in this sector**, not declined. Replace "no fundamental singlet" with "the fundamental is the triplet; the singlet is not a coloured scalar". This also makes the four-cause table and the acceptance table agree, and it makes the condition on line 18 say "irreducible" explicitly.

---

## A5. The thermal $\beta$ is a time used as a length — **dimensional inconsistency, high**

**Where.** `articles_physics/the-local-thermal-structure-kb-as-the-scale-of-imaginary-time.md`, lines 14, 38–43; `articles_physics/covariant-local-equilibrium-and-tolman-temperature.md`, lines 124–131 and the summary line 299; `articles_physics/the-matsubara-thermal-formalism-in-biquaternionic-form.md`, lines 8, 63–67; `articles_physics/the-kms-condition-and-the-biquaternion-framework.md`, lines 10, 34, 40.

**The convention.** The category's action article `the-lagrangian-of-a-model-four-declarations-fix-one-density.md` (line 57) states: "$d^4r_\Phi=dr'_t\,dr_x\,dr_y\,dr_z$, four lengths — the fourth coordinate is the length $r'_t=ct'$ and not a time". The material time is a length.

**The text.** The thermal articles write

$$
\beta=\frac{1}{2\pi k_BT},\qquad r'_t\mapsto r'_t+i\beta,
$$

and *Covariant Local Equilibrium* line 131 says "$\beta$ is the imaginary-time circumference and it carries the dimension of length, because $r'_t$ is a length in this corpus and the KMS shift is $r'_t\mapsto r'_t+i\beta$." But $\frac{1}{2\pi}k_BT)$ has dimension **time**, not length. The length is $c\beta=c/(2\pi k_BT)$, which the same articles also write. The sentence "the thermal circle has circumference $\beta$ *in the coordinate $r'_t$*" (Local Thermal Structure line 40) is therefore dimensionally impossible: a circumference in a length coordinate is a length, and $\beta$ is a time.

The formula in *Covariant Local Equilibrium* line 124, $\beta=mc/(2\pi\nu_mk_BT)$, is consistent with $\beta=\frac{1}{2\pi}k_BT)$ if $\nu_m=mc$ is the mass **wave number** (inverse length), which is the corpus's convention (`the-lagrangian-of-a-model...` line 57 defines $\nu_m=m_0/(2\pi)$ with $m_0=mc$, so $\nu_m$ is an inverse length). The formula gives a time; the prose calls it a length.

**Why it matters.** The KMS shift is the definition of the thermal circle. If the coordinate is $r'_t$ (a length), the shift must be $i c\beta$; if the shift is $i\beta$, the coordinate must be $t=r'_t/c$. The two choices differ by the factor $c$ that the category's action article insists on keeping. The error propagates to the Matsubara frequencies: $\omega_n=2\pi n/\beta$ is a frequency (inverse time), and it is the correct conjugate to $t$, not to $r'_t$; written as the conjugate to $r'_t$, it is an inverse length and the Fourier exponent is dimensionally wrong. The numerical checks ($c\beta$ vs $\beta c$) pass because they compare the same length to itself; they do not catch the coordinate mismatch.

**Fix.** Choose one convention and state it once:
- **(a)** Keep $r'_t$ as the length coordinate. Define the thermal period as $\beta_L:=c\beta=c/(2\pi k_BT)$ (a length), write the KMS shift $r'_t\mapsto r'_t+i\beta_L$, and write the Matsubara frequencies as $2\pi n/\beta_L$ (inverse length).
- **(b)** Keep $\beta=\frac{1}{2\pi}k_BT)$ as the time. Use the time coordinate $\tau=r'_t/c$ for the thermal circle, $r'_t\mapsto r'_t+i c\beta$, and keep $\omega_n=2\pi n/\beta$ (inverse time).

Either repair is local to the thermal articles; the rest of the category is unaffected.

---

## A6. The invariant-density sign paragraph expands on the wrong generators — **error of fact, medium–high**

**Where.** `articles_physics/the-invariant-density-which-pairing-the-action-can-integrate.md`, line 159 (and the echo at line 221, and the notation row at line 245).

**The text.** Line 159:

> "$-\tfrac14\sum_aF_aF_a$ is what $-\tfrac12\operatorname{tr}(F^2)$ becomes after expanding on **anti-Hermitian** $G_a$ ... with $G_a^\dagger=-G_a$ the norm is $n_a=\operatorname{tr}(G_a^\dagger G_a)=-\operatorname{tr}(G_a^2)$, so $-\tfrac12\operatorname{tr}(F^2)=+\tfrac12\sum_an_aF_a^2>0$, while $-\tfrac14\sum_aF_a^2<0$. It is the coefficient form that is built for Hermitian $t_a$."

**The check.** Expand $F=\sum_aF_aG_a$ with anti-Hermitian $G_a$ and $\operatorname{tr}(G_aG_b)=-n_a\delta_{ab}$. Then

$$
-\tfrac12\operatorname{tr}(F^2)=+\tfrac12\sum_a n_aF_a^2 .
$$

The article's own table gives $n_a=2$ on the fourteen and $n_a=12$ on the corner (line 244). So the expansion is $\sum_{a=1}^{14}F_a^2+6F_{15}^2$, **not** $-\tfrac14\sum_aF_a^2$. The coefficient $-\tfrac14$ is what the same expression becomes on **Hermitian** generators $t_a$ with $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$:

$$
-\tfrac12\operatorname{tr}(F^2)=-\tfrac12\sum_{a,b}F_aF_b\operatorname{tr}(t_at_b)
=-\tfrac14\sum_aF_a^2 .
$$

The sentence after the colon says exactly this ("It is the coefficient form that is built for Hermitian $t_a$"), so the phrase "after expanding on anti-Hermitian $G_a$" is the error: it should be "after expanding on Hermitian $t_a$". The notation row at line 245, "$-\tfrac12\operatorname{tr}(\sum FF)$, equal to $-\tfrac14\sum_aF_aF_a$", is true only in the Hermitian-normalised basis; it needs that qualifier, otherwise it contradicts the positivity statement two lines above it.

**Why it matters.** This is the article that fixes the sign and the basis for the whole category. A reader who expands on the printed anti-Hermitian arrays and uses $-\tfrac14\sum F_a^2$ gets a negative Euclidean density, which the article itself calls wrong. The repair is one word, but the word is load-bearing.

**Fix.** Line 159: "after expanding on **Hermitian** $t_a$ (with $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$)" and, if the anti-Hermitian expansion is wanted, give it explicitly as $+\tfrac12\sum n_aF_a^2$. Line 221: "what goes wrong is the coefficient form $-\tfrac14\sum F_aF_a$ when it is used with anti-Hermitian generators" rather than "on anti-Hermitian generators". Line 245: add "in the Hermitian-normalised basis $t_a$".

---

## A7. The action measure is written two ways, and six articles omit the $1/c$ — **convention inconsistency, medium**

**The canonical form.** `the-complete-action-of-a-model-the-integral-of-any-density.md` and `the-lagrangian-of-a-model-four-declarations-fix-one-density.md` both write

$$
S=\frac1c\int_\Omega d^4r_\Phi\,\mathcal L,
\qquad d^4r_\Phi=dr'_t\,dr_x\,dr_y\,dr_z\ \text{(four lengths)}.
$$

The $1/c$ is not decoration: $[\mathcal L]=ML^{-1}T^{-2}$ (energy density) and $[d^4r_\Phi]=L^4$, so $[\mathcal L\,d^4r_\Phi]=ML^3T^{-2}$, which is not an action; the $1/c$ supplies the missing $TL^{-1}$.

**The two writings in the category.**

| article | line | writing | status |
|---|---|---|---|
| The Invariant Density | 21 | $S=\int d^4r\,\mathcal L$, "$d^4r$ the measure of the frame article" | missing $1/c$ (the frame article's measure is $d^4r_\Phi$) |
| Two Filters That Never Meet | 29 | $S=\int d^4r\,\mathcal L$ | missing $1/c$ (or undefined $d^4r$) |
| Noether's Theorem | 163 | $\delta S=\int[\cdots]d^4r$ | missing $1/c$ |
| Schwinger–Dyson / Ward–Takahashi | 142 | $QS=\int d^4r\,\langle\nabla,J\rangle$ | missing $1/c$ |
| The Lagrangian Method (notation table) | 310 | $S=\int\mathrm d^4r\,\mathcal L$ | missing $1/c$ |
| Five Steps from a Lagrangian | 60 | $S=\int d^4r\,[\cdots]$ | missing $1/c$ (article calls the display "schematic") |
| Stress–Energy | 46 | $S=\int\mathcal L\,d^4r$, **$d^4r=c\,dr'_t\,dr_x\,dr_y\,dr_z$** | correct, but $d^4r$ here is the older time measure $d^4x$, not the corpus's $d^4r_\Phi$ |
| The Action From the Density on a Frame | 41 | $\delta S=\int d^4r_\Phi\sqrt{\lvert g\rvert}\,\Theta\,\delta g$ | missing $1/c$ in the variation, while the action on line 15 has it |

**Why it matters.** A current, a stress tensor and a variational derivative are defined by the coefficient of the variation. If one article's $S$ carries $1/c$ and another's does not, the two currents differ by $c$. The Helmholtz condition is insensitive to an overall constant, so *Two Filters* survives; the Noether current and the Schwinger–Dyson source term do not.

**Fix.** State once in the category: "$d^4r$ without a subscript is the older measure $d^4x=c\,d^4r_\Phi$; the corpus's measure is $d^4r_\Phi$ and carries $1/c$." Then either replace the six $S=\int d^4r\,\mathcal L$ by $S=(1/c)\int d^4r_\Phi\,\mathcal L$, or add the sentence "here $d^4r=d^4x$" to each. Fix the frame-variation line 41 to carry $1/c$.

---

## A8. Garble in the spin-statistics article — **wording error, low**

**Where.** `articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.md`, line 46.

**The text.** "The rotation group is the quotient of $SU(2)$, which is $SU(2)$, by $\{\pm e_t\}$."

**The fix.** "The rotation group is the quotient of $SU(2)$ by $\{\pm e_t\}$, which is $SO(3)$." The sentence as printed is either circular or missing its predicate; the surrounding argument (the kernel of the covering) is correct.

---

## A9. Thirty-two `§*...*` pointers do not match a heading — **reference hygiene, low**

**The check.** Every `§*X*` was compared with the set of all `##`/`###`/`####` headings in `articles_physics`, `articles_maths` and `articles_internal`. Thirty-two occurrences name a string that is not a heading anywhere. Most are **truncated forms** of a real heading; a few point to a bold paragraph lead.

**The pattern.** The heading is "The Connected Generating Functional" and the pointer is "§*The Connected Functional*"; the heading is "The Counterterm Is Local, and the Term List Is Why" and the pointer is "§*The Counterterm Is Local*"; the heading is "What $b_0$ Buys Without the Subtraction" and the pointer is "§*What $b_0$ Buys*"; the heading is "Four Regulators and What Each Preserves" and the pointer is "§*Four Regulators*". The corpus's own convention is that `§*Title*` names the section verbatim; a truncated pointer is a dangling reference.

**Full list (file:line: pointer).**

| file | line | pointer |
|---|---|---|
| the-invariant-density-... | 73 | §*Where positivity is a statement at all* |
| the-lagrangian-of-a-model-... | 184 | §*The relativistic field* |
| the-lagrangian-of-a-model-... | 191 | §*The boundary term* |
| the-lagrangian-of-a-model-... | 369 | §*The canonical tensor* |
| the-lagrangian-of-a-model-... | 412 | §*The stationary-action principle* |
| the-lagrangian-of-a-model-... | 524 | §*The reality condition* |
| hamiltonian-field-theory-... | 10 | §*The Generic Case* |
| noethers-theorem-... | 81 | §*A caution on the $i r'_t$ convention* |
| noethers-theorem-... | 167 | §*The boundary term* |
| noethers-theorem-... | 569 | §*The Dirac field* |
| the-covariant-derivative-... | 308 | §*The Covariant Square* |
| connection-curvature-... | 251 | §*Where Each Identity Enters* |
| the-yang-mills-equation-... | 285 | §*Covariant Conservation* |
| the-mode-expansion-... | 191 | §*The Postulate and the Ledger* |
| the-chain-after-the-action-... | 33 | §*The Connected Functional* |
| the-expectation-value-... | 122 | §*The One-Point Function* |
| the-expectation-value-... | 130 | §*The Regulator and the Subtraction* |
| the-generating-functional-... | 28 | §*The Correlator and the Division* |
| the-generating-functional-... | 28, 89 | §*The Taylor Expansion* |
| the-regulator-and-the-subtraction-... | 32, 38, 121 | §*The Counterterm Is Local* |
| the-regulator-and-the-subtraction-... | 84 | §*The diagonal statement* |
| the-regulator-and-the-subtraction-... | 139 | §*Four Regulators* |
| the-regulator-and-the-subtraction-... | 145 | §*What $b_0$ Buys* |
| scheme-dependence-... | 131 | §*What a Change of Scheme Does Not Change* |
| the-conformal-anomaly-... | 142 | §*The Chiral Pair and the Mass* |
| the-conformal-anomaly-... | 288 | §*What the Multiplicity Means* |
| criterion-for-a-fluid-equation-... | 214 | §*State* |
| criterion-for-a-fluid-equation-... | 331 | §*How the Equations Are Built* |
| the-modular-hamiltonian-... | 154 | §*The Modular Reading* |
| the-two-fluid-model-... | 234 | §*The two stress equations* |

**Fix.** Replace each with the full heading, or change the pointer to plain emphasis if it names a bold paragraph lead rather than a section. This is a mechanical pass; it does not change the physics.

---

## A10. Filename slugs that no longer match the title — **maintenance, low**

**The check.** For each of the 136 files the H1 was slugified and compared with the filename. About fifteen differ substantively; the rest differ only by apostrophes, math symbols or dashes.

**Substantive stale slugs.**

| filename | current H1 |
|---|---|
| `which-terms-survive-and-what-invariance-cannot-decide-a-linear-condition-and-the-coefficients-it-leaves-open.md` | *Which Terms Survive, and What Invariance Cannot Decide: A Linear Condition and the Coefficients It Leaves Open* |
| `a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.md` | *A Matrix-Valued Charge Cannot Be Contracted: Three Couplings and the Operation the Matrix Rung Uses Instead* |
| `the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.md` | *The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude* |
| `the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables.md` | *The Leading Order: Tree Diagrams as the Stationary Phase, and the Ladder to the Observables* |
| `wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.md` | *Wilsonian Blocking as a Quantum Channel: Fixed Points Are Isometries and Entropy Is Not Monotone in Scale* |
| `one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.md` | *One Number, One Line: Turning a Single Imported Coupling into Every Scale in the Phase* |
| `the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.md` | *The Effective Action: The Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion* |
| `integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.md` | *Integrating Out, Matching and the Dictionary: From One Member of the Family to Another* |
| `bosonization-in-two-dimensions-in-biquaternionic-form.md` | *Bosonization in Two Dimensions in Biquaternionic Form* |
| `the-background-field-method-...-the-invariant-effective-action.md` | *... the Gauge-Invariant Effective Action* |
| `criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination.md` | *Criterion for a Fluid Equation: One Polar Coordinate's Euler–Lagrange Equation, Not a Combination* |
| `curies-law-for-the-bloch-radius-expansion-error-and-saturation.md` | *Curie's Law for the Bloch Radius: Expansion, Error and Saturation* |
| `relativistic-wigner-function-and-quantum-kinetics.md` | *The $\frac{1}{2\pi}$ Expansion of the Wigner Function: The Kinetic Equation and Its Relativistic Bookkeeping* |
| `the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.md` | *The Second Coefficient: Why $b_0$ and $b_1$ Are Scheme-Independent* |
| `the-coefficient-across-su-n-a-table-at-seven-group-ranks.md` | *The Coefficient Across $\mathrm{SU}(n)$: A Table at Seven Group Ranks* |

The last three are benign (math stripped by the slug), but the first twelve are not: the filename advertises a title the article no longer has. The links work because the menu and the cross-references use the filename; the cost is editing and search. **No change is recommended in this review** (renaming would require a corpus-wide link pass), but the list should be kept until the next global rename.

---

## A11. Stray emphasis markup in *The Carrier Roster* — **formatting, low**

**Where.** `articles_physics/the-carrier-roster-three-spins-and-no-fourth.md`, line 58.

**The text.**

> "One caution about the word *no fourth*.** The absence is of a **fundamental carrier."

The `*no fourth*.**` is a mis-nested italic/bold pair: it renders "no fourth" in italics, then opens a bold span on "The absence is of a " and closes it before "fundamental", leaving "fundamental carrier" unbolded. The intended sentence is "**No fourth.** The absence is of a **fundamental carrier**." Fix the two markers.

---

## A12. `\frac{1}{2\pi}` in *The Coordinates of an Approximation* — **symbol inconsistency, low**

**Where.** `articles_physics/the-coordinates-of-an-approximation-ratios-not-parameters.md`, lines 18, 23, 29, 41, 67.

**The text.** The six-coordinate table uses "$\frac{1}{2\pi}$ over the action of the configuration" and "$\frac{1}{2\pi}/(2\pi\,\partial S)$"; the prose uses "$\frac{1}{2\pi}\to0$" and "$\frac{1}{2\pi}/(2\pi\partial S)$".

**The convention.** The category's chain article states the rule explicitly (`the-chain-after-the-action-...`, line 64): "the corpus's symbol is $\frac{1}{2\pi}$ throughout; $\frac{1}{2\pi}$ appears in no display of this chain". The generating-functional article says the same at line 46. The plan's notation rule is "Never $\frac{1}{2\pi}$; always $\frac{1}{2\pi}$". This article is the one place in the category that uses the forbidden symbol as a working variable.

There is also a possible factor-of-$2\pi$ in the ratio. If $\frac{1}{2\pi}=\frac{1}{2\pi}$ is the action per radian, the adiabatic ratio "action quantum over the action's variation over one wavelength" is $\frac{1}{2\pi}/(2\pi\,\partial S)$ only if $\partial S$ is the action per unit phase; if $\partial S$ is the action per wavelength, the denominator should be $\partial S$, not $2\pi\partial S$. The article does not define $\partial S$, so the display is ambiguous as well as off-convention.

**Fix.** Replace $\frac{1}{2\pi}$ by $\frac{1}{2\pi}$ everywhere in the article, and define $\partial S$ once (action per wavelength or per radian) so that the $2\pi$ is either justified or removed. This is a symbol pass, not a physics change.

---

## A13. Title style against the plan's title rules — **style, low, not applied**

**The check.** The plan's title rules ban, among others, "The X and the Y", "The X: <narrative clause>", "The X Is Not a Y", and titles that need the article to be understood. The category's titles systematically use these forms: "The Invariant Density: Which Pairing the Action Can Integrate", "Two Filters That Never Meet: Invariance and Helmholtz's Conditions", "The Lagrangian of a Model: Four Declarations Fix One Density", "The Thermal Circle: Inverse Temperature Is an Inverse Time", "The Chemical Potential Is the Phase's Frequency", "The Gibbs Path Is Not a Group Orbit", "When a Limit Is Not a Corner: One-Sided, Void, Swallowed and Reversed". A full retitling is a plan-level decision and is **not** proposed here; the note is recorded so that the next title pass is not surprised by the count.

---

## A14. A display repeated verbatim — **redundancy, low**

**Where.** `articles_physics/causal-dissipative-fluid-physics-in-biquaternionic-form.md`, lines 12 and 58.

**The text.** The three Israel–Stewart equations
$$
\tau_{\Pi}\frac{d\Pi}{d\tau}+\Pi=-\zeta\theta,\qquad
\tau_{\pi}\frac{d\pi_{k\jmath}}{d\tau}+\pi_{k\jmath}=-2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},k\jmath},\qquad
\tau_{q}\frac{dq_{\imath}}{d\tau}+q_{\imath}=-\kappa_{\mathrm{th}}\partial_{\imath}T
$$
appear identically in the Introduction (line 12, with no preceding derivation) and again in the body (line 58, where the relaxation-time construction is introduced). The second is the one the article needs; the first is a preview that costs a display and adds no statement.

**Fix.** Replace the Introduction display with a one-sentence forward reference ("the algebraic relations of the first-order theory become the three relaxation equations of §*...*"), or delete it. Not a physics change.

---

## What passed

These were checked and are clean; they are recorded so that a later reader does not re-run them.

| check | result |
|---|---|
| menu links vs on-disk sources | 136/136; the "missing" names are the `.html` targets of `.md` sources, as expected |
| H1 present in every file | 136/136 |
| required sections (`Introduction`, `Summary`, `Summary of Notation`, `Further Reading`) | 136/136 |
| internal links (normalised `.html`→`.md`, checked in `articles_physics`, `articles_physics_simplified`, `.`) | no broken targets; the four regex hits are LaTeX brackets `](f\tilde{\Xi})` and `](\omega)`, not links |
| `\square` / `\blacksquare` outside code | 0 |
| banned `\begin{align}` / `\begin{array}` | 0 (`\begin{aligned}` inside `$$` only, which the plan allows) |
| unpaired `$` (after removing `$$` and `\$`) | 0 |
| duplicate paragraphs (≥160 chars) within an article | one verbatim display repeated: *Causal Dissipative Fluid Physics*, lines 12 and 58 (see A14) |
| `2\pi` vs `\frac{1}{2\pi}` | the chain and generating-functional displays use $\frac{1}{2\pi}$; $\frac{1}{2\pi}$ occurs only in *The Coordinates of an Approximation* (A12) and in two meta-sentences that forbid it |
| raised indices / unit metric | the fluid and frame displays use all-low indices and $\delta_{\imath\jmath}$ with all $+1$; the QFT loop articles use the standard $g^{\mu\nu}$, which is the literature's notation and not the algebra's component spelling |

**Numbers re-computed and found correct.**

- $b_0$ content meter: $T_Sn_s=4,8,16$ gives $34/3,32/3,28/3$ and $1/g^2(M_P)=5.904,5.637,5.104$; the step per doubling $0.2667$ in $1/g^2$; the two-loop bracket $0.00462\,b_1/b_0=1.7\%$–$7.4\%$.
- $b_1$ pure Yang–Mills: $\mathrm{SU}(3)=102$, $\mathrm{SU}(4)=544/3=181.333$; NSVZ $\mathrm{SU}(3)$: $3C_A=9$, $b_0=11$; $\mathrm{SU}(4)$: $b_0=44/3$.
- $\mathrm{SU}(n)$ uniform content: $b_0=17n/6$; table $5.667,8.5,11.333,14.167,17,28.333$; d.o.f. $3n^2+4n-2$ at $n=4$ gives $62$; $g_*$ gives $60$; $n=1$ row $0$ against formal $17/6$ is explained.
- Standard Model census: $4+8+17+18=47$, $47+2=49$, $47+6=53$, $47-27=20$, $18+1=19$.
- Current algebra: $\varrho=1.3$, $\theta_{\mathrm{rpd}}=0.9$ gives $J=2.42192\,ie_t+1.73481\,\vec e_x$ and $\langle J\rangle_\natural=-2.8561$; $\theta_{\mathrm{axr}}=1.2$ gives $\vec u_s=0.932039\,\vec e_x+0.362358\,\vec e_z$.
- Tolman check: $T_0=8.4465\times10^{-31}$ at $c=1$, $T=5.631\times10^{-31}$ at $c=1.5$, $Tc=300$ at both.
- Bogoliubov coset dimensions: $O(2n)/U(n)$ has $n(n-1)$; $Sp(2n,\mathbb R)/U(n)$ has $n(n+1)$.
- Entropy production: $\zeta\theta^2=0.025$, $2\digamma\sigma^2=0.120$, $\kappa(\partial T)^2/T=0.010$, sum $0.155$, divided by $T=2$ gives $0.0775$.
- Determinant on the fibre: $\Gamma_1=\tfrac12\log\kappa^8=4\log\kappa$ per mode, eight times a real scalar.
- Functional determinant: $\log\det=-\zeta'(0)$, $\zeta(s)=\sum\eta^{-s}$, heat-kernel $a_{d/2}$; the Gaussian and the $\tfrac12$ are consistent.

---

## Outside the category, but found in the same pass

**The primordial complete Lagrangian's constant count is inconsistent.** `articles_physics/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.md` says "ten constants" in the Introduction (line 16) and Summary (line 164), but its ledger (line 132) says "Fifteen parameters in the eleven rows, one in the fixing, and one in no row: seventeen", and its closure (line 143) writes $\{g_4\}\cup\{\mu_\Xi,\mu_s\}\cup\{\lambda_1,\dots,\lambda_4\}\cup\{y,y'\}=15$. The Yukawa article resolves the ambiguity: the block has **three** physical numbers above $M_{\mathrm{VR}}$ and eight below, so the phase's count is **ten** and the broken-phase count is fifteen. The ledger and the closure should use ten (and twelve with the fixing and the angle), not fifteen/seventeen. This belongs to the PMEFT owner, not to the Generic Model review; it is recorded here because the Generic Model's *Complete Action* articles inherit the count.

---

## Recommended order of repair

1. **A1, A2, A3, A4** — factual/definitional; fix before the one-loop and acceptance sections are quoted.
2. **A5** — choose the thermal convention once; the repair is local to four articles.
3. **A6, A7** — sign and measure; apply in one copy-edit pass because both touch many displays.
4. **A8–A12, A14** — wording, pointers, slugs, markup, symbol, repeated display; mechanical.
5. **A13** — a plan-level title decision, not a review action.
6. **Outside-category primordial count** — hand to the PMEFT owner.

*No article was edited in this review. The record is complete; the next step is a decision on which of A1–A14 to apply.*
