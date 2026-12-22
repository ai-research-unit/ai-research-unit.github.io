# __The Gauge Identity, the Anomaly and the Axioms of the Traceless-Yukawa Case (simplified)__

----> <a href="../articles_physics/the-gauge-identity-the-anomaly-and-the-axioms-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The parent's BRST system, Ward identities, anomaly cancellation and axioms all survive, because they are statements about the gauge sector and the algebra. The one substantive change is the Yukawa block's parameter count: three numbers become one, and with the relative phase goes the matter sector's only $CP$-violating parameter.

## The Load-Bearing Ideas

### 1. BRST is untouched

$s^{2}=0$ follows from the algebra's Jacobi identity and the ghost assignment. The gauge fixing and the Faddeev–Popov determinant are the parent's. The Yukawa term is a gauge singlet,

$$
s\bigl(y\,\bar\xi\,\Xi_{0}\,\xi\bigr)=0,
$$

so deleting one singlet cannot break a symmetry the other singlet preserved. No physical state is removed, because no state was created by a Yukawa row.

### 2. The Ward identities

$$
k_{\imath}\Gamma_{\imath}(p+k,p)=S_{F}^{-1}(p+k)-S_{F}^{-1}(p),
\qquad
S_{F}^{-1}=y\Xi_{0}-\sum_{\imath} p_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}.
$$

The mass term cancels in the difference. For the scalar's identity, $[t_{a},\Xi_{0}]=[t_{a},\Xi]$, so both sides are the parent's with the trace direction absent.

### 3. The anomaly

The cubic anomaly is $\operatorname{tr}(\{T_{a},T_{b}\}T_{c})$ over the fermion content, which is unchanged, so it cancels. A Yukawa vertex is not a gauge current, so deleting a Yukawa row cannot create or remove an anomaly.

### 4. The axial current

$$
\partial_{\imath}j_{\imath,5}=2i\,\bar\xi\,M\mathsf{V}_{\mathrm{vol}}\xi+\frac{g_{4}^{2}}{16\pi^{2}}\epsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda},
\qquad
M=y\Xi_{0}.
$$

The mass term is traceless, so the trace direction contributes nothing. In the parent the trace piece was present.

### 5. The parameter count and $CP$

| object | the parent | the case |
|---|---|---|
| $\lvert y\rvert$ | yes | yes |
| $\lvert y'\rvert$ | yes | no |
| $\arg(y'/y)$ | yes | no |
| matter $CP$ parameter | one | none |
| remaining $CP$-odd angle | $\theta_{4}$ | $\theta_{4}$ |

A single coefficient's phase is removable by the axial rotation; a relative phase is not. With one coefficient there is no relative phase, so the matter sector has no $CP$-violating parameter.

Qualification: this is a statement about the Yukawa block. $\theta_{4}$ and the scalar potential's real coefficients can still combine into $CP$-odd observables, which the case does not compute.

### 6. Unitarity

$M$ is Hermitian at every point of field space, so the poles are on the real axis and the norm is positive. Deleting a Hermitian mass structure cannot produce a ghost.

## At a Glance

| identity | survives |
|---|---|
| BRST nilpotency | yes |
| fermion Ward identity | yes |
| scalar Ward identity | yes |
| cubic anomaly cancellation | yes |
| unitarity | yes |
| matter $CP$ phase | no, by absence of a second modulus |