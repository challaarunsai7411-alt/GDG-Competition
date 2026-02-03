# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-18 - Dynamic Content Announcements
**Learning:** Dynamic content updates (like carousel descriptions) are silent to screen readers without ARIA live regions, leaving users unaware of the change.
**Action:** Apply 'aria-live="polite"' and 'aria-atomic="true"' to any container where text updates dynamically via JavaScript.
