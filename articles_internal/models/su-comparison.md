# Seven Pure SU(n) Models Compared: Bosons, Fermions, Weyl Fields, and $b_0$

*Status of this note.* A single table set for the same construction at $n=1,2,3,4,5,6,10$. **Pure** means one carrier $\mathbb C^n$, one group $\mathrm{SU}(n)$, one coupling, and no second factor — it does **not** mean pure Yang–Mills, because every row below carries matter. The rule that defines the scan is stated once and never varied:

$$
\text{content at } n:\quad n\ \text{Dirac fermions in the fundamental},\quad \text{one real adjoint scalar},\quad \text{one real singlet}.
$$

Only $n=4$ is the corpus's model. The other rows are the rule evaluated, not theories of anything observed.

## 1. Group Data

| $n$ | carrier | generators $n^2-1$ | rank $n-1$ | fundamental self-conjugate? | minimal legal content |
| --- | --- | --- | --- | --- | --- |
| $1$ | $\mathbb C$ | $0$ | $0$ | trivially | $\mathbf1$ (nothing to pair) |
| $2$ | $\mathbb C^2$ | $3$ | $1$ | **yes**, $\mathbf2\cong\bar{\mathbf2}$ | $2\cdot\mathbf2=4$ Weyl (Witten parity) |
| $3$ | $\mathbb C^3$ | $8$ | $2$ | no | $\mathbf3\oplus\bar{\mathbf3}=2$ Weyl |
| $4$ | $\mathbb C^4$ | $15$ | $3$ | no | $\mathbf4\oplus\bar{\mathbf4}=2$ Weyl |
| $5$ | $\mathbb C^5$ | $24$ | $4$ | no | $\mathbf5\oplus\bar{\mathbf5}=2$ Weyl |
| $6$ | $\mathbb C^6$ | $35$ | $5$ | no | $\mathbf6\oplus\bar{\mathbf6}=2$ Weyl |
| $10$ | $\mathbb C^{10}$ | $99$ | $9$ | no | $\mathbf{10}\oplus\bar{\mathbf{10}}=2$ Weyl |

## 2. Bosons, Fermions, Weyl Fields, Scalars

| $n$ | gauge bosons | Weyl fields | fermion states | Dirac fermions | real scalars | on-shell d.o.f. | thermal weight $g_*$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $1$ | $0$ | $2$ | $4$ | $1$ | $1$ | $5$ | $4.5$ |
| $2$ | $3$ | $4$ | $8$ | $2$ | $4$ | $18$ | $17$ |
| $3$ | $8$ | $6$ | $12$ | $3$ | $9$ | $37$ | $35.5$ |
| $4$ | $\mathbf{15}$ | $\mathbf{8}$ | $\mathbf{16}$ | $\mathbf{4}$ | $\mathbf{16}$ | $\mathbf{62}$ | $\mathbf{60}$ |
| $5$ | $24$ | $10$ | $20$ | $5$ | $25$ | $93$ | $90.5$ |
| $6$ | $35$ | $12$ | $24$ | $6$ | $36$ | $130$ | $127$ |
| $10$ | $99$ | $20$ | $40$ | $10$ | $100$ | $338$ | $333$ |

Each column is a single formula, which is the reason the table is worth printing:

$$
\text{bosons}=n^2-1,\qquad
\text{Weyl}=2n,\qquad
\text{Dirac}=n,\qquad
\text{scalars}=n^2,
$$

$$
\text{d.o.f.}=2(n^2-1)+4n+n^2=3n^2+4n-2,
\qquad
g_*=2(n^2-1)+n^2+\tfrac78\cdot 4n=3n^2+\tfrac72n-2 .
$$

**The fermion count, stated once.** One Weyl field is two on-shell states — its helicity and the conjugate's — so $2n$ Weyl fields are $4n$ states, and $n$ Dirac fields at four states each give the same $4n$. At $n=2$ the four Weyl fields are four doublets, which is two Dirac pairs: parity allows them and the declared content uses them. The colour index is *not* multiplied in a second time: it is carried by $N_f$ in the coefficient, and the state count is the one the thermal weight needs. That is a choice, and the only place in the table where a sector is counted without its colour factor; multiplying it in would give $8n$ fermion states, $3n^2+8n-2$ for the d.o.f. and $\tfrac{19}{4}n^2-2$ for $g_*$, which at $n=4$ is the $110$ and $102$ often quoted. Nothing in $b_0$ depends on which is used, because $T_RN_f$ carries the weight already.

