# __The Equation of State in Biquaternion Form (simplified)__

----> <a href="../articles_physics/the-equation-of-state-in-biquaternion-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The biquaternion fluid's equation of state is $p_{\mathrm{eff}}=p_{\mathrm{th}}+p_{\mathrm{qnt}}$ ($p_{\mathrm{eff}}$ the effective pressure, $p_{\mathrm{th}}$ its thermal part, $p_{\mathrm{qnt}}$ a gradient correction), where the thermal part is a function of the proper density and the period, $p_{\mathrm{th}}(\rho_{\mathrm{num}},\beta)$, and the quantum part is a functional of the density field — so the equation of state has one free function and one determined correction, is exactly local to zeroth order, approximately local to second order in the field's length over the density's length, and never exactly local.

## The Load-Bearing Ideas

### 1. The split, and the two kinds of bracket

$$
p_{\mathrm{eff}}\bigl[\rho_{\mathrm{num}},\beta\bigr]=p_{\mathrm{th}}\bigl(\rho_{\mathrm{num}},\beta\bigr)+\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}\bigl[\rho_{\mathrm{num}}\bigr],
$$

with $\rho_{\mathrm{num}}$ the proper density, $\beta=\frac{m}{2\pi\nu_mT}$ the imaginary-time circumference ($m$ the mass, $\nu_m$ the mass frequency, $T$ the temperature — quoted, not derived), and $\digamma_{\mathrm{qnt}}$ the quantum potential. The square brackets on the quantum term are the notation for a *functional* of the density field and not a function of the density at a point; a reader who writes both with round brackets has lost the distinction the article is about. A substance may have any $p_{\mathrm{th}}$ consistent with the three local requirements; the quantum part is fixed by the field once the density is given — so the equation of state is not a one-parameter family but a family plus a universal term.

The thermal part is $p_{\mathrm{th}}=p_{\mathrm{th}}(\rho_{\mathrm{num}},\beta)$ with no derivatives on the right: at a given density and period the thermal pressure is determined, and that determination is what "local equilibrium" means written as a formula; the pressure is the state's response to a volume change at fixed period. It is intensive (homogeneous) and positive ($p_{\mathrm{th}}\ge0$ for a fluid whose energy density exceeds its rest energy density), and closes through

$$
p_{\mathrm{th}}=n_{\mathrm{num}}\Bigl(\frac{\partial w_{\mathrm{fl}}}{\partial n_{\mathrm{num}}}\Bigr)_{s_{\mathrm{ent}}}-w_{\mathrm{fl}},
$$

($n_{\mathrm{num}}$ the number density, $w_{\mathrm{fl}}$ the energy density, $s_{\mathrm{ent}}$ the entropy density) — the excess of the density-derivative of the energy over the energy itself, the form that closes the equation of state without a chemical potential. With $w_{\mathrm{fl}}=K\rho_{\mathrm{num}}^{\gamma}$ this gives $p_{\mathrm{th}}=(\gamma-1)w_{\mathrm{fl}}$, so the polytropic index is $\gamma=1+p_{\mathrm{th}}/w_{\mathrm{fl}}$: the non-relativistic degenerate gas ($\gamma=\tfrac53$) returns $\tfrac23w_{\mathrm{fl}}$ — the factor from $\tfrac53-1$ and not from a convention — and radiation ($\gamma=\tfrac43$) returns $\tfrac13w_{\mathrm{fl}}$ with $s_{\mathrm{ent}}=\tfrac43aT^{3}$ ($a$ the radiation constant). A reader can check a candidate here: if the pressure is written as a function of density alone with no $\beta$, the substance is at zero temperature and the formula must return a constant $\gamma$; if not, it is not a polytrope.

In the corpus's variable ($T=A/\beta$, $A=\frac{1}{2\pi}$): $p_{\mathrm{th}}=\frac{aA^{4}}{3\beta^{4}}$, $w_{\mathrm{fl}}=\frac{aA^{4}}{\beta^{4}}$, $s_{\mathrm{ent}}=\frac{4aA^{3}}{3\beta^{3}}$, so $p_{\mathrm{th}}=\tfrac13w_{\mathrm{fl}}$ for all $\beta$ — radiation's equation of state is independent of the temperature, which only fixes the scale; that is why the thermal part has two arguments and not one. The chain-rule check: $\partial p_{\mathrm{th}}/\partial\beta=-4p_{\mathrm{th}}/\beta$ and $s_{\mathrm{ent}}=-(\beta/T)\partial p_{\mathrm{th}}/\partial\beta=4p_{\mathrm{th}}/T=4aT^{3}/3$ — the only place in the article where a factor can go missing.

