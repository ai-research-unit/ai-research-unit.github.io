# __The Principal Series and the Complementary Series (simplified)__

----> <a href="../articles_physics/the-principal-series-and-the-complementary-series.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The unitary representations of the Lorentz group are almost all infinite-dimensional and come in two continuous families — the principal series, unitary for a purely imaginary parameter, and the complementary series, unitary for a real parameter in the bounded interval $\lvert\digamma_{\mathrm{par}}\rvert<1$ — with the finite-dimensional representations appearing not as a third family but as the reducibility points where the induced module has a finite-dimensional subquotient.

## The Load-Bearing Ideas

### 1. The induction picture

$G=SL_2(\mathbb{C})$ has the minimal parabolic subgroup

$$
B=MAN,\qquad M=\bigl\{\operatorname{diag}(e^{i\theta_{\mathrm{rot}}/2},e^{-i\theta_{\mathrm{rot}}/2})\bigr\},\quad A=\bigl\{\operatorname{diag}(e^{\theta_{\mathrm{rap}}/2},e^{-\theta_{\mathrm{rap}}/2})\bigr\},\quad N=\bigl\{\begin{pmatrix}1&z\\0&1\end{pmatrix}\bigr\},
$$

with $M$ compact, $A$ the boost and $N$ the null translations; the quotient $G/B$ is the sky, $\mathbb{CP}^{1}$. A character of $B$ is fixed by two data,

$$
\chi_{\digamma_{\mathrm{par}},n_{\mathrm{par}}}\bigl(m(\theta_{\mathrm{rot}})a(\theta_{\mathrm{rap}})n\bigr)=e^{in_{\mathrm{par}}\theta_{\mathrm{rot}}}e^{\digamma_{\mathrm{par}}\theta_{\mathrm{rap}}},\qquad n_{\mathrm{par}}\in\tfrac12\mathbb{Z},\quad \digamma_{\mathrm{par}}\in\mathbb{C},
$$

and the induced representation $I_{\digamma_{\mathrm{par}},n_{\mathrm{par}}}=\operatorname{Ind}_{B,G}\chi$ acts on sections of a line bundle over the sky, $\digamma_{\mathrm{par}}$ being the exponent, the weight with which the boost subgroup rescales the fibre.

This is the right starting point because every irreducible admissible representation of $SL_2(\mathbb{C})$ is a subquotient of some $I_{\digamma_{\mathrm{par}},n_{\mathrm{par}}}$ — the subquotient theorem — so the series is not an example but the catalogue, and the finite-dimensional representations are among its subquotients. Two identifications reduce the parameter: $\digamma_{\mathrm{par}}$ and $-\digamma_{\mathrm{par}}$ give contragredient representations, and $n_{\mathrm{par}}$ and $-n_{\mathrm{par}}$ give conjugates, so the essential parameter is $(\digamma_{\mathrm{par}}\bmod\pm,n_{\mathrm{par}}\bmod\pm)$.

### 2. The principal series: imaginary exponent, ordinary inner product

The principal series is $\digamma_{\mathrm{par}}=i\rho$ with $\rho\in\mathbb{R}$, and the character is then unitary, since $\lvert e^{\digamma_{\mathrm{par}}\theta_{\mathrm{rap}}}\rvert=1$ for real $\theta_{\mathrm{rap}}$ — a character into the unit circle. Induction preserves unitarity when the inducing character is unitary and the inducing subgroup is closed and unimodular-compatible; concretely the inner product

$$
\langle f_1,f_2\rangle=\int_{G/B}\overline{f_1(x)}f_2(x)\,d\mu(x)
$$

on $L^{2}$ sections is invariant, because the cocycle appearing when the group acts is $\chi$ evaluated on the $B$-component and its modulus is one — the invariance of the inner product *is* the statement $\lvert\chi\rvert=1$. That is the whole proof, and the contrast with the finite-dimensional case is exact: there the same computation produces the factor $e^{(n_{\mathrm{par}}+n)\theta_{\mathrm{rap}}}$, whose modulus is not one, and the representation fails.

The labels are $(i\rho,n_{\mathrm{par}})$ with $\rho\in\mathbb{R}$ and $2n_{\mathrm{par}}\in\mathbb{Z}$ — one continuous and one discrete — the continuous label replacing the finite-dimensional defect $\tfrac12(j_1+j_2)$, the growth it measured being absent because the parameter is imaginary. This is the home of the massless and continuous-spin representations: $\rho$ is the continuous-spin parameter, $n_{\mathrm{par}}$ a helicity-like charge, and the massless representations sit at the boundary values of $\rho$ where the module becomes reducible.

### 3. The complementary series: real exponent, nonlocal inner product

The complementary series is $\digamma_{\mathrm{par}}$ real with $0<\lvert\digamma_{\mathrm{par}}\rvert<1$, the same inducing data and a *different* inner product. For real $\digamma_{\mathrm{par}}$ the character has modulus $e^{\digamma_{\mathrm{par}}\theta_{\mathrm{rap}}}\neq1$, so the $L^{2}$ inner product is not invariant — the group action rescales sections by a positive factor depending on the point — and the naive product is not the one to use. Instead one uses the intertwining operator

