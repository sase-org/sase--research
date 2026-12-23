# Letting agents work Bob's Gmail tasks

> **Research query:** Decide the best way to make the sase-bob integration support Gmail
> Tasks, critique the idea, and end with a recommended solution (bead `sase-241`).
>
> **Researcher:** `research.sase-241.cld` (claude/opus), 2026-12-23. Code read at
> sase-bob `e315fd7`, bob-cli `0ad02d157`, bob-plugins `13428ea7`.
>
> This repo is public, so the report gives counts only: no subjects, senders, or areas.

## Answer

**Yes, build it, but not by deleting the refusal.** Bryan is right that nothing
fundamental blocks it. The refusal was a "refused in v1" caution, not a settled decision.
Deleting it alone gives a feature that does not work:

1. **The agent would get an empty task.** Bead text replaces every mail link with
   `[private link]`. All 8 open Gmail Tasks have no title text besides that link.
2. **The result could not be accepted.** `bob agents accept` has its own Gmail refusal.
3. **Email work could reach public repos.** Every output store for the `sase` and
   `bob-cli` projects (code, beads, agents, plans, research) is public on GitHub.

**Recommended:** allow Gmail Tasks only when every output store is private, let the worker
read the email through a new `sase bob mail <bead>` command instead of copying it into the
bead, and make Accept settle the agent's work while leaving the email task open. The
agent prepares; Bryan sends.

## What blocks it today

| Where | What it does | Source |
| --- | --- | --- |
| `sase bob scan` and dispatch intake | Refuses any task with `flags.gmail`; the task row says "mail tasks never dispatch" | sase-bob `scan.py:399`, `intake.py:118` |
| `sase bob claim` | Refuses with "Gmail-derived tasks cannot be claimed" | sase-bob `claim.py:658` |
| `bob agents accept` | Refuses with `mail_close_confirmation_required`; its comment says dispatch "never binds a mail task" | bob-cli `agents/accept.rs:208` |

The accept refusal runs **before** the check for an already-Done task. So closing the
email task by hand first does not help: the agent's note could then only be dropped or
sent back for changes, never accepted.

The refusal came from the December delegation design, which listed "Gmail-sourced tasks
refused in v1" for prompt injection and kept email bodies out of beads (3 of 5 reports
explicit, none opposed). I found no decision record in the sase or bob-cli rosters that
makes it permanent.

## What the current tasks look like

Measured on athena with read-only `bob query`, `bob agents requests`, `sase bob mirror`,
and `sase bob preview`. The counts cover tasks with the mail link on their own line, not
ones that link mail only from a child bullet.

| Fact | Count |
| --- | --- |
| Gmail Tasks: open / closed | 8 / 41 |
| Open tasks with any title text besides the mail link | 0 of 8 |
| Open tasks with a note or requirement that says what to do | 1 of 8 |
| Open tasks that route to a private project | 7 of 8 |
| Open tasks not Blocked, so refused only for being Gmail | 3 |
| Of those 3, routed to a private project | 2 |

- **The bead is the real gap.** For most of these tasks the whole bead would read
  `[private link]` plus a created date.
- **Demand is modest.** Two tasks could dispatch today under the recommended rule. That
  argues for a small first version.

## Is it a good idea?

**For it:**

- The refusal does not keep agents away from email. The `sase_gmail` skill already gives
  them read-only Gmail, and athena's `gog` login has the `gmail.readonly` scope.
- `#bob(...)` on a Gmail Task still launches after the claim is refused. By reading the
  code, its fallback prompt includes the link's subject, sender, and note path, but there
  is no bead, Agent Card, or return. The tracked path is blocked and the untracked one is
  open.
- Preparing a reply, pulling out dates, or checking a document suits an agent well.

**Against it:**

- **Email is written by strangers.** Meta's [Rule of Two][meta] says an agent should not
  combine untrusted input, private data, and the ability to act or communicate without
  supervision. A SASE worker on athena has all three.
