"""Verify the public measured captures and the rows matched to recorded screens."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def read_capture(manifest, name, count):
    path = HERE / name
    key = path.relative_to(ROOT).as_posix()
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != manifest[key]:
        raise ValueError(f"{name}: published file digest differs")
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        rows = list(reader)
    if len(rows) != count or len(reader.fieldnames) != 19:
        raise ValueError(f"{name}: unexpected capture dimensions")
    times = [float(row["elapsed_s"]) for row in rows]
    if times != sorted(times) or any(row["alt_mode"] != "0" for row in rows):
        raise ValueError(f"{name}: check time order and recorded mode")
    return rows


def check_row(rows, sheet_row, expected):
    row = rows[sheet_row - 2]  # spreadsheet row 1 contains column names
    for field, value in expected.items():
        if float(row[field]) != value:
            raise ValueError(f"Row {sheet_row}, {field}: expected {value}, found {row[field]}")


def main():
    manifest = json.loads((ROOT / "docs" / "evidence-manifest.json").read_text(encoding="utf-8"))
    digests = {item["file"]: item["public_sha256"] for item in manifest["artifacts"]}
    r6 = read_capture(digests, "r6-manual.csv", 2434)
    check_row(r6, 106, {"elapsed_s": 10.3917572, "relative_alt_m": -0.06, "alt_available": 1})
    check_row(r6, 1119, {"elapsed_s": 111.8007852, "relative_alt_m": 0.98, "target_alt_m": 0.98,
                         "vertical_speed_mps": 0.04, "swc_us": 1000, "throttle_us": 1009, "alt_age_ms": 10})
    if any(row["baro_diag_valid"] != "0" or row["pressure_hpa"] != "NaN"
           or row["sensor_temp_c"] != "NaN" for row in r6):
        raise ValueError("R6 raw pressure/temperature validity differs from documented capture")

    r16 = read_capture(digests, "r16-manual.csv", 3144)
    check_row(r16, 6, {"elapsed_s": 0.701215303, "diag_version": 16, "mag_status": 1, "mag_sequence": 93,
                       "mag_x_uT": 14.1875, "mag_y_uT": -32.1875, "mag_z_uT": -35})
    if any(float(row["pos_hold_state"]) == 8 for row in r16):
        raise ValueError("R16 position-hold state differs from the reviewed manual flight")
    for number, time, commands in [
        (2441, 257.62943, (15542, 15766, 15202, 15008)),
        (2591, 273.5624472, (13894, 15918, 16622, 14564)),
        (2843, 299.6605687, (14244, 16212, 16190, 14513)),
    ]:
        expected = {f"m{i}_ccr": value for i, value in enumerate(commands, 1)}
        check_row(r16, number, {"elapsed_s": time, **expected})
    print("R6: 2434 rows and screen values verified. R16: 3144 rows and three CCR anchors verified.")


if __name__ == "__main__":
    main()
