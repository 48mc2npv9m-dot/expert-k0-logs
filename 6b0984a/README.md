# 6b0984a: Holds at the limit

In a curve that is too sharp the command now stays at the limit instead of stopping. A warning asks the driver to take over.

- Commit: `6b0984a`
- Sideways acceleration limit 1.8 m/s², jerk 1.0 m/s³
- Lets go at 1.5 Nm hand force held for 5 frames, or 2.0 Nm at once
- Wheel speed at most 20 deg/s (0.2 deg per frame), wheel angle at most 30 deg, command at most 4 deg ahead of the wheel

Data file: `expert-k0_6b0984a.zip`, attached to [release v1](https://github.com/48mc2npv9m-dot/expert-k0-logs/releases/tag/v1).

| Fragment | km/h | Wheel, deg | Sideways accel, m/s² | EPS steers | Request beyond the command, max | Hand force, max | Shows |
|---|---|---|---|---|---|---|---|
| `curve1` | 114-117 | -1.4 to 6.2 | 1.10 | 100% | 2.6 deg | 0.3 Nm | openpilot steers through a curve; held back by the limits |
| `curve2` | 75-76 | -7.1 to 8.9 | 0.75 | 100% | 5.5 deg | 0.3 Nm | openpilot steers through a curve; held back by the limits; alert: "take control" |
| `curve3` | 67 | -16.5 to -2.2 | 1.02 | 100% | 4.7 deg | 0.5 Nm | openpilot steers through a curve; held back by the limits; alert: "take control" |
| `curve4` | 74-85 | -22.0 to 4.7 | 1.20 | 96% | 18.6 deg | 4.2 Nm | openpilot steers through a curve; held back by the limits; the driver takes over; alert: "take control" |
| `low_speed_dropout` | 37-81 | 0.4 to 3.7 | 0.23 | 49% | 1.1 deg | 0.3 Nm | the EPS stops at 4.0 s when the speed falls below about 55 km/h; alert: "Steering unavailable below 55 km/h" |