What the thermal part is not. Not barotropic in general: a barotropic fluid has $p_{\mathrm{th}}(\rho_{\mathrm{num}})$ with no temperature, which is the degenerate limit where $T$ is far below the degeneracy scale — a limit, not the general case; assuming it silently excludes every thermal effect the category is about. Nor the quantum part's container: $p_{\mathrm{qnt}}$ cannot be absorbed, because it depends on derivatives and no function of density alone can reproduce a derivative — a structural reason, not a bookkeeping preference.

### 2. The quantum part: one identity, and its gradient counting

$$
\digamma_{\mathrm{qnt}}=-\frac{c}{8\pi^{2}\nu_m}\frac{\Box_\Phi\lVert\tilde\Xi\rVert}{\lVert\tilde\Xi\rVert},\qquad p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}=-\frac{c}{16\pi^{2}\nu_m}\Box_\Phi\rho_{\mathrm{num}}+\frac{c}{32\pi^{2}\nu_m}\frac{\partial_{\imath}\rho_{\mathrm{num}}\,\partial_{\imath}\rho_{\mathrm{num}}}{\rho_{\mathrm{num}}},
$$

with $\tilde\Xi$ the field element, $\Box_\Phi$ the spatial Laplacian, $\rho_{\mathrm{num}}=\lVert\tilde\Xi\rVert^{2}$. The second display is an identity in the density alone — writing $\rho_{\mathrm{num}}=u^{2}$ and expanding $u\,\Box_\Phi u$ — and the factor of two between its terms comes from the $2$ in $\rho_{\mathrm{num}}=u^{2}$, not from $\digamma_{\mathrm{qnt}}$; the minus sign of $\digamma_{\mathrm{qnt}}$ is inherited and not touched, and a reader who writes the first term with a plus has the wrong sign for the quantum potential.

The counting: with $L$ the length over which $\rho_{\mathrm{num}}$ varies, $\Box_\Phi\rho_{\mathrm{num}}\sim\rho_{\mathrm{num}}/L^{2}$ and $(\partial\rho_{\mathrm{num}})^{2}/\rho_{\mathrm{num}}\sim\rho_{\mathrm{num}}/L^{2}$, so

$$
\frac{p_{\mathrm{qnt}}}{w_{\mathrm{fl}}}\sim\frac{1}{(2\pi)^{2}m^{2}L^{2}}=\frac{1}{4\pi^{2}\nu_m^{2}L^{2}},
$$

the square of the field's own length $1/\nu_m$ to the density's length — the corpus's only dimensionless small parameter in this sector and the expansion parameter of every gradient correction in the category. For a Gaussian $\rho_{\mathrm{num}}=\rho_0e^{-r^{2}/(2\sigma^{2})}$ in one dimension, $\digamma_{\mathrm{qnt}}(0)=\frac{1}{16\pi^{2}m\sigma^{2}}$ and $\frac{p_{\mathrm{qnt}}(0)}{w_{\mathrm{fl}}}=\frac{1}{16\pi^{2}\nu_m^{2}\sigma^{2}}$; in three dimensions both are three times larger, because the Laplacian has three terms. At $\nu_m\sigma=1$, $2$, $10$, $100$ the one-dimensional fractions are $0.250\,000\,000$, $0.062\,500\,000$, $0.002\,500\,000$, $0.000\,025\,000$ and the three-dimensional ones $0.750\,000\,000$, $0.187\,500\,000$, $0.007\,500\,000$, $0.000\,075\,000$ — the framework's corrections are large only when the density varies on the field's own (Compton) scale, and beyond that the equation of state is local to a good approximation, while at that scale neither pressure may be dropped. (The letter $\sigma$ is the density's width, the amplitude's being $\sqrt2\,\sigma$ — a reader who equates it with another article's $\sigma_{\mathrm{qst}}$ without the $\sqrt2$ sees a factor two that is a convention and not a disagreement.)

### 3. The sign: the quantum pressure is not positive definite

This is a real feature, not a defect of the formula. At the centre of a Gaussian the Laplacian of the density is negative and the gradient term is zero, so $p_{\mathrm{qnt}}>0$; in the tail the Laplacian changes sign and the gradient term does not fall fast enough. In one dimension the explicit form is

$$
p_{\mathrm{qnt}}=\rho_0e^{-r^{2}/(2\sigma^{2})}\frac{c}{(2\pi)^{2}\nu_m}\Bigl(\frac{1}{4\sigma^{2}}-\frac{r^{2}}{8\sigma^{4}}\Bigr),
$$

