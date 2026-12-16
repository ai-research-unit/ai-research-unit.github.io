# __The Third Polarization and the Self-Dual Split of the Massive Field Strength (simplified)__

----> <a href="../articles_physics/the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A massive plane wave has three amplitude directions — two circular with helicity $\pm1$ and one longitudinal with helicity zero — and the self-dual split resolves exactly the two circular ones, being its two halves $(1,0)$ and $(0,1)$, while it is structurally blind to the third; the split's purity is a massless property, and the mass is its measure through $\rho=(1-k_\Phi/\omega)/(1+k_\Phi/\omega)$.

**Symbols:** $\tilde F=i\vec E-\vec B\in\mathbb{B}_V$ the field strength with $\vec B=\mu\vec H$ and $c=1$; $\vec N=\vec E+i\vec B$ the Riemann–Silberstein vector and $\vec N^*=\vec E-i\vec B$ its conjugate; $\sigma=\pm1$ the helicity; $\theta_{\mathrm{pwp}}=2\pi\nu_t^{\prime}r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$ the phase; $a_t^{\prime}$ the scalar amplitude; $\vec A_0$ the vector amplitude; $A_\pm,A_L$ the circular and longitudinal coefficients; $\varepsilon_{\mathrm{fop},\pm}$ the circular basis vectors; $k_\Phi=|\vec\nu_\Phi|$; $\nu_m=m$; $\omega$ the angular frequency.

## The Load-Bearing Ideas

### 1. Three states at a wavevector

With $\tilde A_\Phi=(ia_t^{\prime}e_t+\vec A_0)\cos\theta_{\mathrm{pwp}}$ and $a_t^{\prime}=\vec\nu_\Phi\cdot\vec A_0/\nu_t^{\prime}$, the dispersion relation being $\nu_t^{\prime2}=\nu_\Phi^2+\nu_m^2$, the vector amplitude's three real components determine the scalar amplitude: the solution space at fixed wavevector is three-dimensional.

In the circular basis $\varepsilon_{\mathrm{fop},\pm}=(\vec u_{e,1}\pm i\vec u_{e,2})/\sqrt2$ with $\vec u_{\jmath,\Phi}\times\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$, the decomposition $\vec A_0=A_+\varepsilon_{\mathrm{fop},+}+A_-\varepsilon_{\mathrm{fop},-}+A_L\vec u_{\jmath,\Phi}$ has all three coefficients free — the whole difference from the massless case, where the Lorenz condition degenerates to $\vec\nu_\Phi\cdot\vec A_0=0$ and removes $A_L$. The two circular states are the helicity eigenstates; the third is longitudinal.

### 2. Both chiral coordinates are nonzero, parallel, and separated by the mass

Computing $i\vec B=i(-i\sigma)\frac{2\pi\nu_\Phi}{\omega}\vec E=\sigma\frac{k_\Phi}{\omega}\vec E$ gives

$$
\vec N=\Bigl(1+\sigma\frac{k_\Phi}{\omega}\Bigr)\vec E,\qquad \vec N^*=\Bigl(1-\sigma\frac{k_\Phi}{\omega}\Bigr)\vec E ,
$$

with weights $1\pm k_\Phi/\omega$; for the longitudinal state $\vec B=0$ and $\vec N=\vec N^*=\vec E=\frac{4\pi^2\nu_m^2}{\omega}A_L\vec u_{\jmath,\Phi}\sin\theta_{\mathrm{pwp}}$.

Three statements follow. First, both coordinates are nonzero for every massive mode, since $k_\Phi/\omega=2\pi\nu_\Phi/\sqrt{4\pi^2\nu_\Phi^2+4\pi^2\nu_m^2}<1$ for every $\nu_m>0$. Second, the two coordinates are parallel: the weights are real, so both are multiples of the same $\vec E$, and $\vec N\cdot\vec N=I_1+2icI_2=I_1$ is real, so $\vec N$ has a definite phase. Third, the mass measures the distance from purity:

$$
\rho=\frac{1-k_\Phi/\omega}{1+k_\Phi/\omega}=\frac{\omega-k_\Phi}{\omega+k_\Phi}=\frac{4\pi^2\nu_m^2}{(\omega+k_\Phi)^2},
$$

using $\omega^2-4\pi^2\nu_\Phi^2=4\pi^2\nu_m^2$; the ratio is positive, less than one, tends to zero as $\nu_m\to0$ at fixed $\nu_\Phi$, and tends to one as $\nu_\Phi\to0$ at fixed $\nu_m$.

In the algebra's letters the two chiral coordinates are the two projections, the dual acting by $-i$ on $\vec N$ and $+i$ on $\vec N^*$.

### 3. The third state is the axis, and the count is not $3=2+1$ in the split

The two projectors are built from the Hodge dual, and the dual's eigenspaces at a given wavevector are spanned by the two circular directions: the two circular states are the split's two halves, one each; the third state is the direction the halves are transverse to, and neither projector has an image along it.

It is tempting to read the three states as two transverse plus one the split should also carry, but the split decomposes the field strength, and the longitudinal field strength is a pure electric vector along $\vec u_{\jmath,\Phi}$ — the split classifies transverse polarization content, which is why $(1,0)$ and $(0,1)$ are exactly the two circular polarizations.

