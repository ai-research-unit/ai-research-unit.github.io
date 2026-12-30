# __Three-Phase Power Theory and the Reduced-Biquaternion Calculus (simplified)__

----> <a href="../articles_physics/three-phase-power-theory-and-the-reduced-biquaternion-calculus.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Clifford product of the Clarke voltage and current multivectors in $\mathrm{Cl}_3$ is the power multivector $vi = p + (v_0\vec i+i_0\vec v) - q\,e_1e_2$, with the active power $p$ in its scalar part and the reactive power $q$ in its bivector part; in the balanced sinusoidal case it lies in the complex power plane $P+QJ$, $J=-e_1e_2$, $J^2=-1$, and the reduced biquaternion display $\breve S = P+Q\vec u_{\mathrm r}$ carries it as one element whose two idempotent coordinates are the complex power and its conjugate and whose reduced norm is the squared apparent power.

**Symbols:** $v_a,v_b,v_c$ and $i_a,i_b,i_c$ the phase voltages and currents; $v_0,i_0$ the zero-sequence components; $v_\alpha,v_\beta,i_\alpha,i_\beta$ the Clarke components; $\vec v=v_\alpha e_1+v_\beta e_2$, $\vec i=i_\alpha e_1+i_\beta e_2$ the space vectors; $v=v_0+\vec v$, $i=i_0+\vec i$ the multivectors; $e_1^2=e_2^2=1$, $e_1e_2=-e_2e_1$; $p=v_0i_0+v_\alpha i_\alpha+v_\beta i_\beta$ the instantaneous active power; $q=v_\beta i_\alpha-v_\alpha i_\beta$ the instantaneous reactive power; $J=-e_1e_2$; $V,I$ the rms phase voltage and line current; $\theta_{\mathrm{lag}}$ the phase lag; $P=3VI\cos\theta_{\mathrm{lag}}$, $Q=3VI\sin\theta_{\mathrm{lag}}$, $|S|=3VI$; $\mathbb{B}_{\mathrm{red}}$ the reduced biquaternion algebra with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ and idempotents $\Pi_{\mathrm{id},\pm}$; $S_\pm=P\mp iQ$ the idempotent coordinates; $\langle\breve S\rangle_{\mathrm{ts}}=P^2+Q^2$ the reduced norm.

## The Load-Bearing Ideas

### 1. The Clarke components and the product

The power-invariant Clarke transformation sends $(x_a,x_b,x_c)$ to $x_0=(x_a+x_b+x_c)/\sqrt3$, $x_\alpha=\sqrt{2/3}(x_a-x_b/2-x_c/2)$, $x_\beta=\sqrt{2/3}(\sqrt3/2)(x_b-x_c)$, and preserves the inner product, so $v_ai_a+v_bi_b+v_ci_c=v_0i_0+v_\alpha i_\alpha+v_\beta i_\beta$. In $\mathrm{Cl}_3$ the product of $v=v_0+\vec v$ and $i=i_0+\vec i$ is $vi=p+(v_0\vec i+i_0\vec v)-q\,e_1e_2$, with $p=v_0i_0+v_\alpha i_\alpha+v_\beta i_\beta$ and $q=v_\beta i_\alpha-v_\alpha i_\beta$. The scalar is the active power, the bivector coefficient is the reactive power, and the vector part is the zero-sequence distortion, which vanishes for a balanced system.

### 2. The balanced sinusoidal case

For $v_a=\sqrt2 V\cos\omega t$, $v_b=\sqrt2 V\cos(\omega t-2\pi/3)$, $v_c=\sqrt2 V\cos(\omega t+2\pi/3)$ and the current triple with amplitude $\sqrt2 I$ and phase lag $\theta_{\mathrm{lag}}$, one has $v_0=i_0=0$, $v_\alpha=\sqrt3 V\cos\omega t$, $v_\beta=\sqrt3 V\sin\omega t$, $i_\alpha=\sqrt3 I\cos(\omega t-\theta_{\mathrm{lag}})$, $i_\beta=\sqrt3 I\sin(\omega t-\theta_{\mathrm{lag}})$, and

$$
S=vi=P+QJ,\qquad J=-e_1e_2,\quad J^2=-1,\qquad P=3VI\cos\theta_{\mathrm{lag}},\quad Q=3VI\sin\theta_{\mathrm{lag}} .
$$

The apparent power is $3VI$ and the power factor $\cos\theta_{\mathrm{lag}}=P/3VI$.

### 3. The display is an isomorphism of the power plane only

On the two-dimensional plane $\mathbb{R}\oplus\mathbb{R}J$ the map $\mathcal{D}(p+qJ)=p+q\vec u_{\mathrm r}$ is an algebra isomorphism, because both imaginary units square to $-1$. The display of the balanced power is $\breve S=P+Q\vec u_{\mathrm r}=(P-iQ)\Pi_{\mathrm{id},+}+(P+iQ)\Pi_{\mathrm{id},-}$; its idempotent coordinates are the complex power $P-iQ$ and its conjugate $P+iQ$. Its reduced norm is $P^2+Q^2=|S|^2=(3VI)^2$, and the power factor is $P/\sqrt{\langle\breve S\rangle_{\mathrm{ts}}}$. The element is a zero divisor exactly when $P=Q=0$ for real $P,Q$; in general the two idempotent lines $P\mp iQ=0$ are the zero divisors and the reduced norm decides invertibility before any division.

