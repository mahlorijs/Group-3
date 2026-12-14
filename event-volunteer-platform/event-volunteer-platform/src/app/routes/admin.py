"""Administration: approve organisers, categories, remove content, totals report."""
from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint("admin", __name__)

CATEGORIES = [
    {"id": 1, "name": "Environment", "description": "Park cleaners, tree planting, recycling", "events": 12},
    {"id": 2, "name": "Education", "description": "Tutoring, reading clubs, school support", "events": 8},
    {"id": 3, "name": "Health", "description": "Blood drives, wellness checks, awareness", "events": 5},
    {"id": 4, "name": "Community", "description": "Food drives, soup kitchens, elder care", "events": 15},
]
@bp.route("/admin/categories")
def admin_categories():
    return render_template("admin/categories.html", categories=CATEGORIES)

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