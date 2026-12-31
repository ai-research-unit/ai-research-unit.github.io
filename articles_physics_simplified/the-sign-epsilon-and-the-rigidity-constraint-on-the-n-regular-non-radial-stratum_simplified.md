# __The Sign ε and the Rigidity Constraint on the N-Regular Non-Radial Stratum (simplified)__

----> <a href="../articles_physics/the-sign-epsilon-and-the-rigidity-constraint-on-the-n-regular-non-radial-stratum.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** $\varepsilon=\Xi_t/(\varrho e^{i\theta_{\mathrm{pha}}})$ (the scalar part over the modulus of the norm) is a derived complex number and not a branch label, and the Non-Radial stratum is exactly the locus $\varepsilon=\pm1$ — a theorem, not a convention — so on $\Sigma_{10}$ the two frame angles are tied, $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\varepsilon$: the rigidity constraint *defines* the sector rather than following from any equation.

**The potency name.** The stratum is the **scaled unipotent** class: $\tilde Q/Q_t-e_t$ is nilpotent, so a non-zero multiple of the element is $e_t$ plus a nilpotent.

## The Load-Bearing Ideas

### 1. The number, its display, and its zeros

With $\Xi_t=\mathrm{Sc}\,\tilde\Xi$ and $\varrho e^{i\theta_{\mathrm{pha}}}$ the principal square root of the quaternionic norm $N(\tilde\Xi)=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$,

$$
\varepsilon:=\frac{\Xi_t}{\varrho e^{i\theta_{\mathrm{pha}}}}
=\cosh\frac{\theta_{\mathrm{rap}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}-i\,\kappa\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2},\qquad \kappa=\vec u_{\mathrm{b}}\cdot\vec u_{\mathrm r},
$$

using $\vec u_{\mathrm{b}}\vec u_{\mathrm r}=-\kappa+\vec u_{\mathrm{b}}\times\vec u_{\mathrm r}$: the product of the boost's and rotor's vector parts is $is_bs_a(-\kappa+\vec u_{\mathrm{b}}\times\vec u_{\mathrm r})$, whose scalar term is $-i\kappa s_bs_a$ while the cross product contributes nothing to the centre, and the two scalar products give $c_bc_a$; the modulus is central and does not affect the ratio. It is a function of four of the word's eight parameters — the rapidity, the rotor's angle, and the two axes' mutual orientation — so nothing here is chosen, unlike the branch index of the spinor literature. (The letter $\kappa$ replaces an earlier symbol that collided with the speed of light.)

| locus | $\varepsilon$ | $\lvert\varepsilon\rvert$ |
|---|---|---|
| generic | complex | not one |
| $\kappa=0$ | real, $c_bc_a$ | $\lvert c_bc_a\rvert$ |
| $\kappa=0$, $\theta_{\mathrm{rot}}=\pi$ | $0$ | $0$ |
| $\kappa=0$, $c_bc_a=\pm1$ | $\pm1$ | $1$ |

At $\theta_{\mathrm{rot}}=\pi$ the rotor is a pure vector ($c_a=0$) and with orthogonal axes the imaginary term also vanishes, so $\varepsilon=0$ at every rapidity — checked at $\theta_{\mathrm{rap}}=0.5$, $2$ and $5$ with $\theta_{\mathrm{rot}}=\pi$ and $\kappa=0$, where the modulus is $6.3\times10^{-17}$, $9.5\times10^{-17}$ and $3.8\times10^{-16}$ and $B^{2}=+1$ in all three cases. So $\varepsilon$ is not a sign and cannot be one: a quantity that vanishes cannot be a two-valued label; it is a complex coordinate of the word, the values $\pm1$ being a locus inside its range. "The sign $\varepsilon$" is an inherited name, and the article records the mismatch.

### 2. The closed form: the real part sees the modulus, the imaginary part the phase

$$
\frac{B^{2}}{\varrho^{2}e^{2i\theta_{\mathrm{pha}}}}=1-\lvert\varepsilon\rvert^{2}+2i\kappa c_bc_as_bs_a,\qquad \lvert\varepsilon\rvert^{2}=c_b^{2}c_a^{2}+\kappa^{2}s_b^{2}s_a^{2},
$$

