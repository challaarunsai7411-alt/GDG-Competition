# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-18 - Dynamic Content Announcements
**Learning:** Carousels that update content dynamically without page reloads are invisible to screen readers unless marked with live regions.
**Action:** Use `aria-live="polite"` and `aria-atomic="true"` on containers where content is replaced dynamically.
