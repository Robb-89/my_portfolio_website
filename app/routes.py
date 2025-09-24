from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from app.db import get_db_connection
from app.utils.sanitize import sanitize_html

bp = Blueprint("main", __name__)

# --- Existing routes ---
@bp.route('/contact')
def contact():
    return render_template('contact.html')


@bp.app_context_processor
def inject_now():
    return {'year': datetime.now().year}


@bp.route('/tech')
def tech():
    return render_template('tech.html')


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/about')
def about():
    return render_template('about.html')


@bp.route('/projects')
def projects():
    project_list = [
        {
            "title": "Flask Site",
            "description": "Portfolio powered by Flask and Tailwind.",
            "link": "http://100.107.143.89:8080",
            "image": "flask.png"
        },
        {
            "title": "Nextcloud Setup",
            "description": "Hosted Nextcloud on my Raspberry Pi with Nginx + TLS.",
            "link": "#",
            "image": "nextcloud.png"
        }
    ]
    return render_template('projects.html', projects=project_list)


# --- Blog: list all posts ---
@bp.route("/blog")
def blog_index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts ORDER BY created_at DESC")
    posts = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("blog/index.html", posts=posts)


# --- Blog: view single post + comments ---
@bp.route("/blog/<int:post_id>", methods=["GET", "POST"])
def blog_post(post_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Handle new comment submission
    if request.method == "POST":
        author = request.form.get("author", "Anonymous")
        message = request.form["message"]
        cursor.execute(
            "INSERT INTO comments (post_id, author, message) VALUES (%s, %s, %s)",
            (post_id, author, message)
        )
        conn.commit()

    # Get post
    cursor.execute("SELECT * FROM posts WHERE id=%s", (post_id,))
    post = cursor.fetchone()

    # Get comments
    cursor.execute(
        "SELECT * FROM comments WHERE post_id=%s ORDER BY created_at DESC", (post_id,)
    )
    comments = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template("blog/post.html", post=post, comments=comments)


# --- Blog: create new post ---

@bp.route("/blog/new", methods=["GET", "POST"])
def blog_new():
    if request.method == "POST":
        title = request.form["title"].strip()

        # sanitize blog content before saving
        raw_content = request.form["content"]
        safe_content = sanitize_html(raw_content)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO posts (title, content) VALUES (%s, %s)",
            (title, safe_content)
        )
        conn.commit()
        cursor.close()
        conn.close()

        flash("Post created successfully!", "success")
        return redirect(url_for("main.blog_index"))

    return render_template("blog/new.html")
