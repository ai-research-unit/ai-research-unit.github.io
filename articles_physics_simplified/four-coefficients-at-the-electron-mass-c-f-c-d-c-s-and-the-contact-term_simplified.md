# __Four Coefficients at the Electron Mass: $c_F$, $c_D$, $c_S$ and the Contact Term__ (simplified)

----> <a href="../articles_physics/four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At order $1/m$ the two-component theory has four coefficients — $c_F$ for the magnetic term, $c_D$ for the Darwin term, $c_S$ for the spin–orbit term and the contact term — with $c_F=1+\alpha_u$ and the expansion's remainder at $(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$. The corner's content is this table, and only $c_F$'s one-loop value is a measured quantity.

$$
\boxed{\;
\mathcal L_{\mathrm{NR}}=\psi^{\dagger}\Bigl[iD_0+\frac{\mathbf D^{2}}{2m}
+c_F\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B
+c_D\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E
+c_S\frac{e}{8m^{2}}\boldsymbol\sigma\cdot(\mathbf D\times\mathbf E-\mathbf E\times\mathbf D)\Bigr]\psi
+\mathcal L_{\mathrm{contact}},
\quad c_F=1+\alpha_u,\quad g-2=2(c_F-1)=2\alpha_u
\;}
$$

## The Load-Bearing Ideas

### 1. The table

| coefficient | operator | tree | one loop | isolated by |
|---|---|---|---|---|
| $c_F$ | $\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B$ | $1$ | $1+\alpha_u$ | $a_e$ |
| $c_D$ | $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$ | $1$ | $1+\mathcal O(2\pi\alpha_u\ln(m_e/\mu))$ | the Lamb shift, mixed |
| $c_S$ | $\frac{e}{8m^{2}}\boldsymbol\sigma\cdot(\mathbf D\times\mathbf E-\mathbf E\times\mathbf D)$ | $1$ | $1+\mathcal O(2\pi\alpha_u\ln(m_e/\mu))$ | the fine structure, mixed |
| contact | $\frac{1}{m^{2}}(\psi^{\dagger}\psi)^{2}$ and spin partners | $0$ | $\mathcal O(2\pi\alpha_u/m^{2})$ | low-energy scattering |

Four and not fewer: the kinetic term is fixed, the three coefficients multiply three independent operators, and no non-relativistic symmetry relates them. The contact is the only entry with no tree value.

### 2. The tree values are exact consequences of the reduction

Foldy–Wouthuysen gives $c_F=c_D=c_S=1$ exactly. The Dirac density has one magnetic moment ($g=2$), one Darwin term and one spin–orbit term, and the reduction reproduces all three with unit coefficient. The contact is absent at tree level because the Dirac density has no four-fermion operator.

### 3. The one-loop values come from matching

The two-component theory is matched to the four-component one at $\mu=m_e$. The magnetic coefficient is the measured one: with $\boldsymbol\sigma$ carrying no factor of one half, $c_F$ is $g/2$, so $c_F-1=a_e=\alpha_u$ and $g-2=2(c_F-1)=2\alpha_u$. A shorthand writes $c_F=1+2\alpha_u$; that is $g$'s expansion written into $c_F$'s slot, and the factor of two in $g=2c_F$ is the whole difference. The Darwin and spin–orbit coefficients carry $\mathcal O(2\pi\alpha_u\ln(m_e/\mu))$ plus scheme-dependent constants: the logarithms are physical, the constants are not.

### 4. Only one coefficient is an observable

$a_e$ is measured to a few parts in $10^{10}$ and isolates $c_F$ in a Penning trap, where no other term of the table contributes at the same order to the spin frequency. The Lamb shift mixes $c_D$ with the loop's atomic effect, the fine structure mixes $c_S$ with $p^{4}$, and the contact mixes with the wavefunction at the origin. Each is a combination, and the article says so.

### 5. The remainder is one number for all four

The truncation at $1/m^{3}$ leaves $(v)^{2}\sim(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$ relative to the leading binding. No coefficient is known better than that, because the corner's error is the expansion's and not any single entry's. Improving one coefficient without improving the order is not a possible move inside the corner.

### 6. What each coefficient does to a solution

$c_F$ shifts the Zeeman and hyperfine splittings; $c_D$ shifts the $s$-states only, because $\nabla\!\cdot\!\mathbf E$ is concentrated at the origin for a point Coulomb source; $c_S$ shifts the spin–orbit splitting; the contact shifts $s$-wave scattering lengths. Four coefficients, four distinct patterns, four ways to test the corner — and no way to test one without the others' contributions being known.

### 7. The chain and the scheme

Exact density, split, elimination, four coefficients at $\mu=m_e$, observables: the third link is the only one that truncates, and every later link inherits its $(2\pi Z\alpha_u)^{2}$ error. The matching's divergences cancel between the two theories, so no counterterm enters the two-component theory; $c_D$ and $c_S$ carry scheme-dependent constants while their logarithms are physical, and $c_F$ alone has vanishing anomalous dimension, so $a_e$ is scale-independent.

### 8. The one coefficient that a second experiment can check

$c_F$ has vanishing anomalous dimension because the magnetic operator flips chirality and the massless loop cannot generate it. Its value is therefore the same at every scale, which is why $a_e$ measured in a trap and $a_e$ inferred from a bound state must agree without any scheme's help. The other three coefficients run, and their constants are scheme-dependent.

## The Numbers

| coefficient | tree | one loop | measured as |
|---|---|---|---|
| $c_F$ | $1$ | $1+\alpha_u$ | $a_e$ in a trap |
| $c_D$ | $1$ | $1+\mathcal O(2\pi\alpha_u\ln)$ | Lamb shift, mixed |
| $c_S$ | $1$ | $1+\mathcal O(2\pi\alpha_u\ln)$ | fine structure, mixed |
| contact | $0$ | $\sim e^{2}/m_e^{2}$ | $s$-wave scattering |

## What the Article Does Not Claim

- It does not derive the reduction; *The Lagrangian and the Pauli Equation* does.
- It does not compute the Lamb shift or the fine structure; those are the applications' articles.
- It does not claim the Darwin and spin–orbit constants are separately measured; only combinations are.
- It does not claim a smaller error than $(2\pi Z\alpha_u)^{2}$ for any coefficient.

## Five-Sentence Summary

1. The non-relativistic corner's content is a two-component spinor plus four coefficients.
2. Three multiply operators the Dirac reduction supplies with unit coefficient; the fourth is generated by matching and has no tree value.
3. $c_F=1+\alpha_u$ is the one coefficient whose one-loop value is a measured number: $c_F-1$ is $a_e$ itself.
4. $c_D$ and $c_S$ carry physical logarithms and scheme-dependent constants, and are extracted only in combinations.
5. The remainder is $(2\pi Z\alpha_u)^{2}=5.3\times10^{-5}$ for all four, because it is the expansion's error.

## One-Sentence Version

The non-relativistic corner is four numbers on a two-component field — $c_F=1+\alpha_u$, $c_D$, $c_S$ and a contact term — each fixed by matching at the electron mass and all limited by the same $(2\pi Z\alpha_u)^{2}$ truncation.

## What This Simplification Omits

- The conventions preamble, the admissibility argument for the four structures, the field equation's display, the four applications, the fifteen-item checks list, the notation table and the further reading.

Kept: the four-row table with tree, one-loop and measurement columns; the exactness of the tree values; the matching origin and the scheme dependence; the isolation argument for $c_F$; the single remainder; what each coefficient does to a solution.
