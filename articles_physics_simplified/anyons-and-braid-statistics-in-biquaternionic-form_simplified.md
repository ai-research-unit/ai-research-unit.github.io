# __Anyons and Braid Statistics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/anyons-and-braid-statistics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In two spatial dimensions particle exchange is governed by the braid group $B_n$, not the symmetric group, so the exchange phase $\exp(i\theta_{\mathrm{any}})$ is continuous — $\theta_{\mathrm{any}}=\frac{e\Xi}{2\frac{h}{2\pi}}=2\pi s$ for a flux–charge composite and $\theta_{\mathrm{any}}=\pi\frac{\varrho^{2}}{k}$, $s=\frac{\varrho^{2}}{2k}$ in abelian Chern–Simons theory — and in the framework this phase is a holonomy, while the framework's material/informational dichotomy of integer and half-integer spin does not carry over to it.

**Symbols:** $\sigma_i$ the braid generators; $\theta_{\mathrm{any}}$ the exchange (statistics) angle; $s$ the statistics parameter (rotation phase $\exp(2\pi is)$); $e$ the charge, $\Xi$ the enclosed flux; $\varrho$ the Wilson-loop charge; $k$ the Chern–Simons level; $\mathrm{Lk}$ the linking number; $d$ the Temperley–Lieb parameter; $d_a$ the quantum dimension; $\operatorname{Tr}_R$ the trace in representation $R$; $\mathcal P$ path ordering.

## The Load-Bearing Ideas

### 1. The braid group replaces the symmetric group

For $d\ge3$ the fundamental group of the configuration space is $S_n$, with $\sigma_i^{2}=e$; in two dimensions it is $B_n$, satisfying $\sigma_i\sigma_j=\sigma_j\sigma_i$ for $\lvert i-j\rvert\ge2$ and the braid relation $\sigma_i\sigma_{i+1}\sigma_i=\sigma_{i+1}\sigma_i\sigma_{i+1}$ in place of the Coxeter relation. $S_n=B_n/\langle\sigma_i^{2}=e\rangle$, so the braid group is larger and its representations richer: the one-dimensional $*$-unitary representations are $\sigma_i\mapsto\exp(i\theta_{\mathrm{any}})$ for any real $\theta_{\mathrm{any}}$, because the braid relations involve only products. This has an algebraic explanation: the abelianization is $B_{\mathrm{ab},n}\cong\mathbb Z$, every generator mapping to the same generator, so a one-dimensional representation factors through it and is fixed by a single angle. A permutation-matrix representation of $S_3$ satisfies both relations including $\sigma_i^{2}=I$, while $\sigma_1\mapsto\begin{pmatrix}-t&1\\0&1\end{pmatrix}$, $\sigma_2\mapsto\begin{pmatrix}1&0\\t&-t\end{pmatrix}$ satisfies the braid relation for general $t$ — verified at a real and a complex value — but not $\sigma_i^{2}=I$ except at special $t$: a genuine braid representation. In the framework the braid group is the group of topologically distinct worldline histories, and a representation is the monodromy, i.e. a holonomy.

### 2. The flux–charge composite and the statistics parameter

The simplest anyon is a charge bound to a flux; a full loop gives $\exp(i\theta_{\mathrm{cph}})=\exp(\frac{2\pi ie\Xi}{h})$, and with the coupling absorbed the exchange phase is $\exp(i\theta_{\mathrm{any}})=\exp(\frac{ie\Xi}{2\frac{h}{2\pi}})$, i.e. $\theta_{\mathrm{any}}=\frac{e\Xi}{2\frac{h}{2\pi}}\pmod{2\pi}$, continuous because $e\Xi$ is continuous. The $2+1$-dimensional parameter is not the spin quantum number but the statistics parameter $s$, defined by the rotation phase: a $2\pi$ rotation multiplies the state by $\exp(i\theta_{\mathrm{rot}})$; the exchange phase is the phase of a $\pi$ rotation of the relative coordinate, so $\theta_{\mathrm{any}}=2\pi s\pmod{2\pi}$. In $3+1$ dimensions $s$ is an integer or half-integer, so $\exp(2\pi is)=\pm1$ and the statistics is bosonic or fermionic, reproducing the spin–statistics dichotomy; the framework reads that dichotomy as material sector (integer spin) versus informational sector (half-integer spin), a four-dimensional statement. Read from the loop correlator, exchange traces a half-link: $\exp(2\pi i\frac{\varrho^{2}}{k}\mathrm{Lk}_{\text{single}})=\exp(i\pi\frac{\varrho^{2}}{k})$ with $\mathrm{Lk}_{\text{single}}=\frac12\mathrm{Lk}_{\text{double}}=\frac12$.

### 3. Chern–Simons origin and the semion

