# __The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$: $\kappa$, and Why the Factor Three Is Not Exact (simplified)__

----> <a href="../articles_physics/the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A colour-preserving condensate is not the direction $D$: it is a two-parameter plane whose invariant content is one ratio $\kappa=\ell/q$. The traceless reading is $\kappa=-3$, and the potential does not sit there — $\operatorname{tr}\Xi^{4}$ carries a term linear in the trace, so the traceless vacuum requires the quartic relation $\lambda_{5}=-\lambda_{1}$, which the corpus does not choose. With the corpus's own $\lambda_{5}=0$ the ratio is further from the data, not closer, and the measured value lies outside the branch that has colour.

## The Load-Bearing Ideas

### 1. The plane, and the one number

A vacuum that keeps $\mathrm{SU}(3)_{c}$ exact must commute with the colour algebra. Those matrices are $\mathbb 1$ and $E_{tt}$ and nothing else, so

$$
\Xi=\operatorname{diag}(\ell,q,q,q)=t\,\mathbb 1+v\,D,
\qquad
\kappa=\frac{\ell}{q},\qquad
\tau=\frac{t}{v}=\frac{3+\kappa}{1-\kappa}.
$$

Two real parameters, one after the scale is fixed. The corpus writes $vD$ as though the trace condition chose it; the trace condition is one equation on two parameters and fixes a **line**, which is the direction $\kappa=-3$. Whether the vacuum is on that line is a computation.

### 2. The traces, and the term that decides

On $\Xi=t\mathbb 1+vD$,

$$
\operatorname{tr}\Xi^{4}=4t^{4}+72t^{2}v^{2}-96tv^{3}+84v^{4},
\qquad
\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi=16t^{4}+144t^{2}v^{2}-96tv^{3}.
$$

Both carry $-96tv^{3}$. A term linear in $t$ at nonzero $v$ is a **tadpole for the trace**: it pulls the vacuum off the hyperplane as soon as the condensate forms.

### 3. The evenness correction

$\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ has degree four, one odd factor and one odd factor, so it is **even** under $\Xi\to-\Xi$. All five quartics are even, so $\mathbb Z_{2}$ removes no quartic; it removes the three cubics, which are separately odd. The coefficients surviving the declared symmetry are **seven** — two quadratics and five quartics — and not six.

So $\lambda_{5}=0$ is a declaration with no symmetry behind it.

### 4. Stationarity is not stability

$$
\frac{\partial V}{\partial t}\Big|_{t=0}=-96\,(\lambda_{1}+\lambda_{5})\,v^{3},
$$

so the vacuum is traceless **iff** $\lambda_{5}=-\lambda_{1}$. The condition $\mu_{s}>\mu_{\Xi}/4$ is different in kind: it makes $t=0$ a minimum in the trace direction at fixed $v$, and it says nothing about whether $t=0$ is stationary. The corpus states the first and uses it as the second.

### 5. The shift, and its sign

$$
\tau=\frac{12\lambda_{1}v^{2}}{4\mu_{s}-\mu_{\Xi}},
\qquad
\kappa=-3+\frac{48\lambda_{1}v^{2}}{4\mu_{s}-\mu_{\Xi}},
\qquad
v^{2}=\frac{\mu_{\Xi}}{14\lambda_{1}+24\lambda_{2}} .
$$

Three ways back to $-3$: $\lambda_{5}=-\lambda_{1}$ (exact), $\mu_{s}/\mu_{\Xi}\to\infty$, or $\lambda_{1}\to0$. The corpus's $\lambda_{5}=0$ is none of them. With $\mu_{\Xi}=1$, $\mu_{s}=\tfrac12$, $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$ the exact minimisation gives $\kappa=-3.95$; at $\lambda_{1}=-0.005$ it gives $-3.052$; the tuning $\lambda_{5}=-\lambda_{1}$ returns $-3.000000$.

### 6. The branch, and the data

| measured | value | model |
| --- | --- | --- |
| $m_{e}/m_{d}$ | $0.109$ | $\kappa$ |
| $m_{e}/m_{u}$ | $0.237$ | $\kappa$ |
| $m_{\mu}/m_{s}$ | $1.13$ | $\kappa$ |
| $m_{\tau}/m_{b}$ | $0.425$ | $\kappa$ |

One number for four different measured values: at the traceless point the sector is excluded at the level of pattern.

### 6b. What the data require, and what the vacuum gives

The two ratios are related exactly: with $\ell=t-3v$ and $q=t+v$,

$$
\kappa=\frac{\tau-3}{\tau+1},\qquad \tau=\frac{3+\kappa}{1-\kappa}.
$$

The measured $0.109$ and $0.237$ need $\tau>2.2$: $\tau\in[2.23,2.61]$ for a negative lepton entry and $[3.49,4.24]$ for a positive one — a trace more than twice the traceless part, with $t$ and $v$ of the same sign. The linear form $\kappa=-3+4\tau$ is only the expansion at $\tau=0$ and it is not valid here.