vanishing at $r^{2}=2\sigma^{2}$ and negative beyond; in three dimensions the bracket's first term is $3/(4\sigma^{2})$ and the crossover moves to $r^{2}=6\sigma^{2}$. A negative pressure in the tail violates nothing: the thermal part is positive and dominates where the density is large, and the total must satisfy $p_{\mathrm{eff}}\ge0$ wherever the fluid description is claimed to hold — a constraint on the state, not on the formula, and it fails in the far tail of any localised state.

### 4. Why it is called a pressure, and the caution that must travel with the name

The identification $p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}$ is the corpus's, and the reason for the name is the trace of the stress rather than the force: in the null case the quantum part of the stress has a scalar part equal to this product, and the scalar part of a stress is a pressure — that is the whole of the identification. What it is not is the object whose gradient is the quantum force:

$$
\text{force density}=-\rho_{\mathrm{num}}\partial_{\imath}\digamma_{\mathrm{qnt}},\qquad \partial_{\imath}p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\partial_{\imath}\digamma_{\mathrm{qnt}}+\digamma_{\mathrm{qnt}}\partial_{\imath}\rho_{\mathrm{num}},
$$

so the two differ by $\digamma_{\mathrm{qnt}}\partial_{\imath}\rho_{\mathrm{num}}$ — exactly the term that makes a quantum fluid not a classical fluid: a classical pressure acts through its gradient alone, the quantum one through the gradient plus a term proportional to the density's own gradient. The name is inherited and defensible at the level of the stress's scalar part; using it as if the fluid equations could be written with $p_{\mathrm{eff}}$ in place of $p$ is not defensible, because the quantum force is not a pressure gradient. A reader who treats $p_{\mathrm{qnt}}$ as a classical pressure will get the quantum force wrong in every region where the density varies. The stress itself is Korteweg's, $\sigma_{\imath\jmath}=\kappa(\partial_{\imath}\partial_{\jmath}\rho_{\mathrm{num}}-\delta_{\imath\jmath}\partial^{2}\rho_{\mathrm{num}})$, the stress a liquid carries at a diffuse interface; so in the pure state, where $p_{\mathrm{th}}$ vanishes, the fluid's only stress is capillary and it has no $p(\rho_{\mathrm{num}})$ at all — a gas has a pressure and no surface tension, this fluid a surface tension and no pressure.

### 5. The three requirements, checked: the article's result

| requirement | $p_{\mathrm{th}}$ | $p_{\mathrm{qnt}}$ | $p_{\mathrm{eff}}$ |
|---|---|---|---|
| determinacy at the event | holds | fails at order $\frac{1}{4\pi^{2}}$ | holds to order $(\nu_mL)^{-2}$ |
| Euler and Gibbs–Duhem | holds | fails (not extensive) | holds to order $(\nu_mL)^{-2}$ |
| integrability from a potential | holds | not applicable | holds to order $(\nu_mL)^{-2}$ |

Determinacy fails at order $\frac{1}{4\pi^{2}}$ and the failure is quantified: $p_{\mathrm{th}}$ is a function of two numbers at the event, $p_{\mathrm{qnt}}$ needs the Laplacian — and there is no $\frac{1}{(2\pi)^{1}}$ term, so the correction is already second order. Euler and Gibbs–Duhem are statements about an extensive potential; $p_{\mathrm{qnt}}$ has none, because $\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}$ is not extensive — a density built from a Laplacian, doubling the system doubles the density but not the Laplacian's relation to it at the join — a structural failure no care with coefficients repairs. For integrability the question does not arise: the quantum part is derived from the field and does not need a potential. The effective equation of state is exactly local to zeroth order, approximately local to second order in the field's length over the density's length, and never exactly local — that sentence is the article's result, and it is why the category can speak of a local thermal state at all while keeping the quantum correction.

The two limits. $\varepsilon_{\mathrm{cls}}\to0$ at fixed state leaves the thermal part alone ($p_{\mathrm{qnt}}\to0$), and is singular in one respect: fixed $\beta$ gives $\beta\nu_m\to\infty$, since $\beta\nu_m=\beta m$ — the classical limit is the limit in which the thermal circle is infinitely long compared with the field's length, the low-temperature limit of the same parameter. $T\to0$ at fixed quantum of action leaves $p_{\mathrm{eff}}=p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}$ — the pure state is the $T=0$ limit of this equation of state and not a different theory.

## Numbers Kept from the Original

