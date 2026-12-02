# __Curie's Law for the Bloch Radius: Expansion, Error and Saturation (simplified)__

----> <a href="../articles_physics/curies-law-for-the-bloch-radius-expansion-error-and-saturation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the Gibbs state of a two-level Hamiltonian, the Bloch radius is $\lvert\vec s_{\Psi}\rvert=\tanh\Theta$ with $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ (the thermal rapidity, $\beta$ the inverse temperature, $\lvert\vec h_{\Psi}\rvert$ the Hamiltonian's vector-part magnitude), and that one curve carries two laws at its opposite ends: at small $\Theta$ the tangent is its own argument, so the radius is proportional to the inverse temperature — Curie's law — while at large $\Theta$ the tangent is its own asymptote and the radius approaches the bound without reaching it — saturation — and the two ends fail in different ways, neither a defect of the framework.

## The Load-Bearing Ideas

### 1. Curie's law is the linear term, with a known error

Expanding $\tanh\Theta=\Theta-\Theta^{3}/3+\dots$,

$$
\lvert\vec s_{\Psi}\rvert=\frac{\lvert\vec h_{\Psi}\rvert}{k_BT}\Bigl(1-\frac{\Theta^{2}}{3}+\dots\Bigr) ,
$$

so the leading term is $\lvert\vec h_{\Psi}\rvert/(k_BT)$ ($k_B$ the Boltzmann constant, $T$ the temperature) and the relative error of the linear approximation is $\Theta^{2}/3$.

| $\Theta$ | $\lvert\vec s_{\Psi}\rvert$ | measured $1-r/\Theta$ | $\Theta^{2}/3$ | ratio |
|---|---|---|---|---|
| $0.01$ | $0.009999666680$ | $3.3332\times10^{-5}$ | $3.3333\times10^{-5}$ | $0.999960$ |
| $0.05$ | $0.049958374958$ | $8.3250\times10^{-4}$ | $8.3333\times10^{-4}$ | $0.999001$ |
| $0.1$ | $0.099667994625$ | $3.3201\times10^{-3}$ | $3.3333\times10^{-3}$ | $0.996016$ |
| $0.2$ | $0.197375320225$ | $1.3123\times10^{-2}$ | $1.3333\times10^{-2}$ | $0.984255$ |
| $0.5$ | $0.462117157260$ | $7.577\times10^{-2}$ | $8.333\times10^{-2}$ | $0.909188$ |

The last row is the domain statement: at $\Theta=0.5$ the linear law is already $7.6$ per cent wrong, at $\Theta=1$ it is $23.8$ per cent wrong; Curie's law is about $\Theta\ll1$, and the corpus's two-level temperature range is not small in that sense unless the temperature is above the splitting.

### 2. The susceptibility is the impurity, up to a factor

$$
\chi=\frac{\partial\lvert\vec s_{\Psi}\rvert}{\partial\lvert\vec h_{\Psi}\rvert}=\beta\operatorname{sech}^{2}\Theta ,
$$

verified at five values — $1.000000$, $0.786448$, $0.419974$, $0.070651$, $0.009866$ at $\Theta=0$, $0.5$, $1$, $2$, $3$. Curie's law in this language is $\chi/\beta=1$, with relative defect $1-\operatorname{sech}^{2}\Theta$, measured $9.9337\times10^{-3}$ at $\Theta=0.1$ against a predicted $\Theta^{2}=10^{-2}$ (ratio $0.993371$) — the defect is the square of the same small parameter, so Curie's law is the same approximation read differentially.

The susceptibility and the impurity are one number: since $N=\tfrac14\operatorname{sech}^{2}\Theta$ on the Gibbs family,

$$
\frac{\chi}{\beta}=4N ,
$$

exactly, not approximately — at $\Theta=1$ both sides are $0.419974341614$, at $\Theta=2$ both $0.070650824853$. A state far from the centre has a small response and a large impurity; near the centre, the opposite; the two names, disorder and susceptibility, are one coordinate. This is the article's only structural claim: the Curie constant is not a separate material parameter, because in this algebra there is only one — the magnitude of the Hamiltonian's vector part — and it sets the scale of $\Theta$ and nothing else.

### 3. The saturation is exact and geometric

From $\tanh\Theta=(1-e^{-2\Theta})/(1+e^{-2\Theta})$,

$$
1-\lvert\vec s_{\Psi}\rvert=\frac{2e^{-2\Theta}}{1+e^{-2\Theta}} ,
$$

