# __The Generating Functional: The Source, the Vacuum Subtraction and the Taylor Expansion (simplified)__

----> <a href="../articles_physics/the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The generating functional $Z[\tilde J_{\Phi}]$ is the field integral with an external, non-dynamical source; its derivative is the only definition of a correlator that survives the first interaction; $Z[0]$ is the vacuum's third level, beside the algebraic idempotent and the Fock vector; the division by $Z[0]$ removes exactly the diagrams with a component carrying no external point, while the logarithm removes the products of components — two different removals that the corpus's phrasing conflates.

## The Load-Bearing Ideas

### 1. A source is a probe, not a field

The term $\langle\tilde J_{\Phi},\tilde\Xi\rangle$ is added to the exponent and nothing is added to the measure, so $\tilde J_{\Phi}$ does not fluctuate: it changes the *question*, not the theory. The first derivative of $Z$ is the field's response to a tilt, and that is the only definition of a correlator that does not presuppose the answer — which is why the second rung of the chain is $Z$ and not $G_n$. One derivative brings down $i\frac{2\pi}{h}\tilde\Xi$, so

$$
\theta_{\mathrm{act}}:=\frac{2\pi\,\mathrm{Re}\,S}{h},\qquad
\theta_{\mathrm{src}}:=\frac{2\pi\langle\tilde J_{\Phi},\tilde\Xi\rangle}{h},\qquad
Z[\tilde J_{\Phi}]=\int\mathcal{D}\tilde\Xi\;\exp\big(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\big),
$$

both angles real and both over the same $h$. There is no $\frac{h}{2\pi}$ in any display of the chain.

### 2. $Z[0]$ is the vacuum at its third level

