# __The Generating Functional of Electrodynamics: The Source, the Vacuum Subtraction, and the Taylor Expansion (simplified)__

----> <a href="../articles_physics/the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The generating functional is

$$
\boxed{\;
Z[J,\bar\eta,\eta]=\int\mathcal D A\,\mathcal D\psi\,\mathcal D\bar\psi\;
\exp\Bigl(2\pi i\bigl[S+\langle J,A\rangle+\langle\bar\eta,\psi\rangle+\langle\bar\psi,\eta\rangle\bigr]\Bigr)
\;}
$$

with one source per field: division by $Z[0]$ removes the vacuum diagrams, the logarithm removes the disconnected ones, and the Taylor coefficients are the correlators. In the free case the integral is Gaussian, $Z_0[J,\bar\eta,\eta]=\exp\bigl[-\tfrac{i}{2}\langle J,DJ\rangle-i\langle\bar\eta,S\eta\rangle\bigr]$, the two propagators' quadratic forms exponentiated.

## The Load-Bearing Ideas

### 1. The definition and the two sources

The integral runs over three field variables with the action's angle and the source terms, and the sources are external: $J$ is a commuting vector, $\bar\eta$ and $\eta$ are Grassmann, and none is integrated over. There is one source per independent field — the photon's and the fermion's; a scalar, if kept, adds a third commuting source. The photon's source is the current: varying the exponent with respect to $A_{\imath}$ before integrating gives $\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$, and a shift $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\alpha$ moves the source term by $-\int\alpha\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} J_{\imath}$, so the integral can be invariant only if $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} J_{\imath}=0$: conservation is the condition for the source to couple to the connection, not an added assumption. The same shift is the free quadratic form's zero mode, which is why the Gaussian needs a gauge fixing. The measure's constant is fixed once by $Z_0[0]=1$, so every correlator is a ratio and the constant cancels; with that choice $Z[0]$ is the vacuum persistence amplitude and $\lvert Z[0]\rvert^{2}$ the probability that the vacuum stays the vacuum.

### 2. The vacuum subtraction and the connected functional

$Z[0]$ is the sum of diagrams with no external point, and $Z/Z[0]$ keeps those with at least one. The division is needed because the correlator is a ratio and the vacuum's unobservable phase must cancel. In the Gaussian, $Z_0[0]=\det(K_B)^{-1/2}\det(K_F)$: the bosonic determinant enters with exponent $-\tfrac12$ because the Gaussian is even in $A$, the fermionic with $+1$ because a Grassmann integral is a determinant, and those two exponents are the whole vacuum content, whose phase normal ordering sets to zero. The division is not yet the logarithm: two clusters that both have external points still factorise, $Z_{A\cup B}=Z_AZ_B$, and the division leaves the product intact. The logarithm turns it into a sum, so $W=-i\ln(Z/Z[0])$ is the connected sum, with

$$
\frac{\delta W}{\delta J_{\imath}(x)}=\langle A_{\imath}(x)\rangle,
\qquad
\frac{\delta^{2}W}{\delta J_{\imath}(x)\,\delta J_{\jmath}(y)}=D_{\imath\jmath}(x-y),
$$

the one-point function and the propagator; the third derivative is the vertex and the fourth the connected scattering. In the free theory $W$ has no term beyond the quadratic, so $W^{(n)}=0$ for $n>2$: the propagator is the whole connected content.

### 3. The Taylor expansion and the pairings

The functional derivatives bring down the fields, $\frac{\delta}{\delta J_{\imath}(x)}Z=2\pi i\langle A_{\imath}(x)\rangle Z$ and $\frac{\delta}{\delta\eta(x)}Z=2\pi i\langle\bar\psi(x)\rangle Z$, so the $n$-th derivative at zero source is the correlator times $(2\pi i)^{n}$:

$$
\langle\phi(x_1)\cdots\phi(x_n)\rangle
=\Bigl(\frac{1}{2\pi i}\Bigr)^{n}
\frac{1}{Z[0]}\,
\frac{\delta^{n}Z}{\delta J(x_1)\cdots\delta J(x_n)}\Bigr|_{J=0}.
$$

| $n$ | free theory | interacting theory |
|---|---|---|
| $1$ | $\langle\phi\rangle=0$ | the tadpole, removed by normal ordering |
| $2$ | the propagator | the dressed propagator |
| $3$ | $0$ | the vertex |
| $4$ | three pairings | three pairings and the first connected scattering |

The Gaussian's $2n$-point function sums over pairings, $(2n-1)!!=1,3,15$ for $n=1,2,3$; At fourth order $G_4=G_2G_2+G_2G_2+G_2G_2+G_{\mathrm{c},4}$, the three products being the three pairings and the last term the connected part, which vanishes freely — so the free four-point function knows nothing of scattering although it is not zero. A Grassmann variable squares to zero, so the expansion terminates: degree four in each source per Dirac species, $4N_f$ for $N_f$ species, and a correlator with more external fermions vanishes — the Pauli principle read in the source.

