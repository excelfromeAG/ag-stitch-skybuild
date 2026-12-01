# SkybuildUK Master Design System (NRG Inspired)

## Global Theme
- **Color Mode**: Dark
- **Background**: Premium Deep Black (`#0a0a0a`)
- **Primary Accent**: Electric Cyan (`#00f0ff`) for tech-forward highlights.
- **Secondary Accent**: Slate Gray (`#1a1a1a`) for panels and cards.
- **Glassmorphism**: High blur filters (`backdrop-blur-md`) on sticky navs and floating panels with 10% opacity white borders.

## Typography
- **Headline Font**: Inter or Space Grotesk (Extra Bold, Uppercase for Heroes).
- **Body Font**: Inter (Regular/Medium).

## Structural Layout (Strict Guidelines)
1. **Navigation (Sticky Top)**
   - Fixed header with glassmorphism background.
   - Left: SkybuildUK Logo.
   - Right: "SERVICES", "VISUALIZATION", "OUR TEAM", "GET STARTED" (Solid button).

2. **Hero Section (Full Screen)**
   - Split Layout: Left side contains heavy, large H1 text (e.g., "ENGINEERING THE DIGITAL SKYLINE").
   - Right side contains a massive graphic/image offset, slightly bleeding off-screen or contained in an organic shape.
   - Background: Dark gradient fading into the image.

3. **Feature Bento Grid**
   - Beneath the hero, a 2-column or 3-column asymmetrical "bento box" grid.
   - Cards have `#1a1a1a` backgrounds with subtle glow effects on hover.
   - Use large numbers and bold typography in each card.

4. **Team/Expertise Section**
   - Horizontal scrolling or split panel showing "Drone & Construction Expertise" (Saul Fitzpatrick) and "Unreal Engine Visualization" (Ben Hiron-Grimes).

5. **Strict Constraint Lock**
   - Elements must not center-align like a basic template. Use CSS grid / flexbox for strict left-alignment and wide 12-column spanning.
