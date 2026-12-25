# __Central Extensions of the Material Lie Algebra: $H^2(\mathfrak{u}(2);\mathbb{R})=0$ and the Parity Lock Outside It (simplified)__

----> <a href="../articles_physics/central-extensions-of-the-material-lie-algebra-and-the-parity-lock.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the material Lie algebra $\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$ the cohomology with trivial real coefficients is $\Lambda(\eta_1)\otimes\Lambda(\omega_3)$, so $H^2(\mathfrak u(2);\mathbb R)=0$ and every continuous central extension by $\mathbb R$ splits. The parity lock $q\equiv2j\pmod2$ is not a Lie-algebra cohomology class: it is the character condition on the kernel $\{\pm(1,I)\}$ of the group quotient $\mathrm U(2)=(\mathrm U(1)\times SU(2))/\mathbb Z_2$. The degree-three generator $K(x,[y,z])$ is representation-independent, while the gauge-anomaly coefficient is a representation-dependent trace.

**Symbols:** a $2$-cocycle is an alternating bilinear $\omega:\mathfrak g\times\mathfrak g\to\mathbb R$ obeying $\omega([x,y],z)+\omega([y,z],x)+\omega([z,x],y)=0$; a coboundary is $\omega(x,y)=\lambda([x,y])$ for $\lambda\in\mathfrak g^{*}$; $H^2=\ker d/\operatorname{im}d$; $\mathfrak z=i\mathbb R e_t$ is the centre.

## The Load-Bearing Ideas

### 1. The cohomology of $\mathfrak u(2)$

$$
H^\bullet(\mathfrak u(2);\mathbb R)=\Lambda(\eta_1)\otimes\Lambda(\omega_3),\qquad
\dim H^0=1,\ \dim H^1=1,\ \dim H^2=0,\ \dim H^3=1,\ \dim H^4=1,\ H^n=0\ (n\ge5).
$$

For a direct sum the cohomology is the tensor product: the abelian $\mathfrak u(1)$ contributes $\Lambda(\eta_1)$ with $\eta_1$ in degree $1$ and zero differential; $\mathfrak{su}(2)$ contributes $\Lambda(\omega_3)$ with the Killing-cocycle generator $\omega_3(x,y,z)=K(x,[y,z])$ in degree $2\cdot1+1=3$ (rank one, Weyl exponent one). Hence $H^2=0$.

For a reductive $\mathfrak g=\mathfrak s\oplus\mathfrak z$ with $\mathfrak s$ semisimple and $\mathfrak z$ abelian, $H^2=H^2(\mathfrak s)\oplus(H^1(\mathfrak s)\otimes H^1(\mathfrak z))\oplus\Lambda^2\mathfrak z^{*}$: the first vanishes by Whitehead, the second because $H^1(\mathfrak s)=0$, and the third has dimension $d(d-1)/2$ for $d=\dim\mathfrak z$. At $d=1$ all three vanish, so the same conclusion holds for $\mathfrak u(1,1)$ and $\mathfrak{gl}_2(\mathbb R)$. The dimension of the centre is the whole reason: for two independent central directions the class is the antisymmetric pairing of the central generators and the corresponding extension is the Heisenberg Lie algebra; the material sector of $\mathbb C^n$ with coordinatewise conjugation is $i\mathbb R^n$, with $H^2=\Lambda^2(\mathbb R^n)^{*}\neq0$ for $n\ge2$.

### 2. What a central extension would add to the physics

A continuous central extension by $\mathbb R$ would add a fifth abelian gauge direction with an infinitesimal transformation proportional to a commutator of generators. The framework's algebra is $\mathfrak u(2)=\mathbb R(ie_t)\oplus\mathfrak{su}(2)$; the split is a direct sum, hence the split extension, and the central phase $ie_t$ is an element of the algebra and not an added generator. The vanishing of $H^2$ says that there is no second, hidden continuous abelian direction with a nontrivial cocycle. The degree-three class $\omega_3=K(x,[y,z])$ is the obstruction that would allow a nontrivial central extension of the loop algebra or a higher-group structure; its cochain complex is a complex because the Jacobi identity is inherited from associativity, which is the point the BRST differential uses.

