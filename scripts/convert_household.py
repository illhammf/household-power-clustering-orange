"""
convert_household.py
Mengubah household_power_consumption.txt (UCI, pemisah ';', data per menit)
menjadi file CSV yang siap dibuka di Orange Data Mining.

Output (disimpan di folder yang sama dengan file input):
  1. household_power_minute.csv  -> data per menit, pemisah koma (opsional, besar)
  2. household_power_daily.csv   -> ringkasan harian (~1.400 baris), yang dipakai di Orange

Cara pakai (Command Prompt / PowerShell):
  pip install pandas
  py convert_household.py "C:\\path\\ke\\household_power_consumption.txt"

Tambahkan --skip-minute kalau tidak perlu CSV per menit (lebih cepat, hemat disk).
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

FEATURES = [
    "Global_active_power",
    "Global_reactive_power",
    "Voltage",
    "Global_intensity",
    "Sub_metering_1",
    "Sub_metering_2",
    "Sub_metering_3",
]
SUB = ["Sub_metering_1", "Sub_metering_2", "Sub_metering_3"]
MEAN_ONLY = ["Global_active_power", "Global_reactive_power", "Voltage", "Global_intensity"]


def main() -> int:
    parser = argparse.ArgumentParser(description="TXT UCI -> CSV untuk Orange")
    parser.add_argument("input", help="Path file household_power_consumption.txt")
    parser.add_argument("--skip-minute", action="store_true",
                        help="Jangan tulis CSV per menit")
    args = parser.parse_args()

    src = Path(args.input)
    if not src.is_file():
        print(f"File tidak ditemukan: {src}", file=sys.stderr)
        return 1

    # 1) Baca: pemisah ';', tanda '?' dan sel kosong dibaca sebagai nilai kosong (NaN)
    df = pd.read_csv(
        src,
        sep=";",
        na_values=["?", ""],
        usecols=["Date", "Time"] + FEATURES,
        dtype={c: "float64" for c in FEATURES},
        low_memory=False,
    )
    print(f"Baris terbaca       : {len(df):,}")
    print(f"Baris dgn nilai kosong: {int(df[FEATURES].isna().any(axis=1).sum()):,}")

    # 2) Tanggal dd/mm/yyyy -> format ISO (yyyy-mm-dd) agar dikenali Orange sebagai tanggal
    df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y").dt.strftime("%Y-%m-%d")

    # 3) CSV per menit (opsional)
    out_dir = src.parent
    if not args.skip_minute:
        minute_path = out_dir / "household_power_minute.csv"
        df.to_csv(minute_path, index=False)
        print(f"Ditulis: {minute_path}")

    # 4) Ringkasan harian
    #    mean/sum otomatis mengabaikan nilai kosong (skipna) -> kolom Minutes_valid
    #    dan Missing_pct dicatat agar hari yang banyak datanya hilang bisa diperiksa.
    g = df.groupby("Date")
    daily = g[MEAN_ONLY].mean()
    for c in SUB:
        daily[f"{c}_mean"] = g[c].mean()
        daily[f"{c}_sum"] = g[c].sum(min_count=1)
    n_minutes = g.size()
    valid = g["Global_active_power"].count()
    daily["Minutes_total"] = n_minutes
    daily["Minutes_valid"] = valid
    daily["Missing_pct"] = ((n_minutes - valid) / n_minutes * 100).round(2)
    daily = daily.reset_index()
    daily["Month"] = pd.to_datetime(daily["Date"]).dt.month

    daily_path = out_dir / "household_power_daily.csv"
    daily.round(4).to_csv(daily_path, index=False)
    print(f"Ditulis: {daily_path}  ({len(daily):,} baris, {daily.shape[1]} kolom)")
    print(f"Hari dengan >=1 menit kosong: {int((daily['Missing_pct'] > 0).sum())}")
    print(f"Hari dengan >=10% kosong    : {int((daily['Missing_pct'] >= 10).sum())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
