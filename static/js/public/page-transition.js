document.addEventListener("DOMContentLoaded", function () {
    const transition = document.getElementById("page-transition");

    if (!transition) return;

    let isNavigating = false;

    // Show transition overlay
    function showTransition() {
        if (isNavigating) return;

        isNavigating = true;
        transition.classList.add("active");
    }

    // Hide transition when page loads
    window.addEventListener("pageshow", function () {
        isNavigating = false;
        transition.classList.remove("active");
    });

    // Handle internal navigation links
    document.addEventListener("click", function (event) {
        const link = event.target.closest("a");

        if (!link) return;

        const href = link.getAttribute("href");

        if (
            !href ||
            href.startsWith("#") ||
            href.startsWith("javascript:") ||
            link.target === "_blank" ||
            link.hasAttribute("download") ||
            event.ctrlKey ||
            event.metaKey ||
            event.shiftKey ||
            event.altKey ||
            event.button !== 0
        ) return;

        const url = new URL(link.href, window.location.href);

        // Ignore external websites
        if (url.origin !== window.location.origin) return;

        // Ignore same-page navigation
        if (
            url.pathname === window.location.pathname &&
            url.search === window.location.search
        ) return;

        event.preventDefault();

        showTransition();

        setTimeout(function () {
            window.location.href = url.href;
        }, 400);
    });

    // Support buttons with data-page-transition
    document.addEventListener("click", function (event) {
        const button = event.target.closest("[data-page-transition]");

        if (!button) return;

        const destination = button.dataset.pageTransition;

        if (!destination) return;

        const url = new URL(destination, window.location.href);

        if (url.origin !== window.location.origin) return;

        event.preventDefault();

        showTransition();

        setTimeout(function () {
            window.location.href = url.href;
        }, 400);
    });
});
