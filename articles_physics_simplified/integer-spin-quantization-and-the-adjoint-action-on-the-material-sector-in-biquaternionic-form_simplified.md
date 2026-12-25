# __Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/integer-spin-quantization-and-the-adjoint-action-on-the-material-sector-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The rotation algebra acts on the material sector as inner derivations — the adjoint action $\frac12\mathrm{ad}_{i\vec e_k}a$ — and on the three-dimensional vector part $V$ it is exactly the spin-one representation, with Casimir $2=s(s+1)$ and eigenvalues $\pm1,0$, so the material sector splits into a spin-$0$ piece and a spin-$1$ piece, higher integer spins are symmetric traceless tensor powers of $V$, and the fields quantize with commutators carrying $2s+1$ oscillators per momentum.

**Symbols:** $\mathbb B$, $\mathbb B_\Phi$ the material sector, $V$ its vector part, so $\mathbb B_\Phi=\operatorname{span}_{\mathbb R}\{ie_t\}\oplus V$ with real dimensions $1$ and $3$; $\mathrm{ad}_{i\vec e_k}a$ the inner derivation, $\tilde S_{\Psi,\mathrm{adj},k}=\frac12\mathrm{ad}_{i\vec e_k}a$ the Hermitian generator, $I_3$ the $3\times3$ identity; $\varepsilon_{\pm}=(\vec e_x\pm i\vec e_y)/\sqrt2$, $\varepsilon_0=\vec e_z$ the weight basis; $\tilde L_{\imath}=(\vec r\times\vec p)_{\imath}$ the orbital generator; $s$ the spin, $2s+1$ the multiplet dimension; $p_{\imath}$ the momentum, $\mu$ the mass, $\vec u_p$ the momentum direction, $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$ the helicity; $A_{\jmath_\Phi}^{2}=\frac{1}{2\omega_{\vec p}}$ the mode amplitude squared, $\omega_{\vec p}$ the frequency, $h$ the action quantum; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $a_{\mathrm{fop},r},a^{\dagger}_{\mathrm{fop},r}$ the mode operators with polarization labels $\xi_r$; $Ξ_{\mathrm{fop}}$ the field operator.

## The Load-Bearing Ideas

### 1. The generators are inner derivations, and they preserve the material sector

A rotation quaternion is $*$-unitary, $QQ^{*}=e_t$, so its inner automorphism is the adjoint action, and the generators are $\tilde S_{\Psi,\mathrm{adj},k}=\frac12\mathrm{ad}_{i\vec e_k}a$. Since $ie_t$ is central, $\mathrm{ad}_{i\vec e_k}a(ie_t)=0$: the imaginary scalar direction is invariant, while on the vector units $\mathrm{ad}_{\vec e_z}(\vec e_x)=2\vec e_y$, $\mathrm{ad}_{\vec e_z}(\vec e_y)=-2\vec e_x$, $\mathrm{ad}_{\vec e_z}(\vec e_z)=0$ and cyclically, giving $\tilde S_{\Psi,\mathrm{adj},3}\vec e_x=i\vec e_y$, $\tilde S_{\Psi,\mathrm{adj},3}\vec e_y=-i\vec e_x$, $\tilde S_{\Psi,\mathrm{adj},3}\vec e_z=0$. The result is the decomposition $\mathbb B_\Phi=\operatorname{span}_{\mathbb R}\{ie_t\}\oplus V$ of real dimensions $1$ and $3$, with the adjoint action real on $V$. The factor $\frac12$ is the Hermitian normalisation and not a half-angle, since $\mathrm{ad}_{\vec e_k}a$ acts as $v\mapsto2\vec e_k\times v$ on the vector part.

### 2. The commutators, the Casimir, and the matrices

Because $\mathrm{ad}$ is a Lie algebra homomorphism, $[\tilde S_{\Psi,\mathrm{adj},i},\tilde S_{\Psi,\mathrm{adj},j}]=i\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{adj},k}$, verified to machine precision on the three-dimensional representation, and $\tilde S_{\Psi,\mathrm{adj}}^{2}=2I_3$ with residual zero. The value $2=s(s+1)$ at $s=1$ is the algebraic statement that the adjoint action on $V$ is the spin-one representation, and $2s+1=3$ is the dimension of $V$. In the basis $(\vec e_x,\vec e_y,\vec e_z)$ the generators are the standard Cartesian spin-one matrices, obtained by applying $\frac12\mathrm{ad}_{i\vec e_k}a$ to the units and reading coefficients.

