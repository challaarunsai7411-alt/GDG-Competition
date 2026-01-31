# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-19 - Dynamic Content Announcements
**Learning:** Carousels that update text content dynamically (via `innerHTML` or text replacement) are silent to screen readers unless wrapped in a live region.
**Action:** Always check dynamic content containers (like carousels or search results) for `aria-live` attributes. Use `aria-live="polite"` for non-urgent updates.