Solving the potential on this slice with the full $16\times16$ Hessian at $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$, $\mu_{\Xi}=1$, $\lambda_{5}=0$ gives two families of minima. The deeper one is trace-suppressed, $\tau\approx-0.94$, $\kappa\approx-57$; the shallower is trace-dominated, $\tau\approx1.6$, $\kappa\approx-0.54$, and it is what moves toward the data. At $\mu_{s}=0.0065\,\mu_{\Xi}$ the shallow one reaches $\kappa=-0.109$ — the measured magnitude with the opposite sign — but it sits $2.1\,\mu_{\Xi}^{2}$ above the deep one and disappears above $\mu_{s}\approx0.03\,\mu_{\Xi}$. It is metastable, not the vacuum.

Allowing $\lambda_{5}\ne0$ moves $\kappa$ up, but boundedness of the quartic form confines $\lambda_{5}$ to $[0,\,0.775]$ at this $(\lambda_{1},\lambda_{2})$, and the best any stable minimum reaches inside that window is $\kappa\approx-2.1$. So

$$
\lvert m_{\ell}/m_{q}\rvert=\lvert\kappa\rvert\ \ge\ 2.1
$$

for every admissible coupling, and $\ge3$ at the corpus's own $\lambda_{5}=0$. The ratio is predicted, and it has the wrong sign and a magnitude at least nineteen times too large. That is a falsification, not a free parameter — and it is stronger than the first draft's "$\kappa\le-3$" and opposite to the second draft's "the ratio is an input", which came from the linearised relation.

### 7. What survives, and the price

The stabiliser $\mathrm{U}(3)$, the nine massless connections, the six heavy, the charges and $B-L=D/3$ are all independent of $\kappa$, because $\mathbb 1$ commutes with the fifteen. The gap is $\ell-q=(\kappa-1)q$, so

$$
M_{X}^{2}=2(\kappa-1)^{2}q^{2},
$$

which is $32q^{2}$ at $\kappa=-3$ and reproduces the corpus. At the measured ratio it falls to $1.6q^{2}$ — a factor of twenty. Combined with the kaon bound $M_{X}\gtrsim8.17\times10^{-15}$ that is not a contradiction but a rescaling of the scale the bound applies to: $v_{C}\gtrsim8.17\times10^{-15}/(\sqrt2\lvert\kappa-1\rvert)$, which is $1.44\times10^{-15}$ at $\kappa=-3$ and $7.22\times10^{-15}$ at the measured ratio. The sector pays a factor of five in $v_{C}$, not a refutation.

### 8. The three routes

$\lambda_{5}=-\lambda_{1}$ is a symmetry statement still to be made. A second condensate is closed, because $N$ copies in $\mathbf{15}\oplus\mathbf1$ span the same two-dimensional plane and give the same $\kappa$. A representation outside $\mathbf{15}\oplus\mathbf1$ is closed by the corpus's own argument, since $\mathbf4\otimes\mathbf4$ contains no singlet and the $\mathbf 6$ can only enter the Majorana contraction the corpus declines.

## Five-Sentence Summary

1. A colour-preserving condensate lives on a two-parameter plane and carries one ratio $\kappa=\ell/q$, with $\kappa=-3$ the traceless direction.
2. $\operatorname{tr}\Xi^{4}$ carries $-96tv^{3}$, a tadpole for the trace, so the traceless point is stationary only for $\lambda_{5}=-\lambda_{1}$ — and the corpus sets $\lambda_{5}=0$.
3. The zero is a declaration, not a symmetry: $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ has degree four and is even, and $\mathbb Z_{2}$ leaves seven coefficients rather than six.
4. With the corpus's zero the ratio is $\kappa=(\tau-3)/(\tau+1)$ at a $\tau<0$, so $\kappa\le-3$; allowing $\lambda_{5}\ne0$ inside its boundedness window lifts it only to $-2.1$.
5. The measured ratios need $\tau>2.2$; a metastable trace-dominated branch reaches the measured magnitude with the opposite sign but lies $2.1\,\mu_{\Xi}^{2}$ above the vacuum, so the prediction fails in sign, and $\lvert m_{\ell}/m_{q}\rvert\ge2.1$ always.

## One-Sentence Version

The factor three is the traceless point of a two-parameter plane, the potential leaves that point unless $\lambda_{5}=-\lambda_{1}$, and with the corpus's own $\lambda_{5}=0$ the ratio moves the wrong way — so the prediction is a declared coefficient's consequence, not the trace mass's.

## What This Simplification Omits

- The commutant computation in full, the table of all eight invariants on the plane, the Möbius algebra of $\kappa$ and $\tau$, the derivative in $t$ term by term, the worked minimisations, the checks list, the notation table and further reading.

Kept: the plane and the one ratio; the invariance table's two decisive rows; the evenness correction and the count seven; stationarity against stability; the shift, its sign and the three routes back to $-3$; the four measured ratios against one predicted number; what survives and the leptoquark price.
