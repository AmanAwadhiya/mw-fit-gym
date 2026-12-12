document.addEventListener("DOMContentLoaded", function () {
    const transition = document.getElementById("page-transition");

    if (!transition) return;

    let isNavigating = false;

    function showTransition() {
        if (isNavigating) return;
        isNavigating = true;
        transition.classList.add("active");
    }

    window.addEventListener("pageshow", function () {
        isNavigating = false;
        transition.classList.remove("active");
    });

    document.addEventListener("click", function (event) {
        const link = event.target.closest("a");
        const button = event.target.closest("[data-page-transition]");

        if (isNavigating) {
            event.preventDefault();
            return;
        }

        let destination;

        if (link) {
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

            destination = link.href;
        } else if (button) {
            destination = button.dataset.pageTransition;
        } else {
            return;
        }

        if (!destination) return;

        const url = new URL(destination, window.location.href);

        if (
            url.origin !== window.location.origin ||
            (
                url.pathname === window.location.pathname &&
                url.search === window.location.search &&
                url.hash === window.location.hash
            )
        ) return;

        event.preventDefault();

        showTransition();

        window.location.href = url.href;
    });
});
