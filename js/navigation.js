export function initNavigation() {
    const menuToggle = document.querySelector(".menu-toggle");
    const navLinks = document.querySelector(".nav-links");
    const navigation = menuToggle?.closest("nav");

    if (!menuToggle || !navLinks || !navigation) return;

    function closeMenu({ restoreFocus = false } = {}) {
        const wasOpen = navLinks.classList.contains("active");

        navLinks.classList.remove("active");
        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Open navigation");

        if (restoreFocus && wasOpen) menuToggle.focus();
    }

    menuToggle.addEventListener("click", () => {
        const isOpen = navLinks.classList.toggle("active");
        menuToggle.setAttribute("aria-expanded", String(isOpen));
        menuToggle.setAttribute(
            "aria-label",
            isOpen ? "Close navigation" : "Open navigation"
        );
    });

    navLinks.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", closeMenu);
    });

    document.addEventListener("keydown", event => {
        if (event.key === "Escape") closeMenu({ restoreFocus: true });
    });

    document.addEventListener("click", event => {
        if (!navigation.contains(event.target)) closeMenu();
    });

    window.matchMedia("(min-width: 769px)").addEventListener(
        "change",
        event => {
            if (event.matches) closeMenu();
        }
    );
}
