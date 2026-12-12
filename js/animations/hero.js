import { config } from "../config.js";

export function initHeroAnimation() {
    if (config.reducedMotion) return;

    const timeline = window.gsap.timeline({
        delay: 2.1
    });

    timeline.from(".hero-content > *", {
        y: 60,
        opacity: 0,
        duration: 1,
        stagger: 0.12,
        ease: "power4.out"
    })
    .from(".hero-portrait", {
        clipPath: "inset(100% 0 0 0)",
        duration: 1.4,
        ease: "power4.inOut"
    }, "-=0.8");
}
