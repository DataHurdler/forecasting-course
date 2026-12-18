<!-- CURRENT: Fable 5.2 | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 -->

# Current Model Versions (single source of truth)

**Last verified against Anthropic docs:** 2026-12-18  
**Expires:** 2027-02-16 (60 days) — after this date the currency gate fails until re-verified.

This file is the **one place** that names current Claude model point versions. Everything else in the template should either refer to tiers abstractly ("newest Opus", "the Haiku tier") or point here. `scripts/check-model-versions.sh` flags any **superseded** version that is presented as **current** in the template's user-facing surfaces.

The machine-readable `<!-- CURRENT: ... -->` marker at the top is parsed by the checker — keep it in sync with the table.

Sources (all read 2026-12-18): platform.claude.com `about-claude/models/overview`, `about-claude/pricing`, and `build-with-claude/effort`; code.claude.com `model-config`. Statements carrying an earlier date were not re-read on 2026-12-18.

| Tier | Current version | Model ID | Notes |
|------|-----------------|----------|-------|
| Fable (Mythos-class; hardest, long-horizon) | **Fable 5.2** | `claude-fable-5-2` (alias `fable`) | most capable model in Claude Code; **opt-in** (`/model fable`), NOT the default on any plan or provider; $8/$40 per MTok (cache reads $0.20); 1M context, 128K max output; adaptive thinking always on; default effort `high` on the Claude API, `medium` in Claude Code; requires Claude Code ≥ 2.1.321; retirement not sooner than 2027-11-09 |
| Opus (high-judgment) | **Opus 5.5** | `claude-opus-5-5` (alias `opus`; since Claude Code v2.1.321 also what `best` selects) | **the Claude Code default** on Pro / Max / Ultra / Team / Enterprise / Anthropic API (and on Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Bedrock, Google Cloud's Agent Platform); GA 2026-09-22 (verified 2026-09-26); $4/$20 per MTok (cache reads $0.20); 1M context, 128K max output; adaptive thinking **always on** (cannot be disabled, so effort is the only depth control); default effort `medium` on the Claude API and in Claude Code; requires Claude Code ≥ 2.1.280; retirement not sooner than 2027-09-22 |
| Sonnet (workhorse) | **Sonnet 5.5** | `claude-sonnet-5-5` (alias `sonnet` on the Anthropic API) | $2/$10 per MTok (cache reads $0.10); 1M context, 128K max output; adaptive thinking (to skip up-front thinking, send `thinking: {"type": "between_tools"}`; `"disabled"` is rejected); default effort `high` on the Claude API, `medium` in Claude Code; its effort levels are calibrated differently from Sonnet 5's; requires Claude Code ≥ 2.1.284; retirement not sooner than 2027-09-28 |
| Haiku (fast / mechanical) | **Haiku 5.5** | `claude-haiku-5-5` (alias `haiku` on the Anthropic API only) | $0.10/$0.50 per MTok for prompts up to 100K tokens, $0.50/$2.50 above (cache reads $0.01 / $0.05); 1M context, 128K max output; adaptive thinking; **supports effort**, default `medium` on the Claude API and in Claude Code; requires Claude Code ≥ 2.1.293; retirement not sooner than 2027-10-07 |

**Effort defaults differ by tier and by surface, so set `effort` explicitly rather than assuming one.** On the Claude API, Opus 5.5 and Haiku 5.5 default to `medium`, and Fable 5.2 and Sonnet 5.5 default to `high` (effort page). In Claude Code, all four default to `medium`: model-config says "Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 default to `medium`, and Opus 4.7 defaults to `xhigh`." An agent or skill with no `effort:` pin therefore runs at `medium` in a Claude Code session. Anthropic's effort page tells users of both Fable 5.2 and Sonnet 5.5 to run a fresh effort sweep rather than carry a setting over from the previous version. Its Opus 5.5 guidance (read 2026-09-26): `medium` matches or exceeds the prior Opus generation at `high` on coding and knowledge-work evaluations, and at a given level it thinks *more* per turn, so lower effort before adding "think less" prose, and reserve `xhigh`/`max` for measured gains. Routing consequences live in [`model-routing.md`](../rules/model-routing.md).

**Alias resolution is provider-dependent** (model-config, read 2026-12-18). `opus` resolves to Opus 5.5 on every provider the page lists. `sonnet` resolves to Sonnet 5.5 on the Anthropic API, Claude Models on Google Cloud (Anthropic managed), Google Cloud's Agent Platform, and Microsoft Foundry; to Sonnet 4.6 on Claude Platform on AWS; to Sonnet 4.5 on Amazon Bedrock; and to Sonnet 5 on Mantle alone. `haiku` resolves to Haiku 5.5 on the Anthropic API and to Haiku 4.5 on every other provider listed. `fable` resolves to Fable 5.2 except in Claude apps gateway sessions (Fable 5). Since v2.1.321, `best` resolves to the same model as `opus`. The `default` model is Opus 5.5 on Pro, Max, Ultra, Team, Enterprise, the Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Bedrock, and Agent Platform, and Sonnet 5.5 on Microsoft Foundry and for a `claude setup-token` token on a machine with no saved login. Pin with a full model name or `ANTHROPIC_DEFAULT_OPUS_MODEL` / `ANTHROPIC_DEFAULT_SONNET_MODEL` / `ANTHROPIC_DEFAULT_HAIKU_MODEL` / `ANTHROPIC_DEFAULT_FABLE_MODEL` where an alias resolves older. `CLAUDE_CODE_SUBAGENT_MODEL` sets the default for subagents, agent-team teammates, and workflow agents that are not assigned a model another way; a definition's own `model:` field takes precedence.

**Fast mode** (pricing page, read 2026-12-18): Opus 5.5 is $8/$40 and Fable 5.2 is $16/$80 per MTok. It runs on the Claude API, and for Opus 5.5 also on Claude Models on Google Cloud (Anthropic managed) and Azure-hosted Microsoft Foundry deployments. It is a research preview only on Opus 5 ($10/$50), and it is not available with the Batch API.

**Fable vs Opus, in Anthropic's words** (models overview, 2026-12-18): "If you're unsure which model to use, start with Claude Opus 5.5 for most workloads. Use Claude Fable 5.2 for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at higher effort still fall short." Fable 5.2 is twice the Opus 5.5 per-token price ($8/$40 against $4/$20); Fable 5.1 was 2.5 times it.

**Forced tool choice.** Fable 5.1 and Opus 5.5 rejected `tool_choice` `any`/`tool` at the API (verified 2026-09-26); harnesses steer with `auto` + `strict` tool schemas or structured outputs. Fable 5.2 was not re-checked on 2026-12-18. The pricing page's tool-use table lists no `any`/`tool` overhead for Opus 5.5 or Sonnet 5.5, and lists one (406 tokens) for Haiku 5.5. The launch-week "28/28 structured-output failures" observation that once kept Fable off the reviewer fleet was about a forced-tool protocol that no longer exists on either tier — the routing rule now rests on cost and Anthropic's own guidance alone.

**The advisor tool is the native form of "strongest model adjudicates"** (verified 2026-08-21; experimental, Anthropic API only): set `advisorModel` or `/advisor`, and the main model consults a stronger advisor at hard decisions. An Opus 4.7-or-later main accepts a Fable advisor. This is worth evaluating against the current per-agent model pinning.

## Prior generations

It is fine to mention older versions in **historical** contexts (CHANGELOG entries) or in explicit **"prior generation" / comparison** lines (e.g. "Opus 4.8's `high` does what Opus 4.7's `xhigh` did"). They must **not** be presented as the current / newest / default model.

- **Fable 5.1** (`claude-fable-5-1`), prior Fable generation; $10/$50 per MTok; default effort `high`; requires Claude Code ≥ 2.1.257.
- **Fable 5** (`claude-fable-5`) — prior Fable generation; still served (and what `fable` resolves to in Claude apps gateway sessions).
- **Opus 5** (`claude-opus-5`) — prior Opus generation (the Claude Code default from Week 30 until Opus 5.5, v2.1.280); defaulted to `high` effort.
- **Opus 4.8**, **Opus 4.7**, **Opus 4.6** — prior Opus generations.
- **Sonnet 5** (`claude-sonnet-5`), prior Sonnet generation; $2/$10 per MTok; default effort `high` on the Claude API and in Claude Code; what `sonnet` resolves to on Mantle alone.
- **Sonnet 4.6**, **Sonnet 4.5** — prior Sonnet generations; still what `sonnet` resolves to on some third-party providers (see alias resolution above). Sonnet 4.5 is retired except on Amazon Bedrock (bedrock-runtime).
- **Haiku 4.5** (`claude-haiku-4-5-20251001`), prior Haiku generation; $1/$5 per MTok; 200K context, 64K max output; no effort parameter; still what `haiku` resolves to on every provider except the Anthropic API.

The checker allows a line to mention an older version when it carries a marker such as `prior generation`, `retire`, `migrat`, `deprecat`, `or later`, `historical`, an `X.Y's` comparison, or an inline `<!-- model-allow -->` comment.

## Update protocol (when Anthropic ships a new model)

1. Update the table **and** the `<!-- CURRENT: ... -->` marker above, plus the "Last verified" and "Expires" dates.
2. Run `./scripts/check-model-versions.sh` and fix every current-state surface it flags.
3. **Manually grep for superlatives and default claims** — `grep -rniE "newest|most capable|defaults? to" README.md CLAUDE.md TROUBLESHOOTING.md guide/ docs/index.html .claude/rules/ .claude/references/` — and re-verify each hit. The checker validates *version strings*; "X is the newest model" or "the Opus tier defaults to `high`" are **semantic** assertions it can only partially catch. The 2026-06-09 Fable 5 launch and the 2026-09-22 Opus 5.5 launch (default effort `high` → `medium`) each made exactly this class of claim false while the gate stayed green.
4. **Re-check effort pins.** A new default effort changes what every `effort:` pin in `.claude/agents/` and `.claude/skills/` means; re-read [`model-routing.md`](../rules/model-routing.md) § effort against the new default.
5. Add a "Changed — model refresh" entry to `CHANGELOG.md`; leave historical CHANGELOG entries intact.
