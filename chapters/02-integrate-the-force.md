# Integrate the force to get work

A force can vary over distance and still do the same work between endpoints. Along our one-coordinate track, integrate F(x) dx from 0 to L. This follows the signed displacement, not the distance regardless of direction.

For Model A the area under F(x) is a triangle: half of (1.2 m)(6 N) = 3.6 J. The integral has the same value: the antiderivative of 6(1 − x/L) in SI units is 6(x − x²/(2L)). For Model B the area is a rectangle: (1.2 m)(3 N) = 3.6 J. Since W_net = ΔK and both start at rest, each has exit speed sqrt(2W_net/m) = sqrt(3.6) m/s, about 1.897 m/s.

That statement contains no clock time. At an intermediate x, the two work integrals need not agree. Model A supplies proportionally more energy early, so it can cross earlier while ending at exactly the same speed.

Do not substitute “variable” for “path-dependent.” An ideal spring with a fixed anchor and constant stiffness can exert a position-dependent conservative force. Its work changes sign if the endpoints are swapped and cancels on a closed path. Work from sliding friction, in a model where it always opposes motion, can remain negative on both directions. Taking the out-and-back loop under one force law is a test of that law. Comparing two different force laws on the same straight section is not a test of path dependence. See [OpenStax on work](https://openstax.org/books/university-physics-volume-1/pages/7-1-work) and [conservative forces](https://openstax.org/books/university-physics-volume-1/pages/8-2-conservative-and-non-conservative-forces).

**Try:** For Model A find work from 0 to L/2 and compare with Model B. Now consider the formal reverse line integral for the same two fields. This does not require assuming either cart turns itself around.

[Next: Recover time](03-recover-time.md)
