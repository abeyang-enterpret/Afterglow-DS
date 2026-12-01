---
name: Enterpret v8 — Copy
version: 8
source: DESIGN.md v8 (capital E, no eyebrows, label and button rules, hero measures in DESIGN-web.md), the rebrand direction (technical but humane, order and optimism), and a pattern study of four agent-era product heroes (Agentic Infrastructure, Plain, a product-development system for teams and agents, Blacksmith)
modes: [light, dark]
---

# Enterpret v8 — Copy

How Enterpret writes: headlines, subheads, buttons, labels, and the small words around them. It builds on [`DESIGN.md`](DESIGN.md). Type styles, measures and layout live there and in [`DESIGN-web.md`](DESIGN-web.md); this file only covers the words. Section references like "core §7" point into `DESIGN.md`.

**Example copy in this file shows shape, not approved claims.** Check every product claim and number with the product and marketing owners before it ships.

## 1. Voice

Technical but humane. Precise like an engineer, warm like a colleague, and never trying too hard. Calm and orderly in the sentence, hopeful in the outcome ("order and optimism").

| We are | We are not |
|---|---|
| Plain and specific: named things, real numbers | Abstract and grand: "transform," "reimagine" |
| Confident and understated | Hyped: exclamation marks, superlatives without proof |
| Written for two readers: product people and their agents | Written for a buyer persona |
| Warm in tone, exact in claims | Cute, jokey, or chatty |

**Two readers.** People skim and agents parse. Write so a person gets it in one pass and an agent can act on it: literal nouns, one idea per heading, metaphors only when they are also obvious.

## 2. Headline and subhead

Every hero and section opens with a headline and a subhead. They are set as one block in the same type style, the subhead at 50% opacity (core §3), and they do two different jobs.

- **Headline: the claim.** Names what the thing is and who it is for.
- **Subhead: the specifics.** Says how, or what you get. It expands the headline and never introduces a new idea.

### Headlines

1. **Name the thing.** Use a plain category noun (platform, system, infrastructure, layer) or an outcome verb. "Customer intelligence" beats "a revolutionary approach to feedback."
2. **Say who it is for.** The "for teams and agents" shape is the house pattern: "for [people] and agents."
3. **One idea, in a noun phrase or short imperative.** No question marks, no trailing full stop.
4. **Sentence case.** Two lines is good, three is the limit (core hero: ≤ 3 lines, max ≈ 16ch).
5. **No eyebrow** (core §7). The headline is the first thing on the page. If a mockup has an eyebrow, its words become the headline and the old headline becomes the subhead.

### Subheads

1. **Expand, don't restate.** Echo one word from the headline (the same noun, the same audience) so the two read as one thought, then add the detail the headline left out.
2. **Parallel beats.** Two or three short beats in the same grammatical shape: "For… / To… / Automated by…", "Built for… Designed for…", or a list of three outcomes.
3. **Outcome in plain words.** Faster, clearer, fewer. Add a number only when it is true, sourced and comparable ("60% less than X," never "up to 60% savings").
4. **Short.** One line, about the headline's length: it is set at the headline's size. Detail that needs a sentence or two goes in a body paragraph below the header (respect its measure: ≈ 40ch on the default hero, ≈ 50ch on the combined hero, ≈ 58ch on the orange hero, DESIGN-web §2).
5. **Never a second headline.** If the subhead could stand alone as a slogan, it is doing the wrong job.

### Patterns

| Pattern | Headline shape | Subhead shape | Draft example |
|---|---|---|---|
| **A · Category and audience** | "[Category] for [people] and agents" | What it does, then who it is built for | **Customer intelligence for teams and agents** / Every call, ticket and review, organized into what customers need. Built for product teams, open to your agents. |
| **B · Outcome and mechanism** | "[Verb] [outcome]" | How it works, plus one proof point | **Ship like you heard from every customer** / Enterpret connects feedback from every channel to the decisions your team makes. |
| **C · Parallel beats** | "[Thing] for [use]" | Three beats, same grammatical shape | **Customer context for every build** / For product teams. To decide what ships. Open to every agent. |
| **D · Proof** | A claim a number can back | The number, a baseline, and the evidence | **The fastest way to [do the job]** / A drop-in replacement that [number] less than [named baseline]. |

Pick one pattern per page. Do not stack A, B and C in the same hero.

### Reference shapes

The four heroes behind this section, for shape only. Do not reuse their words.

| Headline | Subhead | What to borrow |
|---|---|---|
| Agentic Infrastructure | For coding agents / To ship apps and agents / Automated by agents | Three parallel beats, the key noun echoed |
| Support infrastructure for humans & agents | A platform to orchestrate customer work. Turn every conversation into faster answers, better products, and customers who stay. | Category noun plus dual audience, then a three-part outcome |
| The product development system for teams and agents | Purpose-built for planning and building products. Designed for the AI era. | Two beats, header word ("products") repeated |
| The fastest way to run your GitHub Actions | A dead simple, drop-in replacement that costs 60% less than GitHub runners | A number with a named baseline; the proof shown, not described |

## 3. Word choices

**Reach for:** customers, feedback, signal, evidence, themes, decide, ship, teams, agents, every, clear, sourced, connected.

