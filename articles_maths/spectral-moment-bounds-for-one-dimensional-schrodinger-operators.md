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

The bounds of this article are stated for the positive potential $V\ge0$; for a general potential the same statements hold with the negative part $V_-=\max(-V,0)$ in place of $V$, since only the negative part produces negative eigenvalues.

## The Counting Bound

The first bound counts the eigenvalues and uses the weighted $L^1$ norm with weight $|x|$. It is the one-dimensional form of Bargmann's bound: if $|x|V_-\in L^1(\mathbb R)$, then
$$
N(V)\le 1+\int_{\mathbb R}|x|\,V_-(x)\,dx ,
$$
where $N(V)$ is the number of negative eigenvalues counted with multiplicity (Bargmann's argument; standard literature, cited). The moment exponent $\gamma+\frac12$ equals $1$ at $\gamma=\frac12$, so the endpoint of the $L^1$ counting bound and the endpoint of the moment family meet at $\gamma=\frac12$.

## The Moment Inequality

**Theorem (one-dimensional Lieb–Thirring inequality, standard literature, cited).** For every $\gamma\ge\frac12$ there is a constant $C_{\gamma,1}>0$ such that, for every $V\ge0$,
$$
\sum_k |\lambda_k(V)|^{\gamma}\le C_{\gamma,1}\int_{\mathbb R}V(x)^{\gamma+\frac12}\,dx .
$$

The case $d=1$ is due to Lieb and Thirring (1976) for $\gamma>\frac12$; the endpoint $\gamma=\frac12$ was obtained later (Weidl, 1999). For $\gamma<\frac12$ the one-dimensional inequality fails. The inequality is not proved here; it is quoted in the status of standard literature.

The mechanism is variational. The Rayleigh quotient
$$
\frac{\int(|f'|^2-V|f|^2)\,dx}{\int |f|^2\,dx}
$$
and the min–max characterisation give
$$
\sum_k |\lambda_k(V)|^{\gamma}\le \sum_k \langle \psi_k,(-H_V)\psi_k\rangle^{\gamma},
$$
and the right side is estimated by the Birman–Schwinger operator $V^{1/2}(-d^2/dx^2+E)^{-1}V^{1/2}$ together with the explicit Green function on the line,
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

In $d=1$ the admissible range is $\gamma\ge\frac12$; in $d\ge2$ it is $\gamma>0$ for $d=2$ and $\gamma\ge0$ for $d\ge3$, with the exponent on $V$ being $\gamma+\frac d2$. The counting bound $\gamma=0$ holds in $d\ge3$ (Cwikel–Lieb–Rozenblum, with $\int V^{d/2}$) and fails in $d=1,2$; in $d=1$ the bound needs the weight $|x|$ (the Bargmann bound above). The one-dimensional Green function $G_E$ is bounded, so the endpoint $\gamma=\frac12$ is attainable there; the higher-dimensional Green functions are singular on the diagonal and require the weaker power of $V$. The contrast is a standard fact of the Lieb–Thirring literature (cited) and is recorded here as the reason the one-dimensional statement is singled out in this corpus.

## Summary

For the family $H_V=-d^2/dx^2-V$ on the line, the negative eigenvalues satisfy the counting bound and, for every $\gamma\ge\frac12$, the moment inequality $\sum_k|\lambda_k|^{\gamma}\le C_{\gamma,1}\int V^{\gamma+1/2}$. The sharp constant is a conjecture in general and a theorem in some ranges. The one-dimensional endpoint is fixed by the bounded Green function of $-d^2/dx^2+E$; the higher-dimensional statement has the range $\gamma>0$ (d=2) and $\gamma\ge0$ (d≥3) with the exponent $\gamma+d/2$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H_V$ | the Schrödinger operator $-d^2/dx^2-V$ on $L^2(\mathbb R)$ |
| $\mathfrak{q}_V$ | its quadratic form |
| $\lambda_k(V)$ | negative eigenvalues counted with multiplicity |
| $N(V)$ | number of negative eigenvalues |
| $C_{\gamma,1}$ | Lieb–Thirring constant in dimension one |
| $C_{\gamma,1}^{\mathrm{cl}}$ | its semiclassical value |
| $G_E$ | Green function of $-d^2/dx^2+E$ on the line |

## Further Reading

- Elliott H. Lieb and Walter E. Thirring, *Inequalities for the Moments of the Eigenvalues of the Schrödinger Hamiltonian and Their Relation to Sobolev Inequalities* (1976), for the original inequality.
- Dirk Hundertmark, Elliott H. Lieb and Lawrence E. Thomas, *A Sharp Bound for an Eigenvalue Moment of the One-Dimensional Schrödinger Operator*, for the sharp constant at the endpoint $\gamma=\frac12$ in one dimension.
- Timo Weidl, *On the Lieb–Thirring Constants $L_{\gamma,1}$ for $\gamma\ge1/2$*, for the endpoint $\gamma=\frac12$ in one dimension.
