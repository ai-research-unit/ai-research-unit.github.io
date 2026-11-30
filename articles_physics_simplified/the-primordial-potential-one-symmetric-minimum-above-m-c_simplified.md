# __The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$ (simplified)__

----> <a href="../articles_physics/the-primordial-potential-one-symmetric-minimum-above-m-c.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** With $\mu_{\Xi}>0$, $\mu_{s}>0$ and a bounded quartic the potential's minimum sits at $\Xi=0$, all sixteen real components are massive — fifteen at $\mu_{\Xi}$ and the trace at $\mu_{\Xi}+4\mu_{s}$ — no direction is eaten and the group is exact, and the same potential with the sign of its quadratic flipped gives the declared vacuum $D=\operatorname{diag}(-3,1,1,1)$ provided $\lambda_1<0$ and $\mu_s>0$, so that vacuum is the minimum in the branch $\lambda_1<0$ and not in the branch $\lambda_1>0$.

## The Load-Bearing Ideas

### 1. The potential: two quadratics, four quartics, six coefficients

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^2+\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2+\lambda_1\operatorname{tr}\Xi^4+\lambda_2\bigl(\operatorname{tr}\Xi^2\bigr)^2+\lambda_3\bigl(\operatorname{tr}\Xi\bigr)^2\operatorname{tr}\Xi^2+\lambda_4\bigl(\operatorname{tr}\Xi\bigr)^4,
$$

$\Xi$ being the Hermitian $4\times4$ matrix with one Hermitian matrix and sixteen real parameters and no copy index; the trace is taken over the spatial block. The field carries no condition: $\operatorname{tr}\Xi$ is a symmetry singlet and a dynamical mode, and the sixteen components are sixteen — "fifteen generators, so fifteen scalar directions" is the count that deletes it and it is wrong, since a generator is traceless because $\mathfrak{su}(4)$ removes the trace, a property of the algebra and not of a field; a constraint on a field is not a convention, and a condition that removes a mode follows from an equation of motion or nothing removes it. Tracelessness in this model is a property of the vacuum, and the article never constrains the field to get it.

Two quartics and not one in the traceless channel, because $\operatorname{tr}(\Xi^2)^2$ and $(\operatorname{tr}\Xi^2)^2$ are different contractions of four matrix indices and neither is a function of the other; two more carry the trace, and the price is stated and not hidden — six coefficients where the traceless reading had three. A fifth quartic $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$ is allowed and set to zero: it is the only quartic needing an odd power of the matrix, the omission is a declaration about coefficients and not a symmetry, and on the hyperplane $\operatorname{tr}\Xi=0$ it vanishes identically, so neither vacuum depends on it. No cubic yet: $\operatorname{tr}\Xi^3$ is invariant and real for Hermitian $\Xi$, so the group allows it, but neither phase needs it — the symmetric minimum is at $\Xi=0$ without it and the declared vacuum is selected by $\lambda_1<0$ with $\mu_s>0$ without it. No term of degree six: its omission is a truncation of the potential, stated as one.

### 2. The symmetric minimum, and where the degeneracy goes

$$
\frac{\partial V}{\partial\Xi^{\dagger}}\Big\rvert_{\Xi=0}=\mu_{\Xi}\Xi=0\quad\Longleftrightarrow\quad\Xi=0,
$$

a minimum and not a saddle when $\mu_{\Xi}>0$ and $\mu_s>0$. The stationarity is unaffected by the trace term, because $\partial(\operatorname{tr}\Xi)^2/\partial\Xi=2(\operatorname{tr}\Xi)\mathbb{1}$ vanishes at the origin; what the trace term decides is the curvature, and in one direction only — so the quadratic form is two blocks, diagonal in $\mathbf{15}\oplus\mathbf{1}$:

$$
m^2_{ab}=\mu_{\Xi}\ \ (15\text{ traceless directions}),\qquad m^2_{\mathrm{tr}}=\mu_{\Xi}+4\mu_s\ \ (\text{the trace}).
$$

