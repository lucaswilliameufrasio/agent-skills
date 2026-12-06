# Native mobile accessibility gate

Mobile accessibility is about the platform's assistive services, not the visual
web layout. Verify on a real device or emulator with the screen reader enabled.

## Tools per platform

| Platform | Screen reader | Scanner | Tree inspection |
| --- | --- | --- | --- |
| Android | TalkBack | Accessibility Scanner | Layout Inspector (semantics) |
| iOS | VoiceOver | Accessibility Inspector | Xcode Accessibility Inspector |

For cross-platform apps, verify each platform separately. Flutter, React Native
and Kotlin/SwiftUI expose different semantics, and a fix in one does not
guarantee the other.

## What to verify

- **Names and roles:** every tappable element announces an action, not just its
  content. Icon-only buttons need a label; images that convey meaning need a
  description; decorative images are hidden from the tree.
- **Touch targets:** at least 48×48 dp on Android and 44×44 pt on iOS, including
  the spacing between adjacent targets.
- **Focus order:** traversal follows the visual reading order, groups related
  content, and skips purely decorative elements.
- **State and feedback:** selected, checked, disabled and expanded states are
  announced; errors and confirmations are announced without requiring sight;
  loading states are not silent.
- **Text scaling:** the journey remains usable at the largest system font size
  and with display zoom. No clipped labels or unreachable buttons.
- **Motion and media:** honor reduced-motion, provide captions and transcripts,
  and never autoplay sound.
- **Gestures:** every action available by gesture also has a visible control;
  nothing requires a multi-finger gesture without an alternative.

## Procedure

1. Enable TalkBack or VoiceOver and complete the main journey without looking
   at the screen. Note every announcement that is missing, wrong or duplicated.
2. Run the platform scanner and compare its findings with the traversal; the
   scanner catches size and contrast, not flow.
3. Fix semantics at the component level (a shared button, a shared card), not
   screen by screen.
4. Re-run the same journey with the screen reader and capture the announcements
   that prove the fix.

## Evidence

- Screen recording or screenshots with the screen reader focus visible.
- The announcement text for the primary action and for an error state.
- Scanner report summary with counts, not only a screenshot of the score.
- Device, OS version and assistive-service version used.

Automated mobile scanners miss custom-drawn content and canvas. State that gap
instead of treating a clean scan as complete coverage.
