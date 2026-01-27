# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-18 - Dynamic Content Accessibility
**Learning:** Dynamic content updates (like the event description in the carousel) are invisible to screen readers without `aria-live`.
**Action:** Add `aria-live="polite"` to containers where content is updated via JavaScript.