The trace is heavier by $4\mu_s$: along $\Xi=c\mathbb{1}$ the ratio $(\operatorname{tr}\Xi)^2/\operatorname{tr}\Xi^2$ is $(\operatorname{tr}\mathbb{1})^2/\operatorname{tr}\mathbb{1}^2=16/4=4$, and in this normalisation the Hessian is the mass squared, the kinetic term $\operatorname{tr}(\partial\Xi)^2$ being already canonical. The degeneracy is not the group's: at $\Xi=0$ with $\mu_s=0$ the quadratic part is invariant under all of $\mathrm{O}(16)$, and the trace term breaks that accidental $\mathrm{O}(16)$ to $\mathrm{U}(4)$; the quartics break nothing further, every term being a function of the eigenvalues and the trace, all $\mathrm{U}(4)$ invariants — the breaking to $\mathrm{SU}(4)$ is the vacuum's and not the potential's.

Consequences as counts: no generator is broken, so $0$ Goldstone bosons; no vector is massive, so $0$ eaten directions; all sixteen scalars massive; fifteen massless vectors; and the leptoquark sextet's mass is $0$. Those last two are the phase's defining property — fifteen massless vectors, sixteen massive scalars, and no scale in the sector at all, the unbroken phase having no $M_{\mathrm{VR}}$ in it. And the six leptoquarks are among the fifteen, so in this phase they are massless exactly, and the $32v^2$ they carry below $M_{\mathrm{VR}}$ is made by the vacuum and by nothing else.

### 3. The boundedness cone: two conditions, and neither half suffices

With $A=\Xi^{\dagger}\Xi$ positive semi-definite, eigenvalues $a_1,\dots,a_4\ge0$, $x=\operatorname{tr}A$ and $s_2=\operatorname{tr}A^2$, the quartic is $V_4=\lambda_1s_2+\lambda_2x^2$, and for $\sum a_i=x$ the ratio $s_2/x^2$ runs over $[\tfrac14,1]$, the lower end at four equal eigenvalues and the upper at a single nonzero one, because $\tfrac14x^2\le\sum a_i^2\le x^2$. So if $\lambda_1\ge0$ boundedness needs $\lambda_1+4\lambda_2\ge0$, and if $\lambda_1<0$ it needs $\lambda_1+\lambda_2\ge0$, together

$$
\lambda_1+\lambda_2\ge0\quad\text{and}\quad\lambda_1+4\lambda_2\ge0 .
$$

The rank-one direction $A=rE_{11}$ gives $s_2=x^2$ and binds when $\lambda_1<0$; the identity gives $s_2=x^2/4$ and binds when $\lambda_1>0$, the ratio $4$ being $\operatorname{tr}\mathbb{1}$ for $\mathrm{SU}(4)$ — a quartic bounded on the rank-one directions alone still sinks along the identity when $\lambda_1>0$, and one bounded on the identity alone still sinks along a single entry when $\lambda_1<0$. The frequently quoted bound $\lambda_1+\lambda_2>0$ is one half of the cone; $\lambda_1\ge0$ is neither half, and it excludes a region the cone allows.

The trace channel adds two more, on the directions where $y=\operatorname{tr}\Xi\ne0$: Cauchy–Schwarz gives $y^2\le4x$ with equality at the identity, and a single nonzero entry attains $y^2=x$, so the identity row $\tfrac14\lambda_1+\lambda_2+4\lambda_3+16\lambda_4$ and the single-entry row $\lambda_1+\lambda_2+\lambda_3+\lambda_4$ must both be non-negative — the identity being the harder, multiplying $\lambda_3$ by four and $\lambda_4$ by sixteen, and the row to check before quoting a negative $\lambda_3$. At $y=0$ the two trace terms vanish and the traceless cone is recovered exactly, so the earlier two-condition statement was not wrong, only narrower than the field it described. These conditions are for the potential with $\lambda_5=0$, and a nonzero $\lambda_5$ would need its own row.