### 3. The discrete quotient and the parity lock

$$
\mathrm U(2)=\frac{\mathrm U(1)\times SU(2)}{\{\pm(1,I)\}}.
$$

A representation of the cover $\mathbb R\times SU(2)$ with spin $j$ and central charge $q$ descends to $\mathrm U(2)$ exactly when $q\equiv2j\pmod2$: the kernel element $(-1,-I)$ acts by $(-1)^q(-1)^{2j}=(-1)^{q+2j}$, which is $1$ precisely under that condition. The kernel is discrete, so the extension $1\to\mathbb Z_2\to \mathrm U(1)\times SU(2)\to\mathrm U(2)\to1$ is classified by $H^2(\mathrm U(2);\mathbb Z_2)$ in group cohomology and not by Lie-algebra cohomology with real coefficients: differentiating at the identity gives $\mathfrak u(2)$ on both sides, so no Lie-algebra class can detect the kernel. For the algebra alone, spin $j\in\tfrac12\mathbb Z_{\ge0}$ and charge $q$ are independent; the half-integer-spin representations of $\mathfrak{su}(2)$ are representations of the algebra and of the cover. The lock is imposed only when the representation must be single-valued on the quotient, so a carrier carries the extra global datum of being a module of the algebra or of the quotient.

### 4. The degree-three class and the anomaly coefficient

The gauge-anomaly coefficient is the symmetric trilinear form $\operatorname{tr}_R(T^a\{T^b,T^c\})$, evaluated in the representation $R$ of the chiral fermions. It is representation-dependent and symmetric for one irreducible representation, and it is not a class in the cohomology of $\mathfrak u(2)$ with trivial coefficients. The generator of $H^3=\mathbb R$ is the Killing cocycle $K(x,[y,z])$, built from the bracket and an invariant form and representation-independent. The vanishing of $H^2$ says that no continuous central extension exists; it does not say that a gauge anomaly cancels. The $\mathfrak{su}(2)$ factor has no cubic Casimir, so its triangle coefficient vanishes for one representation; the central $\mathrm U(1)$ has a cubic trace that cancels only with vector-like content.

## Five-Sentence Summary

1. For $\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$ the trivial-coefficient cohomology is $\Lambda(\eta_1)\otimes\Lambda(\omega_3)$, with dimensions $1,1,0,1,1$ in degrees $0$ to $4$, hence $H^2=0$.
2. Every continuous central extension of $\mathfrak u(2)$ by $\mathbb R$ splits, because for reductive $\mathfrak g=\mathfrak s\oplus\mathfrak z$ one has $H^2\cong\Lambda^2\mathfrak z^{*}$ of dimension $d(d-1)/2$, which vanishes at $d=1$; with two central directions it is the Heisenberg extension.
3. The central direction $ie_t$ is an element of the algebra, not an extension, so there is no hidden continuous abelian gauge direction.
4. The parity lock $q\equiv2j\pmod2$ is the central character on the kernel $\{\pm(1,I)\}$ of the quotient $\mathrm U(2)$, a discrete group statement invisible to the Lie algebra.
5. The degree-three generator $K(x,[y,z])$ is representation-independent, while the anomaly coefficient $\operatorname{tr}_R(T^a\{T^b,T^c\})$ is a representation-dependent symmetric trace and the vanishing of $H^2$ does not imply anomaly cancellation.

## One-Sentence Version

The material algebra has $H^2=0$ so no continuous central extension exists, while the parity lock is a character condition on a discrete group quotient and the anomaly coefficient is a representation-dependent trace rather than a Lie-algebra class.

## What This Simplification Omits

- The full introductions and companion lists, the proofs of the Künneth and Whitehead steps, the discussion of higher coefficients and non-real extensions, the BRST and anomaly cross-link paragraphs in full, the failure-loci section, the summary, the notation table and the further reading.

Kept: the cohomology algebra and the dimension list; the reductive $H^2$ formula and the centre-dimension reason; the Heisenberg and $\mathbb C^n$ counterexamples; the extension-versus-element distinction; the quotient, kernel and character proof; the group-cohomology versus Lie-cohomology separation; the independence of spin and charge on the algebra; the degree-three class and the full distinction from the anomaly coefficient.
