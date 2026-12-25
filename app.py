"""Flask application for Prachi Tataria's portfolio with Gzip, SEO, and rich route aliases."""

from datetime import datetime, timezone
import gzip
import json
from pathlib import Path
from flask import Flask, Response, jsonify, redirect, render_template, request, send_from_directory, abort, url_for

from data import (
    EDUCATION,
    EXPERIENCE,
    PROFILE,
    PROJECTS,
    SKILLS_PILLS,
    TIMELINE,
)

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 86400

BASE_DIR = Path(__file__).resolve().parent
PROJECTS_BY_SLUG = {p["slug"]: p for p in PROJECTS}
MESSAGES_LOG = BASE_DIR / "messages.jsonl"


def find_portrait_filename():
    """Return relative static path for Prachi's portrait if present."""
    images_dir = BASE_DIR / "static" / "images"
    for ext in ("jpg", "jpeg", "png", "webp"):
        candidate = images_dir / f"prachi.{ext}"
        if candidate.is_file():
            return f"images/prachi.{ext}"
    return None


@app.after_request
def optimize_response(response):
    """Apply Gzip compression and sensible caching headers for fast loads."""
    if request.path.startswith("/static/"):
        response.headers.setdefault("Cache-Control", "public, max-age=86400")

    accept_encoding = request.headers.get("Accept-Encoding", "")
    if (
        "gzip" not in accept_encoding.lower()
        or response.status_code < 200
        or response.status_code >= 300
        or response.direct_passthrough
        or "Content-Encoding" in response.headers
    ):
        return response

    mime = response.mimetype or ""
    if not (mime.startswith("text/") or "json" in mime or "xml" in mime or "javascript" in mime or "svg" in mime):
        return response

    body = response.get_data()
    if len(body) < 512:
        return response

    compressed = gzip.compress(body, compresslevel=6)
    response.set_data(compressed)
    response.headers["Content-Encoding"] = "gzip"
    response.headers["Vary"] = "Accept-Encoding"
    response.headers["Content-Length"] = str(len(compressed))
    return response


@app.context_processor
def inject_globals():
    return {
        "profile": PROFILE,
        "portrait_file": find_portrait_filename(),
        "current_year": datetime.now(timezone.utc).year,
    }


@app.route("/home")
@app.route("/")
def homepage():
    return render_template(
        "index.html",
        experience=EXPERIENCE,
        education=EDUCATION,
        skills_pills=SKILLS_PILLS,
        projects=PROJECTS,
        timeline=TIMELINE,
    )


@app.route("/projects")
def projects_index():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/projects/<slug>")
def project_detail(slug):
    project = PROJECTS_BY_SLUG.get(slug)
    if not project:
        abort(404)
    idx = PROJECTS.index(project)
    prev_project = PROJECTS[idx - 1]
    next_project = PROJECTS[(idx + 1) % len(PROJECTS)]
    return render_template(
        "project_detail.html",
        project=project,
        prev_project=prev_project,
        next_project=next_project,
    )


# Numbered & short project aliases (canonical URLs are /projects/<slug>)
@app.route("/projects/<int:num>")
def project_by_number(num):
    if 1 <= num <= len(PROJECTS):
        return redirect(url_for("project_detail", slug=PROJECTS[num - 1]["slug"]), code=301)
    abort(404)


@app.route("/indiarail")
def alias_indiarail():
    return redirect(url_for("project_detail", slug="indiarail-insight"), code=301)


@app.route("/smarthome")
@app.route("/smart-home")
def alias_smarthome():
    return redirect(url_for("project_detail", slug="smart-home-security"), code=301)


@app.route("/quiz")
def alias_quiz():
    return redirect(url_for("project_detail", slug="fullstack-quiz-website"), code=301)


@app.route("/systems")
def alias_systems():
    return redirect(url_for("project_detail", slug="systems-and-nlp-builds"), code=301)


# Section & credential redirects (inspired by va7.dev routes)
@app.route("/research")
@app.route("/publications")
def alias_research():
    return redirect("/#hackathons", code=301)


@app.route("/certifications")
@app.route("/certificates")
@app.route("/education")
def alias_certifications():
    return redirect("/#education", code=301)


@app.route("/experience")
@app.route("/work")
def alias_experience():
    return redirect("/#work", code=301)


@app.route("/links")
@app.route("/socials")
def links():
    return render_template("links.html", projects=PROJECTS[:3], research=TIMELINE[:2])


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/success")
def success():
    return render_template("success.html")


@app.route("/api/contact", methods=["POST"])
def api_contact():
    payload = request.get_json(silent=True) or request.form
    name = (payload.get("name") or "Portfolio Visitor").strip()
    email = (payload.get("email") or "").strip()
    subject = (payload.get("subject") or "Portfolio Inquiry").strip()
    message = (payload.get("message") or "").strip()

    if not email or "@" not in email or not message:
        return jsonify({
            "ok": False,
            "error": "Please enter a valid email address and a message.",
        }), 400

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "name": name,
        "email": email,
        "subject": subject,
        "message": message,
    }
    try:
        with MESSAGES_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass

    return jsonify({
        "ok": True,
        "message": f"Thank you, {name}! Your message for Prachi has been received.",
    })


# Social & direct shortcuts
@app.route("/resume")
@app.route("/cv")
def resume_view():
    return send_from_directory("static/files", "Prachi_Tataria_Resume.pdf")


@app.route("/linkedin")
@app.route("/ln")
def redirect_linkedin():
    return redirect(PROFILE["linkedin"])


@app.route("/email")
@app.route("/mail")
def redirect_email():
    return redirect(f"mailto:{PROFILE['email']}")


@app.route("/phone")
@app.route("/call")
def redirect_phone():
    return redirect(PROFILE["phone_href"])


# Feeds & SEO endpoints
@app.route("/feed.xml")
def rss_feed():
    build_date = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    xml = render_template("feed.xml", projects=PROJECTS, research=TIMELINE[:2], build_date=build_date)
    return Response(xml, mimetype="application/rss+xml")


@app.route("/sitemap.xml")
def sitemap():
    base = request.url_root.rstrip("/")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    pages = [
        (url_for("homepage"), "weekly", "1.0"),
        (url_for("projects_index"), "weekly", "0.9"),
        (url_for("links"), "monthly", "0.7"),
        (url_for("contact"), "monthly", "0.7"),
        (url_for("resume_view"), "monthly", "0.8"),
    ]
    for p in PROJECTS:
        pages.append((url_for("project_detail", slug=p["slug"]), "monthly", "0.8"))

    xml_items = "\n".join(
        f"  <url>\n    <loc>{base}{path}</loc>\n    <lastmod>{today}</lastmod>\n"
        f"    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
        for path, freq, prio in pages
    )
    xml = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{xml_items}\n</urlset>\n'
    return Response(xml, mimetype="application/xml")


@app.route("/manifest.json")
def manifest():
    data = {
        "name": "Prachi Tataria — Portfolio",
        "short_name": "Prachi Tataria",
        "description": PROFILE["summary"],
        "start_url": "/",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#ffffff",
        "icons": [
            {
                "src": url_for("static", filename="images/prachi.jpg"),
                "sizes": "400x400",
                "type": "image/jpeg",
            }
        ],
    }
    return jsonify(data)


@app.route("/robots.txt")
def robots():
    base = request.url_root.rstrip("/")
    txt = f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n"
    return Response(txt, mimetype="text/plain")


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
