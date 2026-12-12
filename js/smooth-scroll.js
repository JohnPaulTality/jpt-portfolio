import { config } from "./config.js";

export function initSmoothScroll() {
    if (config.reducedMotion) return;

    const lenis = new window.Lenis(config.scroll);

    lenis.on("scroll", window.ScrollTrigger.update);

    const update = time => {
        lenis.raf(time * 1000);
    };

    window.gsap.ticker.add(update);

    window.gsap.ticker.lagSmoothing(0);

    return {
        instance: lenis,
        destroy() {
            window.gsap.ticker.remove(update);
            lenis.destroy();
        }
    };
}
