# __The Variation in Frame Letters (simplified)__

----> <a href="../articles_physics/the-variation-in-frame-letters.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The dictionary from frame to metric is a quadratic map whose differential can be written in closed form and verified to machine precision, but the frame variation of the exact Hilbert functional cannot be obtained that way, because the scalar curvature is rational in the metric while the frame enters quadratically — so the polynomial actions have closed frame variations and the Hilbert action does not, and the Palatini route is a route rather than a result.

**Symbols:** $E_{\imath a}$ the frame as a matrix of legs, leg label $a$, coordinate label $\imath$, $\digamma_{ab}$ the metric on the natural product; $g_{\imath\jmath}=(E\digamma E^{\mathsf T})_{\imath\jmath}=\sum_{ab}E_{\imath a}\digamma_{ab}E_{\jmath b}$ the Gram matrix, $G_{\imath\jmath}$ its inverse, $\delta E$ a frame variation, $\delta g$ the induced metric variation, $\delta_{\imath\jmath}$ the Kronecker delta; $\Theta_{\imath\jmath}$ the projector combination that appears in the derivative, $\sqrt{|\det G|}$ the volume element, $\mathcal L$ a Lagrangian density; $R$ the scalar curvature, $S$ the action; $\mathbb B$ the biquaternion algebra.

## The Load-Bearing Ideas

### 1. The dictionary is a quadratic map

The Gram matrix is $g_{\imath\jmath}=(E\digamma E^{\mathsf T})_{\imath\jmath}=\sum_{a,b}E_{\imath a}\digamma_{ab}E_{\jmath b}$: the dictionary from frame to metric in one line, and everything the frame articles do with the metric — the volume element, the inverse Gram matrix, the curvature — is a function of this object. The map is quadratic — not linear, not rational — in the frame entries with constant coefficients, and that is the whole of the structure.

### 2. Its exact derivative, with a term that is easy to lose

Varying by $\delta E$ gives the exact identity $\delta g=(E\digamma)\delta E^{\mathsf T}+\delta E\,\digamma\,E^{\mathsf T}+\delta E\,\digamma\,\delta E^{\mathsf T}$, with no approximation and no term dropped; the first two terms are the linearised dictionary, the third is the quadratic remainder. It was checked to machine precision: on a random frame with entries of order one and a random perturbation of $0.37$ per leg component, the difference between the exact $\delta g$ and the three-term expression was $8.9\times10^{-16}$ on entries of size $2.2$ — the numerical zero; the linear part alone was off by $0.558$, the size of the third term. The Jacobian is $\partial g_{\imath\jmath}/\partial E_{\imath a}=(E\digamma)_{\jmath a}+\delta_{\imath\jmath}(E\digamma)_{\imath a}$, verified to $1\times10^{-8}$ over all sixty-four entries, which is the limit set by the difference step and not by the formula. The second term is easy to lose: dropping it and writing the derivative as $2(E\digamma)_{\jmath a}$ fails by $3.3$ on a frame of order one — the error is as large as the object. The neighbouring articles may write the simpler form and be right: if the covector contracted with the Jacobian is symmetric — and the stress tensor, the inverse Gram matrix and every $\Theta$ are — the two terms coincide after relabelling, so $\partial_{\imath a}(\sqrt{|\det G|}\mathcal L)=\sqrt{|\det G|}\Theta_{\imath\jmath}(E\digamma)_{\jmath a}$ is exact, and the two forms agree to the last bit, not merely to leading order.

### 3. The second term is the gap

The third term $\delta E\,\digamma\,\delta E^{\mathsf T}$ is one Gram product of the perturbations, and it is the whole of the difference between the linearised dictionary and the exact one. It is a Gram product and not an error: it has the same form as the metric itself with $\delta E$ in place of $E$, so the exact dictionary reads "the metric is the Gram matrix of the frame". It vanishes only when $\delta E\,\digamma\,\delta E^{\mathsf T}=0$, a restriction on the direction of the perturbation, and the corpus's perturbations do not meet it; in particular a variation in a general direction at a general point produces it at first order in the variation squared, which is exactly what a variation of the Hilbert action would need.

