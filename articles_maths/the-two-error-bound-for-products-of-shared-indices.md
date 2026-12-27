# __The Two-Error Bound for Products of Shared Indices__

## Introduction

This article is the public synthesis of the tensor-geometry estimates for products of shared indices and the asymptotic per-copy form. It states the finite two-error bound for products of shared indices, its per-copy corollary, and the arithmetic integrality consequence used over number fields. The elementary half-perimeter and spectral points are in *Submodular Spectral Functionals and the Half-Perimeter* and *Spectral Points and the Restriction Order*; the planar functional and its sum bound are in *The Half-Perimeter Functional and the Sum Bound*; the proof architecture is in *Wire Capacity and the Two-Error Bound* and *The Modular Two-Error Bound and Cube-Exclusion Compression*.

## Products of shared indices

Let $S\subset\mathbb R^2$ be finite and let $Y$ be a product of shared indices on nonempty subsets of $S$, with the convention that the factors act at the same points and the cost is additive:

$$
Y=\bigotimes_{\kappa}D_{I_\kappa}(d_\kappa),\qquad
w(Y)=\sum_\kappa\Delta(I_\kappa)\log_2d_\kappa .
$$

**Theorem (finite two-error bound for products).** Let $Y$ be such a product and let

$$
Y=Z+G+L,\qquad Z\in2^{-b}\mathbb Z,\qquad G\in2^q\mathbb Z
$$

entrywise with $b\ge0$, $q\ge1$. Put

$$
\alpha=\log_2\Bigl(1+3\frac{\|L\|_F}{\|Y\|_F}\Bigr),\qquad
\beta=\frac{b}{b+q}.
$$

If $\alpha+\beta<1$ then

$$
(1-\alpha-\beta)\,P(Y)-P(Z)
\le(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+\Delta(S)\log_2 3,
$$

where $D_Y$ is the number of entries of $Y$ including zeros. In particular $P(Z)$ is a lower bound for the geometric value up to the stated error. The displayed bound keeps the $\Delta(S)\log_2 3$ term even when $L=0$; the sharper modular Theorem 8.1 removes that loss and gives $P(Z)\ge w(Y)$ when $Y$ is integral and congruent modulo two with no norm error.

## The per-copy corollary

**Corollary (per-copy form).** Fix a product $Y$ of shared indices and suppose

$$
Y^{\otimes n}=Z_n+G_n+L_n,\qquad
\frac{b_n}{q_n}\to0,\qquad
\frac{\|L_n\|_F}{\|Y\|_F^n}\to0,
$$

where $Z_n\in2^{-b_n}\mathbb Z$ and $G_n\in2^{q_n}\mathbb Z$ entrywise. Then

$$
\liminf_{n\to\infty}\frac1nP(Z_n)\ge w(Y).
$$

Moreover, if $Z_n$ is a sum of $2^{o(n)}$ tensor restrictions of products of wires on $S$, then some wire product in the sum has weighted wire length at least $n\,w(Y)-o(n)$.

*Proof.* The first assertion is the two-error bound with $\alpha_n\to0$, $\beta_n\to0$ and division by $n$; the sum rule of *The Half-Perimeter Functional and the Sum Bound* gives

$$
P\Bigl(\sum_{\jmath=1}^mV_{\jmath}\Bigr)\le\Delta(S)\log_2\Bigl(\sum_{\jmath=1}^m2^{P(V_{\jmath})/\Delta(S)}\Bigr),
$$

and hence at most $\max_{\jmath}P(V_{\jmath})+\Delta(S)\log_2m$. With $m=2^{o(n)}$ the logarithmic term is $o(n)$, so the maximum summand must carry the bound.

**Interpretation.** A sum of few wire products can reproduce a product of shared indices only if one of its wire products already has nearly the full weighted wire length. This is the tensor-capacity phenomenon of *Rate, Capacity and the Asymptotics of Codes* transplanted to the geometric cost: the asymptotic rate of the copy is $w(Y)$ per copy and cannot be distributed among a small number of lower-cost summands.

## Arithmetic integrality

**Corollary (integral approximations).** If $Z$ is an integer tensor congruent to $Y$ modulo two and $P(Z)$ is the geometric value, then the displayed planar bound with $L=0$ and $q=1$ retains the $\Delta(S)\log_2 3$ loss. The sharper modular bound of Theorem 8.1, which has the entropy term $h(\gamma,\alpha,\beta)$ and no separate constant loss, gives the exact inequality $P(Z)\ge w(Y)$. Thus the geometric lower bound is valid for integral approximations modulo two without a norm error. The identification of $P$ with the planar spectral value is Theorem 1.1.

**Corollary (complex extension).** Over $\mathbb C$ the ordinary rational evaluations of a modular plane extend to complex tensors (Proposition 3.1), so the two-error bound holds for complex approximations with the same constants. The field-trace application is in *Arithmetic Rate Transfer Across Places*.

## Summary

For a product $Y$ of shared indices with cost $w(Y)$, a decomposition $Y=Z+G+L$ with a small norm error and a congruence error gives a lower bound on $P(Z)$ within the two-error constants. At the $n$-th tensor power, if the norm error and the ratio of denominator to congruence bits vanish, then the per-copy value of $Z_n$ is at least $w(Y)$; if $Z_n$ is a sum of subexponentially many wire products, one wire product carries $n\,w(Y)-o(n)$ bits. Integral approximations modulo two satisfy $P(Z)\ge w(Y)$ by the sharper modular bound of Theorem 8.1.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Y$ | Product of shared indices |
| $w(Y)$ | Weighted wire cost |
| $b,q$ | Denominator and congruence exponents |
| $D_Y$ | Number of entries |
| $\alpha,\beta$ | Error and denominator fractions |
| $P$ | Supremum spectral functional |
| $Z_n,G_n,L_n$ | Approximating, divisible and small parts |

## Further Reading

- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- The corpus articles *Wire Capacity and the Two-Error Bound* and *The Modular Two-Error Bound and Cube-Exclusion Compression*.
- The corpus article [The Primal Face of the Two-Error Bound: Decompositions and the Achievability Question](the-primal-face-of-the-two-error-bound-decompositions-and-the-achievability-question.html), for the primal value and the achievability questions.
