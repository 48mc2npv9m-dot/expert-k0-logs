# ad2bae5: Baseline: openpilot only watches

No steering commands. The panda runs in the `noOutput` safety mode and sends nothing to the car. The driver steers.

- Commit: `ad2bae5`
- Steering commands: none
- The EPS state stays at 0 (unauthorized)

Data file: `expert-k0_ad2bae5.zip`, attached to the release.

| Fragment | km/h | Wheel, deg | Sideways accel, m/s2 | EPS steers | Request beyond the command, max | Hand force, max | Shows |
|---|---|---|---|---|---|---|---|
| `baseline` | 95-101 | -19.1 to -1.2 | 1.97 | 0% | 0.0 deg | 4.0 Nm | the driver steers through a curve, EPS never active |