## 3. The Coefficient

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s ,
\qquad C_A=n,\quad T_R=\tfrac12,\quad N_f=n,\quad T_Sn_s=n .
$$

| $n$ | gauge $+\tfrac{11}{3}n$ | fermion $-\tfrac23n$ | scalar $-\tfrac16n$ | total $b_0$ | $17n/6$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0$ | $0$ | $0$ | $\mathbf{0}$ | $17/6=2.833$ ✗ |
| $2$ | $22/3=7.333$ | $-4/3=-1.333$ | $-1/3=-0.333$ | $\mathbf{17/3=5.667}$ | $17/3$ ✓ |
| $3$ | $11$ | $-2$ | $-1/2=-0.5$ | $\mathbf{17/2=8.5}$ | $17/2$ ✓ |
| $4$ | $44/3=14.667$ | $-8/3=-2.667$ | $-2/3=-0.667$ | $\mathbf{34/3=11.333}$ | $34/3$ ✓ |
| $5$ | $55/3=18.333$ | $-10/3=-3.333$ | $-5/6=-0.833$ | $\mathbf{85/6=14.167}$ | $85/6$ ✓ |
| $6$ | $22$ | $-4$ | $-1$ | $\mathbf{17}$ | $17$ ✓ |
| $10$ | $110/3=36.667$ | $-20/3=-6.667$ | $-5/3=-1.667$ | $\mathbf{85/3=28.333}$ | $85/3$ ✓ |

**Why the pattern is linear, and what that does and does not prove.** Every term carries one factor of $n$ — the adjoint gives $C_A=n$ and $T_Sn_s=n$, and the rule gives $N_f=n$ — so

$$
b_0=\frac{11}{3}n-\frac{4}{3}\cdot\tfrac12\cdot n-\frac16 n
=\frac{22n-4n-n}{6}=\frac{17n}{6} .
$$

With $b_0=\tfrac{17}{6}n$, the step between consecutive rungs is

$$
\Delta b_0=\frac{17}{6}=2.833 .
$$

The step is identical at every rung because all three terms are linear. The progression is therefore a check on the arithmetic and a statement about the rule, **not** a derivation that $n=4$ gives $34/3$ from anything but the rule itself.

## 4. Where the Rule Stops: $n=1$

The formula $17n/6$ is derived by substituting $C_A=n$, $T_R=\tfrac12$, $T_Sn_s=n$. At $n=1$ two of those substitutions are false:

| constant | value at $n\ge2$ | value at $n=1$ | reason |
| --- | --- | --- | --- |
| $C_A$ | $n$ | $0$ | the adjoint is the singlet; $T(\mathbf1)=0$ |
| $T_R$ | $\tfrac12$ | $0$ | the fundamental is the singlet; $T(\mathbf1)=0$ |
| $T_Sn_s$ | $n$ | $0$ | the adjoint is the singlet again |

So the true $n=1$ coefficient is $0$, and $17/6$ is the rule extrapolated past its domain. **The progression starts at $n=2$.** This is the only row where a naive reading of the table would be wrong, which is why the row is printed.

## 5. Where the Groups Actually Differ

Two rows carry structure the others do not:

| $n$ | what is special | consequence |
| --- | --- | --- |
| $2$ | $\mathbf2\cong\bar{\mathbf2}$; $d^{abc}=0$ | the cubic anomaly vanishes identically and imposes nothing; the count is fixed by Witten parity instead, and the minimal content is *two* doublets, not one pair |
| $1$ | trivial group | no adjoint, no coupling, every index zero; $b_0=0$ |
| $3,4,5,6,10$ | complex fundamental, $d^{abc}\neq0$ | the cubic anomaly cancels only by pairing $\mathbf n$ with $\bar{\mathbf n}$; the minimum is one pair |

**Where the group stops fixing the count, and where it does not.** For $n\ge3$ the Weyl count is $2n$ because the content is $n$ copies of $\mathbf n\oplus\bar{\mathbf n}$, and the pairing is forced by the cubic anomaly. At $n=2$ the anomaly vanishes identically and the count is fixed by Witten parity instead, which forbids only an *odd* number of doublets: the minimum is two doublets, and the declared content doubles that to four, exactly as $n=4$ multiplies the minimum by four. The uniform formula $2n$ therefore holds at every rank, but at $n=2$ it is a declaration where at $n\ge3$ the pairing is a derivation.

