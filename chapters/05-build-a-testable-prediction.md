# Build a prediction someone can test

An energy balance can be right while a time trace is wrong. A standing-wave frequency can be present while a sensor measures zero at a node. In each case the mistake is treating one observable as evidence for a different claim.

The cart prediction needs two channels: a gate time and a speed estimate in a short interval near the gate. If you use a recorded video, state how frames are timestamped and how you estimated crossing between frames. If two candidate arrival times differ by about 0.271 s, specify what timing resolution and systematic error would keep that distinction credible. For example, a single ±0.15 s interval around each prediction can overlap; reporting three decimals alone cannot separate them. The example is a scale check, not a measurement uncertainty estimate.

For the string, measure at two non-identical positions and state which modes could have a node at each. Use a sample rate and duration that match the frequencies you want to distinguish. A short recording can give poor frequency resolution even if sampling is fast. In a real experiment, uncertainty in tension and boundary behavior could matter as much as the frequency estimator.

Use a second check that could contradict you. Halve the numerical time step and compare the event time; independently derive the endpoint speed from work. Neither check rules out a physical systematic error like friction. State whether disagreement is in the computational result, in the force/boundary model, or in the measurement. Treat diagnostics as questions, not automatic fixes.

For the [modeling brief](../practice/modeling-brief.md), make your predictions without AI. If you later ask a model to challenge one, give only the synthetic case and check its units, boundary conditions and equation against the actual derivation. Report the rejected step or correction rather than its confidence.

The product is a prediction record: assumptions, observable, expected value, tolerance with justification, and an outcome that would force a different explanation.
