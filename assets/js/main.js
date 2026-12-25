
/* =========================================
   DEVOPS ENGINEERING PORTFOLIO
   Interactive JavaScript
========================================= */

document.addEventListener("DOMContentLoaded", () => {

    // 1. Highlight the active navigation section

    const navigationLinks = document.querySelectorAll(
        ".navigation a"
    );

    const sections = document.querySelectorAll(
        "main section[id]"
    );

    const observerOptions = {
        root: null,
        threshold: 0.25
    };

    const sectionObserver = new IntersectionObserver(
        (entries) => {

            entries.forEach((entry) => {

                if (entry.isIntersecting) {

                    const currentId = entry.target.id;

                    navigationLinks.forEach((link) => {

                        link.classList.toggle(
                            "active",
                            link.getAttribute("href") === `#${currentId}`
                        );

                    });

                }

            });

        },
        observerOptions
    );

    sections.forEach((section) => {
        sectionObserver.observe(section);
    });


    // 2. Reveal elements when they enter the viewport

    const revealElements = document.querySelectorAll(
        ".overview-card, .technology-card, .pipeline-step, .resource-card"
    );

    revealElements.forEach((element) => {
        element.classList.add("reveal");
    });

    const revealObserver = new IntersectionObserver(
        (entries, observer) => {

            entries.forEach((entry) => {

                if (entry.isIntersecting) {

                    entry.target.classList.add("visible");

                    observer.unobserve(entry.target);

                }

            });

        },
        {
            threshold: 0.12
        }
    );

    revealElements.forEach((element) => {
        revealObserver.observe(element);
    });


    // 3. Update footer copyright year

    const copyright = document.querySelector(".copyright");

    if (copyright) {
        copyright.textContent =
            `© ${new Date().getFullYear()} DevOps System Service. Engineering Portfolio.`;
    }


    // 4. Log successful initialization

    console.info(
        "DevOps Engineering Portfolio initialized successfully."
    );

});
