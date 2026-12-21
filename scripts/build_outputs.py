"""Build combined CSV and hierarchical JSON datasets from subject CSV files.

Reads all subject CSVs from data/csv/, validates schema and coverage,
writes data/curriculum_b1_b9.csv, per-subject JSON files under data/json/,
and the combined hierarchical data/curriculum_b1_b9.json.
"""

from __future__ import annotations

import csv
import json
import os
import re
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = ROOT / "data" / "csv"
JSON_DIR = ROOT / "data" / "json"
COMBINED_CSV = ROOT / "data" / "curriculum_b1_b9.csv"
COMBINED_JSON = ROOT / "data" / "curriculum_b1_b9.json"

EXPECTED_COLUMNS = [
    "subject",
    "class_level",
    "strand_number",
    "strand_name",
    "sub_strand_number",
    "sub_strand_name",
    "content_standard_code",
    "content_standard",
    "indicator_code",
    "indicator",
    "exemplar",
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def infer_phase(class_level: str) -> str:
    m = re.search(r"(\d+)", class_level)
    if not m:
        return "Unknown"
    num = int(m.group(1))
    if 1 <= num <= 3:
        return "Lower Primary"
    if 4 <= num <= 6:
        return "Upper Primary"
    if 7 <= num <= 9:
        return "Junior High School (CCP)"
    return "Other"


def class_sort_key(class_level: str) -> tuple[int, str]:
    m = re.search(r"(\d+)", class_level)
    return (int(m.group(1)) if m else 999, class_level)


def build_subject_tree(subject_name: str, rows: list[dict[str, str]]) -> dict:
    classes: OrderedDict[str, dict] = OrderedDict()

    for row in rows:
        cls = row["class_level"].strip()
        if cls not in classes:
            classes[cls] = {
                "class_level": cls,
                "phase": infer_phase(cls),
                "_strands": OrderedDict(),
            }
        cls_node = classes[cls]

        s_num = row["strand_number"].strip()
        s_name = row["strand_name"].strip()
        s_key = s_num or s_name
        if s_key not in cls_node["_strands"]:
            cls_node["_strands"][s_key] = {
                "strand_number": s_num,
                "strand_name": s_name,
                "_sub_strands": OrderedDict(),
            }
        s_node = cls_node["_strands"][s_key]

        ss_num = row["sub_strand_number"].strip()
        ss_name = row["sub_strand_name"].strip()
        ss_key = ss_num or ss_name
        if ss_key not in s_node["_sub_strands"]:
            s_node["_sub_strands"][ss_key] = {
                "sub_strand_number": ss_num,
                "sub_strand_name": ss_name,
                "_standards": OrderedDict(),
            }
        ss_node = s_node["_sub_strands"][ss_key]

        cs_code = row["content_standard_code"].strip()
        cs_text = row["content_standard"].strip()
        cs_key = cs_code or cs_text
        if cs_key not in ss_node["_standards"]:
            ss_node["_standards"][cs_key] = {
                "content_standard_code": cs_code,
                "content_standard": cs_text,
                "indicators": [],
            }
        cs_node = ss_node["_standards"][cs_key]

        cs_node["indicators"].append(
            {
                "indicator_code": row["indicator_code"].strip(),
                "indicator": row["indicator"].strip(),
                "exemplar": row["exemplar"].strip(),
            }
        )

    ordered_classes = []
    for cls_key in sorted(classes.keys(), key=class_sort_key):
        cls_node = classes[cls_key]
        strands_out = []
        for s_node in cls_node["_strands"].values():
            sub_strands_out = []
            for ss_node in s_node["_sub_strands"].values():
                sub_strands_out.append(
                    {
                        "sub_strand_number": ss_node["sub_strand_number"],
                        "sub_strand_name": ss_node["sub_strand_name"],
                        "content_standards": list(ss_node["_standards"].values()),
                    }
                )
            strands_out.append(
                {
                    "strand_number": s_node["strand_number"],
                    "strand_name": s_node["strand_name"],
                    "sub_strands": sub_strands_out,
                }
            )
        ordered_classes.append(
            {
                "class_level": cls_node["class_level"],
                "phase": cls_node["phase"],
                "strands": strands_out,
            }
        )

    return {
        "subject": subject_name,
        "total_indicators": len(rows),
        "class_levels": ordered_classes,
    }


def main() -> None:
    JSON_DIR.mkdir(parents=True, exist_ok=True)
    csv_files = sorted(CSV_DIR.glob("*.csv"))
    if not csv_files:
        raise SystemExit(f"No CSV files found in {CSV_DIR}")

    all_rows: list[dict[str, str]] = []
    subjects_tree: list[dict] = []
    utf8_warnings: list[tuple[str, int]] = []

    for csv_path in csv_files:
        with csv_path.open("r", encoding="utf-8-sig", newline="") as fp:
            reader = csv.DictReader(fp)
            if reader.fieldnames != EXPECTED_COLUMNS:
                raise ValueError(
                    f"{csv_path.name} columns {reader.fieldnames} != expected {EXPECTED_COLUMNS}"
                )
            rows = list(reader)

        bad_count = sum(
            1 for r in rows if any(v and "\ufffd" in v for v in r.values())
        )
        if bad_count:
            utf8_warnings.append((csv_path.name, bad_count))

        subject_name = rows[0]["subject"].strip() if rows else csv_path.stem
        tree = build_subject_tree(subject_name, rows)
        subjects_tree.append(tree)

        out_json = JSON_DIR / f"{slugify(csv_path.stem)}.json"
        with out_json.open("w", encoding="utf-8", newline="\n") as fp:
            json.dump(tree, fp, ensure_ascii=False, indent=2)
            fp.write("\n")

        all_rows.extend(rows)

    # Sort combined CSV cleanly by subject then class number while keeping intra-class order
    indexed = list(enumerate(all_rows))
    indexed.sort(
        key=lambda item: (
            item[1]["subject"].strip().lower(),
            class_sort_key(item[1]["class_level"].strip()),
            item[0],
        )
    )
    sorted_rows = [r for _, r in indexed]

    with COMBINED_CSV.open("w", encoding="utf-8", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=EXPECTED_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted_rows)

    combined_payload = {
        "metadata": {
            "title": "Ghana Basic School Curriculum (GES / NaCCA, Basic 1-9)",
            "source": "Digitized from official NaCCA (nacca.gov.gh) and Ministry of Education Ghana (curriculumresources.edu.gh) curriculum PDFs",
            "total_subjects": len(subjects_tree),
            "total_indicators": len(sorted_rows),
        },
        "subjects": subjects_tree,
    }
    with COMBINED_JSON.open("w", encoding="utf-8", newline="\n") as fp:
        json.dump(combined_payload, fp, ensure_ascii=False, indent=2)
        fp.write("\n")

    print(f"Processed {len(csv_files)} subject CSVs -> {len(sorted_rows)} total rows")
    print(f"Wrote {COMBINED_CSV}")
    print(f"Wrote {COMBINED_JSON} + {len(subjects_tree)} files in {JSON_DIR}")
    if utf8_warnings:
        print("Rows containing Unicode replacement char (U+FFFD):", utf8_warnings)


if __name__ == "__main__":
    main()
