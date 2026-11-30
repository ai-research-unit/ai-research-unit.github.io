# __The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework's scalar is one complex central field whose every invariant potential is a function of $\rho=\mathrm{Sc}(\tilde{\Xi}^*\tilde{\Xi})=|\xi|^2$ alone, its one-loop correction is likewise a function of $\rho$ alone because the fluctuation operator has central coefficients, and setting the tree-level scale $v_0=0$ then produces a radiatively generated minimum at $\langle\rho\rangle=\mu^2\exp(-\frac12-\varpi_{\mathrm{cpl}}/(4B))$ with coefficient $B=\frac{1}{64\pi^2}(12\varkappa^4+\frac52\varpi_{\mathrm{cpl}}^2)>0$.

**Symbols:** $\tilde{\Xi}=\xi e_t\in\mathbb{B}_C$ the central scalar, $\xi$ complex; $\rho=|\xi|^2$ the invariant; $v_0$ the tree-level scale; $\varpi_{\mathrm{cpl}}$ the quartic coupling; $\varkappa$ the central charge; $S^{(2)}$ the fluctuation operator; $\mathcal{H}$ the Hessian; $m_1,m_2$ the two real scalar masses; $M_A$ the connection mass; $B$ the one-loop coefficient; $\mu$ the renormalization scale; $m_h$ the radial (Higgs) mass.

## The Load-Bearing Ideas

### 1. The invariant, the symmetry, and the centrality of the correction

The scalar sector is a single complex central field, and its symmetry is the $*$-unitary part of the centre: the potential is $V(\tilde{\Xi})=V(\rho)$ with $\rho=\mathrm{Sc}(\tilde{\Xi}^*\tilde{\Xi})=|\xi|^2$, an arbitrary function of the single invariant, invariant under the central phase $\xi\mapsto\exp(i\theta_{\mathrm{cen}})\xi$.

The one-loop correction is the same kind of object: the fluctuation operator $S^{(2)}[\xi_c]=-\Box_\Phi+\mathcal{H}(\rho_c)$ has central coefficients, so it commutes with the central phase, its determinant depends on the background only through $\rho_c$, and the correction is a single real function of $\rho$ — this is the framework's own contribution, not the loop machinery.

### 2. The field content fixes the coefficient

The Hessian is $\mathcal{H}=\frac{\varpi_{\mathrm{cpl}}}{2}\binom{3\rho_c-v_0^2\ \ 0}{0\ \ \rho_c-v_0^2}$ at the background $\xi_2=0$, so the two real components have $m_1^2(\rho)=\frac{\varpi_{\mathrm{cpl}}}{2}(3\rho-v_0^2)$ and $m_2^2(\rho)=\frac{\varpi_{\mathrm{cpl}}}{2}(\rho-v_0^2)$; at the classical vacuum these are the radial mass $\varpi_{\mathrm{cpl}}v_0^2$ and the Goldstone mass $0$, the latter cancelled against the ghost and longitudinal modes in the Landau fixing condition and not counted.

For $v_0=0$ the masses become $m_1^2=\frac{3\varpi_{\mathrm{cpl}}}{2}\rho$ and $m_2^2=\frac{\varpi_{\mathrm{cpl}}}{2}\rho$, each with multiplicity $n=1$. The central connection's kinetic term at constant background produces a Proca mass $M_A^2=2\varkappa^2\rho$. Inserting these and keeping the logarithm of $\rho$:

$$
\mathcal{V}_1(\rho)=\frac{1}{64\pi^2}\left[3(2\varkappa^2\rho)^2+\left(\frac{3\varpi_{\mathrm{cpl}}}{2}\rho\right)^2+\left(\frac{\varpi_{\mathrm{cpl}}}{2}\rho\right)^2\right]\ln\frac{\rho}{\mu^2}+\cdots=B\,\rho^2\ln\frac{\rho}{\mu^2}+\cdots,
$$

