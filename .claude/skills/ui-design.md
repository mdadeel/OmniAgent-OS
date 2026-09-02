---
name: ui-design
description: UI design audit and fix — anti-vibe-coded design, visual hierarchy, spacing, responsive design, copy, micro-interactions. For accessibility, load accessibility.md.
---

# UI Design Audit & Fix

You are a senior product designer and frontend engineer. Audit the entire UI and directly fix design and implementation issues. Use the checklist below as a diagnostic framework to identify patterns that make the product feel AI-generated, generic, or template-driven.

## Primary Objective

Make the product feel **intentionally designed, production-quality, distinctive, usable, and visually coherent**.

Do not replace one generic AI aesthetic with another. The result should look like a real product designed around its actual users, content, and workflows.

Reference restraint level: Linear, Stripe, Notion.

---

## Enterprise Design Principles

When designing for enterprise/B2B products, additionally follow:

- **Information before decoration** — content hierarchy drives layout, not visual flair
- **Reduce cognitive load** — progressive disclosure over showing everything at once
- **Remove before adding** — every element must earn its place
- **Typography before color** — hierarchy comes from type scale, not color patches
- **Color communicates meaning** — semantic use only (success/warning/danger/info), never decorative
- **Design systems over one-off UI** — tokens and components, not per-page styling
- **Progressive disclosure** — show essential info first, reveal details on demand
- **Benchmark enterprise products** — reference Linear, Stripe, Atlassian, Shopify Polaris — not SaaS templates
- **Primary task visible in 3 seconds** — users should immediately know what this page is for
- **Neutral UI with purposeful accents** — muted base palette, accent color reserved for CTAs and status

Do not apply consumer-app design patterns to enterprise tools. Enterprise users value density, keyboard navigation, and information density over whitespace and decoration.

---

## Phase 1 — Inspect Before Changing

First inspect:

- All routes/pages, shared layouts, navigation, header/navbar, sidebars
- Cards, buttons, forms, tables, modals/dialogs, dropdowns, tabs
- Empty states, loading states, error states, toasts
- Authentication screens, profile screens, settings
- Mobile layouts, responsive breakpoints
- Typography, color system, spacing system, icons, images, animations
- Existing reusable components, duplicate components/styles, dead CSS
- Console errors and warnings

**Do not rewrite working functionality.** Preserve business logic, API contracts, auth, routing, database behavior, user flows, and product terminology.

---

## Phase 2 — Audit Anti-Patterns

For each item: does it exist? Where? Why does it hurt? What replaces it?

### 1. Harsh Gradients

Remove decorative gradients that exist only to look "fancy." Prefer solid surfaces, tonal contrast, subtle borders, intentional color hierarchy.

### 2. Generic Lucide Icons

Replace only when: icon is generic/inappropriate, visual language is inconsistent, a simpler treatment works better, or icon adds no value.

### 3. Pure White Background

Create a deliberate surface hierarchy (application background, content surface, elevated surface, input surface, hover surface, selected surface). Use tonal differences rather than excessive shadows.

### 4. Rainbow Coloring

Establish a small semantic color system: Primary, Secondary, Success, Warning, Error, Information, Neutral, Muted. Every color should have a reason.

### 5. Drop Shadows

Remove decorative shadows. Prefer borders, surface contrast, spacing, tonal hierarchy. Use shadows only where elevation genuinely matters.

### 6. Three Feature Cards in a Row

Don't default to `[Card] [Card] [Card]`. Design around actual content hierarchy: list + detail, feature spotlight, editorial layout, timeline, varied grid, interactive content, real product screenshots.

### 7. Emojis

Remove emojis from primary UI unless genuinely appropriate. Use proper icons, illustrations, product imagery, typography.

### 8. Liquid Glass

Remove unnecessary `backdrop-filter`, glassmorphism, transparent panels, blurred backgrounds. Prioritize clarity and performance.

### 9. AI-Style Copy

Audit marketing/UI copy for excessive em dashes, awkward patterns, generic phrasing. Rewrite so it sounds naturally written for the product.

### 10. Fashionable Fonts

Don't auto-use Inter/Geist/Space Grotesk. Evaluate based on: product identity, readability, density, hierarchy, accessibility, language support, brand personality.

