# Ghana Basic School Curriculum (GES / NaCCA, Basic 1–9)

An open, machine-readable dataset of the **Ghana Education Service (GES) / NaCCA** Basic School curriculum covering **Basic 1 through Basic 9** (Lower Primary, Upper Primary, and Junior High School Common Core Programme), provided in both **CSV** and **hierarchical JSON** formats.

> **Disclaimer:** This is an unofficial community-digitized dataset extracted from official PDF curriculum documents published by the **National Council for Curriculum and Assessment (NaCCA)** and the **Ministry of Education, Ghana** ([nacca.gov.gh](https://nacca.gov.gh/) and [curriculumresources.edu.gh](https://curriculumresources.edu.gh/)). Built for Ghanaian teachers, researchers, and EdTech developers.

---

## Coverage Overview

- **15 Subjects** · **4,305 Indicators / Rows** · **Basic 1 – Basic 9**

| Subject | Classes Covered | Rows (Indicators) | CSV | JSON |
| :--- | :--- | ---: | :--- | :--- |
| English Language | Basic 1 – Basic 9 | 769 | [English Language.csv](data/csv/English%20Language.csv) | [english-language.json](data/json/english-language.json) |
| Ghanaian Language | Basic 1 – Basic 9 | 595 | [Ghanaian Language.csv](data/csv/Ghanaian%20Language.csv) | [ghanaian-language.json](data/json/ghanaian-language.json) |
| Mathematics | Basic 1 – Basic 9 | 461 | [Mathematics.csv](data/csv/Mathematics.csv) | [mathematics.json](data/json/mathematics.json) |
| French Language | Basic 4 – Basic 9 | 450 | [French Language.csv](data/csv/French%20Language.csv) | [french-language.json](data/json/french-language.json) |
| Computing | Basic 4 – Basic 9 | 337 | [Computing.csv](data/csv/Computing.csv) | [computing.json](data/json/computing.json) |
| Science | Basic 1 – Basic 9 | 320 | [Science.csv](data/csv/Science.csv) | [science.json](data/json/science.json) |
| Physical Education | Basic 1 – Basic 9 | 269 | [Physical Education.csv](data/csv/Physical%20Education.csv) | [physical-education.json](data/json/physical-education.json) |
| Creative Arts | Basic 1 – Basic 6 | 265 | [Creative Arts.csv](data/csv/Creative%20Arts.csv) | [creative-arts.json](data/json/creative-arts.json) |
| Arabic | Basic 7 – Basic 9 | 199 | [Arabic.csv](data/csv/Arabic.csv) | [arabic.json](data/json/arabic.json) |
| Our World and Our People | Basic 1 – Basic 6 | 149 | [Our World and Our People.csv](data/csv/Our%20World%20and%20Our%20People.csv) | [our-world-and-our-people.json](data/json/our-world-and-our-people.json) |
| Religious and Moral Education | Basic 1 – Basic 9 | 147 | [Religious and Moral Education.csv](data/csv/Religious%20and%20Moral%20Education.csv) | [religious-and-moral-education.json](data/json/religious-and-moral-education.json) |
| Career Technology | Basic 7 – Basic 9 | 135 | [Career Technology.csv](data/csv/Career%20Technology.csv) | [career-technology.json](data/json/career-technology.json) |
| Creative Arts and Design | Basic 7 – Basic 9 | 101 | [Creative Arts and Design.csv](data/csv/Creative%20Arts%20and%20Design.csv) | [creative-arts-and-design.json](data/json/creative-arts-and-design.json) |
| Social Studies | Basic 7 – Basic 9 | 55 | [Social Studies.csv](data/csv/Social%20Studies.csv) | [social-studies.json](data/json/social-studies.json) |
| History | Basic 1 – Basic 6 | 53 | [History.csv](data/csv/History.csv) | [history.json](data/json/history.json) |

### Curriculum Scope Notes
- **Computing & French** begin at **Basic 4** in NaCCA's Standards-Based Curriculum (not offered in Basic 1–3).
- **Arabic** is published for **Basic 7–9 (CCP)** only (no Primary Arabic curriculum PDF is hosted by NaCCA/MoE).
- **History** and **Our World and Our People (OWOP)** are Primary subjects (**Basic 1–6**); in JHS (**Basic 7–9**), these transition into **Social Studies** and **Career Technology**.
- **Creative Arts** (**Basic 1–6**) transitions into **Creative Arts and Design** (**Basic 7–9**).

---

## Repository Structure

```text
ghana-basic-curriculum/
├── README.md
├── LICENSE
├── schema.json
├── data/
│   ├── curriculum_b1_b9.csv      # Combined flat CSV (all 15 subjects, 4,305 rows)
│   ├── curriculum_b1_b9.json     # Combined hierarchical JSON
│   ├── csv/                      # Individual subject CSVs (15 files)
│   └── json/                     # Individual subject JSONs (15 files)
└── scripts/
    └── build_outputs.py          # Generates combined CSV & hierarchical JSON from data/csv/
```

---

## Data Schema

Every CSV file (`data/csv/*.csv` and `data/curriculum_b1_b9.csv`) uses UTF-8 encoding and the following 11 columns:

| Column | Description | Example |
| :--- | :--- | :--- |
| `subject` | Subject name | `Mathematics` |
| `class_level` | Class level (`Basic 1` – `Basic 9`) | `Basic 4` |
| `strand_number` | Strand number | `1` |
| `strand_name` | Strand title | `NUMBER` |
| `sub_strand_number` | Sub-strand number | `1` |
| `sub_strand_name` | Sub-strand title | `Counting, Representation & Cardinality` |
| `content_standard_code` | NaCCA Content Standard code | `B4.1.1.1` |
| `content_standard` | Content Standard statement | `Describe numbers and the relationship...` |
| `indicator_code` | NaCCA Learning Indicator code | `B4.1.1.1.1` |
| `indicator` | Specific learning indicator | `Model number quantities...` |
| `exemplar` | Suggested teaching/learning exemplars | `E.g. 1. ...` |

See [schema.json](schema.json) for the formal JSON Schema.

---

## Quick Start

### Python (Pandas / CSV)
```python
import pandas as pd

df = pd.read_csv("data/curriculum_b1_b9.csv")
b7_science = df[(df["subject"] == "Science") & (df["class_level"] == "Basic 7")]
print(b7_science[["indicator_code", "indicator"]].head())
```

### JavaScript / Node.js (JSON)
```js
import fs from "node:fs";

const math = JSON.parse(fs.readFileSync("data/json/mathematics.json", "utf8"));
const basic4 = math.class_levels.find((c) => c.class_level === "Basic 4");
console.log(basic4.strands.map((s) => `${s.strand_number}. ${s.strand_name}`));
```

---

## Known Data Notes

- **PDF glyph encoding (`U+FFFD` / ``):** 36 rows in `exemplar` (24 in `Arabic.csv`, 12 in `Mathematics.csv` for Basic 7–9) contain Unicode replacement characters left over from special math/Arabic font glyphs in the original PDFs. Pull requests cleaning these up against the official PDFs are very welcome!
- **Rebuilding outputs:** After editing any CSV in `data/csv/`, run:
  ```bash
  python scripts/build_outputs.py
  ```

---

## Official Sources & Attribution

- **National Council for Curriculum and Assessment (NaCCA):** https://nacca.gov.gh/
- **Ministry of Education Curriculum Resources:** https://curriculumresources.edu.gh/

All original curriculum content is copyright © **NaCCA, Ministry of Education, Republic of Ghana**. Repository structure, schemas, and build scripts are licensed under the [MIT License](LICENSE).