**Avoid:** leverage, seamless, unlock, supercharge, revolutionize, game-changing, cutting-edge, next-generation, end-to-end, holistic, empower, robust, synergy, best-in-class, "AI-powered" as an opener.

- **Enterpret** always has a capital E: headlines, body, buttons, alt text and file names people see (core §10). Never lowercase it, including in a lockup.
- **AI.** Say what it does for the reader. "Designed for the AI era" works only when something else in the sentence is specific.
- **Agents.** Lowercase, plural. Use "agentic" at most once per page. Prefer "for teams and agents" to "agent-ready."
- **Customers, not users,** when we mean the people our customers hear from. "Teams" for the people using Enterpret.
- **Active voice, present tense.** "Enterpret turns feedback into themes," not "feedback is turned into themes."
- **Cut the adverb.** "Really," "simply," "just" and "easily" go. "Dead simple" is allowed once, in a developer-facing context, and only if the product is.

## 4. Mechanics

- **Case.** Sentence case for headlines, buttons, tabs, cards and labels. Where a layout spec asks for title case (DESIGN-web §2, the strip title), follow the layout spec.
- **"and," not "&"** in headlines. Use "&" only where space forces it in UI.
- **Punctuation.** No full stop after a headline. In a subhead, complete sentences get full stops; a list of fragments does not. Never mix the two in one block.
- **Oxford comma.** Yes.
- **Dashes.** No em dash in a headline. One per paragraph at most in body copy.
- **Contractions.** Fine in subheads and body ("you'll," "it's"). Keep headlines uncontracted unless the line reads stiff without one.
- **Numbers.** Digits, always ("3 steps," "60%"). Name the baseline and the period.
- **Person.** "You" and "your" for the reader's work. "We" rarely, and never as the subject of a headline.
- **Labels.** Mono labels are 1–3 words and are typed in sentence case; the uppercase is a CSS transform (core §2). No sentences in mono.
- **Lists.** Items in the same grammatical shape. Start each with the same part of speech.
- **Customer quotes.** Verbatim, never tidied into marketing copy. Attribute with name, role and company.

## 5. Buttons and links

- **Verb first, one to three words.** "Talk to sales," "Tour Enterpret," "Read the docs."
- **Name the action, not the mechanism.** Avoid "Submit," "Click here," "Learn more," "Get started" without an object.
- **Primary is the commitment, secondary is the look-around.** Pair them: *Talk to sales* with *Tour Enterpret*. One primary per view (core §10).
- **No arrows on buttons.** Section-level actions are text-only secondary buttons (core §7).
- **Links say where they go.** "Read their story →," "Via MCP →." The arrow belongs to links inside cards and rows, not to buttons.
- **Regular weight, never Bold,** for button and link labels (core §10).

## 6. Page copy

### Section headers

A title + sub block in the `h2` style, no eyebrow. Keep the title to two lines and the sub to one (≈ 30ch). Use the same pattern rules as §2: the `h2` makes the claim, the supporting copy specifies it. A row label inside a section is a `mono-2` label: "Go headless," "Also."

### Cards and bentos

- **Title:** a noun phrase ("Ranked themes") or a verb phrase ("Trace a theme to its source"). Pick one per set.
- **Body:** one sentence on what it does or what you get. No second sentence that repeats the first.
- **Link:** destination-first ("Read their story →").

### Customer stories

Lead with the outcome, in the customer's own words where possible. The customer's name and role come before the product's name.

### Product and UI strings

Short, literal and calm. Empty states say what to do next. Errors say what happened and how to fix it, with no blame and no exclamation marks. Never use "Oops."

### Alt text and agent-readable copy

- Describe what the image shows and why it is there. Nothing only exists in an image: key claims, numbers and labels also appear as text.
- One idea per heading, headings that say what the section is ("Integrations," not "Plug in your world").
- Name integrations, formats and limits exactly. If something is not supported, say so.

## 7. Before you ship

1. **Does the headline say what it is and who it is for?**
2. **Does the subhead add something the headline did not,** and echo a word from it?
3. **Specificity test.** Swap in a competitor's name. If the line still works, rewrite it.
4. **Every number and claim** has a source we can show, and a named baseline.
5. **Read it aloud.** It should sound like a colleague, not a brochure.
6. **Fits the measure:** headline and subhead ≤ 3 lines together, subhead one line.
7. **House rules:** capital E, no eyebrow, one primary button, no banned words.

## 8. Don'ts

- Don't open with an eyebrow, a pill, or a "NEW" tag above the headline (core §7).
- Don't write headlines as questions.
- Don't stack superlatives ("fastest, simplest, smartest").
- Don't put a number in without a baseline.
- Don't repeat the headline in the subhead, or turn the subhead into a second slogan.
- Don't use "AI-powered," "next-generation" or "seamless" as a lead.
- Don't use "users" for the people our customers hear from.
- Don't write "enterpret" in lowercase.
- Don't write button labels as sentences, or end them with arrows.
- Don't use exclamation marks.

## Changelog

- **2026-11-20 (headers).** Headline and subhead are one block at the same size (core §3), so the subhead is one line; longer detail moves to a body paragraph. A mockup's eyebrow becomes the headline.
- **v8 (2026-11-20).** First version. Headline and subhead formula from a pattern study of four agent-era product heroes; voice from the rebrand direction; mechanics, button and link rules aligned to `DESIGN.md` and `DESIGN-web.md`.
