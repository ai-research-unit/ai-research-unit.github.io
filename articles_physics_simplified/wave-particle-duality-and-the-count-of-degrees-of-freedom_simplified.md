# __Wave–Particle Duality and the Count of Degrees of Freedom: The Symbol's Rank On and Off the Cone (simplified)__

----> <a href="../articles_physics/wave-particle-duality-and-the-count-of-degrees-of-freedom.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The number of polarisations a field has is one integer, and that integer is a rank: left multiplication by $i\tilde\Upsilon_\Phi$ on the vector part has rank three off the light cone and rank two on it, so the count is a function of the frequency point rather than of the field — three off the cone, two on it, and nothing in between.

**Symbols:** $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ the wave-number element with energy wave number $\nu_t^{\prime}=E/(hc)$ and spatial wave number $\vec\nu_\Phi$; $\Sigma_\Phi:=i\tilde\Upsilon_\Phi$ the normalised symbol, the physical symbol being $2\pi\Sigma_\Phi$; $\nu_\Phi=|\vec\nu_\Phi|$; $\vec u_\Phi=\vec\nu_\Phi/\nu_\Phi$ the propagation direction; $\varepsilon_{\mathrm{fop},\pm}$ the circular basis vectors; $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime2}+\nu_\Phi^2$ the quaternion norm, equal to $-\nu_m^2$ on the mass shell; $\nu_m=mc/h$; $\natural$ the quaternion conjugation.

## The Load-Bearing Ideas

### 1. The symbol is the helicity multiplication, shifted

On a plane wave the gradient becomes $2\pi i\tilde\Upsilon_\Phi$, so applying the symbol to a field is left multiplication by an element; the identity $i\tilde\Upsilon_\Phi|_{\mathbb{B}_V}=-\nu_t^{\prime}\,\mathrm{id}+\nu_\Phi(i\vec u_\Phi)|_{\mathbb{B}_V}$ holds to $2.9\times10^{-16}$ over one hundred points.

Read against the published spectrum, that line gives the eigenvalues $-\nu_t^{\prime}\pm\nu_\Phi$ on the circular pair at once and locates the count: the rank is three while both branches are away from zero and two when one of them crosses it. No amplitude direction is annihilated off the cone; one condition is placed on the data.

### 2. The computation, and the three ways a direction is used

In the circular basis $\varepsilon_{\mathrm{fop},\pm}=(\varepsilon_{\mathrm{fop},1}\pm i\varepsilon_{\mathrm{fop},2})/\sqrt2$ on a right-handed triad $(\varepsilon_{\mathrm{fop},1},\varepsilon_{\mathrm{fop},2},\vec u_\Phi)$, the three elements $\varepsilon_{\mathrm{fop},+}$, $\varepsilon_{\mathrm{fop},-}$, $\vec u_\Phi$ form a complex basis of $\mathbb{B}_V$, and left multiplication by $i\vec u_\Phi$ acts as $+1$ on $\varepsilon_{\mathrm{fop},+}$, $-1$ on $\varepsilon_{\mathrm{fop},-}$, and sends $\vec u_\Phi$ to $-ie_t$.

$$
i\tilde\Upsilon_\Phi\varepsilon_{\mathrm{fop},+}=-(\nu_t^{\prime}-\nu_\Phi)\varepsilon_{\mathrm{fop},+},\qquad i\tilde\Upsilon_\Phi\varepsilon_{\mathrm{fop},-}=-(\nu_t^{\prime}+\nu_\Phi)\varepsilon_{\mathrm{fop},-},
$$

$$
i\tilde\Upsilon_\Phi\vec u_\Phi=-i\nu_\Phi-\nu_t^{\prime}\vec u_\Phi .
$$

The first display is an eigenvalue statement with the two light-cone factors; the second is not, because the longitudinal direction leaves the vector part and its image has a scalar part $-i\nu_\Phi$ beside a vector part $-\nu_t^{\prime}\vec u_\Phi$. Checked directly on one hundred random frequency points with the triad rebuilt at each: the two eigenvalue identities hold to $3.6\times10^{-16}$ and the two parts of the longitudinal image to $3.6\times10^{-16}$. The worked point: $\nu_t^{\prime}=5$, $\vec\nu_\Phi=3\vec u_\Phi$, so $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-16$, which is $-\nu_m^2$ at $\nu_m=4$ — the $3$–$4$–$5$ mode.

