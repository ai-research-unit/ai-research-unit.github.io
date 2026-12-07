# __The Expectation Value and the Correlation Function: From the Vacuum Expectation to $G_n$ (simplified)__

----> <a href="../articles_physics/the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The one-point function vanishes at the expansion point for two reasons that are both about the density — no linear term survives the closure of the term list, and for odd carriers the parity removes an odd product's scalar part — so the classical field is a source-dependent object and the vacuum's information sits in $\Gamma$'s stationary point, not in a correlator. $G_n$ is the time-ordered product, the ordering is a property of the contour, and the two-point case is exactly the propagator.

## The Load-Bearing Ideas

### 1. The field is even, so the grading is silent on it

$\mathbb{B}\cong\mathrm{Cl}^{+}_{1,3}$ is the even part of the ambient algebra, so every element of $\mathbb{B}$ is even and the parity $\varepsilon_x=(-1)^{\lvert x\rvert}$ is $+1$ on the whole algebra. **The grading cannot force a biquaternion field's one-point function to vanish**, because it is invisible on $\mathbb{B}$. An argument that vanishes $\langle\tilde\Xi\rangle$ "by fermion parity" is about the wrong slot.

### 2. The two real reasons

**The even carriers.** A term linear in the field has one form, $\int d^4r\,\langle\tilde C,\tilde\Xi\rangle_{\mathbb{R}}$, and that is the *source* term, not a density term. The term list is closed at dimension four over density terms, so the density about the expansion point has no linear term, and a functional with no linear term is stationary at zero:

$$
\langle\tilde\Xi(x)\rangle_{\tilde J_{\Phi}=0}=0 .
$$

**The odd carriers.** An odd number of odd elements is odd, an odd element has no scalar part, and an odd element integrates to zero: $\langle\xi\rangle=0$ by the grading. The two mechanisms coincide, and both are about the density and not about a frame.

### 3. The expansion point is a chart, and must be declared

The vanishing is at the point about which the density is expanded. A model whose minimum is elsewhere — $\langle H\rangle=v/\sqrt2$ in the Standard Model — either shifts the field, and the statement applies to the shifted variable, or keeps the unshifted one and has a nonzero one-point function that is the vacuum's coordinate. A display that writes $\langle\tilde\Xi\rangle=0$ while expanding about a nonzero vacuum is wrong; one that writes a number without stating the expansion point is incomplete.

### 4. The ordering belongs to the contour

$$
G_n(x_1,\dots,x_n)=\Big\langle 0\,\Big|\,T\{\tilde{Ξ}_{\mathrm{fop}}(x_1)\cdots\tilde{Ξ}_{\mathrm{fop}}(x_n)\}\,\Big|\,0\Big\rangle
=\Big(-i\frac{1}{2\pi}\Big)^{n}\frac{1}{Z[0]}\,\frac{\delta^{n}Z}{\delta\tilde J_{\Phi}^{\,n}}\Big|_{\tilde J_{\Phi}=0}.
$$

The equality of the two sides is imported, not derived. The ordering is not the algebra's: $T$ orders along the material time, and the deformation sits on the $i r'_t$ axis of $\mathbb{B}_{\Phi}$ — the algebra supplies the complex plane and the axis, **not the orientation**. Feynman, retarded and advanced differ only in a boundary condition, and no algebraic property selects among them. The sign for exchanging two odd factors is imported with the canonical quantisation; the graded Koszul sign is not the one the corpus uses.

### 5. The two-point function is the propagator, and then it is not

At zero source, $G_2=\delta^2W/\delta J^2=W_{\mathrm{kinetic}}^{-1}$: the propagator, exactly and for trivial reasons. After the first interaction $G_2$ is the *dressed* propagator and the inverse of the quadratic part is only its first term. Three later rungs cite the identification — the diagram's internal lines, LSZ's division, the one-loop logarithm — and all three need the same object.

On the $3\times3$ instance $K^{-1}$ is symmetric with eigenvalues $2.13018$, $1.39023$, $0.979593$, all positive.

### 6. Module-valued, block-diagonal, and not the amplitude

$G_n\in\tilde\Xi^{\otimes n}$: for the central scalar, $8^{n}$ real components per $n$-tuple, whose scalar part is the number a detector's formula uses. For a central kernel the free two-point is block-diagonal, $G_2=G_{2,-}\oplus G_{2,+}$, with the cross-sector entries zero by orthogonality; the dressed one is not, once an interaction couples the sectors. The free $G_4$ is a sum over pairings, and only the sector-preserving pairings survive. **$G_n$ is not the amplitude**: amputation, the mass shell and the spin labels are three operations it does not include, and they are the chain's next three rows.

### 7. The $n=1$ Schwinger–Dyson identity is the Legendre relation

$$
\Big\langle\frac{\delta S}{\delta\tilde\Xi(x)}\Big\rangle_{\tilde J_{\Phi}}=\tilde J_{\Phi}(x)
\qquad\Longleftrightarrow\qquad
\frac{\delta\Gamma}{\delta\tilde\Xi_{\mathrm{cl}}(x)}=\tilde J_{\Phi}(x).
$$

On the finite-dimensional instance this is $K\xi=J$, whose solution is $\xi=K^{-1}J=(0.322647,-0.484316,0.906239)$, with residual zero in exact arithmetic. The one-point function in the presence of the source is the solution of the sourced equation, and at zero source it is zero because $K$ is invertible — the first and fifth sections of this article are one statement.

## What the Article Does Not Claim

- It does not impose a $\tilde\Xi\to-\tilde\Xi$ symmetry; the vanishing follows from the term list.
- It does not claim the grading vanishes the biquaternion field's one-point function; the field is even.
- It does not derive the operator–functional equality or the $i\epsilon$ orientation.
- It does not perform the amputation; that is LSZ's.
- It does not claim $G_n$ is the amplitude, the classical field, or the wavefunction renormalisation.

## Five-Sentence Summary

1. The one-point function vanishes at the expansion point because the density has no linear term and because odd carriers have no scalar part — two reasons about the density, neither about a frame.
2. The classical field is therefore the one-point function *with* a source, and the vacuum's information is in $\Gamma$'s stationary point rather than in a correlator.
3. $G_n$ is the time-ordered product on one side and the source-derivative on the other, and the ordering is the contour's, not the algebra's.
4. The two-point function is the propagator exactly and trivially — until the first interaction, after which it is the dressed propagator.
5. The correlator is module-valued and block-diagonal in the sectors for a central kernel, and it becomes an amplitude only after amputation, the mass shell and the spin labels, which are three later rungs.

## One-Sentence Version

The one-point function vanishes because the density admits no linear term, the two-point function is the propagator, and every higher correlator is a module-valued time-ordered product whose ordering the algebra names but does not choose.

## What This Simplification Omits

- The treatment of the expansion point away from zero, at its full length.
- The discussion of the graded Koszul sign and of what the superalgebra reading does and does not supply.
- The count of nonzero pairings in the free four-point function.
- The section distinguishing the correlator from the classical field, the amplitude and the wavefunction renormalisation.
- The summary-of-notation table and the further reading.