The topological term is $S_{\mathrm{CS}}=\frac{k}{4\pi}\int d^{3}r\,\varepsilon_{\imath\jmath\rho}A_\imath\partial_\jmath A_\rho$ with level $k$ and $\varepsilon_{012}=+1$; invariant up to a surface term and metric independent. The two-Wilson-loop correlator is $\langle W_{\varrho_1}(C_1)W_{\varrho_2}(C_2)\rangle=\exp(2\pi i\frac{\varrho_1\varrho_2}{k}\mathrm{Lk}(C_1,C_2))$, so a full loop gives $\theta_{\mathrm{any}}=\pi\frac{\varrho^{2}}{k}$ and $s=\frac{\theta_{\mathrm{any}}}{2\pi}=\frac{\varrho^{2}}{2k}$. For $k=2$ and unit charge the angle is $\pi/2$ and the statistics parameter $\frac14$: the semion, with the statistics of neither boson nor fermion. The linking number was verified by direct evaluation of the Gauss integral for the Hopf link, giving $\mathrm{Lk}=-1.000000000000027$, i.e. $\pm1$ up to orientation: the exponent is the integer the topology assigns, and the braiding phase is topological.

### 4. Non-abelian anyons, fusion, and the quantum dimension

When the group is non-abelian the loops carry a representation label and the exchange is a matrix rather than a phase: $W_R(C)=\operatorname{Tr}_R\mathcal P\exp(i\theta_{\mathrm{cph}})$, and the correlator of two loops in $R_1,R_2$ is the exponential of the linking number times a matrix on $R_1\otimes R_2$. Fusion completes the structure, $a\times b=\sum_c N_{abc}c$ with integer multiplicities, and the state-space dimension grows as a power of the quantum dimension $d_a$ rather than exponentially with an integer base. The $\mathrm{SU}(2)$-type Chern–Simons braid representations factor through the Temperley–Lieb algebra $\mathrm{TL}_n(d)$ with $e_i^{2}=de_i$, $e_ie_{i\pm1}e_i=e_i$, $e_ie_j=e_je_i$ for $\lvert i-j\rvert\ge2$, and $d=2\cos\frac{\pi}{k+2}$; at $k=3$, $d=2\cos(\pi/5)=\frac{1+\sqrt5}{2}$, the golden ratio — verified to machine precision. The Fibonacci anyon has $\tau\times\tau=1+\tau$, so $d_\tau^{2}=1+d_\tau$ and $d_\tau=\frac{1+\sqrt5}{2}$, again the golden ratio, verified by $\frac{1+\sqrt5}{2}^{2}-\frac{1+\sqrt5}{2}-1=0$ to machine precision.

### 5. What carries over and what does not

Three structures carry over unchanged: the braiding phase is a holonomy, so the Wilson-loop machinery applies; the abelian anyon's phase is a central element and the non-abelian one an adjoint-type holonomy on the informational realization; and the fusion multiplicities are multiplicities of the tensor structure. One structure does not carry over: the framework's split into a material sector with integer spin and an informational sector with half-integer spin, with the two possibilities $\exp(2\pi is)=\pm1$, is a four-dimensional classification; the anyon's continuous angle interpolates between the cases and does not respect it. Not supplied: the statistics angle for a given physical system, the group and level describing a given quasiparticle, the quantisation of the level (a consistency condition), and the existence of anyons in any material.

## Five-Sentence Summary

1. In two dimensions exchange is braided, so the one-dimensional representations are continuous phases $\exp(i\theta_{\mathrm{any}})$ fixed by the abelianization $\mathbb Z$.
2. A flux–charge composite gives $\theta_{\mathrm{any}}=\frac{e\Xi}{2\frac{h}{2\pi}}=2\pi s$, with $s$ the statistics parameter, not a spin quantum number.
3. Abelian Chern–Simons theory gives $\theta_{\mathrm{any}}=\pi\frac{\varrho^{2}}{k}$ and $s=\frac{\varrho^{2}}{2k}$, with the semion at $k=2$ having angle $\pi/2$ and $s=\frac14$.
4. Non-abelian anyons give matrix exchanges, fusion multiplicities and a quantum dimension, the Fibonacci case being the golden ratio from $d_\tau^{2}=1+d_\tau$.
5. The braiding phase is a holonomy in the framework, but the integer/half-integer sector dichotomy is four-dimensional and does not apply to it.

## One-Sentence Version

Anyon statistics is a continuous braid holonomy — $\theta_{\mathrm{any}}=2\pi s$ — that the framework hosts as a Wilson-loop trace without inheriting its four-dimensional spin dichotomy.

## What This Simplification Omits

- The introduction's outline; the flux–charge derivation detail; the generalized spin–statistics theorem section; the vacuum-angle comparison; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the braid group with the explicit matrix check; the composite with the statistics parameter; Chern–Simons with the semion and the linking-number verification; non-abelian fusion and the golden-ratio checks; and the supplied/imported ledger.
