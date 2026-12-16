# __The Regulator and the Subtraction: What a Divergence Is and What Removing It Costs (simplified)__

----> <a href="../articles_physics/the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A divergence is a property of the counting and not of a term — every factor is finite and their number is not, so the excess has a degree (dimensions) and a locality (the large-momentum region). No regulator preserves every symmetry, and that empty intersection is why anomalies are theorems. The counterterm is a local density of the Lagrangian's own form, and **the closure of the term list is what gives the subtraction a finite place to go** — which is what makes a theory renormalisable, not the smallness of any divergence. And $b_0$ buys the running and only the running.

## The Load-Bearing Ideas

### 1. The divergence is in the count

$\Gamma_1=\frac{1}{4\pi}\mathrm{Tr}\log S^{(2)}$, and $\mathrm{Tr}\log S^{(2)}$ is a sum over a continuum of modes of a logarithm of a polynomial. Each summand is finite; the number of summands is not. Two features fix the shape:

- **the degree** is the term's dimension minus the spacetime's — it is a property of term and measure together;
- **the locality** is that the divergence comes from the region where every loop momentum is large, and there the external dependence is polynomial — that is, *local*.

Its address is the Seeley–DeWitt coefficient $a_{d/2}$ of the heat kernel; in $d=4$ that is $a_2$, a local curvature polynomial. The article uses this and does not derive it.

### 2. Four regulators, and the diagonal statement

| regulator | preserves | costs |
|---|---|---|
| sharp cutoff | unitarity, causality | Lorentz and gauge invariance; it makes power divergences visible |
| Pauli–Villars | Lorentz, gauge at one loop | unitarity (indefinite metric), chiral symmetry |
| dimensional | Lorentz, gauge, chiral at one loop | supersymmetry, $\mathsf{V}_{\mathrm{vol}}$ beyond one loop, the $\epsilon$ tensor; power divergences vanish by construction |
| zeta function | diffeomorphism and gauge invariance, the spectral geometry | power divergences; the mass shell; the finite part is a scheme constant |

**No regulator preserves all of them.** If a classical symmetry $G$ cannot be preserved by any regulator that preserves the rest, every computation breaks $G$ by a term that survives the regulator's removal — and its coefficient is the *same* in every such regulator, which is why the anomaly is physical. The trace and conformal anomalies are the two faces of this.

### 3. Four repairs of a broken invariance

The empty intersection does not end the gauge entry, which is the repairable one. Four repairs are on record, each keeping the regulator. A **modified identity**: the effective average action satisfies a Slavnov–Taylor identity deformed by the cutoff insertion and recovers the ordinary one as $k\to0$. A **cutoff on invariants**, built from a covariant Laplacian or the Vilkovisky–DeWitt metric, with the gauge dependence moved into Nielsen identities. A **deformed symmetry**, exact for a transformation that is nilpotent but not a derivation, at the price of the antifield formalism. The **gradient flow**, a gauge-covariant diffusion whose flowed correlators are finite and whose Ward identities keep their ordinary form, though it smears in flow time rather than integrating out a shell. What unifies the first three is that their remainders are called symmetry breaking and are not: they are the Jacobian of the change of variables from ultraviolet to infrared fields, and they vanish when the regulator is removed. Hence the rule — a remainder is tested for being a Jacobian before it is called an anomaly — and hence the correction of the sentence that a broken gauge invariance is a theory that cannot be quantised: it cannot be quantised *as it stands*.

### 4. The algebra's regulator: central, therefore sector-blind

The corpus's cutoff is a condition on the biquaternion norm,
$$
\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}\le\Lambda^{2},
$$
and the norm is **central**, so the bound is frame-independent *and* the regulator commutes with the sector projections: it cuts the same shell from $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$. A regulator imposed on one sector's components does not, and that asymmetry survives. **A regulator must be stated centrally if the split is to be preserved.** The RG article's Hermitian-form version gives the same cutoff with no Euclidean rotation — which is what a Lorentzian statement needs.

### 5. The counterterm is local, and the term list is why

A counterterm must satisfy the density article's four declarations: same carrier roster, same group and representations, same field content and reality type — and its coefficient is the one that is neither forced, nor required, nor declared but **computed**, since it is the residue. The load-bearing consequence:

> Because the term list is finite and closed, the set of possible counterterms is finite and closed. The subtraction has a place to go, and only finitely many places. That is what makes renormalisation a procedure rather than an infinite regress.

A theory whose list does not close needs a new counterterm at every order, and loses predictivity — that, not the size of anything, is what "non-renormalisable" means. A counterterm also never restores a symmetry the regulator broke; that is the anomaly's separate problem.

### 6. Subtraction point, scheme, running

$$
\Gamma^{(2)}(p)\big|_{p^2=\imath^2}=\text{tree value},\qquad
\beta_g=\mu\frac{dg}{d\mu},\qquad
\Big(\mu\frac{\partial}{\partial\mu}+\beta_g\frac{\partial}{\partial g}+n\gamma\Big)G_{\mathrm{ren},n}=0 .
$$

The point $\mu$ is a choice; the scheme says what is subtracted where (momentum subtraction, MS, $\overline{\mathrm{MS}}$); a change of scheme is a reparametrisation with no dimensionful parameter. **The physics does not run; the description does.** $b_0$ and $b_1$ are scheme-independent, $b_2$ is not.

### 7. The renormalised correlator

$$
G_{\mathrm{ren},n}=Z_{\phi}^{-n/2}G_{\mathrm{bare},n}\Big|_{\text{+ counterterm}},
$$

finite by construction, non-unique in its finite part, and — the identification the article contributes — **the $Z_{\phi}$ the subtraction fixes and the $\mathcal Z$ LSZ divides out are one constant**, which is why the amplitude is scheme-independent. For the central scalar the trace runs over eight real dimensions, so the residue carries the module's dimension.

### 8. What $b_0$ buys, and what it does not

$$
\alpha(\mu)=\frac{\alpha(\mu_0)}{1+\frac{b_0}{2\pi}\alpha(\mu_0)\log\frac{\mu}{\mu_0}} .
$$

The equation has one free constant, $\alpha(\mu_0)$ — one measurement. So $b_0$ gives the **direction** (its sign, and thus asymptotic freedom or a Landau pole), the **existence and location of a fixed point** (with $b_1$), and **the size of the truncation** — but not the value at any scale, not the range of validity, and nothing about a mass, a mixing angle or a cross section. A $b_0$ without a measurement is a direction, and a direction is not a prediction of a number.

## What the Article Does Not Claim

- It does not compute a divergent integral; each computation stays in the article that owns it.
- It does not derive the zeta function, the heat-kernel expansion, the shell integration or $b_0$.
- It does not claim renormalisation is free: the cost is a finite number of measurements, a scale, and the symmetries no regulator could keep.
- It does not claim a renormalisable theory keeps its symmetries.
- It does not claim "finite" means convergent: it means finite order by order in the loop expansion.

## Five-Sentence Summary

1. A divergence is the counting exceeding the geometry: finite terms, infinite number, a degree from dimensions and a locality from the large-momentum region.
2. No regulator keeps every symmetry, and the residue of that failure is the anomaly — physical because it is regulator-independent — while the gauge failure is the repairable one, in four ways whose remainders are Jacobians of a change of variables and not anomalies.
3. The corpus's cutoff is a bound on a central scalar, so it preserves the sector split; a non-central regulator does not.
4. The counterterm is local and of the density's own form, and the closure of the term list is what gives it a finite place to go — that closure is what "renormalisable" means.
5. The subtraction point is a choice and the physics is not, so $b_0$ gives the running and only the running: a direction, not a position.

## One-Sentence Version

A divergence is a counting excess with a local shape, its removal is legitimate because the closed term list gives it finitely many places to go, and the price is one measurement per coefficient plus a scale plus the symmetries no regulator can keep.

## What This Simplification Omits

- The derivation of the degree and locality statements from the heat-kernel expansion.
- The argument that the anomaly's coefficient is regulator-independent, at its full length.
- The three-step argument that the counterterm is not a fudge.
- The scheme table and the discussion of the three schemes the corpus uses without naming.
- The summary-of-notation table and the further reading.