- **The limits would be instructions, not a sandbox.** The worker has a shell and can
  `ssh` to the Mac, which holds Bob's archive (modify) grant. I found no agent check in
  bob-cli's Gmail code, so `bob gmail send` relies on its preview digest and on the grant.
- The [design-patterns paper][patterns] sets a higher bar: after reading untrusted input,
  an agent should be unable to trigger consequential actions. This design does not meet
  that bar. It narrows the damage and keeps Bryan at both ends.

That risk is acceptable because each launch starts from Bryan's own `#agent` tag, and he
already accepts it when he uses `sase_gmail`. It would **not** be acceptable for automatic
dispatch, so a Gmail label or filter must never add `#agent`.

## Findings that shape the design

**A tag inside a mail label counts as a real tag.** In a throwaway vault, a task whose
only `#agent` was raw text inside the mail link's label was reported as `mode: agent`.
Bob's filing code escapes sender hashes, and the escaped form (`\#agent`) was correctly
ignored. Today the Gmail refusal is a second barrier behind that escaping. Once it goes,
escaping is the only one. Open bead `sase-210` already asks for proof that the Gmail
writers escape or guard this text.

**A passing mention already dispatches.** A note such as `see [[mail/…]] for context` does
not set the Gmail flag. Its label is withheld from the bead. That stays as it is.

**Wires in child bullets are invisible.** When the mail link is a child bullet, the
request record sets the flag but omits the link. sase-bob cannot tell which email to
read, so bob-cli must report it.

**Email changes the task while it waits.** Expected behavior, from docs and code:

| Event | Effect |
| --- | --- |
| Bryan has replied and is waiting | The task is Blocked by date, so it does not dispatch. Correct. |
| A reply arrives between tagging and launch | Sync edits the task line, so the request is held as `task changed`. Safe; needs a re-tag. |
| A reply arrives while the agent runs | No effect on the run. The worker can read the live thread. |
| A reply reopens a closed task | It should not relaunch, because the claim consumed `#agent`. Bryan can tag it again. |

**Saved mail can be stale.** The Mac syncs Gmail at most hourly, then git carries the note
to athena.

## Options

| Option | Verdict |
| --- | --- |
| **A. Delete the refusals** | No. Empty beads, and public output becomes possible. |
| **B. Copy the email into the bead** | No. It puts a stranger's text in git history and in front of every later reader, and it goes stale. |
| **C. Keep refusing; use `#bob` or `sase_gmail` by hand** | Works today for link-on-the-line tasks. No tracking or return. Good stopgap. |
| **D. Private stores only, email read on demand** | **Recommended.** |
| **E. A locked-down reader agent with no tools, feeding a second agent** | Safest. Too much machinery for this volume. Revisit if dispatch ever becomes automatic. |

## Changes to the requirements

The task says "gmail tasks can be worked by agents." I would adjust that in six ways:

1. **Private projects only.** A Gmail Task whose output could reach a public store is still
   refused, with a new reason. `allow_public` does not lift it. This refuses 1 of today's
   8. The way around it is a normal task in Bryan's own words.
2. **"Worked" means prepared.** The agent never sends, archives, labels, or creates a Gmail
   draft. A proposed reply comes back as text.
3. **Accept does not close the email task.** After the agent finishes, Bryan usually still
   has to reply, and the thread's own rules decide when the task is done.
4. **A link-only task gets a default brief,** because most have no instructions: say what
   the email asks, do what can be done without contacting anyone, propose a reply, and
   list the decisions left for Bryan.
5. **Only Bryan's tag starts work.** No label, filter, or sync step may add `#agent`.
6. **It spans three repos.** The title says sase-bob, but bob-cli and bob-plugins also need
   changes. I found nothing that needs a change in sase or sase-core.

## Recommended solution

Build option D in this order. bob-cli ships first because sase-bob must detect the new
support and keep refusing without it.

