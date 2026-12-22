# __The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy (simplified)__

----> <a href="../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** What composes is the module, not the element: one qubit has three parameters, two have fifteen, and nine of them are correlations no biquaternion element can carry. The tensor product is $M_4(\mathbb{C})$, the sector label dies there, four corners collapse to two, and the resulting entropy chain is closed-form.

## The Load-Bearing Ideas

### 1. The count that ends the element route

One qubit: $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$, three parameters. Two qubits: a trace-one positive element of $M_4(\mathbb{C})$, fifteen parameters — six in the two marginals and **nine in the correlations**. The algebra's Hermitian slice has four. So two systems leave $\mathbb{B}$ for its tensor power, and the price is stated exactly: no element, no product and no trace of the four-dimensional algebra carries the nine.

### 2. The quotient forces the identification

$$
\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}=\bigl(\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}\bigr)\big/\bigl(i\otimes e_t-e_t\otimes i\bigr)\cong M_4(\mathbb{C}),
$$

real dimension thirty-two, central simple of degree four. One relation only — and it does not merely allow the two imaginary units to be identified, it forces every element carrying one to carry the other.

### 3. The partial star does not descend

On the defining relation the star of the first factor gives $-2i\,\mathrm I_4\ne0$. So there is no per-subsystem conjugation, hence no per-subsystem sector label. The total star does descend, because its two sign changes cancel.

### 4. The corner collapse

In the quotient $i\otimes i=-\mathrm I_4$, hence

$$
(i\vec e_{\imath})\otimes(i\vec e_{\imath})=-\vec e_{\imath}\otimes\vec e_{\imath} .
$$

Material-times-material is minus informational-times-informational, and the two mixed corners coincide up to sign: four corners onto two, $2^{n-1}$ in general. A product of two sector pictures gives one global bit, not four labels.

### 5. Four of eight candidates are states

