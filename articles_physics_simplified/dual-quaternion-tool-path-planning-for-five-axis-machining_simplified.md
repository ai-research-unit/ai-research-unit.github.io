# __Dual-Quaternion Tool Path Planning for Five-Axis Machining (simplified)__

----> <a href="../articles_physics/dual-quaternion-tool-path-planning-for-five-axis-machining.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A five-axis machine pose is one unit dual quaternion $q=q_0+\varepsilon q_1$ with $q_1=\frac12(0,t)q_0$; ScLERP $=A(A^*B)^w$ is the exact constant-speed screw interpolation while DLB $=\operatorname{norm}((1-w)A+wB)$ is not; the machine's joint limits, collisions and singularity are inequalities of the joint space that no algebra removes; the guard is $q_0\neq0$.

**Symbols:** $q=q_0+\varepsilon q_1$ the unit dual quaternion ($q_0$ rotation, $q_1=\frac12(0,t)q_0$); $A,B$ the end poses of a segment; $w\in[0,1]$ the parameter; $\theta,\digamma_{\mathrm{ax}},\vec u_{\mathrm{ax}}$ the screw angle, axial translation and axis; $\Phi$, $q_j$ the kinematic map and joint coordinates; $\xi_i$ the joint screw axes.

## The Load-Bearing Ideas

### 1. The pose and the two interpolations

DLB $=\operatorname{norm}((1-w)A+wB)$; ScLERP $=A(A^*B)^w$, the screw with angle $w\theta$ and translation $w\digamma_{\mathrm{ax}}$.

### 2. The DLB error

$\theta_{\text{DLB}}(w)=2\arctan\frac{w\sin(\theta/2)}{1-w+w\cos(\theta/2)}$: angular speed $\propto 1/(1-w+w\cos(\theta/2))$, smallest at $w=0$, largest at $w=1$; translation not proportional to $w$.

Worked screw: $B$ a $90^\circ$ rotation about $z$ with translation $\digamma_{\mathrm{ax}}=0.5$ along $z$, $A$ the identity:

| $w$ | DLB angle | ScLERP angle | DLB translation | ScLERP translation |
|---|---|---|---|---|
| $0.25$ | $21.598^\circ$ | $22.5^\circ$ | $0.10958$ | $0.125$ |
| $0.50$ | $45.000^\circ$ | $45^\circ$ | $0.25000$ | $0.25$ |
| $0.75$ | $68.402^\circ$ | $67.5^\circ$ | $0.39042$ | $0.375$ |

Quarter-point errors: $0.902^\circ$ and $0.01542$ ($3.1\%$ of the translation); zero at the midpoint; with $\digamma_{\mathrm{ax}}=1$ the translation error doubles to $0.03085$ and the angle error is unchanged.

### 3. The kinematic map

$\Phi(q_j)=\prod_{i=1}^{5}\exp(\xi_i q_{j,i})$; the inverse has two branches (the swivel) and a singularity where the two rotary axes align, where $d\Phi^{-1}$ is unbounded. Joint limits $q_j^{\min}\le q_j\le q_j^{\max}$, collision clearance, rate limits and singularity avoidance are **inequalities in joint space; no algebra removes them**.

### 4. The guard

$q$ is invertible iff $q_0\neq0$ (the pure dual elements $\varepsilon d$ are the zero divisors); the DLB normalisation divides by the dual square root of $\langle q\rangle=a+\varepsilon b$ with $a=\langle q_0\rangle>0$; for a pure translation ($\theta=0$) the power is $1+\varepsilon w q_1$ and the screw formula degenerates.

### 5. The arithmetic

Dual-quaternion product: three quaternion products $=48$ real multiplications, $36$ additions; affine $3\times4$ matrix product: $27+9=36$ real multiplications, $27$ additions. **Composition: the matrix is cheaper ($36$ against $48$); interpolation: the dual quaternion is cheaper and exact.** Inverse: $16$ multiplications plus the norm against $27$ plus a transpose.

## What the Article Does Not Claim

It does not claim the dual quaternion enforces the joint limits (it has no joint coordinates) nor removes the singularity ($d\Phi$ loses rank). It is not cheaper than the affine matrix for composition. It does not make DLB an exact motion. It does not claim ScLERP is the machine's own motion: the machine interpolates in joint space.

## Five-Sentence Summary

1. A pose is $q=q_0+\varepsilon q_1$ with $q_1=\frac12(0,t)q_0$, and the interpolations are DLB and ScLERP $=A(A^*B)^w$.
2. DLB's angle is $2\arctan\frac{w\sin(\theta/2)}{1-w+w\cos(\theta/2)}$: non-uniform speed, translation not proportional to $w$.
3. For the $90^\circ$ screw with $\digamma_{\mathrm{ax}}=0.5$, the quarter-point errors are $0.902^\circ$ and $0.01542$ and vanish at the midpoint.
4. The kinematic map's singularity and the joint limits are machine constraints in joint space, not algebra.
5. Composition costs $48$ real multiplications against $36$ for the affine matrix, and the guard is $q_0\neq0$ with $a=\langle q_0\rangle>0$ for the dual normalisation.

## One-Sentence Version

ScLERP is the constant-speed dual-quaternion interpolation, DLB errs by $0.902^\circ$ and $0.0154$ at the quarter points of the worked screw, the machine's constraints are joint-space inequalities no algebra removes, and the guard is $q_0\neq0$.

## What This Simplification Omits

- The proofs of the DLB angle formula and of the kinematic inverse's derivative; the notation table; the further reading; the distinction from the robotics and graphics articles.

Kept: the claim; the symbols; both interpolations; the table with every number; the singularity; the guard; the arithmetic comparison.
