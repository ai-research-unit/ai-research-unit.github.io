# __The Vector Ward Identity and Why the Charge Is Not Renormalised (simplified)__


**Charge convention.** The corpus charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$); rationalized amplitude factors are written explicitly as $2\sqrt{2}\,\pi e$.


----> <a href="../articles_physics/the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The vector Ward identity is exact,
$$
k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k),
\qquad
Z_1=Z_2,
\qquad
e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0,
$$
so the vertex's renormalisation equals the fermion field's and the charge is renormalised by the photon field alone. The charge does run — the running is the photon field's $Z_3$ — and what does not happen is a separate renormalisation of the vertex: no separate charge counterterm is needed.

## The Load-Bearing Ideas

### 1. The identity is the local phase's conservation

The identity has three derivations. The path integral changes variables by a local phase, $\psi\to e^{2\pi i e\,\chi}\psi$ and $A_{\imath}\to A_{\imath}-\partial_{\imath}\chi$: the measure and the action are invariant, and the variation of the source terms gives the difference of the two fermion propagators, with a delta function at each fermion position. The Schwinger–Dyson route inserts the conserved current, $\partial_{\imath} J_{\imath}=0$, into the fermion propagator's equation, and the insertion is the vertex. The diagrammatic route says the sum of the vertex's and the self-energy's divergences cancels, and the identity is why the cancellation is exact. In position space the identity is the conservation of the current at an insertion,
$$
\partial_{\imath}^{(x)}\bigl\langle T\,J_{\imath}(x)\,\psi(x_1)\bar\psi(x_2)\bigr\rangle
=-ie\bigl[\delta^{4}(x-x_1)-\delta^{4}(x-x_2)\bigr]
\bigl\langle T\,\psi(x_1)\bar\psi(x_2)\bigr\rangle ,
$$
and the right-hand side is not zero: the current is conserved except at the points where the fermion fields sit, and the two contact terms are the two external legs. That is why the identity relates $Z_1$ to $Z_2$ and not to $Z_3$: the identity is a statement about the vertex and the two fermion propagators at once, and the photon leg does not appear on either side. The three routes agree because they are the same statement in three languages — the local phase is a symmetry of the measure, of the equations and of the diagrams — and the agreement is what makes the identity exact rather than a one-loop accident.

### 2. The tree check and the all-orders argument

The vector Ward identity is the statement that the divergence of the vertex is the difference of the inverse propagators. At tree it is one line: the vertex is $\mathbf{g}_{\imath}$ and the inverse propagator is $\mathbf{g}_{\imath} p_{\imath}-m$, so
$$
k_{\imath}\mathbf{g}_{\imath}=\mathbf{g}_{\imath} k_{\imath}=(\mathbf{g}_{\imath} p_{\imath}-m)-(\mathbf{g}_{\imath}(p_{\imath}-k_{\imath})-m)=S^{-1}(p)-S^{-1}(p-k),
$$
and between on-shell spinors the two sides vanish separately, $k_{\imath}\bar u(p)\mathbf{g}_{\imath} u(p-k)=0$ — the conserved current. The identity is not an approximation: at every order the momentum insertion replaces the internal fermion propagator by its inverse at $p$ and at $p-k$, and the two terms telescope. The only subtlety is the shift of the loop momentum, which is exact for the logarithm and ambiguous only for a quadratic divergence; the quadratic piece is absent by transversality, so the identity survives regularisation. The identity therefore holds at every order, not by a cancellation of diagrams but by an algebraic identity inside each diagram, and that is a stronger statement than the sum of the divergences cancelling. The three primitives are the photon self-energy, the fermion self-energy and the vertex; the identity relates their divergent parts, and the relation is what makes the theory renormalisable with one charge. Its content is local: it is the conservation of the phase current at the point where the photon attaches, not a global statement about an amplitude.

### 3. $Z_1=Z_2$ at all orders

Write the renormalised quantities in terms of the bare ones: $\Gamma_{\imath}=Z_1\Gamma_{\mathrm{bare},\imath}$, $S=Z_2S_{\mathrm{bare}}$, $A_{\imath}=Z_3^{1/2}A_{\mathrm{bare},\imath}$. The identity in renormalised quantities is the same as the bare identity, and substituting the constants gives $Z_1=Z_2$: the vertex's divergence and the fermion's are the same number. The equality is not a cancellation of two independently computed constants that happen to agree; it is the identity read at the pole, and it holds to all orders in the abelian theory.