### 4. Why the quadratic action is closed and the Hilbert action is not

A functional polynomial in the metric has a closed-form frame variation: substitute the three-term expansion, and every power of $g$ becomes a finite sum of powers of $\delta E$. The Hilbert Lagrangian is not polynomial in the metric, and that is the whole obstruction: the scalar curvature contains the inverse Gram matrix, and $(g+\delta g)^{-1}=g^{-1}-g^{-1}\delta gg^{-1}+g^{-1}\delta gg^{-1}\delta gg^{-1}-\cdots$ is an infinite series, which the three-term expansion of $\delta g$ turns into an infinite series in $\delta E$. The series converges, so the frame variation exists, but its closed form is not available by expansion, and no rearrangement of the dictionary has yet produced it. This is a statement about the functional and not about the algebra: the algebra writes $R$ as a trace of the squared Dirac operator, which is algebra-writable, but a trace of an operator's square is not polynomial in the frame either. The ordinary tensor treatment gets away with it by varying the metric and never the frame: $\delta S/\delta g_{\imath\jmath}$ is a rational expression whose closed form is the Einstein tensor.

### 5. The Palatini route, and what is verified versus owed

The standard way out is to treat the connection as independent: the functional becomes polynomial in the frame and the connection separately, the frame variation is algebraic — the Einstein tensor again — and the connection variation gives metric compatibility and vanishing torsion. The corpus is unusually placed to take it, holding both variables already: the frame as a set of legs, and the connection as a $\mathbb B$-valued one-form; the Palatini structure needs no object the corpus lacks. What it still needs: the corpus's connection is $\mathbb B$-valued, and the Palatini variation needs it valued in the Lorentz algebra of the frame's own metric, with a normalisation that makes the curvature the right two-form. So the route is a route and not a result: it converts the problem from "differentiate a rational function of the metric" — impossible in closed form — into "write the connection's dictionary", which is bookkeeping. Verified: the exact three-term expansion to $9\times10^{-16}$; the full Jacobian with its $\delta_{\imath\jmath}$ term to $10^{-8}$; the collapse of the two Jacobian forms when the contracted object is symmetric, to the last bit. Owed: the frame variation of the exact Hilbert functional in closed form, or a demonstration that the Palatini route supplies it once the connection's dictionary is written; and the variation of the boundary term's extrinsic curvature.

## What the Article Does Not Claim

It does not claim the frame variation of the exact Hilbert functional is available: it is owed. It does not claim the quadratic remainder is an error: it is the metric of the perturbation. It does not claim the simpler Jacobian form is generally valid: it is exact only when the contracted object is symmetric. It does not claim the Palatini route settles the problem: it is a route, dependent on writing the connection's dictionary. It does not claim the Hilbert variation does not exist: the series converges; it is the closed form that is unavailable. It does not claim the obstruction is algebraic: it is a statement about the functional.

## Five-Sentence Summary

1. The frame-to-metric dictionary is quadratic, and its differential is a three-term exact identity.
2. The identity is verified to $8.9\times10^{-16}$, its Jacobian to $1\times10^{-8}$, and the dropped second term would cost an error as large as the object.
3. The third term is the gap: a Gram product of the perturbations that does not vanish for a general variation.
4. Polynomial actions therefore have closed frame variations while the Hilbert action does not, because its inverse Gram matrix expands in an infinite series.
5. The Palatini route converts the problem into writing the connection's dictionary, and that remains owed along with the boundary term's variation.

## One-Sentence Version

The dictionary's differential is exact and cheap while the Hilbert functional's is not, because the metric enters quadratically but the scalar curvature is rational in it — a defect of the functional, not of the algebra.

## What This Simplification Omits

- The detailed entry-by-entry Jacobian derivation; the Palatini bookkeeping details; the summary and further reading.

Kept: the claim; the symbol list; the quadratic dictionary; the three-term identity with all three precision figures and the $3.3$ failure; the symmetry explanation of the simpler form; the gap term; the polynomial-versus-rational obstruction with the inverse series; the Palatini route and its condition; what is verified and owed; every non-claim.
