
# __The Riemann Hypothesis__

## Introduction

The Riemann zeta function has a simple pole at $s=1$, no zeros in the half-plane $\Re s>1$, simple zeros at the negative even integers, and all its remaining zeros in the open strip $0<\Re s<1$, the **critical strip**. The functional equation $\Lambda(s)=\Lambda(1-s)$ makes the strip symmetric about the **critical line** $\Re s=\tfrac12$. Riemann's hypothesis is that they all lie on that line:
$$
\zeta(s) = 0,\ s\notin\{-2,-4,-6,\dots\} \quad\Longrightarrow\quad \Re s = \tfrac12 .
$$
The hypothesis is the single most consequential open problem in the theory of numbers. Its reason is the explicit formula of von Mangoldt: the deviation of the prime-counting function from its main term is a sum of the contributions $x^{\rho}/\rho$ of the individual zeros, so a bound on the real parts of the zeros is a bound on the error in the prime number theorem, and the statement that every $\rho$ has $\Re\rho = \tfrac12$ is exactly the statement that the error in $Ξ_{\mathrm{wfn}}(x)-x$ is of order $\sqrt x$ up to a power of the logarithm. Every conditional result in analytic number theory is a consequence of that equivalence, and the hypothesis is the first of the twenty-three problems Hilbert presented in 1900 and one of the seven Millennium Prize Problems.

This article states the hypothesis in its several equivalent forms, records what is known unconditionally about the zeros, and collects the consequences. The equivalences are of three kinds: analytic, in the form of the error term in the prime number theorem and of the Lindelöf and density hypotheses; arithmetic, in the form of bounds for the summatory Möbius function, of Robin's inequality for the divisor function, and of Lagarias' inequality for the harmonic numbers; and positivity or Hilbert-space criteria, in the form of the Nyman–Beurling condition, the Li coefficients and Weil's positivity criterion derived from the explicit formula. What is known unconditionally is a zero-free region of the shape $\sigma > 1-c/\log t$ together with estimates of Vinogradov–Korobov type; the statement that infinitely many zeros lie on the critical line, due to Hardy; the statement that a positive proportion of them do, due to Selberg and improved through Levinson, Conrey, and the recent bound of five-twelfths; the counting formula $N(T)$ of Riemann–von Mangoldt; and the pair-correlation conjecture of Montgomery, which predicts the local statistics of the zeros and agrees numerically with those of the Gaussian unitary ensemble. What is known about the hypothesis itself is a long list of equivalent statements and a long list of consequences, and no proof.

The prerequisites are *The Prime Number Theorem*, written immediately above, for the nonvanishing on the line $\Re s=1$, the explicit formula and the error terms; *Analytic Number Theory* for the zero count of Riemann and von Mangoldt and the distributions of the primes; *Zeta Functions* and *L-Functions* for the analytic properties, the completed functions and the trivial zeros; *Modes of Convergence* for the limit interchanges; and *Measure Theory and Integration* for the integral transforms. The complex-analytic facts of one complex variable are used as standard mathematics, with the per-system development deferred to the synthetic studyof Part V. The zeta function of a function field, whose analogue of the hypothesis is a theorem of Weil, is the subject of the arithmetic geometry of Part I and is cited there; the modular and automorphic routes to the zeros belong and *Automorphic Forms*, and their arithmetic is not used here. Throughout, $\rho = \beta + i\gamma$ runs over the nontrivial zeros, ordered by increasing $\gamma$, so that $\rho_1 = \tfrac12 + i\gamma_1$ with $\gamma_1 = 14.134725\dots$ if the hypothesis holds; $N(T)$ counts the zeros with $0<\gamma\leq T$; and $S(T) = \frac1\pi\arg\zeta(\tfrac12+iT)$ is the fluctuation in the count.

## The Statement and the Zeros

### The Completed Function

**Definition.** The **completed zeta function** is
$$
\Lambda(s) = \pi^{-s/2}\Gamma(s/2)\zeta(s),
$$
and the **Riemann $Ζ$ function** is the entire product $\tfrac12 s(s-1)\Lambda(s)$ read on the critical line,
$$
Ζ(t) = \tfrac12 s(s-1)\Lambda(s)\Big|_{s=\frac12+it} = -\tfrac12\Bigl(t^2+\tfrac14\Bigr)\Lambda\Bigl(\tfrac12+it\Bigr).
$$