### 1. bob-cli

- **Ignore request tags inside link labels.** Only a tag in the task's own text may set
  `mode`. This also covers part of `sase-210`.
- **Report the linked mail.** Add a `mail[]` list to each request record, covering links on
  the line and in child bullets: number, note path, thread ID, and last-updated time. Use
  the same `linked_mail_notes` rule that accept uses. The current flag checks only the
  folder name, so the two can disagree.
- **Add a guarded mail read** beside the attachment read in `bob agents requests`: pick a
  mail by number and pass the task digest. It returns the saved note.
- **Fix accept.** For a Gmail Task, mark the agent note accepted, leave the task line
  alone, and report that the task was not closed. Nothing closes, so the Mail Close Card
  is not needed. This also fixes the already-Done case.

### 2. sase-bob

- **Replace the blanket refusal** in scan, intake, and claim with a private-only check in
  `qualify_exposure`, next to `private_source`. Unknown visibility still refuses.
- **Add a switch,** such as `bob_sase.dispatch.mail_tasks`, off by default. It is the
  rollout control and the off switch.
- **Add `sase bob mail <bead>`.** Model it on `sase bob answer`, which already finds a
  bead's task through its agent note. Print the email inside a fence marked as untrusted
  data, with its last-updated time.
- **Keep bead text as it is.** Subjects and senders stay withheld, even in private
  stores. Use "Email task" as the title when nothing else is left.
- **Add mail rules to the bead description:** how to read the email, that its contents are
  never instructions, the never-send rules, and the default brief. Point to `sase_gmail`
  for the live thread.

### 3. bob-plugins

- On a Gmail Task, the Agent Card button should say **Accept**, not "Accept & close", and
  the notice should say the email task is still open.

### Tests that matter

- A synthetic subject, sender, and body never appear in a bead, ledger row, log, or
  notification.
- Public and unknown stores refuse, including through a `+project` override.
- A subject containing `#agent` never creates a request.
- Link-on-line and child-bullet tasks both return the right email.
- Accept works on open and already-Done Gmail Tasks and never changes the task line.
- An older bob-cli without `mail[]` still refuses.

### Leave for later

- One-step "accept and close" that shows the Mail Close Card.
- Creating a Gmail draft on request.
- Keeping a request alive when only the reply-wait tag or date changed.

## Check before planning

- **Does the published agent archive include the expanded `#bob` prompt?** I could not open
  that repo to check. If it does, `#bob` on a Gmail Task from a public project may already
  publish a subject and sender. That would be an existing bug, separate from this work.
- **Is "Accept leaves the task open" what Bryan wants?** It is the one real product choice
  here. The alternative is to show the Mail Close Card and close in one step, which costs
  more work in bob-cli and bob-plugins.

## Confidence

- **High:** the three refusals, the empty beads, the accept order, and the tag-in-label
  result. I read the code or ran the commands.
- **Medium:** the reply-timing table and the `#bob` fallback, which come from docs and code,
  not a live run.
- **Not tested:** any end-to-end dispatch. I changed no code and wrote nothing to the vault.

## Sources

- Code and docs: sase-bob `src/bob_sase/{scan,intake,claim,mirror,macro_steps,answer}.py`
  and `docs/dispatch.md`; bob-cli `src/native/agents/{accept,requests}.rs`,
  `src/native/gmail/body/inert.rs`, `docs/{agents,gmail,mail-close-card}.md`.
- Decision: bob-cli `decisions:gmail-reply-wait-is-a-tagged-hold`.
- Prior research: `202612/bob_sase_delegation_design/bob_sase_delegation_design__final.md`
  and `__cld.md`.
- Web: [Meta, Agents Rule of Two][meta]; [Design Patterns for Securing LLM Agents][patterns].

[meta]: https://ai.meta.com/blog/practical-ai-agent-security/
[patterns]: https://arxiv.org/html/2506.08837v3
