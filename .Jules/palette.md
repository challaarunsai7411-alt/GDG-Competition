# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-18 - Dynamic Content Announcements
**Learning:** Carousels that update content dynamically (like the events description) must use `aria-live="polite"` so screen reader users know the content has changed.
**Action:** Always check dynamic content containers for live region attributes.