So the three directions are used in three ways: one is annihilated on the cone and carried off it, one is scaled by the sum of the light-cone factors and never vanishes, one leaves the vector part and becomes the constraint.

### 3. The two ranks, with the table of strata

| frequency point | rank on $\mathbb{B}_V$ | kernel | cokernel | annihilated direction |
|---|---|---|---|---|
| off the cone, $\nu_t^{\prime}\neq\pm\nu_\Phi$ | $3$ | $0$ | $1$ | none |
| on the cone, $\nu_t^{\prime}=\nu_\Phi>0$ | $2$ | $1$ | $2$ | $\varepsilon_{\mathrm{fop},+}$ |
| on the negative cone, $\nu_t^{\prime}=-\nu_\Phi<0$ | $2$ | $1$ | $2$ | $\varepsilon_{\mathrm{fop},-}$ |
| the origin, $\nu_t^{\prime}=\nu_\Phi=0$ | $0$ | $3$ | $4$ | all three |

Off the cone the map is three in and four out, so rank three is the largest possible, the kernel empty and the cokernel one-dimensional; on the cone the first eigenvalue vanishes, $\varepsilon_{\mathrm{fop},+}$ joins the kernel, the rank falls by one and the cokernel becomes two-dimensional, while the second eigenvalue is $-2\nu_\Phi$, non-zero at every non-zero wave number.

The first two rows were checked on one hundred random frequency points each, rank by singular value decomposition at a tolerance of $10^{-9}$ and cokernel dimension as $4-r$; the last two are exact. No intermediate rank occurs: over the hundred sample points of each forward kind the rank took exactly one value, so there is no third stratum between the cone and its complement — one branch crosses zero, and the rank drops by one.

The domain is the forward cone: $\nu_t^{\prime}\ge0$ and $\nu_\Phi>0$, which is what $\nu_t^{\prime}=E/(hc)$ with $E>0$ and non-zero momentum give; neither restriction is cosmetic, since at negative energy the drop happens at $\nu_t^{\prime}=-\nu_\Phi$ with the other circular direction lost.

### 4. The eigenvalues carry the shell, and the conjugate kills the other direction

The product $(\nu_t^{\prime}-\nu_\Phi)(\nu_t^{\prime}+\nu_\Phi)=\nu_t^{\prime2}-\nu_\Phi^2=-\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}$, so the determinant of the symbol on the transverse plane is minus the quaternion norm; the mass shell is therefore also the vanishing of one eigenvalue plus a fixed offset. So the dispersion relation is met twice: as a level set of a norm and as the vanishing locus of one eigenvalue of the symbol's action on amplitude directions — the second being finer, because it names the direction.

On the cone the second eigenvalue is $-2\nu_\Phi$, so exactly one circular direction disappears from the image and the rank drops by exactly one. At $\nu_t^{\prime}=\nu_\Phi=5$ with $\vec\nu_\Phi=5\vec u_\Phi$, the image of $\varepsilon_{\mathrm{fop},+}$ is zero to machine precision and the image of $\varepsilon_{\mathrm{fop},-}$ is $-10\varepsilon_{\mathrm{fop},-}$, the value the formula gives.

The conjugate symbol kills the other direction: on the cone $i\tilde\Upsilon_\Phi^{\natural}\varepsilon_{\mathrm{fop},-}=0$ and $i\tilde\Upsilon_\Phi^{\natural}\varepsilon_{\mathrm{fop},+}=-2\nu_\Phi\varepsilon_{\mathrm{fop},+}$, with residual $3.6\times10^{-16}$ over the hundred sample points. So the two conjugate symbols have complementary one-dimensional kernels on the cone and their direct sum is the transverse plane; an equation written with $\tilde\nabla_\Phi$ and one with $(\tilde\nabla_\Phi)^{\natural}$ do not select the same circular direction.

The two circular directions are null in the algebra's own sense: $\varepsilon_{\mathrm{fop},+}^2=\varepsilon_{\mathrm{fop},-}^2=0$ to a residual of $2.4\times10^{-16}$ over the hundred sample points — the algebra's form of the isotropic circular polarisation vector. A null element of the vector part is a zero divisor there, and the zero-divisor cone is the object the quantum articles use as the state module, which is why the annihilated direction sits on the corpus's state cone.

### 5. The lost direction is circular, not longitudinal