$$
(J_{\digamma_{\mathrm{par}}}f)(x)=\int_{G/B}\lvert c(x,y)\rvert^{-1-\digamma_{\mathrm{par}}}f(y)\,d\mu(y),
$$

a nonlocal integral operator with a kernel singular on the diagonal, and defines $\langle f_1,f_2\rangle_{\digamma_{\mathrm{par}}}=\langle f_1,J_{\digamma_{\mathrm{par}}}f_2\rangle_{L^{2}}$. $J_{\digamma_{\mathrm{par}}}$ is positive definite exactly in the range $\lvert\digamma_{\mathrm{par}}\rvert<1$ (for the spherical case), and that positivity *is* the unitarity of the complementary series; outside the range it has negative directions and the "inner product" is indefinite.

The name is a statement about the parameter plane, not about the representations' contents: the principal series is the imaginary axis, the complementary series the open interval $(-1,1)$ on the real axis, and the two with their boundary points exhaust the unitary parameters for this family.

### 4. The discrete series, and temperedness

A unitary module belongs to the discrete series when its matrix coefficients are square-integrable on the group, so that the module occurs as a direct summand of $L^{2}(G)$ rather than as a direct integral of induced modules. Its existence is a rank criterion, not an accident: a semisimple group has a nonempty discrete series exactly when its maximal compact subgroup has the same rank as the group, because only then does it possess a compact Cartan subgroup — and the Lorentz group passes, since $SU(2)$ has rank one and the group's rank is also one. The members are labelled by a discrete set, the same half-integer pair $(n_{\mathrm{par}},n)$ subject to a non-degeneracy condition, and the structural point is that the discrete series comes from *below*, as summands of $L^{2}(G)$, while the principal and complementary series come from *above*, as induced modules; the finite-dimensional carriers belong to neither.

Temperedness: a unitary module is tempered when its matrix coefficients lie in $L^{2+\epsilon}(G)$ for every $\epsilon>0$ — decaying at least as fast as an $L^{2}$ function, without requiring the borderline case. The principal series is tempered — parameters on the imaginary axis, growth of matrix coefficients oscillatory rather than exponential; the complementary series is not — its parameter real with $\lvert\digamma_{\mathrm{par}}\rvert<1$, its coefficients decaying more slowly than $L^{2}$ requires, the same failure that forced the nonlocal inner product; the discrete series is tempered, since square-integrability is stronger. Temperedness decides membership in the Plancherel formula: the Plancherel measure is supported on the tempered part with a continuous density on the principal series, and the complementary series is a set of measure zero for it — so the modules that enter the harmonic analysis, and the modules that describe a physical state, are the tempered ones.

### 5. The exceptional parameters

At $\digamma_{\mathrm{par}}=\pm1$ the intertwining operator degenerates, is no longer invertible, and the representation is reducible with a finite-dimensional subquotient; the complementary series terminates there and does not continue to larger $\lvert\digamma_{\mathrm{par}}\rvert$ — the same phenomenon as a spin chain's "special" couplings, the parameter value at which an operator's positivity fails being a value at which the module changes its composition. At special $\digamma_{\mathrm{par}}$ — integers, with parity fixed by $n_{\mathrm{par}}$ — the induced representation has a finite-dimensional subquotient, the quotient or submodule being one of the finite-dimensional representations, so those are not a separate family but the points of the parameter plane where the series has a kink.

$\digamma_{\mathrm{par}}=0$ is the middle of the complementary interval and the limit of the principal series as $\rho\to0$; the representation there is reducible with the trivial representation as a subquotient — simultaneously interior and reducibility point, which is why the spherical function's analysis needs the parameter kept away from zero. $n_{\mathrm{par}}=0$ is the spherical case, with a vector fixed by the maximal compact subgroup; for $n_{\mathrm{par}}\neq0$ the series is nonspherical and the intertwining operator's analysis is the same with a matrix-valued kernel.

The two signs: the contragredient of $I_{\digamma_{\mathrm{par}},n_{\mathrm{par}}}$ is $I_{-\digamma_{\mathrm{par}},-n_{\mathrm{par}}}$. For imaginary $\digamma_{\mathrm{par}}$ this is the complex conjugate $I_{\bar\digamma_{\mathrm{par}},-n_{\mathrm{par}}}$, so the principal series is closed under contragredience and its members are self-contragredient up to $n_{\mathrm{par}}\to-n_{\mathrm{par}}$; for real $\digamma_{\mathrm{par}}$ the contragredient is a genuinely different member with the exponent's sign reversed — the sign invisible in the principal labels and visible in the complementary ones.

### 6. The labels, and what they are not

| series | $\digamma_{\mathrm{par}}$ | continuous label | discrete label |
|---|---|---|---|
| principal | $i\rho$, $\rho\in\mathbb{R}$ | $\rho$ | $n_{\mathrm{par}}\in\tfrac12\mathbb{Z}$ |
| complementary | real, $0<\lvert\digamma_{\mathrm{par}}\rvert<1$ | $\digamma_{\mathrm{par}}$ | $n_{\mathrm{par}}\in\tfrac12\mathbb{Z}$ |
| finite-dimensional | integers (reducibility points) | none | $(j_1,j_2)$ |