### 3. The weight basis, and the third power's identity

The complex combinations $\varepsilon_+=(\vec e_x+i\vec e_y)/\sqrt2$, $\varepsilon_-=(\vec e_x-i\vec e_y)/\sqrt2$, $\varepsilon_0=\vec e_z$ satisfy $\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_+=\varepsilon_+$, $\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_-=-\varepsilon_-$, $\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_0=0$, with the eigenvalues $\pm1,0$ confirmed directly. Equivalently $\tilde S_{\Psi,\mathrm{adj},3}$ satisfies its own cubic identity $(\tilde S_{\Psi,\mathrm{adj},3})^{3}-\tilde S_{\Psi,\mathrm{adj},3}=0$ with residual zero: for spin one the third power of the generator returns it to itself, a property of the three eigenvalues $\pm1,0$ and of no other triplet of distinct integers summing to zero. The shift generators $\tilde S_{\Psi,\mathrm{adj},\pm}=\tilde S_{\Psi,\mathrm{adj},1}\pm i\tilde S_{\Psi,\mathrm{adj},2}$ act as $\tilde S_{\Psi,\mathrm{adj},\pm}\varepsilon_\mp=\pm\sqrt2\,\varepsilon_0$, $\tilde S_{\Psi,\mathrm{adj},\pm}\varepsilon_0=\mp\sqrt2\,\varepsilon_\pm$, $\tilde S_{\Psi,\mathrm{adj},\pm}\varepsilon_\pm=0$, with matrix elements $\sqrt{s(s+1)-m(m\pm1)}=\sqrt2$ up to the phases the displayed basis fixes.

### 4. The triplet is the polarization triad, and the massless case restricts it

The on-shell polarization vectors of a massive spin-one field are three vectors orthogonal to the momentum, and the completeness relation $\sum_{r=1}^{3}\varepsilon_{r\imath}\varepsilon_{r\jmath}=\delta_{\imath\jmath}+\frac{p_{\imath} p_{\jmath}}{\mu^{2}}$ says the triplet spans the spatial polarization space, both sides being rotation-invariant in their indices. For the massless field the helicity operator $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$ has eigenvalues $\pm1$ on the two circular states, and $\tilde S_{\Psi,\mathrm{adj},3}$ restricted to $\operatorname{span}\{\varepsilon_+,\varepsilon_-\}$ is $\mathrm{diag}(+1,-1)$: the helicity states of a massless vector are the $\pm1$ weights of the triplet with the zero weight removed, not a separate two-dimensional representation. The little group of a massless field is the Euclidean group of the transverse plane, and its finite-dimensional representations occurring in nature are labelled by helicity.

### 5. Internal and orbital parts, and general integer spin

A field in the material sector is a map $\tilde\Xi:\mathbb R^{1,3}\to\mathbb B_\Phi$, and the total generators are $\tilde S_{\Psi,\mathrm{tot},k}=\tilde L_{\imath}+\tilde S_{\Psi,k}$ with $\tilde L_{\imath}=(\vec r\times\vec p)_{\imath}$ acting on the argument and $\tilde S_{\Psi,k}$ on the value; the two commute because they act on different slots, and the total generators satisfy the same algebra. The decomposition $\mathbb B_\Phi=\operatorname{span}_{\mathbb R}\{ie_t\}\oplus V$ is thereby the decomposition of the field into a spin-$0$ piece and a spin-$1$ piece under the internal action. For spin $s$ the carrier is the symmetric traceless rank-$s$ tensor space of $V$ of complex dimension $2s+1$, the generator being the sum of single-factor derivations $\tilde S^{(s)}_{\Psi,k}=\sum_{a=1}^{s}I\otimes\cdots\otimes\frac12\mathrm{ad}_{i\vec e_k}a\otimes\cdots\otimes I$, and the additivity across factors is the Leibniz rule in disguise.

| carrier | complex dimension | decomposition |
| --- | --- | --- |
| full tensor square of $V$ | $9$ | $1\otimes1=0\oplus1\oplus2$, i.e. $9=1+3+5$ |
| symmetric square | $6$ | $6=5+1$, the spin-two and spin-zero pieces |
| traceless symmetric square | $5$ | the spin-two carrier |

The trace removal is what reduces the tensor power to the irreducible spin-$s$ piece, imposed by the metric pairing $\langle\cdot,\cdot\rangle=\operatorname{Sc}(\cdot\,{}^{\natural})$ between factors.

