"""Administration: approve organisers, categories, remove content, totals report."""
from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint("admin", __name__)

# --- DATABASE TRY / FALLBACK ---
# Try MySQL, if it fails (wrong password, not running) use the lists below
try:
    from app.db import get_connection
    HAS_DB = True
except Exception:
    HAS_DB = False
    get_connection = None

def get_categories_from_db():
    if not HAS_DB:
        return None
    try:
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT CategoryID as id, CategoryName as name FROM Category")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    except Exception:
        return None

# --- CATEGORIES ---
CATEGORIES = [
    {"id": 1, "name": "Environment", "description": "Park cleaners, tree planting, recycling", "events": 12},
    {"id": 2, "name": "Education", "description": "Tutoring, reading clubs, school support", "events": 8},
    {"id": 3, "name": "Health", "description": "Blood drives, wellness checks, awareness", "events": 5},
    {"id": 4, "name": "Community", "description": "Food drives, soup kitchens, elder care", "events": 15},
]
@bp.route("/admin/categories")
def admin_categories():
    cats = get_categories_from_db()
    if cats is None:
        cats = CATEGORIES
    return render_template("admin/categories.html", categories=cats)

@bp.route("/admin/categories/add", methods=["POST"])
def add_category():
    name = request.form.get("name")
    description = request.form.get("description")
    if name and description:
        new_id = max([category["id"] for category in CATEGORIES], default=0) + 1
        CATEGORIES.append({"id": new_id, "name": name, "description": description, "events": 0})
    return redirect(url_for("admin.admin_categories"))

@bp.route("/admin/categories/delete/<int:category_id>")
def delete_category(category_id):
    global CATEGORIES
    CATEGORIES = [category for category in CATEGORIES if category["id"] != category_id]
    return redirect(url_for("admin.admin_categories"))

# --- ORGANISATIONS ---
ORGANISATIONS = [
    {"id": 1, "name": "Green Earth NGO", "email": "info@greenearth.org", "status": "Pending"},
    {"id": 2, "name": "Youth Helpers", "email": "hello@youthhelpers.org", "status": "Approved"},
    {"id": 3, "name": "Community Cleaners", "email": "clean@community.org", "status": "Pending"},
]
def get_organisations_from_db():
    if not HAS_DB:
        return None
    try:
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT OrganisationID as id, OrgName as name, Email, ContactNumber as contact, Description as description, ApprovalStatus as status FROM Organisation")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    except Exception:
        return None

@bp.route("/admin/organisations/approve/<int:org_id>")
def approve_organisation(org_id):
    for org in ORGANISATIONS:
        if org["id"] == org_id:
            org["status"] = "Approved"
    return redirect(url_for("admin.admin_organisations"))

@bp.route("/admin/organisations/reject/<int:org_id>")
def reject_organisation(org_id):
    for org in ORGANISATIONS:
        if org["id"] == org_id:
            org["status"] = "Rejected"
    return redirect(url_for("admin.admin_organisations"))

# --- REPORTS ---
REPORTS = [
    {"id": 1, "type": "Inappropriate Content", "reported": "Beach Cleanup Event", "reporter": "Sarah M.", "reason": "Event description contains spam links", "status": "Pending", "date": "2026-12-10"},
    {"id": 2, "type": "Spam", "reported": "John D. (User)", "reporter": "Mike K.", "reason": "User posting repeated promotional content", "status": "Pending", "date": "2026-12-11"},
    {"id": 3, "type": "Fake Event", "reported": "Free Money Workshop", "reporter": "Anna L.", "reason": "Event seems fraudulent, no real venue", "status": "Pending", "date": "2026-12-12"},
]

@bp.route("/admin/report")
def admin_report():
    return render_template("admin/report.html", reports=REPORTS)

@bp.route("/admin/report/resolve/<int:report_id>")
def resolve_report(report_id):
    for r in REPORTS:
        if r["id"] == report_id:
            r["status"] = "Resolved"
    return redirect(url_for("admin.admin_report"))

