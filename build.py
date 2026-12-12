
from pathlib import Path

html = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>John Paul Tality | Portfolio</title>
    <link rel="stylesheet" href="css/variables.css">
    <link rel="stylesheet" href="css/reset.css">
    <link rel="stylesheet" href="css/typography.css">
    <link rel="stylesheet" href="css/layout.css">
    <link rel="stylesheet" href="css/components.css">
    <link rel="stylesheet" href="css/hero.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="css/education.css">
    <link rel="stylesheet" href="css/skills.css">
    <link rel="stylesheet" href="css/projects.css">
    <link rel="stylesheet" href="css/contact.css">
    <link rel="stylesheet" href="css/footer.css">
    <link rel="stylesheet" href="css/animations.css">
    <link rel="stylesheet" href="css/responsive.css">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lenis@1.3.11/dist/lenis.css">
    <link rel="icon" type="image/svg+xml" href="assets/icons/favicon.svg">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">

</head>

<body>
    <a class="skip-link" href="#main-content">Skip to main content</a>

    <div class="preloader" aria-hidden="true">
    <div class="preloader-content">
        <h1>JPT<span>.</span></h1>
        <p>INITIALIZING EXPERIENCE</p>
    </div>
</div>

    <!-- NAVIGATION -->
    <nav aria-label="Primary navigation">
    <a class="logo" href="#home" aria-label="JPT.dev home">JPT.dev</a>

    <button class="menu-toggle"
            type="button"
            aria-label="Toggle navigation"
            aria-expanded="false"
            aria-controls="nav-links">
        <span aria-hidden="true"></span>
        <span aria-hidden="true"></span>
        <span aria-hidden="true"></span>
    </button>

    <div class="nav-links" id="nav-links">
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#education">Education</a>
        <a href="#skills">Skills</a>
        <a href="#projects">Projects</a>
        <a href="#contact">Contact</a>
    </div>
</nav>

    <main id="main-content">

        <!-- HOME -->
        <section class="hero" id="home">

           <div class="hero-portrait">
    <img src="assets/images/portrait-display.png"
         alt="John Paul Tality"
         width="672"
         height="840"
         class="profile-photo">
         <div class="developer-card">
    <span class="developer-label">DEVELOPER PROFILE</span>
    <p>&#10003; Web Development</p>
    <p>&#10003; Software Testing</p>
    <p>&#10003; Continuous Learning</p>
</div>
</div>

<div class="hero-content">



                <span class="status">
                    AVAILABLE FOR INTERNSHIP
                </span>

                <h1>JOHN PAUL<br>TALITY<span class="text-accent">.</span></h1>

                <h2>Aspiring Developer</h2>

                <p class="hero-description">
                IT student passionate about web development and software quality.
                </p>

                <div class="hero-actions">
    <a class="button button-primary" href="#projects">
        View Projects &#8599;
    </a>

    <a class="button button-outline" href="assets/resume.pdf" download="John-Paul-Tality-Resume.pdf">
        Download R&eacute;sum&eacute; &#8595;
    </a>
</div>
        <div class="hero-socials">
    <a href="https://github.com/JohnPaulTality"
       target="_blank" rel="noopener noreferrer">
        GitHub &#8599;
    </a>
</div>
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
    <span class="section-number">01 / ABOUT ME</span>

    <div class="about-grid">
        <div class="about-heading">
            <h2>
                Curious mind.<br>
                <span class="text-accent">Developer mindset.</span>
            </h2>
        </div>

        <div class="about-description">
            <p>
                I am a Bachelor of Science in Information Technology
                student at the University of Cebu - Lapu-Lapu and Mandaue.
            </p>

            <p>
                My interests include web development, software testing,
                and AI-assisted development. I enjoy building practical
                applications and continuously improving my technical skills.
            </p>
        </div>
    </div>
</section>

        <!-- EDUCATION -->
        <section id="education">
    <span class="section-number">02 / EDUCATION</span>

    <h2 class="education-heading">My Academic Journey.</h2>

    <div class="education-timeline">

        <div class="education-item">
            <span class="education-status">CURRENTLY STUDYING</span>

            <h3>Bachelor of Science in Information Technology</h3>

            <p>University of Cebu - Lapu-Lapu and Mandaue</p>
        </div>

        <div class="education-item">
            <span class="education-status">COMPLETED</span>

            <h3>Senior High School - STEM</h3>

            <p>Benthel Asia School of Technology</p>
        </div>

    </div>
