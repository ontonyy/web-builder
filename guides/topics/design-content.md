# Design and content

Use this guide for user journeys, navigation, visual language, copy, responsive behavior, accessibility, and localization.

## 1. Map the journey and its states

Record the starting context, primary action, outcome, and alternate paths for each audience. Specify the minimum UI states where applicable: loading, available, empty, unavailable, error, and completion. Decide what users can resume or recover when a form step, service, or permission check cannot finish. If an account lookup fails, represent that failure explicitly before rendering role-specific controls.

**Done when** each priority journey has a clear action, response, and recovery path.

## 2. Choose a visual and content system

Look for existing layouts, components, tokens, and copy patterns before proposing changes. Use tokens for colors, typography, and other visual values that need consistent theming. Keep measurements local where they have a specific layout purpose. Reuse shared components, and add documented variants when the behavior genuinely differs.

Name who owns key content and who reviews statements about eligibility, consent, or visibility. For multiple locales, choose where language comes from, write for the audience, and check layouts with long labels and missing translations.

**Done when** the affected surfaces name their layout pattern, component states, copy owner, and locale behavior.

## 3. Write acceptance checks for the actual experience

Specify the representative viewport, input method, language, and role. Check keyboard navigation and focused-element visibility with consent banners, menus, and dialogs open. For dialogs, cover entry focus, movement, dismissal, and return focus. Announce appropriate state changes, including warnings and unavailable states, with urgency matched to the event.

Record the revision, environment, role, and method beside an accessibility result. Browser inspection, keyboard use, and assistive technology runs establish different aspects of the experience. Leave any missing result open with a specific check.

**Done when** the acceptance criteria cover the priority journey, recovery states, and named accessibility and responsive scenarios.