### The single-element obstruction

Can one element $\tilde Q=i q_t+p$ of $\mathbb B_\Phi$ carry a spin-$s$ module without a tensor power? The centre line $i\mathbb R e_t$ is fixed by every inner derivation, and the vector part $p$ transforms by rotations, so the orbit of $\tilde Q$ is a sphere of radius $\lvert p\rvert$ in $V$, of real dimension at most $2$ (a point when $p=0$). A single-element orbit therefore cannot be a linear space of dimension $2s+1$ for $s\ge2$: for $s=1$ the orbit of a nonzero $p$ generates the three-dimensional $V$ linearly but does not equal it, and for $s\ge2$ the module has dimension at least $5$, exceeding both $\dim V=3$ and $\dim\mathbb B_\Phi=4$. The single element supplies only the spin-zero line $i\mathbb R e_t$ and the spin-one vector part $V$; for $s\ge2$ the minimal carrier is the tensor power, and the same orbit bound holds in an enlarged $M_n(\mathbb B)$. The question of an element-level carrier inside an enlarged carrier remains open.

### 6. Quantization: commutators, $2s+1$ oscillators, and the two massless states

An integer-spin field is quantized with commutators, not anticommutators, and the mode expansion carries one oscillator pair for each of the $2s+1$ polarizations at each momentum, with $A_{\jmath_\Phi}^{2}=\frac{1}{2\omega_{\vec p}}$ and $\theta_{\mathrm{pwp}}=2\pi p\cdot x=\omega_{\vec p}r_t^{\prime}-\vec p\cdot\vec r$. The mode algebra is $[a_{\mathrm{fop},r}(\vec p),a^{\dagger}_{\mathrm{fop},s}(\vec p^{\,\prime})]=\delta_{rs}h^{3}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ and $[a_{\mathrm{fop},r},a_{\mathrm{fop},s}]=0$, the Fock space is the symmetric algebra over the one-particle space, and the Hamiltonian is normal-ordered. The bracket must be a commutator by the spin–statistics theorem, which the companion article treats in the framework's terms. For massive fields the little group is $\mathrm{SO}(3)$ and all $2s+1$ states are physical with positive norm; for massless fields the little group is the transverse Euclidean group and only the helicity $\pm s$ states survive. What the algebra supplies is the inner derivations as rotation generators, their preservation of the material sector, the invariant vector space, the Casimir and the weight basis; what is imported is the Wigner classification, the little-group analysis, the bosonic oscillator algebra, the Fock construction, normal ordering and the positivity arguments; and what is not supplied is a derivation of why physical fields should live in the adjoint representation rather than another.

## Five-Sentence Summary

1. The rotation group acts on the algebra by inner automorphisms, and the resulting generators preserve the material sector, splitting it into a one-dimensional imaginary-scalar part and a three-dimensional vector part.
2. On that vector part the generators are the standard spin-one matrices with commutators $i\varepsilon_{\imath\jmath\ell}$, Casimir $2=s(s+1)$ and the cubic identity returning the third generator to itself.
3. The weight basis $\varepsilon_\pm,\varepsilon_0$ with eigenvalues $\pm1,0$ is the polarization triad of the massive vector, and the massless helicity states are that triplet with the zero weight removed.
4. Higher integer spins are symmetric traceless tensor powers of the vector part, with dimensions read off $9=1+3+5$ and $6=5+1$, and no single element can carry the spin-$s$ module for $s\ge2$ because an orbit in the material sector has dimension at most two.
5. Quantization uses commutators with $2s+1$ oscillators per momentum, all positive norm when massive and only helicity $\pm s$ when massless.

## One-Sentence Version

The adjoint action of the rotation algebra on the material sector is the spin-one representation with Casimir $2$ and weights $\pm1,0$, which identifies the polarization triplet, generates every integer spin as a symmetric traceless tensor power of the vector part, and quantizes with $2s+1$ bosonic oscillators.

## What This Simplification Omits

- The explicit matrix entries, the check against the $2\times2$ representation, the detailed trace-removal projection, the open questions, and the notation table.

Kept: the claim; the symbol list; the preservation computation with the sector splitting and the normalisation remark; the commutators, Casimir and matrix statement; the weight basis with the cubic identity and the $\sqrt2$ ladder; the polarization triad with the completeness relation and the massless restriction; the internal/orbital split and the general-spin construction with the dimension table; and the quantization with its algebra, spin–statistics reason and the massive/massless positivity contrast.
