# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-19 - Dynamic Content Accessibility
**Learning:** Dynamic content updates (like carousel text) are often invisible to screen readers without explicit `aria-live` regions.
**Action:** Whenever JS updates content on the page, verify if an `aria-live` region is needed to announce the change.
