# the-rotations-the-boosts-and-the-groups

Internal file, class A, one unit — and it is the *only* kind of unit that needs no conversion factor.

## The value

`a rotation through $0.4162$ rad.` → `a rotation through $0.4162$.`

The radian is $1$: an angle is a ratio of two lengths, so the number is already the dimensionless ratio the migration
asks for and the unit word is the only thing to delete. **Nothing is multiplied.** This is the migration's trivial
case, and it is worth having one on the record: a `rad` is not a unit to convert but a word to remove, and the same is
true of `sr`.

## Two instrument corrections this file forced

**(1) `\mathrm{J}_{0}` is an involution, not a joule.** The gate's unit-token check read the three roman `J`s of this
page — `\mathrm{J}_{J}`, `\mathrm{J}_{0}`, `\mathrm{J}(T)` — as joules. The corpus does use `\mathrm{J}` for the joule
(one page prints `3.9449\times10^{-8}\ \mathrm{J}`), but a joule is never subscripted and never called. The gate now
masks a `\mathrm{J}` followed by `(` or `_` and keeps every other one; measured over the corpus, eight files carry the
subscripted form and every unsubscripted one is a joule, so the exemption hides no unit.

**(2) `2\pi i t` is a phase, not a missing $\hbar$.** The $\pi$-followed-by-a-letter rule fired on the loop
$\gamma(t)=\exp(2\pi i t)e_t$. The multiplication is real and the letter is the imaginary unit, so the two sites are
written with a thin space, `2\pi\,i\,t`, which is what the check asks for. Again no rule widened.

**Together these are the third and fourth false-positive classes the gate has produced** (after `§V.B` and the symbol
column), and the pattern is now clear: *a roman letter that names an object is not a unit, and a letter after $\pi$ is
not always a length.* Both were settled by making the exemptions narrow and measuring their cost across the corpus.

## Left alone

Every rapidity ($1.1$, $0.9$, $2$, $1.518$), the defect numbers ($2.5793$, $4.5589$), the axis components
($0.615$, $0.789$), the compact factor's quaternion components, and $0.4162$ itself.

## Sentence

One, at the head of §*Introduction* — this file has no Planck number for the sentence to sit at, since its only unit
needed no conversion. `once`; sweep nine zeros; gate `PASS`.