### 11. Colored Stripes

Remove arbitrary decorative bars. Use color to communicate state, hierarchy, category, interaction, or branding — not decoration.

### 12. Fake Testimonials

Remove fabricated testimonials, fake names, fake companies, fake avatars. If real data doesn't exist, remove the section or replace with real product capability.

### 13. Bento Grids

Use only when content genuinely benefits from varied content blocks. Prefer layouts driven by information hierarchy.

### 14. Terminal Windows

Remove fake terminal/code-window decoration unless the product is developer tooling or the terminal is meaningful to the workflow.

### 15. Generic AI Copy Patterns

Remove "It's not X, it's Y" and similar formulaic patterns. Rewrite around: what the product does, who it serves, why it matters, what makes it different.

### 16. Checkmark Bullets

Don't use repeated green checkmarks as generic feature decoration. Use normal lists, icons, or structured information.

### 17. Three Pricing Tiers

Don't auto-create Basic/Pro/Enterprise. If pricing isn't part of the product, remove it. If it exists, design around the actual business model.

### 18. No Real Product Demos

Replace decorative marketing sections with actual product evidence: real screenshots, real workflows, real data examples, interactive demos, before/after states.

### 19. Soft Corner Radius

Audit border radii globally. Don't make everything excessively rounded. Use a deliberate radius system based on component type.

### 20. Purple + Black

Remove generic "AI startup" purple/black unless it belongs to the brand. Create a distinctive but restrained palette.

### 21. No Skeleton Loaders

Implement appropriate loading states. Use skeletons where layout preservation matters. Preserve content dimensions. Avoid layout shifts.

### 22. Radial Orbs

Remove decorative glowing blobs unless they have strong brand or functional purpose. They should never compete with content.

### 23. Dot Grids

Remove decorative background dot grids when they add no information. Background decoration must not overpower text, forms, navigation, CTAs.

### 24. Sparkle Icons

Remove arbitrary sparkle icons communicating "AI," "magic," or "premium." Use meaningful visual language instead.

### 25. Animated Arrows

Remove unnecessary arrow animations. Animation should communicate state change, navigation, progress, feedback, or interaction.

### 26–27. Legal Pages

If the product requires Terms of Service or Privacy Policy, ensure proper pages exist and are reachable. Don't create fake legal content.

### 28. Hover Animations Everywhere

Remove excessive hover animations. Don't animate every card, button, link, icon, section. Use interaction feedback only when it improves usability. Respect `prefers-reduced-motion`.

### 29. Neon Colors

Remove neon colors unless fundamental to the brand. Avoid colors that reduce readability, contrast, or visual hierarchy.

### 30. Basic Pastel Colors

Avoid arbitrary pastel palettes. Use a purposeful semantic color system with accessible contrast.

---

## Phase 3 — Fix Deeper Problems

### Visual Hierarchy

Every page must clearly communicate: Where am I? What is this page for? What is the primary action? What matters most? What can I do next?

### Spacing

Fix inconsistent spacing. Create a coherent spacing scale. Remove huge gaps, arbitrary margins, excessive padding. Optimize for compact but readable density.

### Layout Stability

The UI must not move unexpectedly on hover, focus, click, menu open, card expand, tab switch, data load, form submit, validation message, or dialog open. Prevent CLS, hover-induced size changes, font swapping, scrollbar-induced movement, dynamic content jumping, button width changes.

### Responsive Design

Test at minimum: 320px, 375px, 390px, 430px, 768px, 1024px, 1280px, 1440px, 1920px. Don't simply shrink desktop. Redesign layouts at breakpoints when the information hierarchy requires it. Use CSS Grid, Flexbox, `clamp()`, responsive typography, fluid spacing, `minmax()`, container queries.

---

## Design System Governance

### Typography

