# __The Theta Parameter and Strong CP in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-theta-parameter-and-strong-cp-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework supplies the theta term — in the Maxwell sector its density is the framework's own parity-odd invariant $I_2=\vec E\cdot\vec B$ — and it supplies the term's discrete periodicity, but it does not supply the value of $\theta_{\mathrm{vac}}$ (the vacuum angle), so the strong CP problem is a question the framework poses in its own language — why is the coefficient of the parity-odd invariant so small? — without answering it.

The parameter that matters is the renormalisation-invariant one,

$$
\bar\theta=\theta_{\mathrm{vac}}+\arg\det M_q,
$$

with $M_q$ the quark mass matrix (a flavour-space matrix imported from the Standard Model), and the experimental bound on the neutron electric dipole moment requires $|\bar\theta|\lesssim10^{-10}$.

## The Load-Bearing Ideas

### 1. The theta term and its density

$$
S_\theta=\frac{\theta_{\mathrm{vac}}}{32\pi^2}\int d^4r\sum_{\imath,\jmath,a}F_{\imath\jmath a}F_{\mathrm{dual},\imath\jmath a}=\frac{\theta_{\mathrm{vac}}}{8\pi^2}\int\operatorname{Tr}(F\wedge F),
$$

so that $S_\theta=\theta_{\mathrm{vac}}\varrho$ (with $\varrho$ the integer topological charge), since $\int\sum_{\imath,\jmath,a}F_{\imath\jmath a}F_{\mathrm{dual},\imath\jmath a}=4\int\operatorname{Tr}(F\wedge F)=32\pi^2\varrho$, and with $F_{\mathrm{dual},\imath\jmath}=\tfrac12\sum_{\rho\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma}$ and all indices summed in the $ir'_t$ convention. The trace $\operatorname{Tr}$ is the matrix trace on the group factor, in the fundamental representation with $\operatorname{Tr}(T_aT_b)=\tfrac12\delta_{ab}$ — that normalisation is what makes $\varrho$ an integer.

The term is a total derivative,

$$
\sum_{\imath,\jmath,a}F_{\imath\jmath a}F_{\mathrm{dual},\imath\jmath a}=\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural},\qquad J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\sum_a\epsilon_{\imath\jmath\rho\sigma}\Bigl(A_{\jmath a}F_{\rho\sigma a}-\tfrac{g}{3}\sum_{b,c}f_{abc}A_{\jmath a}A_{\rho b}A_{\sigma c}\Bigr),
$$

the standard non-abelian Chern–Simons current, whose abelian part is the primitive of the instanton article and whose form identity $F\wedge F=d\Omega_{\mathrm{CS}}$ is that article's. Two consequences: the integral depends only on the boundary data, hence on the instanton number; and the local equations of motion are unaffected, so the theta term's effects are topological and quantum-mechanical rather than classical.

The abelian density is the framework's invariant:

$$
\sum_{\imath,\jmath}F_{\imath\jmath}F_{\mathrm{dual},\imath\jmath}=\frac{4i}{c}I_2\ \text{(Lorentzian)},\qquad \sum_{\imath,\jmath}F_{\imath\jmath}F_{\mathrm{dual},\imath\jmath}=4I_2\ \text{(Euclidean)},\qquad I_2=\vec E\cdot\vec B,
$$

so the abelian theta term is

$$
S_{\theta,\text{ab}}=\frac{\theta_{\mathrm{vac}}}{32\pi^2}\int d^4r\,\frac{4i}{c}I_2=\frac{i\theta_{\mathrm{vac}}}{8\pi^2c}\int d^4r\,I_2,
$$

the integral of the framework's own parity-odd invariant, with the factor $i$ that the $ir'_t$ convention attaches to it — this is the genuine affirmative content of the article: in the abelian sector the CP-odd term is not an object the framework lacks.

And the same invariant read from the element: the quaternionic norm of the field-strength element is $-(I_1+2iI_2)$, with $I_1=\vec E^2-c^2\vec B^2$ parity-even, so

$$
I_2=-\tfrac12\operatorname{Im}\langle\tilde F\rangle_{\natural}\qquad(\text{vacuum}),
$$

the parity-odd invariant being minus one half of the imaginary part of the norm of one element; the reading needs no array, since the entries of $F_{\imath\jmath}$ and the four coefficients of $\tilde F$ carry the same number, and the second carries it as the imaginary component of the norm.

