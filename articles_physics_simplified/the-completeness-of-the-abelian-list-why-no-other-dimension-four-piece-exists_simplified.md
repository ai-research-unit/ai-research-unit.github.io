# __The Completeness of the Abelian List: Why No Other Dimension-Four Piece Exists (simplified)__

----> <a href="../articles_physics/the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every local, gauge-invariant, Lorentz-invariant dimension-four structure of the abelian content is one of seven — $F^{2}$, $F\tilde F$, $\bar\psi i\mathbf{g}_{\imath} D_{\imath}\psi$, $\bar\psi\psi$, $(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)$, $\Xi^{\natural}\Xi$, $(\mathrm{Sc}\,\Xi^{\natural}\Xi)^{2}$ — and six are the list, the seventh a total derivative whose coefficient is the omitted $\theta$; no eighth exists because charge, dimension and Lorentz character exhaust the blocks and the redundancies remove only duplicates. Completeness is what turns the fields slot from a selection into a statement that can be checked: an omission becomes a claim about charge, dimension or Lorentz character, and a reader can test it by counting.

## The Load-Bearing Ideas

### 1. Seven, and six of them

The distinction is not pedantic. A selected list invites the question of what was left out and leaves every omission unanswerable; a complete list closes the category at dimension four, so an absent term is absent for a stated reason — it fails gauge invariance, it carries the wrong dimension, or a redundancy removes it. The boxed set has seven members; six are the list, since $F\tilde F$ is a total derivative whose coefficient is $\theta$. Complete means at dimension four, for this content, up to the redundancies — not at five or six (the tower's truncation is a choice of order), not that coefficients are known (a slot may be empty, the quartic if the scalar is dropped), and not for another content, where a non-abelian factor adds the adjoint curvature, self-couplings and a $\theta$ per factor.

### 2. The method

Enumerate by the number of fermion bilinears — a bilinear carries dimension three and leaves room for at most one derivative — then by derivatives, discarding at each step by gauge charge, Lorentz character and dimension, in that fixed order. Dimension four bounds both fields and derivatives, so the enumeration terminates; the redundancies come last because they can only remove a survivor. Locality, gauge invariance, Lorentz invariance and dimension four, with $[A]=[\Xi]=1$, $[\psi]=\tfrac32$, $[\partial]=1$, are exactly the conditions for a local term on this frame. The order of the filters is not arbitrary. Charge comes first because it is discrete and cheap: a monomial either carries zero total charge or it does not, and no derivative or contraction can repair a wrong charge. Lorentz character comes second because it is also discrete, and a non-scalar cannot be rescued by anything done afterwards. Dimension comes last because it is the only filter that involves a sum, and by then the survivors are few. Dimension four does the terminating: a term with more than four derivatives of the connection, or more than two fermion bilinears, or more than four scalars, is already above the cut, and there are finitely many ways to stay below it.

### 3. The enumeration

Connection only: $A^{2}$ is a mass, forbidden by gauge invariance (the shift moves it by $2A\partial\alpha+(\partial\alpha)^{2}$); $A^{3}$ is parity-odd; $A^{4}$ is not invariant. Two derivatives give exactly $F^{2}$ and $F\tilde F$; every other contraction is $F^{2}$ rewritten or gauge-dependent. Each failure is a different filter at work: the mass fails gauge invariance, the cubic fails parity, the quartic fails gauge invariance again, the one-derivative sector fails Lorentz character because there is no way to contract a single free index, and the two-derivative overcount is removed by the split just written. Two fermions: one derivative gives $\bar\psi\mathbf{D}\psi$, no derivative $\bar\psi\psi$ with $m$, and $\bar\psi\mathsf{V}_{\mathrm{vol}}\psi$ is removed by a chiral rotation; two derivatives are dimension five. Four fermions are dimension six. The scalar gives its three. Mixed: $\bar\psi\psi\,\Xi$ is gauge-forbidden for a charged $\Xi$ (charge $-Q_f+1$), $\bar\psi\psi\,\Xi^{\natural}\Xi$ is dimension five, and $(\Xi^{\natural}\Xi)F$ is not a scalar. Total: $2+2+0+3+0=7$. The count per family is what makes the total depend on the content: each species contributes one kinetic row and one mass row, and the seven is quoted for the abelian content with its species counted.

### 4. The redundancies

Integration by parts: $F\tilde F=\partial_{\imath} K_{\imath}$, with
$$
K_{\imath}=4\,\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\,\partial_\rho A_\sigma,
$$
the two-line proof using $F=2\partial A$ and the antisymmetry of $\epsilon$ to kill the $\partial\partial$ term. The identity is worth checking once by hand, because it is the only place in the enumeration where a total derivative hides a structure: the product rule splits the contraction into a term with both derivatives on $A$ and a term with one derivative on each, the first is symmetric in the pair of indices that $\epsilon$ carries and therefore vanishes, and the second is the divergence of the current. The current is not gauge invariant and does not need to be, since it is a potential for a gauge-invariant total derivative and only its boundary term survives. A total derivative vanishes in the variation with fields fixed on the boundary, so its coefficient is the unobservable $\theta$. The equations of motion, $D_{\imath} F_{\imath\jmath}=j_{\jmath}$ and $i\mathbf{g}_{\imath} D_{\imath}\psi=m\psi$, remove on-shell structures, so a complete list is a list of inequivalent rows. Off shell the two are different monomials; on shell they are the same number, and the action is only ever asked for its on-shell variation. The Bianchi identity removes derivative-of-$F$ structures, and Fierz reduces nothing at dimension four.

### 5. No eighth, the loophole, the tower

Suppose $O$ is dimension four, local, gauge and Lorentz invariant, not one of the seven. Charge: $A$ carries none, $\psi_f$ carries $Q_f$, $\bar\psi_f$ carries $-Q_f$, $\Xi$ carries $+1$, $\Xi^{\natural}$ carries $-1$, so equal $\Xi$ and $\Xi^{\natural}$ and paired fermions — five families. Dimension: field count fixed, derivative count what remains (connection at most two, fermion one, scalar two, mixed exhausted). Lorentz: every free index contracted. This is exhaustion, not classification, and the price and the gain are the same: the argument is tied to this content and this dimension, and every step is a count a reader can repeat rather than a theorem about an invariant ring. The loophole is topological: $\int F\tilde F=8\pi^{2}$ times an integer, but on the trivial bundle $F=\mathrm dA$ and the integral is zero; with no monopole the category closes it, and adding one would change the count. The tower: dimension five $\bar\psi\sigma F\psi$, six four-fermion, eight $F^{4}$; $F^{3}$ is absent because a six-form in four dimensions vanishes, so the first nonlinearity is $F^{4}$ and light-by-light is dimension eight. Stopping at four is the derivative cut's choice.

## What the Article Does Not Claim

- It does not claim completeness above four: the tower is infinite and the truncation a choice.
- It does not fix coefficients: a list of structures is a list of slots, and a slot may be empty.
- It does not extend to another content: a non-abelian factor adds the adjoint curvature, self-couplings and a $\theta$.
- It does not need Fierz at four: there are no four-fermion structures.

## Five-Sentence Summary

1. Seven structures at dimension four: $F^{2}$, $F\tilde F$, two fermion bilinears per species, and the scalar's three.
2. Six are the list; $F\tilde F$ is a total derivative whose coefficient is the omitted $\theta$.
3. No eighth exists, because charge, dimension and Lorentz character exhaust the blocks and the redundancies remove duplicates.
4. Completeness is about structures at one dimension, not coefficients and not the tower.
5. The one loophole is topological, and the category closes it because its content has no monopole and its field strength is exact.

## One-Sentence Version

Every local, gauge-invariant, Lorentz-invariant dimension-four structure of the abelian content is one of seven, six of them the list and the seventh the omitted total derivative, and no eighth exists because charge, dimension and Lorentz character exhaust the blocks.

## What This Simplification Omits

- The fuller conventions, the block list, the four-constraint prose, the connection-only and mixed subcases, the Fierz and Bianchi detail, the style remark, the twelve checks, the summary of notation, the summary, and the further reading.

Kept: the boxed seven; the fixed-order filters; the enumeration with the $A^{2}$/$A^{3}$/$A^{4}$ failures and the total $2+2+0+3+0=7$; $F\tilde F=\partial K$ with the Chern–Simons current; the on-shell and Bianchi reductions; the three-part no-eighth argument; the topological loophole; and the tower with $F^{3}=0$, $F^{4}$ at dimension eight and the truncation's status.
