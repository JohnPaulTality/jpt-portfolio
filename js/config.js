export const config = {
    animation: {
        duration: 1.2,
        ease: "power3.out",
        stagger: 0.08
    },

    scroll: {
        duration: 1.2,
        smoothWheel: true
    },

    reducedMotion: window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches
};