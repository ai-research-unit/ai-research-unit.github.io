# __The Gauge Identity, the Anomaly and the Axioms of QCD+QED (simplified)__

----> <a href="../articles_physics/the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Vector-like fermions make QCD+QED gauge-anomaly-free and conserve both gauge currents; the axial anomaly remains and is the origin of the theta term and the $\pi_{0}\gamma\gamma$ coupling.

## The Load-Bearing Ideas

### 1. The axioms
- Four-dimensional Minkowski spacetime, locality, dimension-four local Lagrangian, unitarity.
- Gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with nine gauge fields (gluon octet + photon).
- Nine vector-like charged Dirac species: six quark flavours in the colour triplet with $Q_f=+\tfrac23$ (up-type) or $-\tfrac13$ (down-type); three charged leptons as colour singlets with $Q_\alpha=-1$.
- Twelve parameters: $g_s$, $e$, six quark masses, three charged-lepton masses, $\theta_{\mathrm{QCD}}$.

### 2. Gauge identities
- BRST symmetry with colour ghosts; the abelian ghost decouples; the master equation is $\mathcal S(\Gamma)=0$.
- Gauge currents conserved:
$$
D_{\imath} J_{a,\imath}=0,\qquad \partial_{\imath} J_{\mathrm{em},\imath}=0.
$$
- Ward identities make the photon self-energy transverse; Slavnov–Taylor identities do the same for the gluon and fix the counterterms.

### 3. Why gauge anomalies cancel
The gauge anomaly coefficient is the left-minus-right difference of
$$
\mathrm{Tr}(\{T_{A},T_{B}\}T_{C}).
$$
Because the fermions are vector-like (left and right in the same representation with the same charge), left and right cancel pairwise for every diagram: colour–colour–colour, colour–colour–photon, photon–photon–photon, and gravitational. No new fields, scalars or Green–Schwarz mechanism are required.

### 4. The axial anomaly remains
For the singlet axial current,
$$
\partial_{\imath} j_{5,\imath}
=\frac{g_s^2N_f}{16\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
+\alpha_u/2\sum_\psi N_cQ_\psi^2\,F_{\imath\jmath}\tilde F_{\imath\jmath}
+\text{mass terms},
$$
with $N_f=6$ for the colour part and
$$
\sum_\psi N_cQ_\psi^2=5+3=8
$$
for the electromagnetic part. Both coefficients are one-loop exact (Adler–Bardeen). The axial anomaly is not a gauge anomaly: the vector gauge currents are conserved, so unitarity and gauge invariance survive.

### 5. Theta and effective matching
The theta term $\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G\tilde G$ is a total derivative, but $\mathrm{SU}(3)$ instantons make it physical in the theta vacuum; it is the single CP-odd parameter. $F\tilde F$ is also a total derivative but $\mathrm{U}(1)$ has no instantons, so there is no $\theta_{\mathrm{em}}$ parameter. The invariant combination is $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$. The Wess–Zumino–Witten term in the chiral theory matches the anomaly with the colour factor $N_c=3$.


### 6. Additional review points
- QCD+QED is defined by local gauge invariance under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, Lorentz invariance, unitarity, and renormalisability.
- The Ward and Slavnov–Taylor identities protect the abelian and non-abelian gauge sectors and remove the gauge parameters from physical amplitudes.
- Vector gauge anomalies cancel between left and right components of each Dirac species.
- The axial anomaly remains and has separate colour and electromagnetic contributions fixed by the triangle diagram.
- The anomaly is consistent with gauge invariance because it involves a global axial current, not a gauged vector current.

### Why this article is longer than a bare definition

The full article states the gauge-theory axioms, derives the vector and axial current identities, writes the anomaly coefficients, and explains why the anomaly does not spoil gauge invariance or renormalisability.


### 7. Key checks and limits

**Derivation snapshot.** The axioms are the standard ones of a four-dimensional local gauge theory: the fields transform under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, the action is local and Lorentz invariant, the S-matrix is unitary, and the theory is renormalisable with the twelve parameters and field normalisations. The gauge identities follow from the Slavnov–Taylor and Ward identities; they imply that unphysical polarisations decouple and that the gauge parameters drop out of physical amplitudes.

**Counting check.** The vector gauge currents are conserved and the vector anomalies cancel; the axial currents have triangle anomalies proportional to the colour and electromagnetic topological densities. The gauge identities hold in both sectors.

**Limit check.** Set $g_s=0$: the colour term in the anomaly disappears and only the electromagnetic axial anomaly remains. Set $e=0$: the electromagnetic term disappears and only the colour axial anomaly remains. Set both to zero: no gauge axial anomaly remains.


**Place in the category.** The axioms underpin The Symmetry Group, The Regulator and Subtraction, and The Angle the Classical Limit Cannot See. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The axioms specify $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with nine gauge fields and nine vector-like charged fermions, and twelve parameters. Because the content is vector-like, every gauge anomaly cancels pairwise and both gauge currents are conserved. The axial anomaly remains, with colour coefficient $N_f=6$ and electromagnetic coefficient $\sum_\psi N_cQ_\psi^2=8$, both one-loop exact. The theta term is the single CP-odd parameter, because $\mathrm{SU}(3)$ instantons make $G\tilde G$ physical while $\mathrm{U}(1)$ has no instantons and no $\theta_{\mathrm{em}}$. The same anomaly fixes the Wess–Zumino–Witten term with $N_c=3$.

## The One-Sentence Version
Vector-like content cancels all gauge anomalies and conserves the gauge currents, while the axial anomaly survives with coefficients matching the theta term and the Wess–Zumino–Witten term.

## What This Simplification Omits
The explicit BRST master equation, the detailed component-by-component gauge-anomaly cancellation, the Adler–Bardeen derivation, and the axial-rotation invariance of $\bar\theta$ are compressed. The full article gives the equations and the checks.