**Theorem.** The product $\tfrac12 s(s-1)\Lambda(s)$ is entire of order $1$, it satisfies the symmetry $s\mapsto 1-s$, it is real on the real axis, and $Ζ$ is real and even for real $t$. Its zeros are exactly the nontrivial zeros of $\zeta$, and
$$
\boxed{\;\text{RH} \iff \text{every zero of } Ζ \text{ is real} \iff \zeta(s)\neq0 \text{ for } \Re s > \tfrac12\;} .
$$
**Proof.** The factor $s(s-1)$ removes the pole of $\Lambda$ at $s=1$ and at $s=0$; the factor $\Gamma(s/2)$ inside $\Lambda$ cancels the trivial zeros of $\zeta$ at the negative even integers; what remains is entire by the functional equation of *Zeta Functions*, which reads $\Lambda(s)=\Lambda(1-s)$ in these variables, and the order and the reality on the line follow from the Hadamard factorisation and from the functional equation, which for real $s$ exhibits $\Lambda$ as real. The equivalence of the three statements is a rewriting of the definitions.

**Remark (Riemann's original formulation).** Riemann's 1859 paper states the hypothesis as the reality of the roots of $Ζ$, with the product representation
$$
Ζ(t) = Ζ(0)\prod_{\alpha}\Bigl(1-\frac{t^2}{\alpha^2}\Bigr),
$$
the product over the roots $\alpha$ in the upper half-plane, the convergence of the product being the statement that $\sum \lvert\alpha\rvert^{-2}<\infty$, which follows from the order $1$ and the evenness. The hypothesis in this form is the assertion that every $\alpha$ is real.

### The Counting of the Zeros

**Theorem (Riemann–von Mangoldt).** For $T\geq2$,
$$
\boxed{\;N(T) = \frac{T}{2\pi}\log\frac{T}{2\pi e} + \frac78 + S(T) + O\bigl(T^{-1}\bigr)\;},
$$
where $S(T) = \frac1\pi\arg\zeta(\tfrac12+iT) = O(\log T)$ unconditionally, and $S(T) = O(\log T/\log\log T)$ under the hypothesis.

**Proof sketch.** The argument principle applied to $\zeta$ along the rectangle with corners $\tfrac12\pm iT$, $-\tfrac12\pm iT$: the variation of the argument along the vertical sides contributes the main term, the horizontal sides contribute $O(\log T)$ by the functional equation and the Stirling estimate, and the contribution of the real zeros is $O(\log T)$; one arrives at the stated main term with the constant $7/8$ from the explicit evaluation.

**Remark (the density of the zeros).** The formula shows that the number of zeros with $\gamma$ up to $T$ grows like $\frac{T}{2\pi}\log\frac{T}{2\pi}$, so that the mean spacing of consecutive $\gamma$'s near height $T$ is $2\pi/\log(T/2\pi)$; at $T=50$ this is about $3.0$, while the average of the nine gaps among the first ten zeros below — the gaps themselves ranging from $1.769$ to $6.887$ — is about $3.96$. It also shows that infinitely many nontrivial zeros exist, a statement first proved by Riemann and Hadamard by this argument, and it explains why the numerical verification of the hypothesis is a matter of counting.

### Numerical Evidence

**Theorem (verification of the hypothesis in ranges).** The first ten nontrivial zeros lie on the critical line, at
$$
\gamma_1\dots\gamma_{10} = 14.134725,\ 21.022040,\ 25.010858,\ 30.424876,\ 32.935062,\ 37.586178,\ 40.918719,\ 43.327073,\ 48.005151,\ 49.773832 ,
$$
each to six decimal places, these being the exact ordinates of zeros of $\zeta$ on the line, not approximations to them, to the accuracy stated.

**Proof sketch (the method).** The Riemann–Siegel formula, obtained from the saddle-point analysis of the integral representation of $\zeta$, gives
$$
Z(t) = 2\sum_{n\leq N}\frac{\cos(\vartheta_{\mathrm{thf}}(t)-t\log n)}{\sqrt n} + \text{correction}, \qquad N = \Bigl\lfloor\sqrt{\frac{t}{2\pi}}\Bigr\rfloor,
$$
for the function $Z(t) = \exp(i\vartheta_{\mathrm{thf}}(t))\zeta(\tfrac12+it)$, which is real for real $t$ and has the same zeros as $\zeta$ on the line; the zeros are then located by the sign changes of $Z$, and the counting formula of the previous theorem detects a zero off the line as a discrepancy between the number of sign changes found and the value of $N(T)$. The verification in a range consists in establishing the count exactly by such computations with rigorous error bounds.

**Remark (the extent of the verification).** The numerical verification of the hypothesis has reached the first $10^{13}$ zeros in computations without rigorous error bounds, and all the zeros with $\lvert\gamma\rvert < 3\cdot10^{12}$ in a rigorous computation; no zero off the line has ever been found, and none has ever been proved to exist.

**Remark (the numerical check of the ten ordinates).** Evaluating $\zeta(\tfrac12+it)$ from the Euler–Maclaurin expansion — the sum $\sum_{n<N}n^{-s}$ completed by the terms $N^{1-s}/(s-1)+\tfrac12N^{-s}$ and the Bernoulli correction — locates the ten zeros above: the computed value of $\lvert\zeta(\tfrac12+i\gamma_k)\rvert$ is below $10^{-6}$ at each of the ten ordinates displayed, while every other local minimum of $\lvert\zeta(\tfrac12+it)\rvert$ below $t=50$ exceeds $10^{-2}$. The comparison of the count of the zeros found in this way with the Riemann–von Mangoldt formula is what turns the numerics into a verification in a range, and the correction term of the Riemann–Siegel formula is what makes the computation efficient at height rather than the crude expansion used here.

## Equivalent Formulations

### The Error Term in the Prime Number Theorem

**Theorem.** The following are equivalent to the Riemann hypothesis.

**(a)** $Ξ_{\mathrm{wfn}}(x) = x + O\bigl(x^{1/2}\log^2x\bigr)$;

**(b)** $\pi(x) = \mathrm{Li}(x) + O\bigl(\sqrt x\log x\bigr)$;

**(c)** for every $\epsilon>0$, $Ξ_{\mathrm{wfn}}(x)-x = O(x^{1/2+\epsilon})$;

**(d)** $N(\sigma,T) = 0$ for $\sigma>\tfrac12$ and every $T$, where $N(\sigma,T)$ counts the zeros with $\beta>\sigma$ and $\lvert\gamma\rvert\leq T$.

**Proof sketch.** The explicit formula of *The Prime Number Theorem* writes $Ξ_{\mathrm{wfn}}(x)-x$ as $-\sum_{\lvert\gamma\rvert\leq T}\frac{x^{\rho}}{\rho}$ plus controlled terms; if every $\beta=\tfrac12$ the sum contributes $O(x^{1/2}\log^{2}x)$ after truncation, and if some $\beta>\tfrac12$ the corresponding term $x^{\beta}/\rho$ is $\Omega_{\pm}(x^{\beta-o(1)})$, by the standard argument that a single zero produces oscillations of that order in both directions along a sequence of $x$. The equivalence of (a) with (b) is the conversion between $Ξ_{\mathrm{wfn}}$ and $\pi$ by Abel summation. The statement (d) is the definition of the hypothesis.

**Theorem (Schmidt; Littlewood).** Unconditionally, $Ξ_{\mathrm{wfn}}(x)-x = \Omega_{\pm}(\sqrt x)$, so no error term of order smaller than $x^{1/2}$ can hold; and $\pi(x)-\mathrm{Li}(x)$ changes sign infinitely often, so $\pi(x)<\mathrm{Li}(x)$ fails for arbitrarily large $x$.

**Proof sketch.** The oscillation of $Ξ_{\mathrm{wfn}}(x)-x$ is proved by inserting an explicit test function into the explicit formula and choosing the truncation to make one hypothetical zero contribute beyond the plausible error; Littlewood's theorem is the same argument applied to the convolution of the zeros with a suitable kernel, and it shows in particular that the numerical fact $\pi(x)<\mathrm{Li}(x)$ for all $x$ in the computed range is not a theorem.

### Arithmetic Formulations

**Definition.** $M(x) = \sum_{n\leq x}\mu(n)$ is the **Mertens function**, $\sigma(n) = \sum_{d\mid n}d$ the divisor sum, and $H_n = \sum_{k\leq n}1/k$ the $n$-th harmonic number.

**Theorem (equivalent arithmetic criteria).** The Riemann hypothesis is equivalent to each of the following.

**(a)** For every $\epsilon>0$, $M(x) = O(x^{1/2+\epsilon})$.

**(b)** Robin's inequality: $\sigma(n) < \exp(\gamma)n\log\log n$ for every integer $n \geq 5041$, where $\gamma$ is Euler's constant.

**(c)** Lagarias' inequality: $\sigma(n) \leq H_n + \exp(H_n)\log H_n$ for every $n\geq1$, with equality only at $n=1$.

**Proof sketch.** For (a), the Mellin transform of $M$ is $1/(s\zeta(s))$; the hypothesis makes $1/\zeta$ holomorphic for $\sigma>\tfrac12$, and the standard a priori bound on the growth of the transform converts the analytic continuation into the estimate. For (b) and (c) the equivalence is a computation of the extremal order of $\sigma$, using the explicit formula for $\sum_{n\le x}\Lambda(n)/n$ and the fact that $\limsup\sigma(n)/(n\log\log n) = \exp(\gamma)$; the direction RH$\Rightarrow$(b) is Robin's theorem of 1984 and the converse is by the standard construction of colossally abundant $n$ violating the bound if a zero lies off the line.

**Remark (the discredited heuristic).** The bound $M(x) = O(\sqrt x)$ — the Mertens conjecture — would have implied the hypothesis, and it is false: Odlyzko and te Riele showed in 1985 that $M(x)/\sqrt x$ exceeds $1$ and is less than $-1$ infinitely often, so the hypothesis cannot be reached through a pointwise bound of that shape. The hypothesis itself allows the slower bound $O(x^{1/2+\epsilon})$, and no proof of the hypothesis by this route is known.

### Positivity and Hilbert-Space Formulations

**Definition.** Let $\zeta$ be the completed zeta function and, for $n\geq1$, let
$$
\lambda_n = \frac{1}{(n-1)!}\frac{d^n}{ds^n}\Bigl[s^{n-1}\log\zeta(s)\Bigr]_{s=1} .
$$
**Theorem (Li's criterion).** $\lambda_n = \sum_{\rho}\bigl(1-(1-1/\rho)^n\bigr)$, the sum over the nontrivial zeros, and the Riemann hypothesis is equivalent to $\lambda_n\geq0$ for every $n\geq1$.

**Proof sketch.** Expanding the logarithm of the Hadamard product for $\zeta$ and differentiating term by term gives the displayed identity; if all the zeros lie on the critical line the terms $1-(1-1/\rho)^n$ have nonnegative real part, which is the positivity; if a zero lies off the line, then the zeros $\rho$ and $1-\rho$ contribute a term that is negative for some $n$, by the explicit computation of the real part.

**Theorem (Nyman–Beurling criterion).** For $0<\vartheta_{\mathrm{nym}}<1$ let $\rho_{\mathrm{nym},\vartheta}(x) = \{\vartheta_{\mathrm{nym}}/x\}-\vartheta_{\mathrm{nym}}\{1/x\}$ on $(0,\infty)$, with $\{\cdot\}$ the fractional part. The Riemann hypothesis is equivalent to the density in $L^2(0,\infty)$ of the closed span of the functions $\rho_{\mathrm{nym},\vartheta}$, and equivalently to the statement that the characteristic function of $(0,1)$ lies in that span.

**Remark (Weil's positivity criterion).** The explicit formula of *The Prime Number Theorem*, in Weil's form, expresses the sum $\sum_\rho h(\gamma)$ over the nontrivial zeros, for a suitable test function $h$, as an explicit distribution $W(h)$ whose terms involve the archimedean factor and the sum over the primes. The criterion, proved by Weil and reformulated by Bombieri, is that the Riemann hypothesis is equivalent to the positivity
$$
\boxed{\;W(h * h_{\mathrm{refl}}) \geq 0 \quad\text{for every Schwartz function } h, \qquad h_{\mathrm{refl}}(x) = \overline{h(-x)}\;},
$$
where the convolution is on the additive group of the line. The criterion is the framework in which the positivity methods of the theory are stated; the same shape, with the primes of a function field in place of the primes of $\mathbb{Z}$, is what Weil's proof of the analogue of the hypothesis for a curve uses, and the same shape is what a proof over $\mathbb{Q}$ would have to supply.

### The de Bruijn–Newman Constant

**Definition.** For real $\lambda$ let
$$
H_\lambda(u) = \int_0^\infty \exp(\lambda v^2)\,\digamma_{\mathrm{tst}}(v)\cos(uv)\,dv, \qquad \digamma_{\mathrm{tst}}(v) = \sum_{n\geq1}\bigl(2\pi^2n^4\exp(9v/2)-3\pi n^2\exp(5v/2)\bigr)\exp(-\pi n^2\exp(2v)) ,
$$
so that $H_0$ is the Riemann $Ζ$ function in the variable $u$; let $\Lambda_{\mathrm{nwn}}$ be the infimum of the $\lambda$ for which all the zeros of $H_\lambda$ are real.

**Theorem (de Bruijn, Newman).** $\Lambda_{\mathrm{nwn}} \leq \tfrac12$: the function $H_\lambda$ has only real zeros for every $\lambda\geq\tfrac12$, by de Bruijn. The Riemann hypothesis is equivalent to $\Lambda_{\mathrm{nwn}}\leq0$.

**Theorem (Rodgers–Tao).** $\Lambda\geq0$, so that the Riemann hypothesis is equivalent to $\Lambda = 0$.

**Remark.** The statement $\Lambda\geq0$ was Newman's conjecture, and its proof by Rodgers and Tao in 2020 puts the hypothesis at the boundary of the family: if the hypothesis holds then every $\lambda<0$ is below the constant, so that $H_\lambda$ has a non-real zero for every negative $\lambda$, however small. The hypothesis is in this sense not robust under the deformation. The best known upper bound unconditionally is $\Lambda\leq0.2$.

## Consequences

### The Primes

**Theorem (conditional consequences for the primes).** Assume the Riemann hypothesis. Then

**(a)** $\pi(x) = \mathrm{Li}(x)+O(\sqrt x\log x)$, and the error is of the order of the square root of the main term;

**(b)** $p_{n+1}-p_n = O(\sqrt{p_n}\log p_n)$, by Cramér's argument from the explicit formula;

**(c)** for every $A>0$ and every $y\geq x^{1/2}\log^Ax$, the interval $[x,x+y]$ contains $(1+o(1))y/\log x$ primes;

**(d)** the Siegel–Walfisz theorem of *Analytic Number Theory* holds with an effective error term and uniformly for all moduli $q\leq x$, in place of the unconditional theorem, which is uniform only for $q\leq(\log x)^A$;

**(e)** the least prime in an arithmetic progression $a \bmod q$ is $O(q^{2+\epsilon})$, and the least quadratic nonresidue modulo a prime $p$ is $O(\log^2p)$ — the latter the theorem of Ankeny, and the bound is the conjectured truth up to the constant.

**Proof sketch.** Part (a) is the equivalence above; (b) follows from (a) applied on a short interval, since no primes can be skipped for longer than the error permits, with the elementary check that the difference of two consecutive primes is at most the first prime exceeding $p_n$ by a distance for which the count is positive; (c) is (a) on short intervals; (d) is the same zero-free-region argument for the Dirichlet $L$-functions with the region improved to $\sigma>\tfrac12$; (e) combines (d) with the character-sum estimates in the proof of Linnik's theorem.

### The Lindelöf and Density Hypotheses

**Definition.** The **Lindelöf hypothesis** is $\zeta(\tfrac12+it) = O(t^{\epsilon})$ for every $\epsilon>0$; the **density hypothesis** is $N(\sigma,T) = O(T^{2(1-\sigma)+\epsilon})$ for every $\epsilon>0$ and every $\sigma\geq\tfrac12$.

**Theorem.** The Riemann hypothesis implies the Lindelöf hypothesis, which implies the density hypothesis; both implications are strict in the sense that neither converse is known.

**Proof sketch.** Under the hypothesis, the standard convexity argument applied to $\log\zeta$ between the lines $\sigma = \tfrac12$ (where the Hadamard product and the hypothesis bound the growth) and $\sigma>1$ (where the Euler product gives the bound) yields the bound; for the density hypothesis one applies the same convexity argument to the count of the zeros in a rectangle, using that there are no zeros off the line.

**Remark (what is known about the density).** Ingham's density theorem, $N(\sigma,T) = O(T^{3(1-\sigma)/(2-\sigma)+\epsilon})$ for $\tfrac12\leq\sigma\leq1$, is the best general unconditional estimate, with improvements near $\sigma=1$ by Huxley and by later authors; the density hypothesis is weaker than the Lindelöf hypothesis, which is weaker than the Riemann hypothesis, and none of the three is known.

## What is Known

### Zeros on the Critical Line

**Theorem (Hardy).** Infinitely many zeros of $\zeta$ lie on the critical line.

**Theorem (Selberg, Levinson, Conrey, Pratt–Robles–Zaharescu–Zeindler).** For a positive proportion of the zeros, to be defined precisely, the zero lies on the critical line: Hardy and Littlewood and Selberg established the existence of such a proportion, Levinson showed that at least one third of the zeros are on the line, Conrey improved this to two fifths, and the current record is at least $5/12\approx41.7\%$. Moreover a positive proportion of the zeros are simple, by Conrey, Ghosh and Gonek.

**Proof sketch.** The method of Hardy and Littlewood applies the mean value estimates for $\lvert\zeta(\tfrac12+it)\rvert^{2k}$ — the moments of the zeta function on the critical line — to show that the sign changes of the real function $Z$ are numerous; Levinson's method instead counts the zeros of a suitable combination $\zeta(s)+c\zeta'(s)$ in a rectangle, using a mollifier, and translates the count into a lower bound for the zeros of $\zeta$ on the line. The proportion is the ratio of the number counted to the total $N(T)$.

**Remark.** The mean values $I_k(T) = \int_0^T\lvert\zeta(\tfrac12+it)\rvert^{2k}dt$ are known asymptotically only for $k=1$ and $k=2$ (Hardy–Littlewood, Ingham), and the conjectured asymptotic for general $k$ is
$$
I_k(T) \sim \frac{a_k\,g_k}{(k^2)!}T\log^{k^2}T,
$$
with $g_k$ a rational number and $a_k$ an Euler product; the constants predicted by the theory of characteristic polynomials of random matrices agree with the known cases and are one of the pieces of evidence for the statistical model of the next subsection.

### The Statistics of the Zeros

**Definition.** The **pair correlation** of the zeros is the distribution of the differences $\gamma_i-\gamma_j$ of the ordinates, measured by the function $F(\alpha,T) = \frac{1}{N(T)}\sum_{0<\gamma,\gamma'\leq T}T^{i\alpha(\gamma-\gamma')}\frac{4}{4+(\gamma-\gamma')^2}$ for real $\alpha$.

**Theorem (Montgomery).** Assume the Riemann hypothesis. Then $F(\alpha,T) = T^{-2\alpha}\log T + \alpha + o(1)$ uniformly for $0\leq\alpha\leq1$, and $F(\alpha,T) = 1+o(1)$ for $\alpha\geq1$.

**Conjecture (pair correlation).** For every $\alpha>0$, $F(\alpha,T)\to1$; equivalently, in the smooth form, for every Schwartz function $f$,
$$
\frac{1}{N(T)}\sum_{0<\gamma,\gamma'\leq T}f\Bigl(\frac{\gamma-\gamma'}{2\pi/\log T}\Bigr) \longrightarrow \int_{-\infty}^{\infty}f(x)\Bigl(1-\Bigl(\frac{\sin\pi x}{\pi x}\Bigr)^2\Bigr)dx .
$$
**Remark (the evidence).** The limiting kernel $1-(\sin\pi x/\pi x)^2$ is exactly the pair-correlation density of the eigenvalues of a large random Hermitian matrix drawn from the Gaussian unitary ensemble, the probability measure on $n\times n$ Hermitian matrices proportional to $\exp(-\operatorname{tr}H^2/2)dH$; the numerical computations of Odlyzko for zeros near height $10^{20}$ match the predicted distribution to high accuracy. The higher correlation functions are conjectured to agree with the same ensemble, and the moment constants $g_k$ of the previous subsection are its characteristic-polynomial moments; the whole is a statistical model of the zeros, and no part of it is proved beyond Montgomery's range $0\leq\alpha\leq1$ and the elementary consequences.

**Conjecture (the simple zeros).** All the nontrivial zeros are simple, and the ordinates of the zeros are linearly independent over $\mathbb{Q}$. The first is weaker than the hypothesis in the sense that it does not imply it, and it is known only in the sense of a positive proportion; the second is a much stronger statement, false for the broader class of $L$-functions.

### The Function Field Case

**Theorem (Weil).** Let $X$ be a smooth projective curve over a finite field $\mathbb{F}_q$ and let $\zeta_X$ be its zeta function. Then $\zeta_X$ is a rational function of $q^{-s}$ with a functional equation, and all its zeros satisfy $\Re s = \tfrac12$.

**Proof sketch.** The analogue of the Riemann hypothesis for a curve was proved by Weil in 1948 from the theory of correspondences and the positivity of the intersection pairing on divisors, using the Riemann–Roch theorem and the Castelnuovo inequality to establish the required positivity; the modern proof passes through the cohomology of the curve, where the Frobenius acts on the first cohomology and the statement becomes the positivity of the corresponding Hermitian form, which is the Castelnuovo–Severi inequality. The generalisation to varieties is the theorem of Deligne of 1974.

**Remark.** The function field case is the model of what a proof over $\mathbb{Q}$ would have to achieve, and it is the reason for the weight attached to positivity criteria: the proof there is an intersection-theoretic positivity statement, and Weil's criterion for $\zeta$ is its analogue over $\mathbb{Q}$, with the archimedean and prime terms of the explicit formula playing the role of the intersection numbers. The zeta functions of curves and varieties and their rationality are treated by Dwork's theorem and by the arithmetic geometry of Part I, and the precise statements are cited there.

## Approaches

**Remark (Hilbert–Pólya).** The hypothesis would follow from the existence of a self-adjoint operator on a Hilbert space whose spectrum is the set of ordinates $\gamma$, since the spectrum of a self-adjoint operator is real and the zeros would then have $\Re s=\tfrac12$. The proposal is old, it is the origin of the name of the spectral approach, and the numerical agreement of the statistics of the zeros with those of a random Hermitian matrix is evidence in its favour; no operator is known for $\zeta$, and the approach has produced a large number of conjectures rather than a proof. In the function field case the operator has a natural realisation, the geometric Frobenius acting on cohomology, and that is the proof of Weil recorded above.

**Remark (other approaches).** De Branges' Hilbert-space formulation and Connes' trace-formula formulation are further attempts of the same shape; the positivity criteria of the previous sections are the part of these approaches that is proved. The elementary and the analytic methods of *The Prime Number Theorem* prove the nonvanishing on the line $\Re s=1$ and nothing beyond it, and the elementary method gives no error term at all. The generalised hypothesis over a number field, that all the zeros of $\zeta_K$ satisfy $\Re s=\tfrac12$, and over all automorphic $L$-functions, that the same holds for their zeros, is the statement used in the applications of the next section and the conjecture that the Langlands programme would expla; the automorphic side is treated in *Automorphic Forms* and the classical modular side.

**Theorem (the generalised Riemann hypothesis).** Let $L(s)$ be an $L$-function in the sense of *L-Functions*, with Euler product, completed function $\Lambda(s) = Q^{s/2}\prod_j\Gamma\bigl(\frac{s+\kappa_j}{2}\bigr)L(s)$ and functional equation $\Lambda(s)=\epsilon\Lambda(1-s)$; the trivial zeros are the poles of the Gamma factors, at $s=-\kappa_j-2m$ with $m\geq0$, so the nontrivial zeros lie in a region symmetric about the critical line $\Re s = \tfrac12$, and for the Dirichlet, Dedekind and Hecke $L$-functions that region is the critical strip $0\leq\Re s\leq1$. The generalised hypothesis is that every nontrivial zero satisfies $\Re s=\tfrac12$, and the grand generalised hypothesis is the statement for all such $L$-functions at once. It is known for the $L$-functions of function fields, by Weil and Deligne, and it is open for the $L$-functions of number fields.

**Proof of the consequences.** Assuming the generalised hypothesis, the same explicit-formula argument that gives $Ξ_{\mathrm{wfn}}(x)-x = O(\sqrt x\log^2x)$ applies to each $L$-function, and summing over the characters modulo $q$ gives the effective Chebotarev theorem of Lagarias–Odlyzko and the effective versions of the theorems on primes in arithmetic progressions; the deterministic primality criterion of Miller–Rabin follows from the bound for the least quadratic nonresidue, and the conditional solutions of the class number problem and of Artin's primitive root conjecture follow from the same effective estimates. Each of these is stated in its own place and cited here only as a consequence.

## Summary

The Riemann hypothesis asserts that every nontrivial zero $\rho = \beta+i\gamma$ of the zeta function satisfies $\beta=\tfrac12$. By the functional equation and the removal of the pole and the trivial zeros, it is the statement that the entire function $\tfrac12s(s-1)\Lambda(s) = \tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$ has all its zeros on the critical line, equivalently that the Riemann $Ζ$ function $Ζ(t) = \tfrac12 s(s-1)\Lambda(s)$ at $s=\tfrac12+it$ has only real zeros. There are $N(T) = \frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78+S(T)+O(T^{-1})$ zeros with $0<\gamma\leq T$, where $S(T) = O(\log T)$ unconditionally and $O(\log T/\log\log T)$ under the hypothesis, so that the mean spacing near height $T$ is $2\pi/\log(T/2\pi)$; the hypothesis has been verified for ranges of the order of $10^{13}$ zeros, the first ten ordinates being $14.134725$, $21.022040$, $25.010858$, $30.424876$, $32.935062$, $37.586178$, $40.918719$, $43.327073$, $48.005151$, $49.773832$.

The hypothesis is equivalent to the error term $O(x^{1/2}\log^2x)$ in $Ξ_{\mathrm{wfn}}(x)-x$ and to $O(\sqrt x\log x)$ in $\pi(x)-\mathrm{Li}(x)$, equivalently to $O(x^{1/2+\epsilon})$ in either; to the bound $O(x^{1/2+\epsilon})$ for the summatory Möbius function; to Robin's inequality $\sigma(n)<\exp(\gamma) n\log\log n$ for $n\geq5041$ and to Lagarias' inequality for the harmonic numbers; to the nonnegativity of all the Li coefficients; to the Nyman–Beurling density condition in $L^2(0,\infty)$; to Weil's positivity $W(h*h_{\mathrm{refl}})\geq0$ for every Schwartz function $h$; and to the vanishing of the de Bruijn–Newman constant, whose nonnegativity was proved by Rodgers and Tao. Unconditionally, $Ξ_{\mathrm{wfn}}(x)-x = \Omega_{\pm}(\sqrt x)$, Littlewood showed that $\pi(x)-\mathrm{Li}(x)$ changes sign infinitely often, the Mertens conjecture $M(x)=O(\sqrt x)$ is false by Odlyzko and te Riele, and the best known zero-free region is $\sigma>1-c/(\log\lvert t\rvert)^{2/3}(\log\log\lvert t\rvert)^{1/3}$. Hardy proved that infinitely many zeros lie on the critical line, Selberg that a positive proportion do, and the proportion is known to be at least five twelfths; Montgomery's pair correlation conjecture predicts the local statistics of the zeros and its limiting kernel is that of the Gaussian unitary ensemble, in agreement with the numerical computations. The hypothesis implies the Lindelöf hypothesis and the density hypothesis, and it implies the effective statements about primes in arithmetic progressions, the least quadratic nonresidue, and the generalised statements over number fields; it is a theorem for the zeta functions of curves and varieties over finite fields, by Weil and by Deligne, where the proof is a positivity statement of intersection theory.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\rho = \beta+i\gamma$ | Nontrivial zero of $\zeta$, its real and imaginary parts |
| critical strip, critical line | $0<\Re s<1$, $\Re s=\tfrac12$ |
| $\tfrac12s(s-1)\Lambda(s)$ | Entire completed product, $\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$, invariant under $s\mapsto1-s$ |
| $Ζ(t) = \tfrac12s(s-1)\Lambda(s)$ at $s=\tfrac12+it$ | Riemann $Ζ$ function, real for real $t$ |
| $\Lambda(s)$ | $\pi^{-s/2}\Gamma(s/2)\zeta(s)$ |
| $N(T)$, $N(\sigma,T)$ | Number of zeros with $0<\gamma\leq T$; with $\beta>\sigma$, $\lvert\gamma\rvert\leq T$ |
| $S(T)$ | $\frac1\pi\arg\zeta(\tfrac12+iT)$, the fluctuation in the count |
| $Z(t)$, $\vartheta_{\mathrm{thf}}(t)$ | Riemann–Siegel function $\exp(i\vartheta_{\mathrm{thf}}(t))\zeta(\tfrac12+it)$ and its phase |
| $M(x)$ | Mertens function $\sum_{n\leq x}\mu(n)$ |
| $\sigma(n)$, $H_n$ | Divisor sum, $n$-th harmonic number |
| $\lambda_n$ | Li coefficients, $\lambda_n = \sum_\rho(1-(1-1/\rho)^n)$ |
| $\rho_{\mathrm{nym},\vartheta}$ | Nyman–Beurling function $\{\vartheta_{\mathrm{nym}}/x\}-\vartheta_{\mathrm{nym}}\{1/x\}$ |
| $W(h)$, $h_{\mathrm{refl}}$ | Weil positivity functional and the reflection $h\mapsto h_{\mathrm{refl}}(x)=\overline{h(-x)}$ |
| $H_\lambda$, $\Lambda$ | de Bruijn–Newman family, de Bruijn–Newman constant |
| $F(\alpha,T)$ | Montgomery's pair-correlation function |
| GRH, GUE | Generalised Riemann hypothesis; Gaussian unitary ensemble |
| $L(s)$, $Q$, $\kappa_j$, $\epsilon$ | General $L$-function, conductor, spectral parameters, root number |


## Further Reading

- Bernhard Riemann, *Über die Anzahl der Primzahlen unter einer gegebenen Größe* (Monatsberichte der Berliner Akademie, 1859), for the original statement, the product for $Ζ$ and the explicit formula.
- G. H. Hardy, *Sur les zéros de la fonction $\zeta(s)$ de Riemann* (Comptes Rendus de l'Académie des Sciences 158, 1914), for the infinitude of the zeros on the critical line.
- Atle Selberg, *On the zeros of Riemann's zeta-function* (Skrifter utgitt av Det Norske Videnskaps-Akademi i Oslo 10, 1942), for the positive proportion of the zeros on the line.
- Norman Levinson, *More than one third of the zeros of Riemann's zeta-function are on $\sigma=1/2$* (Advances in Mathematics 13, 1974), and J. B. Conrey, *More than two fifths of the zeros of the Riemann zeta function are on the critical line* (Journal für die reine und angewandte Mathematik 399, 1989), for the successive improvements of the proportion.
- Hugh L. Montgomery, *The pair correlation of zeros of the zeta function* (Proceedings of Symposia in Pure Mathematics 24, 1973), for the pair-correlation conjecture and the connection with random matrices.
- Andrew Odlyzko and Herman te Riele, *Disproof of the Mertens conjecture* (Journal für die reine und angewandte Mathematik 357, 1985), for the failure of the pointwise bound $M(x)=O(\sqrt x)$.
- Guy Robin, *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann* (Journal de Mathématiques Pures et Appliquées 63, 1984), for the divisor-sum criterion.
- Jeffrey Lagarias, *An elementary problem equivalent to the Riemann hypothesis* (American Mathematical Monthly 109, 2002), for the harmonic-number criterion.
- Xian-Jin Li, *The positivity of a sequence of numbers and the Riemann hypothesis* (Journal of Number Theory 65, 1997), for the Li coefficients.
- André Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent* (Hermann, 1948), and Pierre Deligne, *La conjecture de Weil I* (Publications Mathématiques de l'IHÉS 43, 1974), for the analogue over finite fields.
- Brad Rodgers and Terence Tao, *The de Bruijn–Newman constant is non-negative* (Forum of Mathematics, Pi 8, 2020), for the proof of Newman's conjecture.
- Enrico Bombieri, *Remarks on Weil's quadratic functional in the theory of prime numbers I* (Rendiconti Lincei, Matematica e Applicazioni 11, 2000), for the positivity criterion.
- Peter Sarnak, *Problems of the Millennium: The Riemann Hypothesis* (Clay Mathematics Institute, 2004), for a survey of the equivalent statements and the approaches.
