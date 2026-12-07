
This section is informative; the code below illustrates the rules and is not a required form.

Waiting on a condition instead of a fixed sleep (Python):

```python
# Flaky: the job may take longer than one second on a slow runner.
start_job()
time.sleep(1)
assert job_status() == "done"

# Waits on the condition, with an upper bound only as a safety net.
start_job()
wait_until(lambda: job_status() == "done", timeout=30)
```

An injected, fixed clock (Java):

```java
Clock clock = Clock.fixed(Instant.parse("2026-01-01T00:00:00Z"), ZoneOffset.UTC);
Invoice invoice = new Invoice(clock);
assertEquals(LocalDate.of(2026, 1, 31), invoice.dueDate());
```

A per-test temporary directory and a seeded generator (pytest):

```python
def test_export_writes_report(tmp_path):
    rng = random.Random(1234)
    rows = [rng.randint(0, 100) for _ in range(10)]
    export(rows, tmp_path / "report.csv")
    assert (tmp_path / "report.csv").exists()
```

