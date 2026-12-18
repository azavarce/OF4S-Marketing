# OF4S Blog Post — Polish: bold, links, tags, title, SEO & GEO

Do this pass after the prose and photos are settled, before the post goes
live. Match the published project posts. When in doubt, look at two or three of
them in Odoo (`blog_post` where `blog_id=4 AND is_published`) and do what they do.

---

## Bold

Bold is used lightly, for scanning, the same way on every post:

- **The start of each "We focused on" bullet** in Discovery: the short lead
  phrase, not the whole line. "**Workstations that keep each team together**,
  with a manager close by."
- **The space names** in the "What we helped design & furnish" list (they are
  also the links, see below).
- **One or two key phrases** in the design paragraph, usually the 3D plan and
  "before anything was ordered".
- **One key fact** in the installation paragraph (the finish date, "on
  schedule", phased delivery…).

Nothing else: no bold in headings, captions, the intro or the final results.
Show her the proposed bold spots in a short list before applying.

## Links

Link each space in the "What we helped design & furnish" list to its OF4S
category page, bold and underlined:

```html
<li><a href="/cubicles"><u><strong>Cubicles</strong></u></a> – Groups of four workstations…</li>
```

| Space | Link |
|---|---|
| Cubicles / workstations | `/cubicles` |
| Private offices | `/private-offices` |
| Conference room / boardroom | `/conference-rooms` |
| Huddle room / collaborative space | `/collaborative-spaces` |
| Lounge | `/lounge-area` |
| Break room | `/breakrooms` |
| 3D planning (in the design paragraph, optional) | `/3d-office-space-planning` |

Only link pages you've confirmed exist. If a space has no matching page, leave
it as bold text and mention it to her.

## Tags

Every project post carries the same three kinds of tag (`tag_ids` on
`blog.post`):

1. **Furniture partner(s)**: AIS, Narbutas, CorpDesign, OfficeSource…
2. **The designer / salesperson**: Tommy, Andres Zavarce, Maria Contreras,
   Katherine Garcia…
3. **The industry**: Law Firm, Healthcare, Logistics & Transportation,
   Hospitality, Entertainment, Pharmaceuticals, Cybersecurity, Housing…

Look up the existing tags first (`SELECT id, name->>'en_US' FROM blog_tag`) and
reuse them; spelling must match exactly. Only create a new tag if none fits, and
ask her first. Set them with `{"tag_ids": [[6, 0, [ids]]]}`.

## Title

Offer 3–4 title options by letter, with a recommendation. A good title:

- names the **client**, the **city**, and the **kind of project** (new office,
  renovation, move, expansion…), because people and AI search for those words;
- carries one or two **real numbers** when there are good ones (sq ft,
  workstations, weeks);
- reads naturally out loud, with no hype words.

Example: "Scan Global Logistics' Miami Office Renovation: 8,000 Sq Ft Furnished
in 4 Weeks."

Ask her for anything that would sharpen the title and isn't in her notes yet
(was it a renovation? a move? a second floor?). Never assume.

## SEO & GEO (search engines and AI search)

AI search tools (ChatGPT, Google AI Overviews, Perplexity) quote **sentences**,
not stat boxes or captions. Write so the key facts can be lifted as-is:

- **The intro carries the whole story in two or three sentences:** who the
  client is and what they do, the city, the project type, the size, the
  timeline, and the spaces furnished, plus "OF4S" and "office furniture" once.
  Example: "OF4S designed, furnished and installed the office furniture in 4
  weeks, order to install: 54 workstations with manager stations, private
  offices, a boardroom, an employee lounge and a break room."
- **Put the key numbers in the text**, not only in the stats strip: sq ft,
  workstations, weeks.
- **Name the spaces and the industry** in plain words ("a logistics office",
  "the boardroom", "private offices"), in the intro, Discovery and the final
  results.
- **Search-result title** (`website_meta_title`, about 50–60 characters):
  client + city + project type + "| OF4S".
- **Search-result description** (`website_meta_description`, about 150–160
  characters): what OF4S did, for whom, where, the size, the timeline and the
  main spaces.
- **Alt text on every photo**: "[Client] [city] office: [what's in the photo]".
- Don't add product names or an FAQ section. The other project posts don't use
  them.
- Stay factual. Never stretch a number or add a claim she didn't give you.

The `of4s-ai-search-writing` skill has the fuller AI-search checklist if it's
installed; use it for a final review when she asks.

## Before it goes live

Quick check, then tell her what's still open:

- title, search-result title and description set
- tags set (partner, designer, industry)
- bold and links in place
- every image slot filled with a full-quality original (PHOTOS.md §5)
- **cover image** set in Odoo (it's the list thumbnail and the top banner)
- zero `<h1>`, one `<em>` per `<h2>`

She publishes. Never publish for her. If you find the post is already live when
you're about to edit it, tell her before writing, since the edit will be public
right away.
