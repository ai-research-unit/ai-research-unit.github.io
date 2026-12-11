# __The Gauss Linking Number Is Parity-Odd: A Nonzero Link Cannot Be CP-Invariant (simplified)__

----> <a href="../articles_physics/the-gauss-linking-number-is-parity-odd-a-nonzero-link-cannot-be-cp-invariant.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Gauss linking number $Q_{\mathrm{link}}(\gamma_1,\gamma_2)=\frac{1}{4\pi}\oint_{\gamma_1}\oint_{\gamma_2}\frac{(\vec r_1-\vec r_2)\cdot(d\vec r_1\times d\vec r_2)}{\lvert\vec r_1-\vec r_2\rvert^{3}}$ is a pseudoscalar — odd under spatial inversion and under reversal of one component, even under charge conjugation — so $CP$ acts on it by a sign and any $CP$-invariant configuration must have $Q_{\mathrm{link}}=0$: the $CP$-even sector of the theory of links is the unlink.

**Symbols:** $\gamma_1,\gamma_2$ the two closed curves; $\vec r_1,\vec r_2$ their positions; $d\vec r_1,d\vec r_2$ their tangents; $Q_{\mathrm{link}}$ the linking number; $\tilde Q\mapsto\tilde Q^{\natural}$ quaternion conjugation; $T$ time reversal; $C$ charge conjugation, $Q_{\mathrm c}=-\vec e_y\bar Q\vec e_y$; $\theta_{\mathrm{vac}}$ the vacuum (theta) angle; $I_2=\vec E\cdot\vec B$ the second field-strength invariant.

## The Load-Bearing Ideas

### 1. The number and its two inputs

The integrand depends on exactly two things: the pair of positions $\vec r_1-\vec r_2$, which is odd under every inversion of the ambient space, and the pair of tangents $d\vec r_1\times d\vec r_2$, a cross product, which is even under inversion but odd under reversal of one curve. The number therefore depends on the curves as oriented objects: two unoriented links have a linking number only up to sign, and the orientation removes the ambiguity — which is why the corpus's definition of a braided excitation carries an orientation. Two distinct closed curves are needed, and the algebra is pointwise, holding one position at a time with separation entering only as a difference of two elements; so $Q_{\mathrm{link}}$ is not an object of $\mathbb B$ but of the carried manifold.

### 2. The three discrete operations, fixed from the corpus

Spatial inversion on the material sector is quaternion conjugation $\tilde Q\mapsto\tilde Q^{\natural}$, i.e. $ir'_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\mapsto ir'_te_t-r_x\vec e_x-r_y\vec e_y-r_z\vec e_z$ — an anti-automorphism, not an inner map — so on positions it fixes time and sends $\vec r\mapsto-\vec r$. Time reversal $T$ reverses the time coordinate and the orientation of a worldline; only the second half matters, because the integrand contains no time. Charge conjugation $C$ is conjugate-linear and acts on the internal factor only: it does not act on the position element and does not move a curve; its one qualification is that it reverses an overall complex phase, and a linking number is real and integer with no phase to reverse.

### 3. The signs

| Operation | Positions | Tangent pair | $Q_{\mathrm{link}}$ |
| --- | --- | --- | --- |
| proper rotation, $\det R=+1$ | $\vec r\mapsto R\vec r$ | $R(d\vec r_1\times d\vec r_2)$ | unchanged |
| spatial inversion, $\det R=-1$ | $\vec r\mapsto-\vec r$ | unchanged | negated |
| reversal of one component | unchanged | negated | negated |
| reversal of both components | unchanged | unchanged | unchanged |
| charge conjugation | unchanged | unchanged | unchanged |
| exchange of the components | labels exchanged | labels exchanged | unchanged |
| $CP$ | $\vec r\mapsto-\vec r$ | unchanged | negated |

Under the general rigid motion $\vec r\mapsto R\vec r+\vec b$ the difference maps to $R(\vec r_1-\vec r_2)$ and the cross product to $(\det R)R(d\vec r_1\times d\vec r_2)$, so the rotation cancels in the scalar product and only $\det R$ survives; exchanging the components swaps both the difference and the cross product, and the two signs cancel, so $Q_{\mathrm{link}}(\gamma_1,\gamma_2)=Q_{\mathrm{link}}(\gamma_2,\gamma_1)$.

### 4. The verification on the Hopf link

The Hopf link is a unit circle in the plane $z=0$ plus a circle of radius $0.6$ in the plane $y=0$ centred at $(1,0,0)$, threading the first once; the Gauss integral was evaluated by a midpoint rule on $600\times600$ points in the two parameters, giving $-1.000000$ for the link as stated, $+1.000000$ under spatial inversion, $+1.000000$ under the reflection $z\mapsto-z$, $+1.000000$ with one component's parametrisation reversed, and $-1.000000$ with the two components exchanged. The first row fixes the normalisation — the value is an integer to six places, its sign a choice of orientation — and the next three rows change the sign while the last does not, which is the content of the table. One caution: a link with the wrong geometry returns zero, and the zero is easy to mistake for a result, since a second circle passing through the spanning disc of the first must cross it an even number of times with opposite signs.

### 5. Consequences

Since $CP$ acts by a sign, a $CP$-invariant configuration must have $Q_{\mathrm{link}}=0$, so the $CP$-even sector of the theory of links is the unlink — curves separable without crossing; the statement is not that links are forbidden but that a link and $CP$ invariance are incompatible, and there is no continuous escape because the number is an integer. The linking number takes values in $\mathbb Z$ and is invariant under every continuous deformation avoiding crossings, so a nonzero value is both quantised and protected. The corpus holds one other parity-odd invariant, $I_2=\vec E\cdot\vec B$, whose integral is the theta term: both are odd under $P$ and hence under $CP$, but $Q_{\mathrm{link}}$ is the discrete member and the theta angle the continuous one. One reading is excluded: a single conserved quantity cannot serve at once as the charge of an entangled configuration and as a $CP$-even label of it. Not claimed: no dynamics producing, transporting or destroying links, no statement about which linking numbers occur in nature, and no relation between $Q_{\mathrm{link}}$ and $\theta_{\mathrm{vac}}$ beyond parity character.

## Five-Sentence Summary

1. The Gauss integral depends only on the position difference and the tangent cross product, so it is defined on oriented curves and is not an element of $\mathbb B$.
2. Spatial inversion is quaternion conjugation, giving $\vec r\mapsto-\vec r$; time reversal reverses orientation; charge conjugation does not move curves.
3. The signs follow: inversion and single-component reversal negate, proper rotations, double reversal, conjugation and exchange preserve.
4. The Hopf link gives $-1.000000$ on a $600\times600$ midpoint grid, with sign flips exactly in the predicted rows.
5. A $CP$-invariant configuration must be the unlink, the number is a quantised protected integer, and it is the discrete partner of the theta term.

## One-Sentence Version

The linking number is a parity-odd integer, so $CP$ invariance selects the unlink and no single quantity can be both a link charge and a $CP$-even label.

## What This Simplification Omits

- The introduction's framing; the derivation of the integrand transformation in full; the algebra ledger; the notation table and further reading.

Kept: the claim; the symbol list; the two inputs and orientation dependence; the three operations; the sign table with its two explanations; the verification with all five values; and the consequences including the theta-term comparison and the excluded reading.