### 4. The declared vacuum: the shape is the maximum of $\operatorname{tr}\Xi^4$, and a sign selects it

Flip the sign and compare directions at fixed $\operatorname{tr}\Xi^2=X$, on the hyperplane $\operatorname{tr}\Xi=0$ — and there because $\mu_s>0$ puts the minimum of the trace direction on it, the $\mathbf{1}$ part not being a direction the vacuum takes when the trace carries a positive mass.

| direction | $\Xi$ | $R=\operatorname{tr}\Xi^4/X^2$ | quartic coefficient $c$ |
|---|---|---|---|
| the declared vacuum | $r\operatorname{diag}(-3,1,1,1)$, $r^2=X/12$ | $\tfrac{7}{12}$ | $\tfrac{7}{12}\lambda_1+\lambda_2$ |
| the even split | $\tfrac{\sqrt X}{2}\operatorname{diag}(1,1,-1,-1)$ | $\tfrac14$ | $\tfrac14\lambda_1+\lambda_2$ |

The ratio is bounded by $\tfrac14$ and $\tfrac{7}{12}$ on the hyperplane and both ends are attained: the lower end is $\operatorname{diag}(1,1,-1,-1)$ by Cauchy–Schwarz, the upper is $\operatorname{diag}(-3,1,1,1)$ and its permutations — so the declared shape is the maximum of $\operatorname{tr}\Xi^4$ at fixed $\operatorname{tr}\Xi^2$, exactly the direction a negative $\lambda_1$ selects.

With $V=-\mu^2X+\lambda_1\operatorname{tr}\Xi^4+\lambda_2X^2$ and $\mu^2>0$: if $\lambda_1<0$ the minimum at fixed $X$ is $D$, of depth $-\mu^4/(4c)$ with $c=\tfrac{7}{12}\lambda_1+\lambda_2>0$ on the cone, and no cubic is needed; if $\lambda_1>0$ the minimum is the even split, of depth $-\mu^4/(4c)$ with $c=\tfrac14\lambda_1+\lambda_2$, and the even split breaks $\mathrm{SU}(4)$ to $\mathrm{SU}(2)\times\mathrm{SU}(2)\times\mathrm{U}(1)$, its stabiliser $S(\mathrm{U}(2)\times\mathrm{U}(2))$, eight generators broken and rank three — not $\mathrm{U}(3)$ and not nothing.

The trace is a sign, and the potential enforces it: the identity direction is a competing minimum of its own, with $R=\tfrac14$ and no breaking at all, and $\mu_s(\operatorname{tr}\Xi)^2$ removes it — the term non-negative, stationary at $\operatorname{tr}\Xi=0$, lifting every direction with a nonzero trace. So the restriction to the hyperplane $\operatorname{tr}\Xi=0$ is a consequence of $\mu_s>0$ and not a declaration, and the four vacua of the unconstrained reading become two. A negative $\mu_s$ is a third case and not a fourth vacuum: the trace then runs to the minimum of the trace channel and every state is shifted by a multiple of the identity, which breaks nothing since $\mathbb{1}$ commutes with all fifteen generators, leaving the stabiliser and spectrum unchanged. The cubic is neither needed nor forbidden: $c_3\operatorname{tr}\Xi^3$ with $c_3$ real needs no conjugate, and in the $\lambda_1<0$ branch $D$ already wins; in the $\lambda_1>0$ branch the quartic gap is $\tfrac13\lambda_1X^2$, the even split's cubic vanishes, so the cubic must supply the whole of it, $c_3\sqrt X\gtrsim0.577\lambda_1$, while against the identity the threshold is $c_3\sqrt X\gtrsim0.31\lambda_1$ — that is the branch the cubic would matter in, and it is not the branch the mass matrix uses.

### 5. The restructuring, read from the same potential

