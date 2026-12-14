# Changelog

## 2026-12-14 — Manga Director

- Added an embedded [Manga Director](../references/manga-director.md) mode with four panel layouts, ink and screentone guidance, and a frame-based storyboard map.
- Added separate HappyWan storyboard and Kling 4.5 Preview keyframe workflows, including the Magnific beta input limits.
- Added offline checks for geometry and timing, optional local assembly from existing artwork and video, and tests with mocked media exports.

## 2026-12-14 — HappyWan and HappyWan Prime

- Added model selection, storyboard prompting, editing and extension guidance for Alibaba Model Studio, Higgsfield and Magnific. Added offline checks for routing and four API examples.

## 2026-12-14 — Model guides and version selection

- Updated Omni to 1.2 and documented the 1.1 redirect, attachment roles, editing and extension limits.
- Added GPT Image 2.6, Nano Banana 2.1 and 3, FLUX 3.1 Image and Video, Klein, Ideogram 4.6 and MiniMax H3 image and video variants.
- Updated ModelArk guidance for Seedance 2.5 and Flash, Seedream 5.5 and 5.0 Flash. Clarified Magnific One Brand Kit support in MCP.
- Separated Kling 4.5 early access from the public 4.0 workflow. Added routing and example validation.

## 2026-12-14 — Six-skill installation

- Retired the combined video workflow and the After Effects brief module. Kept the independent voice workflow and research catalog.
- Updated both installers and added checks for skill links, test directories and package contents.

## 2026-11-12 — Seedance 2.5 November documentation

- Updated `references/seedance-2.5.md` from the BytePlus ModelArk `Dreamina Seedance 2.5 prompt guide` (2026-11-07) and `Dreamina Seedance 2.5 tutorial` (2026-11-12).
- Added locked vs unlocked tasks and edit/extension trigger words, reference-order mapping, storyboard (≤15 panels) and 3D clay-model guidance, integer-second timestamps, `first_frame` vs `reference_image` behavior, `8n+1` frame rule and Reference-mode workarounds for editing, MOV for edit/extension, keeping the Seedance 2.0 look via extension.
- Added audio markup (`()` music, `<>` SFX, `{}` dialogue, `【】` subtitles), the 11 supported languages (Russian not listed), subtitle, BGM, text-spelling, glowing-eye, fingerprint-texture and ripple-audio fixes, and an official FAQ diagnostics table.
- New section 13 for the ModelArk API: model ID `dreamina-seedance-2-5-260628`, announced Seedance 2.5 flash (2026-11-15, ID not yet published), `omni_reference_task_type`, required `ratio`/`duration` per task, error codes, 480p/720p/1080p (no 4K), Draft mode, input file limits, real-face restriction, retention and rate limits.

## 2026-11-11 — Seedream 5.5 image contract

- Added `references/seedream-5.5.md` as the platform contract for Seedream 5.5 (ByteDance Seed, released 2026-11-09). It records what is officially confirmed and what is not (no official API model ID or price yet, nothing above 2K confirmed, Cyrillic not claimed, Pro version announced but not released), the environments and their real controls (Jimeng, Doubao, Volcano Ark `Doubao-Seedream-5.5`, BytePlus, Dreamina/CapCut, Picsart, Kie.ai), when to choose 5.5 over 5.0, a multi-round edit protocol (one change per round, output feeds the next round, preserve list, consistency clause, `EDIT_LOG.md`, rollback on drift, pixel diff check), transparent and semi-transparent RGBA assets with an alpha check, layer decomposition as a host feature, text, references, diagnostics, preflight and output format.
- Built from the official Seed blog (English and Chinese), the Seedream 5.5 project page prompt examples, host pages (Dreamina, Picsart, Kie.ai) and launch coverage. Vendor numbers are marked as ByteDance's own evaluations.
- Prompt craft stays in `references/seedream-5.md`; 5.0 numbers, limits and model IDs do not transfer to 5.5. Routed in `SKILL.md`, the model gate, `knowledge-routing.md`, the `seedance-2.0.md` boundary and the README.

## 2026-10-22 — Kling 4.0 prompting guidance

- Added `references/kling-4.0.md`, built from the official Kling 4.0 User Guide (2026-10-14) and the Kling prompt blog (2026-10-16). It covers the Omni Reference and Keyframes entry points, `@Image1`/`@Video1`/`@Element1` roles, the four-block prompt frame and the CINEDANCE-style section structure used by the official long examples. It also covers keyframes, `Edit @Video1` editing, creative recreation, audio and language support, text and subtitles, hard limits, preflight, QA and diagnostics.
- Kling 4.0 now appears in the model gate, routing, the orchestration contract (own variant, conflicts, QA) and the README. Earlier Kling versions stay outside the roster.