| constant | one loop | what it multiplies |
|---|---|---|
| $Z_1$ | $1-\dfrac{2\pi\alpha_u}{4\pi}\dfrac{1}{\bar\epsilon}$ | the vertex |
| $Z_2$ | $1-\dfrac{2\pi\alpha_u}{4\pi}\dfrac{1}{\bar\epsilon}$ | the fermion field |
| $Z_3$ | $1-\dfrac{2\pi\alpha_u}{3\pi}\dfrac{1}{\bar\epsilon}$ | the photon field |
| $Z_1/Z_2$ | $1$ | nothing |

The individual constants are gauge-dependent — a change of gauge moves $Z_1$ and $Z_2$ together — but the ratio is gauge-independent, which is why the physical charge can be built from it. The product $Z_1^{-1}Z_2Z_3^{-1/2}$ is the object with a meaning, and only its gauge-invariant residue enters the physical charge.

### 4. The charge is renormalised by the photon alone

The charge is the vertex's coefficient, and its renormalisation is
$$
e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0 ,
$$
because $Z_1=Z_2$ exactly: the fermionic constants cancel and the charge's running is the photon field's. In Feynman gauge the constant is $Z_3^{-1/2}=1+2\pi\alpha_u/(6\pi\bar\epsilon)+\cdots$, so the renormalised charge exceeds the bare one by $3.87\times10^{-4}/\bar\epsilon$ at $\alpha_u=1.161410\times10^{-3}$. This is the precise sense in which "the charge is not renormalised": no separate charge counterterm is needed, and the whole running is the photon's self-energy. A theory with $Z_1\neq Z_2$ would need one, and the non-abelian theory is the example where the ratio is not one: its field strength carries a commutator, so the gauge field carries charge and the vertex's renormalisation is not the fermion's, and the Slavnov–Taylor identity ties the fermion-gluon vertex to the ghost-gluon vertex instead.

### 5. The numbers and what the identity does not say

The running's numbers are $\alpha_u^{-1}(0)=861.023$ and $\alpha_u^{-1}(M_Z)=803.934$, a difference $9.09$; the coefficient is $\beta(2\pi\alpha_u)=2(2\pi\alpha_u)^{2}/(3\pi)\sum_fQ_f^{2}=28(2\pi\alpha_u)^{2}/(9\pi)$ with $\sum_fQ_f^{2}=14/3$. The Landau pole sits at $\mu\approx10^{280}\mu_0$, which is unreachable, and the identity says the pole is the photon field's. The identity does not say the charge is constant: it says the vertex and the fermion legs carry the same divergence, so their ratio is finite and the running is the photon's. Charge ratios are therefore renormalisation-group invariants, the proton's charge and the electron's stay equal in magnitude at every scale, the atom stays neutral, and the single charge matrix of the census is enough. The common factor moves every charge by $3.5\%$ between zero momentum and the $Z$ scale, and no ratio moves. It does not say $Z_3=1$: the photon field is renormalised, and $Z_3$'s residue is the $\beta$ function. And it does not apply to the axial current, whose identity is anomalous.

## What the Article Does Not Claim

- It does not compute the finite part of the vertex or the self-energy; the one-loop slot does.
- It does not extend the identity to the non-abelian theory, where $Z_1=Z_2$ fails and the charge's running has a second source.
- It does not claim the charge is constant; it claims the vertex and fermion divergences cancel in the ratio.
- It does not generate the photon mass the identity forbids.

## Five-Sentence Summary

1. The vector Ward identity $k_{\imath}\Gamma_{\imath}=S^{-1}(p)-S^{-1}(p-k)$ is exact at every order and makes the vertex and the fermion field share their divergence.
2. The Ward identity $k_{\imath}\Gamma_{\imath}=S^{-1}(p)-S^{-1}(p-k)$ passes its tree check and telescopes at all orders, giving $Z_1=Z_2$.
3. The charge is $e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0$, so only the photon field renormalises it.
4. The constants are gauge-dependent but their ratio is not, and $Z_3^{-1/2}=1+2\pi\alpha_u/(6\pi\bar\epsilon)$ gives the $3.87\times10^{-4}$ excess.
5. The running is $861.023$ to $803.934$, with $\beta=28(2\pi\alpha_u)^{2}/(9\pi)$ and a Landau pole at $10^{280}$ times the reference scale, unreachable.

## One-Sentence Version

The exact Ward identity $k_{\imath}\Gamma_{\imath}=S^{-1}(p)-S^{-1}(p-k)$ makes $Z_1=Z_2$, so the charge is renormalised only by the photon field, $e_{\mathrm R}=Z_3^{-1/2}e_0$, and its running is the photon's self-energy.

## What This Simplification Omits

- The conventions preamble, the checks list, the notation table and the further reading.

Kept: the three routes and the coordinate form; the tree check and the all-orders telescoping; the $Z_1=Z_2$ table; the charge formula and the $3.87\times10^{-4}$; and the running numbers with the pole.