Positivity of $\tilde\Pi_\epsilon=\tfrac14(e_t\otimes e_t+\sum_{\imath}\epsilon_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$ requires $\epsilon_1\epsilon_2\epsilon_3=+1$ — the four characters of the Klein four-group. Those four are idempotent, orthogonal, of unit trace and complete: the Bell basis. The other four have spectrum $(-\tfrac12,\tfrac12,\tfrac12,\tfrac12)$.

### 6. The bit is frozen, not lost

Over $\mathbb{R}$ the product splits by $\mathsf J=i\otimes i$ into $u,v$; in the complex quotient $\mathsf J=-1$. So the central bit survives as a frozen companion, not as a hidden label.

### 7. The reduction is blind and the concurrence is a form

Every candidate — state or not — reduces to $\tfrac12e_t$. With $\tilde\Xi=\sum c_{jk}\vec e_j\otimes\vec e_k$,

$$
\omega\otimes\omega(\tilde\Xi,\tilde\Xi)=2\det c ,
$$

of inertia $(2,2)$; under a global phase it scales by $e^{2i\theta}$ and an expectation does not, so **the concurrence is not an observable**.

### 8. Three systems need degree four

$(\omega^{\otimes n})^{\mathsf T}=(-1)^n\omega^{\otimes n}$ vanishes at $n=3$, so no quadratic invariant separates classes. The first is Cayley's quartic, $\tau=4|\operatorname{Hdet}|$: GHZ has $C_{AB}=0$, $4\det\rho_A=1$, $\tau=1$; $W$ has $C_{AB}=\tfrac23$, $4\det\rho_A=\tfrac89$, $\tau=0$.

### 9. The centre is selected five times

The corpus calls $\mathbb{C}e_t$ "the classical sector". Five structures the algebra carries anyway all select that same line: the **commutant** (compatible with every observable); the **fixed set of every inner automorphism** (nothing a symmetry can move); the **common kernel of the inner derivations** $\operatorname{ad}_Q$; **factorisation of the plain form** — $2\operatorname{Sc}(QX)=2\operatorname{Sc}(Q)\operatorname{Sc}(X)$, the algebraic form of "no correlations", i.e. a classical observable's joint expectation factors; and the **scalar matrices** in $M_2(\mathbb{C})$, where the left and right regular representations coincide. **Four independent pieces of structure landing on one line is what makes the name canonical**: another line would fail at least four of the five.

**And the line is minimal by arithmetic.** A central idempotent is $ce_t$ with $c^{2}=c$, so only $0$ and $e_t$. Since $\mathbb{B}$ is central simple, there is **no non-trivial central projection, hence no intrinsic superselection**: a sector is *by definition* a central projection. The material/informational split is the $\pm1$ eigenspace split of the involution, and $\mathbb{B}_\Psi$ is not even a subalgebra — $(Q_1Q_2)^*=Q_2Q_1$ equals $Q_1Q_2$ only when they commute. **A grading mixed by multiplication cannot label a sector.** This is the same conclusion the antilinear obstruction reaches from the module side: two roads, one trivial centre.

### 10. Monogamy is one marginal's budget

$$
C_{AB}^2+C_{AC}^2+|\vec s_A|^2\le1
$$

on three hundred random states, saturating exactly at GHZ and $W$; saturation is the vanishing of the hyperdeterminant. Relative entropy is closed-form in the Bloch vectors ($0.6046559092$ against $0.7233102495$ on a generic pair); strong subadditivity is strict by $\log2=0.693147$ on GHZ; the replica moments are power sums with $Z_n=\cos^{2n}\theta+\sin^{2n}\theta$ and $S_A=h(\cos^2\theta)$ ($0.4255547593$ at $\theta=0.4$); and the area law is the bound $S_A\le|\partial A|\log2$ — one bit per cut — attained by a chain of Bell pairs.

**Why relative entropy and not the von Neumann entropy**, and the closed form's three properties. The von Neumann entropy is the relative entropy's value at $\mathrm I/\dim$, so relative entropy is the more general object; it is also **monotone**, which is what strong subadditivity is read off, and **the only one of the two defined on a type III local algebra**, where there is no trace and therefore no density matrix. The closed form is **not a function of the Bloch distance alone** — two pairs at the same separation but different radii or directions differ, because $r$, $r'$ and the angle all enter — and it is **manifestly asymmetric**, the binary-entropy term depending on $r$ alone. Near coincidence $S=\lvert\delta\vec s\rvert^{2}/\bigl(2(1-r^{2})\bigr)+O(\lvert\delta\rvert^{3})$, so **a nearly pure state is distinguished divergingly well**, the $1-r^{2}$ of the logarithm, the quadratic coefficient and the zero-divisor cone being one gap seen three times.

## What the Article Does Not Claim

- No new inequality. Every inequality quoted is standard; the contribution is the closed form and the reading.
- No claim that the choice of relative entropy is a convention: it is forced by monotonicity, and in the relativistic instance by the absence of a trace.
- No derivation of the area law's coefficient, and no geometry.
- No sector structure in the strict sense: in the finite algebra the split is a grading, the centre is $\mathbb{C}\mathrm I$, and genuine superselection needs the infinite-volume limit.
- No answer to the family question: a generation number can be neither a tensor index without a second factor nor a central projection with a trivial centre.

## Five-Sentence Summary

1. Two systems compose through the module, and the counting $3\to15$ with nine correlations is what forbids the element route.
2. The complex tensor product is $M_4(\mathbb{C})$, and its single quotient relation forces the two central scalars to be one.
3. The partial star fails to descend, so no per-subsystem sector label exists, and the four corners collapse to $2^{n-1}$ by one identity.
4. Positivity of a two-qubit state is the Klein-four character condition, and the four survivors are the Bell projectors; the central bit is frozen, not lost.
5. Entanglement is then a determinant of inertia $(2,2)$ rather than an observable, and the entropy chain above is closed-form, with the area law as the bound $S_A\le\lvert\partial A\rvert\log2$ — one bit per cut.