They are not the mass and the spin: those are Poincaré labels, computed from the two Casimirs; $(\rho,n_{\mathrm{par}})$ are Lorentz labels, and a physical one-particle module is an induced representation of the Poincaré group whose fibre is a Lorentz module — the two label sets are related but not identical, and conflating them gives the wrong counting.

On the series the Lorentz Casimir takes a continuous real value determined by $\digamma_{\mathrm{par}}$, monotone in $\lvert\digamma_{\mathrm{par}}\rvert$ on the complementary interval and coinciding with the finite-dimensional value at the reducibility points; the normalisation is a convention, the structural statement being that the Casimir is real on the whole unitary parameter set, exactly as unitarity requires. The finite-dimensional defect measured growth under a boost; in the series there is no growth — the parameter is either imaginary, so the boost acts by a phase, or real and small, so the nonlocal product absorbs the growth — and that is the sense in which the series is the unitarised version of the finite-dimensional labels.

Two consequences the block uses: the boundary values of the principal series are the massless labels, the helicity being the discrete label at the boundary — which is why the massless representations are at the edge of the series and not the massless limit of a massive series; and the series is what a Lorentz-invariant thermal or cosmological two-point function is expanded in, since only unitary representations can appear in a spectral decomposition, with the complementary series appearing in the Euclidean continuation where its parameter becomes the scaling dimension of a boundary operator — the bound $\lvert\digamma_{\mathrm{par}}\rvert<1$ being the unitarity bound.

## What the Article Does Not Claim

- The series labels are not the mass and the spin, which are Poincaré labels; the two label sets are related but not identical.
- The massless representations are not the massless limit of a massive series; they sit at the boundary of the parameter space.
- The complementary series does not continue past $\lvert\digamma_{\mathrm{par}}\rvert=1$, where the intertwining operator degenerates.
- The block does not construct the series as a Hilbert space, does not prove the positivity of the intertwining operator, and does not compute the Plancherel measure; none of its physical statements depends on those three theorems.

## Five-Sentence Summary

1. Every irreducible admissible representation is a subquotient of a module induced from the Borel subgroup with a character carrying a complex exponent $\digamma_{\mathrm{par}}$ and a discrete $n_{\mathrm{par}}$.
2. For $\digamma_{\mathrm{par}}=i\rho$ the character has modulus one and the ordinary $L^{2}$ product is invariant — the principal series, labelled $(i\rho,n_{\mathrm{par}})$.
3. For real $\digamma_{\mathrm{par}}$ with $\lvert\digamma_{\mathrm{par}}\rvert<1$ the $L^{2}$ product fails and a nonlocal intertwining operator supplies the invariant product, positive definite exactly in that interval — the complementary series.
4. The discrete series consists of summands of $L^{2}(G)$ and exists because the group and its maximal compact subgroup share rank one; the principal and discrete series are tempered and the complementary one is not, so the Plancherel density lives on the principal series.
5. At $\lvert\digamma_{\mathrm{par}}\rvert=1$ the operator degenerates and at integer $\digamma_{\mathrm{par}}$ there are finite-dimensional subquotients, so the finite-dimensional representations are points of the same catalogue rather than a separate family.

## One-Sentence Version

The unitary dual of the Lorentz group is one induced catalogue: the imaginary exponent gives the principal series with the ordinary product, the real exponent below one gives the complementary series with a nonlocal product, and the finite-dimensional representations are the reducibility points inside it.

## What This Simplification Omits

- The Rankin–Selberg-style details of the intertwining operator, the non-degeneracy condition on the discrete-series labels, and the Summary of Notation and Further Reading.

Kept: the $MAN$ decomposition with all three subgroups named and the sky identification; the character with both parameters and their ranges; the exponent's meaning; the subquotient theorem and its consequence; both parameter identifications; the principal range, modulus-one argument, the $L^{2}$ inner product, the cocycle reason and the finite-dimensional contrast with $e^{(n_{\mathrm{par}}+n)\theta_{\mathrm{rap}}}$; the principal labels with $\tfrac12\mathbb{Z}$; the massless and continuous-spin placement; the complementary range, the failure of the $L^{2}$ product, the full intertwining kernel, the positivity range and the indefiniteness outside; the parameter-plane reading of the name; the discrete series definition, the rank criterion with both ranks, its labels and the below-versus-above contrast; the temperedness definition with $L^{2+\epsilon}$ and the status of all three series; the Plancherel support and the measure-zero statement; the $\pm1$ degeneration with the spin-chain comparison; the integer reducibility points; the $\digamma_{\mathrm{par}}=0$ double role and the spherical caveat; the $n_{\mathrm{par}}=0$ case and the matrix-valued kernel; the contragredient rule with both series' behaviours; the three-row label table; the not-mass-and-spin warning with the fibre picture; the Casimir's real value, monotonicity and reducibility agreement; the no-growth reading; the massless boundary statement; the thermal and cosmological uses with the scaling-dimension and unitarity-bound bridge; and all four disclaimers.
