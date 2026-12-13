# __The Fibres Are Not the Qubits: Why a Bundle of Algebras Carries No Multi-Qubit Register (simplified)__

----> <a href="../articles_physics/the-fibres-are-not-the-multi-qubit-register.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra bundle carries an algebra at every point, and an algebra is not a register: a register is a *choice* of complete family of idempotents inside the fibre, the choices form a manifold of real dimension $d^{2}-d$, and a field of registers is a further reduction of the frame bundle that the bundle construction neither supplies nor forbids.

**Symbols:** $\mathbb{B}\cong\mathsf M_2(\mathbb{C})$ the one-qubit algebra, $d=2^{n}$ the degree of the fibre algebra; $P\to M$ the orthonormal frame bundle with structure group $\mathrm{SO}^{+}(1,3)$; $\mathcal{B}=P\times_{\mathrm{SO}^{+}(1,3)}\mathbb{B}$ the algebra bundle; $\mathcal R_d=\mathrm U(d)/\mathrm U(1)^{d}$ the registers of one fibre; $U_\gamma$ the holonomy of a loop; $B$ the Borel subgroup.

## The Load-Bearing Ideas

1. **A register is a complete family of $d$ rank-one idempotents.** The unitary group moves one family to any other, and the stabiliser is the phase torus, so the registers of one fibre have real dimension $d^{2}-d$: $2$ at $d=2$, $12$ at $d=4$, $56$ at $d=8$.

2. **At one qubit the register and the pure state coincide, and only there.** At $d=2$ both have dimension two, because the orthogonal complement of a line is another line. At $d=4$ the register has twelve parameters and the pure states six. The phrase "the fibre is a qubit" is harmless at $d=2$ and wrong at $d=4$.

3. **The bundle of registers is a different bundle with the same gluing.** Same $P$, same group $\mathrm{SO}^{+}(1,3)$, fibre a two-sphere instead of an eight-dimensional vector space. Its sections are not vector fields.

4. **The connection turns a loop into a Möbius transformation of the register.** The register returns to itself only if the holonomy fixes it; when it does, the phase it acquires is the geometric phase. A generic curved geometry admits no field of fixed registers.

5. **A global register is a reduction of the structure group.** Sections of $P\times_G(G/H)$ are exactly reductions of $P$ to $H$. So "a qubit at every point" is not a property of $\mathcal{B}$; it is a question about the frame bundle.

6. **The stabiliser of a register is the Borel subgroup, so a field of registers is a field of null flags.** A register is an ordered pair of orthogonal spinor lines, and the matrices fixing such a pair are upper triangular. The corpus builds $\mathcal{B}$; it does not build the reduction, and this article states the question rather than answering it.

## One-Sentence Version

The fibre is an algebra and a register is a choice inside it, so a field of qubits is a field of null flags — a reduction of the frame bundle that the algebra bundle does not provide.

## What This Simplification Omits

The derivation of the dimension formula from the transitive action, the section–reduction theorem in its bijective form, the explicit holonomy integral, the comparison table across $n=1,2,3$, and the discussion of which characteristic class would decide existence. It also omits the *Limits* section, which matters: nothing here obstructs doing states, channels and partial traces fibrewise; only a *labelled* register needs the reduction.
