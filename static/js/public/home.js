document.addEventListener("DOMContentLoaded", function () {

    // Mobile Navigation
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    if (menuToggle && navLinks) {
        menuToggle.addEventListener("click", function () {
            const isOpen = navLinks.classList.toggle("active");
            menuToggle.setAttribute("aria-expanded", String(isOpen));
        });

        // Close menu after clicking a navigation link
        navLinks.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                navLinks.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            });
        });
    }

    // Light / Dark Mode
    const themeToggle = document.getElementById("themeToggle");
    const themeIcon = document.getElementById("themeIcon");

    if (themeToggle && themeIcon) {
        let currentTheme = document.documentElement.getAttribute("data-theme") || "dark";

        function updateThemeButton(theme) {
            const isDark = theme === "dark";
            themeIcon.textContent = isDark ? "☀" : "☾";
            themeToggle.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");
            themeToggle.setAttribute("title", isDark ? "Switch to light mode" : "Switch to dark mode");
        }

        // Initialize theme button
        updateThemeButton(currentTheme);

        // Toggle theme
        themeToggle.addEventListener("click", function () {
            currentTheme = currentTheme === "dark" ? "light" : "dark";

            document.documentElement.setAttribute("data-theme", currentTheme);
            localStorage.setItem("mwfit-theme", currentTheme);

            updateThemeButton(currentTheme);
        });
    }
});
