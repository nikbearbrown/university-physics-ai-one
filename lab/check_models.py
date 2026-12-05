"""Synthetic cart and fixed-string checks; standard-library Python only."""
from math import isclose, pi, sin, sqrt

M, L = 2.0, 1.2


def step(x, v, h, accel):
    dx1, dv1 = v, accel(x)
    dx2, dv2 = v + h * dv1 / 2, accel(x + h * dx1 / 2)
    dx3, dv3 = v + h * dv2 / 2, accel(x + h * dx2 / 2)
    dx4, dv4 = v + h * dv3, accel(x + h * dx3)
    return (x + h * (dx1 + 2*dx2 + 2*dx3 + dx4) / 6,
            v + h * (dv1 + 2*dv2 + 2*dv3 + dv4) / 6)


def first_gate(accel, h):
    x = v = 0.0
    for i in range(1, int(3/h) + 1):
        xn, vn = step(x, v, h, accel)
        if xn >= L:
            fraction = (L-x)/(xn-x)
            return ((i-1+fraction)*h, v + fraction*(vn-v))
        x, v = xn, vn
    raise ValueError("No gate crossing by 3 seconds")


def main():
    work = (6 * L / 2, 3 * L)
    assert all(isclose(w, 3.6) for w in work)
    predictions = ((pi/(2*sqrt(6/(M*L))), sqrt(2*work[0]/M)),
                   (sqrt(2*L/(3/M)), sqrt(2*work[1]/M)))
    accelerations = (lambda x: 6*(1-x/L)/M, lambda x: 3/M)
    for label, accel, (target_t, target_v) in zip("AB", accelerations, predictions):
        for h in (0.01, 0.005):
            gate_t, gate_v = first_gate(accel, h)
            assert abs(gate_t-target_t) < 5e-5
            assert abs(gate_v-target_v) < 1e-4
            print(f"Cart {label}, dt={h:.3f} s: t={gate_t:.6f} s, v={gate_v:.6f} m/s")
    assert predictions[1][0] - predictions[0][0] > 0.27
    frequencies = [n * sqrt(9 / 0.010) / (2 * 1.2) for n in (1, 2, 3)]
    assert frequencies == [12.5, 25, 37.5]
    assert abs(sin(2*pi/2)) < 1e-12 and isclose(sin(2*pi/4), 1)
    print("Fixed-string modes, Hz:", frequencies)
    print("Twelve analytical and numerical checks passed.")


if __name__ == "__main__":
    main()
