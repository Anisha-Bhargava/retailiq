# Contributing to RetailIQ

Welcome to RetailIQ! This document defines the development workflow and contribution guidelines for all team members.

## 1. Team Structure

| Member | Responsibility |
|---|---|
| Anisha | Backend and Security |
| Mayank | Inventory and Billing Backend |
| Aayushi | UI/UX and Frontend |
| Shiwani | Machine Learning and Forecasting |
| Aanya | Optimization and Supplier Scoring |
| Harshika | Cloud, DevOps and Testing |

## 2. Git Branching Strategy

We maintain two permanent branches:

- `main`: Stable, demo-ready code.
- `develop`: Integration branch where completed features are combined and tested.

Every team member must create temporary branches for individual tasks.

### Branch naming conventions

| Type | Format | Example |
|---|---|---|
| Feature | `feature/<area>-<name>` | `feature/inventory-crud` |
| Bug fix | `fix/<issue>` | `fix/billing-validation` |
| Documentation | `docs/<topic>` | `docs/api-guide` |
| Tests | `test/<area>` | `test/auth-api` |

Do not commit directly to `main` or `develop`.

## 3. Daily Development Workflow

### Step 1: Get the latest develop branch

```bash
git switch develop
git pull origin develop
```

### Step 2: Create a feature branch

```bash
git switch -c feature/your-feature-name
```

### Step 3: Work and commit

Make changes only within your assigned area unless coordinated with the relevant teammate.

```bash
git add .
git commit -m "feat: add inventory CRUD API"
```

### Step 4: Push your branch

```bash
git push -u origin feature/your-feature-name
```

### Step 5: Create a Pull Request

- Source: Your feature branch.
- Target: `develop`.
- Describe what changed.
- Mention how you tested it.
- Link the related task or issue when available.

### Step 6: Code Review and Merge

- At least one other team member should review the PR.
- Address requested changes before merging.
- Resolve review conversations.
- Merge only after approval and successful testing.
- Delete the temporary feature branch after merging.

## 4. Commit Message Convention

Use the following prefixes:

| Prefix | Purpose |
|---|---|
| `feat:` | New functionality |
| `fix:` | Bug fixes |
| `docs:` | Documentation |
| `test:` | Tests |
| `refactor:` | Code restructuring |
| `chore:` | Configuration and maintenance |

Examples:

```text
feat: add product management API
fix: prevent negative stock quantity
test: add billing endpoint tests
docs: update API documentation
chore: configure Docker environment
```

Keep commits small and descriptive.

## 5. Pull Request Guidelines

Every PR should include:

1. What changed?
2. Why was the change needed?
3. How was it tested?
4. Are there any breaking changes?

Additional guidelines:

- Screenshots are optional, not required.
- Include screenshots only when they genuinely help explain a UI change.
- Avoid combining unrelated features into one PR.
- Keep PRs focused and reasonably small.

## 6. Code Ownership and Coordination

- Work primarily within your assigned project folder.
- Coordinate before modifying another member's module.
- Discuss shared API contracts and database schema changes before implementation.
- Anisha coordinates backend database migrations.
- Do not independently modify shared configurations without informing the relevant team members.

## 7. Testing Requirements

Before raising a PR:

- Run relevant tests.
- Check for syntax and import errors.
- Verify that existing functionality still works.
- Do not merge code with known failing tests.

The team should run integration tests on `develop` before promoting changes to `main`.

## 8. Security Rules

Never commit:

- `.env` files.
- API keys or access tokens.
- Database passwords.
- Private credentials.
- Personal or sensitive data.

Use `.env.example` to document required environment variables without including actual secrets.

## 9. Release Workflow

When the integrated `develop` branch is stable:

1. Run the project's test suite.
2. Verify that integrated features work together.
3. Create a PR from `develop` into `main`.
4. Review and approve the release PR.
5. Merge only after verification.

Only tested and demo-ready code should reach `main`.

## 10. Important Team Rules

- Always pull the latest `develop` before starting a task.
- Never push directly to `main` or `develop`.
- Always use feature branches.
- Always create PRs targeting `develop`, except release PRs.
- Review teammates' code constructively.
- Communicate before changing shared interfaces or schemas.
- Never commit secrets or generated environment files.

**Let's build RetailIQ collaboratively, keep the code maintainable, and make every contribution reviewable.**