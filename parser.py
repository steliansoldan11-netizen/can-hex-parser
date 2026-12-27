import csv
import sys


def parse_line(line: str) -> list[str]:
    parts = line.strip().split()
    if len(parts) < 2:
        return []
    frame_id, payload = parts[0], "".join(parts[1:])
    return [frame_id, payload, str(len(payload) // 2)]


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python parser.py input.log output.csv")
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, "r", encoding="utf-8") as f_in, open(dst, "w", newline="", encoding="utf-8") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["frame_id", "payload_hex", "dlc"])
        for line in f_in:
            row = parse_line(line)
            if row:
                writer.writerow(row)


if __name__ == "__main__":
    main()