The corpus calls three things *the vacuum*: the minimal idempotent of $\mathbb{B}_{\Psi}$ (the algebra's level), the Fock vector it represents (the promotion's level), and $Z[0]$ (the integral's level). They are one object read at three levels, not three objects. $Z[0]$ is **not one** — setting it to one is a convention that must be declared — and **not zero**: it is the amplitude for the field to return to the vacuum, and it is $\big(\det W_{\mathrm{kinetic}}\big)^{-1/2}$ on the eight real dimensions, the per-mode power $W_{\mathrm{kinetic}}^{-4}$. The configuration that extremises $\Gamma$ is not a fourth level; it is the chart in which the three are written.

### 3. The division removes closed pieces only

$$
G_n(\tilde J_{\Phi};x_1,\dots,x_n)=\Big(-i\frac{h}{2\pi}\Big)^{n}\frac{1}{Z[0]}\,\frac{\delta^{n}Z[\tilde J_{\Phi}]}{\delta\tilde J_{\Phi}(x_1)\cdots\delta\tilde J_{\Phi}(x_n)},
$$

a section of $\tilde\Xi^{\otimes n}$. The sum over diagrams splits into closed pieces and open ones, and the closed ones factor as $Z[0]$; the division is therefore a combinatorial identity, not a normalisation convention. **But it removes only the pieces with no external point.** A diagram in which every component carries at least one leg survives the division and is still disconnected.

### 4. Two symmetry factors, one rule

For a $\frac{\lambda}{4!}\phi^{4}$ vertex: as a closed diagram (figure-eight) the count is $3$ pairings in $4!$, symmetry factor $\frac18$; as a two-point diagram (tadpole on a line) the count is $12$ contractions in $4!$, symmetry factor $\frac12$. The ratio is four, and four is what the marks bring: of the closed diagram's two pairs, either may be cut open, and the two marks sit on the exposed legs in either order. The rule: **a symmetry factor belongs to the diagram with its external points held fixed and labelled**; the external points are not divided by $n!$, the internal lines are divided by their exchanges.

### 5. An exact table, because it can be done

For the one-point theory with $\langle\phi^{2m}\rangle_0=(2m-1)!!/K^{m}$, to first order in $\lambda$:

| quantity | value | reading |
|---|---|---|
| $\langle\phi^{2}\rangle$ | $\frac{1}{K}-\frac{\lambda}{2K^{3}}$ | propagator plus one tadpole, factor $\frac12$ |
| $\langle\phi^{4}\rangle$ | $\frac{3}{K^{2}}-\frac{4\lambda}{K^{4}}$ | full, disconnected included |
| $\langle\phi^{4}\rangle_c$ | $-\frac{\lambda}{K^{4}}$ | one vertex, four legs, factor $1$ |
| $3\langle\phi^{2}\rangle^{2}$ | $\frac{3}{K^{2}}-\frac{3\lambda}{K^{4}}$ | the disconnected product |

and $-\frac{\lambda}{K^{4}}+\frac{3}{K^{2}}-\frac{3\lambda}{K^{4}}=\frac{3}{K^{2}}-\frac{4\lambda}{K^{4}}$. These are already divided by $Z[0]$, and the disconnected piece is still there — the counter-example to reading $Z^{-1}\delta^{n}Z$ as a connected correlator.

### 6. The logarithm is a second, different removal

$$
W[\tilde J_{\Phi}]=-i\frac{h}{2\pi}\log Z[\tilde J_{\Phi}],\qquad Z=\exp\Big(\frac{2\pi i}{h}W\Big),
$$

and $W$'s coefficients are the connected correlators: the division removes components with no external point, the logarithm removes products of components that each have one. On the $3\times3$ instance with $K=\begin{pmatrix}2&0.3&0\\0.3&1.4&0.2\\0&0.2&1.1\end{pmatrix}$ and $J=(0.5,-0.4,0.9)$: $\xi=K^{-1}J=(0.322647,-0.484316,0.906239)$, $W=\frac12J^{\mathsf T}K^{-1}J=0.58533264$, the second derivative of $\log Z$ is $K^{-1}$, and the second derivative of $Z$ over $Z$ is $K^{-1}+\xi\xi^{\mathsf T}$. **At $J=0$ they coincide and the correlator is the propagator; at $J\ne0$ they differ by exactly the disconnected product.** The Legendre identity then gives $W+\Gamma=1.17066529=J^{\mathsf T}\xi$.

### 7. The sector split, with its condition

For the free theory the central kinetic operator factorises everything: $Z_0=Z_-Z_+$, $W=W_-+W_+$, $\Gamma=\Gamma_-+\Gamma_+$. For the interacting theory this holds **exactly when the interaction is a sum of one term per sector**; when the density couples a $\mathbb{B}_{\Phi}$ leg to a $\mathbb{B}_{\Psi}$ leg, only the quadratic part factorises. The fault the corpus is most exposed to is quoting the conclusion without the condition.

## What the Article Does Not Claim

- It does not derive the measure, the Gaussian or the Grassmann source; all three are cited from the articles that own them.
- It does not claim $Z[0]=1$; where that is used it is declared as a convention.
- It does not claim the split is unconditional at the interacting rungs.
- It does not develop $\Gamma$; it hands the object to the effective-action article.
- It does not claim a fourth sense of *vacuum*.

## Five-Sentence Summary

1. The generating functional is the field integral with an external source, and its derivative is the only definition of a correlator that survives interaction.
2. $Z[0]$ is the vacuum's third level — the amplitude, beside the idempotent and the Fock vector — and it is neither one nor zero.
3. The division by $Z[0]$ removes exactly the closed pieces, a combinatorial identity and not a convention.
4. The logarithm removes a second kind of disconnectedness, and the two removals must not be confused: the exact table shows a divided correlator that is not connected.
5. The sector split factorises every functional rung, unconditionally for the quadratic part and conditionally for the interaction.

## One-Sentence Version

The generating functional is the object whose derivatives are the correlators, whose value at zero is the vacuum's third level, and whose division and logarithm perform two different removals — the closed pieces and the disconnected products — that the chain's later rungs presuppose.

## What This Simplification Omits

- The derivation of the source-derivative definition against the naive inverse-operator definition.
- The two-vertex count's arithmetic, and the general symmetry-factor rule at its full length.
- The discussion of the closed-time-path exception, where the doubling is of histories and not of sources.
- The summary-of-notation table and the further reading.