### 4. The display of the space vectors

With $\breve v=v_\alpha+v_\beta\vec u_{\mathrm r}$, $\breve i=i_\alpha+i_\beta\vec u_{\mathrm r}$ and the starred conjugate $\breve Q^\star=Q_t-Q_r\vec u_{\mathrm r}$, the product is $\breve v\breve i^\star=p+q\vec u_{\mathrm r}$: the scalar and the bivector of the Clifford product become the scalar and the axis of the display. The display does not extend to an isomorphism of the whole algebra, because $\mathbb{B}_{\mathrm{red}}$ is commutative and $\mathrm{Cl}_3$ is not; the zero-sequence scalar and the distortion vector $v_0\vec i+i_0\vec v$ are not carried by it, and the zero-sequence power $v_0i_0$ is added to the scalar separately.

### 5. The calculus: average, compensating current, cost

The display is linear and multiplicative on the plane; the average power is the average of the display, but the apparent power is the square root of the average of the reduced norm, not the reduced norm of the average. The compensating current keeping the active power $p$ with zero reactive power is $i_\alpha^\ast=pv_\alpha/(v_\alpha^2+v_\beta^2)$, $i_\beta^\ast=pv_\beta/(v_\alpha^2+v_\beta^2)$, i.e. $\breve i^\ast=v^{-2}p\,\breve v$ with $v^{-2}=\langle\breve v\rangle_{\mathrm{ts}}^{-1}$, invertible exactly when the voltage space vector is non-zero. The display is a dictionary, not a compression: a pair $(p,q)$ of two reals is stored as four reals in the two idempotent coordinates, and the product $\breve v\breve i^\star$ costs the four real multiplications and two additions of a complex product, the same as computing $(p,q)$ directly.

## What the Article Does Not Claim

It does not claim the reduced biquaternion display is an algebra isomorphism on the whole of $\mathrm{Cl}_3$: it is one on the power plane and a linear dictionary on the space vectors. It does not claim the display stores less than the pair $(p,q)$: it stores twice as much. It does not claim the instantaneous $p$–$q$ pair is the only power definition: the formal power definitions of the literature are other choices. It does not claim the zero-sequence and vector terms are negligible: in the unbalanced example the distortion term reaches $3252.69$.

## Five-Sentence Summary

1. The power-invariant Clarke transform writes a three-phase system as a zero-sequence scalar and a space vector, and in $\mathrm{Cl}_3$ the product $vi$ has the scalar active power $p=v_0i_0+v_\alpha i_\alpha+v_\beta i_\beta$, the bivector reactive power $-q\,e_1e_2$ with $q=v_\beta i_\alpha-v_\alpha i_\beta$, and the vector distortion $v_0\vec i+i_0\vec v$.
2. For a balanced sinusoidal system with rms voltage $V$, rms current $I$ and lag $\theta_{\mathrm{lag}}$, $vi=P+QJ$ is constant, with $J=-e_1e_2$, $P=3VI\cos\theta_{\mathrm{lag}}$, $Q=3VI\sin\theta_{\mathrm{lag}}$ and apparent power $3VI$; for $V=230$ V, $I=10$ A, $\theta_{\mathrm{lag}}=30^\circ$, $P=5975.575$ W, $Q=3450$ var and $|S|=6900$ VA.
3. The reduced-biquaternion display maps $p+qJ$ to $p+q\vec u_{\mathrm r}$, with idempotent coordinates $p\mp iq$ and reduced norm $p^2+q^2$.
4. The space vectors display as $\breve v=v_\alpha+v_\beta\vec u_{\mathrm r}$ and give $\breve v\breve i^\star=p+q\vec u_{\mathrm r}$; the display does not carry the zero-sequence and distortion terms.
5. The display is a dictionary, not a compression, and adds no arithmetic; the compensating current is $\breve i^\ast=v^{-2}p\,\breve v$.

## One-Sentence Version

The Clifford product of the Clarke voltage and current multivectors is the power multivector, its balanced part is the complex power plane, and the reduced biquaternion display carries that plane as $p+q\vec u_{\mathrm r}$ with the reduced norm equal to the squared apparent power.

## What This Simplification Omits

- The proofs of the power invariance, the Clifford product, the balanced proposition, the display theorems, the product of the displayed vectors, the average and the compensating-current propositions; the notation table and the further reading; the arithmetic comparison in full.

Kept: the claim; the symbol list; the Clarke formulas; the product and its three parts; the balanced formulas; all the verification numbers: $5975.5752861126275$ W, $3450$ var, $6900$ VA, $0.8660254$, zero-sequence residual $9.8\times10^{-14}$ V and $3.1\times10^{-15}$ A, distortion $2.8\times10^{-12}$, peak currents and phases, the unbalanced $i_0$ peak $8.164965809277263$ A, the average $3983.716857408418$ W, the reactive power $4600$ var, the distortion magnitude $3252.69119345812$; the zero-divisor guard; the cost statement.