@bp.route("/admin/report/dismiss/<int:report_id>")
def dismiss_report(report_id):
    global REPORTS
    REPORTS = [r for r in REPORTS if r["id"] != report_id]
    return redirect(url_for("admin.admin_report"))

@bp.route("/admin/dashboard")
def admin_dashboard():
    total_categories = len(CATEGORIES)
    total_reports = len(REPORTS)
    pending_reports = len([r for r in REPORTS if r["status"] == "Pending"])
    resolved_reports = len([r for r in REPORTS if r["status"] == "Resolved"])
    recent_reports = REPORTS[:3]

    total = len(organisations_list)
    pending = len([o for o in organisations_list if o["status"] == "Pending"])
    approved = len([o for o in organisations_list if o["status"] == "Approved"])
    rejected = len([o for o in organisations_list if o["status"] == "Rejected"])
    pending_list = [o for o in organisations_list if o["status"] == "Pending"]

    return render_template("admin/dashboard.html",
        total_categories=total_categories,
        total_reports=total_reports,
        pending_reports=pending_reports,
        resolved_reports=resolved_reports,
        recent_reports=recent_reports,
        total=total,
        pending=pending,
        approved=approved,
        rejected=rejected,
        pending_list=pending_list)

organisations_list = [
    {"id": 1, "name": "Green City Foundation", "category": "Environment - Park Cleanup", "contact": "Sarah Johnson", "email": "sarah@greencity.co.za", "location": "Johannesburg", "status": "Pending"},
    {"id": 2, "name": "Helping Hands", "category": "Community - Food Drive", "contact": "Thabo Mokoena", "email": "thabo@helpinghands.org", "location": "Soweto", "status": "Approved"},
    {"id": 3, "name": "Code4Youth", "category": "Education - Coding Workshop", "contact": "Lerato Dube", "email": "lerato@code4youth.co.za", "location": "Alexandra", "status": "Pending"},
    {"id": 4, "name": "Ocean Care", "category": "Environment - Beach Cleanup", "contact": "Mike Naidoo", "email": "mike@oceancare.co.za", "location": "Durban", "status": "Approved"},
]

@bp.route('/admin')
def dashboard():
    total_orgs = len(organisations_list)
    approved_orgs = len([o for o in organisations_list if o['status'] == 'Approved'])
    pending_orgs = len([o for o in organisations_list if o['status'] == 'Pending'])
    rejected_orgs = len([o for o in organisations_list if o['status'] == 'Rejected'])
    pending_list = [o for o in organisations_list if o['status'] == 'Pending'][:3]

    return render_template('admin/dashboard.html',
                           total=total_orgs,
                           approved=approved_orgs,
                           pending=pending_orgs,
                           rejected=rejected_orgs,
                           pending_list=pending_list)

@bp.route('/admin/organisations')
def organisations():
    search = request.args.get('search', '').lower()
    status_filter = request.args.get('status', '')

    filtered = organisations_list
    if search:
        filtered = [o for o in filtered if search in o['name'].lower()]
    if status_filter:
        filtered = [o for o in filtered if o['status'].lower() == status_filter.lower()]

    total = len(organisations_list)
    approved = len([o for o in organisations_list if o['status'] == 'Approved'])
    pending = len([o for o in organisations_list if o['status'] == 'Pending'])
    rejected = len([o for o in organisations_list if o['status'] == 'Rejected'])

    return render_template('admin/organisations.html',
                           organisations=filtered,
                           total=total,
                           approved=approved,
                           pending=pending,
                           rejected=rejected)

@bp.route('/admin/organisations/approve', methods=['POST'])
def approve_org():
    org_id = int(request.form.get('org_id'))
    for org in organisations_list:
        if org['id'] == org_id:
            org['status'] = 'Approved'
    return redirect(url_for('admin.organisations'))

@bp.route('/admin/organisations/reject', methods=['POST'])
def reject_org():
    org_id = int(request.form.get('org_id'))
    for org in organisations_list:
        if org['id'] == org_id:
            org['status'] = 'Rejected'
    return redirect(url_for('admin.organisations'))
