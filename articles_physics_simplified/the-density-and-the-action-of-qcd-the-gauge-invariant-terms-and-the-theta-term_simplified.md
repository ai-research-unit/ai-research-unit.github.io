# __The Density and the Action of QCD: The Gauge-Invariant Terms and the Theta Term (simplified)__

----> <a href="../articles_physics/the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The QCD Lagrangian is one line in four pieces — the curvature square, the covariant quark kinetic term, the mass term per flavour, and the theta term. The gauge-fixing and ghost terms are *not* part of it; they are what the quantisation adds.

$$
\mathcal L_{\mathrm{QCD}}
=-\tfrac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
+\sum_f\bar q_f\Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} D_{\imath}-m_f\Big)q_f
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$

with $D_{\imath}=\partial_{\imath}-ig_sG_{a,\imath}T_a$ and $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$.

## The Load-Bearing Ideas

### 1. The third term of the curvature is the whole difference
The first two terms are the abelian curl. The structure-constant product is what makes the group non-commute, and every gluon self-interaction comes from it: expanding the square gives a term quadratic with two derivatives, cubic with one, quartic with none.

### 2. Four pieces, and three roles
The curvature square carries the propagator and the two self-couplings. The quark term carries the Dirac kinetic term and the quark–gluon vertex — minimal coupling means there is nothing else to add. The mass term is allowed because the quark is vector-like after the projection. The theta term is a total derivative: no perturbative amplitude, but a genuine parameter, because its integral is $32\pi^2$ times an integer.

### 3. Why the fixing and ghost terms are outside
The quadratic kernel of the connection is not invertible along a gauge orbit. Lifting the flat direction requires choosing a representative, and choosing one costs a determinant. Every step of that argument is about an *integral over configurations*, not about the integrand of one. So the density has four pieces and the quantum action has five or six, and the difference is the classical/quantum boundary.

### 4. Eight parameters, and the scale is not one of them
$g_s$, six masses, $\theta_{\mathrm{QCD}}$. $\Lambda_{\mathrm{QCD}}$ is what the running produces — dimensional transmutation — and a reader who counts nine has counted the scale.

### 5. What the density already contains
The equation of motion, the vertices and the anomaly's coefficient are all latent in these four terms. None of them needs a new piece.

### 6. The curvature, term by term
$G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$. The first two terms are the abelian curl; the third is the commutator, and squaring it is the source of the three-gluon and four-gluon vertices.

### 7. The trace normalisation
$\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$ fixes every coefficient in the density: the $-\tfrac14$ of the curvature square, the $1$ of the Dirac term, and the $g_s$ in the covariant derivative. Change the normalisation and all four pieces rescale together, which is why the normalisation is a convention and not a parameter.

### 8. Three readings of the theta coefficient
The theta term is a total derivative (so it does not affect the equations of motion), a topological charge (so on a compactified configuration space it is an integer times $g_s^2/32\pi^2$), and a vacuum parameter (so it labels a family of vacua with inequivalent physics). The article gives all three.

### 9. Gauge invariance, checked on each piece
The curvature square is invariant because the curvature transforms in the adjoint and the trace is invariant. The Dirac term is invariant because the covariant derivative's transformation cancels the spinor's. The mass term is invariant trivially. The theta term is invariant because it is a total derivative of an invariant.

### 10. What an action adds to a density
A density is a local expression; an action is its integral, and the integral adds boundary data, the theta angle's quantisation, and the variational principle. The distinction is the reason the theta term is physical in the action and invisible in the equations of motion.

### 11. The parameter count, and the three it does not contain
One coupling, six masses, one angle. The count does not contain the action constant — a number, $1/(2\pi)$ — nor $N_c$ (a group fact), nor $\Lambda$ (a derived scale). A reader who counts four parameters has included one of the three.

## The One-Line Version
Four pieces: a curvature square whose third term is the non-abelianity, a covariant kinetic term that is minimal coupling, a mass term the projection allows, and an angle the equations cannot fix. And the four pieces are forced: the two invariants of dimension four that the census allows, plus the total derivative that the topology adds.
