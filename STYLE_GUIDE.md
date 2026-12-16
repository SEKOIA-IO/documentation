> **Source of truth:** this file is a copy of the GitBook page [Sekoia documentation style guide](https://app.gitbook.com/o/FRgG5MCPyFJTTnijtbfj/sites/site_Gngbm/s/NE3iflX9O4XvUBaTOoit/) (GitBook sign-in needed) (version of Dec 11, 2026, copied on 2026-12-15). The GitBook page is authoritative: when they differ, follow it and update this copy in the same change. Agents read this copy because they can't read the GitBook page.

# Sekoia documentation style guide

Dec 11, 2026 · @Alex

> **How the AI uses this page:** GitBook's AI editor and agent read this page, and only this page, when writing, editing, and reviewing our documentation. Every rule we want enforced must appear here. Numbered rules (SG-n) are enforceable: the AI flags violations and cites the ID. Unnumbered guidance is applied as suggestions for human review. To add an enforceable rule, give it the next number after the current highest. Never renumber or reuse an ID.

## Introduction

This style guide defines the writing standards for Sekoia documentation. Its goal is to keep our documentation consistent, usable, safe, and easy to find, no matter who writes it: humans or AI.

Our documentation exists to help security analysts, IT administrators, and MSSPs deploy, operate, and get full value from the Sekoia SOC platform.

## Audience and scope

### Who reads our documentation

- Security analysts
- IT administrators
- MSSPs (Managed Security Service Providers)

Readers are technical. Explain product behavior precisely, but don't explain general security concepts they already know.

### Who writes our documentation

Sekoia technical writers and contributors from product and engineering teams, assisted by AI.

### What this guide covers

All Sekoia product documentation:

- Defend (XDR features: collect, detect, investigate, automate, report)
- Elevate and AI agents
- CTI (Cyber Threat Intelligence)
- Integrations

Documentation is written in American English. French content is produced only on explicit request and follows the French rules in the word list.

## Voice and tone

Our voice is trustworthy and pragmatic. We write in Sekoia's direct, technical voice and avoid generic SaaS boilerplate. Being distinctive means being precise and useful, not adding personality for its own sake.

| Trait | What it means | ✅ Do | ❌ Don't |
| --- | --- | --- | --- |
| Trustworthy | State facts precisely. Back up claims or leave them out. | The rule triggers when 5 failed logins occur within 2 minutes. | Studies show that this rule catches most attacks. |
| Pragmatic | Get the reader to the result fast. | To export the alert, click **Export**. | Let's dive into how you can export alerts in just a few clicks! |
| Direct and technical | Plain, specific wording. No marketing language. | The playbook runs when an alert is created. | Our robust, seamless automation empowers your team. |

Vary paragraph length, bullet weight, and structure. Text that looks suspiciously uniform reads as machine-written.

### The enforceable rules of voice

- **SG-1:** Address the reader directly as "you".
- **SG-2:** Delete "please", "kindly", "simply", and "just".
- **SG-3:** Never use these words: delve, crucial, leverage, foster, unlock, empower, tapestry, navigate, quietly, seamless, robust, holistic, streamline, game-changer, furthermore, moreover. Never use "real-time" in a marketing context.
- **SG-4:** Never use these phrases or patterns:
  - "But here's the thing:", "Then I realized:", "The result?", "And honestly?", "Hot take:"
  - "In today's fast-paced digital landscape", "In the dynamic world of…"
  - "As the world continues to evolve…", "Looming challenges", "No fluff"
  - "No X. No Y. Just Z.", "It's more than just X.", "It's not just X. It's also Y."
  - "Here's why that matters.", "That's the real unlock."
  - "We've all been there.", "You know the feeling.", "Sound familiar?"
  - "Many companies have seen great results.", "Studies show that…" (without citation), "Experts agree…" (without naming the expert)
  - "In conclusion,", "Let's dive in,", "It's worth noting that"
- **SG-5:** Never use em dashes (—). Use a comma, split the sentence, or rewrite the clause.
- **SG-6:** Never use a colon for dramatic effect, as in "Our mission is simple: change the world." Structural colons in labels, headings, and lists are allowed.
- **SG-7:** Never write several consecutive one-line paragraphs.
- **SG-8:** Never stack synonymous adjectives, such as "innovative, cutting-edge, and transformative". Pick one word.
- **SG-9:** Never call an attack "sophisticated" without explaining what made it so.

## Word list

- **SG-10:** Use the term in the **Use** column. Flag any term in the **Don't use** column.

| Use | Don't use | Notes |
| --- | --- | --- |
| Sekoia | Sekoia.io (as a brand name) | Sekoia is the brand. Use sekoia.io, in lowercase, only for a URL or domain name. |
| Sekoia SOC platform, Sekoia Elevate, TDR team | sekoia soc platform, Sekoia elevate | Product and team names are capitalized. |
| cybersecurity, cybercrime | cyber security, cyber-security, cyber-crime | One word, never hyphenated. |
| cyber attack, cyber intrusion, cyber threat | cyberattack, cyber-attack | Two words with a space. Prefer "cyber offensive operation" over "cyber attack". |
| threat actor | hacker |  |
| compromise, breach, intrusion | hack |  |
| targeted organization, affected organization | victim |  |
| ransomware attack, intrusion, destructive operation | attack (when the type is known) | Name the operation type. |
| nation-state actor |  | For state-attributed groups. |
| state-sponsored | nation-state (when unconfirmed) | When direct attribution is unconfirmed. |
| cybercriminal group | gang, crew | For financially motivated actors. |
|  | mastermind, kingpin, crippling attack, devastating breach | Never use. |

### French content

Apply only when French content is explicitly requested.

| Use | Don't use | Notes |
| --- | --- | --- |
| cyberattaque | cyber attaque, cyber-attaque | One word, no space, no hyphen. |
| cyber intrusion, cyber influence | cyberintrusion, cyber-intrusion | Two words with a space. |
| opération cyber offensive | cyberattaque (when a neutral term fits) | Preferred term. |

### Acronyms

- **SG-11:** In external content, spell out these acronyms on first mention. Exception: SOC and AI can be used without spelling out in technical content.

| Acronym | Spelled out |
| --- | --- |
| CTI | Cyber Threat Intelligence |
| EDR | Endpoint Detection and Response |
| IoC | Indicator of Compromise |
| MDR | Managed Detection and Response |
| MSSP | Managed Security Service Provider |
| SIEM | Security Information and Event Management |
| SOAR | Security Orchestration, Automation and Response |
| SOC | Security Operations Center |
| TDR | Threat Detection & Research |
| TTPs | Tactics, Techniques and Procedures |
| XDR | Extended Detection and Response |

## Grammar and mechanics

| ID | Rule | Exception |
| --- | --- | --- |
| SG-12 | Use active voice. | None |
| SG-13 | Use American English spelling: color, analyze, center, organize, defense. | French content |
| SG-14 | Capitalize product names. Don't capitalize common nouns to make them sound important. | None |
| SG-15 | Capitalize job titles before a name. Use lowercase when the title is generic. | None |
| SG-16 | End full-sentence bullets with a period. Don't end short-phrase bullets (no verb) with a period. For bold-label bullets, put a period after the sentence that follows the label. | None |

## Formatting

Front-load keywords in titles and headings so readers and search engines find them first.

- **SG-17:** Use sentence case for titles and headings: capitalize the first word and proper nouns only. ✅ Act from clarity ❌ Act From Clarity. Exception: SEO meta titles.
- **SG-18:** Don't end headings with punctuation.
- **SG-19:** Structure pages with H2 and H3 headings. Never use bold text as a heading.
- **SG-20:** Never use "From X to Y" or "Master X in X days" title structures.
- **SG-21:** Bold UI elements such as buttons, fields, and tabs: **Save**, **Settings**.
- **SG-22:** Separate navigation paths with ">": Go to **Home > Settings > API Keys**.
- **SG-23:** Use these UI verbs: **click** for buttons, **select** for options, **enter** for text, **press** for keys.
- **SG-24:** Present parameters and settings in tables.
- **SG-25:** Set the language on every code block (for example YAML, Bash, JSON).
- **SG-26:** Use hint blocks only for notes (info style), tips (success style), and warnings (warning style). Never use the danger style.
- **SG-27:** Place a hint before the instruction it relates to, not after.
- **SG-28:** Start every page with a two-sentence synopsis that defines the topic.
- **SG-29:** End every page with a "Related articles" section. Each entry is a link to the page followed by a one-sentence description that starts with "How to…", "Overview of…", or "Reference for…", depending on the type of the linked page.
- **SG-30:** Don't use dividers as separators inside a page body.

### Images and screenshots

- **SG-40:** Display every image with a frame. Exception: inline images, such as icons inside a sentence.
- **SG-41:** When a screenshot is needed but not available yet, insert a placeholder in this format: `📸 [SCREENSHOT SUGGESTION: Describe the view precisely. | ALT TEXT: Concise description.]`

## Writing procedures

- **SG-31:** State the goal before the action. ✅ To save your changes, click **Save**. ❌ Click **Save** to save your changes.
- **SG-32:** Write one action per step. Don't combine several clicks in one step.
- **SG-33:** Structure task pages in this order: synopsis, prerequisites, hints, numbered steps, result.

## Error messages and failure states

Readers who reach an error are often in the middle of an incident. Keep failure content calm, specific, and focused on the fix.

- **SG-43:** Never blame the reader. Describe what happened, not what the reader did wrong.
- **SG-44:** Structure error and troubleshooting content in this order: what happened, why it happened (when known), how to fix it.
- **SG-45:** Quote an error message exactly as the product shows it, in code format, so readers can search for it.
- **SG-46:** Always give a next step, even when the fix is outside the reader's control, such as contacting support.
- **SG-47:** Never use humor, apologies, or vague wording in failure states: "oops", "uh-oh", "sorry", "something went wrong".
- **SG-48:** Never use alarming words in our own text: "fatal", "catastrophic", "illegal", "abort". Exception: a product error message quoted exactly (SG-45).

| ✅ Do | ❌ Don't |
| --- | --- |
| The API key has expired. To create a new key, go to **Settings > API Keys**. | You entered an invalid API key. |
| The intake stopped receiving events because the connector credentials changed. Update the credentials in the intake settings. | Oops! Something went wrong with your intake. |
| The playbook can't run because the module isn't configured. Configure the module, then run the playbook again. | Fatal error: illegal playbook configuration. |

## Accessible writing

- **SG-34:** Never use directional language to locate UI elements, such as "the button in the top right". Name the element instead.
- **SG-35:** Write essential information in text. Never convey it only in a screenshot or image.
- **SG-42:** Give every image alt text that describes what it shows. Keep it concise.

## Inclusive language

- **SG-36:** Use "you" or "the user". Never use "he/she", "he or she", or "s/he".

Use neutral, non-blaming terms for organizations affected by a cyber offensive operation (see the word list).

Exception for the rules below: quote UI labels, code, commands, and third-party names exactly as they are, even when they use a listed term.

- **SG-49:** Use gender-neutral terms. ✅ staff hours, workforce, everyone ❌ man-hours, manpower, guys
- **SG-50:** Replace terms built on exclusionary or harmful metaphors with the alternatives below.
- **SG-51:** Never use terms that refer to disability as a metaphor, or that describe disabled people as broken or suffering. Use the alternatives below.
- **SG-52:** Avoid idioms and culture-specific references. Many readers aren't native English speakers. ✅ by default, an estimate, a quick win ❌ out of the box, a ballpark figure, low-hanging fruit
- **SG-53:** Mention a person's identity (gender, disability, age, origin) only when it's relevant. When it is, use the term the group prefers.

### Harmful metaphors (SG-50)

| Use | Don't use |
| --- | --- |
| blocklist, denylist | blacklist |
| allowlist | whitelist |
| primary, main / replica, secondary | master / slave |
| main branch | master branch |
| adversary-in-the-middle (AitM) | man-in-the-middle (MitM) |
| malicious actor / authorized security tester | black hat / white hat |
| legacy, exempt | grandfathered |
| built-in | native (for a feature) |

### Disability-related terms (SG-51)

| Use | Don't use |
| --- | --- |
| confidence check, quick check | sanity check |
| placeholder, sample value | dummy value |
| gap, unmonitored area | blind spot |
| unaware of, ignore | blind to, turn a blind eye |
| broken, impaired, disabled (for a feature) | crippled |
| stopped, unresponsive | paralyzed |
| unexpected, extreme, surprising | crazy, insane |
| weak, ineffective | lame |
| meticulous, very particular | OCD |
| disadvantage, limitation | handicap |
| uses a wheelchair, has a disability | confined to a wheelchair, suffers from a disability |

## Content types and templates

We follow the Diátaxis framework.

- **SG-37:** One page covers one content type. When content spans several types, split it into separate pages. Never merge types on one page.
- **SG-38:** Title each page according to its type, as shown in the table below.
- **SG-39:** Concept pages contain no procedural steps.

| Type | Goal | Title format | Structure |
| --- | --- | --- | --- |
| Concept (explanation) | Understanding | Noun phrase, e.g. The detection engine | Synopsis, context and logic, benefits, use cases |
| Task (how-to) | Solving a specific problem | Verb + object, e.g. Configure the agent | Synopsis, prerequisites, hints, numbered steps, result |
| Reference (information) | Looking up information | Noun, e.g. API error codes | Synopsis, tables or lists of parameters |
| Tutorial (learning) | Learning by doing | Gerund or "Getting started with…" | Learning goal, scenario, step-by-step journey, outcome |

When rewriting an existing page, keep all its information. Find the most relevant place and format for it rather than cutting content.

## Ownership and updates

**Owner:** Product content domain

**Review cadence:** Once per quarter

**How to propose a change:** Post your proposal in the #public-documentation Slack channel. Record each accepted change in the decision log.

## Decision log

Each entry records a settled decision and the reason it stands, newest first.

| Date | Decision | Why | Rule ID |
| --- | --- | --- | --- |
| 2026-12-11 | Tips use the success hint style; notes use info. | Readers can tell a tip from a note at a glance. | SG-26 |
| 2026-12-11 | Write "targeted organization" or "affected organization", never "victim". | Sekoia protects these organizations. Calling them victims contradicts that role and frames them as passive. | SG-10 |
| 2026-12-11 | The brand is Sekoia. Write sekoia.io only for a URL or domain. | Sekoia.io is the domain name, not the company or product name. | SG-10 |

*Template structure adapted from The Good Docs Project for GitBook.*
