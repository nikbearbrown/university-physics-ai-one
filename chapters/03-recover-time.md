# Recover time using Newton's equation

Model B already has a constant acceleration of 3 N / 2 kg = 1.5 m/s². Starting from rest, x = (1/2)(1.5)t². Set x = 1.2 m to get first arrival at sqrt(1.6) s, about 1.265 s.

Model A instead obeys x'' = (6 N/m)(1 − x/L), where m is the mass. Set y = x − L; this gives y'' = −ω²y, with ω² = (6 N)/(mL) = 2.5 s⁻². Start at y = −L and y' = 0. That selects y = −L cos(ωt) and x = L(1 − cos(ωt)). Check the starting state and substitute twice into the original equation before trusting the result. No full cycle is asserted beyond the stipulated force range.

The first positive gate solution has cos(ωt) = 0, so t = π/(2ω) ≈ 0.993 s. Its velocity there is Lω ≈ 1.897 m/s. In Model B the arrival velocity is at = 1.897 m/s to the same precision. Both agree with the energy check, but the gate times differ by about 0.271 s. Model A approaches the gate with vanishing acceleration, not with vanishing velocity.

The [replay](../lab/README.md) integrates x' = v and v' = F(x)/m via fourth-order Runge–Kutta. It estimates first crossing from the samples bracketing the gate. The integrator approximates a stipulated ideal force; agreement with the analytic result is a numerical check, not an experiment. Near the gate, a bracketing time step can put one computed position slightly beyond L, so the code explicitly uses a smooth formula extension for that last step and makes no post-gate physical claim.

**Try:** Explain why dividing length by exit speed does not give either travel time. If a simulator claims both carts had the same time, which intermediate state or equation would you inspect first?

[Next: Read the wave boundaries](04-read-the-wave-boundaries.md)
