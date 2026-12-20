# __The Associative Bilinear Forms and the Dual of the Duo-Complex Algebra__

## Introduction

This article determines the complex bilinear forms $\beta:\mathcal{D}\times\mathcal{D}\to\mathbb{C}$ that are associative with respect to the duo-complex product,
$$
\beta(Q_1Q_2,Q_3)=\beta(Q_1,Q_2Q_3),
$$
and relates them to the dual space $\mathcal{D}^{*}$.

## The Associative Bilinear Forms

**The associative bilinear forms form a two-dimensional space and are read off the first argument and the idempotent coefficient of the second.**

**Theorem (the associative forms).** A bilinear form $\beta:\mathcal{D}\times\mathcal{D}\to\mathbb{C}$ is associative if and only if there exist $A,B\in\mathbb{C}$ such that
$$
\beta(Q_1,Q_2)=A\,Q_{1\mathrm{id}}Q_{2\mathrm{id}}
+B\,Q_{1\mathrm{nil}}Q_{2\mathrm{id}}
=Q_{2\mathrm{id}}\bigl(A Q_{1\mathrm{id}}+B Q_{1\mathrm{nil}}\bigr)
$$
for all $Q_1,Q_2\in\mathcal{D}$.

*Proof.* Put
$$
A=\beta(\Pi_{\mathrm{id}},\Pi_{\mathrm{id}}),\quad
B=\beta(\Pi_{\mathrm{nil}},\Pi_{\mathrm{id}}),\quad
C=\beta(\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}),\quad
D=\beta(\Pi_{\mathrm{nil}},\Pi_{\mathrm{nil}}).
$$
The associativity condition for the triple $(\Pi_{\mathrm{id}},\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}})$ gives
$$
\beta(\Pi_{\mathrm{id}}^{2},\Pi_{\mathrm{nil}})=\beta(\Pi_{\mathrm{id}},\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}})
\quad\Longrightarrow\quad C=0.
$$
For the triple $(\Pi_{\mathrm{nil}},\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}})$,
$$
\beta(\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}})=\beta(\Pi_{\mathrm{nil}},\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}})
\quad\Longrightarrow\quad D=0.
$$
The remaining triples reduce to identities using $\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}}$, $\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0$, $\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}}$ and $\Pi_{\mathrm{nil}}^{2}=0$; the only remaining coefficients are $A$ and $B$. Conversely, substituting the displayed expression verifies both sides for all $Q_1,Q_2,Q_3$. ∎

**Corollary (dimension).** The space of associative complex bilinear forms on $\mathcal{D}$ has complex dimension $2$.

**The two basis forms.** The two parameters $A,B$ give the forms
$$
\beta_{1}(Q_1,Q_2)=Q_{1\mathrm{id}}Q_{2\mathrm{id}},\qquad
\beta_{2}(Q_1,Q_2)=Q_{1\mathrm{nil}}Q_{2\mathrm{id}}.
$$
Both are associative; neither is symmetric.

**Proposition (degeneracy).** Let $(A,B)\neq(0,0)$. The right radical of $\beta_{A,B}$ is
$$
\{Q_2:\beta_{A,B}(Q_1,Q_2)=0\text{ for all }Q_1\}=\mathbb{C}\Pi_{\mathrm{nil}},
$$
and the left radical is the line
$$
\{Q_1:\beta_{A,B}(Q_1,Q_2)=0\text{ for all }Q_2\}
=\{Q_1:A Q_{1\mathrm{id}}+B Q_{1\mathrm{nil}}=0\}.
$$
In particular, no nonzero associative bilinear form is nondegenerate on either side. For $(A,B)=(0,0)$ the form is zero and both radicals are $\mathcal{D}$.

*Proof.* The form is $Q_{2\mathrm{id}}(A Q_{1\mathrm{id}}+B Q_{1\mathrm{nil}})$, so it vanishes for all $Q_1$ exactly when $Q_{2\mathrm{id}}=0$, and it vanishes for all $Q_2$ exactly when the coefficient $A Q_{1\mathrm{id}}+B Q_{1\mathrm{nil}}$ vanishes. ∎

## The Dual Space

**The dual has the dual basis and the transpose actions are explicit.**

Let $\mathcal{D}^{*}$ be the complex dual of $\mathcal{D}$, with the dual basis $\varepsilon^{\mathrm{id}},\varepsilon^{\mathrm{nil}}$ characterized by
$$
\varepsilon^{\mathrm{id}}(\Pi_{\mathrm{id}})=1,\quad
\varepsilon^{\mathrm{id}}(\Pi_{\mathrm{nil}})=0,\qquad
\varepsilon^{\mathrm{nil}}(\Pi_{\mathrm{id}})=0,\quad
\varepsilon^{\mathrm{nil}}(\Pi_{\mathrm{nil}})=1.
$$
A functional is written $f=f_{\mathrm{id}}\varepsilon^{\mathrm{id}}+f_{\mathrm{nil}}\varepsilon^{\mathrm{nil}}$, so that
$$
f(Q)=f_{\mathrm{id}}Q_{\mathrm{id}}+f_{\mathrm{nil}}Q_{\mathrm{nil}}.
$$

**Proposition (the transpose actions).** Define
$$
(L_Q^{*}f)(R)=f(QR),\qquad (R_Q^{*}f)(R)=f(RQ).
$$
Then
$$
L_Q^{*}f=f(Q)\,\chi,\qquad R_Q^{*}f=Q_{\mathrm{id}}f,
$$
where $\chi=\varepsilon^{\mathrm{id}}$ is the character functional.

