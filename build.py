
from pathlib import Path

html = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>John Paul Tality | Portfolio</title>
    <link rel="stylesheet" href="style.css">
</head>

<body>

    <!-- NAVIGATION -->
    <nav>
        <a class="logo" href="#home">JPT.dev</a>

        <div class="nav-links">
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#education">Education</a>
            <a href="#skills">Skills</a>
            <a href="#projects">Projects</a>
            <a href="#contact">Contact</a>
        </div>
    </nav>

    <main>

        <!-- HOME -->
        <section class="hero" id="home">

            <div class="hero-content">

                <img src="assets/profile.png"
                     alt="John Paul Tality"
                     class="profile-photo">

                <span class="status">
                    AVAILABLE FOR INTERNSHIP
                </span>

                <h1>Hi, I'm John Paul.</h1>

                <h2>I test. I build. I learn.</h2>

                <p>
                    Information Technology Student |
                    Aspiring Developer |
                    Software Tester
                </p>

                <a class="button" href="#projects">
                    Explore My Work
                </a>

                <a class="button"
                   href="assets/resume.pdf"
                   download>
                    Download CV
                </a>

            </div>

            <div class="terminal">

                <div class="terminal-header">
                    profile.py
                </div>

                <pre>
class Developer:
    name = "John Paul Tality"
    role = "IT Student"
    focus = "Software Quality"
    status = "Always Learning"
                </pre>

            </div>

        </section>

        <!-- ABOUT ME -->
        <section id="about">

            <span class="section-number">
                01 / ABOUT ME
            </span>

            <h2>Who am I?</h2>

            <p>
                I am a Bachelor of Science in Information
                Technology student at the University of Cebu
                - Lapu-Lapu and Mandaue.

                I am interested in web development,
                software testing, AI-assisted development,
                and continuous learning.
            </p>

        </section>

        <!-- EDUCATION -->
        <section id="education">

            <span class="section-number">
                02 / EDUCATION
            </span>

            <h2>My Academic Journey</h2>

            <div class="skills-grid">

                <div class="card">
                    <h3>
                        Bachelor of Science in Information Technology
                    </h3>

                    <p>
                        University of Cebu - Lapu-Lapu and Mandaue
                    </p>

                    <span class="role">Present</span>
                </div>

                <div class="card">
                    <h3>Senior High School - STEM</h3>

                    <p>Benthel Asia School of Technology</p>

                    <span class="role">Completed</span>
                </div>

            </div>

        </section>

        <!-- TECHNICAL SKILLS -->
        <section id="skills">

            <span class="section-number">
                03 / SKILLS
            </span>

            <h2>My Technical Skills</h2>

            <div class="skills-grid">

                <div class="card">
                    <h3>Web Development</h3>
                    <p>HTML, CSS, JavaScript</p>
                </div>

                <div class="card">
                    <h3>Programming</h3>
                    <p>Python</p>
                </div>

                <div class="card">
                    <h3>Software Testing</h3>
                    <p>Web, Mobile, Functional and API Testing</p>
                </div>

                <div class="card">
                    <h3>AI-Assisted Development</h3>
                    <p>ChatGPT, OpenAI Codex, Claude</p>
                </div>

                <div class="card">
                    <h3>Productivity Tools</h3>
                    <p>Microsoft Office</p>
                </div>

            </div>

        </section>

        <!-- SOFT SKILLS -->
        <section id="soft-skills">

            <span class="section-number">
                04 / PERSONAL STRENGTHS
            </span>

            <h2>My Soft Skills</h2>

            <div class="skills-grid">

                <div class="card">
                    Analytical and Critical Thinking
                </div>

                <div class="card">
                    Problem-Solving
                </div>

                <div class="card">
                    Technical Troubleshooting
                </div>

                <div class="card">
                    Adaptability
                </div>

                <div class="card">
                    Team Collaboration
                </div>

                <div class="card">
                    Continuous Learning
                </div>

                <div class="card">
                    Time Management
                </div>

            </div>

        </section>

        <!-- PROJECTS -->
        <section id="projects">

            <span class="section-number">
                05 / PROJECTS
            </span>

            <h2>Featured Projects</h2>

            <div class="card project-card">

                <h3>LevelUp</h3>

                <span class="role">
                    Web Developer
                </span>

                <p>
                    A responsive self-improvement web application for
                    managing goals, habits, tasks, study, fitness,
                    productivity, and achievements.
                </p>

                <p>
                    Features include account authentication, cloud
                    synchronization, offline support, smart
                    recommendations, progress tracking, and email
                    verification.
                </p>

                <p>
                    Technologies: React, Vite, Tailwind CSS,
                    Supabase, Brevo, GitHub, and Vercel.
                </p>

                <a class="button"
                   href="https://level-up-sigma-orcin.vercel.app/"
                   target="_blank"
                   rel="noopener noreferrer">
                    Visit Live Project
                </a>

            </div>

            <div class="card project-card" style="margin-top: 20px;">

                <h3>GreenGuard AI</h3>

                <span class="role">
                    Lead Software Tester
                </span>

                <p>
                    Edge-Based Detection of Plant Pathogens
                    with Health Logging, Environmental Monitoring,
                    and E-Commerce Integration.
                </p>

                <p>
                    My responsibilities include web and mobile
                    application testing, bug identification,
                    integration testing, and verifying bug fixes.
                </p>

                <a class="button"
                   href="https://letus-plant.vercel.app/"
                   target="_blank"
                   rel="noopener noreferrer">
                    Visit Live Project
                </a>

                      </div>

            <div class="card project-card" style="margin-top: 20px;">

                <h3>QR Forge</h3>

                <span class="role">
                    Web Developer
                </span>

                <p>
                    A free, responsive web application for generating
                    and scanning QR codes with customizable designs.
                </p>

                <p>
                    Features include custom colors, QR patterns,
                    logo integration, PNG and SVG exports,
                    camera scanning, and generation history.
                </p>

                <p>
                    Technologies: HTML, CSS, JavaScript, GitHub Pages.
                </p>

                <a class="button"
                   href="https://johnpaultality.github.io/qr-forge/"
                   target="_blank"
                   rel="noopener noreferrer">
                    Visit Live Project
                </a>

            </div>

        </section>

        <!-- CONTACT -->
        <section id="contact">

            <span class="section-number">
                06 / GET IN TOUCH
            </span>

            <h2>Let's Connect</h2>

            <div class="card">

                <h3>Open to Internship Opportunities</h3>

                <p>
                    Interested in working together?
                    Feel free to reach out to me.
                </p>

                <p>
                    Email: johnpaultality3@gmail.com
                </p>

                <a class="button"
                   href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=johnpaultality3@gmail.com">
                    Email Me
                </a>

            </div>

        </section>

    </main>

    <!-- FOOTER -->
    <footer>
        Designed and built by John Paul C. Tality
    </footer>

    <!-- JAVASCRIPT -->
    <script src="script.js"></script>

</body>

</html>
"""

Path(__file__).with_name("index.html").write_text(
    html,
    encoding="utf-8"
)

print("Portfolio successfully generated!")