</section>

        <!-- TECHNICAL SKILLS -->
        <section id="skills">
    <span class="section-number">03 / SKILLS</span>

    <h2 class="skills-heading">My Technical Toolkit.</h2>

    <div class="technical-grid">

        <div class="skill-card">
            <span class="skill-icon">&lt;/&gt;</span>
            <h3>Web Development</h3>
            <div class="skill-tags">
                <span>HTML</span>
                <span>CSS</span>
                <span>JavaScript</span>
            </div>
        </div>

        <div class="skill-card">
            <span class="skill-icon">Py</span>
            <h3>Programming</h3>
            <div class="skill-tags">
                <span>Python</span>
            </div>
        </div>

        <div class="skill-card">
            <span class="skill-icon">QA</span>
            <h3>Software Testing</h3>
            <div class="skill-tags">
                <span>Web</span>
                <span>Mobile</span>
                <span>Functional</span>
                <span>API Testing</span>
            </div>
        </div>

        <div class="skill-card">
            <span class="skill-icon">AI</span>
            <h3>AI-Assisted Development</h3>
            <div class="skill-tags">
                <span>ChatGPT</span>
                <span>OpenAI Codex</span>
                <span>Claude</span>
            </div>
        </div>

        <div class="skill-card">
            <span class="skill-icon">MS</span>
            <h3>Productivity Tools</h3>
            <div class="skill-tags">
                <span>Microsoft Office</span>
            </div>
        </div>

    </div>
</section>

        <!-- SOFT SKILLS -->
        <section id="soft-skills">
    <span class="section-number">04 / PERSONAL STRENGTHS</span>

    <h2 class="skills-heading">Beyond the Code.</h2>

    <div class="soft-skills-grid">
        <div class="soft-skill">Analytical and Critical Thinking</div>
        <div class="soft-skill">Problem-Solving</div>
        <div class="soft-skill">Technical Troubleshooting</div>
        <div class="soft-skill">Adaptability</div>
        <div class="soft-skill">Team Collaboration</div>
        <div class="soft-skill">Continuous Learning</div>
        <div class="soft-skill">Time Management</div>
    </div>