### 4. The effective action

The Legendre transform of $W$ gives the effective action, whose derivatives are the one-particle-irreducible correlators:

$$
\varphi(x)=\frac{\delta W}{\delta J(x)},
\qquad
\Gamma[\varphi]=\langle J,\varphi\rangle-W[J],
\qquad
\frac{\delta\Gamma}{\delta\varphi(x)}=J(x).
$$

Inverting the first relation and differentiating once more gives $\Gamma^{(2)}W^{(2)}=1$, so the 1PI two-point function is the inverse of the full propagator. At tree order $\Gamma=S$, and the first correction is the functional determinant,

$$
\Gamma[\varphi]=S[\varphi]+\frac{1}{4\pi}\,\mathrm{Tr}\ln S^{(2)}[\varphi]+\cdots,
$$

with $1/4\pi$ the product of the bosonic $\tfrac12$ and the inverse of the angle's $2\pi$. Only 1PI diagrams survive: a connected diagram that falls apart on cutting one line corrects a line already present at tree order. The expansion is in powers of $1/(2\pi)$, one per additional loop: Euler's $L=I-V+1$ makes each loop cost exactly one power, which is why weak-coupling and loop expansions differ.

### 5. The free case

The free integral is Gaussian and its value exact:

$$
Z_0[J,\bar\eta,\eta]
=\exp\Bigl[-\frac{i}{2}\int J_{\imath} D_{\imath\jmath}J_{\jmath}
-i\int\bar\eta\,S\,\eta\Bigr],
$$

with $D$ and $S$ the photon and Dirac propagators. The free action is quadratic, so the integral returns the inverses of its quadratic forms; completing the square shifts $A$ by the kernel acting on $J$ and $\psi$ by $S\eta$, a change of variable that leaves the measure alone. The photon's determinant needs the gauge: the unfixed operator $k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$ has one zero eigenvalue at every $k$, so its determinant vanishes; the fixing replaces it by $k^{2}/\xi$, the determinant becomes $(k^{2})^{4}/\xi$ per mode, and the $1/\xi$ is source-independent and cancels in $Z/Z[0]$, while the surviving $\xi$ cancels only against a conserved source. The photon's $-\tfrac{i}{2}$ is the symmetric kernel's $\tfrac12$ and the Gaussian's $i$, the fermion's $-i$ the Grassmann Gaussian's, and the determinants carry $-\tfrac12\mathrm{Tr}\ln K_B$ and $+\mathrm{Tr}\ln K_F$, the relative sign being the statistics.

## What the Article Does Not Claim

- It does not evaluate the interacting integral: the interaction's exponential is expanded, and the expansion is the diagram series.
- It does not renormalise: the integral is the bare one and the regulator slot subtracts.
- It does not choose a gauge: the photon's quadratic form is not invertible until a gauge is fixed, and the fixing belongs to the propagator article.
- It does not define the measure beyond its constant or fix the fields' normalisation, the propagator residues being conventions.

## Five-Sentence Summary

1. $Z$ is the integral of the exponentiated action with one source per field, and the photon's source is the external current, whose conservation is forced by gauge invariance.
2. Division by $Z[0]$ removes the no-external-point diagrams, the logarithm turns products of clusters into sums, and $W$'s second derivative is the propagator.
3. Each functional derivative brings one factor $2\pi i$, so the Taylor coefficients are the correlators, with $(2n-1)!!$ pairings in the free case and Grassmann degree $4N_f$.
4. The Legendre transform gives the 1PI effective action, $\Gamma^{(2)}W^{(2)}=1$, with $\Gamma_{\mathrm{tree}}=S$ and a one-loop term $(1/4\pi)\mathrm{Tr}\ln S^{(2)}$.
5. The free integral is Gaussian and exact, with signs and determinant powers fixed by the bosonic and fermionic statistics and the photon's gauge fixing.

## One-Sentence Version

One integral of the exponentiated action with one source per field, divided by its vacuum value, logged, and Legendre-transformed, yields every correlator, connected correlator and 1PI correlator in turn, and in the free case it is an exact Gaussian in the two propagators.

## What This Simplification Omits

- The conventions preamble (the metric $\delta_{\imath\jmath}$ with four $+1$, the weight $\varepsilon=(1,-1,-1,-1)$, the measure $\mathrm d^4r_\Phi$ with $1$, $e^{2}=\alpha_u=1/861.023$ and the angle $2\pi S$), the checks list, the summary, the notation table and the further reading.

Kept: the boxed integral and the free Gaussian; the two-source counting, current equation, conservation condition and $Z_0[0]=1$ normalisation; the determinant exponents and the division-versus-logarithm distinction with $W$'s derivatives; the Taylor formula, the order table, the $(2n-1)!!$ pairings, the fourth-order decomposition and the Grassmann truncation; the Legendre relations, $\Gamma^{(2)}W^{(2)}=1$, the tree and one-loop terms and the loop-power argument; the free-case Gaussian, the gauge-fixed photon determinant and the determinant signs.
