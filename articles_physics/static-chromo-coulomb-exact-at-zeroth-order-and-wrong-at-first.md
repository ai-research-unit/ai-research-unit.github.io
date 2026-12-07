# __Static Chromo–Coulomb: Exact at Zeroth Order and Wrong at First__

----> <a href="../articles_physics_simplified/static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The corner.** Corner 3, the composite. Its solutions begin with the static potential, and this article states exactly
what "the solution" means at each order: exact at zeroth order in the coupling, wrong at first.

**The term it exploits.** The static limit of the field equation, with the $f^{abc}$ term dropped and the coupling held
fixed. That equation's solution is $-\tfrac43\alpha_s/r$, and the article's claim is that the solution is exact at
order $\alpha_s^0$ and its first correction is of order $\alpha_s$ – the same size as the tower's first correction.

**The number it prints.** $\alpha_s=0.2672$ for the first-order error, $v^2=0.25$ for the tower's, and the one-loop
potential's coefficient $\tfrac{31}{9}C_A-\tfrac{10}{9}N_f=7$ at three flavours, giving a fifteen per cent correction
per logarithm.

**What it refuses.** It refuses to call the Coulomb solution "the solution". It refuses to order the two expansions,
because their first corrections are the same size. And it refuses the fixed-coupling potential as a first-order
object: the running is part of the first order, not a refinement.

**The answer.**

$$
\boxed{\;V(r)=-\frac{C_F\alpha_s}{r}\left[1+\frac{\alpha_s}{4\pi}\left(\tfrac{31}{9}C_A-\tfrac{10}{9}N_f\right)
\ln\frac{1}{r^2\mu^2}\right],\qquad
\tfrac{31}{9}\cdot3-\tfrac{10}{9}\cdot3=7\;}
$$

**Standing.** $C_F=\tfrac43$, $C_A=3$, $N_f=3$; the bracket's coefficient is $7$ at three flavours; the two first-order
errors are $\alpha_s=0.2672$ and $v^2=0.25$. Colour indices are imported.

## The Solutions

**What "exact at zeroth order" means.** At order $\alpha_s^0$ in the potential's normalization the static equation's
solution is exact: the $f^{abc}$ term contributes nothing because the field is already of order $g_s$, and the loops
contribute nothing because they are of order $\alpha_s$ relative. So the Coulomb shape is the zeroth-order solution
and not an approximation to it.

**What "wrong at first" means.** At first order in $\alpha_s$ two things change the shape: the running of the coupling,
which turns $-C_F\alpha_s/r$ into a $1/r$ with a logarithm, and the $f^{abc}$ term's contribution, which is of the same
order. Together they give the bracket above, with coefficient $7$ at three flavours.

**The correction's size.** $\alpha_s\times7/(4\pi)=0.2672\times0.557=0.149$: fifteen per cent per logarithm. Over the
range from $r=2.47\times10^{18}$ to $2.47\times10^{19}$, $\ln(1/(r^2\mu^2))$ changes by about $2\ln10=4.6$, so the correction changes by
$0.68$ – sixty-eight per cent. The "first correction" is not small over the range of interest.

**The tower's first correction.** The $1/m^2$ operators are a quarter of the Coulomb term in charm. So the two
first-order corrections, one in $\alpha_s$ and one in $v^2$, are $0.27$ and $0.25$: equal to within ten per cent.

**Why that equality is the article's point.** If one expansion's first correction were much smaller than the other's,
one could order them and trust the smaller. They are equal, so the corner's solution has no ordering: both corrections
must be carried, or neither can be trusted.

## The Field Equation

**The equation and its truncation.** The static equation is Gauss's law with the colour charge density. Dropping
$f^{abc}$ linearises it; keeping the coupling fixed removes the running. Both truncations are of order $\alpha_s$ in
their effect on the solution, which is why they are one correction and not two.

**The solution's regime.** The Coulomb solution is valid where $\alpha_s\ln(1/(r\mu))$ is small and where $v^2$ is
small. At $r$ of order the Bohr radius, $2.15\times10^{19}$, both fail together, which is why the corner's "solution" is a
boundary object.

**What the equation yields at first order.** The bracket with coefficient $7$ is the equation's first-order answer, and
its logarithm is the statement that the solution depends on the scale at which the coupling is defined. The
scale-dependence is not an ambiguity: it is the running, and the bracket's $\mu$ cancels against the coupling's.

**What the equation refuses.** It refuses a first-order solution that is a pure $1/r$: the logarithm is unavoidable at
that order, and a pure Coulomb fit at first order is a fit with a systematic of the logarithm's size.

## The Diagram and the Cross Section

**The correction's size at a hadronic radius.** The bracket multiplies the Coulomb term by one plus
$(\alpha_s/4\pi)(\tfrac{31}{9}C_A-\tfrac{10}{9}N_f)\ln(1/(r^2\mu^2))$, and at three flavours the coefficient of the
logarithm is $7$. At $r=2.47\times10^{18}$ and $\mu=6.54\times10^{-20}$ the argument is $3.89$, its
logarithm is $1.36$, and with $\alpha_s/4\pi=0.0213$ the correction is $7\times0.0213\times1.36=0.203$: twenty per cent.

**Where the logarithm changes sign.** At $r=1/\mu$ the logarithm vanishes and the correction is zero by construction;
below that radius it is negative and above it positive, so the first-order potential is larger than the Coulomb one at
long distance and smaller at short. That sign change is the running, and it is why the potential is called exact at
zeroth order: the $1/r$ is right, and the size of the $1/r$ is not.

