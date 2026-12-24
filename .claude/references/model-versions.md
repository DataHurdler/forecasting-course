<!-- CURRENT: Fable 5.2 | Opus 5.6 | Sonnet 5.6 | Haiku 5.5 -->

# Current Model Versions (single source of truth)

**Last verified against Anthropic docs:** 2026-12-24  
**Expires:** 2027-02-22 (60 days) — after this date the currency gate fails until re-verified.

This file is the **one place** that names current Claude model point versions. Everything else in the template should either refer to tiers abstractly ("newest Opus", "the Haiku tier") or point here. `scripts/check-model-versions.sh` flags any **superseded** version that is presented as **current** in the template's user-facing surfaces.

The machine-readable `<!-- CURRENT: ... -->` marker at the top is parsed by the checker — keep it in sync with the table.

Sources (all read 2026-12-24): platform.claude.com `about-claude/models/overview`, `about-claude/pricing`, `build-with-claude/effort`, `build-with-claude/fast-mode`, `models/opus-5-6/overview`, and `models/sonnet-5-6/overview`; code.claude.com `model-config`. Statements carrying an earlier date were not re-read on 2026-12-24.

| Tier | Current version | Model ID | Notes |
|------|-----------------|----------|-------|
| Fable (Mythos-class; hardest, long-horizon) | **Fable 5.2** | `claude-fable-5-2` (alias `fable`) | most capable model in Claude Code; **opt-in** (`/model fable`), NOT the default on any plan or provider; $8/$40 per MTok (cache reads $0.20); 1M context, 128K max output; adaptive thinking always on; default effort `high` on the Claude API, `medium` in Claude Code; requires Claude Code ≥ 2.1.321; retirement not sooner than 2027-11-09 |
| Opus (high-judgment) | **Opus 5.6** | `claude-opus-5-6` (alias `opus`; since Claude Code v2.1.321 also what `best` selects) | **the Claude Code default** on Pro / Max / Ultra / Team / Anthropic API (and on Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Google Cloud's Agent Platform, and Bedrock, with exceptions there by region and on Mantle); **on Enterprise the default is still the prior generation, Opus 5.5**, until the organization allows Opus 5.6; released 2026-12-21; $4/$20 per MTok (cache reads $0.20); 1M context, 128K max output; adaptive thinking **always on** (cannot be disabled, so effort is the only depth control); default effort `medium` on the Claude API and in Claude Code; requires Claude Code ≥ 2.1.354; retirement not sooner than 2027-12-21 |
| Sonnet (workhorse) | **Sonnet 5.6** | `claude-sonnet-5-6` (alias `sonnet`) | released 2026-12-21; $2/$10 per MTok (cache reads $0.10); 1M context, 128K max output; adaptive thinking **always on** (`"disabled"` and `"between_tools"` are both rejected at every effort level); default effort `medium` on the Claude API and in Claude Code, one level lower than earlier Sonnet models on the API; its effort levels are calibrated differently from Sonnet 5.5's; requires Claude Code ≥ 2.1.354; retirement not sooner than 2027-12-21 |
| Haiku (fast / mechanical) | **Haiku 5.5** | `claude-haiku-5-5` (alias `haiku` on the Anthropic API only) | $0.10/$0.50 per MTok for prompts up to 100K tokens, $0.50/$2.50 above (cache reads $0.01 / $0.05); 1M context, 128K max output; adaptive thinking; **supports effort**, default `medium` on the Claude API and in Claude Code; requires Claude Code ≥ 2.1.293; retirement not sooner than 2027-10-07 |

**Effort defaults differ by tier and by surface, so set `effort` explicitly rather than assuming one.** On the Claude API, Opus 5.6, Sonnet 5.6, and Haiku 5.5 default to `medium`, and Fable 5.2 defaults to `high` (effort page). In Claude Code, all four default to `medium`: model-config lists `medium` for "Fable 5.2, Opus 5.5 and later, Sonnet 5.5 and later, and Haiku 5.5". An agent or skill with no `effort:` pin therefore runs at `medium` in a Claude Code session. For both Opus 5.6 and Sonnet 5.6 the effort page says to start with `medium`, set it explicitly, and retest rather than carry a level over: a level does not produce the same amount of thinking as on the prior generation. Routing consequences live in [`model-routing.md`](../rules/model-routing.md).

**Alias resolution is provider-dependent** (model-config, read 2026-12-24). `opus` resolves to Opus 5.6 and `sonnet` to Sonnet 5.6 on every provider the page lists, except in Claude apps gateway sessions, where the gateway sets them; on Amazon Bedrock, Mantle and some regions keep an earlier version, and an organization can restrict the version. A saved `opus` alias can also resolve to an earlier Opus when fast mode is on. `haiku` resolves to Haiku 5.5 on the Anthropic API and to Haiku 4.5 on the other providers. `fable` resolves to Fable 5.2 except in Claude apps gateway sessions (Fable 5). `best` uses the same model as `opus`. The `default` model is Opus 5.6 on Pro, Max, Ultra, Team, the Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Agent Platform, and Bedrock (with the same exceptions); Opus 5.5 on Enterprise until the organization allows Opus 5.6; and Sonnet 5.6 on Microsoft Foundry and for a `claude setup-token` token on a machine with no saved login. Pin with a full model name or `ANTHROPIC_DEFAULT_OPUS_MODEL` / `ANTHROPIC_DEFAULT_SONNET_MODEL` / `ANTHROPIC_DEFAULT_HAIKU_MODEL` / `ANTHROPIC_DEFAULT_FABLE_MODEL` where an alias resolves older. `CLAUDE_CODE_SUBAGENT_MODEL` sets the default for subagents, agent-team teammates, and workflow agents that are not assigned a model another way; a definition's own `model:` field takes precedence (both environment-variable statements read 2026-12-18).

**Fast mode** (fast-mode and pricing pages, read 2026-12-24): Opus 5.6 and Opus 5.5 are $8/$40 and Fable 5.2 is $16/$80 per MTok. On the Claude API it runs on Fable 5.2 and Opus 5.5 but **not on Opus 5.6**, which has it only on Claude Models on Google Cloud (both the Anthropic-managed and Google-managed offerings; Google sets the price on its own). In Claude Code, a session that defaults to Opus 5.6 can start on Opus 5.5 when fast mode is on. It is a research preview only on Opus 5 ($10/$50), and it is not available with the Batch API.

**Fable vs Opus, in Anthropic's words** (models overview, 2026-12-24): "If you're unsure which model to use, start with Claude Opus 5.6 for most workloads. Use Claude Fable 5.2 for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.6 at higher effort still fall short." Fable 5.2 is twice the Opus 5.6 per-token price ($8/$40 against $4/$20).

**Forced tool choice.** Fable 5.1 and Opus 5.5 rejected `tool_choice` `any`/`tool` at the API (verified 2026-09-26); harnesses steer with `auto` + `strict` tool schemas or structured outputs. Fable 5.2 has not been re-checked. The Opus 5.6 and Sonnet 5.6 pages list forced tool use among the settings that can return a 400 error, and the pricing page's tool-use table lists no `any`/`tool` overhead for either, while it lists one (406 tokens) for Haiku 5.5 (read 2026-12-24). The launch-week "28/28 structured-output failures" observation that once kept Fable off the reviewer fleet was about a forced-tool protocol that no longer exists on either tier — the routing rule now rests on cost and Anthropic's own guidance alone.

**The advisor tool is the native form of "strongest model adjudicates"** (verified 2026-08-21; experimental, Anthropic API only): set `advisorModel` or `/advisor`, and the main model consults a stronger advisor at hard decisions. An Opus 4.7-or-later main accepts a Fable advisor. This is worth evaluating against the current per-agent model pinning.

## Prior generations

It is fine to mention older versions in **historical** contexts (CHANGELOG entries) or in explicit **"prior generation" / comparison** lines (e.g. "Opus 4.8's `high` does what Opus 4.7's `xhigh` did"). They must **not** be presented as the current / newest / default model.

- **Fable 5.1** (`claude-fable-5-1`), prior Fable generation; $10/$50 per MTok; default effort `high`; requires Claude Code ≥ 2.1.257.
- **Fable 5** (`claude-fable-5`) — prior Fable generation; still served (and what `fable` resolves to in Claude apps gateway sessions).
- **Opus 5.5** (`claude-opus-5-5`), prior Opus generation; $4/$20 per MTok; default effort `medium`; requires Claude Code ≥ 2.1.280; still the Enterprise default until the organization allows Opus 5.6, and the Opus with fast mode on the Claude API; retirement not sooner than 2027-09-22.
- **Opus 5** (`claude-opus-5`) — prior Opus generation (the Claude Code default from Week 30 until Opus 5.5, v2.1.280); defaulted to `high` effort.
- **Opus 4.8**, **Opus 4.7**, **Opus 4.6** — prior Opus generations.
- **Sonnet 5.5** (`claude-sonnet-5-5`), prior Sonnet generation; $2/$10 per MTok; default effort `high` on the Claude API, `medium` in Claude Code; requires Claude Code ≥ 2.1.284; retirement not sooner than 2027-09-28.
- **Sonnet 5** (`claude-sonnet-5`), prior Sonnet generation; $2/$10 per MTok; default effort `high` on the Claude API and in Claude Code.
- **Sonnet 4.6**, **Sonnet 4.5** — prior Sonnet generations. Sonnet 4.5 is retired except on Amazon Bedrock (bedrock-runtime).
- **Haiku 4.5** (`claude-haiku-4-5-20251001`), prior Haiku generation; $1/$5 per MTok; 200K context, 64K max output; no effort parameter; still what `haiku` resolves to on the listed providers other than the Anthropic API.

The checker allows a line to mention an older version when it carries a marker such as `prior generation`, `retire`, `migrat`, `deprecat`, `or later`, `historical`, an `X.Y's` comparison, or an inline `<!-- model-allow -->` comment.

## Update protocol (when Anthropic ships a new model)

1. Update the table **and** the `<!-- CURRENT: ... -->` marker above, plus the "Last verified" and "Expires" dates.
2. Run `./scripts/check-model-versions.sh` and fix every current-state surface it flags.
3. **Manually grep for superlatives and default claims** — `grep -rniE "newest|most capable|defaults? to" README.md CLAUDE.md TROUBLESHOOTING.md guide/ docs/index.html .claude/rules/ .claude/references/` — and re-verify each hit. The checker validates *version strings*; "X is the newest model" or "the Opus tier defaults to `high`" are **semantic** assertions it can only partially catch. The 2026-06-09 Fable 5 launch and the 2026-09-22 Opus 5.5 launch (default effort `high` → `medium`) each made exactly this class of claim false while the gate stayed green.
4. **Re-check effort pins.** A new default effort changes what every `effort:` pin in `.claude/agents/` and `.claude/skills/` means; re-read [`model-routing.md`](../rules/model-routing.md) § effort against the new default.
5. Add a "Changed — model refresh" entry to `CHANGELOG.md`; leave historical CHANGELOG entries intact.
