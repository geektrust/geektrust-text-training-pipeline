import time
import random

# ---- SIMULATED BACKEND (Do not modify the simulation lag times inside these functions) ----


def mock_heavy_tokenizer(text: str) -> list:
    """Simulates a heavy text cleaning and tokenization process (e.g., regex/stemming)."""
    time.sleep(0.005)
    return [word.lower() for word in text.split() if len(word) > 2]


def mock_gradient_update(features: list, label: int, weights: dict) -> dict:
    """Simulates calculating gradient vectors and updating parameters."""
    for token in features:
        weights[token] = weights.get(token, 0.0) + (label * 0.01)
    return weights


# ---- MEASUREMENT HELPER (Do not modify) ----
# Counts how many times the tokenizer is called. The simulated delay above is untouched.

_real_tokenizer = mock_heavy_tokenizer
tokenizer_calls = 0


def mock_heavy_tokenizer(text: str) -> list:
    global tokenizer_calls
    tokenizer_calls += 1
    return _real_tokenizer(text)


# ---- THE PIPELINE TO AUDIT AND REFACTOR ----


class TextTrainingPipeline:
    def __init__(self, dataset: list):
        self.dataset = dataset
        self.weights = {}

    def run_training_pipeline(self):
        start_time = time.time()

        # --- PHASE 2: PROCESSING & MODEL TRAINING ---
        # We simulate iterating over 5 distinct training optimization checkpoints

        for checkpoint in range(5):
            print(f"Executing training checkpoint {checkpoint}...")

            all_tokens = []

            # Symptom: Redundant Compute
            for row in self.dataset:
                tokens = mock_heavy_tokenizer(row["text"])
                all_tokens.extend(tokens)
                self.weights = mock_gradient_update(tokens, row["label"], self.weights)

            # --- PHASE 3: METRIC SUMMARY GENERATION ---
            # Symptom: Severe Slowness

            vocab_string = ""
            for token in all_tokens:
                vocab_string += token + ","

        print(f"\nPipeline finished. Total Time Taken: {time.time() - start_time:.2f} seconds")
        print(f"Final records in dataset memory loop: {len(self.dataset)}")
        print(f"Tokenizer calls: {tokenizer_calls}")


# Do not change the code below
if __name__ == "__main__":
    print("Generating mockup dataset...")

    # Generate 150 mock data rows (interspersing corrupt rows to trigger the filtration bug)
    mock_data = []
    for i in range(150):
        if i % 10 == 0:
            text_payload = "INVALID RECORD BAD TRAFFIC"
        else:
            text_payload = "Excellent performance from this software implementation pipeline"
        mock_data.append({"text": text_payload, "label": i % 2})

    print(f"Initial raw dataset size: {len(mock_data)} records")
    pipeline = TextTrainingPipeline(mock_data)

    print("Starting pipeline test execution...")
    pipeline.run_training_pipeline()
