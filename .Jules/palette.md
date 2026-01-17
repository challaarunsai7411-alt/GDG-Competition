# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2026-01-17 - Carousel Accessibility
**Learning:** Dynamic content updates (like carousels) without `aria-live` regions are completely silent to screen readers, making the interactive element useless for them.
**Action:** Whenever I see a `onclick` handler updating text content, I must check for `aria-live` on the container.
