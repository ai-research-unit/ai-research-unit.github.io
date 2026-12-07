# __The Darwin Lagrangian: The Exact $(v/c)^{2}$ Current–Current Term and Its $(Z\alpha)^2$ Error__

----> <a href="../articles_physics/the-darwin-lagrangian-the-exact-inverse-c-squared-current-current-term-and-its-z-alpha-squared-error.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $(v/c)^{2}$ current–current term is exact at its order — its coefficient is fixed by the charge and current densities with no freedom — and its error is $(Z\alpha)^{2}=5.3\times10^{-5}$ relative to itself, the size of the omitted $(v/c)^{4}$ terms.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$$
\boxed{\;
L_{\mathrm{int}}=\frac{e^{2}}{8\pi}\frac{\mathbf v_1\cdot\mathbf v_2+(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)}{r},
\qquad
\frac{\delta L_{\mathrm{int}}}{L_{\mathrm{int}}}\sim\Bigl(\frac{v}{c}\Bigr)^{2}=(Z\alpha)^{2}
\;}
$$

## The Load-Bearing Ideas

### 1. What "exact at its order" means

At order $(v/c)^{2}$ the coefficient is fixed by the charge and current densities: no undetermined constant, no counterterm, no loop. The claim is not that the term is the whole interaction; it is that the term's coefficient at its order is not approximate. That distinguishes it from the corner's other coefficients, which are matching parameters.

### 2. The term's two pieces, and why their weight is fixed

$$
L_{\mathrm{int}}=\frac{e^{2}}{8\pi\,r}\Bigl[\underbrace{\mathbf v_1\cdot\mathbf v_2}_{\text{transverse}}
+\underbrace{(\mathbf v_1\cdot\vec u_r)(\mathbf v_2\cdot\vec u_r)}_{\text{longitudinal}}\Bigr].
$$

The transverse and longitudinal pieces come from the same vector potential, and the longitudinal weight is fixed by the continuity equation that the Coulomb correction also satisfies. Galilean invariance at order $(v/c)^{2}$ fixes the $1:1$ weight a second time: any other weight would break it. Two independent arguments, one coefficient.

### 3. The force and the Hamiltonian

$$
m_a\mathbf a_a=\sum_{b\neq a}\Bigl[-\frac{e^{2}}{4\pi}\frac{\vec u_{r,ab}}{r_{ab}^{2}}
+\frac{e^{2}}{8\pi}\frac{\mathrm d}{\mathrm dt}\frac{\mathbf v_a+\mathbf v_b-(\mathbf v_a\cdot\vec u_r)\vec u_r}{r_{ab}}\Bigr].
$$

The Darwin force is velocity-dependent and acceleration-dependent through the time derivative, which is why the interaction is a Lagrangian and not a potential. The Legendre transform gives the Hamiltonian whose quantum transcription is the hydrogen Hamiltonian's $(v/c)^{2}$ part.

### 4. The error

The omitted $(v/c)^{4}$ terms are smaller by $(v/c)^{2}=(Z\alpha)^{2}=5.3\times10^{-5}$ relative to the Darwin term. In the spectrum that is $(Z\alpha)^{4}=2.8\times10^{-9}$ of $m_e$, $4.7381\times10^{-32}$: the fine structure's order, and the composite corner's series remainder.

### 5. The name trap

The "Darwin term" of the hydrogen Hamiltonian is $\frac{e}{8m^{2}}\nabla\!\cdot\!\mathbf E$, a contact interaction at the origin from the single-particle reduction. The "Darwin Lagrangian" is the $(v/c)^{2}$ two-body interaction. They share a name and are different objects, one being the two-body interaction's $(v/c)^{2}$ term and the other the single-particle reduction's $1/m^{2}$ term; they meet at the contact piece of the two-body term, $\frac{e^{2}}{8m^{2}}\delta^{3}(\mathbf r_{12})$, which is the same coefficient read in the two settings and the piece the spectrum sees as a shift of $s$-states alone.

### 6. No subtraction

The term is finite and classical: no loop, no pole, no matching constant. Its only error is the truncation of the $v/c$ series, and the check that it is right is that the quantum reduction's $1/m^{2}$ terms reproduce it with unit coefficient at this order.

## The Term at a Glance

| item | content |
|---|---|
| order | $(v/c)^{2}$ |
| pieces | $\mathbf v_1\cdot\mathbf v_2$ and a radial part |
| weight | $1:1$, transverse and longitudinal |
| spectrum's error | $(Z\alpha)^{4}m_e=2.8\times10^{-9}$ |
| spin | absent: a classical two-body Lagrangian has none |

### 7. Exact at its order

The coefficient is fixed by the field's elimination and carries no free parameter, so the term is exact at $(v/c)^{2}$ and its only error is the truncation. That is why the fine structure is a test of the expansion rather than a fit.

### 8. What the Lagrangian is not

It is not a field theory: the field has been eliminated, and the resulting object depends on two positions and two velocities. Anything needing a retarded field—radiation, the self-force—is outside it.

## What the Article Does Not Claim

- It does not claim the term is the whole interaction; it is the $(v/c)^{2}$ coefficient.
- It does not derive the spin–orbit coupling; the spin is a label here, not a dynamical spinor.
- It does not compute the fine structure; it states the term's size.
- It does not confuse the Darwin Lagrangian with the Darwin term.

## Five-Sentence Summary

1. The Darwin term is the $(v/c)^{2}$ current–current interaction of two charges, with coefficient $e^{2}/8\pi$ and no free parameter.
2. Its $1:1$ transverse-to-longitudinal weight is fixed by the continuity equation and by Galilean invariance.
3. Its force is Newton's with a velocity- and acceleration-dependent Darwin force.
4. Its error is $(v/c)^{2}=(Z\alpha)^{2}=5.3\times10^{-5}$ relative, which is $4.7381\times10^{-32}$ in the spectrum.
5. It has no divergence and no subtraction: exact at its order is the whole story.

## One-Sentence Version

The Darwin Lagrangian's $(v/c)^{2}$ term is exact at its order with no free coefficient, weighted $1:1$ between its transverse and longitudinal pieces, and wrong only by the $(v/c)^{4}$ terms at $(Z\alpha)^{2}$ relative.

## What This Simplification Omits

- The conventions preamble, the derivation from the Liénard–Wiechert potentials, the Hamiltonian's construction, the classical orbits, the regulator section, the fifteen-item checks list, the notation table and the further reading.

Kept: the meaning of exactness at an order; the term's two pieces and the double fixing of their weight; the force's structure; the error's two readings; the name trap; the absence of subtraction.
