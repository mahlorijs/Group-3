"""Administration: approve organisers, categories, remove content, totals report."""
from flask import Blueprint

bp = Blueprint("admin", __name__)

CATEGORIES = [
    "Community",
    "Education",
    "Environment",
    "Health",
    "Senior Care",
]

# TODO: routes: /admin /admin/organisations /admin/categories /admin/events /admin/report
