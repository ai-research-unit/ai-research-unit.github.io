# __The Lagrangian and the Schrödinger Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-schrodinger-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** One action, $S=\int \mathrm{d}r'_t\,\mathrm{d}^{3}r\,[\frac{i}{4\pi}(\Xi^{\star}\partial_{r'_t}\Xi-(\partial_{r'_t}\Xi^{\star})\Xi)-\Xi^{\star}(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V)\Xi]$, has the parent's equation $i\,\partial_{r'_t}\Xi=(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V)\Xi$ as its Euler–Lagrange equation, and its two symmetries give two currents: the density and the energy.

**Symbols:** $\Xi$ the complex scalar field, central; $\Xi^{\star}$ its conjugate; $m$ the mass and $V$ the real potential; $\Delta_\Phi$ the spatial Laplacian; $\hbar=1/(2\pi)$; $r'_t=t'$ the material time; $\partial_{r'_t}$ the material-time derivative; $N$ the Noether charge; $E$ the energy; $\alpha$ the phase parameter; $\varepsilon$ the time shift.

## The Load-Bearing Ideas

### 1. The action is real, and each check is one line

The kinetic density $T=\frac{i}{4\pi}(\Xi^{\star}\partial\Xi-(\partial\Xi^{\star})\Xi)=\frac{1}{2\pi}\mathrm{Im}(\Xi^{\star}\partial\Xi)$ is a real number, and the coupling $-\Xi^{\star}(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V)\Xi=\frac{1}{8\pi^{2}m}\lvert\vec\nabla_\Phi\Xi\rvert^{2}+V\lvert\Xi\rvert^{2}$ is a sum of non-negative and real terms after one integration by parts. The pairing is the ordinary one of a complex number with its conjugate, which is the form on which a real operator is self-adjoint. **Nothing here needs a scalar part**, because the scalar part of a central element is the element.

### 2. The variation returns the equation, and the arithmetic is one factor of $2\pi$

Treating $\Xi$ and $\Xi^{\star}$ as independent, varying $\Xi^{\star}$ doubles the kinetic coefficient from $\frac{i}{4\pi}$ to $\frac{i}{2\pi}$ by parts and leaves the potential term, so $\delta S=\int\mathrm{d}r'_t\,\delta\Xi^{\star}(\frac{i}{2\pi}\partial\Xi-(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V)\Xi)$. Multiplying by $2\pi$ and by $-i$ gives the parent's equation. **The coupling in the action is the energy and the equation's operator is $2\pi$ times it**, and that is the one place a sign or a factor can go wrong. Varying $\Xi$ gives the conjugate statement, and one of the two carries the content because the action is real. The kinetic term is antisymmetrised because the symmetric combination has a real part that is a total derivative, $\mathrm{Re}(\Xi^{\star}\partial\Xi)=\frac12\partial\lvert\Xi\rvert^{2}$.

### 3. Two settings, and no transfer between them

In the constant setting the energy is a fixed real number $\epsilon$ and the operator is $2\pi\epsilon$, so the equation is $i\,\partial_{r'_t}\Xi=2\pi\epsilon\,\Xi$, an ordinary differential equation whose solution is the pure phase $\Xi(0)e^{-2\pi i\epsilon r'_t}$. In the operator setting the operator is $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ and the equation is a partial differential equation. No transfer: the conserved energy is a number in the first setting and a density in the second, and a pure phase is not a general solution.

### 4. The root is central because the field is a scalar

Left multiplication by $\tilde Z$ preserves the centre exactly when $\tilde Z$ is central, since the vector part of $\tilde Z\Xi$ is $\Xi\vec Z$; so a scalar equation forces a central root, and the central roots of $-e_t$ are $\pm i$. **The four-requirement ladder of the general case survives as a table, with its last row turned into a premise.**

| requirement | what it needs of the root | what fails without it |
| --- | --- | --- |
| reality of the action | the root anti-Hermitian | the density is not real |
| second writing | the root times the operator anti-Hermitian | the generator writing need not exist |
| unitarity of the flow | the same, for every operator | the norm is not preserved |
| the field is a scalar | the root central | the product leaves the centre |

A root that is not central does not merely fail a requirement: it annihilates the kinetic term, because $\Xi^{\star}\partial\Xi-(\partial\Xi^{\star})\Xi$ is a purely imaginary number and a root with zero scalar part multiplies it to zero. Not claimed: no Dirac bracket is built, and the first-order pair is not claimed to be the whole canonical structure — only one primary constraint per component, second class.

### 5. The two Noether currents, and what is absent

Under $\Xi\mapsto e^{i\alpha}\Xi$ the Lagrangian is invariant because $i$ is central; the charge is $N=\lvert\Xi\rvert^{2}$, and it is the density, because the factor of two of the element-valued writing was the count of the eight real components. Conservation is one line: $\partial N=-2\pi i\Xi^{\star}\epsilon\Xi+2\pi i\Xi^{\star}\epsilon\Xi=0$. Under $r'_t\mapsto r'_t+\varepsilon$ with constant operator the canonical energy is $E=\epsilon\lvert\Xi\rvert^{2}$, the two kinetic pieces cancelling and the potential surviving with its sign flipped; $\partial E=0$ likewise, and the conservation is a statement about the constant setting only. **There is no spin current, and here the reason is stronger than before:** the bilinear that a spin density would be is $\lvert\Xi\rvert^{2}e_t$, a multiple of the identity, so no direction can be read from it. What the principle adds is compactness and the variational reading of why $i$ stands on the derivative; it relabels and predicts nothing new.

## Five-Sentence Summary

1. One real action, whose kinetic term is purely imaginary without its $i$, has the parent's equation as its Euler–Lagrange equation.
2. Its variation doubles the coefficient by parts and then needs one multiplication by $2\pi$, which is the only arithmetic in the article.
3. The constant and operator settings are different equations, with no transfer of statements between them.
4. A scalar field forces a central root before the action is written, and the central roots of $-e_t$ are $\pm i$.
5. The phase rotation gives $N=\lvert\Xi\rvert^{2}$, time translation gives $E=\epsilon\lvert\Xi\rvert^{2}$, and there is no spin current at all.

## One-Sentence Version

The scalar Schrödinger equation follows from one real first-order action whose central $i$ is forced by the field's being a scalar, and whose symmetries yield density and energy but no spin current.

## What This Simplification Omits

- The introduction's boundaries; the by-parts algebra and the boundary term; the conjugate momentum and the constraint; the stress tensor of the operator setting; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the reality checks; the variation with the $2\pi$ bookkeeping; both settings and the no-transfer rule; the centrality of the root with the ladder table; and both currents with the removed factor of two.
