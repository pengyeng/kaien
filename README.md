# kaien

A tiny web app that adds two numbers: an HTML page with two textboxes and a Python API that returns the sum.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Page with the `number1` / `number2` inputs; posts them to the API and shows the result. |
| `main.py` | Python HTTP server (standard library only). Serves `index.html` and the `POST /api/sum` endpoint. |
| `calculate.py` | `calculate(num1, num2)` — the sum logic, unchanged from the original CLI version. |

## Running it

```bash
python3 main.py
```

Then open http://localhost:8000 in a browser, enter two numbers, and click **Calculate**.

## API

`POST /api/sum`

Request:

```json
{ "number1": "2.5", "number2": "4" }
```

Response:

```json
{ "result": 6.5 }
```

Invalid or missing numbers return `400` with `{ "error": "number1 and number2 must be numbers" }`.

## What changed from the original program

`main.py` used to be an interactive command-line script that asked for a name and two numbers with `input()` and printed the sum. It is now an HTTP server, and the user interface lives in `index.html`. The arithmetic still comes from `calculate.py`, and no third-party packages are required.