## 6. The Primordial Row, Read Against the Rest

| | $n=4$ |
| --- | --- |
| the group | $\mathrm{SU}(4)$, pure: one factor, one coupling |
| the gauge sector | $15$ bosons, $C_A=4$, $+\tfrac{44}{3}$ |
| the matter | $8$ Weyl $=4$ Dirac, $-\tfrac83$ |
| the scalar | one Hermitian $4\times4$, $T_Sn_s=4+0$, $-\tfrac23$ |
| the coefficient | $\tfrac{44}{3}-\tfrac83-\tfrac23=\tfrac{34}{3}=11.333$ |
| the degrees of freedom | $30+16+16=62$ |
| the thermal weight | $60$ |

**Three numbers that are not the model, and are often printed as if they were:**

$$
\text{pure Yang--Mills } \frac{44}{3}
\qquad\text{fermions only, no scalar } 12
\qquad\text{the model } \frac{34}{3}.
$$

The first is the gauge sector alone, the second is the model minus its scalar, and only the third is the model. A statement that "$b_0=44/3$" describes a theory this one is not; a statement that "$b_0=12$" describes a theory with the scalar deleted.

## 7. Checks

| check | statement | result |
| --- | --- | --- |
| the boson count | $n^2-1$ | $0,3,8,15,24,35,99$ |
| the Weyl count | $2n$ | $2,4,6,8,10,12,20$ |
| the Dirac count | $n$ | $1,2,3,4,5,6,10$ |
| the scalar count | $n^2$ | $1,4,9,16,25,36,100$ |
| the d.o.f. | $3n^2+4n-2$ | $5,18,37,62,93,130,338$ |
| the thermal weight | $3n^2+\tfrac72n-2$ | $4.5,17,35.5,60,90.5,127,333$ |
| the gauge term | $\tfrac{11}{3}n$ | $0,\tfrac{22}{3},11,\tfrac{44}{3},\tfrac{55}{3},22,\tfrac{110}{3}$ |
| the fermion term | $-\tfrac23n$ | $0,-\tfrac43,-2,-\tfrac83,-\tfrac{10}{3},-4,-\tfrac{20}{3}$ |
| the scalar term | $-\tfrac16n$ | $0,-\tfrac13,-\tfrac12,-\tfrac23,-\tfrac56,-1,-\tfrac53$ |
| the coefficient | $\tfrac{11}{3}n-\tfrac23n-\tfrac16n$ | $\tfrac{17}{6}n$ for $n\ge2$ |
| the ratios | fermion/gauge, scalar/gauge | $2/11$, $1/22$ at every $n\ge2$ |
| the anomaly | $1(+1)+1(-1)$ per pair | $0$ for $n\ge3$; identically $0$ at $n=2$ |

## 8. Mass Status Above the Breaking Scale

Every table above counts fields. None says which are massive, and above the breaking scale the answer is one line per sector and does not depend on $n$.

| sector | candidate term | verdict | reason |
| --- | --- | --- | --- |
| gauge, $n^2-1$ | $\tfrac12m^2A_{a}A_{a}$ | **forbidden** | the local shift $A\to UAU^{\dagger}+\tfrac{i}{g}U\partial U^{\dagger}$ contributes a piece linear in $A$ that no quadratic term cancels |
| Weyl, $2n$ | $m\,\bar\xi\xi$ | **declined** | $\mathbf n\otimes\bar{\mathbf n}\supset\mathbf1$, so a singlet exists and $m$ is set to zero by hand |
| scalar, $n^2$ | $\mu_\Xi\operatorname{tr}\Xi^2+\mu_s(\operatorname{tr}\Xi)^2$ | **permitted, twice** | two quadratic invariants exist and nothing excludes either |

Three verdicts of three different kinds. The vector's zero is a **theorem**: no coefficient restores it. The fermion's zero is a **choice**: any nonzero coefficient turns the phase into a different one. The scalar's mass is the **absence of an obstruction**: no symmetry, no shift, no locality argument applies. Merging the three is the commonest error these notes are meant to prevent.

### The two scalar masses

