# Kho Nhịp

Standalone operational inventory UI for Vietnamese warehouse staff. Open `index.html` directly or serve this directory with a static HTTP server. No build, runtime dependencies, network requests, or installed fonts are required.

## Scope and product truth

The screen supports scanning stock, prioritizing items below their minimum, filtering by category/status, searching by name or SKU, and inspecting one product in a modal. Eight fixed, explicitly labeled demonstration records contain long Vietnamese names, a zero-stock item, low inventory, and a four-digit quantity. Summary figures describe the entire fixture set and do not change with filtering. Quantities use item-specific units and are never aggregated across unlike units. The second summary counts SKUs meeting their minimum stock level. “Cần bổ sung” is minimum minus current stock, floored at zero. Open purchase orders and reserved stock are excluded and disclosed.

Acceptance: default displays eight items; shortage filter displays four (including zero); search `DG-042` yields one; searching without Vietnamese accents works; unknown input yields a recoverable empty state; reset clears all controls and focuses search; selecting a product opens matching details; Escape closes the dialog and native browser behavior restores trigger focus. No stock mutation, ordering, persistent storage, scanning-device integration, or backend is claimed.

## Implemented visual direction

A full-width operations table puts product identity on the left and aligns quantities on the right. I considered a grid of product cards, but chose table alignment for cross-item quantity comparison and lower repetitive reading cost. This tradeoff is a design hypothesis, not a user-study result. Mobile converts rows into compact, labeled records so long names remain intact without requiring sideways navigation.

Typography uses the installed system family Segoe UI with Arial and sans-serif fallbacks. System font delivery avoids a network dependency and does not redistribute font files. Vietnamese labels and stacked diacritics are retained in fixtures; actual fallback rendering still requires browser inspection. Heading 32/40, weight 700; section heading 19/27, weight 700; product label 14/21, weight 600; body 15/22.5; metadata 11/16.5; quantity 17/25.5 and summary number 34/44, weight 650. Numeric roles use tabular numerals and Vietnamese thousands formatting.

Canvas `#f4f5f2`, white surfaces, ink `#202d29`, muted `#62716a`, border `#dce2db`. These pale surfaces occupy almost the entire screen for sustained reading. Forest `#255443` identifies actions and adequate stock on `#e8eee8`. Amber `#855000` on `#fff1d2` highlights the shortage summary and shortage badges; red `#a73229` on `#fcebe7` marks zero stock. Symbols and text reinforce each status. Blue `#1767a1` focus rings remain distinct from status and action colors. Roles are CSS variables; selected/hover surfaces use low-emphasis pale fills. Contrast review in actual rendering remains pending.

Desktop: bounded 1480px page, 4.5% side gutters, header, page title, three summary columns, filterable inventory table. At 1000px, metadata tightens and summary units move below values. At 680px, summaries become two columns plus a wide priority block, search takes the full row, filters sit in two columns, and each table record becomes a name/location heading with status and three labeled quantities. At narrow widths, no content is intentionally truncated.

## States and accessibility

Native labeled search and selects; semantic table headers; real product buttons; skip link; visible focus rings; polite live result count; native modal dialog with accessible title, close controls, Escape and focus containment. Empty state includes explanatory copy and a reset action. The static fixture is available immediately, so there is no artificial loading or network-error state. No animation is used. Default body text relies on zoom rather than fixed container heights. At mobile, CSS-generated numeric labels supplement the retained table structure; screen-reader behavior should be inspected before production.

## Verification and limits

- **Passed, source-only:** `node --check app.js` verifies JavaScript syntax.
- **Passed, source-only:** fixture audit confirms 8 records, 4 sufficient SKUs, 4 shortages, 1 zero-stock item; accent-insensitive normalization handles uppercase Đ and stacked Vietnamese diacritics.
- **Not run by implementation agent:** desktop/mobile rendering, keyboard focus cycle, actual click flows, browser console, zoom and screen reader checks. Parent evaluator will run centralized browser checks to avoid shared browser conflicts.
- Implemented against fixture data only; no production behavior or operational suitability has been verified with warehouse staff.

Suggested central check: at 1440×1000 inspect numeric alignment and long labels; filter shortages; search `thung carton`; open details and press Escape; search an absent SKU and reset; at 390×844 check record labels, long names, dialog containment and absence of page-wide overflow. At 200% zoom check filters and dialog scrolling.
