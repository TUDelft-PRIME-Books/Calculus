document.addEventListener("DOMContentLoaded", () => {
  const selector = "div.dropdown.full-width-dropdown";
  const sidebar = document.getElementById("pst-secondary-sidebar");
  // Open dropdowns currently in view. While one is, the secondary sidebar is collapsed.
  const openInView = new Set();

  const hideSidebar = () => {
    if (sidebar && !sidebar.classList.contains("hide")) sidebar.classList.add("hide");
  };
  const showSidebar = () => {
    if (sidebar) sidebar.classList.remove("hide");
  };

  // The theme only observes `.full-width` elements present at page load, so dropdowns opened later
  // must be observed here. The rootMargin matches the theme's own rule for hiding the sidebar.
  const viewObserver = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          openInView.add(entry.target);
          hideSidebar();
        } else if (openInView.delete(entry.target) && openInView.size === 0) {
          showSidebar();
        }
      }
    },
    { rootMargin: "0px 0px -33% 0px" },
  );

  // The theme can remove `hide` while one of these dropdowns is still in view, so restore it.
  if (sidebar) {
    new MutationObserver(() => {
      if (openInView.size > 0) hideSidebar();
    }).observe(sidebar, { attributes: true, attributeFilter: ["class"] });
  }

  const observer = new MutationObserver((mutations) => {
    for (const m of mutations) {
      const el = m.target;
      const wasHidden = (m.oldValue || "").split(/\s+/).includes("toggle-hidden");
      const isHidden = el.classList.contains("toggle-hidden");
      if (wasHidden && !isHidden) {
        el.classList.add("full-width");
        viewObserver.observe(el);
      } else if (!wasHidden && isHidden) {
        el.classList.remove("full-width");
        viewObserver.unobserve(el);
        if (openInView.delete(el) && openInView.size === 0) showSidebar();
      }
    }
  });

  document.querySelectorAll(selector).forEach((el) => {
    const isOpen = !el.classList.contains("toggle-hidden");
    el.classList.toggle("full-width", isOpen);
    if (isOpen) viewObserver.observe(el);
    observer.observe(el, { attributes: true, attributeFilter: ["class"], attributeOldValue: true });
  });
});
