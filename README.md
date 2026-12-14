# App

We are running a pure Python text-processing and training pipeline that evaluates user review logs. The script technically executes to completion, but our telemetry shows three severe operational failures that make it unviable for production.

## 📝 Your Task (25 Mins)

Audit the `TextTrainingPipeline` class in `main.py` to find and fix the root causes of these three symptoms:

- **Severe Slowness:** The execution time climbs sharply as the dataset scales.
- **Redundant Compute:** CPU utilization profiles show the system is wasting massive clock cycles re-processing identical operations.
- **Data Discrepancies:** The final count of processed records does not match our expected validation baselines.

Your refactored pipeline must process the raw dataset accurately while bringing execution latency down to an optimal minimum.

### Rules

- A row is **corrupt** if its text starts with `INVALID RECORD`. Corrupt rows must not be tokenized, trained on, or counted.
- Keep the 5 training checkpoints. Every valid row must still be trained on in every checkpoint.
- Do **not** modify the simulation lag times inside `mock_heavy_tokenizer` and `mock_gradient_update`.
- Do **not** modify the measurement helper that counts tokenizer calls.
- Do **not** change the code under `if __name__ == "__main__":`.
- Standard library only.

### Baseline: what the original script prints

| Output line | Original |
|---|---|
| `Total Time Taken` | about 3.8 seconds |
| `Final records in dataset memory loop` | 150 |
| `Tokenizer calls` | 750 |

### Expected output after your fix

| Output line | Expected |
|---|---|
| `Total Time Taken` | well under 0.1 seconds |
| `Final records in dataset memory loop` | 135 |
| `Tokenizer calls` | 1 |

---

## 🚀 How to Run

```bash
./run.sh
```

---

## 🧪 Run Tests

Unit tests are located in `test_sample.py`. Add your own cases there to check your work.

```bash
./run_unittests.sh
```

---

## 🗂️ Project Structure

```
├── main.py             # Write your solution here
├── test_sample.py      # Unit tests
├── run.sh              # Runs your solution
├── run_unittests.sh    # Runs all unit tests
└── README.md           # This file
```