exact for every $\Theta$, not asymptotic, with ratio to $2e^{-2\Theta}$ of $0.880797$ at $\Theta=1$, $0.982014$ at $2$, $0.997527$ at $3$, $0.999954602$ at $5$. The gap halves for a fixed increment of inverse temperature:

$$
\Delta\beta=\frac{\ln 2}{2\lvert\vec h_{\Psi}\rvert},
$$

the halving step in $\Theta$ being $\ln2/2=0.346574$, confirmed to nine digits over six decades: the gap $10^{-6}$ is reached at $\Theta=7.254329119$ and $10^{-12}$ at $\Theta=14.162084148$, a difference $6.907755029$, which is $\ln2/2$ times the $19.93$ halvings six decades contain. The approach is geometric in $\beta$, and that is the precise sense in which it never arrives.

The two gaps are not comparable.

| $\Theta$ | $1-\lvert\vec s_{\Psi}\rvert$ | $T\lvert\vec h_{\Psi}\rvert^{-1}$ |
|---|---|---|
| $1$ | $2.384\times10^{-1}$ | $1$ |
| $2$ | $3.597\times10^{-2}$ | $0.5$ |
| $4$ | $6.707\times10^{-4}$ | $0.25$ |
| $8$ | $2.251\times10^{-7}$ | $0.125$ |
| $16$ | $2.533\times10^{-14}$ | $0.0625$ |

Sixteen units of rapidity buy fourteen orders of magnitude in the radius and one factor of sixteen in the temperature: a state can be as close to the boundary as double precision allows while its temperature is still a sixteenth of the Hamiltonian's own scale. That asymmetry is the third law, and why it is stated as unattainability — if the two gaps vanished at the same rate, "no finite sequence of operations reaches it" would be a technicality about infinite processes; the radius is the coordinate in which the boundary is reachable in the limit, the temperature the one in which it is not.

Double precision agrees, and illustrates it: at $\Theta=18$ the computed gap is $4.44\times10^{-16}$ against an exact $4.64\times10^{-16}$; at $\Theta=18.7$ both are one unit in the last place; at $\Theta=19$ the subtraction returns zero. A machine of sixteen digits cannot distinguish a state at $\Theta=19$ from the boundary — a numerical restatement of unattainability, not a defect of the arithmetic.

### 4. What saturation is not

Not the state reaching a pure state: the bound $\lvert\vec s_{\Psi}\rvert\le1$ is the ball's purity bound and $\lvert\vec s_{\Psi}\rvert=1$ is pure, so approaching the bound is approaching purity, and no boost and no finite temperature completes that approach; the present article adds only that the approach is geometric with a computable step. Not a failure of the two-level model: a real magnet saturates because its moments are finite, the two-level model because its Hilbert space is two-dimensional — the mechanisms coincide in the algebra (one qubit, one unit of radius), which is why the model reproduces the shape.

### 5. Where the law fails: the central Hamiltonian, and the central part drops out

With $\lvert\vec h_{\Psi}\rvert=0$ the Hamiltonian is $h_t$ (the central part) times the identity, the Gibbs state is $\tfrac12e_t$ at every $\beta$, and $\lvert\vec s_{\Psi}\rvert=0$ for $\beta=0.1$, $1$ and $10$ alike — the radius constant, the susceptibility zero, and no expansion in $\beta$ with a linear term. The failure is a domain statement, not a pathology: no splitting, no law; a degenerate Hamiltonian has no thermal path, because the path is a single point at the centre.

The scalar part changes nothing, exactly: $\tilde H=h_t+\vec h_{\Psi}$ has eigenvalues $h_t\pm\lvert\vec h_{\Psi}\rvert$ and the Gibbs state depends on the difference alone; on a hundred draws with $h_t$ uniform on $[-3,3]$, $\beta$ on $[0.05,4]$ and $\vec h_{\Psi}$ random with magnitude on $[0.2,2]$, the state matches $-\tanh(\beta\lvert\vec h_{\Psi}\rvert)\vec u_{\Psi}$ to $1.5\times10^{-15}$ ($\vec u_{\Psi}=\vec h_{\Psi}/\lvert\vec h_{\Psi}\rvert$). So the Curie constant is set by the vector part and nothing else — an overall shift of the energy scale is invisible.

