# Supplementary material

Supplementary material for the paper:

**Remembering Beyond English: A Structured Review of Language, Script, and
Robustness Blind Spots in Benchmarks for Conversational Agent Memory**
Nikesh Kumar, Rashmi Sharma, Aditee Mattoo
Noida Institute of Engineering and Technology, Uttar Pradesh, India

## Contents

| File | What it holds |
| --- | --- |
| `coding_sheet.csv` | All 32 reviewed benchmarks coded on the 13 dimensions, with an evidence note and a confidence level for each |
| `exclusion_list.csv` | Representative examples of the 16 excluded works, with the reason for each (not an exhaustive list) |
| `make_table.py` | Builds the coding table (Table I) from `coding_sheet.csv` |
| `make_figs.py` | Builds the coverage and provenance figures from `coding_sheet.csv` |

## Coding sheet columns

`id`, `benchmark`, `citekey`, `year`, `venue`, `languages`

Then the 13 coded dimensions, each one of `Y` (present), `P` (partial),
`N` (absent) or `NS` (not stated):

- **Language:** `non_english`, `parallel_multi`, `indic`, `romanized`, `code_mixed`
- **Robustness:** `surface_noise`
- **Operations:** `update`, `forgetting`, `privacy`, `identity`
- **Evaluation:** `stagewise`, `uncertainty`, `llm_judge`

Then:

- `data_source` — how the user turns were produced, in the paper's words
- `provenance` — `typed`, `scripted`, `llm` or `NS`
- `category` — the primary category `A` to `F`, assigned by the task the
  benchmark's main score is computed on
- `coding_note` — the evidence for the cells that are not obvious
- `confidence` — the coder's confidence in the row

## How to rebuild the tables

```
python make_table.py      # writes the LaTeX for Table I
python make_figs.py       # writes the figures
```

Both read `coding_sheet.csv` and need only Python 3 with `matplotlib`
for the figures.

## Reproducing the counts

Every count in the paper comes from `coding_sheet.csv`. For example, the
number of English-only benchmarks:

```
python -c "import csv; rows=list(csv.DictReader(open('coding_sheet.csv'))); print(sum(1 for r in rows if r['non_english']=='N'))"
```
