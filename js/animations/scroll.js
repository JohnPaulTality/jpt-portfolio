import { config } from "../config.js";

export function initScrollReveal() {
    if (config.reducedMotion) return;

    const sections = document.querySelectorAll("section:not(.hero)");

    if (!sections.length || !("IntersectionObserver" in window)) return;

    sections.forEach(section => section.classList.add("reveal-ready"));

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (!entry.isIntersecting) return;

            entry.target.classList.add("reveal");
            observer.unobserve(entry.target);
        });
    }, {
        threshold: 0.08,
        rootMargin: "0px 0px -8%"
    });

    sections.forEach(section => observer.observe(section));
}
