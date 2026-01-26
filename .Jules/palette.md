# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-19 - Defensive UI Data Binding
**Learning:** Found a carousel where static image count (7) mismatched dynamic description data (3), causing a crash. Frontend UI components often drift out of sync with hardcoded data.
**Action:** Always implement modulo logic or bounds checking when binding array data to UI navigation indices, ensuring the UI degrades gracefully rather than crashing.
