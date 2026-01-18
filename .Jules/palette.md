# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2024-05-21 - Carousel Data Safety & Accessibility
**Learning:** The event carousel crashed because the description array was shorter than the image array. Frontend components relying on parallel arrays must have bounds checking or fallbacks.
**Action:** Implemented a fallback mechanism to use `alt` text when explicit description data is missing, ensuring the UI never breaks even with incomplete data. Also enforced `aria-label` on navigation buttons for screen reader context.
