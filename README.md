<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.png" />
    <img alt="Ghana Basic Curriculum (Basic 1 to 9): 15 Subjects, 4,305 Indicators in CSV and JSON" src="assets/banner-light.png" width="100%" />
  </picture>
</p>

# Ghana Basic School Curriculum (Basic 1–9)

Machine-readable **GES / NaCCA** curriculum dataset (**15 subjects · 4,305 indicators · Basic 1–9**) in **CSV** and **JSON**.

**[Open Interactive Curriculum Explorer →](https://josephstanley7.github.io/ghana-basic-curriculum/)**

---

## Subjects & Downloads

| Subject | Classes | Indicators | Downloads |
| :--- | :--- | ---: | :--- |
| English Language | B1–B9 | 769 | [CSV](data/csv/English%20Language.csv) · [JSON](data/json/english-language.json) |
| Ghanaian Language | B1–B9 | 595 | [CSV](data/csv/Ghanaian%20Language.csv) · [JSON](data/json/ghanaian-language.json) |
| Mathematics | B1–B9 | 461 | [CSV](data/csv/Mathematics.csv) · [JSON](data/json/mathematics.json) |
| French Language | B4–B9 | 450 | [CSV](data/csv/French%20Language.csv) · [JSON](data/json/french-language.json) |
| Computing | B4–B9 | 337 | [CSV](data/csv/Computing.csv) · [JSON](data/json/computing.json) |
| Science | B1–B9 | 320 | [CSV](data/csv/Science.csv) · [JSON](data/json/science.json) |
| Physical Education | B1–B9 | 269 | [CSV](data/csv/Physical%20Education.csv) · [JSON](data/json/physical-education.json) |
| Creative Arts | B1–B6 | 265 | [CSV](data/csv/Creative%20Arts.csv) · [JSON](data/json/creative-arts.json) |
| Arabic | B7–B9 | 199 | [CSV](data/csv/Arabic.csv) · [JSON](data/json/arabic.json) |
| Our World and Our People | B1–B6 | 149 | [CSV](data/csv/Our%20World%20and%20Our%20People.csv) · [JSON](data/json/our-world-and-our-people.json) |
| Religious and Moral Education | B1–B9 | 147 | [CSV](data/csv/Religious%20and%20Moral%20Education.csv) · [JSON](data/json/religious-and-moral-education.json) |
| Career Technology | B7–B9 | 135 | [CSV](data/csv/Career%20Technology.csv) · [JSON](data/json/career-technology.json) |
| Creative Arts and Design | B7–B9 | 101 | [CSV](data/csv/Creative%20Arts%20and%20Design.csv) · [JSON](data/json/creative-arts-and-design.json) |
| Social Studies | B7–B9 | 55 | [CSV](data/csv/Social%20Studies.csv) · [JSON](data/json/social-studies.json) |
| History | B1–B6 | 53 | [CSV](data/csv/History.csv) · [JSON](data/json/history.json) |

**Full datasets:** [curriculum_b1_b9.csv](data/curriculum_b1_b9.csv) · [curriculum_b1_b9.json](data/curriculum_b1_b9.json) · [schema.json](schema.json)

---

## Quick Start

```python
import pandas as pd

df = pd.read_csv("data/curriculum_b1_b9.csv")
print(df[(df["subject"] == "Mathematics") & (df["class_level"] == "Basic 4")][["indicator_code", "indicator"]].head())
```

<details>
<summary>Schema &amp; Repo Notes</summary>

* **Columns:** `subject`, `class_level`, `strand_number`, `strand_name`, `sub_strand_number`, `sub_strand_name`, `content_standard_code`, `content_standard`, `indicator_code`, `indicator`, `exemplar`
* **Structure:** `data/csv/` (15 CSVs), `data/json/` (15 hierarchical JSONs), `docs/` (GitHub Pages explorer), `scripts/build_outputs.py` (rebuilds combined CSV & JSONs)
* **Scope:** Computing & French begin at Basic 4; Arabic covers Basic 7–9; History & OWOP cover Basic 1–6 (transitioning to Social Studies & Career Technology in JHS).
* **Known data note:** 36 `exemplar` cells across `Arabic.csv` (24) and `Mathematics.csv` B7–B9 (12) contain `` characters from PDF glyph extraction. PRs welcome.

</details>

---

**Sources:** [NaCCA](https://nacca.gov.gh/) & [Ministry of Education Ghana](https://curriculumresources.edu.gh/) (curriculum content © NaCCA, Ministry of Education). Tooling & schema under [MIT License](LICENSE).