The structural reason is the carriers: the potential is a four-vector, whose rotation representation is $1\oplus0$ — three vector components plus a scalar — while the field strength carries the $(1,0)\oplus(0,1)$ pair; the counts differ because the objects differ.

### 4. The reality obstruction, quantified

A real field strength is never an eigenform of the dual, because $\vec E\pm i\vec B=0$ separates into $\vec E=0$ and $\vec B=0$ — six real equations on six real components whose only solution is zero. Mass makes this stronger, because mass forbids nullness: for the massless field a plane wave with $\vec E\perp\vec\nu_\Phi$ and $|\vec E|=|\vec B|$ is null, the closest a real field comes to purity, and it is still not pure. Massive, $\tilde F_0^2=-4\pi^2\nu_m^2\langle\tilde A_0\rangle_{\natural}$ is strictly negative, so nullness is unavailable outright.

Quantified: $\rho=0$ exactly at $\nu_m=0$, $\rho=\frac13$ at $\omega=2k_\Phi$ (that is, $\nu_m^2=3\nu_\Phi^2$), and it tends to one as $\nu_\Phi\to0$. And any programme imposing self-duality meets this: a condition $\tilde\Pi_{\mathrm{id},asd}\tilde F=0$ on a massive field is $\frac12(1-k_\Phi/\omega)\tilde F=0$, which for $\nu_m>0$ forces $\tilde F=0$ — no non-trivial solution.

### 5. The rest frame, and what this says about the programme

At $\vec\nu_\Phi=0$, $\omega=2\pi\nu_m$, so $k_\Phi/\omega=0$ and both weights are $1$: $\vec N=\vec N^*=\vec E$ for every state, the three states being the three directions of $\vec A_0$. Helicity is undefined there: it is the projection of spin on momentum, and with $\vec\nu_\Phi=0$ there is no axis to project on, so the circular and longitudinal states are not distinguished by any rotation-invariant label. A boost along $\vec u_{\jmath,\Phi}$ carries the triplet into the triplet, turning "the third component" into the longitudinal state. Consistency check: with $\gamma=\omega/(2\pi\nu_m)$ and $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}=k_\Phi/(2\pi\nu_m)$ one has $k_\Phi/\omega=\beta=\tanh\theta_{\mathrm{rap}}$, so the weights are $1\pm\beta$ and the ratio $(1-\beta)/(1+\beta)=e^{\mp2\theta_{\mathrm{rap}}}$ — the two weights are $e^{\theta_{\mathrm{rap}}}$ and $e^{-\theta_{\mathrm{rap}}}$ in the rapidity's own scale.

For the massless sector the split is the helicity classification and that is enough: the two halves are the two helicities, the redundancy removes the third direction, and the two triplets are exactly the two physical states. For the massive sector the split classifies two of the three states and is blind to the third, and the blindness is structural: the third state is the potential's scalar admixture made physical by the mass, while the split acts on the field strength.

What is not claimed: the split is not deficient and does not need replacing; the massive field strength is still a pure vector, still carries $\vec N$, and the projectors still act on it. What the article establishes is a boundary of the classification, not a defect in it.

## Five-Sentence Summary

1. At a fixed wavevector a massive plane wave has three free amplitude directions — two circular and one longitudinal — because the Lorenz condition fixes only the scalar amplitude.
2. Both chiral coordinates $\vec N=(1+\sigma k_\Phi/\omega)\vec E$ and $\vec N^*=(1-\sigma k_\Phi/\omega)\vec E$ are nonzero and parallel for every massive mode, so no massive mode is self-dual or anti-self-dual.
3. The ratio $\rho=(1-k_\Phi/\omega)/(1+k_\Phi/\omega)=4\pi^2\nu_m^2/(\omega+k_\Phi)^2$ measures the impurity, equal to $\frac13$ at $\nu_m^2=3\nu_\Phi^2$ and zero only at $\nu_m=0$.
4. The split's two halves are the two circular states; the longitudinal state is the axis both halves are transverse to, so the count is not $3=2+1$ within the split.
5. The blindness is structural — the split decomposes the field strength while the third state is the potential's scalar admixture — and a self-duality condition on a massive field forces the field to vanish.

## One-Sentence Version

The self-dual split is exactly the helicity classification of the two transverse states of a massive plane wave and structurally blind to the longitudinal third, whose distance from purity is measured by $\rho=4\pi^2\nu_m^2/(\omega+k_\Phi)^2$ and vanishes only in the massless limit.

## What This Simplification Omits

- The conventions section, the detailed amplitude-space setup, the full algebra-letters version of the three statements, the programme section in full, the three open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the amplitude space and the three free coefficients with the massless contrast; the circular basis; the $\vec N$ and $\vec N^*$ weights; the longitudinal case; the three statements with the $k_\Phi/\omega<1$ bound and the reality of $\vec N\cdot\vec N$; the four forms of $\rho$ with both limits; the algebra-letters remark; the third state as axis and the $3\neq2+1$ point; the carrier representations $1\oplus0$ and $(1,0)\oplus(0,1)$; the reality obstruction with nullness; the quantified values $\rho=0$, $\frac13$, and the trend to one; the self-duality forcing $\tilde F=0$; the rest frame with $1\pm\beta$; and the not-claimed statement.
