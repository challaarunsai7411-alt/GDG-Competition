# Palette's Journal

## 2025-05-18 - Accessibility First
**Learning:** This codebase lacked basic accessibility features like "Skip to main content" and unique IDs, which are fundamental for keyboard and screen reader users.
**Action:** Always check for unique IDs and skip links in the observation phase.

## 2025-05-19 - Secure & Accessible External Links
**Learning:** External links (`target="_blank"`) create security risks and accessibility gaps if not properly handled with `rel="noopener noreferrer"`, visual indicators, and screen reader text.
**Action:** Always wrap external link icons and text in a container (like `text-nowrap` button) to maintain visual integrity and provide full context to all users.
