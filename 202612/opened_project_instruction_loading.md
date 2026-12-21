# Do agents get an opened SASE project's memory?

**Question.** When a SASE agent opens another SASE project with `/sase_repo`
(`sase repo open X`), how, if at all, do we make sure it reads the memory that X's own
[instruction bundle](#glossary) would have given it?

**Date:** 2026-12-21 · **Evidence:** code at `e5749d15ae`, commit `772f3f1996`
(bead `sase-165.3`), and live checks against the `tailnet` project.

## Bottom line

- **We ask, but we don't make sure.** `sase repo open X` prints one stderr line
  naming `X/AGENTS.md`, and the `/sase_repo` skill says to read it "before editing".
  Nothing renders, delivers, or checks X's bundle. Whether the agent reads it is up to
  the agent.
- **`AGENTS.md` is the right file to point at.** The agent's own bundle already holds
  the home, package, and provider layers. X's committed `AGENTS.md` holds the one
  missing piece: X's project layer. Own bundle + `X/AGENTS.md` ≈ X's bundle.
- **Two real gaps.** (1) Nothing checks that the agent read it, and the result depends
  on the provider. (2) X's reference notes can't be read from the host checkout without
  `sase memory read -p X`, and nothing tells the agent about `-p`.

## 1. What happens today

```mermaid
---
title: "Does an opened SASE project's memory reach the agent?"
accTitle: "Opened-project instruction reach"
accDescr: "sase repo open prints a stderr hint when the checkout has AGENTS.md; Claude may load the nested CLAUDE.md natively; every other path depends on the agent obeying the hint."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  OPEN["`**sase repo open X**<br/>checkout in sase/repos/`"]
  Q1{{"`**AGENTS.md at root?**`"}}
  NONE["`**No hint printed**<br/>X has no project memory`"]
  HINT["`**stderr hint only**<br/>read X/AGENTS.md first`"]
  Q2{{"`**Which provider?**`"}}
  CLAUDE["`**Claude**<br/>may auto-attach CLAUDE.md`"]
  Q3{{"`**Agent obeys hint?**`"}}
  GOT["`**X project layer in context**<br/>core, reference index, webs`"]
  MISS["`**Silently missing**<br/>no check, no audit`"]
  OPEN --> Q1
  Q1 -->|No| NONE
  Q1 -->|Yes| HINT
  HINT --> Q2
  Q2 -->|Claude| CLAUDE
  Q2 -->|"Codex, Gemini, others<br/>(no native load)"| Q3
  CLAUDE -->|"attached"| GOT
  CLAUDE -->|"not attached"| Q3
  Q3 -->|Yes| GOT
  Q3 -->|No| MISS
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2,Q3 decision
  class GOT outcome
  class MISS risk
```

*Figure 1. The only thing SASE does is print a stderr hint. Claude sometimes picks up
the file on its own. For every other provider, X's memory reaches the agent only if the
agent chooses to read the file, and nothing records whether it did.*

The hint comes from `_maybe_print_agents_hint`
(`src/sase/main/repo_handler_open.py:246`). It was added in Sep 2026 by epic `sase-165`
(phase `sase-165.3`) after research found that sase-core's own instructions "never
reach agents". Every opened repo lands under the host workspace's `sase/repos/` tree,
so the only native loading left is a provider's discovery of files in nested folders:

| Provider | Loads `X/AGENTS.md` natively? | Why |
| --- | --- | --- |
| **Claude** | **Sometimes** | SASE only hides exact host-root paths through `claudeMdExcludes` (`sase_owned_instruction_paths`, "never a glob"). That leaves the nested `sase/repos/…/CLAUDE.md` loadable. I saw it attached as `nested_memory` for sase-core in a 2026-12-20 transcript. It did **not** attach in this session after several Bash commands inside the tailnet checkout. |
| **Codex** | No | Explicit delivery passes `project_doc_max_bytes=0` (`llm_provider/codex.py:306`). Codex also only reads instruction files on the path from the git root down to the cwd. |
| **Gemini** | No | Skips the gitignored `sase/repos/` (finding re-checked in the `sase-165` plan). |
| Grok, Muse, others | Not checked | Assume the hint is all they get. |

## 2. Is reading `AGENTS.md` as good as getting X's bundle?

Almost. Both are rendered from the same `sase/memory/` notes ([readable-agents-md
decision](#sources)). The parts of X's bundle that `AGENTS.md` leaves out are parts the
agent's own bundle already has.

```mermaid
---
title: "Which parts of X's would-be bundle does the agent already have?"
accTitle: "Bundle layer coverage"
accDescr: "The host agent's own bundle already supplies the home, package, and provider layers; X's committed AGENTS.md supplies X's project layer."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart LR
  HOSTB["`**Host agent's own bundle**<br/>frozen at launch`"]
  AG["`**X/AGENTS.md**<br/>committed render of X notes`"]
  subgraph XB["Bundle X would have received"]
    direction TB
    SAME["`**Home + package + provider**<br/>home line and home refs<br/>SASE contract, single-turn rules`"]
    XPROJ["`**X project layer**<br/>core memory, reference index<br/>webs, workspaces, repos`"]
  end
  HOSTB -->|"already supplies"| SAME
  AG -->|"supplies, if read"| XPROJ
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  class HOSTB focus
  class SAME outcome
  class AG,XPROJ decision
  style XB fill:none,stroke:#6B7280
```

*Figure 2. The agent's own bundle already holds the home, package, and provider layers.
`X/AGENTS.md` adds X's project layer, so reading it fills the only real gap.*

Measured on `tailnet`, rendering from inside its opened checkout:

| Content | Claude bundle for tailnet | `tailnet/AGENTS.md` |
| --- | :---: | :---: |
| Size | 8,982 B | 7,962 B |
| Project layer: core memory, `tailnet_<N>` workspaces, repos, reference index, `task_types` web | ✅ | ✅ |
| `Home: athena` line + 3 home reference notes (crontab, obsidian, tailnet) | ✅ | ➖ already in the agent's own bundle |
| Claude single-turn directive | ✅ | ➖ already in the agent's own bundle |
| "Generated from `sase/memory/`" header | — | ✅ |

To see X's exact bundle, render it from X's checkout:
`(cd "$P" && sase instructions render -f provider=claude)`. Without `-f`, the
`provider` fact defaulted to `codex` here.

## 3. The gaps

| # | Gap | Evidence | Effect |
| --- | --- | --- | --- |
| 1 | **Advisory only** | The hint is a stderr line. The skill says "before *editing*", so a read-only look can skip it. The repo-open log records the open, not whether the file was read. | X's core memory and reference triggers can go missing without anyone noticing. |
| 2 | **Reference reads use the cwd's project** | Figure 3. `sase memory read fleet_alerting.md` fails from the host checkout; `-p tailnet` works. | An agent that does exactly what X's `AGENTS.md` says still gets "memory file does not exist". |
| 3 | **Hint is wrong for Claude** | It says the file "is not loaded automatically from here", but Claude sometimes loads it. | Possible double load (~2K tokens). Minor. |
| 4 | **No `AGENTS.md`, no hint** | `sase-bob` is a SASE project with no `sase/memory/`. | Harmless today: there is no project memory to miss. |

```mermaid
---
title: "Why do X's reference reads fail from the host checkout?"
accTitle: "Cross-project memory read"
accDescr: "sase memory read infers the project from the current directory, so X's notes are not found from the host workspace unless -p X is passed."
---
sequenceDiagram
  autonumber
  participant A as Agent (cwd: host)
  participant M as sase memory read
  participant X as tailnet memory
  Note over A,M: tailnet AGENTS.md lists fleet_alerting.md
  A->>M: read fleet_alerting.md
  M-->>A: does not exist (searched host)
  A->>M: read -p tailnet fleet_alerting.md
  M->>X: resolve in tailnet
  X-->>A: note body, audited
```

*Figure 3. `sase memory read` finds the project from the current directory. An agent
in the host checkout that follows X's instructions word for word gets an error until it
adds `-p X`, and nothing tells it to.*

## 4. Recommendations

1. **Make the hint SASE-aware (small).** If the opened checkout has `sase/memory/`,
   print the project name, "read `AGENTS.md` now", and the
   `sase memory read -p <project> <note>` form. Change "is not loaded automatically" to
   "may not be loaded automatically". Code: `_maybe_print_agents_hint`.
2. **Fix the two skill sources (small).** In `src/sase/macros/skills/sase_repo.md`,
   change "before editing" to "before reading or editing" and mention `-p`. In
   `sase_memory_read.md`, add: "For an opened project's notes, pass `-p <project>`."
3. **Later, and only with evidence: an audited project-layer read.** For example,
   `sase instructions render -p X --layer project`, logged like a memory read, so a
   miss can be counted. Per `decisions:corpus-before-mechanism`, wait until transcripts
   show agents skipping the hint.

**Not recommended:**

- **Injecting X's bundle on open.** Bundles are frozen per invocation and delivered
  exactly once (`decisions:instructions-per-invocation`). A second one mid-turn would
  repeat the home, package, and provider layers and break that invariant.
- **Printing `AGENTS.md` to stderr.** It would cost about 8 KB on every open, repeat
  opens included.

**What an agent can do today:**

```bash
P=$(sase repo open tailnet -r "<why>")   # stderr names $P/AGENTS.md
cat "$P/AGENTS.md"                       # tailnet's project layer
sase memory read -p tailnet fleet_alerting.md -r "<why>"   # its reference notes
(cd "$P" && sase instructions render -f provider=claude)   # exact would-be bundle
```

## Sources

- `src/sase/main/repo_handler_open.py:246` — `_maybe_print_agents_hint`; commit
  `772f3f1996` (bead `sase-165.3`); plan `plan:202609/sase_core_p0_agent_maintainability.md`.
- `src/sase/llm_provider/instruction_delivery.py:259` (`sase_owned_instruction_paths`),
  `_claude_instruction_delivery.py:35` (`claudeMdExcludes`), `codex.py:306`.
- Decisions: `instructions-per-invocation`, `readable-agents-md`,
  `corpus-before-mechanism`.
- Checks run 2026-12-21 in workspace 15: `sase repo open tailnet` (stderr hint),
  `sase instructions render -j/-f provider=claude` from the tailnet checkout,
  `sase memory read [-p tailnet] fleet_alerting.md` from both directories.
- Claude transcript (sase_13, 2026-12-20): `nested_memory` attachment for
  `sase/repos/linked/sase-core/CLAUDE.md`.

### Glossary

- **Instruction bundle**: the frozen, per-invocation render of package, home, and
  project memory that one SASE agent run receives through its provider adapter.
- **`AGENTS.md`**: the committed, readable render of a project's `sase/memory/` notes,
  plus a byte-identical `CLAUDE.md`. SASE-launched agents in that project get the
  bundle instead.