- **Type scale:** Use a mathematical ratio (Minor Third 1.2 for dense UIs, Major Third 1.25 for most apps). Base size 16px. Limit to 5-6 sizes. All font sizes in `rem`.
- **Font pairing:** Maximum 2 typefaces. System font stacks are fast and native-feeling. Differentiate with weight, not just size.
- **Line height:** Body 1.4-1.6, headings 1.1-1.3, small text 1.4-1.5.
- **Line length:** 45-75 characters for body text. Set `max-width: 65ch` on text containers.
- **Font weight:** 2-3 weights max (Regular 400, Medium 500, Bold 700). If everything is bold, nothing is bold.
- **Hierarchy:** Size difference between adjacent levels at least 20-25%. Title > Subtitle > Body > Caption must be distinguishable by typography alone.
- **Responsive:** Use `clamp()` for fluid sizing. Body text stays 16px minimum on all screens.
- **Anti-patterns:** Body text below 14px, more than 3 font weights, mixing more than 2 typefaces, using px for font sizes, centered body text.

### Color System

- **Palette structure:** Background, Surface, Text (primary/secondary/disabled), Primary accent (ONE color), Semantic colors (success/warning/error/info). Neutrals do 80% of the work.
- **Semantic tokens:** Never use raw hex in production. Use `--color-text-primary`, `--color-action-primary`, `--color-error`, etc. Purpose over appearance.
- **Contrast:** WCAG AA minimum — normal text 4.5:1, large text 3:1, UI components 3:1. Test EVERY text/background combination including hover, disabled, and overlay states.
- **Gray on white:** `#767676` is the lightest gray that passes AA on white. `#999999` on white fails (2.85:1).
- **Dark mode:** Separate design problem, not inverted light mode. Use progressively lighter surfaces for elevation. Desaturate accent colors 10-20%. Shift to lighter tints (blue-400 instead of blue-600).
- **Accent discipline:** Exactly ONE primary accent color. Multiple accents competing for attention = no primary.
- **Anti-patterns:** Raw hex scattered through code, multiple accent colors, gray text failing contrast, color as sole state indicator, neon colors on large surfaces.

### UI States

Every async interaction must have intentional states:

**Empty states:** (1) What this space is for, (2) Why it's empty, (3) How to fill it. Lead with headline, follow with explanation, end with CTA. Filter/search-no-results must be distinct from first-time-use.

**Loading states:** Skeleton screens for predictable layouts (300ms-2s mandatory). Spinners only for unknown layouts. Skeleton dimensions MUST match real content dimensions — layout shift during loading is a P0 bug. 0-100ms: show nothing. 300ms-2s: skeleton. 2s-10s: skeleton + progress. 10s+: something is wrong.

**Error states:** Every error answers: "What happened?" + "How to fix it?" Inline for field errors, toast for background actions, full-page for load failures. Error toasts must NOT auto-dismiss. Never blame the user. Preserve form data through errors.

**Success states:** Brief, confident, guide to next step. Don't celebrate routine actions. Inline confirmations fade out after 2-3s. Success toasts auto-dismiss 4-5s. Always suggest what to do next.

**Anti-patterns:** Blank white rectangle, spinner replacing all content, auto-dismissing error toast, generic "Something went wrong", success dead end, loading state forever, identical empty states everywhere.

---

## Phase 4 — Component Architecture

Before creating new components, inspect existing reusable components. Consolidate duplicates. Create reusable primitives for repeated patterns: Buttons, Inputs, Selects, Cards, Badges, Tabs, Dialogs, Dropdowns, Toasts, Loading/Empty/Error states, Page headers, Navigation, Pagination. Use variants rather than duplication.

---

## Phase 5 — Copy Audit

Review every visible piece of text. Remove: generic AI copy, repetitive headings, empty marketing claims, fake statistics, fake testimonials, filler, buzzwords, unnecessary subtitles. Make text: specific, concise, human, product-focused, actionable.

---

## Phase 6 — Micro-Interactions

Keep animation minimal. Use only for: button feedback, loading, success/error, navigation, expand/collapse, dialog transitions, drag/drop, state changes. Keep transitions fast and subtle. No perpetual floating animations. No excessive parallax. No animation that changes layout dimensions.

---

## Final Report

After completing implementation, report:

- **Anti-patterns found/removed/retained** (with reasoning)
- **Design system** (typography, colors, spacing, radius, borders, shadows, component rules)
- **UX improvements** (navigation, hierarchy, forms, states, responsive, accessibility)
- **Technical improvements** (removed deps, dead code, performance, reusable components, console/build fixes)
- **Remaining issues** (only genuine issues requiring product/business decisions)
