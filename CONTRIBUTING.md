# Contributing to PricePilot

PricePilot is a demonstration project: a Django API that computes demand, elasticity and revenue scenarios, and a React dashboard on top.

## Where help is most useful

- Making the models honest and testable: fixed input fixtures, expected outputs, and a note on what each model assumes.
- Swapping the hand-rolled regressors in `products/advanced_optimization.py` for a maintained library behind the same interface.
- Dashboard clarity: showing why a price was recommended, not just the number.

## Setup

```bash
# backend
cd price-optimiser-backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate && python manage.py runserver

# frontend
cd price-optimiser-frontend
npm install && npm start
```

## Pull requests

- One change per pull request, with the behaviour it affects and how you checked it.
- If you change a model, add a fixture-based test that pins the expected output.
- Do not describe the project as production-ready in code or docs; say what it actually does.
- If you used an AI assistant, say so and verify the output.

## Code of conduct

Be direct and be kind.
