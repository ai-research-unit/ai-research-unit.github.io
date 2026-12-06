# exercise-plane-wave-propagation-in-a-medium

Class A, one sentence in the article; the mirror was already clean.

## Values

None. The three hits were one unit named three times, not a number measured.

## The unit named

"where $\vec J_{\mathrm{e}}$ is the electric current density in $\mathrm{A\,m^{-2}}$ and
$\vec J_{\mathrm{m}}$ the magnetic current density in $\mathrm{V\,m^{-2}}$, so that both terms are in
$\mathrm{V\,m^{-2}}$" becomes

"where $\vec J_{\mathrm{e}}$ is the electric current density and $\vec J_{\mathrm{m}}$ the magnetic one; with
$\epsilon_0=\mu_0=1$ the impedance $Z$ is one, so the two terms are one current and add."

The two unit names exist to justify adding $Z\vec J_{\mathrm e}$ to $\vec J_{\mathrm m}$. Under the Planck
convention $\epsilon_0=\mu_0=1$, hence $Z=\sqrt{\mu_0/\epsilon_0}=1$, which is a stronger statement than "the same
unit" and is the one the page actually uses. The table row loses its unit column entry for the same reason.

## Constants replaced

$\epsilon_0$ and $\mu_0$ are set to $1$ by the convention, and the text now says so; no other constant appears.

## What was left

The quaternionic field equation $\partial/\partial R_t\tilde F+\mathrm{rot}\,\tilde F=-\vec j$, the harmonic
substitution $\partial/\partial R_t=-2\pi\nu_\Phi$, the impedance $Z$ as a letter, and the dispersion of the medium.
The pair carries no Planck-scale number, so no sentence is needed, and the sweep agrees once the units are gone.

Sweep: `0 0 0 0 0 0 0 0 0` in both files, sentence `absent` in both, PASS. Gate: 0 hard.
