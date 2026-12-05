
import time
from src.voiceguard.analyzer import analyze_transcript

SAMPLE = (
    "You will receive guaranteed returns on this investment. "
    "Please invest all your savings."
)

WARMUP_RUNS = 100
BENCHMARK_RUNS = 10000

# Warm-up
for _ in range(WARMUP_RUNS):
    analyze_transcript(SAMPLE)

# Benchmark
start = time.perf_counter()

for _ in range(BENCHMARK_RUNS):
    analyze_transcript(SAMPLE)

elapsed = time.perf_counter() - start

average_ms = (elapsed / BENCHMARK_RUNS) * 1000
throughput = BENCHMARK_RUNS / elapsed

print("VOICEGUARD PERFORMANCE BENCHMARK")
print("--------------------------------")
print(f"Total analyses: {BENCHMARK_RUNS}")
print(f"Total time: {elapsed:.4f} seconds")
print(f"Average time per analysis: {average_ms:.4f} ms")
print(f"Analyses per second: {throughput:.2f}")
