# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-18 - External Link Safety & Context
**Learning:** Links opening in new tabs (`target="_blank"`) create context switching that confuses screen reader users if not announced, and poses security risks without `rel`.
**Action:** Standardize all external links with `rel="noopener noreferrer"`, a visual icon (aria-hidden), and hidden text "(opens in a new tab)".
