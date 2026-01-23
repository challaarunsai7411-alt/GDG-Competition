# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-18 - Dynamic Content Accessibility
**Learning:** Dynamic content updates (like carousels) are invisible to screen readers without explicit `aria-live` regions.
**Action:** Always add `aria-live="polite"` to containers where content is injected via JavaScript.