| $\mu_{\Xi}$ | minimum | group | vectors | scalars |
|---|---|---|---|---|
| $>0$ | $\Xi=0$ | $\mathrm{SU}(4)$, exact | $15$ massless | $16$ massive |
| $<0$ | $\lvert\Xi\rvert=v_C$, $\lambda_1<0$ | $\mathrm{U}(3)$, nine massless vectors | $6$ massive | $10$ massive plus $6$ eaten |

The potential fixes a sign and a direction and carries no scale: the symmetric phase has no $M_{\mathrm{VR}}$ in it, and the broken phase's $v_C$ is a ratio of parameters — $\sqrt{-\mu_{\Xi}/(2c)}$ with $c$ the quartic coefficient of the chosen direction — so nothing in the potential fixes $v_C$, and the corpus's values of $M_{\mathrm{VR}}$ and $v_C$ come from the leptoquark bound and from the matching. Whether $M_{\mathrm{VR}}$ is a temperature is not settled: a thermal reading would need the finite-temperature effective potential, with a critical temperature whose square is of order $\mu_{\Xi}$; a zero-temperature reading takes $M_{\mathrm{VR}}$ from the matching, and the block uses the second. The boundary is $\mu_{\Xi}=0$, where the mass vanishes and the one-loop correction decides — the reason the classical statement that the symmetric phase is a region has an edge that is not classical.

## Five-Sentence Summary

1. The potential has two quadratics and four quartics with six free coefficients and no cubic, and its field carries no condition: $\operatorname{tr}\Xi$ is a dynamical mode, so the sixteen components are sixteen.
2. With $\mu_{\Xi}>0$ and $\mu_s>0$ the minimum is at $\Xi=0$, the fifteen traceless directions are massive at $\mu_{\Xi}$ and the trace at $\mu_{\Xi}+4\mu_s$, no generator is broken, no direction eaten, and all fifteen vectors are massless — including the six leptoquarks, exactly.
3. Boundedness needs both $\lambda_1+\lambda_2\ge0$ and $\lambda_1+4\lambda_2\ge0$, one end from the rank-one direction and one from the identity, with the trace channel adding the identity and single-entry rows.
4. On the traceless hyperplane $\operatorname{tr}\Xi^4/\operatorname{tr}\Xi^2$ runs from $\tfrac14$ at the even split to $\tfrac{7}{12}$ at $\operatorname{diag}(-3,1,1,1)$, so a negative $\lambda_1$ makes $D$ the minimum and a positive one makes the even split, which breaks $\mathrm{SU}(4)$ to $\mathrm{SU}(2)^2\times\mathrm{U}(1)$.
5. $\mu_s>0$ lifts the identity direction so the traceless hyperplane is a consequence rather than a declaration, no cubic is needed in the $\lambda_1<0$ branch, and the same potential read with $\mu_{\Xi}<0$ gives the broken phase of nine massless vectors and six eaten directions, with $v_C$ a ratio of parameters and nothing here fixing it.

## One-Sentence Version

One potential with two signs — $\mu_{\Xi}>0$ for the exact symmetric phase with sixteen massive scalars and no eaten direction, $\mu_{\Xi}<0$ with $\lambda_1<0$ and $\mu_s>0$ for the declared vacuum $\operatorname{diag}(-3,1,1,1)$ — plus a two-condition boundedness cone, is the whole of what the primordial potential asserts, and it fixes no coefficient.

## What This Simplification Omits

- The introduction's domain statement and pointers, the checks table, the distinctions section, the summary, and the notation table and further reading.

Kept: the full potential with all six coefficients and every omitted term justified; the no-constraint argument; the symmetric minimum with both masses, the $16/4$ ratio and the $\mathrm{O}(16)\to\mathrm{U}(4)$ breaking; the five consequence counts; the boundedness cone with both ends and both trace rows; the vacuum comparison table with $\tfrac{7}{12}$ and $\tfrac14$, both branches and the even split's stabiliser; the $\mu_s$ and negative-$\mu_s$ arguments; both cubic thresholds; the restructuring table; and the $v_C$ and thermal disclaimers.