Parity: under parity $\vec E\mapsto-\vec E$ and $\vec B\mapsto+\vec B$, and under time reversal $\vec E\mapsto+\vec E$ and $\vec B\mapsto-\vec B$, so $I_2\mapsto-I_2$ in both cases and $S_\theta\mapsto-S_\theta$. A term linear in a parity-odd density with a real coefficient $\theta_{\mathrm{vac}}$ is therefore not invariant under parity unless $\theta_{\mathrm{vac}}=0$ or $\theta_{\mathrm{vac}}=\pi$ modulo $2\pi$, where the weight $\exp(i\theta_{\mathrm{vac}}\varrho)$ is real for every integer $\varrho$ — and for generic $\theta_{\mathrm{vac}}$ the theory violates $P$ and $T$.

### 2. Periodicity and the theta vacuum

$$
Z(\theta_{\mathrm{vac}})=\sum_{\varrho\in\mathbb{Z}}\exp(i\varrho\theta_{\mathrm{vac}})Z_\varrho,
$$

and the integrality of $\varrho$ makes the partition function periodic,

$$
Z(\theta_{\mathrm{vac}}+2\pi)=\sum_\varrho\exp(i\varrho(\theta_{\mathrm{vac}}+2\pi))Z_\varrho=\sum_\varrho\exp(i\varrho\theta_{\mathrm{vac}})Z_\varrho=Z(\theta_{\mathrm{vac}}),
$$

verified to machine precision on an explicit finite instanton sum in the companion article. Two interpretations: physically, $\theta_{\mathrm{vac}}$ and $\theta_{\mathrm{vac}}+2\pi$ label the same vacuum, so the angle is defined modulo $2\pi$ and the inequivalent vacua lie on a circle; algebraically, the periodicity is the statement that the $T$ generator of the modular group, $T:\theta_{\mathrm{vac}}\to\theta_{\mathrm{vac}}+2\pi$, is a symmetry — the generator identified as the one requiring the integral topological charge.

The small-angle vacuum energy is

$$
\mathcal{E}(\theta_{\mathrm{vac}})=\mathcal{E}_0-2K\cos\theta_{\mathrm{vac}}\,\exp(-8\pi^2/g^2)+\cdots,
$$

so the vacuum is CP-conserving at $\theta_{\mathrm{vac}}=0$ and $\theta_{\mathrm{vac}}=\pi$, and CP-violating elsewhere; the special value $\pi$ is the boundary between the two and is a genuine CP-conserving point because $\exp(i\varrho\pi)=(-1)^\varrho$ is real.

### 3. Strong CP and the value of theta

The theta term of quantum chromodynamics is not forbidden by any symmetry of the Standard Model, so its coefficient is expected to be of order unity; but the term violates CP, and CP violation in the strong sector is bounded by the neutron electric dipole moment. The physical, renormalisation-invariant parameter is $\bar\theta=\theta_{\mathrm{vac}}+\arg\det M_q$, the sum of the theta angle and the phase of the quark mass matrix, with the experimental bound $|\bar\theta|\lesssim10^{-10}$. The problem is not that $\bar\theta$ is nonzero but that it is unnaturally small: the framework, like the Standard Model without additional structure, contains no reason for it to vanish.

The standard dynamical solution is the Peccei–Quinn mechanism, in which $\bar\theta$ is promoted to a field whose potential is minimised at zero, the pseudo-Goldstone boson of that mechanism being the axion, which belongs to the spin-zero programme of the corpus and is not developed here.

What the framework says: it supplies the theta term's density, its parity-odd character as $I_2$, its periodicity and its role in the vacuum. What it does not supply: the value of $\theta_{\mathrm{vac}}$, because $\theta_{\mathrm{vac}}$ is not an element of the algebra — it is a coefficient in the action, and the algebra is a complexified classical structure with no action principle of its own. The strong CP problem is therefore a question the framework poses without answering; any answer must come from the dynamics.

### 4. The chiral rotation and the invariance of the physical parameter

The common axial rotation of the quark fields multiplies the two chirality parts by opposite central phases,

$$
\tilde\Xi_L\longmapsto\exp(-i\theta_{\mathrm{axr}})\tilde\Xi_L,\qquad \tilde\Xi_R\longmapsto\exp(+i\theta_{\mathrm{axr}})\tilde\Xi_R,
$$

with $\tilde\Xi$ the field element of $\mathbb{B}$, its two parts $\tilde\Xi_L$ (value $-1$) and $\tilde\Xi_R$ (value $+1$). Both multipliers have modulus one, so the rotation is periodic in $\theta_{\mathrm{axr}}$ (the axial rotation angle): it is a rotation and not a boost, and the two lines are one operation read on the two values.

The mass is the term that relates the two parts — in the chiral pair it is the only term that joins them, and it is a central coefficient, so it keeps the value of each part and moves no value across; the two parts rotate in opposite senses, so a term joining them takes twice the phase:

$$
M_q\longmapsto\exp(2i\theta_{\mathrm{axr}})M_q,\qquad \arg\det M_q\longmapsto\arg\det M_q+2N_f\theta_{\mathrm{axr}},
$$

