from flask import Flask, render_template, request, flash, redirect, url_for
import re

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret-key"

PROFILE = {
    "name": "Muhammad Abdullah",
    "title": "Software Engineer",
    "location": "Pakistan",
    "email": "muhammadabdullahpk7868@gmail.com",
    "github": "https://github.com/MuhammadAbdullah-creator",
    "linkedin": "https://www.linkedin.com/in/ma-programmer",
    "whatsapp": "923244572715",
    "bio": ("I'm a software engineer and full-stack developer who enjoys building "
            "clean, useful, and responsive web experiences. I work with Python, "
            "JavaScript, React, Flask, Node.js, and SQL, and I'm always learning "
            "and improving my craft."),
}
SKILLS = ["Python", "JavaScript", "HTML5", "CSS3", "React", "Flask",
          "Node.js", "SQL", "C++", "Tailwind CSS", "Git & GitHub",
          "Microsoft Office", "Communication", "Team Management"]
SERVICES = [
    ("01", "Web Development", "Responsive websites built with a focus on clarity, usability, and performance."),
    ("02", "Full Stack Development", "Frontend and backend development for complete web applications."),
    ("03", "Python Development", "Python solutions and web applications using practical, maintainable code."),
    ("04", "Database Management", "Structured SQL data, database integration, and reliable data handling."),
]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()
        if not all([name, email, subject, message]):
            flash("Please complete all fields before submitting.", "error")
        elif not re.match(r"^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$", email):
            flash("Please enter a valid email address.", "error")
        else:
            flash("Thanks! Your message passed validation. Please use the email button to send it directly.", "success")
        return redirect(url_for("home") + "#contact")
    return render_template("index.html", profile=PROFILE, skills=SKILLS, services=SERVICES)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