Negative temperature: the radius is even in $\beta$, since $\lvert\vec s_{\Psi}\rvert=\lvert\tanh(\beta\lvert\vec h_{\Psi}\rvert)\rvert$ — at $\beta=\pm1$ it is $0.935409070603099$, at $\pm0.4$ it is $0.591519395431816$ — so the formal negative branch retraces the same radii in the opposite order and Curie's law holds on both sides as $\lvert\vec s_{\Psi}\rvert\approx\lvert\beta\rvert\lvert\vec h_{\Psi}\rvert$. What changes at negative $\beta$ is the sign of the vector, not its length: a negative temperature is a reflection through the centre, preserving radius and impurity; "hot" and "hotter than infinite" differ by the sign of the magnetisation.

### 6. The Curie constant is fixed, and the classical curve lies outside the algebra

The carrier is a single qubit, so $J=\tfrac12$ (the spin) is fixed and the Curie constant is fixed. At the same saturation moment $\mu$,

$$
C_{1/2}=\frac{\mu^{2}}{k_B},\qquad C_{\mathrm{cl}}=\frac{\mu^{2}}{3k_B},\qquad \frac{C_{1/2}}{C_{\mathrm{cl}}}=3 ,
$$

the slopes at the origin being exact — $\mathrm{d}\tanh\Theta/\mathrm{d}\Theta=1$ and $\mathrm{d}L/\mathrm{d}u=\tfrac13$ at $u=0$ — so the ratio is $3$ exactly. Three is $(J+1)/J$ at $J=\tfrac12$, the classical result being the $J\to\infty$ limit of $J(J+1)/3$. With the same saturation and the same Curie constant the two laws are $\tanh\Theta$ and $L(3\Theta)$ with $L(u)=\coth u-1/u$; they differ by $0.002016$ at $\Theta=0.2$, $0.023992$ at $0.5$, $0.089958$ at $1$, $0.130682$ at $2$. The framework reproduces Curie's law exactly and the classical curve only as $\Theta\to0$; the two-level system saturates faster, as it must, having only two levels to fill — a reader who wants the Langevin curve wants a spin the algebra does not carry, a statement about the carrier, not the temperature.

## What the Article Does Not Claim

- It does not explain the third law: it computes the rate at which the boundary is approached and shows the rate differs between the two coordinates; the physical third law says more.
- It does not claim a real magnet is a qubit: the framework's magnetisation is the Bloch vector, its saturation the purity bound; a real magnet's saturation concerns a finite number of moments per unit volume — the shapes agree, the mechanisms do not.
- It does not extend $\chi/\beta=4N$ beyond the Gibbs family: it is a statement about the one-parameter thermal path, verified wherever the path is defined.
- It does not treat interacting systems: one Hamiltonian, one state, no coupling; a lattice of coupled moments is a different calculation.

## Five-Sentence Summary

1. Curie's law is the linear term of the tangent, $\lvert\vec s_{\Psi}\rvert\approx\Theta$ with relative error $\Theta^{2}/3$, measured $3.3332\times10^{-5}$ at $\Theta=0.01$ and already $7.6$ per cent wrong at $0.5$.
2. The susceptibility is $\beta\operatorname{sech}^{2}\Theta$, and $\chi/\beta=4N$ exactly, so response and disorder are one coordinate and the Curie constant is no separate material parameter.
3. Saturation is exact, $1-\lvert\vec s_{\Psi}\rvert=2e^{-2\Theta}/(1+e^{-2\Theta})$, halving every $\Delta\beta=\ln2/(2\lvert\vec h_{\Psi}\rvert)$, with the step $\ln2/2$ confirmed to nine digits and the last place of double precision reached at $\Theta\approx18.7$.
4. The two gaps are not comparable: at $\Theta=16$ the radius gap is $2.533\times10^{-14}$ while the temperature is a sixteenth of the Hamiltonian's scale, so the boundary is exponentially close in radius and only linearly far in temperature.
5. The law has a domain — no central Hamiltonian, no Curie law — and the fixed $J=\tfrac12$ gives a Curie constant three times the classical one.

## One-Sentence Version

The single curve $\lvert\vec s_{\Psi}\rvert=\tanh\Theta$ gives Curie's law to order $\Theta^{2}/3$ at one end and exact geometric saturation with gap $2e^{-2\Theta}$ at the other, the two rates so unequal that absolute zero is unattainable in temperature while exponentially close in radius.

## What This Simplification Omits

- The introduction's numbered findings and notation, the objections section, and the summary, notation table and further reading.

Kept: the expansion with the five-row error table and the percentage failures; the susceptibility formula with its five checks and the exact $4N$ identity; the exact gap with its ratios, halving step and six-decade numbers; the two-gap table; the double-precision illustration; what saturation is not; the central-Hamiltonian failure and the central-part check; negative temperature; and the Curie-constant comparison with all quoted differences.