A Hermitian $n\times n$ splits as $\Xi=\Xi_0+\tfrac1n(\operatorname{tr}\Xi)\mathbb 1$ with $\Xi_0$ traceless, and

$$
\operatorname{tr}\Xi^2=\operatorname{tr}\Xi_0^2+\frac{1}{n}\bigl(\operatorname{tr}\Xi\bigr)^{2},
$$

so the quadratic form is diagonal in $\mathbf{n^2-1}\oplus\mathbf1$ and the two eigenvalues are separate:

$$
m^2_{n^2-1}=\mu_\Xi,\qquad m^2_{1}=\mu_\Xi+n\mu_s .
$$

The $n$ is $\operatorname{tr}\mathbb 1$; at $n=4$ it is the corpus's $4\mu_s$. There are **two masses, not $n^2$**: the adjoint is degenerate because a single quadratic invariant exists in that channel, and the singlet is split off by $\mu_s>0$, so it is strictly heavier.

| $n$ | adjoint mass$^2$ | singlet mass$^2$ | trace excess |
| --- | --- | --- | --- |
| $2$ | $\mu_\Xi$ | $\mu_\Xi+2\mu_s$ | $2\mu_s$ |
| $3$ | $\mu_\Xi$ | $\mu_\Xi+3\mu_s$ | $3\mu_s$ |
| $4$ | $\mu_\Xi$ | $\mu_\Xi+4\mu_s$ | $4\mu_s$ |
| $5$ | $\mu_\Xi$ | $\mu_\Xi+5\mu_s$ | $5\mu_s$ |

### Why the scalar masses come out similar

"Similar" is two statements of different strength, and they are kept apart here: **within** the adjoint block the masses are identical, and **between** the two blocks they are unforced but not hierarchical.

**The $n^2-1$ are identical, and that is a theorem.** The mass matrix must be a group-invariant quadratic form on Hermitian matrices, and that space is two-dimensional: $\operatorname{tr}\Xi^2$ and $(\operatorname{tr}\Xi)^2$, with $\operatorname{tr}\Xi\Xi^{\mathsf T}$ and $\operatorname{tr}\Xi\Xi^{*}$ excluded because a unitary conjugation moves them (checked on random $\mathrm U(n)$). Two invariants means the mass matrix is a combination of two orthogonal projectors,

$$
M^2=\mu_\Xi\,P_{\mathbf{n^2-1}}+\bigl(\mu_\Xi+n\mu_s\bigr)P_{\mathbf 1},
\qquad
P_{\mathbf{n^2-1}}\Xi=\Xi-\tfrac1n(\operatorname{tr}\Xi)\mathbb 1,
\quad
P_{\mathbf 1}\Xi=\tfrac1n(\operatorname{tr}\Xi)\mathbb 1 ,
$$

with $P^2=P$, $P_{\mathbf{n^2-1}}P_{\mathbf 1}=0$, $\operatorname{tr}P_{\mathbf{n^2-1}}=n^2-1$ and $\operatorname{tr}P_{\mathbf 1}=1$. One eigenvalue per irreducible block and none inside either. That is "two masses and not $n^2$" read in the other direction: a spread of the adjoint would need a second quadratic invariant in the adjoint channel, and there is none.

**The degeneracy is radiatively exact, not only classical.** The counterterms are built from the two monomials, because those are the only ones, so a one-loop mass correction is again a combination of the same two projectors. The three, or eight, or fifteen, or ninety-nine therefore stay degenerate at every order: what runs is $\mu_\Xi$ and $\mu_s$, never the multiplet's internal spread. There is no operator in the theory that can tell one adjoint direction from another, which is why the spectrum is one number repeated rather than a generic spread.

**The one exception is off by $n\mu_s$, and nothing makes that small.**

$$
\frac{m^2_{\mathbf 1}}{m^2_{\mathbf{n^2-1}}}=1+n\frac{\mu_s}{\mu_\Xi}=1+n\rho .
$$

| $n$ | identical block | the odd one | ratio at $\rho=1$ | ratio at $\rho=\tfrac14$ |
| --- | --- | --- | --- | --- |
| $2$ | $3$ | $\mu_\Xi+2\mu_s$ | $1.73$ | $1.22$ |
| $3$ | $8$ | $\mu_\Xi+3\mu_s$ | $2.00$ | $1.32$ |
| $4$ | $15$ | $\mu_\Xi+4\mu_s$ | $2.24$ | $1.41$ |
| $5$ | $24$ | $\mu_\Xi+5\mu_s$ | $2.45$ | $1.50$ |
| $10$ | $99$ | $\mu_\Xi+10\mu_s$ | $3.32$ | $1.87$ |

