# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2026-01-21 - Visual Consistency & Trust
**Learning:** Hardcoded strings in static sites propagate errors easily. A single typo ("Devoloper") in a common navbar component was replicated across 4+ files, degrading user trust immediately.
**Action:** When fixing a visual bug in a static site, assume the error is copied elsewhere and `grep` the entire codebase before finishing.

## 2026-01-21 - Accessible Icon Buttons
**Learning:** Text buttons ("Prev"/"Next") break the visual flow of image-heavy carousels. Replacing them with standard icon buttons (`<`) is visually cleaner but requires explicit `aria-label`s to remain accessible.
**Action:** Always pair `fa-` icon-only buttons with `aria-label` describing the action (e.g., "Next event").