*Proof.* Using $QR=R_{\mathrm{id}}Q$,
$$
(L_Q^{*}f)(R)=f(R_{\mathrm{id}}Q)=R_{\mathrm{id}}f(Q)=f(Q)\chi(R).
$$
Using $RQ=Q_{\mathrm{id}}R$, $(R_Q^{*}f)(R)=Q_{\mathrm{id}}f(R)$. ∎

**The associated maps to the dual.** For an associative form $\beta_{A,B}$ the maps
$$
\Phi_{\ell}(Q_1)=\beta_{A,B}(Q_1,\cdot),\qquad
\Phi_{r}(Q_2)=\beta_{A,B}(\cdot,Q_2)
$$
are linear. By the formula for $\beta_{A,B}$,
$$
\Phi_{\ell}(Q_1)
=(A Q_{1\mathrm{id}}+B Q_{1\mathrm{nil}})\,\varepsilon^{\mathrm{id}},
\qquad
\Phi_{r}(Q_2)
=Q_{2\mathrm{id}}\bigl(A\,\varepsilon^{\mathrm{id}}+B\,\varepsilon^{\mathrm{nil}}\bigr).
$$
Thus $\Phi_{\ell}$ has rank one with kernel the line $A Q_{\mathrm{id}}+B Q_{\mathrm{nil}}=0$ and image $\mathbb{C}\varepsilon^{\mathrm{id}}$; $\Phi_{r}$ has rank one with kernel $\mathbb{C}\Pi_{\mathrm{nil}}$ and image $\mathbb{C}(A\varepsilon^{\mathrm{id}}+B\varepsilon^{\mathrm{nil}})$.

## The Associativity as a Module Identity

**Associativity says that the maps to the dual intertwine the two multiplications.**

**Proposition.** Let $\beta$ be associative and put $\Phi_{\ell}(Q_1)=\beta(Q_1,\cdot)$ and $\Phi_{r}(Q_2)=\beta(\cdot,Q_2)$. Then for all $Q_1,Q_2$,
$$
\Phi_{\ell}(Q_1Q_2)=\Phi_{\ell}(Q_1)\circ L_{Q_2},\qquad
\Phi_{r}(Q_2Q_1)=\Phi_{r}(Q_1)\circ R_{Q_2}.
$$

*Proof.* Evaluate both sides on $Q_3$:
$$
\Phi_{\ell}(Q_1Q_2)(Q_3)=\beta(Q_1Q_2,Q_3)=\beta(Q_1,Q_2Q_3)
=\Phi_{\ell}(Q_1)(Q_2Q_3)=\bigl(\Phi_{\ell}(Q_1)\circ L_{Q_2}\bigr)(Q_3).
$$
For the second identity,
$$
\Phi_{r}(Q_2Q_1)(Q_3)=\beta(Q_3,Q_2Q_1)=\beta(Q_3Q_2,Q_1)
=\Phi_{r}(Q_1)(Q_3Q_2)=\bigl(\Phi_{r}(Q_1)\circ R_{Q_2}\bigr)(Q_3). \qquad∎
$$

**The two identities are two readings of the associativity of $\beta$.** They also show that the ranks computed above are preserved by the multiplications: $\Phi_{\ell}(Q_1Q_2)$ factors through $L_{Q_2}$, and $\Phi_{r}(Q_2Q_1)$ factors through $R_{Q_2}$.

## Summary

The associative complex bilinear forms on $\mathcal{D}$ are exactly
$$
\beta_{A,B}(Q_1,Q_2)
=Q_{2\mathrm{id}}\bigl(AQ_{1\mathrm{id}}+BQ_{1\mathrm{nil}}\bigr),
\qquad A,B\in\mathbb{C},
$$
a two-dimensional space spanned by $\beta_1(Q_1,Q_2)=Q_{1\mathrm{id}}Q_{2\mathrm{id}}$ and $\beta_2(Q_1,Q_2)=Q_{1\mathrm{nil}}Q_{2\mathrm{id}}$. For $(A,B)\neq(0,0)$, the right radical is $\mathbb{C}\Pi_{\mathrm{nil}}$ and the left radical is the line $AQ_{\mathrm{id}}+BQ_{\mathrm{nil}}=0$; no nonzero form is nondegenerate. On the dual with basis $\varepsilon^{\mathrm{id}},\varepsilon^{\mathrm{nil}}$, the transpose actions are $L_Q^{*}f=f(Q)\chi$ and $R_Q^{*}f=Q_{\mathrm{id}}f$. The maps $\Phi_{\ell},\Phi_{r}$ associated to an associative form intertwine the multiplications according to $\Phi_{\ell}(Q_1Q_2)=\Phi_{\ell}(Q_1)\circ L_{Q_2}$ and $\Phi_{r}(Q_2Q_1)=\Phi_{r}(Q_1)\circ R_{Q_2}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\beta_{A,B}(Q_1,Q_2)=Q_{2\mathrm{id}}(AQ_{1\mathrm{id}}+BQ_{1\mathrm{nil}})$ | the general associative bilinear form |
| $\beta_1,\beta_2$ | the two basis forms |
| $\varepsilon^{\mathrm{id}},\varepsilon^{\mathrm{nil}}$ | the dual basis of $\mathcal{D}^{*}$ |
| $L_Q^{*}f=f(Q)\chi$ | the transpose of the left multiplication |
| $R_Q^{*}f=Q_{\mathrm{id}}f$ | the transpose of the right multiplication |
| $\Phi_{\ell}(Q)=\beta(Q,\cdot)$, $\Phi_{r}(Q)=\beta(\cdot,Q)$ | the maps to the dual |
| $\Phi_{\ell}(Q_1Q_2)=\Phi_{\ell}(Q_1)\circ L_{Q_2}$ | associativity as an intertwining identity |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the left and right multiplications.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the radicals of the forms.
- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space-theoretic dual and its forms.