The direction the symbol loses on the cone is $\varepsilon_{\mathrm{fop},+}$, a transverse circular direction — not the longitudinal one a reader expects, because the textbook removes the longitudinal direction by a residual local transformation. The two statements are consistent and the difference is what is counted: the textbook counts states after the representative quotient, the rank counts amplitude directions before it; the longitudinal direction is removed in both cases, but by different bookkeeping.

What that buys: the usual presentation gives the massless count as one subtraction from four; here there is exactly one subtraction, and it happens on one surface — the rank falls by one on the cone and by nothing anywhere else.

### 6. Three counts, one rank, and what the count does not derive

The massive field counts three: it sits off the cone at every wave number, since $\nu_t^{\prime2}=\nu_\Phi^2+\nu_m^2$ with $\nu_m\neq0$ gives $\nu_t^{\prime}>\nu_\Phi$ strictly, so the symbol is injective on the vector part. The massless field counts two: it sits on the cone, the kernel is one complex line $\varepsilon_{\mathrm{fop},+}$, and the loss is exactly one circular polarisation — the Proca article's two by a different bookkeeping, and the agreement is the useful part, since a reader who distrusts the connection argument can count the rank.

The graviton counts two by a different mechanism: it is not a vector field, so this rank is not its rank; the count comes from the transverse-traceless projector on the symmetric square, whose rank the graviton article computes as $6-4=2$. What the two cases share is the shape of the answer, not the mechanism: in both, a count of degrees of freedom is the rank of one map on one carrier, and the carrier is fixed by the algebra before any dynamics is written.

What the count does not derive: no local invariance (the rank drop is not a symmetry statement, which is an input of the Maxwell and Proca articles), no Higgs mechanism (the passage from three to two is a discontinuity, and the Stueckelberg field that makes it continuous is elsewhere), and no value of a mass (the cone is $\nu_t^{\prime}=\nu_\Phi$ while the mass shell is $\nu_t^{\prime2}=\nu_\Phi^2+\nu_m^2$, and the rank distinguishes the surfaces without choosing one).

The duality: on the wave side the rank is the dimension of the image of the symbol; on the particle side it is the number of polarisation states; the cone is where the switch changes its answer, so the duality holds one number per frequency point. Limits: the count is of complex amplitude directions on one carrier, for a constant-coefficient operator, and it says nothing about a state or about propagation; the handedness labels are the photon article's and are not assigned here.

## Five-Sentence Summary

1. The symbol of the gradient on the vector part is the helicity multiplication shifted by the energy wave number, so its eigenvalues on the circular pair are $-\nu_t^{\prime}\pm\nu_\Phi$.
2. The rank is three off the cone and two on it, the drop being exactly one circular direction, with no intermediate rank anywhere between the strata.
3. The product of the eigenvalues is minus the quaternion norm, which makes the mass shell the vanishing locus of one eigenvalue, and the conjugate symbol annihilates the other circular direction.
4. The lost direction is circular rather than longitudinal, the textbook's longitudinal removal being a different bookkeeping, and the two circular directions are null with squares zero to $2.4\times10^{-16}$.
5. The massive field counts three, the massless two, and the graviton two by a projector rather than a rank — while the rank itself derives no local invariance, no Higgs mechanism and no mass value.

## One-Sentence Version

The count of degrees of freedom is the rank of the shifted helicity symbol on the vector part — three off the light cone, two on it — so the integer is per frequency point, and the direction lost on the cone is one circular polarisation.

## What This Simplification Omits

- The conventions section in full, the proof that the vector part is the carrier, the derivation of the diagonal basis, the section on the duality in full, the eight limits listed in the original, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the shifted-helicity identity with its $2.9\times10^{-16}$ check; the eigenvalues and the longitudinal image with the $3.6\times10^{-16}$ checks; the $3$–$4$–$5$ worked point; the three uses of the three directions; the full strata table with the SVD tolerance $10^{-9}$; the no-intermediate-rank statement; the forward-cone domain and the negative-energy behaviour; the determinant identity and the mass-shell reading; the $\nu_t^{\prime}=\nu_\Phi=5$ check with $-10$; the conjugate symbol with $3.6\times10^{-16}$; the null squares with $2.4\times10^{-16}$; the circular-versus-longitudinal point; the three counts including the graviton's $6-4=2$; and the three things the count does not derive.