**What the solutions establish.** A twenty per cent correction at $2.47\times10^{18}$, a zero at $r=1/\mu$, and a coefficient of
$7$. The potential's shape is the corner's, and its normalisation is the loop's, which is the sharpest statement of what
"exact at zeroth order and wrong at first" means.

## The Regulator and the Subtraction

**The scale that cancels.** The $\mu$ in the logarithm is the subtraction point, and it cancels against the matching
coefficient of the Wilson line that defines the potential: the potential is a physical quantity, so the $\mu$'s
dependence must vanish order by order. At first order the cancellation is between the loop's logarithm and the
coefficient's anomalous dimension, and the residual is of second order.

**What the residual is.** The residual $\mu$ dependence is $(\alpha_s/\pi)^2\ln(1/(r^2\mu^2))$, which at $\mu=6.54\times10^{-20}$ is
$1.41\times10^{-3}\times1.36=1.9\times10^{-3}$ — two parts in a thousand, which is the truncation's error and not the
potential's.

**What the subtraction refuses.** A $\mu$-independent first-order answer. The potential is $\mu$-independent only when
the series is summed, and the corner prints the first-order answer with its $\mu$ and its residual, which is the honest
form of a truncated potential.

## The One-Loop Coefficient

**The coefficient's two pieces.** The bracket's coefficient is $\tfrac{31}{9}C_A-\tfrac{10}{9}N_f$, so the gluon's
contribution is $\tfrac{31}{9}\times3=10.33$ and the quark's is $-\tfrac{10}{9}\times3=-3.33$. Their sum is $7$, and the
sum is what the potential's logarithm carries.

**What the two pieces mean.** The gluon's piece is the antiscreening that makes the coupling fall, and it is three
times the quark's in magnitude; the quark's is the screening that makes it rise. At three flavours the gluon wins by
$10.33$ against $3.33$, which is the same competition as $11$ against $2$ in $b_0$, with different coefficients because
the potential's diagram is not the coupling's.

**What the coefficient buys.** A number that says which vacuum polarisation dominates at short distance and by how
much. The article's claim is that the potential's logarithm is the coupling's logarithm with different coefficients,
and $7$ against $9$ is the quantitative form of "different".

## The Particular Cases

**The pure-gauge case.** $N_f=0$, so the coefficient is $\tfrac{31}{9}C_A=\tfrac{31}{3}=10.33$: larger, because the
quark loop's screening is absent.

**The many-flavour case.** $N_f=6$ gives $10.33-6.67=3.67$: the coefficient shrinks as the screening grows. At
$N_f=16$ it would vanish, which is the sign flip of $b_0$ arriving in the potential.

**The heavy-quark case.** $v^2$ small, so the tower's correction is small and the $\alpha_s$ correction dominates. The
case is the one in which the corner has a defensible ordering.

**The light-quark case.** $v^2$ of order one, so neither correction is controlled. The case is the corner's failure at
the light end.

## Checks

1. **The zeroth-order statement.** The $f^{abc}$ term is of order $g_s^3$ against the kept $g_s$, so it is
   $\mathcal O(\alpha_s)$ relative.
2. **The coefficient at three flavours.** $\tfrac{31}{9}\times3-\tfrac{10}{9}\times3=10.33-3.33=7.00$.
3. **The per-logarithm correction.** $7\alpha_s/(4\pi)=7\times0.2672/12.566=0.1488$.
4. **The two first-order errors.** $\alpha_s=0.2672$ against $v^2=0.25$: a ratio $1.07$.
5. **The pure-gauge coefficient.** $\tfrac{31}{9}\times3=10.33$.
6. **The six-flavour coefficient.** $10.33-\tfrac{10}{9}\times6=10.33-6.67=3.67$.

## Summary

The static chromo–Coulomb solution is exact at zeroth order in the coupling: the dropped $f^{abc}$ term and the loops
are both of order $\alpha_s$ relative. At first order the solution acquires a logarithm with coefficient
$7$ at three flavours, a fifteen per cent correction per logarithm and sixty-eight per cent across a decade of radius.

The first $\alpha_s$ correction and the first $v^2$ correction are the same size, $0.27$ and $0.25$, so the corner's
solution cannot be ordered: both must be carried. That equality is the corner's structural fact and the reason its
"solutions" are boundary objects.

The corner refuses to call the Coulomb form "the solution", refuses an ordering of the two expansions, and refuses a
fixed-coupling first order. The running is first order, and the article's bracket is where it shows.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $C_F$, $C_A$ | $\tfrac43$, $3$ |
| $N_f$ | the number of flavours, $3$ |
| $\alpha_s$ | $0.2672$ at $\mu=6.54\times10^{-20}$ |
| $v^2$ | $0.25$, the tower's parameter |
| $\mu$ | the subtraction scale |
| $r$ | the separation |

## Further Reading

- [Colour–Coulomb](../articles_physics/colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower.html). The one-collapse version of this solution.
- [The Factor of Two Survives and the Coefficient Does Not](../articles_physics/the-factor-of-two-survives-and-the-coefficient-does-not.html). The field equation's other coefficient.
- [The One-Loop Coefficient of QCD](../articles_physics/the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.html). The running that enters at first order.
- [The Quark Loop Is the Whole Difference](../articles_physics/the-quark-loop-is-the-whole-difference-what-quenching-removes-from-the-coefficient.html). The \(N_f\) dependence of the coefficient.
- [The Approximations of Quantum Chromodynamics](../articles_internal/approximation-Quantum-Chromodynamics.html). The plan, and corner 3's solutions slot.