</section>

        <section id="projects">
    <span class="section-number">05 / PROJECTS</span>

    <h2 class="projects-heading">Selected Works.</h2>

    <div class="projects-grid">

        <!-- LEVELUP -->
        <article class="project-showcase">

            <div class="project-brand project-brand--levelup">
                <div class="brand-lockup levelup-lockup"
                     role="img"
                     aria-label="LevelUp — Improve yourself every day.">
                    <img class="project-brand-mark"
                         src="assets/projects/levelup-mark.svg"
                         alt=""
                         width="64"
                         height="64"
                         aria-hidden="true">
                    <span class="brand-copy">
                        <span class="levelup-title">LevelUp</span>
                        <span class="levelup-tagline">Improve yourself every day.</span>
                    </span>
                </div>
            </div>

            <div class="project-content">
                <span class="project-number">01 / PERSONAL PROJECT</span>

                <h3>LevelUp</h3>
                <span class="project-role">Web Developer</span>

                <p>
                    A self-improvement dashboard for managing goals,
                    habits, tasks, study, fitness, productivity,
                    and achievements.
                </p>

                <p>
                    Features authentication, cloud synchronization,
                    offline support, smart recommendations,
                    progress tracking, and email verification.
                </p>

                <div class="project-tags">
                    <span>React</span>
                    <span>Vite</span>
                    <span>Tailwind CSS</span>
                    <span>Supabase</span>
                    <span>Brevo</span>
                    <span>GitHub</span>
                    <span>Vercel</span>
                </div>

                <a class="button"
                   href="https://level-up-sigma-orcin.vercel.app/"
                   target="_blank"
                   rel="noopener noreferrer">
                    Visit Live Project &#8599;
                </a>
            </div>

        </article>

        <!-- GREENGUARD AI -->
        <article class="project-showcase">

            <div class="project-brand project-brand--greenguard">
                <div class="brand-lockup greenguard-lockup"
                     role="img"
                     aria-label="GreenGuard AI Marketplace">
                    <img class="project-brand-mark"
                         src="assets/projects/greenguard-mark-display.png"
                         alt=""
                         width="320"
                         height="323"
                         aria-hidden="true">
                    <span class="brand-copy">
                        <span class="greenguard-title">GreenGuard AI</span>
                        <span class="greenguard-tagline">Marketplace</span>
                    </span>
                </div>
            </div>

            <div class="project-content">
                <span class="project-number">02 / CAPSTONE PROJECT</span>

                <h3>GreenGuard AI</h3>
                <span class="project-role">Lead Software Tester</span>

                <p>
                    Edge-Based Detection of Plant Pathogens
                    with Health Logging, Environmental Monitoring,
                    and E-Commerce Integration.
                </p>

                <p>
                    Responsible for web and mobile application testing,
                    bug identification, integration testing,
                    and verifying bug fixes.
                </p>

                <div class="project-tags">
                    <span>Software Testing</span>
                    <span>Web Testing</span>
                    <span>Mobile Testing</span>
                    <span>Integration Testing</span>
                </div>

                <a class="button"
                   href="https://letus-plant.vercel.app/"
                   target="_blank"
                   rel="noopener noreferrer">
                    Visit Live Project &#8599;
                </a>
            </div>

        </article>

        <!-- QR FORGE -->
        <article class="project-showcase">

            <div class="project-brand project-brand--qr-forge">
                <div class="qr-forge-lockup"
                     role="img"
                     aria-label="QR Forge">
                    <span class="qr-forge-prefix">QR</span><span class="qr-forge-name">FORGE.</span>
                </div>
            </div>

            <div class="project-content">
                <span class="project-number">03 / PERSONAL PROJECT</span>

                <h3>QR Forge</h3>
                <span class="project-role">Web Developer</span>

                <p>
                    A free, responsive web application for generating
                    and scanning customizable QR codes.
                </p>

                <p>
                    Features custom colors, QR patterns, logo integration,
                    PNG and SVG exports, camera scanning,
                    and generation history.
                </p>

                <div class="project-tags">
                    <span>HTML</span>
                    <span>CSS</span>
                    <span>JavaScript</span>
                    <span>GitHub Pages</span>
                </div>

                <a class="button"
                   href="https://johnpaultality.github.io/qr-forge/"
                   target="_blank"
                   rel="noopener noreferrer">
                    Visit Live Project &#8599;
                </a>
            </div>

        </article>

    </div>
</section>

        <!-- CONTACT -->
        <section id="contact">
    <span class="section-number">06 / GET IN TOUCH</span>

    <div class="contact-panel">

        <span class="contact-status">
            AVAILABLE FOR INTERNSHIP
        </span>

        <h2>
            Let's build<br>
            <span class="text-accent">something together.</span>
        </h2>

        <p>
            I'm currently open to internship opportunities
            in web development and software testing.
            Let's connect and create something meaningful.
        </p>

        <a class="contact-email"
           href="mailto:johnpaultality3@gmail.com">
            johnpaultality3@gmail.com
        </a>

        <div class="contact-actions">

            <a class="button button-primary"
               href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=johnpaultality3@gmail.com"
               target="_blank"
               rel="noopener noreferrer">
                Email Me &#8599;
            </a>

            <a class="button button-outline"
               href="https://github.com/JohnPaulTality"
               target="_blank"
               rel="noopener noreferrer">
                GitHub &#8599;
            </a>

        </div>

    </div>
</section>

    </main>

    <!-- FOOTER -->
    <footer class="site-footer">

    <div class="footer-brand">
        <a href="#home">JPT<span>.</span>dev</a>
        <p>Designed and built by John Paul C. Tality.</p>
    </div>

    <div class="footer-copyright">
        &copy; 2026 John Paul Tality.
        <br>All rights reserved.
    </div>

    <a class="back-to-top" href="#home">
        Back to Top &#8593;
    </a>

</footer>

    <!-- JAVASCRIPT -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/lenis@1.3.11/dist/lenis.min.js"></script>
    <script type="module" src="js/main.js"></script>

</body>

</html>
"""

Path(__file__).with_name("index.html").write_text(
    html,
    encoding="utf-8"
)

print("Portfolio successfully generated!")
