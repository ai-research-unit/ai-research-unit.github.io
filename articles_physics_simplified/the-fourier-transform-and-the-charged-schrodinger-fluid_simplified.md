# __The Fourier Transform and the Charged Schrödinger Fluid: The Vorticity Is the Curvature (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-charged-schrodinger-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The charged Schrödinger fluid's vorticity is $\vec\nabla_\Phi\times\vec v=\frac{\varkappa}{m}\vec B$ exactly, and $\vec B$ is a property of the connection and not of the wave, so the mode basis of this fluid is the mode basis of the flat connections: a constant connection leaves the mode a mode with $\vec v=\frac{h\vec\nu_\Phi-q\vec A}{m}$ and zero curl, a curvature is invisible to that basis, and the only circulation a single mode carries is the flux quantum $\varkappa\digamma_{\mathrm{flx}}$, not the winding quantum $hn$.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$ the connection with $\omicron_{\mathrm{pot}}$ and $\vec A$ real, $\varkappa$ the coupling, minus the electric charge, $q$ the charge; $\vec B=\vec\nabla_\Phi\times\vec A$ the curvature, $\digamma_{\mathrm{flx}}=\int_S\vec B\cdot\mathrm d\vec S$ the enclosed flux; $\tilde\Xi=ae^{i(2\pi\vec\nu_\Phi\cdot\vec r-\omega t^{\prime})}e_t$ a plane wave with amplitude $a$, $\vec\nu_\Phi$ the wave number, $\omega$ the frequency; $\vec\pi=h\vec\nu_\Phi-q\vec A$ the mechanical momentum, $\vec v=\frac{\vec\pi}{m}$ the velocity; $\theta_{\mathrm{pha}}$ the phase, $m$ the mass, $h$ the action quantum, $c$ the speed of light, $\nu_m=\frac{mc}{h}$; $\tilde\Upsilon_\Phi$ the canonical label and $\tilde\Upsilon_{\Phi,\mathrm{gco}}$ the kinetic one; $\chi$ the gauge function, $\mathcal E$ the energy; $n$ the winding number.

## The Load-Bearing Ideas

### 1. A constant connection leaves the mode a mode

With $\tilde A_\Phi$ constant, so that $\vec B=0$ and $\omicron_{\mathrm{pot}}$ is constant, a plane wave is still a solution, with $\vec\pi=h\vec\nu_\Phi-q\vec A$, $\vec v=\frac{h\vec\nu_\Phi-q\vec A}{m}$ and $\vec\nabla_\Phi\times\vec v=0$. The velocity is constant and its curl is exactly zero: on one hundred events the check gave $\max\lvert\nabla\times\vec v\rvert=2.5\times10^{-16}$ for a constant $\vec A$. The constant connection is a pure gradient, so the mode is free in disguise: with $\vec A=\vec\nabla_\Phi\chi$ and $\omicron_{\mathrm{pot}}=-\partial_{t^{\prime}}\chi$ the local transformation removes it. The two labels differ by the potential, $\tilde\Upsilon_\Phi=\tilde\Upsilon_{\Phi,\mathrm{gco}}-\frac{\varkappa}{h}\tilde A_\Phi$, so the canonical label is the free one and the kinetic label is the free one plus the potential, and the transform is chart-dependent here for the first time in this rung.

### 2. The curvature is what a multiplier cannot carry

The identity is one line, $\vec\nabla_\Phi\times\vec v=\frac{1}{m}\vec\nabla_\Phi\times(\frac{h}{2\pi}\nabla\theta_{\mathrm{pha}}-q\vec A)=\frac{\varkappa}{m}\vec B$, since the curl of a gradient vanishes wherever the phase is twice differentiable; on one hundred events with a uniform field $\vec B=0.6\vec e_z$ and a phase carrying a cross term, the residual was $5.0\times10^{-16}$. Read as a statement about profiles, the vorticity is the connection's second derivative and nothing else.

| the connection | its curvature | its transform | what the fluid does |
| --- | --- | --- | --- |
| constant | zero | a delta | one mode, no vorticity, representative-removable |
| linear | constant | a derivative of a delta | no mode survives; the vorticity is the constant |
| smooth bump | localised | a narrow kernel | a few neighbours; a localised eddy |
| a spike | a distribution | a nearly flat kernel | every mode; vorticity everywhere |

The first two rows are the theorem and the last two the illustration: the vorticity is read from the curvature and the curvature from the profile's second derivative. A constant connection has zero curvature, a linear one has constant curvature, and the mode count makes the same point in the coupled Dirac article's numbers, which transfer.

### 3. A mode carries the flux quantum, not the winding quantum

The charged companion's circulation is $\oint\vec\pi\cdot\mathrm d\vec l=hn+\varkappa\digamma_{\mathrm{flx}}$ around a loop that links a nodal line of winding $n$; a mode has no node, so $n=0$ and what remains is $\oint\vec\pi\cdot\mathrm d\vec l=\varkappa\digamma_{\mathrm{flx}}$, exact and the only circulation a single mode has. The quantum of winding is inter-mode and the quantum of flux is not: the first needs a pair of waves, the second only a loop and a field. The statement is the Aharonov–Bohm phase read on a loop: the flux term is the phase $\exp(\frac{2\pi i\varkappa\digamma_{\mathrm{flx}}}{h})$ a mode acquires on going round. The objection that the flux term is a representative artefact in a simply connected region with vanishing curvature is answered by the fact that the curvature, not the representative, is what the vorticity reports.

### 4. Two supports, one field, and the one invariant

In the canonical variable the support is the free shell and in the kinetic variable it is the translated one, so which support a transform has depends on the variable. The fluid's velocity is $\vec\pi/m$, the kinetic label over the mass, so a mode's velocity is read from the kinetic support. What is invariant is the curvature and it is the only thing that is: the mode count, the support, the envelope and the label all change with the chart, and $\vec B$ does not. Not claimed: the mode basis belongs to flat connections, so a curvature is invisible to it; and the winding quantum, being inter-mode, cannot be seen in any single mode.

## Five-Sentence Summary

1. A constant connection leaves a plane wave a plane wave, with velocity $\frac{h\vec\nu_\Phi-q\vec A}{m}$ and curl zero to $2.5\times10^{-16}$ on one hundred events.
2. The vorticity is $\frac{\varkappa}{m}\vec B$ exactly, with residual $5.0\times10^{-16}$ for a uniform $0.6\vec e_z$ field, so it is the connection's second derivative and nothing else.
3. The mode basis of the charged fluid is therefore the mode basis of flat connections: a constant connection is a delta, a linear one a derivative of a delta, and a spike a nearly flat kernel.
4. A mode has no node, so its only circulation is $\varkappa\digamma_{\mathrm{flx}}$ — the flux quantum, the Aharonov–Bohm phase — while the winding quantum $hn$ is inter-mode.
5. Of the mode count, support, envelope and label, only the curvature survives a change of chart.

## One-Sentence Version

Because the charged Schrödinger fluid's vorticity is exactly $\varkappa\vec B/m$ and the curvature belongs to the connection rather than to the wave, the mode basis covers only flat connections, a single mode carries the flux quantum and not the winding quantum, and the curvature is the one object no change of chart moves.

## What This Simplification Omits

- The conventions restatement; the coupled Dirac article's mode-count numbers in full; the limits-of-validity section; the open questions; the notation table and the further-reading list.

Kept: the claim; the symbol list; the flat-connection mode with the $2.5\times10^{-16}$ check; the vorticity identity with the $5.0\times10^{-16}$ residual and the four-row profile table; the circulation with the Aharonov–Bohm reading; and the two-supports statement with the not-claimed list.
