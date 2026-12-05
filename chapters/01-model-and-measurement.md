# Start with the model and the measurement

A finish-line speed display gives the same reading on two runs. Someone concludes the carts must have taken the same time. That conclusion would require a second fact about their motion. The display measured a state at one position, not the history of getting there.

Pick a simple system: one horizontal guided cart, no dissipative losses, mass m = 2 kg. Define x = 0 at release, positive to the right, measured in metres. Start at rest. Let L = 1.2 m mark the first arrival we care about. The applied forces below are net horizontal forces; in this idealized motion gravity and the support balance vertically and do no work along the horizontal displacement.

## Coordinate sketch

```text
cart starts at rest       x increases →          exit gate
x = 0 |------------------ 1.2 m -------------------| x = L
```

The text sketch shows the cart starts at x = 0 and moves right to an exit gate at x = L. Measure when it **first reaches** the gate and its speed just before it reaches it. The model specifies nothing beyond that point.

| Model | Force on the segment | Initial horizontal acceleration |
| --- | --- | ---: |
| A | 6 N × (1 − x/L) | 3 m/s² |
| B | constant 3 N | 1.5 m/s² |

The ratio x/L must be dimensionless. Dividing newtons by kilograms gives metres per second squared. Velocity dx/dt is signed; speed is its magnitude. On this first trip velocity is nonnegative. Use the sign again if you later integrate backward. The force varies with position in A, so do not use a constant-acceleration formula based on its initial value.

A real motion record would need a position calibration, a release-time definition, and a way to identify the first gate crossing. The model gives ideal predictions even when those quantities are imprecise in an instrument. Decide what you could observe before you look for an agreement.

**Try:** For which model would a video report a bigger acceleration just after release? Which assumptions would allow you to infer that from the force at x = 0?

[Next: Integrate the force](02-integrate-the-force.md)
