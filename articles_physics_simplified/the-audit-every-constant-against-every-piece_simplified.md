# __The Audit: Every Constant Against Every Piece (simplified)__

----> <a href="../articles_physics/the-audit-every-constant-against-every-piece.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every one of the forty-nine rows has a coefficient, and every coefficient is one of the nineteen parameters or a canonical normalisation —

$$
49\ \text{rows},\ 19\ \text{numbers},\ \text{and no row unfixed,}
$$

with the table writing each row against the numbers that fix it.

The audit is not a tautology: a list of forty-nine rows can be assembled from any set of terms, and the question is whether the assembly is a theory — if a row's coefficient were a free number not in the list the parameter count would be wrong, and if a row had no coefficient at all the row would not be a term, so both directions are checked on every row.

## The Load-Bearing Ideas

### 1. Seventeen rows carry no parameter, and the rest fall into five groups

| Kind of row | Fixed by | Rows |
|---|---|---|
| canonical (four gauge kinetics, the $h$ kinetic, twelve fermion kinetics) | the canonical commutator, no parameter | $17$ |
| nine mass rows | the nine masses $m_f$ | $9$ |
| nine $h\bar ff$ rows | those masses and $v$ | $9$ |
| six vector rows ($W$ mass, $Z$ mass, $hWW$, $hZZ$, $hhWW$, $hhZZ$) | $g$, $\theta_W$, $v$ | $6$ |
| $h$ mass with the two self-pieces | $m_h$ and $v$ | $3$ |
| five interaction rows (QCD, QED, two charged currents, neutral current) | $g_s$, $e$, $g$, $\theta_W$ | $5$ |

The groups sum to forty-nine: $17+9+9+6+3+5=49$, and the three is the $h$ mass with the two self-pieces. The seventeen canonical rows are canonical because their coefficients are fixed by the requirement that the fields be the ones whose commutators are the canonical ones, so none of them consumes a number from the nineteen.

The representative coefficients: the four gauge kinetics carry $-\tfrac14$ each except the charged pair at $-\tfrac12$, the $h$ kinetic $\tfrac12$, the $h$ mass $-\tfrac12m_h^2$, the $W$ mass $-M_W^2$, the $Z$ mass $-\tfrac12M_Z^2$, $hWW$ at $-g^2v/2$, $hZZ$ at $-(g^2+g_{\mathrm Y}^2)v/4$, $hhWW$ at $-g^2/4$, $hhZZ$ at $-(g^2+g_{\mathrm Y}^2)/8$, $h^3$ at $-m_h^2/(2v)$, $h^4$ at $-m_h^2/(8v^2)$, each mass row at $-m_f$, each $h\bar ff$ row at $-m_f/v$, QCD at $g_s$, QED at $eQ$, the quark charged current at $g/\sqrt2$ times $V_{\mathrm{CKM}}$, the lepton charged current at $g/\sqrt2$, and the neutral current at $g/\cos\theta_W$.

### 2. The rows that share a number

A mass appears in two rows: each of the nine masses fixes a mass row and a Higgs–fermion row, which is why the nine cost eighteen rows and nine numbers.

A coupling appears in many: $g$ fixes the $W$ mass, the $hWW$ row, the $hhWW$ row and the two charged currents, while $\theta_W$ fixes the $Z$ mass, the $hZZ$ row, the $hhZZ$ row and the neutral current — the map from numbers to rows is many-to-many, and this table is the only place where the whole of it is visible.

$\theta_{\mathrm{QCD}}$ is the exception: it fixes no row at all, being the nineteenth parameter and none of the pieces.

### 3. The exact partition

The canonical rows and the parameter rows are disjoint: no canonical row consumes a parameter, and no parameter row is canonical. The partition is exact, which is what makes the count of the forty-nine compatible with the count of the nineteen — thirty-two parameter rows, $49-17=32$, each consuming at least one of the nineteen.

The numbering here is the audit's own: the table groups rows by the kind of number that fixes them, so the masses sit together and the interactions sit last, while the display numbers the same forty-nine rows by ancestor — both orderings contain the same rows, and a reader comparing the two should compare the pieces and not the numbers. This article is the transpose of the coefficient article: the same content sorted by rows instead of by columns, and the transposition is the statement that the coefficient map is a well-defined function from rows to numbers.

## Five-Sentence Summary

1. All forty-nine rows have coefficients, and each coefficient is either one of the nineteen parameters or a canonical normalisation, so no row is left unfixed.
2. Seventeen rows are canonical — four gauge kinetics, the $h$ kinetic and twelve fermion kinetics — and consume no parameter at all.
3. The remaining thirty-two rows fall into five groups — nine masses, nine $h\bar ff$, six vector rows, three scalar rows and five interaction rows — summing with the canonical seventeen to forty-nine.
4. The map from numbers to rows is many-to-many: a mass fixes two rows, $g$ and $\theta_W$ fix several apiece, and $\theta_{\mathrm{QCD}}$ fixes none.
5. The canonical and parameter rows form an exact disjoint partition, which is what reconciles forty-nine rows with nineteen numbers and makes this table the transpose of the coefficient table.

## One-Sentence Version

Every row of the forty-nine is fixed either canonically or by one of the nineteen numbers, in a many-to-many map whose exact canonical-versus-parameter partition is what reconciles the two counts.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the full forty-nine-row audit table with every row's coefficient and fixer, and the cross-reference to the coefficient article beyond the transposition remark.

Kept: the claim with the boxed count; the not-a-tautology argument with both failure directions; the standing as a transpose; the six-row groups table; the $17+9+9+6+3+5=49$ sum; the canonical-origin explanation; the representative coefficient list covering every distinct coefficient in the table; the mass-in-two-rows argument; the many-to-many coupling argument naming $g$ and $\theta_W$'s rows; the $\theta_{\mathrm{QCD}}$ exception; the exact-partition argument with $49-17=32$; the audit-versus-ancestor numbering caution; and the transpose reading.
