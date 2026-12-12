import { initNavigation } from "./navigation.js";
import { initSmoothScroll } from "./smooth-scroll.js";
import { initPreloader } from "./preloader.js";
import { initHeroAnimation } from "./animations/hero.js";
import { initScrollReveal } from "./animations/scroll.js";

document.addEventListener("DOMContentLoaded", () => {
    initNavigation();
    initScrollReveal();

    if (!window.gsap || !window.ScrollTrigger || !window.Lenis) {
        document.querySelector(".preloader")?.remove();
        document.documentElement.dataset.motion = "fallback";
        console.warn("Optional animation libraries did not load; using native scrolling.");
        return;
    }

    window.gsap.registerPlugin(window.ScrollTrigger);

    const smoothScroll = initSmoothScroll();
    initPreloader();
    initHeroAnimation();

    document.documentElement.dataset.motion = smoothScroll ? "lenis" : "reduced";

    window.addEventListener("pagehide", () => smoothScroll?.destroy(), {
        once: true
    });

    console.info("JPT Obsidian initialized.");
});
