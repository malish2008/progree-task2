import csv
import matplotlib.pyplot as plt

def load(name):
    with open(name) as f:
        rows = list(csv.DictReader(f))
    time = [float(r["time"]) for r in rows if float(r["time"]) <= 60]
    error = [float(r["error"]) for r in rows][:len(time)]
    return time, error

runs = [("p_only_log.csv", "P only (4, 0, 0)"),
        ("final_pid_log.csv", "PID (4, 0.1, 0.02)")]

fig, axes = plt.subplots(2, 1, figsize=(12, 7), sharex=True, sharey=True)
for ax, (file, title) in zip(axes, runs):
    time, error = load(file)
    average = sum(abs(e) for e in error) / len(error)
    ax.plot(time, error, linewidth=0.8)
    ax.axhline(0, color="black", linewidth=0.5)
    ax.set_title(f"{title}: average error {average:.3f}")
    ax.set_ylabel("error")

axes[-1].set_xlabel("time (seconds)")
plt.tight_layout()
plt.savefig("pid_comparison.png", dpi=200)
plt.show()