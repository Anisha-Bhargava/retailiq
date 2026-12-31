# RetailIQ

AI-powered retail and supply chain intelligence system for Indian grocery stores and small supermarkets. Built as a college minor project by a 6-member team over 8 weeks.

**Core flow:** import products and sales, bill a customer, forecast demand, get a purchase plan within budget and storage limits, approve it, receive goods, see updated stock.

## Team

| Member | Role | Folder |
|---|---|---|
| Aayushi | UI/UX and frontend | `frontend/` |
| Anisha | Backend and security | `backend/` |
| Mayank | Inventory and billing | `backend/` |
| Shiwani | AI/ML | `ml/` |
| Aanya | Optimization and suppliers | `optimizer/` |
| Harshika | Cloud, DevOps and testing | `infra/` |

## Tech stack

React + Tailwind CSS | Flask | PostgreSQL + SQLAlchemy |Redis | pandas, scikit-learn, XGBoost | PuLP | Docker, AWS, GitHub Actions

## Repo structure

```
backend/     Flask API (app factory, routes, tests)
frontend/    React app
ml/          Forecasting code and notebooks
optimizer/   Budget optimizer and supplier scoring
infra/       Docker, CI and deployment
docs/        ER diagram, API contracts, reports
```

## Run the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example .env         # then fill in the values
python run.py
```

- Health check: http://127.0.0.1:5000/health
- API docs (Swagger): http://127.0.0.1:5000/docs
- Without `DATABASE_URL`, the app uses a local SQLite file. Use PostgreSQL for real work.

Run tests: `pytest` (inside `backend/`)

## Run the frontend

```bash
cd frontend
npm install
npm run dev
```

## Git rules

- `main`: demo-ready, updated on Fridays from `develop`.
- `develop`: integration branch.
- Work on `feature/<area>-<what>` or `fix/<what>`, branched from `develop`.
- Never push directly to `main` or `develop`. Open a pull request, get 1 approval, then merge.
- Commit messages: `feat:`, `fix:`, `docs:`, `test:`, `chore:` + short description.
- Never commit `.env`, passwords or keys.
- Only the backend lead creates database migrations (`flask db migrate`). Request schema changes in the group.
- Pull `develop` every morning.
