# __Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/entropy-inequalities-subadditivity-monogamy-and-the-cut-bound-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the register the entropy obeys subadditivity, the Araki–Lieb triangle, strong subadditivity and monogamy of concurrence; the first three are standard finite-dimensional theorems, the monogamy is a pure three-qubit theorem and a constraint for mixed states, and the area law is a hypothesis-bearing bound on ground states, not a universal inequality.

**Symbols:** $\tilde\rho_{AB}$ state on $\mathbb{B}\otimes\mathbb{B}$; $S$ von Neumann entropy; $I(A:B)$ mutual information; $\mathcal C_{AB}$ concurrence; $S_n(A)$ Rényi moments.

## The Load-Bearing Ideas

### 1. Subadditivity and the triangle

$I(A:B)=S(A)+S(B)-S(AB)=D(\tilde\rho_{AB}\|\tilde\rho_A\otimes\tilde\rho_B)\ge0$, so $S(AB)\le S(A)+S(B)$ with equality iff product. Purification gives $\lvert S(A)-S(B)\rvert\le S(AB)$. Bell pair saturates both.

### 2. Strong subadditivity

$S(AB)+S(BC)-S(B)-S(ABC)\ge0$ (Lieb–Ruskai). GHZ is strict by one bit: $S(ABC)=0$, $S(AB)=S(BC)=S(B)=\ln2$.

### 3. Monogamy

For pure three-qubit states $\mathcal C_{AB}^2+\mathcal C_{AC}^2\le\mathcal C_{A(BC)}^2$: one factor's entanglement cannot be shared without bound. It is independent of subadditivity.

### 4. Replica moments, cut bound, Shearer

$\operatorname{tr}\rho_A^n$ determines $S(A)$; the cut bound $S(A)\le c\,\lvert\partial A\rvert\log d$ holds for gapped ground states and not for arbitrary states. Shearer is classical (diagonal Peirce) and does not imply SSA.

## What the Article Does Not Claim

It does not prove the theorems and does not assert the area law for all states or off the hypotheses of the chain.

## Five-Sentence Summary

1. $I(A:B)\ge0$ gives subadditivity.
2. Purification gives the triangle.
3. Strong subadditivity is Lieb–Ruskai and strict on GHZ.
4. Concurrence is monogamous.
5. The cut bound is a ground-state statement; Shearer is classical.

## One-Sentence Version

The register's entropy obeys the standard finite-dimensional inequalities, with monogamy for the pure three-qubit case and the cut bound only under its stated hypotheses.

## What This Simplification Omits

- The balanced and three-term examples; the derivation of the replica moments; the notation table.
