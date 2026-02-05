# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-19 - Dynamic Content Announcements
**Learning:** Carousel descriptions were changing visually but silently for screen reader users. Dynamic text updates require `aria-live` regions to be announced.
**Action:** When creating or modifying dynamic content containers (like carousels or status updates), always apply `aria-live="polite"` (or "assertive") to ensure users are aware of changes.