**What "similar" can and cannot mean.** The near-equality is not a prediction. It is the absence of any mechanism that would separate the two numbers: no see-saw, no large logarithm and no small coupling, because both masses come from the two coefficients of one potential, at one scale, with one dimension. So if the coefficients are of the same order the two masses sit within a factor $\sqrt{1+n}$ of each other — $1.7$ at $n=2$, $2.2$ at $n=4$, $3.3$ at $n=10$ — and if $\rho\gg1$ the singlet decouples and the sector is one degenerate multiplet plus one heavy singlet, which is also permitted. What these notes will not say is that the two are equal: equality is $\rho=0$, the point where the singlet monomial is absent and all $n^2$ states degenerate.

The direction is fixed even though the size is not. Since $\mu_s>0$ is the phase's declaration, the singlet is the heavier of the two at every $n$, and the excess grows with $n$: the trace couples to all $n$ lines with one sign, so it is the coherent combination and it always pays $n$ times over.

**Two traps, both made in drafts of this block.** The Hessian in $s=\operatorname{tr}\Xi$ is $-\tfrac2n(\mu_\Xi+n\mu_s)$, which is $\tfrac2n$ times the mass squared and therefore half of it at $n=4$; the canonical trace field is $\tau=s\sqrt{2/n}$, not $s$. And the fifteen printed in the corpus's cell basis have Gram $2\mathbb1_{12}\oplus(I_3+J_3)$, because the three diagonals share the corner cell $E_{tt}$; diagonalising the quadratic form in those coordinates returns $1,1,2^{\times12},4$, which are coordinate eigenvalues and not masses. The masses are the eigenvalues of $K^{-1}M$, and on the adjoint $M=\mu_\Xi K$, so they come out $\mu_\Xi$ fifteen times.

### What a line-breaking leaves of the scalar

The eaten vector count $2(n-1)$ is also a scalar count, by Goldstone's theorem: every broken generator eats one real component. Under the stabiliser $\mathrm U(n-1)$,

$$
\mathbf{n^2-1}\oplus\mathbf1\;\longrightarrow\;\underbrace{(n-1)^2}_{\text{adjoint of }\mathrm U(n-1)}\oplus\underbrace{(n-1)\oplus\overline{(n-1)}}_{2(n-1)\ \text{real, eaten}}\oplus\underbrace{\mathbf1\oplus\mathbf1}_{\text{two singlets}},
$$

and $n^2=2(n-1)+\bigl((n-1)^2+1\bigr)$. So

$$
\text{survivors}=(n-1)^2+1 .
$$

| $n$ | scalars | eaten | survivors | surviving split |
| --- | --- | --- | --- | --- |
| $2$ | $4$ | $2$ | $2$ | $\mathbf1\oplus\mathbf1$ |
| $3$ | $9$ | $4$ | $5$ | $\mathbf4\oplus\mathbf1$ |
| $4$ | $16$ | $6$ | $10$ | $\mathbf9\oplus\mathbf1$ |
| $5$ | $25$ | $8$ | $17$ | $\mathbf{16}\oplus\mathbf1$ |

At $n=4$ the ten are the corpus's $8+1+1$: an octet, a singlet, and the radial mode.

### Why the fermion mass is set to zero, and not to something

The zero is a ledger entry, so the reason has to be stated rather than derived. Five reasons, in order of strength.

