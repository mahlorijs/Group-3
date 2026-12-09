"""Administration: approve organisers, categories, remove content, totals report."""
from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint("admin", __name__)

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