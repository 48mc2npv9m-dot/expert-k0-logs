# 1ef1241: First steering limits

openpilot steers with careful limits. Known weakness: steering stops completely when the wheel passes the acceleration limit in a curve.

- Commit: `1ef1241`
- Sideways acceleration limit 1.5 m/s², jerk 1.0 m/s³
- Lets go at 1.5 Nm hand force held for 5 frames, or 2.0 Nm at once
- Wheel speed at most 20 deg/s (0.2 deg per frame), wheel angle at most 30 deg, command at most 4 deg ahead of the wheel

Data file: `expert-k0_1ef1241.zip`, attached to [release v1](https://github.com/48mc2npv9m-dot/expert-k0-logs/releases/tag/v1).

| Fragment | km/h | Wheel, deg | Sideways accel, m/s² | EPS steers | Request beyond the command, max | Hand force, max | Shows |
|---|---|---|---|---|---|---|---|
| `curve1` | 60-65 | -14.6 to 1.2 | 1.03 | 99% | 1.7 deg | 1.9 Nm | openpilot steers through a curve; held back by the limits; alert: "Changing Lanes", "Steer Left" |
| `curve2` | 83 | -0.7 to 9.4 | 1.35 | 100% | 1.4 deg | 0.3 Nm | openpilot steers through a curve |
| `curve3` | 60-84 | 0.1 to 9.7 | 0.91 | 100% | 11.4 deg | 0.5 Nm | openpilot steers through a curve; held back by the limits; alert: "Steering unavailable", "take control" |
| `low_speed_dropout` | 30-71 | 0.1 to 18.1 | 0.41 | 49% | 1.3 deg | 2.1 Nm | the EPS stops at 4.0 s when the speed falls below about 55 km/h; alert: "Steering unavailable below 55 km/h" |
