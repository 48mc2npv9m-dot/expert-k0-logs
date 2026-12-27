# f024c32: Higher hand force

Small touches of the wheel no longer end the steering. No false warning below 55 km/h.

- Commit: `f024c32`
- Sideways acceleration limit 1.8 m/s², jerk 1.0 m/s³
- Lets go at 2.0 Nm hand force held for more than 5 frames, or 2.3 Nm at once
- Wheel speed at most 20 deg/s (0.2 deg per frame), wheel angle at most 30 deg, command at most 4 deg ahead of the wheel

Data file: `expert-k0_f024c32.zip`, attached to [release v1](https://github.com/48mc2npv9m-dot/expert-k0-logs/releases/tag/v1).

| Fragment | km/h | Wheel, deg | Sideways accel, m/s² | EPS steers | Request beyond the command, max | Hand force, max | Shows |
|---|---|---|---|---|---|---|---|
| `curve1` | 108-109 | -2.7 to 5.7 | 0.93 | 100% | 0.9 deg | 0.3 Nm | openpilot steers through a curve |
| `curve2` | 78-98 | -0.6 to 8.3 | 1.12 | 100% | 6.4 deg | 0.5 Nm | openpilot steers through a curve; held back by the limits; alert: "take control" |
| `curve3` | 82 | -7.4 to 0.0 | 0.76 | 100% | 0.6 deg | 0.2 Nm | openpilot steers through a curve |
| `low_speed_dropout` | 43-66 | -7.8 to 0.7 | 0.59 | 49% | 0.5 deg | 0.3 Nm | the EPS stops at 4.0 s when the speed falls below about 55 km/h; alert: "Steering unavailable below 55 km/h" |