## 2026-10-16 — Lossless skill handoffs

- Reconciled script, character, staging, prompt, voice and context handoffs: exact source versions, immutable snapshots, per-scene wardrobe, approved text/brands, English lock equivalents and per-asset prompt state.
- Removed template-driven changes to character anatomy/style and approved camera; aligned TTS archives and live ZAURAN rules with current prompt-version contracts.
- Audit scope, fixes and eight passing static handoff cases: [skill-chain-audit.md](skill-chain-audit.md).

## 2026-09-30 — Unified video workflows and public source library

- Added the standalone `skills/zauran-voice-director` workflow.
- Published authored AI-video research, integration/background-removal recipes, a searchable 1038-record metadata catalog, 17 commit/SHA-pinned source archives and all 167 HyperFrames LFS identities across 170 paths. Full upstream source is recovered on demand; unlicensed local provider bytes and Skillry texts/bundles are not redistributed. Full original personal archives remain unchanged outside Git.
- Preserved voice resources with portable repository and installed paths.
- Normalized displayed ZAURAN titles to lowercase snake_case, preserved technical skill IDs, extended validation to canonical `skills/` plus legacy folders, and added public library/CLI tests to CI.

## 2026-09-29 — Cross-skill routing gaps

- `zauran-ai-creative` and `zauran-story-engine` now route staging of a finished script to `zauran-scene-director`; the scene director offers `zauran-character-forge` for characters without a defined look; `zauran-context-guard` covers character forge sessions; character forge names the scene director as the next step for staging.

## 2026-09-29 — CI

- Added GitHub Actions CI: `scripts/check_skills.py` (frontmatter name matches the folder, description within 1024 characters, every JSON parses), all Node tests and the READOUT builder Python tests on each push to `main` and each pull request.

## 2026-09-29 — Sync of local installs into the repo

- Merged unpublished edits from the Claude Code and Codex installs so one git clone serves both. From Codex: English as the mandatory language of still-image prompts, 21:9 and lived-in detail for locations, character development that starts with a white-background face card, then a wardrobe card for the chosen face, then props and locations (with two layout references in `references/character-card-examples/`), Jev review for narrow text checks (`references/jev-review.md`, `scripts/jev_check.py`, `scripts/jev_http.py`; the key is read from `TYPESAFE_API_KEY`, never stored), and hand-off to an optional `zauran-voice-director` skill for TTS and voice direction. From Claude Code: acting direction for character Seedance 2.5 shots transferred from Blender blocking.
- Not merged: path rewrites that only fit the old copy layout, `SKILL.reference.md` renames, JSON files that differed only in formatting, and lines corrupted by a redaction pass (`REDACTED_REENTER`). Backups of both old installs are kept outside the skill folders.
- `zauran-character-forge` now hands images to `zauran-ai-creative` in its face card → wardrobe card order.

## 2026-09-29 — Character forge skill