for $N_f$ flavours. The classical action is invariant for massless quarks, but the fermionic measure is not: the Jacobian is non-trivial and the anomaly shifts the theta angle by the compensating amount,

$$
\theta_{\mathrm{vac}}\longmapsto\theta_{\mathrm{vac}}-2N_f\theta_{\mathrm{axr}},
$$

so the two shifts are opposite and their sum is invariant:

$$
\bar\theta=\theta_{\mathrm{vac}}+\arg\det M_q\longmapsto\bigl(\theta_{\mathrm{vac}}-2N_f\theta_{\mathrm{axr}}\bigr)+\bigl(\arg\det M_q+2N_f\theta_{\mathrm{axr}}\bigr)=\bar\theta.
$$

This is why $\bar\theta$ is the renormalisation-invariant physical parameter, and why a theory with $\theta_{\mathrm{vac}}=0$ and complex masses is equivalent to one with $\theta_{\mathrm{vac}}\ne0$ and real masses. The invariance is the standard anomaly argument; the measure's non-invariance belongs to the spin-half programme and is not re-derived.

What the framework contributes: the axial rotation is the pair of opposite phases on the two values and the mass is the term that couples them; the algebra makes the structure visible — two values, one coupling, one phase difference — at no further cost, with no grading, no second unit and no side entering the description. A central phase is the contrast that matters: it multiplies the two values alike, so it cannot move one against the other, and only a rotation in opposite senses can move the mass phase against the theta phase — so the shift of $\theta_{\mathrm{vac}}$ is a rotation of the two values against each other.

## Five-Sentence Summary

1. The theta term $S_\theta=(\theta_{\mathrm{vac}}/32\pi^2)\int\sum F F_{\mathrm{dual}}$ equals $\theta_{\mathrm{vac}}\varrho$ and is a total derivative, so it depends only on the instanton number and leaves the local equations of motion untouched.
2. In the Maxwell sector its density is $\frac{4i}{c}I_2$ (or $4I_2$ in the Euclidean case), so the framework already holds the CP-odd integrand as the parity-odd invariant, minus one half the imaginary part of the norm of the field element.
3. Periodicity $Z(\theta_{\mathrm{vac}}+2\pi)=Z(\theta_{\mathrm{vac}})$ follows from integral $\varrho$, verified to machine precision, and the vacuum is CP-conserving at $0$ and $\pi$.
4. The physical parameter is $\bar\theta=\theta_{\mathrm{vac}}+\arg\det M_q$, unchanged by the axial rotation because the anomaly shifts $\theta_{\mathrm{vac}}$ by $-2N_f\theta_{\mathrm{axr}}$ while the mass phase shifts by $+2N_f\theta_{\mathrm{axr}}$, and experiment requires $|\bar\theta|\lesssim10^{-10}$.
5. The framework supplies the density, the parity-odd character and the periodicity, but not the value of $\theta_{\mathrm{vac}}$, so strong CP is posed and not answered.

## One-Sentence Version

The theta term is the integral of the framework's own parity-odd invariant $I_2$ and is periodic by the integrality of the instanton number, but its coefficient is a parameter the algebra cannot supply, leaving the measured $|\bar\theta|\lesssim10^{-10}$ unexplained.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article list; the introductory conventions on the biquaternionic gradient, the chiral pair with $2\pi\nu_m$ and $\nu_m=mc/h$, and the chirality labelling; and the cross-reference to the electric–magnetic duality article's modular-action discussion.

Kept: the claim with $I_2$; $\bar\theta=\theta_{\mathrm{vac}}+\arg\det M_q$ and $|\bar\theta|\lesssim10^{-10}$; both $S_\theta$ displays and $S_\theta=\theta_{\mathrm{vac}}\varrho$ with $32\pi^2\varrho$; the normalisation $\operatorname{Tr}(T_aT_b)=\tfrac12\delta_{ab}$; the Chern–Simons current display with $f_{abc}$; the two total-derivative consequences; the abelian density displays with $4iI_2/c$ and $4I_2$; the abelian theta term display; the norm reading with $I_1$, $I_2$ and $-\tfrac12\operatorname{Im}\langle\tilde F\rangle_{\natural}$; the parity and time-reversal transformations and the $0$, $\pi$ exceptions; the partition function and periodicity displays; both interpretations including the $T$ generator; the energy density with $K$; the CP-conserving points; the strong CP statement with unit coefficient and the neutron dipole bound; Peccei–Quinn and the axion; the supply/does-not-supply split; the axial rotation display; the mass and determinant shifts with $N_f$; the anomaly shift of $\theta_{\mathrm{vac}}$; the invariant sum display; and the central-phase contrast.
