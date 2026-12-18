# What Hostinger does, why, and how HosterDaddy now uses it

Studied: hostinger.com/in home, /web-hosting, /vps-hosting and /applications/uptime-kuma (Dec 2026), in light and dark.
Rule for this rebuild: borrow Hostinger's **layout patterns** only when HosterDaddy has the matching service and data.
Every word, price, rating and number on the site still comes from hosterdaddy.com.

## Page anatomy (why each element sits where it does)

| Order | Hostinger element | Why it is there | HosterDaddy version (real data only) |
|---|---|---|---|
| 0 | Thin offer line above the nav | One promise everyone sees, without stealing hero space | `Upto 50% Off on all` · `Free Domain with Pro & Pro+ plans` + sales phone & email |
| 1 | White 72px nav: Pricing, Products▾, Solutions▾, Resources▾, login on the right | Few top-level choices; the catalogue lives in one big menu | Products▾ · Domains · Offers (ON SALE) · Company▾ · Support▾, then currency, light/dark, Login |
| 1a | Mega menu: category rail → item grid (title + one line + badge) → one promo card | The rail sorts a big catalogue; one-line descriptions let people choose without opening pages; promo card sells while you browse | Rail: Hosting / Servers & VPS / Domains / VPN & Security / Voice & Games. Descriptions are each product page's own headline. Badges from the live menu (50% OFF, NEW!, Coming Soon!). Items commented out on the live site (Cloud Hosting, Managed AWS…) stay out |
| 2 | Hero: badge, H1, 3 ticks, "Starting at ₹…/mo", one main button, money-back line | Answers "what, for how much, is it safe" above the fold | Each page's own badge, H1, ticks, price and buttons |
| 3 | Trustpilot strip right under the hero | Proof sits next to the first buying decision | "Highest Rated Web Hosting Company" + HosterDaddy's six published ratings (Google 4.4, Trustpilot 3.3, HostSearch 3.4, HostAdvice 9.2, Searchen 4.3, HostReview 4.1) |
| 4 | Sticky pill bar of in-page links (Pricing · Build · Performance · Security · FAQ) | Long pages stay navigable; the bar follows your scroll | Built from the sections each page actually has: Plans · Compare · Add-ons · Features · Data Centers · Reviews · FAQ |
| 5 | Plans heading + three reassurance ticks + period selector | Removes risk right before the price | "30-Day Money-Back Guarantee · 24/7 Priority Support · Free SSL with all plans" (HosterDaddy hero copy) + the billing-cycle control |
| 6 | Plan card: name + "% off" pill → strike → big price → **button directly under the price** → fine print → features | The eye goes price → action, and the details come after the decision | Same order. "Save 50%" moved into the pill; "3 Years at" sits under the button |
| 6a | Recommended plan is a filled dark card | One clear default; contrast does the selling | "Most popular" card in HosterDaddy navy with an amber label |
| 7 | Feature proof, security, infrastructure, then testimonials | Explain why it is worth it before asking again | HosterDaddy's existing feature, priority, network-map and review sections |
| 8 | FAQ near the end, final CTA band, footer | Late objections answered, one last chance to convert | Same order |
| Mobile | Sticky "starting at" bar | The price and button are always one tap away | Appears after the hero, hides over the plans; shows the first plan's price in the chosen currency |

Home page order is now: hero → rating bar + section bar → product chooser → plans → compare → "You're Our Priority" →
migration → data-center map → reviews → ratings → awards → partners → domains → head-to-head → FAQ → long-form tabs →
final CTA → support. Nothing was removed except a second, duplicate call band (the phone number now lives in the top bar).

## Light and dark

Hostinger has **no real dark theme**. The page ignores the system dark setting, and its hidden `mode-dark` class touches only about 13 rules.
It uses dark **per section** instead: the purple home hero, the filled "recommended" card, the dark "Apps & Infrastructure" card.
Dark marks the one thing it wants you to notice.

HosterDaddy now does both:
- **The section rhythm:** navy home hero, navy recommended plan, navy "priority" and map sections, with light sections between.
- **A real light/dark switch** (moon/sun in the nav). It follows the system setting until the visitor chooses, then remembers the choice.
  In dark mode the logo becomes HosterDaddy's own white logo, and logos and PNG rating badges sit on white chips so they stay readable.

## Visual system

- **Palette (from hosterdaddy.com's main-style.css):**
  - Brand blue `#408DE4`.
  - Navy `#0A336B` / `#05244E`.
  - Sale red `#FF4546`, used for discount pills and ON SALE tags.
  - Amber `#FBA529`, used for "Most popular", stars and the offer line.
  - Light background `#F1F6F9`.
  - Buttons use a deeper `#2A72C6`, because white text on `#408DE4` is only about 3.4:1.
- **Type (Hostinger's system):** DM Sans throughout.
  - Large headings at medium weight (Hostinger uses 72/56px at weight 400; here 500 for a little more presence).
  - Body 16/24; nav 15px.
- **Buttons:** 48px tall with 14px corner radius, semibold. Small buttons are 40px with 12px radius. Rounded rectangles, not pills, as on Hostinger.
- **Sections:** tinted and dark sections are inset blocks with 32px corners (24px on phones), like Hostinger's rounded panels.
- **Currency:** defaults to ₹ INR for new visitors, as hosterdaddy.com does. Cart links default to `currency=3`. The other five currencies are still one click away, including in the mobile menu.

## Checked

- **Contrast:** every text element on 32 pages was measured against its real background in both themes. Nothing is under 3:1.
- **Phone width:** no sideways scrolling on any of the 36 pages at 390px, in either theme.
- **Mega menu:** hover, click and keyboard all work.
- **Sticky bars:** the section bar follows your scroll, and the mobile price bar appears only between the hero and the plans.
- **Currency:** INR is the default, switching to USD and back works, and cart links follow the chosen currency.
