# __The Parton Model and Deep Inelastic Scattering (simplified)__

----> <a href="../articles_physics/the-parton-model-and-deep-inelastic-scattering.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Deep inelastic scattering measures two dimensionless functions of two variables, and the whole of the parton model is the statement that at large $Q^2$ those two functions collapse to functions of one variable, sums of parton densities weighted by charge squared:

$$
F_2(x,Q^2)\longrightarrow\sum_f e_f^2\,x\bigl[q_f(x)+\bar{q}_f(x)\bigr],
$$

with $x$ the momentum fraction, $Q^2=-q^2>0$ the squared four-momentum transfer carried by the exchanged photon, $e_f$ the charge of flavour $f$, and $q_f$, $\bar{q}_f$ the quark and antiquark densities.

The article's standing: everything quantitative in it is standard theory in the corpus's coordinates — standard input, not a framework result — and what it imports is not numbers but *functions*, since the densities are non-perturbative and not computable in perturbation theory.

## The Load-Bearing Ideas

### 1. Two structure functions, and why exactly two

Lorentz invariance and parity fix the hadronic tensor to two structures for an unpolarised target, $W_{\imath\jmath}=-W_1(g_{\imath\jmath}-q_{\imath}q_{\jmath}/q^2)+\frac{W_2}{M^2}(p_{\imath}-q_{\imath}p\cdot q/q^2)(p_{\jmath}-q_{\jmath}p\cdot q/q^2)$, with $M$ the proton mass — because the available vectors are $p$ and $q$, the metric is one more tensor, and the antisymmetric $\epsilon$ is excluded by parity: two structures, two functions, no more.

The dimensionless versions are $F_1=MW_1$ and $F_2=\nu_{\mathrm{str}}W_2$, and the cross section separates them as

$$
\frac{d^2\sigma}{dx\,dQ^2}=\frac{16\pi^3\alpha_u^2}{xQ^4}\Bigl[\Bigl(1-y-\frac{M^2x^2y^2}{Q^2}\Bigr)F_2(x,Q^2)+y^2x\,F_1(x,Q^2)\Bigr],
$$

with $y=p\cdot q/p\cdot k$ — which is why a measurement at one $y$ cannot give both functions, so deep inelastic scattering scans in $y$ as elastic scattering does through Rosenbluth separation.

### 2. Bjorken scaling, and what it is a statement about

In the limit $Q^2\to\infty$ with $x$ fixed, $F_1(x,Q^2)\to F_1(x)$ and $F_2(x,Q^2)\to F_2(x)$ with no residual $Q^2$ dependence: the probe resolves pointlike, non-interacting constituents, since an extended constituent would make $F_2$ fall as the elastic form factor does, and interacting constituents would make the incoherent sum fail.

Measured, scaling holds to within about ten per cent over $2\lesssim Q^2\lesssim3.417\times10^{-57}$, and beyond that the deviation is resolved rather than absent — it grows, but logarithmically.

And scaling is a statement about dimension counting, not dynamics: with pointlike free constituents the only scale is $Q$, so a dimensionless cross section can depend on $Q^2$ only through $Q^2/\mu^2$, and with no other scale there is no ratio to form.

### 3. The model is three assumptions, and the spin relation is a trace

| Assumption | What it says | What it costs |
|---|---|---|
| infinite momentum frame | a frame exists in which the partons are frozen over the collision time | corrections of order $M^2/Q^2$ |
| impulse approximation | the struck parton is free during the hard collision | corrections of order $\alpha_s$ — the scaling violations |
| coherence | partons are incoherent, so probabilities add and amplitudes do not | corrections of order $\alpha_s$, the same ones |

With $f_i(\xi)$ the probability density for parton $i$ to carry fraction $\xi$, the leading-order cross section is $F_2(x)=\sum_ie_i^2xf_i(x)$, and the struck parton's fraction equals $x$ because only a parton with $\xi=x$ can absorb the photon and remain on shell — that delta function is what collapses the convolution, and the collapse is the origin of scaling.

For a massless spin-$\tfrac12$ parton the trace gives a tensor transverse to $q$, $\sum_{\imath}\varepsilon_{\imath}q_{\imath}W^{(0)}_{\imath\jmath}=0$, so there is no longitudinal structure, so $F_L=0$, hence

$$
F_2(x)=2xF_1(x),
$$

the Callan–Gross relation — not an extra assumption about the proton but the Dirac trace of a massless spin-$\tfrac12$ line, holding whenever the struck object is massless, on shell and of spin $\tfrac12$. For a scalar constituent the tensor $(2k+q)_{\imath}(2k+q)_{\jmath}$ has no transverse part at all, $W_1=0$, so the relation fails utterly — which is why Callan–Gross is a spin measurement.

