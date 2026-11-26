import time
from flask import Flask, jsonify, request

app = Flask(__name__)

retained_allocations = []


def burn_cpu(seconds: float) -> int:
    """Spin the CPU tightly until the target deadline."""
    deadline = time.perf_counter() + seconds
    iterations = 0
    while time.perf_counter() < deadline:
        iterations += 1
        _ = iterations * iterations
    return iterations


@app.route("/load", methods=["GET", "POST"])
def load_test():
    # Query/form/JSON parameters with defaults
    duration = float(request.values.get("duration", 10))       # total run time in seconds
    step_interval = float(request.values.get("step", 1.0))     # seconds per step
    mb_per_step = int(request.values.get("mb_per_step", 50))   # MB allocated each step
    cpu_slice = float(request.values.get("cpu_slice", 0.5))    # CPU burn seconds per step
    release_after = request.values.get("release", "false").lower() == "true"

    batch = []
    total_iterations = 0
    steps = 0
    start_time = time.perf_counter()
    end_time = start_time + duration

    while time.perf_counter() < end_time:
        steps += 1

        # Allocate ~1 MB per chunk (1024 * 1024 bytes)
        for _ in range(mb_per_step):
            batch.append(bytearray(1024 * 1024))

        # Burn CPU for cpu_slice (capped to remaining step/window time)
        remaining_window = max(0.0, end_time - time.perf_counter())
        burn_for = min(step_interval, cpu_slice, remaining_window)
        if burn_for > 0:
            total_iterations += burn_cpu(burn_for)

        # Sleep for any remaining interval time
        elapsed_in_step = burn_for
        sleep_for = min(max(0.0, step_interval - elapsed_in_step), max(0.0, end_time - time.perf_counter()))
        if sleep_for > 0:
            time.sleep(sleep_for)

    retained_allocations.append(batch)
    allocated_mb = len(batch)

    if release_after:
        retained_allocations.remove(batch)
        batch.clear()

    elapsed_total = round(time.perf_counter() - start_time, 2)

    return jsonify({
        "status": "completed",
        "elapsed_seconds": elapsed_total,
        "steps_executed": steps,
        "allocated_mb_this_request": allocated_mb,
        "retained_batches": len(retained_allocations),
        "cpu_iterations": total_iterations,
        "released": release_after,
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=True)
