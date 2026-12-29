# llm-eval-chemistry

A minimal, ready-to-run evaluation scaffold for **chemistry-focused LLM outputs**. 
It includes a small prompt set, rule-based metrics, and a rubric to check **factual accuracy, numeric correctness, terminology coverage, SMILES validity**, and **reasoning quality**.

## Quick Start
```bash
conda env create -f environment.yml
conda activate llm-eval-chem
python eval/evaluate.py --prompts data/prompts.jsonl --outputs data/sample_model_outputs.jsonl --report out/report.csv --summary out/summary.md
jupyter notebook notebooks/quick_start.ipynb
```

## Files
- `data/prompts.jsonl` — prompt set with expected signals
- `data/sample_model_outputs.jsonl` — example outputs
- `eval/metrics.py` — metrics implementation
- `eval/evaluate.py` — CLI to score outputs
- `docs/rubric.md` — scoring rubric
- `notebooks/quick_start.ipynb` — demonstration notebook
- `environment.yml` — conda environment

MIT License.