The ratio $R=\sigma_L/\sigma_T=\bigl[F_2(1+4M^2x^2/Q^2)-2xF_1\bigr]/2xF_1$ is the size of the violation, with the kinematic $4M^2x^2/Q^2$ the target-mass correction; it is not zero but about $0.18$ at $Q^2\sim8.649\times10^{-58}$, roughly flat in $x$ up to $x\approx0.5$, rising beyond where higher-twist terms take over, and falling at fixed $x$ as $Q^2$ rises — the direction an $\alpha_s$ origin predicts. Its two sources are of different kinds: an order-$\alpha_s$ term from the longitudinal part of the photon's $g\to q\bar q$ splitting, proportional to the gluon density, and a target-mass term.

### 4. Densities and the three sum rules, of which one fails

A density is defined at a scale: a density without a $Q^2$ is not a density. Each flavour's $q_f(x)dx$ is the number of quarks of that flavour carrying fraction between $x$ and $x+dx$; the densities are not predicted but parameterised at a low scale — typically $x_{a}(1-x)^b(1+\sqrt{x})$ with a normalisation — fitted to several thousand data points, then evolved.

The valence distributions peak around $x\approx0.15$ at $Q^2$ of a few times $6.663\times10^{-59}$, falling at $x\to1$ because a single quark cannot carry all the momentum without the others being absent, and at $x\to0$ for its own reason.

Of the three sum rules, two hold and one fails: the momentum sum rule $\int_0^1x\bigl[\sum_f(q_f+\bar q_f)+g\bigr]dx=1$ is imposed on the fit rather than tested by it, and it is what fixes the gluon's normalisation; the baryon-number rules $\int_0^1(u-\bar u)dx=2$ and $\int_0^1(d-\bar d)dx=1$ hold to the accuracy of the fit; and the Gottfried rule $\int_0^1\frac{dx}{x}(F_2^p-F_{2,n})=\frac13$ fails, measuring $S_G=0.235\pm0.026$.

The failure is a measurement, not a defect: since the naive relation is $\frac13+\frac23\int_0^1(\bar u-\bar d)dx$, the datum gives $\int_0^1(\bar u-\bar d)dx=\frac32(S_G-\frac13)=-0.147\pm0.039$ — an excess of $\bar d$ over $\bar u$ of about $0.147$, which is what pion-cloud models predict, since the proton can emit a $\pi_+$ (giving $\bar d$) more readily than a $\pi_-$. What fails is the assumption that the sea is flavour-symmetric, and the article states the failure because a list of confirmed predictions is not evidence.

### 5. Scaling violations are the running coupling, with computable exponents

At leading order the non-singlet density evolves by the DGLAP equation $\partial q/\partial\ln Q^2=\frac{\alpha_s}{2\pi}\int_x^1\frac{dz}{z}P_{qq}(z)q(x/z,Q^2)$ with $P_{qq}(z)=C_F\bigl(\frac{1+z^2}{1-z}\bigr)_+$ and $C_F=\frac43$ — the statement that a quark which carried $x/z$ is found at $x$ after radiating a gluon taking $1-z$, with the plus prescription making the radiation a loss.

The moments $q_n=\int_0^1x^{n-1}q\,dx$ obey an ordinary differential equation with $A_n=C_F\bigl[\frac32-\frac1n-\frac1{n+1}-2\sum_{j=1}^{n-1}\frac1j\bigr]$, an elementary integral checked against direct quadrature with four million points to within $5\times10^{-6}$ for $n=1,\dots,7$; and $A_1=0$ exactly, because $\frac32-1-\frac12-0=0$, which is quark-number conservation — the plus prescription was built to conserve it.

The solution is $q_n(Q^2)=q_n(Q_0^2)[\alpha_s(Q^2)/\alpha_s(Q_0^2)]^{d_n}$ with $d_n=-A_n/b_0$, so the violation is not a new effect with a new parameter but $\alpha_s$ appearing in a power that the splitting function computes:

| $n$ | $A_n$ | $d_n$ | change, $2\to3.417\times10^{-57}$ | change, $2\to1.708\times10^{-56}$ |
|---|---|---|---|---|
| $1$ | $0$ | $0$ | $0.0\%$ | $0.0\%$ |
| $2$ | $-1.7778$ | $0.2133$ | $-12.0\%$ | $-16.9\%$ |
| $3$ | $-2.7778$ | $0.3333$ | $-18.0\%$ | $-25.2\%$ |
| $4$ | $-3.4889$ | $0.4187$ | $-22.1\%$ | $-30.5\%$ |

Two exponents are exact rationals, $d_2=\frac{16}{75}$ and $d_3=\frac13$, from $A_2=-\frac{16}{9}$, $A_3=-\frac{25}{9}$ and $b_0=\frac{25}{3}$ at four flavours with $N_f=4$ held fixed. Every moment falls and the higher moments fall faster, so the large-$x$ region is being depleted and the small-$x$ region filled — while the measured $F_2$ itself *rises* at small $x$, which is not in the table because the table is the non-singlet sector and the full evolution mixes the quark singlet with the gluon.

### 6. One sum rule measures the coupling, and factorisation states what is computed

