import { config } from "./config.js";

export function initPreloader() {
    const preloader = document.querySelector(".preloader");

    if (!preloader) return;

    if (config.reducedMotion) {
        preloader.remove();
        return;
    }

    preloader.style.display = "grid";

    window.gsap.timeline({
        onComplete: () => preloader.remove()
    })
    .from(".preloader h1", {
        y: 60,
        opacity: 0,
        duration: 0.7,
        ease: "power3.out"
    })
    .from(".preloader p", {
        opacity: 0,
        duration: 0.4
    }, "-=0.3")
    .to(preloader, {
        yPercent: -100,
        duration: 0.9,
        delay: 0.3,
        ease: "power4.inOut"
    });
}
