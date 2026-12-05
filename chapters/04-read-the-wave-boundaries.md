# Read the boundary conditions before the wave

The cart had one coordinate x(t). A string has a displacement y(x,t) at every position. The question “what frequency does it have?” is incomplete until you know the boundaries and how the string is excited.

Assume a uniform string of length S = 1.2 m, mass per length μ = 0.010 kg/m, tension T = 9 N, two fixed ends, and small transverse displacement. In the linear model, wave speed c = sqrt(T/μ) = 30 m/s. This is how a disturbance travels along the string, not the transverse speed of any material point. The fixed displacement at both ends is a boundary condition for every time.

Try a separated standing wave y = A sin(kx) cos(ωt) in the wave equation y_tt = c² y_xx. Differentiating twice yields ω = c k for positive k and ω. The first boundary y(0,t) = 0 is automatic; the second requires sin(k S) = 0 for a nonzero wave. Thus k = nπ/S with n a positive integer, wavelength 2S/n and frequency f_n = n c/(2S). Under these assumptions the first three modes are 12.5, 25.0 and 37.5 Hz.

At x = S/2 the factor sin(nπ/2) vanishes for even n. A sensor at the middle can miss the second mode even when it is present. At x = S/4 the second mode is nonzero but the fourth is still missed. Not seeing a mode at one point is not the same as ruling it out. The initial deflection and velocity will determine which modes are excited; the boundaries list what can occur, not what must occur.

**Try:** If tension becomes four times as large while the linear density and length stay fixed, how do the allowed frequencies change? Which assumption would require revisiting if the string stretches enough that its length changes?

[Next: Build a testable prediction](05-build-a-testable-prediction.md)