Gross–Llewellyn Smith, for neutrino and antineutrino scattering on an isoscalar target, predicts to all orders $\int_0^1F_{3,\jmath N}(x,Q^2)dx=3\bigl[1-\frac{\alpha_s}{\pi}-c_2(\frac{\alpha_s}{\pi})^2-\cdots\bigr]$, the leading correction fixed and computable.

With $\alpha_s=0.28$ at $Q^2=5.125\times10^{-58}$ (that is $Q=5.653\times10^{-20}$, not $9.803\times10^{-20}$) the one-loop value is $3(1-0.0891)=2.733$ against a measured $2.50\pm0.08$, a gap of $0.23$ — the one-loop term itself being $3\times0.0891=0.274$, covering fifty-four per cent of the distance from $3$. The known two-loop coefficient $c_2=\frac{55}{12}-\frac13N_f=3.25$ at four flavours gives $3(1-0.0891-3.25\times0.00794)=2.66$, a further sixteen per cent, leaving $0.16$; closing the gap would need $c_2\approx9.8$, three times the calculated value, so the residual is not a coefficient deficiency — it is the target-mass and higher-twist corrections of order $M^2/Q^2$ and $\Lambda_{\mathrm{QCD}}^2/Q^2$, which are not small at those scales. What makes it the cleanest determination is that the first moment is protected against the densities: whatever they are, their integral is fixed by the valence count.

Factorisation, stated and not proved: $F_2(x,Q^2)=\sum_iC_i(x,Q^2/\mu_F^2,\alpha_s(\mu_R))\otimes f_i(x,\mu_F^2)$, a convolution of a hard coefficient computable in perturbation theory with a density that is not, the dependence on $\mu_R$ (where $\alpha_s$ is evaluated) and $\mu_F$ (where the density is defined) cancelling order by order. The densities are scheme-dependent objects, like $\Lambda$, for the same reason: they are defined by a subtraction, not by a measurement. And factorisation does not say the densities exist as probability densities frame-independently — that reading is the parton model's extra assumption, valid at leading order in the infinite-momentum frame.

## Five-Sentence Summary

1. Deep inelastic scattering separates two structure functions, and at large $Q^2$ they collapse to functions of one variable that are sums of parton densities weighted by charge squared.
2. Bjorken scaling holds to about ten per cent over $2\lesssim Q^2\lesssim3.417\times10^{-57}$ and then deviates logarithmically, and it is a dimension-counting statement about pointlike free constituents.
3. The Callan–Gross relation $F_2=2xF_1$ is the Dirac trace of a massless on-shell spin-$\tfrac12$ line, its violation measured by $R\approx0.18$ at $Q^2\sim8.649\times10^{-58}$.
4. The momentum and baryon-number sum rules hold while Gottfried fails at $0.235\pm0.026$, measuring $\bar d-\bar u\approx-0.147$, and the scaling violations are $\alpha_s$ in a power $d_n=-A_n/b_0$ fixed by the splitting function.
5. The Gross–Llewellyn Smith sum rule turns data into $\alpha_s$ with no density uncertainty, and factorisation separates the computable coefficient from the fitted density without making the density a frame-independent probability.

## One-Sentence Version

The parton model reduces two structure functions at large $Q^2$ to one-variable sums of charge-weighted densities, with Callan–Gross as a spin trace, sum rules that mostly hold, and logarithmic scaling violations that are nothing but the running coupling in computable powers.

## What This Simplification Omits

- The introduction's ordering, the lepton-tensor contraction in detail, the $F_3$ remark, the argument for why the gluon is invisible at leading order and the three routes to it, the full DGLAP derivation, the singlet mixing, the discussion of what the framework supplies, the summary, the notation table and the further reading.

Kept: the claim with the scaling formula and every symbol; the article's standing and its import of functions; the two-structure tensor and its counting reason; $F_1=MW_1$, $F_2=\nu_{\mathrm{str}}W_2$ and the cross-section formula with the $y$-scan remark; the scaling statement, the ten-per-cent range with both bounds, and the dimension-counting argument; the three-assumption table; the leading-order convolution and the delta-function collapse; the transversality of the partonic tensor, $F_L=0$, Callan–Gross, the scalar contrast, and $R$'s formula and measurements; the scale-dependence of a density, the parameterisation, the peak at $x\approx0.15$; all three sum rules with the Gottfried datum and the $\bar d-\bar u$ extraction with its sign and error; the DGLAP equation with $C_F=\frac43$; $A_n$ and its quadrature check to $5\times10^{-6}$; $A_1=0$ and its meaning; the moments table in full with $d_2=\frac{16}{75}$ and $d_3=\frac13$; the small-$x$ rise caveat; GLS with $\alpha_s=0.28$, $2.733$ against $2.50\pm0.08$, $0.23$, fifty-four per cent, $c_2=3.25$, $2.66$, and the $c_2\approx9.8$ argument; and factorisation with both scales, the scheme dependence and the non-claim about probability densities.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the collision, and the projection read is the momentum fraction.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