- The identity for $p_{\mathrm{qnt}}$: on a one-dimensional grid of $4001$ points spanning $[-6,6]$ with a Gaussian of width $\sigma=0.5$, the two sides agree to $1.8\times10^{-5}$ over the interior — the residual is the finite-difference error of the second derivative, not a discrepancy of the algebra; on a three-dimensional radial grid, to $6.2\times10^{-8}$ away from the origin where the $2/r$ term is resolved.
- The central values: one dimension $\digamma_{\mathrm{qnt}}(0)=0.999\,982$ against the analytic $\frac{1}{4\pi^{2}}/(4m\sigma^{2})=1$ for $\sigma=0.5\,L_\star$ (the deviation is the grid's); three dimensions the analytic $3\frac{1}{4\pi^{2}}/(4m\sigma^{2})=3$, quoted analytically because the radial grid cannot resolve $r\to0$.
- The crossover: $r=1.414\,214\,\sigma$, which is $\sqrt2\,\sigma$ to six digits (the value $0.707\,107\,\sigma$ is $1/\sqrt2$, a half-width and not a crossing); three dimensions $r=2.449\,490\,\sigma$, which is $\sqrt6\,\sigma$ to six digits.
- The polytropic check: for $w_{\mathrm{fl}}=K\rho_{\mathrm{num}}^{5/3}$ at $\rho_{\mathrm{num}}=8$, $p_{\mathrm{th}}=(2/3)K\cdot32=21.333\,333\,K$ against $w_{\mathrm{fl}}=32K$, ratio $0.666\,667$ to six digits; for the $4/3$ exponent, $0.333\,333$.
- What the checks do not establish: that any particular physical state has a Gaussian density — a statement about a state, not about the equation of state; the Gaussian is a test function whose derivatives are exact and values analytic.

## What the Article Does Not Claim

- That the thermal part has any particular functional form — one free function per substance; three examples and no general law.
- That the quantum part is a thermodynamic variable — a functional of the state's density, not an independent coordinate.
- That the two parts can be combined into a single barotropic $p(\rho)$ — they cannot at any order, because one depends on derivatives.
- That the decomposition is unique — unique once the quantum part is defined as $\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}$; another definition would move terms between the pieces, and the corpus fixes the definition once, here.
- That $p_{\mathrm{eff}}$ is the pressure in the entropy production — the entropy-current article must construct its current so the stress's divergence appears, and the quantum part contributes a term proportional to $\digamma_{\mathrm{qnt}}\partial_{\imath}\rho_{\mathrm{num}}$ that the production can absorb only if the current carries it; the point is flagged and not solved here.

## Five-Sentence Summary

1. The equation of state splits into a thermal function of density and period plus a quantum functional of the density field, one free function and one determined correction.
2. The thermal part is intensive, positive, and closes through $p_{\mathrm{th}}=n_{\mathrm{num}}(\partial w_{\mathrm{fl}}/\partial n_{\mathrm{num}})_{s_{\mathrm{ent}}}-w_{\mathrm{fl}}$, giving $p=(\gamma-1)w$ — $\tfrac23w$ for the degenerate gas and $\tfrac13w$ for radiation at all temperatures.
3. The quantum part is $p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}$, second order in gradients with small parameter $1/(4\pi^{2}\nu_m^{2}L^{2})$, positive at a Gaussian's centre, negative beyond $r^{2}=2\sigma^{2}$ (one dimension) or $6\sigma^{2}$ (three), and required only that the total stay non-negative where the fluid description holds.
4. It is named a pressure from the scalar part of the stress, and it is not the object whose gradient is the quantum force, the two differing by $\digamma_{\mathrm{qnt}}\partial_{\imath}\rho_{\mathrm{num}}$.
5. Checked against determinacy, Euler/Gibbs–Duhem and integrability, the thermal part passes all three and the quantum part fails the first at order $\frac{1}{4\pi^{2}}$ and the second structurally, leaving the effective equation of state local exactly to zeroth order and approximately to order $(\nu_mL)^{-2}$.

## One-Sentence Version

The fluid's equation of state is a thermal function of density and period plus a universal gradient correction that makes it exactly local only to zeroth order, approximately local to second order in the field's length over the density's length, and never exactly local — and whose name "pressure" does not license writing the fluid equations with a pressure gradient in place of the quantum force.

## What This Simplification Omits

- The introduction's ordering, the derivation of the density identity's algebra in full, the comparison with the quantum stress tensor's width convention, the combined-form derivation, and the summary, notation table and further reading.

Kept: the split with the bracket notation and the one-function-plus-one-correction structure; the thermal part with homogeneity, positivity, the polytropic identity, both worked substances, the $\beta$-powers and the chain-rule check, and what it is not; the quantum part with both forms, the gradient counting, the table's numbers, the sign and crossovers, and the force-versus-pressure-gradient caution; the requirements table and the result sentence; both limits; every number with its grid and residual; and all five "not claimed" items.