where $B^{2}$ is the square of the element's vector part. The product $\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}$ is $\varepsilon e_t+c_bs_a\vec u_{\mathrm r}+is_bc_a\vec u_{\mathrm{b}}+is_bs_a\vec u_{\mathrm{b}}\times\vec u_{\mathrm r}$, so with $\lvert\vec u_{\mathrm{b}}\times\vec u_{\mathrm r}\rvert^{2}=1-\kappa^{2}$ one gets $\vec Q\cdot\vec Q=c_b^{2}s_a^{2}-s_b^{2}c_a^{2}-s_b^{2}s_a^{2}\lvert\vec u_{\mathrm{b}}\times\vec u_{\mathrm r}\rvert^{2}+2i\kappa c_bs_as_bc_a$; the first three terms reduce to $1-c_b^{2}c_a^{2}+\kappa^{2}s_b^{2}s_a^{2}=1-\lvert\varepsilon\rvert^{2}$. Verified with $\vec u_{\mathrm{b}}=\vec e_x$ at all six triples of $(\theta_{\mathrm{rap}},\theta_{\mathrm{rot}},\kappa)$ to every printed digit — two of them $0.004741+0.137403i$ at $(0.971,0.935,0.302)$ and $0.992595+0.005292i$ at $(0.217,3.322,-0.269)$. The sector's condition therefore factors into a condition on the modulus and a condition on the phase, and that factoring separates the two loci.

### 3. The theorem: the sector is $\varepsilon=\pm1$, and it needs both parts

$B^{2}=0$ requires the real and imaginary parts of the above to vanish separately. The imaginary part $2\kappa c_bc_as_bs_a$ vanishes when $\kappa=0$, or $s_a=0$ (i.e. $\theta_{\mathrm{rot}}\in\{0,\pi\}$), or $s_b=0$ (i.e. $\theta_{\mathrm{rap}}=0$). With $\theta_{\mathrm{rot}}\in\{0,\pi\}$ the modulus is $\lvert\varepsilon\rvert=c_b$, so the real part $1-c_b^{2}=-s_b^{2}$ vanishes only at $\theta_{\mathrm{rap}}=0$; with $\theta_{\mathrm{rap}}=0$ the modulus is $\lvert c_a\rvert$, so $1-c_a^{2}=s_a^{2}$ vanishes only at $\theta_{\mathrm{rot}}=0$; those cases meet at $(0,0)$, the scalar line. Hence off the scalar line the imaginary part forces $\kappa=0$, and then the real part is $1-c_b^{2}c_a^{2}$, giving

$$
\text{Theorem. }\tilde\Xi\text{ lies on }\Sigma_{10}\iff\kappa=0\text{ and }c_b^{2}c_a^{2}=1,
$$

and with $\kappa=0$ the number is real and equals $c_bc_a$, so the condition is exactly $\varepsilon=\pm1$; conversely $\varepsilon=\pm1$ forces $\kappa=0$ by the imaginary part. Hence $\Sigma_{10}=\{\tilde\Xi:N\neq0,\ \varepsilon=\pm1\}$: the sector's name and the sign's two values are the same object. At $\theta_{\mathrm{rap}}=\theta_{\mathrm{rot}}=0$ the element is central, the axes are free, and $\varepsilon=1$ for every choice — so the locus contains points with $\kappa\neq0$, all on the scalar line, and the $\kappa=0$ restriction holds off that line, a restriction the article states rather than excludes.

### 4. $\lvert\varepsilon\rvert=1$ is one equation; the sector is two

$\lvert\varepsilon\rvert=1$ is a single real equation, so it selects seven real dimensions, while the sector is six — the level set contains the sector as a codimension-one subset, and the extra dimension is the unit circle's own: on the level set $\varepsilon$ may be any point of the unit circle, and the sector is the two points $\pm1$ where the phase is a multiple of $\pi$. Visibly: at $\theta_{\mathrm{rap}}=2$, $\kappa=\tfrac12$, $\theta_{\mathrm{rot}}=1.935631$,

$$
\lvert\varepsilon\rvert=1.000000,\qquad \frac{B^{2}}{\varrho^{2}e^{2i\theta_{\mathrm{pha}}}}=0.468467+0.847037i,
$$

