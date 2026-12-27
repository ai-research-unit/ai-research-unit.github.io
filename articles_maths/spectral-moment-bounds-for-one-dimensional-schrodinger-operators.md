# __Spectral Moment Bounds for One-Dimensional Schrödinger Operators__

## Introduction

The self-adjoint operators of *The Spectra of Self-Adjoint Operators of the Form* are treated one at a time: the spectral theorem, the Rayleigh quotient, the positivity criterion. The present article puts a family of operators side by side and asks for a bound on the whole family at once. The family is the one-dimensional Schrödinger family
$$
H_V=-\frac{d^2}{dx^2}-V(x)\quad\text{on }L^2(\mathbb R),
$$
indexed by the potential $V\ge0$, and the quantity bounded is the sum of the powers of the negative eigenvalues,
$$
\sum_k |\lambda_k(V)|^{\gamma}\le C_{\gamma,1}\int_{\mathbb R}V(x)^{\gamma+\frac12}\,dx ,
$$
in terms of the same power of the potential. The inequality is the one-dimensional case of the Lieb–Thirring family; the subject of the article is what it says, what its sharp constant is and is not, and why the one-dimensional form is special.

The biquaternionic part of the corpus is not used here beyond the operator notation of the companion articles: the Schrödinger operator in biquaternionic form has the same spectrum, and the bounds below are statements about that spectrum.

## The Operator Family and Its Negative Spectrum