- Added `zauran-character-forge/`, a fifth skill for inventing original characters and their costumes. Models default to the most probable choice (Elara with a scar, a black leather jacket, dead parents); the skill counters this with random seeds drawn by `scripts/draw-character-seeds.mjs` from an original list of fifteen categories, including the character's nature (person, object, weather, weekday, feeling in a body) for ads, mascots and animation.
- Brainstorming runs divergent then convergent: eight one-line pitches from `--stage concept` or `--stage concept-any` seeds, a pick of three by freshness, brief fit, visual strength and scene potential, then remix across concepts and tone dials (weirder or more grounded, funnier or darker). Look and costume seeds come later with `--stage look`. A test run showed that drawing all categories at once produced noise and clashing seeds, and that several contradictions named a job that fought the occupation seed; both are fixed and covered by tests.
- `references/character-methods.md` holds paraphrased method cards with links: Weiland's ghost, lie, want and need; Ackerman and Puglisi's wound thesaurus; Sanderson's proactivity, likability and competence sliders with flaw, restriction and limitation; contradiction, "one weird thing", visible backstory, shape language, the three-read rule, the 60/30/10 palette, cast lineup differentiation and a naming brief. Egri, Truby and the passport template are linked from `zauran-story-engine`, not duplicated. Principles from omer-metin/skills-for-antigravity (Apache-2.0) are credited per card.
- `references/costume-design.md` treats costume as biography after Deborah Nadoolman Landis: biography questions, layers, a material + texture + fit + detail + condition formula, a wear map, the talisman item, wardrobe arcs, a scene-by-scene costume plot for AI-video continuity and a WARDROBE LOCK line, with the note that generators keep silhouettes and colour zones but drift on logos, prints and small counts.
- `references/styling.md` makes outfits stylish as well as truthful: an outfit brainstorm (five directions from `--stage outfit` seeds, pick two, tone dials), stylist techniques with sources (statement piece, third piece, proportion and rule of thirds, 70/30 texture mixing, tonal, colour-block and hidden accents, high-low, styling gestures, one rule broken on purpose), a framing check for close, medium and wide shots, an iconic test (silhouette + signature item + colour) and a RU → EN garment vocabulary for generators. New seed categories: outfit direction and styling technique.
- `zauran-ai-creative`, `zauran-story-engine` and the script-to-assets protocol now offer the user, in one line, to run a character through the forge when a character or outfit appears along the way without a defined look (script, ad brief, `CHAR_` card, prompt) or looks generic; one offer per character or cast, no repeat after a refusal, approved looks untouched.
- `references/anti-cliche.md` lists default names, looks, outfits, personalities and backstories to justify or replace. Names reported by sources are separated from observations.
- `references/realism.md` covers photoreal, documentary and UGC characters: a table translating stylized principles (shape, pushed trait, palette, silhouette marks) into realistic equivalents, a street-casting brief for face, body, skin, hair and hands, lived-in wardrobes of mixed age and price, pocket contents, place and time, restrained behaviour, no real-person likeness, and realism clichés. Render wording stays in the model contracts of `zauran-ai-creative`. A `life_mark` seed category and `--stage real-look` add traces of life on the body.
- Output is a PASSPORT in the story-engine format, an optional COSTUME file and proposed @tags; image prompts stay with `zauran-ai-creative` behind its model gate. `zauran-story-engine` and `zauran-ai-creative` route character creation to the new skill; README install steps link it. Eight node tests cover the seed draw.

## 2026-09-29 — Context guard skill

- Added `zauran-context-guard/`, a fourth skill for long sessions. Heavy chats (many pasted photos and PDFs, 4+ prompt iterations, several shots in one chat) make the model drop requirements, mix versions and rewrite prompts from memory. The skill watches two signal groups — load and degradation — and offers compression only at safe stage boundaries, never during a generation, an open question or the quick edit mode.
- Before offering, the skill saves everything unsaved by the rules of the working skill and writes one `CONTEXT_CHECKPOINT.md` next to STATE: stage, next step, exact paths to current versions, model and environment, requirement ID range, rejected options, attachments to re-attach and user working preferences. It is a session bookmark and does not replace the live STATE.
- The offer gives a ready `/compact <focus>` line (plain `/compact` for clients without arguments) and a new-chat resume prompt; a new chat is recommended first when degradation symptoms are present. After compression the model reads the checkpoint and STATE before trusting the compaction summary.
- `zauran-ai-creative`, `zauran-story-engine` and `zauran-scene-director` now check the signals at their stage boundaries. README install steps and scripts link the new folder as a separate skill.

## 2026-09-12 — Story development and script-to-assets handoff

- Added eight genre review routes, source-bounded film studies, vertical-drama materials and a My Drama catalogue. Distinguish subtitles, automatic speech transcripts, sampled frames and continuous audiovisual evidence; do not promise audience performance from model review.
- Added one shared `references/script-to-assets.md` protocol for both skills: approved script → character/location/prop inventory → reusable cards and dependency plan → selected prompts → explicitly requested generation. Keep one live STATE, exact source versions, stable IDs and scoped updates.
- Refined quick/development/production modes, canon and version handling, and series variation without mandatory location or shot-length quotas.
- Hardened the READOUT builder: sanitized HTML, disabled embedded resources, isolated browser profile, timeout/errors, verified PDF header and publication without overwriting existing files. Added regression tests for the builder.
- Updated both READMEs to reflect the workflow and PDF runtime requirements. Existing model contracts and prompt libraries are retained.

## 2026-09-01 — Nano Banana Pro platform contract

