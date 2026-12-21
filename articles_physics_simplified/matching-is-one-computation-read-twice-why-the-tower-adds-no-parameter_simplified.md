# __Matching Is One Computation Read Twice: Why the Tower Adds No Parameter__ (simplified)

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/matching-is-one-computation-read-twice-why-the-tower-adds-no-parameter.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is a simplified version. -->

**Claim.** Each coefficient of the tower is a function of the nineteen evaluated at the matching scale, so the count is nineteen at dimension four and nineteen at every order above it. That is the difference between a corner and a case in one line: a case deletes a row and moves the count, while a corner adds terms whose coefficients are already determined.

$$
\boxed{\;
\#\{\text{parameters}\}=19\ \text{at dim }4,\ \text{at dim }6,\ \text{at every order};
\qquad
c_i=c_i(p_1,\dots,p_{19};\Lambda)
\;}
$$

## The Load-Bearing Ideas

### 1. Matching is one computation

Compute an amplitude above the threshold and the same amplitude below it, then choose the coefficients so
the two agree. The two amplitudes are the same physical object in two descriptions, so the matching adds no
physical input. The matching fixes the coefficients by an identity, not by data: the two amplitudes are the
same object described twice, and no measurement enters.

### 2. The coefficients are functions

Every tower coefficient has the form $c_i=c_i(p_1,\dots,p_{19};\Lambda)$. The parameters are the density's nineteen; the scale is the matching scale; the function is fixed by the matching.

### 3. The counting at every order

| order | operators | parameters | independent inputs |
|---|---|---|---|
| dimension $4$ | $49$ | $19$ | $19$ |
| dimension $5$ | $1$ | $19$ | $19$ |
| dimension $6$ | $59$ | $19$ | $19$ |

The count stays at nineteen because each added operator brings a determined coefficient, not a free number.

### 4. One propagator, all the coefficients

The $W$ exchange gives $g^{2}/(q^{2}-m_W^{2})$. Expanding at low momentum gives a constant term, the
dimension-six Fermi coefficient $G_F/\sqrt2=\hat g^2/(8m_W^2)$, then a $q^{2}/m_W^{4}$ term, the
dimension-eight coefficient, and so on. One expansion produces the whole tower. The $n$ th term is
$-g^{2}q^{2n}/m_W^{2n+2}$, so every coefficient in the tower is the same coupling over a power of the same
mass.

### 5. A case moves the count

Setting a Yukawa to zero deletes a row, and the count moves from nineteen to eighteen. The theory is then a
different theory. That is a case. A case deletes a row and moves the count from nineteen to eighteen; the
tower adds rows whose coefficients are already functions and leaves the count alone.

### 6. A corner does not

Taking $E/\Lambda\to0$ or $m\to0$ deletes no row. The count stays at nineteen, and the added terms have determined coefficients. That is a corner, and the tower is one.

### 7. $\Lambda$ is not a twentieth parameter

$\Lambda$ sets the size of the coefficients and is the cut's own scale. It is not fitted, and it is not one of the display's nineteen. The count is nineteen at every order, with $\Lambda$ named once.

## What Is Not Claimed

- It does not perform a matching computation; it counts what the matching produces.
- It does not claim the coefficients are easy to compute; they are hard and determined.
- It does not claim all fifty-nine coefficients are measured; only a handful are.
- It does not claim $\Lambda$ is a parameter of the display; it is the cut's scale.

## Five-Sentence Summary

1. Matching is one amplitude computed in two descriptions.
2. Each tower coefficient is a function of the nineteen and of $\Lambda$.
3. The parameter count is therefore nineteen at every order.
4. A case deletes a row and moves the count; a corner adds determined terms and does not.
5. The tower is a corner, which is why it adds no parameter.

## One-Sentence Version

The tower adds operators but no parameters, because every coefficient is a function of the nineteen, and that is the one-line difference between a corner and a case.

## What This Simplification Omits

- The matching formalism, the loop corrections, the flavour bookkeeping, and the further reading.

Kept: the one-computation reading; the function form; the count table; the $W$ example; the case-corner distinction; the status of $\Lambda$.
- The one-loop matching corrections in the full theory.
- The threshold corrections at the $W$ mass.
- The flavour-index bookkeeping for three generations.
- The distinction between the matching scale and the renormalisation scale.
- The proofs of the operator counts.
