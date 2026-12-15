"""Guest pages: home, about."""
import calendar as calendar_utils
from datetime import date

from flask import Blueprint, abort, render_template, request

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/about")
def about():
    return render_template("about.html")


@bp.route("/events")
def events():
    return render_template("events.html")


@bp.route("/events/<int:event_id>")
def event_detail(event_id):
    return render_template("event_detail.html", event_id=event_id)


@bp.route("/calendar")
def calendar():
    today = date.today()
    try:
        year = int(request.args.get("year", today.year))
        month = int(request.args.get("month", today.month))
    except ValueError:
        abort(400, description="Year and month must be integers.")

    if not 1 <= year <= 9999 or not 1 <= month <= 12:
        abort(400, description="Year or month is out of range.")

    selected_day = request.args.get("day")
    if selected_day is not None:
        try:
            selected_day = int(selected_day)
        except ValueError:
            abort(400, description="Day must be an integer.")
        if not 1 <= selected_day <= calendar_utils.monthrange(year, month)[1]:
            abort(400, description="Day is out of range for this month.")

    if month == 1:
        prev_year, prev_month = (year - 1, 12) if year > 1 else (year, month)
    else:
        prev_year, prev_month = year, month - 1

    if month == 12:
        next_year, next_month = (year + 1, 1) if year < 9999 else (year, month)
    else:
        next_year, next_month = year, month + 1

    month_name = calendar_utils.month_name[month]
    event_date = (
        f"{month_name} {selected_day}, {year}"
        if selected_day is not None
        else "Select a date"
    )

    return render_template(
        "calendar.html",
        year=year,
        month=month,
        month_name=month_name,
        prev_year=prev_year,
        prev_month=prev_month,
        next_year=next_year,
        next_month=next_month,
        weekdays=list(calendar_utils.day_abbr),
        month_days=calendar_utils.monthcalendar(year, month),
        selected_day=selected_day,
        event_date=event_date,
    )


@bp.route("/login")
def login():
    return render_template("login.html")


@bp.route("/register/volunteer")
@bp.route("/register-volunteer")
@bp.route("/register_volunteer")
def register_volunteer():
    return render_template("register_volunteer.html")


@bp.route("/register/organiser")
@bp.route("/register-organiser")
@bp.route("/register_organiser")
def register_organiser():
    return render_template("register_organiser.html")


@bp.route("/reset-password")
@bp.route("/reset_password")
def reset_password():
    return render_template("reset_password.html")


@bp.route("/profile")
def profile():
    return render_template("profile.html")


@bp.route("/my_events")
def my_events():
    return render_template("my_events.html")


@bp.route("/my_hours")
def my_hours():
    return render_template("my_hours.html")


@bp.route("/notifications")
def notifications():
    return render_template("notifications.html")


@bp.route("/organiser")
def organiser_dashboard():
    return render_template("organiser/dashboard.html")
 

@bp.route("/organiser/events/new")
@bp.route("/organiser/events/<int:event_id>/edit")
def organiser_event_form(event_id=None):
    return render_template("organiser/event_form.html", event_id=event_id)


@bp.route("/organiser/events/<int:event_id>/signups")
def organiser_signups(event_id):
    return render_template("organiser/signups.html", event_id=event_id)


@bp.route("/organiser/events/<int:event_id>/attendance")
def organiser_attendance(event_id):
    return render_template("organiser/attendance.html", event_id=event_id)


@bp.route("/organiser/report")
def organiser_report():
    return render_template("organiser/report.html")


@bp.route("/admin")
def admin_dashboard():
    return render_template("admin/dashboard.html")

#Organisations route moved to admin.py - duplicate removed
#bp.route("/admin/organisations")
#def admin_organisations():
#   return render_template("admin/organisations.html")


#@bp.route("/admin/categories")
#def admin_categories():
#    return render_template("admin/categories.html")


# Reports route moved to admin.py - duplicate removed
# @bp.route("/admin/report")
# def admin_report():
#     return render_template("admin/report.html")