- Closed the gap flagged in the audit: Nano Banana Pro was the only routed model without a platform file, its contract living solely in an Obsidian note. `references/nano-banana-pro.md` is now the platform contract, built from official Google sources and verified 2026-09-01: the Nano Banana Pro prompting guide and launch post on blog.google, Gemini API image-generation, pricing and Gemini 3 developer docs on ai.google.dev, the Interactions API reference, the Gemini image-generation limitations page in Google Cloud docs, the Google DeepMind model page, and the Google AI team's prompting guide on dev.to.
- Model identity: `gemini-3-pro-image` (GA), `gemini-3-pro-image-preview` still present in parts of the docs and on third-party hosts, knowledge cutoff January 2025, ~65k in / 32k out. Explicit separation from `gemini-2.5-flash-image` (original Nano Banana) and `gemini-3.1-flash-image` (Nano Banana 2), with an instruction to ask which one the user means when they just say "nano banana".
- Two API shapes documented side by side because both are live: the current Interactions API (`response_format` with `type`, `aspect_ratio`, `image_size`, `mime_type`, `delivery`; plus `max_output_tokens`, `seed`, `stream`, `background`) and the legacy Generate Content API (`generationConfig.responseModalities` plus `imageConfig.aspectRatio`/`imageSize`, also seen as `responseFormat.image.*` depending on SDK version).
- Parameters recorded: aspect ratios 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9 plus extremes 1:4, 4:1, 1:8, 8:1, with a warning that most hosts accept only a subset; `image_size` 512/1K/2K/4K; no `negative_prompt`, no `person_generation`, no way to disable thinking.
- Reference limits reconciled across conflicting sources: 14 images maximum on input (Google Cloud docs), high fidelity documented for 6 objects (Gemini API table), identity consistency for 5 people (launch post), style-reference count left marked as a hypothesis. Working rule written as: plan up to 6 references whose details must actually survive; treat the rest as context, not guarantee.
- Prompt contract from the official guide: the five elements (subject, composition, action, location, style), the advanced layers (format, camera and lighting, text, factual constraints), the eight-block order for complex requests, and the four golden rules — edit rather than re-roll, natural language over tag soup, concrete materials, and state the purpose.
- Attachment binding settled for this model: `@Тег` when the user tagged attachments, `Image 1 / Image 2` for several untagged ones (matching Google's own examples), a plain phrase for a single one. Recorded that `<IMAGE_REF_N>` belongs to Gemini Omni Flash and must not be carried over.
- Text, editing, grounding, pricing and QA sections added: generate the text before the image for hard typography cases; edits always pair what changes with what stays; localized edits are semantic, not masked; `google_search` grounding for data-driven visuals; $0.134 per 1K/2K image and $0.24 per 4K, 1120 and 2000 output tokens.
- Recorded a real defect with a QA consequence: several SDKs and proxies ignore `image_size`, returning 1024×1024 or 1408×768 for a 2K/4K request (confirmed on `@google/genai` across versions, no official cause). The file now requires checking the actual file size after generation rather than trusting the requested parameter — reinforcing the skill's existing 4K rule.
- Added a preflight checklist, a ten-row symptom→cause→fix diagnostic table, and an explicit "not verified" section (style-reference count, per-host reference ceiling, current SDK spelling of the size field, per-host aspect-ratio list, people-generation policy, GA vs preview ID per provider).
- Nothing lost in the merge: the recipe-library routing, the ten corpus-verified techniques with their counts, donor and attribution rules, the sponsor-content warning and the YouMind comparison all carried over into the new structure.
- Routing updated to treat the model like every other platform model: `SKILL.md` section 3 now says read it in full, section 6 carries the official prompt-block order, `knowledge-routing.md` has the full description and lists it among the contract owners, and the model gate in `intake-and-brief.md` points at the file instead of the Obsidian note.
- Post-write check: the intro's section pointer for the recipe library said 9–12 and now says 11–14; section 5 gained the missing "negatives go inside the prompt body" bullet that section 2 already referred to; `SKILL.md` and this changelog were restored to LF line endings after Python rewrites had silently converted them to CRLF (every other skill-authored file is LF; only the two upstream GPT Image files are CRLF).

## 2026-09-01 — Audit pass after the Seedance 2.0 and Nano Banana Pro integrations

- Frontmatter `description` cut from 1985 to 1018 characters to fit the Agent Skills limit of 1024; it had been over the limit since before this session (1824). Every trigger kept: all seven model names and IDs, the vendored packages, the model-selection gate, and the task nouns.
- Corrected the Nano Banana Pro corpus statistics after a stricter recount: lighting 44/70 (was 41), optics 20/70 (was 21), reference to the uploaded photo 19/70 (was 16), identity lock 6/70 (was 5), aspect ratio 10/70 (was 9). The "numbered steps 12/70" claim was wrong — a loose regex matched decimals; the real pattern is labelled instructions of the form `Face Consistency : …` in 30/70, with strictly numbered lists in only 4/70. Rewritten accordingly.
- Corrected the reference-binding claim: two recipes (4.1, 8.1) do index attachments as `Image 1` / `Image 2`. The rule is now explicit — `@Тег` when the user tagged attachments, `Image 1 / Image 2` for several untagged attachments (same as GPT Image), a plain phrase for a single one. Mirrored in the `SKILL.md` section 6 rule.
- Added to the Nano Banana Pro route: prompt block order falls back to the generic order in `photo-and-storyboard.md` while the model has no platform file; behaviour when the Obsidian note is unreachable (say so, build on section 3 techniques, mark limits unverified); a note that the YouMind library is also Nano-Banana-Pro-sourced, so both donors apply to this model.
- Model gate: added rule 8 for a model outside the roster (Kling, Veo, Midjourney, Flux, Sora…) — never refuse or silently substitute; state that no platform contract exists, build on the generic image/video rules and Obsidian tests, and mark limits and binding syntax as unverified for the user to confirm.
- `cinematic-orchestration.md`: priority item 3 now names the `seedance-2.0/` package as the platform contract for Seedance 2.0; section 4 states that the 2.0 prompt structure comes from the package (`prompt-compiler.md`, `surface-prompt-profiles.md`, `seedance-prompt/GUIDE.md`) with CINEDANCE inserted as in the 2.5 variant and numbers taken only from the package.
- Stale wording fixed in `SKILL.md` section 1 and `knowledge-routing.md`: the cinematic orchestrator is compatible with all four video contracts, not only Seedance 2.5.
- Known runner quirk recorded: `node --test tests/` fails on Windows with `MODULE_NOT_FOUND` (Node 24 treats the directory as a module); run test files individually or with an explicit glob. All 19 tests pass that way.

## 2026-09-01 — Nano Banana Pro recipe library + mandatory model gate

### Nano Banana Pro donor library

- Vendored `github.com/ZeroLu/awesome-nanobanana-pro` (MIT, ZeroLu) into `nano-banana-pro/`: `AWESOME-NBP.md` (the upstream README verbatim, 102 KB), `LICENSE`, `ATTRIBUTION.md`, and a derived `recipes.json` index. 70 recipes across 10 categories, every one carrying its original creator link.
- Added `scripts/search-nbp-recipes.mjs` so the 102 KB Markdown never enters context: `--categories`, `--id N.M`, `--query` with AND terms and title 3 / description 2 / prompt 1 scoring, `--category`, `--format json|text`, `--limit`, `--full`. A no-match query falls back to a scored relaxed pass flagged `"relaxed": true`; prompts preview at 320 chars.
- Added `references/nano-banana-pro.md` as the routing document: where the model contract actually lives (the Obsidian note `02 · Nano Banana Pro (Gemini 3 Pro Image).md` — the skill has no platform reference file for this model), search commands, the 10-category map, donor and attribution rules, and the boundary against GPT Image and Seedream 5.0.
- Mined the corpus instead of guessing at technique: ten patterns documented with their frequency — lighting named explicitly (41/70), negatives written inside the prompt body since the model has no negative field (26/70), verbatim on-image text with placement (25/70), optical vocabulary (21/70), plain-language reference to the uploaded photo (16/70), explicit identity lock such as `preserve_original` for portraits (5/70), aspect ratio stated in the prompt when the frame is rebuilt (9/70), JSON bodies reserved for scenes with five or more controlled entities (9/70), numbered in-prompt steps for edit tasks (12/70), and resolution words that do not replace a real size parameter (11/70).
- Guards recorded: the library is a donor, not a platform contract; upstream sponsor blocks (APIMart, Cyberbara, Doloffer) are advertising and are never surfaced as advice; sponsor banner assets were not copied, so two relative image links in `AWESOME-NBP.md` do not resolve by design; recipe wording is verified on Nano Banana Pro only and does not transfer to GPT Image or Seedream.
- Tests: `tests/search-nbp-recipes.test.mjs` (10 cases — category listing, ID lookup, unknown-ID rejection, creator credit on all 70, category and format filters, title-over-prompt ranking, flagged relaxed fallback, preview vs `--full`, limit validation).

### Mandatory model gate before any prompt

- Root cause fixed: "Какая модель или сервис используется?" was one of four questions inside the delivery group, so a prompt could be written or adapted before the target model was fixed — and a prompt is always model-specific (block order, reference-binding syntax, limits, field format all differ).
- Added "Гейт выбора модели" to `references/intake-and-brief.md`: ask before writing, rewriting, or adapting any prompt unless the model is already named, in `BRIEF LOCK`, in the latest `PROMPT_vN.md`, or implied by the request. Ask as one question with options, narrowed to the image group (Nano Banana Pro, GPT Image, Seedream 5.0) or the video group (Seedance 2.5, Seedance 2.0, MiniMax H3, Gemini Omni Flash), recommended option first with a one-line reason tied to the actual task. Includes what each model is strong at and which contract file it loads.
- "Adapt my prompt" with no model named is the same gate: ask which model to adapt to; infer the source model from the prompt's own structure and ask about it only when it changes the result.
- After the answer: record model and environment in `BRIEF LOCK` and in the `PROMPT_vN.md` header, load that model's contract, then write. A mid-task model switch rebuilds reference binding, block order and limits, and the change is reported.
- Exemptions: no prompt in the deliverable (pure idea, concept, shot list, storyboard) skips the gate entirely; fast-edit mode narrows it to a single question asked only when the model is genuinely unknown, since an edit cannot run without one.
- Mirrored in `SKILL.md` (fast-edit exception, section 2 hard rule, section 6 Nano Banana Pro execution rule) and `references/knowledge-routing.md` (own Nano Banana Pro block).

- Held-out gate: no existing file overwritten or deleted; the `seedance-2.0` package, GPT Image, Seedream 5.0, Seedance 2.5, MiniMax H3, Gemini Omni Flash contracts and the YouMind library are untouched. All three earlier test suites still pass alongside the new one.

## 2026-09-01 — Vendored Seedance 2.0 package (`seedance-20` 6.7.0)

- Vendored the full external package `github.com/Emily2040/seedance-2.0` (release 6.7.0, commit `44b5149`, MIT) into `seedance-2.0/`: 28 sub-skills, ~60 reference files, JSON schemas, golden-prompt examples, eval rubrics, community data snapshot, `CHANGELOG.md`, `LICENSE`, and `seedance-2.0/scripts/extract_last_frame.py`. 157 files, 1.9 MB.
- Skipped on purpose: `assets/` (19 MB of README images and fonts, not linked from any routed Markdown), `docs/`, `.github/`, lock files, `README.md`, `SECURITY.md`, upstream `agents/openai.yaml`, and all repository CI scripts. Provenance and the full copied/not-copied list are in `seedance-2.0/ATTRIBUTION.md`.
- Collision safety: the upstream root `SKILL.md` became `seedance-2.0/ROOT.md` and every `skills/<name>/SKILL.md` became `GUIDE.md`, so host skill discovery cannot register 29 nested skills inside `zauran-ai-creative`. Markdown link targets and path-style labels were rewritten to match; prose mentions of `SKILL.md` that describe the Agent Skills file format were left intact. All 361 relative links in the vendored tree verified to resolve.
- Version safety: the package is written for the **Seedance 2.0** line and says so itself. Added `references/seedance-2.0.md` as the router with a hard boundary — durations, ceilings, resolutions, model IDs, pricing and surface capabilities from the package apply to 2.0 only and are never restated for Seedance 2.5, MiniMax H3, Gemini Omni Flash, GPT Image or Seedream 5.0, which keep ownership in their own platform files. Craft transfers; numbers do not.
- Adopted model-agnostic methods, wired where they act instead of only being listed: Director's Read as step 2 of the `cinematic-orchestration.md` work order (internal brief, never prompt prose, explicit refusal for non-narrative work); reference authority resolved per dimension with exactly one owner (strengthens the existing role contract in step 7); retake protocol and the never-claim-unobserved rule in `qa-and-delivery.md`; sequence project state alongside `PROMPT_vN.md`; anti-slop lexicon and the ru/zh/ja/ko/es/en production vocabulary; failure atlas for diagnosis; filter-safe and IP-safe rewrite routes.
- Routing wired in `SKILL.md` (frontmatter triggers, route list, section 3 knowledge loading, section 6 execution rules), `references/knowledge-routing.md` (own block plus the conflict rule) and `references/cinematic-orchestration.md` (priority list, conditional module list, work order, conflict table).
- Explicitly not adopted: the package's own output protocol and `@Image1` / `@Video1` tag convention — `BRIEF LOCK`, the `R1…` requirement ledger, the full-prompt rule, fast-edit mode and the user's `@Тег` attachment tags stay as they are.
- Held-out gate: no existing file was overwritten or deleted; GPT Image, Seedream 5.0, Seedance 2.5, MiniMax H3, Gemini Omni Flash contracts, the YouMind library, fast-edit mode and the search scripts are untouched. `tests/search-gpt-image-cases.test.mjs` and `tests/search-youmind-prompts.test.mjs` still pass.

## 2026-08-28 — YouMind community prompt library (15k+ donors)

- Ingested the full `YouMind-OpenLab/ai-image-prompts-skill` corpus into `references/youmind-prompts/`: 11 use-case category files plus `manifest.json`, 15 373 prompts, ~46 MB, MIT licence copied as `LICENSE.txt`.
- Added `scripts/search-youmind-prompts.mjs` as the only entry point: AND-matching multi-term query with scored ranking (title 3 / description 2 / content 1), relaxed fallback flagged as `relaxed: true`, category filter by slug or title, `--needs-ref` / `--no-ref` split on `needReferenceImages`, `--id` and `--full` for the complete prompt, `--categories` for the manifest, cross-category dedupe by `id`, 220-char preview by default. Full-corpus search runs in ~0.6 s.
- Added `scripts/update-youmind-prompts.mjs` (`--check` staleness against a 24 h threshold, no-flag refetch of all category files) because upstream syncs the community library twice daily.
- Added `references/youmind-prompt-library.md` as the routing document: token rule (never open the JSON), category table with slugs, record structure, search commands, donor-adaptation contract and antipatterns.
- Routing wired in `SKILL.md` (frontmatter triggers, section 3 knowledge loading, section 6 execution rule) and in `knowledge-routing.md` next to the existing GPT Image case corpus.
- Donor contract, not a platform contract: the library sits below `gpt-image-2.md`, `seedream-5.md`, `minimax-h3.md`, `seedance-2.5.md` and the approved `BRIEF LOCK`. A donor supplies form (structure, style vocabulary, light, composition); the brief supplies content. `{argument name=...}` slots must be filled, `using the uploaded image` phrasing converts to the skill's `@Тег` convention, and `needReferenceImages: true` prompts are not offered without a reference.
- Tests: `tests/search-youmind-prompts.test.mjs` (6 cases — id lookup, category restriction, strict match, reference filter, empty-vs-relaxed, truncation). Held-out gate: the 3 existing `search-gpt-image-cases` tests still pass, and fast-edit mode, video routes and platform contracts are untouched.

## 2026-08-27 — Lossless prompt iteration (requirement ledger)

- Root cause fixed: on iterative edits the skill silently dropped both old and newly added requirements, because "Правило полной выдачи промпта" allowed the model to delete anything it judged "conflicting", the full prompt was regenerated from chat memory each round, and long-chat context compaction erased earlier versions.
- Rewrote "Правило полной выдачи промпта" in `SKILL.md`: numbered requirement ledger (`R1…`, source, `active | removed`), user edits ADD by default, removal only on explicit user cancellation or a named physical conflict, never silent weakening of negatives or small details.
- Added a lossless-rebuild contract: echo the understood edit in one paragraph before rebuilding (no blocking wait when unambiguous), copy untouched blocks verbatim without paraphrasing, verify every `active` requirement against the assembled prompt, and report added / changed / removed / unchanged after each edit.
- Added prompt versioning on disk: canonical prompt plus ledger saved to `PROMPT_vN.md` in the project folder; each iteration starts from the latest file, not from chat memory. Mirrored in the `qa-and-delivery.md` iteration checklist.
- Scoped the stale-fragment cleanup rule in `cinematic-orchestration.md` to tags and fragments of OTHER shots only, and protected user-added or previously confirmed negatives from the "keep the negative list short" trim.
- `intake-and-brief.md` iteration rule now points to the ledger and requires the pre-rebuild echo.
- Held-out gate: fast-edit mode, routing, platform contracts (Seedance 2.5, MiniMax H3, GPT Image, Seedream 5.0) and QA flow are unchanged; only the iteration/rewrite discipline was touched.

## 2026-08-23 — Seedream 5.0 image contract

- Added `references/seedream-5.md` as the platform contract for Seedream 5.0 Pro and Lite: route selection (generation / edit / reference composition / text-layout), the `subject → setting → composition → lighting → style → constraints` order, vague-to-concrete conversion table, build patterns for portrait, product hero, multi-subject, illustration and in-frame motion, camera/colour/material cues, the edit grammar with preserve lists and host-control table, reference roles with identity blocks, layer separation, on-image text and multilingual/layout rules, a symptom→fix diagnostic table, preflight and the `Prompt / Suggested setup / Preserve` output contract.
- Distilled from the official ByteDance Seed Seedream 5.0 Pro announcement and model page, Runway's Seedream 5.0 Pro guide and fal's tested Seedream 5.0 Lite prompting guide, via the local `seedream-prompting` skill.
- Routed Seedream in `SKILL.md` (frontmatter triggers, knowledge loading, execution rules) and in `knowledge-routing.md`; the platform file of the selected model now owns image limits and reference contract next to `gpt-image-2.md`.
- Kept the skill-wide conventions instead of the source skill's defaults: `LOCKED`/`EDITABLE` from `photo-and-storyboard.md` stays the edit notation and expands into an explicit preserve list, and `@Тег` stays the reference-naming default with `Image 1/2/3` used only when attachments carry no tags.
- Recorded host-dependence explicitly: reference count, sizes/ratios, mask or region tools, layer output and any negative-prompt field must be checked in the user's UI/API, and Pro limits are not transferable to Lite.
- Held-out gate: GPT Image, Nano Banana Pro, Seedance 2.5, MiniMax H3, storyboard and video routes are unchanged because Seedream rules are conditionally routed only when the target model is Seedream 5.0.
- Rejected universal edits: replacing the existing prompt structure in `photo-and-storyboard.md`, making the Seedream output contract the default for every image model, and promising layer output or a negative-prompt field without confirming the host exposes it.

## 2026-08-22 — GPT Image 2 generation contract

- Added `references/gpt-image-2.md` as the platform contract for the OpenAI image line: prompt block order, instruction-style vs JSON-style choice, the literal `photorealistic` trigger, on-image text limits, reference indexing, custom-size rules (≤3840 px, multiples of 16, ≤3:1) and a defect→fix table.
- Imported the `awesome-gpt-image-2` snapshot (MIT, commit `3a9c63b`): 13 task categories, a 22-template index, `references/gpt-image-2-templates.md`, `references/gpt-image-2-style-library.md` and the 523-case corpus `references/gpt-image-2-cases.json`.
- Added `scripts/search-gpt-image-cases.mjs` so cases are retrieved by id/category/style/scene instead of loading the 1.3 MB corpus into context; verified `--help`, `--id` and `--category` runs from the skill root.
- Distilled the upstream per-category pitfall guides into Russian anti-patterns for UI, infographics, posters, product, brand, architecture, realism, illustration, characters, narrative, historical, document and mixed tasks.
- Resolved the reference-naming conflict explicitly: user attachment tags stay `@Тег` as the skill default, and OpenAI's `Image 1/2/3` indexing is used only when no tags exist.
- Routed GPT Image in `SKILL.md` (route selection and execution) and `knowledge-routing.md`; the platform file of the selected model now owns image limits and reference contract next to `seedance-2.5.md` and `minimax-h3.md`.
- Held-out gate: Nano Banana Pro, Seedance 2.5, MiniMax H3, storyboard and video routes are unchanged because the GPT Image rules are conditionally routed only when the target model is gpt-image-*.
- Rejected universal edits: making the 13-category taxonomy mandatory for every image task, replacing the existing prompt structure in `photo-and-storyboard.md`, and pasting source cases as final prompts without adaptation or attribution.

## 2026-08-21 — MiniMax H3 audiovisual prompting

- Added `references/minimax-h3.md` from the official MiniMax H3 prompt guides: mode selection, keyframe alignment lines, the three required fields, camera vocabulary, dialogue/voice-over/on-screen-text grammar, the six Ref2VA sections, preflight checklists and a failure table.
- Routed H3 as its own platform contract next to `seedance-2.5.md` in `SKILL.md`, `knowledge-routing.md` and `cinematic-orchestration.md`; the platform file of the selected model now owns mode, limits and prompt format.
- Mapped the existing directing layers (Scene Engine, Acting Task, Blocking Map, CINEDANCE optics/physics/lighting/audio) into H3 fields instead of Seedance section headers.
- Added an explicit exception to the `@Тег` attachment rule for Ref2VA, where roles are declared with `<Subject N>` / `<Picture N>` / `<Video N>` / `<Audio N>`.
- Added an audio QA step for audiovisual output: verbatim line, lip sync, closed lips on silent characters, diegetic vs non-diegetic separation.
- Held-out gate: Seedance 2.5, Kling, photo and storyboard routes are unchanged because H3 rules are conditionally routed only when the target model is MiniMax H3 / Hailuo H3.
- Rejected universal edits: replacing the Seedance prompt contract with the H3 field format, forcing every video prompt to carry `overall_soundscape` and `non_diegetic_music`, and importing the H3 4–15 second limit as a general clip-length rule.

## 2026-07-21 — Product storyboard and storyboard-to-video contract

- Added a dedicated `storyboard-to-video.md` workflow from tested product-ad iterations.
- Added separate human `review board` and model-safe `clean generation pack` deliverables.
- Added depth, camera-path and speed-ramp rules for dynamic rather than flat panels.
- Added object ledger, empty-receiver and continuous-insertion rules to prevent duplicated or stacked objects.
- Added reference priority and brand-surface contracts for multi-logo work.
- Added contact-sheet QA for arrows, duplicate objects, enclosure continuity and logo placement.
- Held-out gate: room/environment boards and single-image tasks remain unchanged because the new rules are conditionally routed only for product/storyboard-to-video work.
- Rejected universal edits: forcing every storyboard to 12 panels, deleting annotations from the human review board, and expanding every prompt with a very long negative list.