1. **The predicted ratio requires it.** With the Yukawa in place the mass matrix is $yvD+m\mathbb 1$, whose eigenvalues give the ratio $(3yv-m)/(yv+m)$. Only $m=0$ leaves the ratio at the fixed value $3$; any nonzero $m$ makes it a free number and the sector's one prediction disappears. This is the strongest reason and the least often printed.
2. **The observed spectrum is the constraint.** A Dirac mass at the primordial scale would sit at $M_{\mathrm{VR}}/c^2$ or above. Setting $m=0$ is one number; tuning $m$ to a part in $10^{9}$ of the primordial scale so that the electron comes out right is a coincidence the model cannot state. Between a choice and a coincidence, the corpus takes the choice and prints it.
3. **The Yukawa channel already carries the mass.** Above the breaking scale $\langle\Xi\rangle=0$, so the only other source of fermion mass contributes nothing; the mass is *made* at the restructuring. Setting the bare $m=0$ is what leaves the phase with one source of fermion mass instead of two. This is the reason the corpus prints first.
4. **Nothing in the group objects either way.** Because the content is vector-like, $m$ is a singlet coefficient and the theory is consistent with or without it. A chiral content would have forbidden it outright; this one permits it and declines.
5. **It costs no parameter that was ever fixed.** $m$ is symmetric-gauge data; the flavour that would give it structure does not exist above the breaking scale, because no generator sees a copy index.

**The honest complication, which the notes state rather than hide.** The corpus's naturalness article protects a fermion mass with *chiral* symmetry, and a vector-like content has no chiral *gauge* symmetry: no generator forbids the bilinear, so the zero is not a consequence of the symmetry. But technical naturalness is about the stability of the small value, not about the term being forbidden, and there the zero does hold: $\bar\xi\xi$ is the only gauge-invariant fermion bilinear of dimension three, so it cannot mix and its coefficient renormalises multiplicatively, $dm/d\ln\mu=\gamma_m m$, which makes $m=0$ a fixed point. The Yukawa cannot generate a mass either, because the diagram needs a scalar tadpole and the potential's even minimum at the origin supplies none. So the zero is weaker than forbidden and stronger than unprotected: what a UV completion at $M_P$ can still do is set the coefficient at the matching scale, and that is a property of vector-like content rather than of $n$.

### Pati–Salam, and why the comparison must be made at one stage

The tempting sentence — "Pati–Salam fermions are massive and these are not" — compares two different stages. It is wrong, and the error is worth stating because it is easy to make.

| | above the breaking scale | at and below it |
| --- | --- | --- |
| primordial, $\mathrm{SU}(n)$ | massless: $m=0$ by declaration | massive: $m_\alpha=y\,v\,D_\alpha$ from $\langle\Xi\rangle$ |
| Pati–Salam | massless: the bare bilinear is forbidden | massive: $m_f=y_f\,v$ from $\langle h\rangle$ |

Both are massless above their scale and both are massive below it, by the same kind of mechanism: a Yukawa coupling to a scalar that takes a value. The primordial fermion mass is

$$
\mathcal{L}_Y=\sum_\alpha y\,\bar\xi_\alpha\Xi\,\xi_\alpha+\text{h.c.},
\qquad \Xi\to v\operatorname{diag}(-3,1,1,1),
\qquad m_\alpha=y\,v\,D_\alpha ,
$$

so the eight Weyl fields give four Dirac masses in the ratio $3:1:1:1$ — one on the lepton line, one on each spatial line. Nothing about the primordial model keeps its fermions massless below $M_{\mathrm{VR}}$; above it they are massless only because $\langle\Xi\rangle=0$ there and because $m$ was set to zero.

**What actually differs, then.** Two things, and neither is the existence of mass.

| | primordial, $\mathrm{SU}(n)$ | Pati–Salam |
| --- | --- | --- |
| why the bare mass is absent | declined by hand ($m=0$ in the ledger) | forbidden by the two weak factors |
| the obstruction | none: $\mathbf n\otimes\bar{\mathbf n}\supset\mathbf1$ | $(\mathbf2,\mathbf1)\otimes(\mathbf1,\mathbf2)=(\mathbf2,\mathbf2)$ has no singlet |
| mass parameters | **one** complex $y$, i.e. one real $|y|$ | three $3\times3$ Yukawa matrices, nine masses plus mixing |
| mass ratios predicted | $3:1:1:1$, exactly | relations only, up to the matrices |
| mixing and $CP$ phase | absent, because there is one number | CKM and one phase, because there are three matrices |

So the difference is a **count of parameters**, not a symmetry that switches mass on. The chiral content of Pati–Salam forces the mass through the bidoublet and leaves three matrices to fit; the primordial phase permits a bare mass, declines it, and is left with one number — which is why it can say $m_\ell=3m_q$ and why that sentence is falsified by $27$: the measured $m_e/m_d=0.109$ against the model's $3$.