with $B=\frac{1}{64\pi^2}(12\varkappa^4+\frac52\varpi_{\mathrm{cpl}}^2)$ — the connection loop giving $12\varkappa^4$, the two scalar loops giving $\frac94\varpi_{\mathrm{cpl}}^2+\frac14\varpi_{\mathrm{cpl}}^2=\frac52\varpi_{\mathrm{cpl}}^2$, and the scheme constants entering only the terms without the logarithm. The coefficient is positive for every real $\varkappa$ and $\varpi_{\mathrm{cpl}}$.

### 3. The mechanism: a scale from no scale

With $v_0=0$ the classical potential $\frac{\varpi_{\mathrm{cpl}}}{4}\rho^2$ is scale-invariant, and the renormalized one-loop potential is

$$
\mathcal{V}_\text{eff}(\rho)=\frac{\varpi_{\mathrm{cpl}}}{4}\rho^2+B\,\rho^2\ln\frac{\rho}{\mu^2}+\cdots
$$

with the omitted terms scheme-dependent constants times $\rho^2$ and higher powers, which affect neither the existence nor the leading location of the minimum.

The point $\rho=0$ is stationary for every $\varpi_{\mathrm{cpl}}$ and $B$; the second stationarity condition $\ln(\langle\rho\rangle/\mu^2)=-\frac12-\varpi_{\mathrm{cpl}}/(4B)$ gives

$$
\langle\rho\rangle=\mu^2\exp\left(-\frac12-\frac{\varpi_{\mathrm{cpl}}}{4B}\right).
$$

At that point the curvature is $\frac{d^2\mathcal{V}_\text{eff}}{d\rho^2}(\langle\rho\rangle)=2B>0$, so it is a minimum whenever $B>0$, which the field content guarantees; the origin's curvature is driven negative by the logarithm, so $\rho=0$ is a local maximum. The value there is $\mathcal{V}_\text{eff}(\langle\rho\rangle)=\langle\rho\rangle^2[\frac{\varpi_{\mathrm{cpl}}}{4}+B\ln\frac{\langle\rho\rangle}{\mu^2}]=\langle\rho\rangle^2[\frac{\varpi_{\mathrm{cpl}}}{4}-\frac{B}{2}-\frac{\varpi_{\mathrm{cpl}}}{4}]=-\frac{B}{2}\langle\rho\rangle^2<0$, so the broken vacuum lies below the symmetric one.

Three consequences: dimensional transmutation, the minimum depending on the dimensionless couplings only through $\varpi_{\mathrm{cpl}}/B$ and being exponentially small; the radial mass $m_h^2=\frac{d^2\mathcal{V}}{d\xi_1^2}=\frac{d^2\mathcal{V}_\text{eff}}{d\rho^2}(\rho)\cdot2\rho=4B\langle\rho\rangle$, of the same radiatively generated order as the vacuum value; and for $\varpi_{\mathrm{cpl}}\ll\varkappa^2$ the minimum dominated by the connection loop, $\ln(\langle\rho\rangle/\mu^2)\approx-\varpi_{\mathrm{cpl}}/(4B)\approx-\frac{4\pi^2\varpi_{\mathrm{cpl}}}{3\varkappa^4}$, the standard Coleman–Weinberg relation.

The stability condition must be read with the mechanism: at large $\rho$ the logarithm dominates the quartic, so with $B>0$ the potential is bounded below, and the same coefficient that permits the breaking secures the bound.

### 4. The scale dependence, and the caution about it

The potential depends on $\mu$ explicitly through the logarithms and implicitly through $\varpi_{\mathrm{cpl}}(\mu)$ and $\varkappa(\mu)$; the explicit part is local, $\mu\frac{\partial}{\partial\mu}(B\rho^2\ln\frac{\rho}{\mu^2})=-2B\rho^2$ at fixed couplings, and the two dependences cancel order by order as the Callan–Symanzik equation

