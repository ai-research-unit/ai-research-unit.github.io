# __The Symbols in the Running: $g$, $\mu$, $g_0$ and the $4\pi$ (simplified)__

----> <a href="../articles_physics/the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** $\mu\,dg/d\mu=dg/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$ has three parts: $g$ (dimensionless in four dimensions, the whole of the force's strength), $\mu$ (the subtraction point, an energy, not an observable), and $16\pi^{2}=1/(4\pi)^{2}$ per loop from the momentum measure. The left side is a derivative — a rate, odd in $g$ — not a fourth quantity; the literature's name for it is demoted to the closing remark. What is physical is $g(\mu)$ and the bare $g_0$, which does not run at all.

## The Load-Bearing Ideas

### 1. $g$ is a parameter; $g(\mu)$ is a function

The coupling multiplies every vertex through $D_\mu=\partial_\mu-igA^{a}_{\mu}T^{a}$. In four dimensions it is dimensionless, which is why no Standard Model gauge coupling carries a mass. In $d=4-2\epsilon$, with the kinetic term $\frac14F^{2}$, it carries dimension $\epsilon$ — and that $\epsilon$ is what makes it run.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| coupling | value | where |
| --- | --- | --- |
| $g_4$ | $0.854$ | primordial at $M_X$ |
| $g_s$ | $2.43$ | $\mathrm{SU}(3)$ at $3.268\times10^{-20}$ |
| $e$ | $0.303$ | $\mathrm{U}(1)_{\mathrm{em}}$ |

### 2. $\mu$ is not physics

A cross section to all orders is $\mu$-independent; at finite order it is not, and the residual dependence is the truncation error. $\mu$ is also not a scheme: $\overline{\mathrm{MS}}$ and momentum subtraction differ at the same $\mu$.

### 3. The rate: the sign, once

$dg/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$: positive $b_0$ means the coupling falls as the scale rises. Half the literature writes the opposite sign into $b_0$; the corpus uses one convention throughout, so its $b_0$ values — $\frac{34}{3}$, $7$, $-\frac43$, $\frac{19}{6}$, $-\frac{41}{10}$ — are all in it. The rate is odd in $g$ ($g^{3}$ at one loop, $g^{5}$ at two) because only $g^{2}$ enters the action.

### 4. Where $16\pi^{2}$ comes from

A loop carries $\int d^{d}k/(2\pi)^{d}$; the angular and radial measures leave $1/(4\pi)^{2}=1/16\pi^{2}$ behind in every logarithm. So the normalisation of the right-hand side is the statement *one loop*, not a group-theory fact. The lone $4\pi$ appears in two places only: in the loop-expansion parameter $g^{2}/16\pi^{2}$, which is $0.0046$ at $M_X$ and $0.0011$ at $M_P$, and as the strong-coupling boundary $g^{2}\sim4\pi$.

### 5. $g_0$: constant, per force, not measurable

$g_0=\mu^{\epsilon}Z_gg(\mu)$ with $\mu\,dg_0/d\mu=0$. That constancy is what *produces* the running: $g_0$ is the constant, $g(\mu)$ the function, and the derivative above is what $\mu\,dg_0/d\mu=0$ forces on it. Four forces, four bare couplings — $g_{s,0}$, $g_{2,0}$, $g_{1,0}$, $g_{4,0}$ — each with its own $b_0$. "Constant" means constant in $\mu$ only: $g_0$ changes with the scheme and is never measured.

## Five-Sentence Summary

1. $\mu\,dg/d\mu=dg/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$: $g$ is the force's whole parameter, $\mu$ the scale at which it is defined, and the $16\pi^{2}$ is one loop.
2. The derivative is odd in $g$ because only $g^{2}$ enters the action, so a one-loop truncation is one term of an odd series.
3. $1/(4\pi)^{2}$ per loop is the momentum measure's, which is why the coefficient's companion is $16\pi^{2}$ and not $\pi$.
4. $g_0$ is constant in $\mu$, one per force, scheme-dependent, and never measured; its constancy is what makes $g(\mu)$ run, and $g(\mu)$ at a named scale is the one a measurement returns.
5. The slope $b_0/8\pi^{2}=0.1435$ and the expansion parameter $g_4^{2}/16\pi^{2}=0.0046$ are the two numbers a reader needs to check any line in this section.

## One-Sentence Version

Three symbols and a loop factor: a dimensionless strength, a bookkeeping scale, $1/(4\pi)^{2}$ — and an odd derivative joining them, with a bare coupling that never runs underneath.

## What This Simplification Omits

- The derivation of the one-loop form from the counterterm, and the demonstration that $g_0$'s constancy yields the running.
- The check list is folded into the five ideas.

Kept: $g$'s dimensions in $4$ and $4-2\epsilon$; $\mu$ as non-observable and non-scheme; the sign convention with all five $b_0$ values; the origin of $16\pi^{2}$ and of the lone $4\pi$; $g_0$'s three qualifications with the four-force table, and the point that only $g(\mu)$ is measurable.

## A Remark on $\beta$ and $\alpha$

Two symbols of the literature are absent from the body, and neither is a quantity.

$\beta(g)\equiv\mu\,dg/d\mu$ is a name for the derivative. The literature's $\beta(g)=-\frac{g^{3}}{16\pi^{2}}b_0$ is the same line as the body's $dg/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$, and the name is worth having only where the derivative is itself the object of study, as in the corpus's earlier articles. It is not needed to state a running, and it invites the misreading that a theory has a beta function the way it has a mass.

$\alpha\equiv g^{2}/4\pi$ is a rescaling: every equation above has an $\alpha$ twin with the $4\pi$ moved — $dg/d\ln\mu=-b_0g^{3}/16\pi^{2}$ becomes $\mu\,d\alpha/d\mu=-b_0\alpha^{2}/2\pi$ — and the slope $0.1435$ becomes $1.804$. The earlier articles use it out of convention: $g_4^{2}=0.730$ reads as $\alpha_4=0.058$.