**This is Pati–Salam's mass problem, inherited.** The corpus says so plainly: the coupling problem is removed, the mass problem is kept and falsified. The root is the same in both models — one multiplet carries quarks and leptons, so one condensate must serve both — and it survives the removal of the second gauge factor, because the multiplet is still shared. That is why the primordial model is *not* Pati–Salam by group ($\dim15$ against $21$, one factor, no $B-L$ boson) and yet *is* Pati–Salam by mass: the same one-condensate relation, the same factor-of-three disease.

**And this is the sharpest reason for $m=0$.** With both terms present the mass matrix is $M=yvD+m\mathbb 1$, whose eigenvalues are $-3yv+m$ and $yv+m$ three times, so the ratio is $(3yv-m)/(yv+m)$ — a free number. Setting $m=0$ is what keeps the sector at one parameter and the ratio at exactly $3$. A nonzero bare mass would not merely add a term; it would turn the sector's one ratio prediction into a function of an unmeasured ratio. The corpus does not usually state the reason this way, and it is the strongest one available.

A caution. The contrast is about **chirality**, not about the number of fermions. Both models have vector-like content *in some sense*: Pati–Salam pairs $\mathbf4$ with $\bar{\mathbf4}$, so it is vector-like under colour and chiral under the weak factors. The forbidding symmetry is the weak one, and it is the factor the primordial model lacks.

A second caution, at $n=2$. There the conjugate *is* the module, so "$\mathbf n\oplus\bar{\mathbf n}$" is two doublets and not a pair of inequivalent representations; the count is fixed by Witten parity and the first column of the table is still right, but the sentence "the content is vector-like" has no content when the representation is self-conjugate. The $m=0$ verdict does not change.

## 9. What the Table Does Not Say

**It does not say the model has seven versions.** There is one model, $n=4$. The other six rows exist so that the arithmetic can be checked where the answer is not already known.

**It does not derive $N_f=n$.** The fermion number is a declaration at every row, including the primordial one. $\mathrm{SU}(4)$ admits one Dirac field as happily as four.

**It does not survive two loops unchanged.** Every entry is a one-loop coefficient. The linearity in $n$ is a one-loop accident of the three terms all being proportional to $C_A$.

**It does not say the coupling is small.** Positivity of $b_0$ says the coupling falls with scale. Where it has fallen to needs a measured starting value.

**It does not say the mass verdicts depend on $n$.** They do not: the vector's zero is a theorem at every $n$, the fermion's zero is a declaration at every $n$, and the scalar's two masses scale as $\mu_\Xi$ and $\mu_\Xi+n\mu_s$ with nothing but the trace factor moving. The one $n$-dependent mass statement is the eaten count $2(n-1)$, which is the same number as the broken-generator count because Goldstone's theorem makes it so.

**It does not compute either scalar mass.** $\mu_\Xi$ and $\mu_s$ are parameters in every row. The corpus bounds the scale from below and prints an order of magnitude read at the bound; it computes nothing.

## Further Reading

- [A Pure SU(1) Model](su1.html) — no generators, $b_0=0$, where the rule stops.
- [A Pure SU(2) Model](su2.html) — pseudo-real, parity-fixed count.
- [A Pure SU(3) Model](su3.html) — the pairing at its minimum.
- [A Pure SU(4) Model](su4.html) — the corpus's own case.
- [A Pure SU(5) Model](su5.html), [A Pure SU(6) Model](su6.html), [A Pure SU(10) Model](su10.html) — the scaling check.
- [The Primordial Coupling](../../articles_physics/the-primordial-coupling.html) — what $34/3$ does to $\alpha_4$.
- [The Mass Content Above $M_{\mathrm{VR}}$](../../articles_physics/the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html) — the three verdicts in the corpus's own words.
- [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](../../articles_physics/the-eight-weyl-fields-above-m-c.html) — why $m=0$ is a choice.
- [The Primordial Potential](../../articles_physics/the-primordial-potential-one-symmetric-minimum-above-m-c.html) — the two quadratic invariants and the symmetric minimum.
- [The Yukawa Sector of the Primordial Model](../../articles_physics/the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html) — the one number, the $3:1:1:1$ ratio, and the falsification by $27$.
- [The Nine Dirac Masses and the Tenth the Minimal Model Omits](../../articles_physics/the-nine-dirac-masses-and-the-tenth-the-minimal-model-omits.html) — the broken-phase mass list.