The form
$$
\mathfrak{q}_V(f)=\int_{\mathbb R}\Bigl(|f'(x)|^2-V(x)|f(x)|^2\Bigr)\,dx,\qquad f\in C_c^{\infty}(\mathbb R),
$$
is the quadratic form of $H_V$. When $V\ge0$ is locally integrable and $V$ is not too large at infinity, the form is bounded below and closed on $H^1(\mathbb R)$; $H_V$ is its associated self-adjoint operator, by the representation theorem of *Closed Forms and the Associated Operator*. The negative spectrum, if present, is discrete: the min–max principle of *The Spectra of Self-Adjoint Operators of the Form* shows that only finitely many eigenvalues lie below $0$ when $V\in L^1(\mathbb R)$, and each has finite multiplicity.

Write $V_-=\max(-V,0)$ and $V_+=(-V+V_-)\cdot(-1)$, so that $V_-$ is the negative part of the potential. The bounds of this article are stated in terms of the positive function $V_-$.

## The $L^1$ Bound

The first bound counts the eigenvalues and uses only the $L^1$ norm of $V_-$. It is the one-dimensional form of Bargmann's bound: if $V_-\in L^1(\mathbb R)$ and $|x|V_-\in L^1(\mathbb R)$, then
$$
N(V)\le 1+\int_{\mathbb R}|x|\,V_-(x)\,dx ,
$$
where $N(V)$ is the number of negative eigenvalues counted with multiplicity (Bargmann's argument; the sharp one-dimensional form is due to Hundertmark–Lieb–Thomas — standard literature, cited). The bound is the $\gamma=\frac12$ end of the family, where the exponent $\gamma+\frac12=1$ matches the $L^1$ norm.

## The Moment Inequality

**Theorem (one-dimensional Lieb–Thirring inequality, standard literature, cited).** For every $\gamma>0$ there is a constant $C_{\gamma,1}>0$ such that, for every $V\ge0$,
$$
\sum_k |\lambda_k(V)|^{\gamma}\le C_{\gamma,1}\int_{\mathbb R}V(x)^{\gamma+\frac12}\,dx .
$$

The case $d=1$ is due to Lieb and Thirring (1976) for $\gamma\ge\frac12$; the range $\gamma>0$ was obtained later (Weidl). The inequality is not proved here; it is quoted in the status of standard literature.

The mechanism is variational. The Rayleigh quotient
$$
\frac{\int(|f'|^2-V|f|^2)\,dx}{\int |f|^2\,dx}
$$
and the min–max characterisation give
$$
\sum_k |\lambda_k(V)|^{\gamma}\le \sum_k \langle \psi_k,(-H_V)\psi_k\rangle^{\gamma},
$$
and the right side is estimated by the Birman–Schwinger operator $|V|^{1/2}(-d^2/dx^2+V_+)^{-1}V^{1/2}$ together with the explicit Green function on the line,
$$
G_E(x,y)=\frac{1}{2\sqrt{E}}\,e^{-\sqrt E\,|x-y|},\qquad E>0 .
$$
The kernel $|V(x)|^{1/2}G_1(x,y)|V(y)|^{1/2}$ is the object to which the Lieb–Thirring trace estimate is applied. The one-dimensional Green function has a single exponential factor, and this is what fixes the exponent $\gamma+\frac12$.

## Sharp Constants and Open Cases

The constant $C_{\gamma,1}$ is not known for all $\gamma$. The semiclassical (classical) constant
$$
C_{\gamma,1}^{\mathrm{cl}}=\frac{\Gamma(\gamma+1)}{2\sqrt\pi\,\Gamma(\gamma+\frac32)}
$$
is the conjectured sharp value in the cases where the conjecture has been formulated; it has been proved in some ranges and remains open in others (standard literature, cited). The sharp-constant question is stated here as a question and not as a theorem.

## Why the One-Dimensional Form Is Special

The one-dimensional inequality with the exponent $\gamma+\frac12$ has no direct higher-dimensional analogue at $\gamma=0$: the inequality of the same shape is a theorem in $d=1$ for every $\gamma>0$, while in $d\ge2$ the admissible range of $\gamma$ and the exponent on $V$ depend on $d$. In $d\ge2$ the trace estimate on the Birman–Schwinger operator requires a weaker power of $V$; the borderline case $\gamma=0$ (the counting bound with the $L^{1}$ norm) fails in $d\ge2$, because the Green function is singular on the diagonal in $d\ge2$ and no $L^1$ estimate with a universal constant survives. The contrast is a standard fact of the Lieb–Thirring literature (cited) and is recorded here as the reason the one-dimensional statement is singled out in this corpus.

## Summary

For the family $H_V=-d^2/dx^2-V$ on the line, the negative eigenvalues satisfy the $L^1$ counting bound and, for every $\gamma>0$, the moment inequality $\sum_k|\lambda_k|^{\gamma}\le C_{\gamma,1}\int V^{\gamma+1/2}$. The sharp constant is a conjecture in general and a theorem in some ranges. The one-dimensional exponent is fixed by the explicit Green function of $-d^2/dx^2+E$; the higher-dimensional statement requires a different exponent and fails at $\gamma=0$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H_V$ | the Schrödinger operator $-d^2/dx^2-V$ on $L^2(\mathbb R)$ |
| $\mathfrak{q}_V$ | its quadratic form |
| $\lambda_k(V)$ | negative eigenvalues counted with multiplicity |
| $V_-$ | the negative part of $V$ |
| $N(V)$ | number of negative eigenvalues |
| $C_{\gamma,1}$ | Lieb–Thirring constant in dimension one |
| $C_{\gamma,1}^{\mathrm{cl}}$ | its semiclassical value |
| $G_E$ | Green function of $-d^2/dx^2+E$ on the line |

## Further Reading

- Elliott H. Lieb and Walter E. Thirring, *Inequalities for the Moments of the Eigenvalues of the Schrödinger Hamiltonian and Their Relation to Sobolev Inequalities* (1976), for the original inequality.
- Dirk Hundertmark, Elliott H. Lieb and Lawrence E. Thomas, *A Sharp Bound on the Number of Negative Eigenvalues for One-Dimensional Schrödinger Operators*, for the $L^1$ counting bound in one dimension.
- Timo Weidl, *On the Lieb–Thirring Constants*, for the range $\gamma>0$ in one dimension.
