# Python standard

- Python 3.12, managed with uv. Run tools with `uv run`.
- Type hints on every public function. Google-style docstrings.
- `pathlib` for paths; `logging`, not `print`, in library code.
- Money is integer cents via `refund_desk.domain.money`; never floats.
