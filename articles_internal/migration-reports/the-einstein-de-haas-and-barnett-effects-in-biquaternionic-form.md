# the-einstein-de-haas-and-barnett-effects-in-biquaternionic-form

Class **E as well as A**: fifteen unit shapes and a $c$-pass of thirteen sites. The page's clock is $r'_t=c\,t$, so
every derivative on it carried a $c$ that Planck units set to one.

## Values

Electromagnetic and mechanical units first. The page is the corpus's first with **amperes, tesla and $A\,m^{2}$**, so
they are derived from the four entries rather than remembered:

$$1\ \mathrm A=\frac{1\ \mathrm C}{1\ \mathrm s}=2.874\times10^{-26},\quad
1\ \mathrm T=\frac{1\ \mathrm{kg}}{1\ \mathrm C\cdot1\ \mathrm s}=1.165\times10^{-53},$$

$1\ \mathrm{A\,m^{-1}}=1.165\times10^{-60}$, $1\ \mathrm{A\,m^{2}}=1.751\times10^{43}$,
$1\ \mathrm{kg\,m^{2}}=1.117\times10^{76}$, $1\ \mathrm{kg\,m^{2}\,s^{-1}}=1.509\times10^{33}$,
$1\ \mathrm{s^{-1}}=1.351\times10^{-43}$.

| where | printed | replaced by | arithmetic |
|---|---|---|---|
| §EdH, magnetization | $1.7\times10^{6}\ \mathrm{A\,m^{-1}}$ | $1.980\times10^{-54}$ | $\times1.165\times10^{-60}$ |
| same, volume | $10^{-6}\ \mathrm{m^{3}}$ | $1.504\times10^{97}$ | $\times(2.468\,312\times10^{34})^{3}$ |
| same, moment | $3.4\ \mathrm{A\,m^{2}}$ | $5.954\times10^{43}$ | $\times1.751\times10^{43}$ |
| same, angular momentum | $1.9\times10^{-11}\ \mathrm{kg\,m^{2}\,s^{-1}}$ | $2.867\times10^{22}$ | $\times1.509\times10^{33}$ |
| same, inertia | $10^{-7}\ \mathrm{kg\,m^{2}}$ | $1.117\times10^{69}$ | $\times1.117\times10^{76}$ |
| same, $\delta\omega$ | $2\times10^{-4}\ \mathrm{rad\,s^{-1}}$ | $2.703\times10^{-47}$ | $\times1.351\times10^{-43}$ |
| §Barnett | $100\ \mathrm{Hz}$ | $1.351\times10^{-41}$ | |
| same | $628\ \mathrm{rad\,s^{-1}}$ | $8.487\times10^{-41}$ | |
| same | $\gamma_p=2.675\times10^{8}\ \mathrm{s^{-1}\,T^{-1}}$ | $3.104\times10^{18}$ | $\times1.351\times10^{-43}/1.165\times10^{-53}$ |
| same | $2.3\times10^{-6}\ \mathrm{T}$ | $2.7\times10^{-59}$ | $\times1.165\times10^{-53}$ |
| §conventions | angular frequency "in $\mathrm{rad\,s^{-1}}$" | no unit | a ratio |
| three prose sites | "a few microtesla" | $2.7\times10^{-59}$ | |

## The page's own products survive, which is the check

$2M_sV$: $2\times1.980\times10^{-54}\times1.504\times10^{97}=5.954\times10^{43}$, the converted $3.4\ \mathrm{A\,m^{2}}$
to five figures. So the two conversions (a density-like $A/m$ and a cubed length) are consistent with each other — a
single wrong entry would break this product, and it is the only reason a $10^{-54}$ can be believed.

Two checks do **not** close, and both are the original's rounding, not the migration's: $\delta L/I$ gives
$2.568\times10^{-47}$ against the printed "of order $2.703\times10^{-47}$" ($1.9/1.0$ against the page's rounded $2$),
and $\omega/\gamma_p$ from the converted $\omega$ and $\gamma_p$ is $2.733\times10^{-59}$ against the printed
$2.3\times10^{-6}\ \mathrm{T}=2.678\times10^{-59}$ ($628/2.675\times10^{8}=2.348\times10^{-6}$, printed as $2.3$). Both
differences are 2–5 per cent and are left as printed; the report records them so a later reader does not "fix" them.

## The $c$-pass, thirteen sites

$r'_t=c\,t$ with $c=1$ means $r'_t$ *is* the time, so every $c\,d/dr'_t$ is $d/dr'_t$:

| site | before | after |
|---|---|---|
| §conventions | $r'_t=c\,t$, $c\,d/dr'_t$, $\omega r'_t/c$, "in $\mathrm{rad\,s^{-1}}$" | $r'_t$ the time, $d/dr'_t$, $\omega r'_t$, no unit |
| §angular velocity | $\theta_{\mathrm{rat}}=\omega r'_t/c$ | $\theta_{\mathrm{rat}}=\omega r'_t$ |
| rotor equation, twice | $c\,d\tilde u/dr'_t$ | $d\tilde u/dr'_t$ |
| general relation | $\vec\omega=2c\,d\tilde u/dr'_t\tilde u^{*}$ | $2\,d\tilde u/dr'_t\tilde u^{*}$ |
| material vector, twice | $c\,d(r_x\vec e_x+\dots)/dr'_t$ | $d(\dots)/dr'_t$ |
| body frame | $2c\,\tilde u^{*}d\tilde u/dr'_t$ | $2\tilde u^{*}d\tilde u/dr'_t$ |
| §Barnett | $c\,d\vec S_{\mathrm{rot}}/dr'_t$ | $d\vec S_{\mathrm{rot}}/dr'_t$ |
| summary table, two rows | $2c\,d\tilde u/dr'_t\tilde u^{*}$, $c\,d\tilde u/dr'_t$ | without the $c$ |

$d\tilde u/dr'_t$ is dimensionless (a rotor per unit time, both in the same ratio), so nothing else in the rotor algebra
needed a factor — which is the test §*E* asks for and the reason the substitution is safe here and was not on
`the-effective-optical-metric`, where the two coordinates were the page's subject.

## Left alone

$\kappa$, $\xi$, $g\approx2$, $\gamma=g\gamma_e/2$, $\vartheta$-free products, the $2\pi$ of the double cover,
$\frac12$, the $\vec\omega\times\vec r$ commutator, and $\varkappa$ in $g=2m\gamma/\varkappa$.

## Sentences

Article: one, above the iron-cylinder paragraph (first Planck number). Mirror: one, above its §*the magnitude is small*.
Both `once`; sweep nine zeros; gate `PASS` on each. The article also loses `\mathrm{rad\,s^{-1}}` from its conventions
paragraph, which is why its token count is zero and not one.