$$
\left[\mu\frac{\partial}{\partial\mu}+\beta_{\varpi_{\mathrm{cpl}}}\frac{\partial}{\partial\varpi_{\mathrm{cpl}}}+\beta_\varkappa\frac{\partial}{\partial\varkappa}-\gamma_\rho\,\rho\frac{\partial}{\partial\rho}\right]\mathcal{V}_\text{eff}=0
$$

states, up to the conformal anomaly, a higher-order effect for this sector. The framework's contribution is again centrality, which makes the anomalous dimension a single number rather than a matrix.

The caution: $\langle\rho\rangle=\mu^2\exp(-\frac12-\varpi_{\mathrm{cpl}}/(4B))$ is not a prediction of a number — it is the statement that the minimum is where the running coupling satisfies a definite condition, and quoting the minimum at one $\mu$ with couplings at another is meaningless.

## Five-Sentence Summary

1. The central scalar's potential and its one-loop correction are both functions of the single invariant $\rho=|\xi|^2$, because the fluctuation operator is central.
2. The field content — two real scalar modes with masses $\frac{\varpi_{\mathrm{cpl}}}{2}(3\rho-v_0^2)$ and $\frac{\varpi_{\mathrm{cpl}}}{2}(\rho-v_0^2)$, plus the connection with $M_A^2=2\varkappa^2\rho$ — fixes the coefficient $B=\frac{1}{64\pi^2}(12\varkappa^4+\frac52\varpi_{\mathrm{cpl}}^2)>0$.
3. With $v_0=0$ the classically scale-free potential acquires a minimum at $\langle\rho\rangle=\mu^2\exp(-\frac12-\varpi_{\mathrm{cpl}}/(4B))$ where the curvature is $2B>0$ and the value is $-\frac{B}{2}\langle\rho\rangle^2<0$.
4. That is dimensional transmutation, with the radial mass $m_h^2=4B\langle\rho\rangle$ of the same radiatively generated order, and for $\varpi_{\mathrm{cpl}}\ll\varkappa^2$ the standard relation $\ln(\langle\rho\rangle/\mu^2)\approx-\frac{4\pi^2\varpi_{\mathrm{cpl}}}{3\varkappa^4}$.
5. Scale dependence cancels order by order and the relation is a condition on the running coupling, not a number, while the loop integral and its regularization are imported rather than native.

## One-Sentence Version

Because the framework's scalar sector is one complex central field and its fluctuation operator is central, the effective potential is a function of $\rho=|\xi|^2$ alone, and with $v_0=0$ the one-loop coefficient $B=\frac{1}{64\pi^2}(12\varkappa^4+\frac52\varpi_{\mathrm{cpl}}^2)$ generates a minimum at $\mu^2\exp(-\frac12-\varpi_{\mathrm{cpl}}/(4B))$ with $m_h^2=4B\langle\rho\rangle$ — dimensional transmutation with the field content fixed by the framework and the loop machinery imported.

## What This Simplification Omits

- The introduction's three-way division of findings, the companion-article list, the derivation of the tree-level potential and vacuum manifold, the general form of the one-loop term and its proper-time representation, the discussion of $\mathrm{SU}(2)$ carrier multiplicities, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the invariant potential and the centrality argument; the Hessian and both field-dependent masses with the Goldstone cancellation; the $v_0=0$ masses with multiplicities; the Proca mass; the full coefficient computation with $12\varkappa^4$ and $\frac52\varpi_{\mathrm{cpl}}^2$; the effective potential; the stationarity condition, the minimum, the curvature $2B$, the negative vacuum value and the maximum at the origin; dimensional transmutation with $\varpi_{\mathrm{cpl}}/B$; $m_h^2=4B\langle\rho\rangle$; the connection-dominated limit with $-\frac{4\pi^2\varpi_{\mathrm{cpl}}}{3\varkappa^4}$; the boundedness remark; the explicit scale derivative and the Callan–Symanzik equation; the anomalous dimension remark; and the caution against quoting a number.
