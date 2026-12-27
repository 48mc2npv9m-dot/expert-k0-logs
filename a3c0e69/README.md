# a3c0e69: More steering in curves

Higher limits. Also fixes a small jump of the command that the panda blocked when the speed signal was noisy.

- Commit: `a3c0e69`
- Sideways acceleration limit 2.0 m/s², jerk 1.5 m/s³
- Lets go at 2.0 Nm hand force held for more than 5 frames, or 2.3 Nm at once
- Wheel speed at most 20 deg/s (0.2 deg per frame), wheel angle at most 30 deg, command at most 4 deg ahead of the wheel

Data file: `expert-k0_a3c0e69.zip`, attached to [release v1](https://github.com/48mc2npv9m-dot/expert-k0-logs/releases/tag/v1).

| Fragment | km/h | Wheel, deg | Sideways accel, m/s² | EPS steers | Request beyond the command, max | Hand force, max | Shows |
|---|---|---|---|---|---|---|---|
| `curve1` | 109-111 | -7.2 to -0.1 | 0.95 | 96% | 1.6 deg | 0.3 Nm | openpilot steers through a curve; held back by the limits |
| `curve2` | 78-91 | 3.8 to 7.6 | 0.80 | 100% | 0.6 deg | 0.3 Nm | openpilot steers through a curve |
| `curve3` | 113-117 | 1.3 to 4.9 | 0.95 | 100% | 0.4 deg | 0.3 Nm | openpilot steers through a curve |
| `curve4` | 61-83 | -0.8 to 8.6 | 0.74 | 100% | 1.0 deg | 0.5 Nm | openpilot steers through a curve |
| `low_speed_dropout` | 35-69 | -0.6 to 2.1 | 0.12 | 49% | 0.7 deg | 0.6 Nm | the EPS stops at 4.0 s when the speed falls below about 55 km/h; alert: "Steering unavailable below 55 km/h" |
