# __The Density and the Action of the Traceless-Yukawa Case: The Full $\mathrm{SU}(4)$ Display and the Deleted Trace Structure (simplified)__

----> <a href="../articles_physics/the-density-and-the-action-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The action of the traceless-Yukawa case is the parent's display with row $11$ deleted. The gauge sector, the scalar potential, the fixing, the ghosts and the angle are unchanged. The Yukawa block keeps one row, which couples the fermion pair to the projector $\Xi_{0}$ and not to the trace. Ten rows, four physical terms, eight constants, four blocks.

## The Load-Bearing Ideas

### 1. One deletion, and nothing else

$$
\mathcal L_{y'=0}=-\tfrac14\sum F^{2}
+\sum_{f}\bar\xi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_{f}
+\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)-V(\Xi)
+y\,\bar\xi\,\Xi_{0}\,\xi+\text{h.c.}
+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}} .
$$

The deleted row is $y'(\operatorname{tr}\Xi)\bar\xi\xi$. No other row changes. In particular $g_{4}\neq0$, so the curvature keeps its commutator and both covariant derivatives keep their connections.

### 2. Ten rows, four terms

| block | rows | kept |
|---|---|---|
| gauge kinetic | $1$ | yes |
| fermion kinetic | $2$ | yes |
| scalar kinetic | $3$ | yes |
| scalar mass | $4$, $5$ | yes |
| quartic | $6$–$9$ | yes |
| Yukawa | $10$ | yes |
| Yukawa | $11$ | deleted |

Written by carrier, the rows are $15\,\mathcal L_{\mathrm{conn}}+16\,\mathcal L_{\mathrm{Weyl}}+\mathcal L_{\Xi}+\mathcal L_{Y}$ plus the fixing and the ghosts. The fifteen counts adjoint labels and the sixteen counts Weyl states; their difference is the helicity doubling. Unlike the force-free case, the multiplicities are not a collapse of the interactions: the interactions are all still there.

### 3. The projector

$$
\Xi_{0}=\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
y\,\bar\xi\,\Xi_{0}\,\xi=y\,\bar\xi\,\Xi\,\xi-\frac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi .
$$

$\Xi$ has sixteen real components; the projector removes the trace and keeps fifteen. Row $10$ couples the pair to those fifteen and not to the trace.

**The trace direction is fermion-blind.** A shift $\Xi\to\Xi+\mathbb 1$ leaves row $10$ unchanged. The trace direction still has a kinetic term, a mass and quartic interactions. It has no Yukawa coupling at all, at any $y$.

### 4. The unchanged sectors

- **Gauge.** Curvature with $f_{abc}$, both covariant derivatives, eighty brackets, five connection-carrying interaction types, ghosts, anomaly cancellation.
- **Potential.** Two masses and four quartics; the fifteen traceless modes have mass $\mu_{\Xi}$, the trace mode $\mu_{\Xi}+4\mu_{s}$ after canonical normalisation.
- **Auxiliary.** The fixing with $\zeta$ and the ghosts, because fifteen connections need a slice; $\theta_{4}$ multiplies a total derivative and no row.

### 5. The constants

$$
8=\underbrace{1}_{g_{4}}+\underbrace{2}_{\imath_{\Xi},\,\imath_{s}}+\underbrace{4}_{\lambda_{1}\dots\lambda_{4}}+\underbrace{1}_{y} .
$$

Four blocks. The Yukawa block keeps one complex coefficient, which the axial rotation reduces to one modulus. The ledger is $15=10+5\to9=8+1$; the phase count is $8$; the pair's broken-phase count $16-8=8$ is a third object.

### 6. What the action is not

- **Not force-free.** $g_{4}\neq0$; five interaction types survive.
- **Not free.** The quartic and the Yukawa are present.
- **Not a truncation.** The parent's action with one row deleted, exactly.
- **Not the trace-Yukawa case.** That one keeps row $11$ and gives a degenerate mass matrix.
- **Not the tie.** The tie keeps both contractions through $y'=\tfrac14y$.

## The Counts at a Glance

| count | parent | the case |
|---|---|---|
| written rows | $11$ | $10$ |
| physical terms | $4$ | $4$ |
| auxiliary structures | $2+\theta_{4}$ | $2+\theta_{4}$ |
| phase constants | $10=1+2+4+3$ | $8=1+2+4+1$ |
| constant blocks | $4$ | $4$ |
| model ledger | $15=10+5$ | $9=8+1$ |

The case changes a row, not a sector. The gauge sector, the potential and the auxiliary structures are the parent's.
