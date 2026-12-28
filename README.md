# Peugeot Expert K0: steering log fragments

Short, cleaned pieces of drives with an openpilot port for the Peugeot Expert K0 facelift (automatic, factory ACC). Five versions of the port, so the effect of the steering limits can be compared.

| Version | What it is |
|---|---|
| [ad2bae5](ad2bae5/README.md) | Baseline: openpilot only watches |
| [1ef1241](1ef1241/README.md) | First steering limits |
| [6b0984a](6b0984a/README.md) | Holds at the limit |
| [f024c32](f024c32/README.md) | Higher hand force |
| [a3c0e69](a3c0e69/README.md) | More steering in curves |

Matching software: [expert-k0-v1.0](https://github.com/48mc2npv9m-dot/openpilot/releases/tag/expert-k0-v1.0)

**Please note**

- This is research data from a community fork. It is not supported by comma or sunnypilot.
- The fork is not safety-certified. Use at your own risk.
- Sharp curves are left out on purpose, for privacy. The data looks gentler than real driving, so do not use it to judge how the port handles sharp curves.

The data files are attached to [release v1](https://github.com/48mc2npv9m-dot/expert-k0-logs/releases/tag/v1), one zip per version. In total there are 19 fragments.

## Reading the data

```
python read_logs.py expert-k0_a3c0e69.zip
python read_logs.py expert-k0_a3c0e69.zip curve1
```

Every fragment is 8 seconds and has two files:

- `*.can.csv`: raw CAN frames. Columns `t` (seconds from the start of the fragment), `kind` (`rx` received, `tx` sent by openpilot, `blocked` refused by the panda), `bus`, `address`, `data` (hex).
- `*.messages.jsonl`: one openpilot message per line: `carState`, `carControl`, `controlsState`, `selfdriveState`, `selfdriveStateSP`, `liveParameters`, `lateralDelay`, `lateralPlan`.

Buses: 0 main (EPS), 1 ADAS, 2 camera.

| Address | Content |
|---|---|
| 0x2F5 | hand force on the wheel |
| 0x305 | wheel angle |
| 0x30D | wheel speeds |
| 0x32D | yaw rate, brake |
| 0x38D | speed |
| 0x3F2 | steering command |
| 0x452 | cruise state |
| 0x495 | EPS state: 0 unauthorized, 1 authorized, 2 available, 3 active, 4 defect |

Signal definitions: [`psa_aee2010_r3.dbc`](https://github.com/48mc2npv9m-dot/openpilot/blob/expert-k0-v1.0/opendbc_repo/opendbc/dbc/psa_aee2010_r3.dbc) in the fork. In comma's own opendbc, only the names of the checksum and counter in 0x32D differ.

## Hardware

- Bus 1 (HS2/ADAS) most likely runs over the A10/A11 pair of the USB-C connector. The stock comma cable that came with my comma four has no continuity from A10/A11 to any contact at the other end, and bus 1 stayed empty with it. With my full USB 3.1 monitor cable (measured: A10→B3, A11→B2) all three buses worked. I did not measure the Konik long cable, but bus 1 works with it.
- Advice: use a full-featured USB-C cable (all wires, USB 3.1 Gen 2) with straight plugs at both ends. Angled plugs don't fit the PSA harness box or the comma four (they do fit the comma 3X).
- My own setup is the Konik long cable. It has an angled plug at the harness end: I trimmed its plug housing to fit and fixed it with hot glue and a tie-wrap for strain relief. A straight cable avoids that.

## Good to know

- The Expert's power steering (EPS) refuses steering commands below about 55 km/h and reports "unauthorised" there, also with only the stock LKA and when openpilot sends nothing. See `low_speed_dropout`. A Peugeot 3008 (2019) owner reports the same ~54 km/h limit (sunnypilot community forum: [Peugeot 3008 II P84 pre-facelift](https://community.sunnypilot.ai/t/peugeot-3008-ii-p84-pre-facelift-2017-2020-comma-4/6003)), while Tuom's [Berlingo](https://github.com/sunnypilot/opendbc/pull/616) (K9, without ACC) steers almost to walking pace. So the limit differs per model or EPS; the exact cause is unknown.
- Wheel angle and yaw rate: positive is left. All curvature values and the Y values in `lateralPlan` (metres): positive is right.
- `lateralPlan` is a small part of `modelV2`, `liveParameters` is called `vehicleParameters` in newer openpilot versions.
- The limits are calculated with another vehicle model. The real sideways acceleration is about two thirds of the number.

## What was removed or changed

- Only the addresses and messages above are included. There is no location, video, identity, date or time of day.
- The distance counter in 0x38D starts at 0 in every fragment. Its checksum was corrected to match.
- Fragments are short, are not in driving order, and were chosen so their shape fits many roads. Sharp curves are left out for that reason, so these pieces are gentler than the average curve.
- Alerts about the driver were blanked.

## Supported and related models

The fork is made for the facelift (2024 onwards) of the Peugeot Expert K0 and tested on one van: my 2024 facelift (automatic). Other facelift Experts will not be recognised automatically (see below). Pre-facelift vans (2016–2023) are not supported: they were not tested, and their electronics (BSI, camera, EPS) may differ.

These vans share the Expert's platform (EMP2 / K0). Their facelift versions (2024 onwards) are untested: Peugeot Traveller, Citroën Jumpy and SpaceTourer, Opel Vivaro and Zafira Life, Toyota ProAce and ProAce Verso, Fiat Scudo and Ulysse, and camper conversions on these vans (for example Pössl Campster and Crosscamp).

Older generations with the same names use a different platform and are not covered (for example Opel Vivaro before 2019 and Citroën Jumpy before 2016).

The fork recognises a van by the serial number of my ABS unit; other Experts will not be recognised automatically, and neither will the related models. Their steering (EPS) may also behave differently. Treat the fork as a starting point, not as support for the related models.

## Questions

The PSA community on the comma.ai Discord may be able to help (https://discord.comma.ai, channel #peugeot-citroen-opel).

## Acknowledgements

This work builds on and was helped by:

- elkoled: PSA port, psa-sunny fork ([elkoled/openpilot](https://github.com/elkoled/openpilot)), PSA logreader and car state code
- comma.ai: [openpilot](https://github.com/commaai/openpilot) and [opendbc](https://github.com/commaai/opendbc)
- [sunnypilot](https://github.com/sunnypilot/sunnypilot)
- Tuom: public Berlingo route used for comparison ([sunnypilot/opendbc PR 616](https://github.com/sunnypilot/opendbc/pull/616))
- Konik: PSA harness and cable

Code written and analysed with Claude Code, tested by me in the van.

## License

Copyright (c) 2026 48mc2npv9m-dot

- Data files in the release and the READMEs: [CC BY 4.0](LICENSE)
- `read_logs.py`: [MIT](LICENSE-MIT)

