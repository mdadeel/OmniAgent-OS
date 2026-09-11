Name: ui-ux-systems
Version: 2.0
Modules: 16
Components: 56
Last Updated: [9-11-26]
Purpose: A comprehensive reference for designing and building production-grade UI components, interaction patterns, layout systems, and UX psychology — grounded in real-world rules, not opinion.

📐 MODULE 1: FOUNDATION SYSTEMS
1.1 Spacing — The Golden Ratio Scale
Base unit: 8px
Scale: 8 → 13 → 21 → 34 → 55 → 89 (multiply by 1.618)
Rule: Every gap, padding, and margin follows this scale. No random numbers.
Layout split: 61.8% / 38.2% for two-column layouts (content vs actions)
Reference: Apple product pages, Stripe, Linear, Airbnb
1.2 Typography Scale
Body: 16px → Subheading: 26px → Heading: 42px → Display: 68px
Each step: ×1.618
Rules:
Labels stay outside inputs (never inside placeholders — they vanish on type)
Line height: 1.4–1.6 for body, 1.1–1.2 for headings
Tabular figures for all numbers (font-variant-numeric: tabular-nums)
Right-align numbers, left-align text
1.3 Animation Timing System
Type	Duration	Use Case
Feedback	< 100ms	Button press, hover, toggle
Exit	150–200ms	Closing modals, panels, toasts
Entrance	200–300ms	Page transitions, modals, panels
Attention	500–800ms	Errors, notifications, wiggle
Stagger	50ms/item	List items appearing sequentially
Exits are faster than entrances — the user already decided
Spring config for tabs: slow in, fast out
Dropdown animate-in: < 150ms
1.4 Color System
Use OKLCH over HEX — lightness, chroma, hue are human-readable
Dark mode rules:
Never pure black (#000). Start near-black for depth
Shadows die on dark — use lightness elevation instead
Text: 87% primary, 60% secondary, 38% disabled
Desaturate brand colors on dark surfaces
Borders: 1px white at 8% alpha (adapts to surface)
Dim images to 90% brightness
Contrast: Check at pick time, not review. Live ratio badge (WCAG AA minimum)
Chart color: Categorical for groups, sequential for scale, diverging for above/below. One accent, rest gray
1.5 Border Radius System
Concentric corners: Inner = Outer − Padding (12 outside, 8 padding → 4 inside)
Scale by size: Small: 4px → Medium: 8px → Large: 16px
Pill shape: Full radius for single-line elements (chips, avatars, toggles)
Docked elements: Bottom sheet → top corners round, bottom = 0
Edge rule: Touching an edge = no corner. A corner implies space beyond it
Selection rings: 2px outside, inherit radius. Outer = Inner + Gap
Images in rounded cards: Clip the image. Inset = subtract padding
🧩 MODULE 2: COMPONENTS
2.1 Toast Notifications
Position: Desktop = bottom-right. Mobile = top. Never centered (blocks content)
Timing: Info = 4s auto-dismiss. Warning = 7s. Error = stays until acknowledged
Stacking: Max 3 visible. New pushes old up with spring physics (damping 20, stiffness 180)
Dismissal: Close button + swipe (mobile) + pause on hover. Always dismissible
Color coding: Icon + left border color. Background tint alone fails 6% of users (color blindness)
Undo: Add undo for destructive actions. 5-second window
2.2 Loading States (Decision Tree)
Condition	State
< 300ms	Show nothing (flash = bug)
Known shape, > 300ms	Skeleton
Unknown duration, < 3s	Spinner
Known percentage, > 3s	Progress bar
99% success mutation	Optimistic UI (render instantly, rollback on fail)
Optimistic UI rule: Never fake payments, transfers, or irreversible actions
2.3 Empty States
Rule 1: A blank screen is not neutral — it tells users nothing is wrong. Add an illustration
Rule 2: Copy should sound human, not corporate ("No projects yet" not "0 records found")
Rule 3: Always include a primary action (the next step, not "refresh")
Rule 4: Four types — First run ≠ No results ≠ Error ≠ Filtered out. Design each
Rule 5: Empty state = best onboarding moment. Teach the feature before users touch it
2.4 Dropdowns
Trigger: Caret arrow + hover state + min 44px click target
Edge flip: Opens upward when hitting viewport bottom. Never clip items
Keyboard: Arrow keys navigate, Enter selects, Escape closes
Scale: > 10 items → add search. > 100 items → virtualize
Animation: < 150ms in. Fast enough to feel instant, slow enough to feel smooth
2.5 Tooltips
Delay: 300ms before showing (instant = noise)
Arrow: Always point with a tail connecting to the trigger
Edge flip: Detect viewport edge, reposition. Cut-off tooltip = worse than none
Dismiss: Mouse leave + Escape + focus out + tap outside
Size: Max 300px wide. One sentence. A hint, not documentation
2.6 Form States (All 6)
State	Rules
Default	Label outside. Help text below. Never hide label in placeholder
Focus	Ring with 3:1 contrast against background. Not a soft glow
Error	Color shift + icon + message below. Red border alone invisible to 12% (CVD)
Success	Green check inside the field itself, not a toast
Disabled	Grayscale background (not opacity 50%). cursor: not-allowed. Keep in DOM for screen readers
Loading	Spinner inside input. Input disabled. Prevents double-submit
2.7 Form Validation Timing
On blur: Wait until user leaves the field, then validate. Helpful, not nagging
On error → switch to live: Clear the error the instant they fix it
Never on every keystroke for initial validation (punishes mid-word)
Never only on submit (10 fields turn red at once = scroll hunt)
Confirm success too: Green check. Silence after effort feels like judgment
2.8 Tabs
Underline slides, never teleports. Spring config matches content fade
Max 8 per screen. Horizontal scroll with edge fades, not wrapping
Desktop: Chevron buttons. Arrows move. Home/End jump first/last
Mobile: Segmented control (< 5 tabs), bottom sheet (> 5)
Content transition: Fade out → 80ms pause → fade in. Match height to avoid layout shift
Focus ring and active state never share a color
2.9 Toggle Switches
Rail width = knob diameter × 2. Padding = knob radius
Morph 4 properties simultaneously (250ms ease-out): rail color, knob slide, knob shadow, label crossfade
Keyboard: Spacebar toggles. Visible focus ring. ARIA announces state
Optimistic: Flip first, spinner in knob. Roll back if server rejects
2.10 Sliders
Hit area: Extend far past the visible track. Whole row should respond
Fill: Everything left of the thumb (progress reads before checking value)
Snap to steps for discrete values (volume, ratings, price)
Float exact value above thumb while dragging, fade after
Range: Two thumbs for min/max
Keyboard: Arrow keys nudge one step. Home/End jump to edges
2.11 Star Ratings
Hover preview: Fill stars before click. Separate preview layer from selection layer
Fractions: Render real fraction with clipped half-star (4.4 ≠ 5 full stars)
Stagger: Fill left-to-right, 30ms apart. Pop all at once = dead
Pair with ring: Discrete stars to rate, continuous arc to summarize
2.12 Date Pickers
Presets first: Today, yesterday, last 7/30 days, last quarter (covers 90%)
Range: Hover paints preview. Click start, click end. Drag edges to refine
Two months side-by-side on widescreen. Three months on ultrawide
Keyboard: Arrows move cursor. Type date directly. Enter validates. Escape kills. PageUp = month. Shift+PageUp = year
Mobile: Full-screen sheet, vertical scroll, today pinned top, big confirm button bottom
2.13 Search Systems
Placeholder: "Search by name, SKU, or brand" not "Search..."
Empty state: Show recent searches on focus. One click fills bar
Autocomplete: Rank by clicks, not alphabet. Category badges. 3 results > 10
Keyboard: Arrow keys navigate. Enter selects. Escape closes. Focus ring stays visible
Zero results: Suggest alternatives, popular searches, category jumps. Never a dead end
2.14 Command Palette (⌘K)
Fuzzy matching with highlighted letters
Group results: Recent → Actions → Pages. Never a flat list
Empty state: Show recent commands, not a blank void
Keyboard only: Arrows move, Enter runs, Escape closes
Async commands: Inline spinner, palette stays open. Never freeze the screen
Nested commands: Escape walks back one level, not all the way out
2.15 Data Tables (Desktop)
Alignment: Numbers right (tabular figures). Text left. Amounts never centered
Rows: One hairline between. Hover highlights active row. No zebra stripes (unless wide rows)
Row height: Compact 40px / Default 48px / Comfortable 56px
Pinning: First column + header pinned. Context never leaves screen
Empty cells: Dash (—), not blank. Long text truncates with tooltip. Numbers never truncate
Actions: Reveal on hover/focus. Touch gets kebab. Not 50 pencils on 50 rows
Sort arrows: Only on the active column
Selection: Header checkbox has 3 states (checked, empty, partial). "Select all 247 matching" with live count. Shift-click for range. Selection lives in app state, not visible rows
2.16 Data Tables (Mobile)
Don't shrink — restructure. 6 columns → 3 ranked by use (identity, value, state). ID goes first
Stack, don't scroll: Two lines per row. Name left, amount right. Status + date underneath
Cards: One slot for amount (top-right, tabular figures). Label ambiguous values ("Due: March 4")
Detail: Tap row → expand in place or bottom sheet. Never a new page for a glance
Breakpoint: Container query at 700px. Same table, different layout
2.17 Pagination
Cursor-based over offset (offset drifts when data changes)
Types: Numbered (jumping), Load More (control), Infinite (feeds)
Truncate links: First → gap → current pages → gap → last. First and last always reachable
Scroll restoration: Back from detail → land on the row you left
URL state: Page number in the URL. Shareable, refreshable
2.18 Filter Chips
Three states: Idle, active, disabled. Active must look clearly different from idle
Live count: Update result count the moment a chip flips. Silence = double-tap
Clear all: One button + "Undo" so users know what it wipes
Mobile: Horizontal scroll, one row, edge fade. Never wrap into a wall
Active chips pinned on top so users see why the list shrank
2.19 OTP / Verification Code Input
Paste handling: Strip spaces, drop one digit per box. One paste → six boxes → done
Auto-advance: Type a digit → jump to next. Backspace on empty → jump back
One value: Track one string, not six states
Mobile: Force number pad (inputmode="numeric"). Auto-fill from SMS
Resend: Lock behind 30s timer. Prevents rate-limiting
Error: Shake, clear, refocus box 1. Success: Lock all boxes green. Instant feedback
2.20 Credit Card Input
Group as they type: 4-4-4-4. Raw digits become a readable card
Brand detection: First digit names the brand (4 = Visa, 5 = MC). Show logo instantly
Smart cursor: Insert space → cursor jumps back to where finger left it
Validate on blur, forgive while typing. Red = done wrong, not unfinished
Paste handling: Strip dashes, reformat. Never reject what you can clean
Mask for humans, raw for code: Format what they see, store digits underneath
2.21 Password Fields
Strength = entropy, not checkboxes. Length beats symbols
Live checklist: Show requirements while typing. Each ticks green in real time
Strength meter: Red bar (weak) → growing bar (almost) → green (strong). Coach, don't punish
Eye toggle: Always. Never block paste (password managers type stronger passwords)
Best pattern: Offer generated password. One tap. Unique, saved, zero typing
2.22 Color Picker
OKLCH over HEX. Change one number → predictable shade
Memory: Recent swatches, saved palettes. Last 5 picks, one tap away
Live contrast: Ratio badge flips red/green at pick time. Bad pairs die before shipping
Transparency: Checkerboard background. Preview alpha on light AND dark
System generation: One hue → 10 tokens (tints + shades). One decision builds the system
2.23 Avatars
Fallback chain: Image → initials → generic icon (last resort, never broken square)
Background color: Generated from name hash. Same person, same color, every screen
Initials: Two by default (first + last). Single letter only at tiny sizes
Groups: Overlap + cap at 3 faces + "+5" counter
Status: Ring around avatar for online. Status on the ring, never a second badge
Sizes: Pick three and stop. 24 (list), 32 (header), 40 (profile)
2.24 Badges / Notification Dots
Cap: Single digit shows number. 200 shows "99+". Cap keeps shape stable
Position: Pins to top corner. Icon never moves under it
Color meaning: Red = act now. Green = online. Don't mix badge and status dot
Clearing: Clears the second you open the view. Lingering badges train users to ignore
Animation: Count ticks up. Never resets to zero on screen (flash = bug)
Rule: Badge only what needs a decision. Badge everything = color means nothing
2.25 Charts & Data Visualization
Bar charts start at 0. No exceptions. Truncated baseline lies
Type matching: Bars = compare values. Lines = change over time. Pie = max 5 slices
Data-ink ratio: Every pixel should be data. Kill heavy grids, 3D bars, drop shadows
Label directly: Drop the legend. Label the line itself
Aspect ratio: Aim for slopes near 45°. Squished = trend dies. Stretched = spikes lie
Color is encoding: Categorical (groups), sequential (scale), diverging (above/below). One accent, rest gray
2.26 Number Formatting
Tabular figures: Lock every digit to same width. Decimals snap into columns
Alignment: Right-align numbers, left-align text. Eye compares by last digit
Abbreviation: 1,000 → 1k. 1,000,000 → 1m. Full precision on hover
Relative vs absolute: "2 hours ago" for recent. Exact date for old
Currency: Keep symbol out of the number column. Align decimals, not dollar signs
🧭 MODULE 3: NAVIGATION & LAYOUT
3.1 Navigation Patterns
Pattern	Platform	When to Use
Tab bar	Mobile	3–5 top-level destinations. Always visible, thumb-reachable
Sidebar	Desktop	Hierarchical content, > 5 sections. Persistent, collapsible, never hidden
Hamburger	Mobile	Secondary content only (settings, account). 40% fewer clicks when hidden
Command palette	Desktop	Power users. ⌘K search-driven. Never primary nav for new users
Breadcrumbs	Both	Hierarchy > 2 levels deep. Shows position, not navigation. Not for flat structures
Rule: Mobile = tabs. Desktop = sidebar. Everything else has a specific job
3.2 Multi-Step Forms
Chunking: 3 fields per step = effortless. 12 in a row = scroll fatigue
Progress: Linear bar, numbered dots, or step labels. Users need to feel the end is close
Grouping by context: Personal → Shipping → Payment → Review. Not by count
Validate inside the step, not at the end. Wrong email on step 1 shouldn't surface on step 4
Save state on every step. Back button preserves data. Lose the form once = lose the user
3.3 Settings Pages
Match model to blast radius: Toggles apply instantly. Identity fields get save bar + cancel
Group by task: Hide advanced behind one click. Stripe splits by job (payments, billing, team)
Search: Power users never scroll. One input finds any setting. Highlight match, show path
Change indicators: Dot + reset per setting. VS Code marks overrides with colored bar
Destructive quarantine: Red border, bottom of page. Delete = type name first. Button dead until match
⚡ MODULE 4: INTERACTION PATTERNS
4.1 Drag & Drop (Kanban)
Three signals on grab: Cursor changes, card lifts, background fades. No signal = feels stuck
Drop zones speak first: Hover column → insertion line. Hover zone → fill highlight. No preview = blind drop
Snapping: Kanban snaps to columns (structured). Figma drops anywhere (canvas). Pick wrong = users fight UI
Bad drop recovery: Toast "Moved to Done" + Undo. 5 seconds to take it back
4.2 Swipe Gestures (Mobile)
Two thresholds: Short pull reveals buttons (pause, choice). Further pull crosses commit line (action fires on release)
Resistance: Row resists like rubber band under finger. At commit point, icon pops, resistance dies. Haptic beat
Direction language: Right = safe (archive, mark read). Left = destructive (delete). Swap = muscle memory deletes wrong email
Onboarding: Peek first row on first launch. Buttons half-revealed, then settle. One hint = pattern learned
Safety net: Full swipe deletes in one motion + undo toast (5s grace)
4.3 Context Menus
Edge detection: Measures before opening. No room below → flips up. No room right → mirrors left. Always inside viewport
Grouping: 12 flat actions = noise. Group by intent, split with dividers. Delete alone at bottom in red
Hover intent: Invisible triangle from cursor to submenu (Figma pattern). Cursor can drift without closing
Keyboard: Arrows walk list. Letters jump (press D → Duplicate). Escape closes one level
Mobile: Long press opens same actions as bottom sheet. One menu system, two triggers
4.4 Inline Editing
Affordance: Pencil on hover + soft background tint. No signal = users file tickets
Swap: Same font, size, padding. Border made transparent. One pixel jump = illusion collapses
Commit: Enter saves. Escape cancels. Blur = pick one rule (Notion saves, spreadsheets discard)
Optimistic: Text updates on screen while request flies. Server fails → rollback + keep draft + explain why
Scope: Airtable = every cell editable. Docs = ask first. More power = more accidents. Match mode to cost of typo
4.5 Pull-to-Refresh
Threshold: Fires past a line, never before. Release above = snap back, no reload
Resistance: 1:1 drag feels cheap. Add weight (content carries real weight)
Handoff: At threshold, stretch indicator → spinner. Gesture becomes the loader
Haptic: One short tick at threshold. Hand knows before finger lifts
Overshoot: Rubber band past threshold, then settle. Hard stop feels broken
Don't lock scroll while reload runs. Frozen content feels dead
4.6 Resizable Panels
Grab target: Visible divider = 1px. Hit area = 12px minimum
Clamp: Min and max width. Panel can never collapse into something you can't reopen
Snap: Near edge → fully closed. Halfway states look like bugs
Overlay: Invisible overlay over whole page during drag. Prevents iframes/text selection from eating the mouse
Cursor: Set resize cursor on whole body, not handle alone. Arrow shouldn't flicker
Persist: Remember width across reloads
4.7 Scroll Restoration (SPA)
Save position for each history entry. Restore on return. Don't dump at top
Offset: Sticky header hides the row you land on. Offset restore by header height
Jump links: scroll-margin-top or headings tuck under the bar
Infinite scroll problem: Footer pushed forever. Links, contact, terms unreachable
4.8 Copy to Clipboard
Instant feedback: Icon flips to check. No spinner, no delay. Hold 2s, then fade back
Copy raw value, not formatted span (line breaks, zero-width chars break terminals)
Screen readers: Announce "Copied" through live region. Silent success = failure
Fallback: Insecure origin → clipboard call fails silently. Fall back to execCommand
🛡️ MODULE 5: ERROR HANDLING & DESTRUCTIVE ACTIONS
5.1 Error States
Type first: Validation ≠ Network ≠ Server ≠ Permission. Each needs a different visual pattern
Way out: Every error needs retry, refresh, or contact. Dead end = worst experience
Severity → surface: Inline (recoverable), Toast (transient), Modal (only when nothing else works)
Human copy: "Lost connection, reconnecting in 5s" not "Error occurred"
Inline validation: Kills 80% of errors before they happen. Disable submit until valid
5.2 Destructive Actions
Undo > Confirm: "Are you sure?" punishes everyone for one mistake. Undo punishes nobody
Soft delete: Deleted flag → 30 days in trash → gone for real. Deletion is a state, not an event
Irreversible = friction: GitHub makes you type repo name. Earn the irreversible
Undo stack: One undo = toast. Stack = time machine (⌘Z walks back every step)
Delayed execution: Gmail holds email 10s after send. The delay is the feature
Hold-to-delete: Ring = confirmation. 300ms of commitment replaces a dialog. Release early = nothing fires
Button placement: Destructive buttons never sit where confirm lives. Muscle memory clicks primary blind
Red is a budget: Spend on destruction only. Red logout button cries wolf, then delete looks routine
Danger zone: Bordered, labeled, last position on page. Geography = friction
5.3 Disabled Buttons (Don't)
Problem: Disabled drops out of tab order. Screen readers stay quiet. Gray on gray fails contrast. Tooltip on disabled never fires (pointer-events dead)
Solution: Keep button live. On click → validate → light up blocking fields → focus jumps to first one
Loading ≠ Disabled: During request, button holds focus, shows spinner, reports busy. Graying throws user's place away
🧠 MODULE 6: UX PSYCHOLOGY
6.1 Serial Position Effect
Memory is U-shaped: First item (primacy) + last item (recency) remembered. Middle vanishes
Nav bar: Logo first, conversion CTA last. Weakest links in the middle
Landing pages: Strongest value prop first, strongest proof last. Middle = skipping zone
Onboarding: Slide 1 hooks, last slide pays off. Filler in the middle
6.2 Zeigarnik Effect
Unfinished tasks stay in active memory 2× longer than completed ones
Onboarding: Checklist with 1–2 items unchecked. 80% complete nags. 100% = forgotten
Example: LinkedIn "Add 3 more skills" is a deliberate trigger, not a suggestion
Catch: Only works for tasks users actually want to finish. 30% bar on marketing email = friction, not motivation
6.3 Peak-End Rule
Brain remembers peak moment + end, not the average
Design intentional peaks: The "aha" moment, the shipping date that beats expectation
One delight > five neutral interactions
Cuts both ways: Perfect onboarding + payment error at end = users only remember the error
🔔 MODULE 7: NOTIFICATION SYSTEM
7.1 Surface Selection by Severity
Surface	Volume	Use Case	Behavior
Toast	Low	New message	Auto-dismiss 4s. Undo for destructive
Banner	Medium	Server degraded	Stays until X clicked
Modal	High	Card declined	Demands choice before anything moves
Badge	Passive	3 unread comments	Waits quietly until cleared
Rule: Severity picks the surface, not habit. Wrong surface = zero attention
Stacking: 3 toasts breathe. 3 modals = trainwreck. Mix surfaces by severity
♿ MODULE 8: ACCESSIBILITY
8.1 Focus Management
outline: none is a lawsuit. Ship a better ring: 2px, offset, contrast on every background
:focus-visible: Click = no ring. Tab = ring. Both sides win
DOM order = visual order. Reorder with CSS → Tab teleports. They must match
Modal focus trap: Tab cycles inside dialog, wraps around. Escape closes + returns focus to trigger
Skip link: Jumps past 40 nav links in one press. Invisible until focused. First element on page
8.2 Keyboard Navigation
Dropdowns: Arrow keys, Enter, Escape
Command palette: Arrows, Enter, Escape
Tabs: Arrows move between tabs. Home/End jump first/last. Tab moves to next focusable group
Sliders: Arrow keys nudge. Home/End jump to edges
Date picker: Arrows, Enter, Escape, PageUp, Shift+PageUp
📱 MODULE 9: MOBILE-SPECIFIC
9.1 Hover vs Touch
Touch has no hover. Browser fakes it: first tap = hover, actions freeze until tap elsewhere
Guard with @media (hover: hover), not device sniffing. Tablet with mouse still gets hover
Pair with pointer: coarse to grow targets
Rule: Hover reveals extras, never primary actions. Move primary into card, swipe, or bottom sheet
Tap targets: 44px minimum. 20px icon passes design review, misses the thumb. Pad hit area, keep icon small
9.2 Mobile Table → Cards
Breakpoint: Container query at 700px
Restructure: Stack two lines per row. Name left, amount right
Detail: Tap → expand in place or bottom sheet. Never new page for a glance
🤝 MODULE 10: COLLABORATION & REAL-TIME
10.1 Multiplayer Cursors
Interpolation: Server sends 10 positions/s, screen draws 60. Interpolation fills gaps → cursors glide
Identity: Color hashed from user ID. Same person, same color, every session
Avatars: Stacked before anyone speaks. 3 faces + "+5" counter
Locking: User grabs a card → glows in their color, locked. Prevents conflict before it exists
Follow: Click avatar → follow their pan and zoom live
10.2 Auto-Save
Timer: Starts on pause, resets on type. 800ms silence → one clean write
State machine pill: Typing → Saving → Saved → Offline → Error. Never let it lie
Offline queue: Every edit joins local queue. Badge counts waiting. Reconnect → drain oldest first
Conflict: Two tabs, one doc. Last-write-wins = someone's hour disappears. Merge or warn. Never overwrite silently
Unsaved close: Browser blocks tab and asks. One ugly dialog beats an afternoon retyped
🎨 MODULE 11: ANTI-AI DASHBOARD PATTERNS
11.1 Five Tells of AI-Generated UI
Tell	Fix
Purple-to-blue gradient everywhere	One flat accent. Color means something
Pastel icon tiles (blue, green, purple, orange)	Drop tiles. Number is the hero
Four identical cards, same size/weight	One primary metric (big), three secondary (small). Hierarchy
16px corners + drop shadow on everything	Hairline borders, tighter radius on small parts. Shadow only on what opens above page
"Welcome back Jordan 👋 +12.5%"	Name the period. Tabular digits. Sparkline instead of badge
🔧 MODULE 12: CSS & TECHNICAL PATTERNS
12.1 Z-Index System
Z-index only works on positioned elements (relative, absolute, fixed, sticky)
Stacking contexts: Child with z-index 9999 still sits below sibling context with z-index 1. Parent caps child
isolation: isolate: One line creates new stacking context. Perfect for reusable components
Debug: Chrome DevTools → Layers panel. 3D view of every stacking context. Stop guessing
12.2 CSS Parent Selectors (:has)
.plan:has(:checked) — card reacts to its own checkbox. CSS looks up for the first time
field:user-invalid — border, label, icon all turn at once. No React error state needed
form:user-invalid — pay button grays out with the form
app:has(.sidebar) — grid grows a column. Remove it → grid collapses. Layout follows DOM
grid:has(> :nth-child(5)) — quantity query. Four cards wide, fifth arrives → all tighten
body:has(dialog[open]) — scroll locks, page dims. Close → everything returns. Zero JS
12.3 Text Truncation & Overflow
min-width: 0 on flex children that should shrink (prevents text from shoving buttons off cards)
Truncate middle for filenames and emails (extension and domain survive)
font-variant-numeric: tabular-nums — locks digits to one width. Live numbers stop twitching
overflow-wrap: anywhere — lets long URLs break inside words instead of blowing out containers
12.4 Full Request Lifecycle (Buy Flow)
Browser validates form (instant, no network)
Request leaves (JSON payload + headers + auth token)
Backend validates again (client input never trusted)
Business logic runs (stock, price, payment)
Database writes (one transaction, atomicity)
Response returns (status 200 + order ID). UI repaints with server truth
Fast apps cheat: Likes, favorites, renames → repaint instantly, reconcile later
Money doesn't cheat: Payments earn the spinner
12.5 Submit Button States
Instant disable on tap. Slow network ≠ double purchase
Spinner inside button, width locked. Layout shift = broken
Guard handler in code + idempotency key to server
Success: Morph spinner → check for one beat, then move user along
Error: Snap back, say why on the button. Re-enable only after real request resolves
📋 QUICK REFERENCE: COMPONENT → RULES MAP
Component	Key Rules
Toast	Bottom-right desktop, top mobile. Max 3. Icon + border color. Always dismissible
Skeleton	Known shape + > 300ms only. Never full page
Spinner	Unknown duration, < 3s. Never full page
Progress bar	Known %, > 3s. File uploads, installs
Dropdown	44px target, edge flip, keyboard, search > 10 items, < 150ms animate
Tooltip	300ms delay, arrow, edge flip, max 300px, one sentence
Form field	6 states. Validate on blur. Confirm success. Never placeholder as label
Tabs	Slide underline, max 8, horizontal scroll, 50ms stagger
Toggle	Rail = 2× knob. Morph 4 props 250ms. Spacebar. Optimistic
Slider	Extend hit area. Fill left. Snap steps. Float value. Keyboard
Rating	Hover preview. Real fractions. 30ms stagger. Pair with ring
Date picker	Presets first. Two months. Keyboard full. Mobile = full sheet
Search	Descriptive placeholder. Recent on focus. Rank by clicks. Zero results ≠ dead end
⌘K	Fuzzy match. Grouped results. Recent on empty. Nested commands
Table	Numbers right, text left. Tabular figures. Pin first column. Hover actions
Pagination	Cursor-based. Truncate links. Restore scroll. URL state
Chips	3 states. Live count. Clear all + undo. Horizontal scroll mobile
OTP	Paste handling. Auto-advance. One string. Number pad. 30s resend lock
Card input	Group 4-4-4-4. Brand detect. Validate on blur. Strip paste noise
Password	Entropy > rules. Live checklist. Strength meter. Eye toggle. Offer generated
Color picker	OKLCH. Recent swatches. Live contrast. Checkerboard alpha. One hue → 10 tokens
Avatar	Image → initials → icon. Hash color from name. 2 initials. 3 sizes
Badge	Cap at 99+. Pin to corner. Red = act, green = online. Clear on open
Chart	Bars from 0. Label directly. 45° slopes. One accent, rest gray
Modal	(MISSING — see Part 1)
Accordion	(MISSING — see Part 1)
MODULE 13: MISSING COMPONENTS
13.1 Modals / Dialogs
Backdrop: Semi-transparent black (40–60% opacity). Click backdrop to close for non-destructive modals. Lock body scroll behind it
Sizing: Max-width 480–640px on desktop. Full-width minus 32px margins on mobile. Never taller than 85vh — content scrolls inside, not the page behind
Entrance: Fade backdrop 200ms + scale content from 95% to 100% over 250ms. Exit reverses at 150ms
Focus trap: Tab cycles through modal content only. Wraps from last element back to first. Escape closes and returns focus to the trigger button
Close affordance: X button top-right (min 44px target). Escape key. Backdrop click. That's three exits minimum
Button order: Primary action right, secondary left (Western reading order). Destructive = red, always farthest from primary
Nested modals: Avoid. If unavoidable, each new modal dims the previous one further. Escape closes one level at a time, not all
Responsive: On mobile, modal becomes a bottom sheet. Slide up from bottom, drag-to-dismiss, snap points at 50% and 100%
Content rules: Title is mandatory. Body text max 2–3 sentences. If it needs more, it's a page, not a modal
Loading inside: Spinner replaces button label. Modal stays open. Never close a modal on submit and show a toast — the user loses context
13.2 Confirmation Dialogs (Distinct from Modals)
Purpose: One question, two buttons. Not a container for forms or content
Title names the action: "Delete project?" not "Are you sure?" — the verb is the warning
Body explains consequence: "This will permanently delete 12 files. This cannot be undone."
Button naming: Name the action, not "Yes/No." Use "Delete project" and "Keep project." Users scan buttons, not body text
Danger placement: Destructive button on the left (away from the primary muscle-memory spot). Or red + separated
High-risk confirmation: Type the resource name to enable the button. Button stays disabled until exact match. GitHub pattern
Timing: No auto-dismiss. User must choose. No close X — force the decision
Mobile: Action sheet pattern instead. Destructive option at top in red. Cancel separated at bottom
13.3 Accordions / Collapsibles
Single vs multi-open: Pick one. Single-open for FAQs (one answer at a time). Multi-open for settings (independent sections). Never mix
Icon: Chevron rotates 90° (right → down) or 180° (up → down). Animate the rotation over 200ms. Don't swap icons (plus/minus flickers)
Animation: Height transitions from 0 to auto. Use grid-template-rows: 0fr → 1fr for smooth CSS-only animation. Duration 250ms ease-out
Click target: Entire header row, not just the icon. Min 44px tall. Cursor pointer on the whole row
Accessibility: aria-expanded="true/false" on the trigger. aria-controls points to the panel ID. Panel uses role="region". Keyboard: Enter/Space toggles
Nested accordions: Avoid beyond one level. If needed, indent 16px per level and use a different visual weight
Default state: First item open for onboarding contexts. All closed for reference docs. Match the user's likely intent
Anchor links: If an accordion section has a URL hash, auto-expand it on page load. Don't make users hunt
13.4 Popovers (Distinct from Tooltips and Dropdowns)
Trigger: Click, not hover. Tooltips hover. Dropdowns click but contain lists. Popovers click and contain rich content (forms, filters, details)
Dismissal: Click outside. Escape key. Click trigger again. Three exits
Arrow: Point to the trigger element. If the popover repositions, the arrow follows
Positioning: Prefer bottom-center. Flip to top if no room. Shift horizontally to stay in viewport. Use a positioning library (Floating UI) — don't hand-calculate
Content: Can contain inputs, buttons, multiple lines. Max 320px wide on desktop. On mobile, convert to bottom sheet
Focus: First interactive element receives focus on open. Tab stays inside popover. Escape closes and returns focus to trigger
Animation: Fade + 4px slide from trigger edge. 150ms. Exit 100ms
Z-index: Above dropdowns, below modals. Define a layer system: base → dropdown → popover → modal → toast
13.5 Bottom Sheets (Mobile)
Drag handle: 36px wide, 4px tall, centered at top. 16px padding above and below. Always visible
Snap points: Two minimum — 50% and 100% of screen height. Optional third at 25% for peek. Drag past a snap point → animate to nearest
Dismiss: Drag down past the lowest snap point. Backdrop tap (if overlay). Escape on keyboard. Swipe velocity matters — fast flick dismisses even from mid-screen
Backdrop: Dim to 40% black when sheet is above 50%. No backdrop for persistent bottom sheets (maps, music players)
Content scroll: Internal scroll when content exceeds sheet height. Don't scroll the page behind. Lock body scroll
Keyboard avoidance: On input focus, sheet slides up above the keyboard. Don't let the keyboard cover the active field
Safe area: Respect env(safe-area-inset-bottom) for home indicator on iPhone. Add padding, don't let content sit under the bar
Use cases: Filters, detail previews, action menus, forms. Not for full-page flows — those get their own screen
13.6 Drawers / Side Panels
Direction: Right for detail/context (reading flow ends there). Left for navigation (reading flow starts there). Bottom for mobile filters
Width: 320–480px on desktop. Full-width minus 56px on mobile. Never wider than 80% of viewport
Overlay vs push: Overlay for temporary context (user detail). Push for persistent workspace (code editor sidebar). Overlay dims background. Push reflows content
Animation: Slide in 250ms ease-out. Backdrop fades in simultaneously. Exit 150ms. Don't animate width on push — use transform: translateX for performance
Close: X button top-right. Escape key. Backdrop click (overlay only). Swipe from edge on mobile
Stacking: Multiple drawers stack with increasing dim. Each Escape closes one layer
Responsive: Desktop drawer → mobile bottom sheet. Same content, different container
13.7 Combobox / Autocomplete
Distinction: Dropdown = fixed list. Search = full-page results. Combobox = inline prediction + dropdown list. It's both an input and a menu
Inline prediction: Ghost text completes the word as you type. Tab accepts. Keep typing ignores. Don't auto-accept on blur — user might not have seen it
List behavior: Opens after 2–3 characters. Max 8–10 results. Rank by relevance, not alphabet
Highlight matching: Bold the matching substring in each result. "New York" not "New York"
Keyboard: Arrow down opens list and moves to first item. Up/down navigates. Enter selects. Escape closes list, keeps input. Tab accepts current highlight
Multi-select: Selected items become chips inside the input. Backspace deletes last chip. Click X on chip to remove
Async loading: Show spinner in the dropdown while fetching. Debounce input 300ms. Don't fire a request per keystroke
Empty results: "No results for 'xyz'. Create it?" — offer an action, not a dead end
Accessibility: role="combobox", aria-expanded, aria-activedescendant points to highlighted option. Screen reader announces count: "5 results available"
13.8 Input Chips / Tag Inputs
Creation: Type + Enter, type + comma, or type + blur. Pick one primary trigger. Support paste (split by comma/newline)
Validation per chip: Validate on creation, not on form submit. Invalid chip turns red inline with error tooltip
Deletion: Backspace on empty input deletes last chip. Click X on chip. Select + Delete removes selected
Overflow: Max visible chips = input width. Rest collapse into "+5 more" chip. Click to expand into a popover list
Duplicates: Prevent silently or flash the existing chip. Don't add duplicates without feedback
Styling: Chip height matches input height. 4px radius. Background tint. X icon appears on hover (desktop) or always (mobile, 24px target)
13.9 Time Pickers
Format: Detect locale. 12h (US) vs 24h (EU). Don't force one
Input type: Native <input type="time"> on mobile (triggers OS picker). Custom on desktop
Desktop custom: Two scroll columns (hours + minutes). Optional AM/PM toggle. Scroll wheel or drag to change. Click to type directly
Stepping: Minutes in 15 or 30 increments for scheduling. 1-minute for time-tracking. Match the use case
Validation: End time after start time. Highlight the conflict inline. Don't let users book backwards
Timezone: Show the user's local timezone label. If the event is in a different zone, show both: "3:00 PM EST (12:00 PM PST)"
13.10 Stepper Inputs (Number +/−)
Buttons: Minus left, plus right. Min 44px tap targets. Disabled at min/max with visual dimming
Long press: Hold to accelerate. Start at 1×, ramp to 5× after 500ms. Release stops
Direct input: Click the number to type. Validate on blur. Clamp to min/max on commit
Keyboard: Up/Down arrows increment/decrement. PageUp/PageDown jump by 10× step
Clamping: Don't prevent typing out of range. Clamp on blur. Flash the field to signal correction
Use cases: Quantity (1–99), adults/children (0–10), nights (1–30). Not for precise numbers like prices — use a text input
13.11 Split Buttons
Structure: Primary action (left, larger) + dropdown trigger (right, separated by 1px divider). Two click targets, one component
Divider: 1px vertical line, 8px inset from top and bottom. Not full height — that looks like two separate buttons
Hover: Hovering either side highlights only that side. Not the whole component
Keyboard: Tab focuses primary. Shift+Tab or arrow moves to dropdown trigger. Enter fires primary. Down arrow opens dropdown
Use case: "Send" + "Send & Archive." "Save" + "Save as Draft." Primary is the 90% action. Dropdown holds the 10% variants
Don't overuse: If there are more than 3 variants, use a regular dropdown. Split buttons are for 2–3 closely related actions
13.12 Segmented Controls (Dedicated)
Count: 2–5 segments. Beyond 5, use tabs. Below 2, use a toggle
Sizing: Equal width segments. Content centers within each. Icon + label or label only — don't mix
Selection: Sliding background pill. Animate position 200ms ease-out. The pill moves, the labels stay
Interaction: Click to select. No deselect (one must always be active). For optional selection, use checkboxes
Mobile vs desktop: Same component, but mobile segments are taller (44px min) and full-width. Desktop can be compact and inline
Use case: Mutually exclusive views of the same data. "Day / Week / Month." "Map / List." Not for navigation — use tabs
Accessibility: role="tablist" with role="tab" children. Arrow keys move between segments. aria-selected on active
13.13 Action Sheets (Mobile)
Trigger: Tap on an item's "more" button or long press. Never on page load
Layout: Full-width, slides up from bottom. Rounded top corners (16px). Handle bar at top
Destructive at top: Red, separated by a gap from safe actions. "Delete" is the first thing you see, the hardest to accidentally tap
Cancel at bottom: Separated by a full-width gap. Always the last item. Tapping the backdrop also cancels
Scroll: If actions exceed screen height, the sheet scrolls internally. Cancel stays pinned at bottom
Max items: 7–8 visible. Beyond that, reconsider — you're hiding a settings page in a sheet
13.14 Floating Action Buttons (FAB)
Position: Bottom-right, 16px from edges. Above bottom nav, below content. Respect safe area
One per screen: The FAB is the single most important action. "Compose," "New chat," "Add item." Not multiple
Size: 56px diameter (standard), 40px (mini). Icon centered, 24px
Scroll behavior: Hide on scroll down, show on scroll up. Or shrink to mini. Don't float over content the user is reading
Expansion: Tap → fan out 3–5 related actions in an arc. Backdrop dims. Tap backdrop to collapse. Animate with stagger 50ms per item
Morph: FAB can morph into a bottom sheet or full-screen form on tap. The circle expands into the container. One continuous motion, 300ms
13.15 Image Galleries / Lightbox
Thumbnail grid: Aspect-ratio consistent (1:1 or 4:3). Gap 4–8px. Lazy-load below the fold. Show count overlay on last visible: "+12"
Open lightbox: Click thumbnail → fade to full-screen overlay. Image scales from thumbnail position to center (shared element transition, 300ms)
Navigation: Left/right arrows on desktop (min 48px targets). Swipe on mobile. Keyboard: Left/Right arrows. Dots or counter at bottom: "3 / 12"
Zoom: Pinch on mobile. Double-tap or scroll on desktop. When zoomed, pan replaces swipe. Exit zoom before navigating
Close: X top-right. Escape key. Click backdrop. Swipe down on mobile (drag image down, release past threshold → close with spring)
Loading: Blur-up placeholder (tiny image scaled up with blur filter → sharp image fades in). Skeleton for grid. Spinner for lightbox
Accessibility: alt text on every image. Lightbox traps focus. Screen reader announces "Image 3 of 12, [description]"
13.16 App Bars / Top Headers
Height: 56px mobile, 64px desktop. Compact variant 48px for dense UIs
Scroll behavior: Hide on scroll down (saves vertical space). Show on scroll up (user wants to navigate). Or shrink: title collapses, actions stay. Pick one, don't mix
Elevation: Flat when at top of page. Gain shadow on scroll (content passes underneath). The shadow signals "there's content above"
Actions: Max 3 visible icons on mobile. Overflow goes into "more" menu. On desktop, 4–5 visible. Search collapses into an icon on small screens
Title: Left-aligned on Android. Center on iOS. Truncate with ellipsis if too long. Never wrap to two lines
Back button: Left side on mobile. Shows chevron + previous screen title (truncated). On desktop, breadcrumbs replace the back button
Sticky: Pin to top with position: sticky. Z-index above content, below modals. Offset scroll restoration by header height
13.17 Site Footers
Columns: 3–5 on desktop (Product, Company, Resources, Legal, Social). Stack to 2 columns on tablet, 1 on mobile
Link hierarchy: Section headers are bold/uppercase. Links are regular weight. Max 6–8 links per section
Spacing: 48–64px top padding (separation from content). 24–32px between columns. 16px between links
Legal row: Copyright + terms + privacy at the very bottom. Smaller text (12–14px). Muted color. Horizontal on desktop, stacked on mobile
CTA strip: Optional banner above the footer. "Ready to start? Sign up free." Full-width, contrasting background. Don't bury the CTA in the link grid
Responsive: Use CSS Grid with auto-fit, minmax(200px, 1fr). Columns collapse naturally. No breakpoint media queries needed
13.18 Tree Views / File Explorers
Indentation: 16–24px per level. Visual guide line optional (helps at 3+ levels). Don't rely on color alone for depth
Expand/collapse: Chevron icon rotates 90°. Click the chevron to toggle, click the label to select. Two targets, two actions
Selection: Single click selects. Ctrl/Cmd+click multi-selects. Shift+click range-selects. Highlight the full row, not just the label
Keyboard: Right arrow expands. Left arrow collapses (or moves to parent if already collapsed). Up/Down navigates. Enter opens/activates. Space toggles selection
Drag reorder: Show insertion line between items. Indent to nest under a parent. Highlight the drop target. Ghost image follows cursor
Virtualization: Required beyond 100 nodes. Only render visible rows + overscan buffer. Flatten the tree into a list for the virtualizer, track expanded state separately
Lazy loading: Fetch children on first expand. Show spinner inline. Cache after first load. Don't fetch the whole tree upfront
Empty branches: Don't show a chevron if a node has no children. Fetching on expand is fine, but show the chevron only if hasChildren: true from the API
13.19 Rich Text Editors
Toolbar: Sticky at top of editor. Group by type: Text style | Lists | Alignment | Insert | History. Dividers between groups. On mobile, toolbar docks above keyboard
Floating toolbar: On text selection, show a mini toolbar above the selection (bold, italic, link, highlight). Dismiss on deselect. Don't show both fixed and floating simultaneously
Formatting states: Active format buttons are highlighted (filled background). Toggle on/off. Show the current state, not the action ("Bold is on" not "Make bold")
Paste handling: Strip formatting by default. Offer "Paste with formatting" as an option. Never paste raw HTML. Sanitize everything
Mentions: Type @ → trigger combobox with user list. Insert as a styled chip (non-editable, clickable). Backspace deletes the whole mention, not character by character
Undo/Redo: ⌘Z / ⌘Shift+Z. Toolbar buttons. Maintain a history stack. Don't merge unrelated edits into one undo step
Placeholder: Show when empty. "Start writing..." or "Add a comment...". Disappears on first keystroke. Not a real label — it's a hint
Autosave: Debounce 800ms after last keystroke. Show "Saving..." → "Saved" pill. Never lose content on navigation
13.20 Comment Threads
Nesting: Max 2–3 levels deep. Beyond that, flatten with "@mention" references. Deep threads become unreadable
Indentation: 16–24px per level. Left border line in muted color to visually connect parent to children. Stop the line at the last child
Collapse: "Show 5 more replies" link. Don't auto-expand deep threads. Collapse long threads with "View earlier replies" at top
Input: Inline reply field below each comment. Auto-focus on "Reply" click. Escape cancels. Submit on ⌘+Enter, not Enter alone (Enter = new line)
Real-time: New comments slide in with a highlight flash (background tint fades over 2s). Don't auto-scroll — show "3 new comments" pill that jumps to them on click
Timestamps: Relative for recent ("2m ago," "3h ago"). Absolute for old ("Mar 4, 2024"). Switch at 7 days
Actions: Edit (inline, with "edited" label), Delete (with undo), Like/React, Reply. Reveal on hover (desktop) or long press (mobile)
Empty state: "No comments yet. Start the conversation." with a prominent reply button
13.21 Activity Feeds / Timelines
Event grouping: Group by day. "Today," "Yesterday," "March 4." Don't repeat the date for every event
Event types: Each type gets an icon and color. "Created" = green plus. "Deleted" = red trash. "Commented" = blue bubble. Consistent across the feed
Actor emphasis: "Sarah" is bold. The action is regular. The object is a link. "Sarah commented on [Project Alpha]"
Timestamps: Right-aligned, muted. Relative for recent, absolute for old. Same rules as comments
Infinite scroll: Load 20 events at a time. Show skeleton while loading. Don't jump the scroll position when new items prepend
Empty state: "No activity yet." Illustration + explanation of what triggers events. First-run onboarding moment
Filtering: Filter by event type, actor, date range. Chips at top. Live count updates. "Showing 12 of 247 events"
13.22 Media Players
Controls: Play/Pause (center, largest), Previous/Next, Volume, Seek bar, Fullscreen. All min 44px targets
Seek bar: Buffered range shown in lighter fill. Hover shows timestamp tooltip. Drag thumb to seek. Click anywhere on track to jump
Keyboard: Space = play/pause. Left/Right = seek 10s. Up/Down = volume. F = fullscreen. M = mute
Buffering: Spinner overlays the video. Don't hide controls during buffering — user might want to cancel
Volume: Slider + mute toggle. Remember last volume across sessions. Mute icon changes: full → half → muted
Fullscreen: Double-tap/click to toggle. Escape exits. On mobile, rotate to landscape. Controls auto-hide after 3s of inactivity, reappear on tap
Accessibility: aria-label on every control. Screen reader announces "Playing, 2:34 of 5:12." Keyboard operable entirely
13.23 Map Components
Controls: Zoom +/− (bottom-right), My Location (above zoom), Compass (top-right, shows only when rotated). All 44px min
Markers: Cluster when zoomed out. Number on cluster shows count. Zoom in → cluster splits into individual markers. Animate the split
Info windows: Tap marker → card slides up from bottom (mobile) or popover appears above marker (desktop). Close on tap outside or X button
Geolocation: Ask permission once. Show "Locating..." spinner. If denied, show manual search fallback. Don't re-ask every visit
Loading: Tile loading shows a light gray grid. Don't show a blank white map. Skeleton tiles with subtle animation
Zoom limits: Min zoom (whole country), max zoom (street level). Don't let users zoom into a void
Accessibility: Provide a list view alternative. Maps are inaccessible to screen readers. "Show as list" toggle nearby
13.24 Pricing Tables
Tiers: 3 is the sweet spot. 2 feels like a trap. 4+ causes decision paralysis (Hick's Law)
Highlight: The recommended tier gets a visual lift — border, badge ("Most Popular"), slight scale, or contrasting CTA. Only one highlighted
Feature comparison: Checkmarks and X marks. Don't use text descriptions in the grid — too dense. Tooltip on hover for feature details
Toggle: Monthly / Yearly switch at top. Show savings badge on yearly ("Save 20%"). Animate the price change (count up/down, 300ms)
CTA hierarchy: Primary tier = filled button. Others = outlined. Don't make all CTAs identical — the eye needs a landing spot
Price formatting: Large number, small period. "$49" big, "/mo" small and muted. Currency symbol slightly smaller than the number
Free tier: If it exists, put it first (left). It's the anchor. The paid tiers justify themselves against free
Mobile: Stack vertically. Highlighted tier first. Horizontal scroll is acceptable but each card should be 80% viewport width so the next one peeks
13.25 Cookie / Consent Banners
Position: Bottom of screen, full-width on mobile, bottom-left card on desktop. Don't block primary content
Parity: "Accept" and "Reject" must be equally prominent. Same size, same weight. Hiding "Reject" behind "Manage preferences" is a dark pattern and illegal in the EU
Preferences: Link opens a modal with category toggles (Essential, Analytics, Marketing). Essential is always on and locked. Others default to off (GDPR) or on (CCPA)
Persistence: Remember the choice. Don't re-show the banner on every visit. Store in a first-party cookie (ironic but necessary)
Dismissal: Accept/Reject dismisses immediately. No "X" button without a choice — that's ambiguous. Did they accept or ignore?
Copy: Plain language. "We use cookies to improve your experience" not "By continuing to use this site, you consent to the deployment of tracking technologies"
13.26 Permission Request UI
Pre-prompt: Before triggering the system dialog, show an in-app explanation. "We need your location to show nearby stores." Button: "Allow" triggers system prompt. "Not now" skips
Timing: Ask at the moment of need, not on first launch. Camera permission when they tap "Take photo." Location when they tap "Find nearby." Context = higher acceptance
System dialog: You get one shot. If denied, the system dialog never shows again. The pre-prompt protects this
Denied state: If permission was denied, show a clear message with a deep link to Settings. "Location is disabled. Enable it in Settings → Privacy → Location"
Re-request: Don't spam. If denied twice, stop asking. Offer the feature with manual input instead (type your city vs GPS)
13.27 Error Boundaries (App-Level)
Full-page crash: When the app throws an unhandled error, show a friendly full-screen UI. Not a white screen. Not a stack trace
Content: Illustration + "Something went wrong" + "Try again" button + "Report this issue" link. Human language, not error codes
Retry: Reloads the failed component, not the whole page if possible. Preserve any unsaved state
Section-level: If a widget fails (chart, feed), show an inline error card in that section. The rest of the page stays functional
Logging: Send the error to your monitoring service automatically. Include user ID, route, and component name. The user shouldn't have to describe what broke
Offline fallback: If the error is a network failure, show the cached version with a "You're offline" banner. Don't show a crash screen for a temporary disconnect
13.28 Loading Overlays
Full-page: Centered spinner + optional message ("Loading your dashboard..."). Backdrop optional (use for initial load, not subsequent). Show after 300ms, not instantly
Section-level: Skeleton or spinner inside the section container. Don't overlay the whole page for one widget loading
Cancel option: If the load takes > 5s, show a "Cancel" button. Users should never be trapped in a loading state
Progressive: Load the shell first (nav, sidebar, header), then fill in content sections independently. Each section has its own loading state. The page feels alive, not frozen
Don't stack overlays: If two sections load simultaneously, each shows its own skeleton. One full-page overlay blocks everything
13.29 Transfer Lists (Dual-List Selection)
Layout: Two panels side by side. Left = available. Right = selected. Arrows between to move items
Search: Search input above each panel. Filters within that panel only
Move actions: "→" moves selected items right. "←" moves back. "≫" moves all. "≪" removes all. Buttons between panels, vertically centered
Selection: Checkbox per item. Shift+click for range. Header checkbox selects all visible (filtered) items
Count: "Showing 12 of 45" above each panel. Updates live on search and transfer
Ordering: Selected panel can be drag-reordered if order matters. Show drag handle on each item
Responsive: Stack vertically on mobile. Available on top, selected on bottom. Arrows become up/down buttons
13.30 Multi-Select Patterns
Checkbox lists: For < 20 items. Show all options with checkboxes. Group by category if needed
Bulk toolbar: When 1+ items selected, a toolbar appears (top of list or bottom of screen on mobile). Shows count + bulk actions: Delete, Move, Export, Deselect All
Select all with scope: "Select all 12 on this page" vs "Select all 247 matching." Offer both. The second one is a link that appears after the first
Shift-click range: Click item 3, shift-click item 8 → items 3–8 selected. Standard desktop expectation
Visual state: Selected rows get a tinted background + checkmark in the first column. The checkmark replaces the avatar/icon, not sits next to it
Persistence across pages: Selection survives pagination. "3 items selected" banner stays visible. Clear selection button always accessible
MODULE 14: MISSING SYSTEMS & PATTERNS
14.1 Onboarding Tours / Walkthroughs
Sequencing: Max 5–7 steps. Each step highlights one element with a spotlight mask (dim everything else)
Spotlight: Cut a hole in the overlay around the target element. 8px padding around the element. Rounded corners match the element
Tooltip position: Auto-position relative to the target. Flip if near edge. Arrow points to the target
Progress: Dots or "Step 2 of 5" at bottom of tooltip. Users need to see the end
Skip: Always visible. "Skip tour" link, not a hidden X. Don't guilt-trip ("Are you sure? You'll miss out!")
Persistence: Track completion per user. Don't re-show on every login. Offer "Show tour again" in help menu
Re-trigger: If the user skips, re-offer once after they complete a related action. Not on every visit
Mobile: Full-screen overlay with bottom-anchored tooltip. Swipe to advance. Don't use tiny tooltips on small screens
14.2 Progressive Disclosure
Principle: Show the minimum needed. Reveal more on demand. Don't overwhelm with all options upfront
Show more/less: Truncate long text at 3 lines. "Show more" link expands with a smooth height animation. "Show less" collapses. Remember the state per item
Advanced options: Group rarely-used settings behind "Advanced" toggle. Default collapsed. If the user changes an advanced setting, keep it expanded on return
Lazy detail loading: Don't fetch detail data until the user expands the section. Show skeleton inline while loading
Wizard pattern: For complex flows, break into steps. Each step reveals only the fields needed for that decision. Don't show step 4's fields on step 1
14.3 Full Authentication Flow
Login → Signup: One screen, two tabs. Or a single form with "Don't have an account? Sign up" link. Don't make users hunt for the signup page
Social login: Show first, above the email form. "Continue with Google" is faster than typing. One tap vs five fields
Magic link: Offer as alternative to password. "Email me a login link." Reduces friction, eliminates password reset
Forgot password: Link below the password field. Flow: Enter email → "Check your inbox" screen → Link opens reset form → New password → Auto-login
2FA: After password, show code input (6 digits, OTP pattern from Module 2). Offer "Use backup code" link. Remember device for 30 days
Error messages: "Incorrect email or password" (don't reveal which one is wrong — security). "Account locked. Try again in 15 minutes" (be specific about the lockout)
Session management: "You're logged in on 3 devices." Allow remote logout. Show device name, location, last active
14.4 Full Checkout Flow
Steps: Cart → Shipping → Payment → Review → Confirmation. Progress bar at top
Cart: Item list with thumbnails, quantity steppers, remove button. Subtotal, shipping estimate, tax, total. "Continue to shipping" CTA
Shipping: Address form with autocomplete (Google Places). Saved addresses for returning users. Shipping method selector with delivery dates and prices
Payment: Card input (Module 2 pattern). Apple Pay / Google Pay above the card form. "Same as shipping" checkbox for billing
Review: Read-only summary of everything. Edit links next to each section (jump back to that step, don't restart)
Confirmation: Order number, estimated delivery, "View order" button. Confetti animation (peak-end rule). Email confirmation sent
Error recovery: Payment fails → stay on payment step, show inline error, preserve all other data. Never restart the flow
Guest vs account: Offer guest checkout first. "Create an account" after purchase on the confirmation page. Don't force signup before checkout (conversion killer)
14.5 Typography System (Complete)
Scale: Use a modular scale (1.25 ratio for UI, 1.618 for editorial). Example: 12, 14, 16, 20, 24, 32, 40, 48
Line height: Body 1.5–1.6. Headings 1.1–1.25. Tighter for large text, looser for small. Never use unitless line-height: 1 on body text
Measure (line length): 45–75 characters per line for body text. ~65 is ideal. Use max-width: 65ch on text containers. Too wide = eye loses its place. Too narrow = too many line breaks
Vertical rhythm: Spacing between elements should be multiples of the base line height. If body line-height is 24px, margins are 24, 48, 72
Font pairing: One serif + one sans-serif, or two weights of one family. Never more than 2 typefaces. Contrast in weight and size, not in style
Responsive type: Use clamp() for fluid scaling. font-size: clamp(16px, 1.5vw, 20px). No breakpoint jumps
Weight hierarchy: Regular (400) for body. Medium (500) for labels. Semibold (600) for subheadings. Bold (700) for headings. Don't use more than 3 weights
14.6 Icon System
Grid: Design on a 24×24 grid. 2px padding (safe zone). Stroke width 1.5–2px. Consistent across all icons
Sizes: 16px (inline with text), 20px (buttons, inputs), 24px (navigation, toolbar), 32px (feature highlights), 48px (empty states). Pick 3–4 and stick to them
Optical alignment: Center icons visually, not mathematically. A play triangle needs to shift right 1px to look centered. Trust your eye over the bounding box
Filled vs outlined: Use one style per context. Outlined for navigation (lighter). Filled for active state or emphasis. Don't mix in the same component
Icon + label spacing: 8px between icon and text. Icon vertically centered with the first line of text, not the whole block
Color: Icons inherit text color by default (currentColor). Override only for status (green check, red warning). Don't use colored icons for decoration
Accessibility: Decorative icons get aria-hidden="true". Functional icons (close, menu) get aria-label. Icon-only buttons need a label for screen readers
14.7 Spacing System (4px/8px Grid)
Base unit: 4px (tight) or 8px (standard). All spacing is a multiple of the base
Scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Skip 20, 28, 36 — too many options cause inconsistency
Intra-component: Padding inside a button, card, or input. Tighter (8–16px)
Inter-component: Gap between separate components. Looser (16–32px)
Section spacing: Between major page sections. Generous (48–96px)
Density modes: Offer compact (4px base), default (8px), comfortable (12px). Let users choose in settings. Stripe and Linear do this
Rule: If you're debating between 14px and 16px, the system already failed. Pick the nearest multiple and move on
14.8 Easing Curves & Motion Choreography
Ease-out (decelerate): Entrances. Objects arrive fast, settle slowly. cubic-bezier(0.16, 1, 0.3, 1). Feels natural — things in the real world decelerate
Ease-in (accelerate): Exits. Objects start slow, leave fast. cubic-bezier(0.7, 0, 0.84, 0). The user's attention is already gone
Ease-in-out: Symmetric transitions. Color changes, opacity fades. cubic-bezier(0.65, 0, 0.35, 1)
Spring: Bouncy, playful. spring(stiffness: 180, damping: 20) for toasts. spring(stiffness: 300, damping: 30) for snappy UI. Avoid for professional/enterprise
Linear: Only for continuous animations (spinners, progress bars). Never for positional movement — it looks robotic
Reduced motion: Respect prefers-reduced-motion: reduce. Replace all motion with instant opacity fades. No sliding, no scaling, no bouncing. This is a medical necessity, not a preference
Choreography: Stagger related elements (50ms per item). Lead with the most important element. Don't animate everything simultaneously — it's visual noise
14.9 Responsive Breakpoint System
Tokens: sm: 640px, md: 768px, lg: 1024px, xl: 1280px, 2xl: 1536px. Name them, don't use raw numbers
Mobile-first: Write base styles for mobile. Add complexity with min-width queries. Don't write desktop styles and override for mobile
Container queries > media queries: Components respond to their container, not the viewport. A sidebar table should collapse to cards at 700px regardless of screen size. Use @container (supported since 2023)
Fluid scaling: Use clamp() for font sizes, padding, and gaps. Smooth transitions between breakpoints, not jumps
Touch vs pointer: Use @media (pointer: coarse) to enlarge targets on touch devices. Don't sniff for "mobile" — a tablet with a mouse is a pointer device
Testing: Test at 320px (smallest phone), 375px (iPhone SE), 768px (tablet), 1024px (laptop), 1440px (desktop). If it works at these five, it works everywhere
14.10 Accessibility System (Comprehensive)
Color contrast: WCAG AA minimum. 4.5:1 for normal text, 3:1 for large text (18px+ bold or 24px+). 3:1 for UI components and icons. Test every color pair, not just text on white
ARIA roles: Use semantic HTML first (<button>, <nav>, <dialog>). Add ARIA only when HTML isn't enough. role="alert" for errors. role="status" for live updates. role="dialog" for modals
Screen reader announcements: Use aria-live="polite" for non-urgent updates (toast, save status). aria-live="assertive" for errors. Don't overuse assertive — it interrupts the user
Focus order: Must follow visual order. Don't use tabindex > 0. Use tabindex="-1" to remove from tab order (but keep focusable programmatically). Use tabindex="0" to add non-interactive elements to tab order (rare)
Touch targets: 44×44px minimum (Apple HIG). 48×48px (Material Design). WCAG 2.2 requires 24×24px minimum with 24px spacing between targets
Reduced motion: @media (prefers-reduced-motion: reduce) → disable all transitions and animations. Replace with instant state changes
Color independence: Never convey information through color alone. Add icons, patterns, or text labels. Error = red + icon + message, not just red border
Language: Set lang attribute on <html>. Screen readers switch pronunciation based on language. Wrong language = garbled speech
Testing: Keyboard-only navigation (unplug your mouse). Screen reader (VoiceOver on Mac, NVDA on Windows). Color blindness simulator. Zoom to 200%
14.11 Offline States (Dedicated)
Detection: Listen to navigator.onLine and online/offline events. Don't rely on a single check — the state changes
Banner: Persistent top banner when offline. "You're offline. Changes will sync when you reconnect." Yellow/amber, not red (it's not an error, it's a state)
Cached content: Show what's available. Gray out what requires network. Don't show a blank screen — the user can still read cached data
Queue indicator: Badge showing pending actions. "3 changes waiting to sync." Click to see the queue
Reconnection: Auto-retry on online event. Show "Reconnecting..." → "Synced" transition. Don't require manual refresh
Conflict resolution: If the same data was edited offline on two devices, show a conflict dialog. "Your version" vs "Server version." Let the user choose or merge
14.12 Infinite Scroll (Dedicated)
Trigger: Sentinel element at the bottom of the list. When it enters the viewport (Intersection Observer), load the next batch
Loading indicator: Spinner or skeleton at the bottom. Don't show a full-page overlay. The existing content stays scrollable
Batch size: 20–50 items per load. Too small = constant loading. Too large = slow initial render
Back-to-top: Show a floating button after scrolling past 2–3 screens. Click → smooth scroll to top. Don't auto-scroll
Footer access: The biggest problem with infinite scroll. Solution: Load footer content in a separate container that appears after the last batch. Or use a "Load more" button for the final batch
URL state: Update the URL with the current page/cursor. Back button restores scroll position. Don't lose the user's place on refresh
Accessibility: Announce "Loading more items" via aria-live. When new items load, announce "20 more items loaded." Screen reader users need to know the list grew
14.13 Virtualization (Dedicated)
When to use: Lists > 100 items. Tables > 50 rows. Any scrollable container where rendering all items causes jank
How it works: Only render items visible in the viewport + an overscan buffer (5–10 items above and below). As the user scrolls, swap items in and out of the DOM
Fixed height: Easiest to virtualize. Every row is the same height. Calculate total height = count × rowHeight. Position visible items with transform: translateY
Dynamic height: Harder. Measure each item after first render. Cache heights. Recalculate on resize. Use a library (TanStack Virtual, react-virtuoso)
Overscan: Render extra items outside the viewport to prevent blank flashes during fast scrolling. 5 items for slow scroll, 15 for fast
Scroll jumping: When items are added/removed, the scroll position can jump. Compensate by adjusting the scroll offset. Libraries handle this
Accessibility: Virtualized lists break screen reader navigation. The screen reader can't see items outside the DOM. Solution: Load all items into a hidden aria-live region, or provide a "Load all" option for assistive technology
14.14 Layout Patterns
App shell: Fixed nav + sidebar + scrollable content area. The shell loads instantly (cached), content fills in. Used by Gmail, Slack, Linear
Holy grail: Header + footer + three columns (left sidebar, main content, right sidebar). CSS Grid: grid-template-areas. Responsive: stack columns on mobile
Dashboard grid: CSS Grid with auto-fit, minmax(300px, 1fr). Cards fill available space. Resize the window → cards reflow. No breakpoint needed
Sidebar + content: Sidebar 240–320px fixed. Content fills the rest. Sidebar collapses to icons on tablet, hidden behind hamburger on mobile
Responsive column collapse: 3 columns → 2 columns → 1 column. Use container queries on the parent, not media queries on the viewport. The layout adapts to available space, not screen size
14.15 Micro-Interaction System
Button press: Scale to 0.97 on :active. 50ms. Release → spring back to 1.0. Feels tactile
Toggle: Knob slides 200ms. Background color crossfades simultaneously. Haptic tick on mobile
Like/favorite: Heart scales to 1.3 → 1.0 with a burst of particles. 400ms total. The burst sells the delight
Bookmark: Icon fills with color from bottom to top (clip-path animation). 250ms
Follow/subscribe: Button text changes "Follow" → "Following" with a crossfade. Width animates to fit new text. Don't let the button jump
Shared timing: All micro-interactions in your app should use the same easing curve and similar durations. Consistency = polish. Pick one spring config and reuse it
14.16 Content Truncation / Read More
Line clamping: CSS display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;. Works in all modern browsers
Gradient fade: Alternative to hard clamp. Overlay a gradient from transparent to background color at the bottom. Softer, but the text is still cut mid-word
Expand animation: "Show more" click → animate max-height from clamped to scrollHeight. Duration 300ms ease-out. "Show less" reverses
State persistence: Remember expanded/collapsed state per item. Don't re-collapse when the user scrolls away and back
Read more link: Place at the end of the last visible line (inline) or below the block (separate line). Inline is more elegant but harder to implement. Separate line is reliable
14.17 Scroll-Triggered Animations
Reveal on scroll: Elements fade in + slide up 20px as they enter the viewport. Use Intersection Observer. Threshold 0.1 (10% visible triggers animation)
Stagger: Multiple elements in a row stagger by 50–100ms. First element leads, last follows. Creates a wave effect
Parallax: Background moves slower than foreground. Subtle only — 0.3–0.5× scroll speed. More than that causes motion sickness
Sticky sections: Section header sticks to top while content scrolls underneath. Use position: sticky; top: 0. Offset by app bar height
Reduced motion: Disable all scroll animations when prefers-reduced-motion: reduce. Show content immediately, no animation
Performance: Use transform and opacity only. Don't animate top, left, width, or height on scroll — it triggers layout recalculations 60 times per second
14.18 Skeleton Screen Anatomy
Shape matching: Skeleton should match the final layout. Card skeleton = image rectangle + title line + two body lines. Don't use generic blocks
Shimmer direction: Left-to-right gradient sweep. 1.5s duration. Linear gradient: transparent → white at 50% → transparent. Matches reading direction
Pulse vs shimmer: Pulse (opacity fade) for simple layouts. Shimmer (gradient sweep) for complex layouts with mixed shapes. Don't mix both in the same screen
Content-aware: Image placeholder = gray rectangle with aspect ratio matching the real image. Text placeholder = lines at 80% width (last line 60%). Avatar = circle
Transition: Skeleton fades out (200ms) as real content fades in. Don't snap-replace — the jump is jarring. Crossfade if possible
Don't overuse: Skeleton for known shapes > 300ms. Spinner for unknown duration. Nothing for < 300ms. Skeleton on every screen feels like the app is always loading
MODULE 15: MISSING UX PSYCHOLOGY
15.1 Hick's Law
Principle: Decision time increases logarithmically with the number of choices. More options = slower decisions
Apply to nav: 3–5 items max. Beyond 5, group into categories. Don't show 12 top-level links
Apply to filters: Show 5 filter chips. Hide the rest behind "More filters." Don't show 20 chips in a row
Apply to settings: Group by task. Collapse advanced. Don't show 40 toggles in one list
Apply to CTAs: One primary CTA per screen. Two at most. Three competing buttons = the user picks none
Exception: Expert users prefer density. Power users of Figma or VS Code want all options visible. Hick's Law applies to new and casual users
15.2 Fitts's Law
Principle: Time to reach a target depends on its distance and size. Bigger + closer = faster
Apply to buttons: Primary CTA should be large and near the user's thumb (bottom of screen on mobile, right side on desktop)
Apply to menus: Context menus appear at the cursor (zero distance). Dock menus at screen edges (infinite target — the cursor stops at the edge, no overshoot)
Apply to mobile: Thumb zone = bottom 40% of screen. Place primary actions there. Top corners are the hardest to reach
Apply to click targets: 44px minimum. A 20px icon inside a 44px hit area satisfies Fitts's Law without looking bulky
Corner targets: Screen corners are the easiest targets on desktop (the cursor can't overshoot). Put close buttons, scroll-to-top, and FABs in corners
15.3 Gestalt Principles
Proximity: Elements close together are perceived as related. Group related form fields with tighter spacing. Separate unrelated groups with more space. Proximity > borders for grouping
Similarity: Elements that look alike are perceived as related. Use consistent color, shape, and size for similar actions. Different styling = different function
Closure: The brain fills in gaps. A circle made of dots is still read as a circle. Use this for loading spinners, progress rings, and partial reveals
Continuity: The eye follows smooth paths. Align elements along a line or curve. Misaligned elements break the flow and feel "off"
Figure-ground: The brain separates foreground from background. Use contrast, blur, and elevation to establish layers. Modals float above dimmed content. Cards float above the page
Common fate: Elements moving together are perceived as related. Staggered list animations group items. A modal and its backdrop move together
15.4 Von Restorff Effect
Principle: The item that stands out is the one remembered. The odd one out wins attention
Apply to CTAs: The primary button should be the only filled button on the screen. Everything else is outlined or text. The contrast draws the eye
Apply to pricing: The recommended tier gets a different color, a badge, and a slight scale increase. It's the Von Restorff item in the pricing table
Apply to alerts: Error messages are red in a sea of gray. The color contrast makes them impossible to miss
Apply to onboarding: The "next step" button pulses or glows while everything else is static. The motion makes it the focal point
Warning: If everything stands out, nothing does. Use the effect sparingly. One Von Restorff item per screen
15.5 Anchoring Bias
Principle: The first number a user sees sets their expectation. All subsequent numbers are judged relative to the anchor
Apply to pricing: Show the highest tier first (or crossed-out original price). "$99" anchors the user. "$49" feels like a deal. Reverse the order and "$49" feels expensive
Apply to stats: "Join 10,000+ users" anchors the perception of popularity. "Join 12 users" does the opposite. The first number frames everything
Apply to progress: "80% complete" anchors the user to finishing. "20% remaining" anchors to what's left. Same data, different motivation
Apply to forms: Show the estimated time first. "Takes 2 minutes" anchors patience. Without it, every second feels long
15.6 Loss Aversion
Principle: Losing something feels 2× more painful than gaining the equivalent. People fight harder to keep what they have than to get something new
Apply to trials: "Your trial ends in 3 days" is more motivating than "Upgrade to get more features." The loss of access drives action
Apply to cart abandonment: "Your cart will expire in 1 hour" triggers loss aversion. The items feel like they're being taken away
Apply to onboarding: "You've already set up 4 of 5 steps. Don't lose your progress." The sunk cost motivates completion (Zeigarnik + loss aversion)
Apply to deletions: "This will permanently delete 12 files" makes the loss concrete. Don't say "Remove" — say what's being lost
Ethical note: Don't manufacture fake losses. "Only 2 left!" when there are 2,000 is a dark pattern. Use loss aversion for real stakes
15.7 Social Proof Patterns
User counts: "Trusted by 10,000+ teams." Place near the CTA. The number reduces perceived risk
Testimonials: Real name, real photo, real company. Generic quotes ("Great product! — John") are worse than no testimonial. Specificity = credibility
Logo walls: "Used by" + recognizable logos. 6–12 logos, grayscale for consistency. Place above the fold on landing pages
Activity indicators: "Sarah just signed up" toast. "12 people are viewing this right now." Real-time social proof creates urgency
Ratings: Star rating + count. "4.8 ★ (2,341 reviews)" is more convincing than "4.8 ★" alone. The count proves the rating isn't from 3 friends
Placement: Social proof belongs near decision points — pricing page, signup form, checkout. Not on the about page where nobody is deciding
15.8 Cognitive Load Theory
Intrinsic load: The inherent difficulty of the task. Filing taxes is hard. You can't reduce this, but you can break it into steps
Extraneous load: The unnecessary difficulty added by bad design. A confusing form, unclear labels, hidden navigation. This is what you eliminate
Germane load: The mental effort spent building understanding. Good onboarding, clear explanations, progressive disclosure. This is what you invest in
Apply to forms: One question per screen for complex flows. Chunk related fields. Don't show 12 fields at once (scroll fatigue)
Apply to dashboards: One primary metric, three secondary. Don't show 16 numbers of equal weight. Hierarchy reduces the cognitive load of parsing
Apply to navigation: 3–5 top-level items. Group the rest. Don't make the user scan 12 links to find what they need
Apply to error messages: Name the problem and the fix. "That email is taken. Try logging in instead." Don't make the user figure out what "Error 409" means
15.9 Mental Models
Principle: Users expect your app to work like apps they already know. Convention beats innovation for common patterns
Shopping cart: Top-right icon. Click → list of items. Remove button on each item. Quantity stepper. Subtotal at bottom. Don't reinvent this
Search: Magnifying glass icon. Top of page. Click → input field. Results below. Don't put search in the footer
Settings: Gear icon. Bottom of nav on mobile, top-right on desktop. Grouped by category. Don't scatter settings across the app
Back button: Top-left. Returns to the previous screen. Don't make it go to the home page (that's the home button)
When to break convention: Only when the new pattern is measurably better AND you can onboard users to it. Swipe-to-delete was novel once. Now it's expected. Innovation without onboarding = confusion
15.10 Affordances & Signifiers
Affordance: What an object can do. A button can be clicked. A slider can be dragged. A text field can be typed in
Signifier: What signals the affordance. A button looks raised. A slider has a track and thumb. A text field has a border and blinking cursor
Problem: When signifiers are missing, users don't know what's interactive. A flat text link with no underline looks like body text. A button with no border looks like a label
Apply to buttons: Filled background = clickable. Hover state = confirms interactivity. Cursor pointer = desktop signifier. Don't make buttons look like text
Apply to drag handles: Six dots (⠿) or three lines (≡) signal "grab me." Without the handle, users don't know the item is draggable
Apply to inputs: Border + placeholder + label = "type here." A borderless text area looks like static text. Add at least a bottom border
Apply to links: Underline is the strongest signifier. Color alone is weak (colorblind users). Hover underline is acceptable for navigation, not for inline text links
MODULE 16: INTEGRATION — HOW TO USE THIS SKILL
16.1 Before Building Any Component
Find the component in Modules 2–3 or 13
Read every rule listed
Check the interaction patterns in Module 4 or 13
Apply the psychology principles from Module 6 or 15 that are relevant
Verify accessibility rules from Module 8 or 14.10
Test the timing against Module 1.3
16.2 Before Designing Any Screen
Choose the layout pattern (Module 14.14)
Apply the spacing system (Module 1.1 + 14.7)
Apply the typography system (Module 1.2 + 14.5)
Check the color system (Module 1.4)
Verify the navigation pattern (Module 3.1)
Apply Gestalt principles (Module 15.3) for visual grouping
Check Hick's Law (Module 15.1) — are there too many choices?
16.3 Before Shipping Any Feature
Map all states: Default, Loading, Empty, Error, Success, Offline, Partial (Module 2.2 + 2.3 + 5.1 + 14.11)
Verify keyboard navigation (Module 8.2)
Verify screen reader announcements (Module 14.10)
Check animation timing (Module 1.3 + 14.8)
Check reduced motion (Module 14.8)
Test on mobile (Module 9)
Apply peak-end rule (Module 6.3) — how does the flow end?
Check for AI-generated tells (Module 11)