so the element is on the level set and off the sector by the whole imaginary part (agreeing with the polar article's $0.468+0.847i$ to the digits printed there). $\lvert\varepsilon\rvert=1$ kills the real part of $B^{2}$ and leaves the imaginary part standing; the sector needs both to vanish. A reader who remembers "$\lvert\varepsilon\rvert=1$" for "$\varepsilon=\pm1$" will conflate them.

### 5. The rigidity constraint: what it is and what it leaves free

On the sector,

$$
\cosh\frac{\theta_{\mathrm{rap}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}=\varepsilon,\qquad \varepsilon=\pm1,
$$

so for every rotor angle at most two rapidities and for every rapidity at most two rotor angles: the word's two angles become one, and the rapidity is a function of the rotor's angle. It is equivalent to $B^{2}=0$ with $N\neq0$, which is the sector's definition — so the constraint *defines* the sector and is not a consequence of an equation; a sentence deriving the locking from the field equation would be wrong, because the locking is what Non-Radiality means for the element.

What it leaves free: the scale and the phase are untouched; the boost axis is free; the rotor axis is free up to orthogonality to the boost axis, so two of its components survive; the rotor angle is free and the rapidity is its function. Two conditions removed and no more — exactly the rigidity the sector can afford.

Two branches: $c_a>0$ and $c_a<0$, covering the two halves of the rotor angle's range — with $\theta_{\mathrm{rot}}\in[0,2\pi]$, the branch $[0,\pi)$ and the branch $(\pi,2\pi]$; both reach the same rapidity, and the sign of $\varepsilon$ is the branch's label. The sheets are not related by any symmetry of the algebra the article can exhibit.

At the antipodes ($\theta_{\mathrm{rot}}=\pi$) the cosine of the half angle vanishes while the hyperbolic cosine is at least one, so no rapidity satisfies the identity: the vector part's square is $1-c_b^{2}c_a^{2}=1$ at every rapidity, so the element moves further from the sector as the rapidity grows without bound. The zero of $\varepsilon$ and the failure of the lock are the same locus seen from the two sides — the lock has $\varepsilon$ on its right, and a vanishing right-hand side is no lock at all.

### 6. The defective unit

The sector is the defective unit, and the rigidity constraint is the defect's cost. On $\Sigma_{10}$ the two eigenvalues of left multiplication coincide while the element remains invertible, so the operator has no basis of eigenvectors: the action of $\vec Q$ has square $-B^{2}\mathrm{id}=0$, a nilpotent shift and not a complex structure, and the one-parameter group is a scalar rate times a unipotent translation. No mode basis means no splitting into two propagation directions; a double eigenvalue of nonzero value means a reversible unit; a nilpotent vector part means the rate is all there is. In the word the defect shows up as a tie between the frame angles rather than as an eigenvalue degeneracy. At $(0,0)$ the element is central — a pure rate with no frame at all — the sector's one point where both frames collapse and the two branches meet. The sector is not a set of small elements, not a neighbourhood of the centre, and not a surface of constant density: it is a six-dimensional locus of invertibles, with the constraint as its equation.

### 7. What $\varepsilon$ is not

Not the sign of the energy: in the standard treatment that is the sign of a Hamiltonian eigenvalue and a property of a mode, whereas here the element has no mode decomposition at a point, and the two values are the sector's two sheets, not a particle–antiparticle label. Not conserved: it is a function of the parameters at an event, the rapidity and rotor angle evolve, and so $\varepsilon$ evolves — pinned to $\pm1$ only on the sector, and only because the sector is a locus. Not a sign, as the zeros show. What it is: the scalar part relative to the modulus — the one number in the word that mixes the two frames, and therefore the one that detects a degeneracy of the spectrum.

## What the Article Does Not Claim

- It does not claim $\varepsilon$ is a branch label or a conserved charge; nor that its two values are an energy sign.
- It does not claim the rigidity constraint follows from the field equation: it is the sector's defining identity.
- It does not claim the two sheets are related by a symmetry.
- It does not claim the constraint's fluid consequence (a speed locked to a spin angle), which belongs to another article.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The sign is anatomy of the word, not an addition of the reading. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. $\varepsilon$ is the scalar part over the modulus of the norm, a function of four parameters, complex off the orthogonal locus and vanishing at a rotor angle of $\pi$ with orthogonal axes.
2. Its square relation splits the vector part's square into $1-\lvert\varepsilon\rvert^{2}$ plus an imaginary orientation term, so the sector's condition factors into a modulus condition and a phase condition.
3. The theorem makes the sector exactly $\kappa=0$ with $c_b^{2}c_a^{2}=1$, which is exactly $\varepsilon=\pm1$.
4. $\lvert\varepsilon\rvert=1$ is a seven-dimensional level set containing the six-dimensional sector, the counterexample being $0.468467+0.847037i$ at unit modulus.
5. On the sector the rigidity constraint ties the two angles, defines the locus as the defective unit, leaves scale, phase, axes and rotor angle free, and forbids the antipodal rotor angle at every rapidity.

## One-Sentence Version

In biquaternion form the "sign" $\varepsilon$ is a derived complex coordinate whose two special values $\pm1$ are precisely the Non-Radial stratum, where the constraint $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\pm1$ ties the frame angles because that tie is what degeneracy means.

## What This Simplification Omits

- The introduction's summary of the argument, the proof's step-by-step bookkeeping in full, the section on what follows for the fluid, and the summary, notation and further reading.

Kept: the definition; the display with its derivation; the letter-change remark; the locus table; the three zero checks; the closed form with both verification samples; the theorem with its four-case proof; the level-set versus sector distinction with $0.468467+0.847037i$; the rigidity constraint with what it leaves free, the two branches and the antipodes; the defective-unit description; and the four "what $\varepsilon$ is not" statements.
