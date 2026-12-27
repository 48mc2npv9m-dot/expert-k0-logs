#!/usr/bin/env python3
"""Read the expert-k0 log fragments. Needs only Python 3.10 or newer, no extra packages.

  python read_logs.py expert-k0_a3c0e69.zip                 list the fragments
  python read_logs.py expert-k0_a3c0e69.zip curve1          table: speed, request, command, wheel, EPS state, hand force
"""
import bisect
import csv
import io
import json
import sys
import zipfile

EPS = {0: "unauthorized", 1: "authorized", 2: "available", 3: "ACTIVE", 4: "defect"}


def signed(value, bits):
  return value - (1 << bits) if value >> (bits - 1) else value


def decode(address, d):
  """The most useful signals. The full definitions are in the fork, psa_aee2010_r3.dbc."""
  if address == 0x3F2:  # steering command to the EPS
    return {"set_angle": signed(d[6] << 6 | d[7] >> 2, 14) / 10, "torque_factor": d[5] >> 1}
  if address == 0x305:  # steering wheel angle, 0x7FFF = not known yet
    return {"angle": signed(d[0] << 8 | d[1], 16) / 10}
  if address == 0x2F5:  # hand force on the wheel, Nm, as sent by the sensor
    return {"driver_torque": signed(d[1], 8) / 10}
  if address == 0x495:  # EPS state
    return {"eps_state": (d[2] >> 2) & 7}
  if address == 0x38D:  # speed, and a distance counter that starts at 0 here
    return {"speed_kmh": (d[0] << 8 | d[1]) / 100, "distance_m": (d[2] << 8 | d[3]) / 10}
  if address == 0x30D:  # wheel speeds
    return {k: (d[i] << 8 | d[i + 1]) / 100 for i, k in ((0, "fl"), (2, "fr"), (4, "rl"), (6, "rr"))}
  if address == 0x452:  # cruise state
    return {"cruise_type": d[0] & 3, "set_speed_kmh": d[1]}
  if address == 0x32D:  # yaw rate
    return {"yaw_deg_s": (d[4] << 4 | d[5] >> 4) * 0.08 - 163.84}
  return {}


def load(path, fragment):
  """Returns (can, messages). can: list of (t, kind, bus, address, bytes), messages: list of dicts."""
  with zipfile.ZipFile(path) as z:
    names = [n[:-len(".can.csv")] for n in z.namelist() if n.endswith(".can.csv")]
    base = next((n for n in names if n.endswith("_" + fragment)), None)
    if base is None:
      sys.exit(f"No fragment '{fragment}' in this file. Available: " + ", ".join(n.rsplit("/", 1)[-1].split("_", 1)[1] for n in names))
    rows = csv.DictReader(io.StringIO(z.read(base + ".can.csv").decode()))
    can = [(float(r["t"]), r["kind"], int(r["bus"]), int(r["address"], 16), bytes.fromhex(r["data"])) for r in rows]
    messages = [json.loads(line) for line in z.read(base + ".messages.jsonl").decode().splitlines()]
  return can, messages


def series(can, kind, bus, address, name):
  return [(t, decode(a, d)[name]) for t, k, b, a, d in can if (k, b, a) == (kind, bus, address)]


def at(points, t):
  i = bisect.bisect_right(points, t, key=lambda p: p[0]) - 1
  return points[i][1] if i >= 0 else None


def main():
  if len(sys.argv) < 2:
    sys.exit(__doc__)
  if len(sys.argv) == 2:
    with zipfile.ZipFile(sys.argv[1]) as z:
      for n in z.namelist():
        print(n, z.getinfo(n).file_size, "bytes")
    return
  can, messages = load(sys.argv[1], sys.argv[2])
  command = series(can, "tx", 0, 0x3F2, "set_angle")
  factor = series(can, "tx", 0, 0x3F2, "torque_factor")
  wheel = series(can, "rx", 0, 0x305, "angle")
  eps = series(can, "rx", 0, 0x495, "eps_state")
  speed = [(m["t"], m["vEgo"] * 3.6) for m in messages if m["type"] == "carState"]
  hand = [(m["t"], m["steeringTorque"]) for m in messages if m["type"] == "carState"]
  request = [(m["t"], m["steeringAngleDeg"]) for m in messages if m["type"] == "carControl"]
  alert = [(m["t"], (m["alertText1"] + " " + m["alertText2"]).strip()) for m in messages if m["type"] == "selfdriveState"]
  f = lambda x, n=1: "-" if x is None else f"{x:.{n}f}"
  print("   t  km/h  request  command  wheel  hand Nm  EPS           alert")
  for i in range(1, int(max(m["t"] for m in messages) * 4)):
    t = i / 4
    cmd = f(at(command, t)) if at(factor, t) == 100 else "-"
    print(f"{t:5.2f} {f(at(speed, t), 0):>4} {f(at(request, t)):>8} {cmd:>8} {f(at(wheel, t)):>6} {f(at(hand, t)):>7}   {EPS.get(at(eps, t), '-'):<13} {at(alert, t) or ''}")


if __name__ == "__main__":
  main()
