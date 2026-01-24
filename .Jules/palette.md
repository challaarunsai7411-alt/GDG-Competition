# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2026-01-24 - Defensive Coding for Dynamic UI
**Learning:** The carousel component crashed when the number of images exceeded the number of descriptions because the JavaScript lacked array bounds checking.
**Action:** Always implement modulo logic or fallback checks when mapping dynamic data (descriptions) to static assets (images) to prevent UI crashes.
