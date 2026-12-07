```markdown
# Research Paper Disagreement Comparator

A workflow using the Groq API to compare pairs of computer science research papers across multiple prompting strategies (`zero_shot_prompt`, `few_shot_prompt`, `Structured_Reasoning`), return structured JSON outputs (`conflicting_claim`, `conflict_type`, `explanation`), and append human-readable run logs to disk.

## Project Structure

- `Assignment.ipynb` — Main notebook running paper pair comparisons across prompting strategies and evaluating/inspecting outputs.
- `prompts.py` — Prompt templates and formatting logic.
- `instruction_set.py` — System/task instruction definitions (`INSTRUCTIONS`) for each prompting mode.
- `Task1_json/` — Input JSON files for research paper pairs (`pair1.json`, `pair2.json`, `pair3.json`).
- `logs/logs.py` — Logging helper (`append_llm_log`) that appends formatted run entries to `logs/llm_logs.txt`.
- `logs/llm_logs.txt` — Persistent log file recording timestamps, models, prompt modes, parameters, inputs, and responses.
- `Research_Papers/` — Source research papers (ignored via `.gitignore`).
- `.env` — Local environment variables such as `GROQ_API_KEY` (ignored via `.gitignore`).

## Setup

1. **Install dependencies:**
   ```bash
   pip install -q groq

```

2. **Configure your API key:**
* **Local / VS Code:** Add your Groq API key to a `.env` file or set it as an environment variable before running the notebook:



```env
GROQ_API_KEY=your_groq_api_key_here

```

* **Google Colab:** Click the 🔑 **Secrets** icon in the left sidebar → **Add new secret** → name `GROQ_API_KEY`, value = your own API key (and toggle notebook access on so `userdata.get("GROQ_API_KEY")` can read it).

## Notebook Structure & Comparing Outputs

`Assignment.ipynb` is organized into dedicated cells per paper pair (`pair1`, `pair2`, `pair3` from `Task1_json/`) and per prompting strategy (`zero_shot_prompt`, `few_shot_prompt`, `Structured_Reasoning`) so you can run individual experiments or compare results across approaches:

* **Pair & Prompt Cells:** Run individual cells such as `research_paper_comparator(pair1, "zero_shot_prompt")`, `research_paper_comparator(pair2, "Structured_Reasoning")`, or `research_paper_comparator(pair3, "few_shot_prompt")` to inspect each strategy's output directly.
* **Side-by-Side Comparison:** Collect the returned JSON strings for a given pair across all three prompt modes and display them in a table or dictionary to compare `conflicting_claim`, `conflict_type`, and `explanation`.
* **Log Verification:** Every run appends a formatted entry to `logs/llm_logs.txt` with the timestamp, model, prompting mode, temperature, max tokens, input text, and response.

## How to Run & Reproduce JSON Outputs

1. Open `Assignment.ipynb` in VS Code, Jupyter, or Google Colab and select your Python environment.
2. Run the setup and connection cells to load `GROQ_API_KEY`, initialize the Groq client, and import `prompts.py`, `instruction_set.py`, and `logs/logs.py`.
3. Run the individual pair/mode cells or the comparison cell across `pair1`, `pair2`, and `pair3` and `zero_shot_prompt`, `few_shot_prompt`, and `Structured_Reasoning` to reproduce all JSON outputs.
4. Inspect the returned JSON objects in the cell outputs or review the full run history in `logs/llm_logs.txt`.

```

```
