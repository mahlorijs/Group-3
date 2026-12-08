# Local Event and Volunteer Management Platform

A web platform where community organisations (NGOs, schools, churches, clinics, sports clubs) post events and recruit volunteers, and where volunteers find opportunities, sign up, and keep a verified record of their hours.

**Methodology:** SDLC (state chosen model: Waterfall / Agile-Scrum / Iterative) with Git version control
**Due:** Monday, 14 December 2026

> **Data rule:** Use fictional test data only. Never commit real personal details or passwords.

## Team
| Name | Student No. | Role | GitHub |
| --- | --- | --- | --- |
| | | Project Manager / Scrum Master | |
| | | Business Analyst | |
| | | UI/UX Designer | |
| | | Developer | |
| | | Tester / Documentation Lead | |

## Tools
HTML, plain CSS, JavaScript, MySQL, Python (Flask), Git & GitHub.

## Repository layout
```
docs/     SDLC documents and group records
src/      Flask app, database scripts, PDF certificate generator
design/   Wireframes, mockups, diagrams (ERD, DFD, architecture)
tests/    Test plan, test cases (incl. full-event and waiting-list logic), bug log, UAT
```

## How to run the site
```bash
# 1. Clone and enter the project
git clone <repo-url> && cd event-volunteer-platform/src

# 2. Create a virtual environment and install dependencies
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Create the database
mysql -u root -p < database/schema.sql
mysql -u root -p volunteer_platform < database/seed.sql

# 4. Configure (copy and edit; never commit .env)
cp .env.example .env

# 5. Run
python run.py
```
Open http://127.0.0.1:5000

## Certificate generator
```bash
python scripts/generate_certificates.py            # all completed events
python scripts/generate_certificates.py --event 3  # one event
```
Writes PDF certificates to `src/certificates/`.

## Git workflow
- `main` - stable only, no direct commits
- `develop` - integration branch
- `feature/<name>` - one branch per feature (e.g. `feature/event-signup`, `feature/volunteer-certificates`)
- Merge into `develop` via pull request reviewed by at least one other member.
- Every member commits under their own account, with clear messages.
