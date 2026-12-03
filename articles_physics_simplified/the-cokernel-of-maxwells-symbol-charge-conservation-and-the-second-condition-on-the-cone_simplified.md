# __The Cokernel of Maxwell's Symbol: Charge Conservation and the Second Condition on the Cone (simplified)__

----> <a href="../articles_physics/the-cokernel-of-maxwells-symbol-charge-conservation-and-the-second-condition-on-the-cone.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Charge conservation is the cokernel of Maxwell's symbol, and on the light cone it is only half of it: the second member is a selection rule that no conservation law supplies.

$$
\dim\operatorname{coker}L_{2\pi i\tilde\Upsilon_\Phi}=4-\operatorname{rank}L_{2\pi i\tilde\Upsilon_\Phi}
=\begin{cases}1,&\nu_t^{\prime}\ne\nu_\Phi,\\ 2,&\nu_t^{\prime}=\nu_\Phi.\end{cases}
$$

## The Load-Bearing Ideas

### 1. The count

Maxwell's equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ has a pure-vector unknown, so the symbol $L_{2\pi i\tilde\Upsilon_\Phi}$ maps three complex dimensions into four. The cokernel is the fourth dimension's cost: the conditions the equation places on its source. Off the cone, where the symbol is invertible in the algebra, the rank is three and the cokernel is one line. On the cone the wave-number biquaternion is a zero divisor, the rank drops to two, and the cokernel doubles.

### 2. Off the cone, charge conservation is everything

The cokernel is the set of multipliers $M$ with $M\,2\pi i\tilde\Upsilon_\Phi$ central. Off the cone it is the single line spanned by $\tilde\Upsilon_\Phi^{\natural}$, and the functional it defines is

$$
\mathrm{Sc}\bigl(\tilde\Upsilon_\Phi^{\natural}\tilde J_\Phi\bigr)=\vec\nu_\Phi\cdot\vec J-\nu_t^{\prime}c\rho ,
$$

whose vanishing is $\mathrm{div}\,\vec J+c\,\partial\rho/\partial r'_t=0$ in wave-number variables. One condition, and nothing else: the map is a bijection onto its image there, so no amplitude is lost and no freedom appears. The medium factor $Z$ divides out and fixes no condition; it fixes the cone through $c=1/\sqrt{\epsilon\mu}$.

### 3. On the cone, a second member appears

Of the two circular directions $\varepsilon_\pm=(\varepsilon_1\pm i\varepsilon_2)/\sqrt2$ at the direction $\vec u_\Phi$, exactly one is in the cokernel, and it is the one that left-annihilates the symbol, $\varepsilon_L\,2\pi i\tilde\Upsilon_\Phi=0$. The other is the direction the symbol annihilates on the right, $2\pi i\tilde\Upsilon_\Phi\,\varepsilon_R=0$. Both are null and dual, $\mathrm{Sc}(\varepsilon_L\varepsilon_R)=-1$, so the pairing with $\varepsilon_L$ reads the coefficient of $\varepsilon_R$: the condition says the source carries no component along $\varepsilon_R$, the direction the symbol annihilates.

### 4. What the two conditions are

On the cone the two conditions are

$$
\vec u_\Phi\cdot\vec J=c\,\rho
\qquad\text{and}\qquad
\mathrm{Sc}\bigl(\varepsilon_L\tilde J_\Phi\bigr)=0 ,
$$

and the admissible sources are exactly $\tilde J_\Phi=a_\parallel\tilde\Upsilon_\Phi+a_L\varepsilon_L$ with two free complex amplitudes. Charge conservation is necessary and not sufficient: a source that conserves charge but carries a component along $\varepsilon_R$ has no field, and the least-squares defect is exactly that component. Adding $3\varepsilon_R$ to a solvable source leaves the charge condition intact to $10^{-15}$ and produces a defect of exactly $3$.

### 5. The budget

| $\nu_t^{\prime}$ against $\nu_\Phi$ | rank | cokernel | field strengths | conditions on the source |
|---|---|---|---|---|
| off the cone | $3$ | $1$ | $3$ | $1$ (charge conservation) |
| on the cone | $2$ | $2$ | $2$ | $2$ (charge conservation and the selection rule) |

Rank plus cokernel is four everywhere. The amplitude the field loses on the cone is the freedom the second condition removes from the source; the two counts are one count read twice.

## What the Article Does Not Claim

- It is not a second conservation law: the second condition is a linear constraint on the source at one frequency, with no global form.
- It is not Gauss's law, which is a first-class constraint on the field and survives when the redundancy is removed.
- It says nothing about a quantised field: whether a photon state occupies the surviving polarisation belongs to the promotion slot.

## Five-Sentence Summary

1. The cokernel of Maxwell's symbol is the set of conditions the equation places on its source, and its dimension is four minus the rank.
2. Off the cone the rank is three, the cokernel is one line, and its single functional is charge conservation.
3. On the cone the rank is two and the cokernel is two-dimensional; the second member is a circular direction, not a conservation law.
4. The second condition says the current has no component along the circular direction the symbol annihilates.
5. Charge conservation is necessary and, on the cone, not sufficient; the defect is that component, measured exactly.
