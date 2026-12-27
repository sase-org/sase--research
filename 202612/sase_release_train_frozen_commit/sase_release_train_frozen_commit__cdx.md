# Let SASE ship while master moves

Independent research for sase-264 · cdx · 27 December 2026

**Yes, finish the release train. Freeze the source and versioned commit before the expensive tests.** Keep the existing qualification, installation, PyPI upload and recovery machinery, with repairs below. Let the steward authorize a tag on the frozen commit. Treat integration into a newer master as a separate operation. Keep automatic cuts off for the first supervised publication.

There are two independent reasons to make this change. The current selection rule can keep discarding suitable releases indefinitely. Even if a maintainer got a quiet window today, the current workflow could upload the package successfully and then fail to confirm it. I reproduced errors in the confirmation path. **Do not merge and cut the observed head of [PR #327](https://github.com/sase-org/sase/pull/327) as it stands.**

## What the request means

I read the linked Bob reference *PR-only mode for sase and bob-cli* (saved source `pr_only_mode_go_no_go`, sections “Short answer” and “Where to begin”). The operational problem is having to hold agents while shipping. A release should progress after later pushes, including pushes that advance the required Rust commit. PR-only development, a merge queue, changes to Bob and a general CI redesign are outside this task.

### Adjustments I recommend

- **Success requires two observable outcomes.** First demonstrate that new master commits cannot change the chosen release or invalidate its evidence. Then attach public PyPI evidence for the first actual SASE release under the new path. A workflow deployment or rehearsal alone leaves the task incomplete.
- **Treat 0.20.0 as a likely allocation, subject to a fresh check.** Preserve all used, abandoned and yanked version numbers. Keep the current pre-1.0 version policy and the UTC cadence. Allow a day with no eligible release. Human authority to make one cut should be independent of permanent unattended authority.
- **Freeze before testing but qualify the actual tag.** Use one branch rehearsal for the initial migration and for changes to the release machinery. Rehearsals are diagnostics. Only the sealed tag generation supplies upload evidence. Never require quiet master throughout either run.
- **Separate publication from confirmation.** “Bytes visible on PyPI”, “usable on both platforms”, “GitHub release public” and “evidence attached” are separate facts. Report partial success accurately. The research itself made no production changes.

## What I observed

Snapshot at approximately 22:51 UTC, 27 December, on [SASE `c77b5e9e25`](https://github.com/sase-org/sase/tree/c77b5e9e253d77d0888c2f11b932a7cef791a9b3) and [sase-core `37a8d4d9d`](https://github.com/sase-org/sase-core/tree/37a8d4d9db04195c418d2d6855bc80f7b5ed25c9). I examined local Git history, read-only GitHub metadata and job logs, PyPI's live API and the downloaded distributions. Refresh all live facts at admission.

| Evidence | Consequence |
| --- | --- |
| [PyPI project JSON](https://pypi.org/pypi/sase/json) reported [0.18.1](https://pypi.org/project/sase/0.18.1/), published October 25, with `sase-core-rs==0.42.6`. Both [0.19.0](https://pypi.org/pypi/sase/0.19.0/json) and [0.20.0](https://pypi.org/pypi/sase/0.20.0/json) returned HTTP 404. | The checkout version, release manifest and generated docs banner say 0.19.0. They describe a version allocated in Git. The last public upgrade baseline is 0.18.1. |
| GitHub draft ID 442185745 is titled `[ABANDONED] v0.19.0`, with its generation-1 abandonment observation. [Stash log](https://github.com/sase-org/sase/actions/runs/43224322324/job/131204532836) shows the upload glob included the `dist` directory. [Exercise attachment](https://github.com/sase-org/sase/actions/runs/43224322324/job/131205684663) also failed. | Leave that tag alone. Current stash code enumerates the two files explicitly. A historical tag runs its historical workflow. Include the changes since the last **public** version when explaining the next release, including the 475 commits from 0.18.1 through 0.19.0. |
| [PR #327](https://github.com/sase-org/sase/pull/327) proposed 0.20.0 at `11db3e2829`. Its six-file diff starts from `314a642d83`. Title, prepare and core smoke passed. [Prepare](https://github.com/sase-org/sase/actions/runs/52162532419/job/161298581331) and [smoke](https://github.com/sase-org/sase/actions/runs/52162532419/job/161298581573) actually checked out `ea06ca4c`, GitHub's temporary merge. | These are admission checks. They establish neither a complete test run on the release head nor what a later merge would contain. This is [documented PR checkout behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request). |
| [Steward tick](https://github.com/sase-org/sase/actions/runs/52171209595/job/161326511625) was green but reported `waiting` and dispatched a stale-head refresh. Its merge variable was empty. The repository variable lookup returned “not found”. [Release Please](https://github.com/sase-org/sase/actions/runs/52171743132/job/161328215468) left #327 unchanged and [sync](https://github.com/sase-org/sase/actions/runs/52171743132/job/161329139621) had nothing to change. | This is a live example of a refresh with no progress. At the tick's SHA `9656c6a48`, the new commit changed a test and the source pin was unchanged. Switching on merge authority alone cannot fix this. |
| [Master Gate](https://github.com/sase-org/sase/actions/runs/52172468038) passed for the checkout. A [recent Full CI](https://github.com/sase-org/sase/actions/runs/52155584943/job/161284740225) on a different SHA failed a 3.13 admission test. The [last observed rehearsal](https://github.com/sase-org/sase/actions/runs/50453492856) failed blocking 3.14 tests as well as advisory visual testing. | A stable target can still fail. Investigate failures on the selected candidate. Those older failures do not establish that the next one will fail. |

### Two checks on the race

**Time.** The last three December branch runs lasted 89m42s, 86m47s and 118m52s ([Dec 19](https://github.com/sase-org/sase/actions/runs/50453492856), [Dec 18](https://github.com/sase-org/sase/actions/runs/50231485257), [earlier Dec 18](https://github.com/sase-org/sase/actions/runs/50210213481)). In the 14 days ending at 22:51 UTC I counted 439 first-parent commits through the checkout. Median adjacent gap was 30.0 minutes. For a uniformly chosen start, only **20.8%** of fully observable 90-minute windows had no subsequent commit. I sorted Git committer times, included the two window boundaries and divided the sum of `max(gap − 90m, 0)` by `14d − 90m`. Commit times approximate pushes. This measures exposure to churn, not the probability of CI success or a coded 90-minute merge requirement.

**Content.** I simulated integrating #327 with `git merge-tree --write-tree` using a temporary object directory. It merged cleanly. The resulting tree `43f5a220ff` differed from the candidate tree `caf87bbb69` by **87 files**, 3,971 insertions and 393 deletions. The public dependency stayed at 0.47.4 while the required source revision changed.

| Tree | Source pin | Is pin an ancestor of core tag v0.47.4? |
| --- | --- | --- |
| PR head | `11490581e7` | Yes |
| Simulated merge onto `c77b5e9e25` | `37a8d4d9db` | No |

I used `git merge-base --is-ancestor` in sase-core against the tag peeled to `0332f49488`. All five [published core files](https://pypi.org/pypi/sase-core-rs/0.47.4/json) were live and their SHA-256 values matched the PR lockfile. A clean merge and green PR checks can thus produce a release that fails containment. The distinction matters even when no file conflicts.

## Where to change the design

The [runbook](https://github.com/sase-org/sase/blob/c77b5e9e25/docs/contribute/release-train.md) already describes a strong back half. [`release.yml`](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release.yml) has release, resume and rehearse modes. [`release_candidate`](https://github.com/sase-org/sase/blob/c77b5e9e25/tools/release_candidate) binds the build, tree, core, wheel and sdist to a generation. Preserve the [qualification inventory](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/release-qualification.json), attempt-aware evidence, published-core tests, clean wheel and sdist exercises on Linux and macOS, upgrade legs, resumable upload and confirmation.

The problem starts **before the tag**. [`_release_watch_facts.py`](https://github.com/sase-org/sase/blob/c77b5e9e25/tools/_release_watch_facts.py#L1170-L1288) compares the PR branch with current master, flags divergence and pin drift, and substitutes the merge SHA for the merged PR head. [Rust policy](https://github.com/sase-org/sase-core/blob/37a8d4d9db/crates/sase_core/src/release_steward/policy.rs#L711-L1104) responds with a metadata refresh, checks today's core health, current master gate, exact latest suitable core and cadence, then offers a merge. [The executor](https://github.com/sase-org/sase/blob/c77b5e9e25/tools/_release_watch_actions.py#L60-L100) rechecks and uses `--match-head-commit`. GitHub's [merge precondition](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request) guards the PR head. Master can still advance. The current decision does not require a successful branch rehearsal. A human relying on one has a stronger expectation than the software enforces.

| Approach | Judgment |
| --- | --- |
| Hold agents, retry more often, enable `always-update`, or add a merge queue | Holds and retries may rescue one release. More refreshes can increase churn. A queue addresses integration safety, while the release still needs an identity independent of master. |
| Relax `stale_head` and let Release Please tag the merge | Small diff, fails the observed 87-file counterexample. Qualifying only after merging would discover mistakes after consuming a version and could repeatedly chase an unpublished core. |
| Create a permanent release branch and maintain divergent products | Isolates tests, but adds backports, second-branch policy and release-note reconciliation. No evidence SASE needs parallel supported lines. |
| Freeze one versioned commit, tag that commit and integrate metadata separately | Best fit. Costs one durable selection record, explicit tag ownership and a tested history boundary. Keeps current master development and most of the delivery machinery. |

### One release with three different commit identities

Use the principle in bob-cli's `decisions:release-bumps-merge-back` and `tools/release/integrate_bump.py`. Its release-plz changelog behavior is specific to that tool. SASE uses Release Please.

```text
                     later work          integration
master       ... S ───── A ───── D ───────── M ───── E
                  ╲                         ╱
release            B ──────────────────────╯
                   ↑
                 tag vV
```

1. **Admit S once.** When no train needs recovery and cadence permits, snapshot the first-parent history of trusted master. Choose the newest eligible commit with at least one unreleased change, green per-SHA Master Gate, required CI freshness, and a complete public core containing its own source pin. Bound the search by the previous cut and an explicit age budget (start with 48 hours, report what was skipped). Never step behind a required fix, veto or workflow migration. If none qualifies, name the blocking revision or core and wait. Prefer the normal 07:41 UTC core cut. Keep the existing limit on extra authorized cuts and the 09:00 UTC SASE window. Do not infer a successful core publish from a green heal run.
2. **Create B once.** Generate the version and changelog against S. Apply only the approved metadata changes and reconcile the exact core, lock and generated output. Today the six paths are `.release-please-manifest.json`, `CHANGELOG.md`, `pyproject.toml`, `src/sase/__init__.py`, `uv.lock` and the release announcement. Validate allowed fields and lock changes, not just filenames. Protect an immutable non-version branch such as `train/<cut-id>` at the resulting commit. Require all new cuts to include the train fixes, so an older green commit cannot silently select an obsolete workflow. B can be the tip of multiple metadata commits. Verify its ancestry and full diff from S. Preserve the release PR for review. Its refreshes must never move the selected branch.
3. **Record the cut durably.** Reserve one slot with create-if-absent semantics, for example a protected ref per UTC slot pointing at S followed by the unique frozen ref at B. Store a machine-readable record keyed by slot with S, B, tree, previous published boundary, allocated V, source pin, chosen core tag SHA and inventory hashes, check identities, PR if any and the authorization. The refs and validated record survive runner loss. Same identity is a no-op, conflicting records block. Record skipped or abandoned attempts explicitly. Stop the scheduled metadata writer from rewriting an active cut. Recheck the reservation before every mutation. Serialize the short writer jobs together. Per-ref concurrency alone cannot prevent two different versions being started.
4. **Prove B.** Run the release metadata checks and core smoke explicitly on B. Adapt [`ci.yml`](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/ci.yml#L858-L908), which currently keys smoke on one branch name. Keep PR title checks for PRs. For this first cut dispatch `rehearse` on the stable branch, require the run head SHA to equal B and inspect the actual evidence. Demonstrate a subsequent master push while B stays fixed. No probe results count. Later master failures and newer core releases are independent signals. Still block on a withdrawn dependency, changed ref, unauthorized source, explicit hold or relevant regression in B.
5. **Integrate B without switching targets.** After preflight, integrate B into current master as a two-parent merge M, with moved master first and B second. Use an existing matching PR with an exact head guard if available, or a dedicated integration PR. Verify S remains an ancestor, keep intervening changes and the newer development pin, inspect the resulting metadata and run normal master checks. Handle conflicts explicitly before tagging. A direct integration implementation must refetch and recompute a bounded number of times using [fast-forward-only ref updates](https://docs.github.com/en/rest/git/refs#update-a-reference). A retry never retests a different release. If master moved past the public core, keep the current source-build development contract. The public package is built only from B.
6. **Authorize exactly one tag and draft at B.** Preflight tag uniqueness, PyPI absence, held state and the cut record. Use one writer, a create-only tag and an explicitly targeted draft. Read back the peeled SHA and draft ID. Reconcile partial steps on restart. Record M separately. Dispatch `release.yml` at the tag, validate the run's head and observe through confirmation. Keep current generation-specific qualification and exercise gates even when rehearsal passed. A different B requires new evidence.

Keep the split in `decisions:ci-two-speed-split` and the hard core dependency in `decisions:rust-core-required`. Preserve the recent Full CI health policy at admission. Do not require `release_metrics green S` to start a release. It includes a release exercise and can create a circular prerequisite. An actual tag qualification uses the published dependency. A rehearsal, source-built Full CI or successor's green gate cannot substitute for it.

### Make one system responsible for version allocation and one for the tag

[The current metadata workflow](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/publish.yml) also creates tags and drafts. Remove that second capability before activating the new writer. The observed job ran Release Please **17.13.1**. In that revision the [merged PR SHA](https://github.com/googleapis/release-please/blob/v17.13.1/src/github-api.ts#L488-L497) becomes [the release SHA](https://github.com/googleapis/release-please/blob/v17.13.1/src/strategies/base.ts#L720-L733) and [the target](https://github.com/googleapis/release-please/blob/v17.13.1/src/github-api.ts#L681-L718). Changing only the steward's stale check leaves this behavior intact.

Use Release Please as a metadata generator. For a low-risk first cut, accept a regenerated PR head **only if** its actual base is the admitted S, every change is validated and it includes the workflow repairs. Otherwise generate against a fixed target at S. Put the generator in PR-only mode, disable the old automatic tag path and reconcile `autorelease: pending` after the new writer has verified its tag. [Merged pending PRs can suppress the next PR](https://github.com/googleapis/release-please/blob/v17.13.1/src/manifest.ts#L950-L965).

**Require a two-cut test.** [Release Please scans a linearized history until it encounters a release SHA](https://github.com/googleapis/release-please/blob/v17.13.1/src/manifest.ts#L656-L727). A stop in that order need not equal reachability subtraction. Test A committed *before* B's timestamp, D after B, and E after M. The next notes and version decision must see A, D and E exactly once, excluding B, M and everything already shipped. Compare with `git rev-list B..next-source` after filtering release bookkeeping. Include a raced breaking change. If ordering drops work, feed the explicit commit set to a pinned generator adapter (the [strategy interface](https://github.com/googleapis/release-please/blob/v17.13.1/src/strategy.ts#L35-L62) accepts commits) before enabling unattended cuts. Track the last allocated version separately from the last public coverage boundary. Avoid duplicating existing changelog sections for burned releases. Derive the docs “Latest release” line from confirmed state or label it as the development version.

## Repairs required before the first tag

These are release-path issues that a successful branch rehearsal would miss. The [workflow tests](https://github.com/sase-org/sase/blob/c77b5e9e25/tests/test_github_actions_release.py#L549-L599) check strings and ordering. Exercise the code paths against real CLI output and controlled HTTP responses as well.

| Where | Failure and repair |
| --- | --- |
| [Install matrix](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release.yml#L1216-L1266) | With the checkout's actual `sase version -j`, the workflow expression raised `AttributeError: 'list' object has no attribute 'get'`. Schema 1 returns rows with `name` and `distribution_version`. Share the parser in [`check_family_install`](https://github.com/sase-org/sase/blob/c77b5e9e25/tools/check_family_install#L215-L241), require unique SASE and core rows matching the manifest, then check health. Export isolation variables in the install step itself. [GitHub environment files](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable) affect subsequent steps. Invoke the absolute installed executable. |
| [Family canary](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release.yml#L1346-L1363) | The job installs only SASE. I passed a bare SASE plus core inventory to the real evaluator with synthetic matching expectations. It rejected all three missing plugins. Use the [existing exact-install pattern](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/install-smoke.yml#L145-L186), substituting the candidate version and explicitly installing and checking pinned `sase-github`, `sase-telegram` and `sase-research-artifacts`. Check entry points too. Run this on the sealed local wheel before upload, then from public PyPI. Retain bare installs as separate evidence. |
| [Publication decision](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release.yml#L1000-L1080) | Only qualification and exercise assets are downloaded even though the predicate supports vetoes. Reload candidate-bound holds, vetoes and abandonment immediately before upload, including resume. Refuse malformed or mismatched evidence. Any failed `curl` currently supplies an empty file list. Only a genuine 404 for a new version permits that. Retry transient errors with a bound and refuse on uncertainty. Revalidate the live sealed core as well. |
| [PyPI comparison](https://github.com/sase-org/sase/blob/c77b5e9e25/tools/release_candidate#L1060-L1113) | With the repository's sealed test fixture and matching digests on two synthetic yanked files, `confirm_pypi_files` returned `complete: true`. The steward excludes yanked files. Require project, exact version, filenames, types, sizes, digests and explicit non-yanked status. Preserve any evidence of public files when deciding whether abandonment is safe. [Exact pins can resolve yanked files](https://packaging.python.org/en/latest/specifications/file-yanking/#installers). |
| [Stash](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release.yml#L266-L347) and recovery | The build hardcodes generation 1 and the rebuild input permits overwriting assets. Disable same-tag rebuild for this rollout. Require idempotent writes or verified identical assets, the same manifest as the current tag/tree/run, and digest checks on retained bytes. Keep `skip-existing: false`. Never accept another generation's evidence. |
| [Confirmation](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release.yml#L1260-L1395) | Both matrix artifacts currently contain the same manifest filename, including on failure. The finalizer downloads them together without validating two results, and records confirmation after un-drafting. Write distinct OS verdicts with versions, health, run/attempt and candidate ID. Validate both explicitly. Poll registry visibility before attempting public installs, retry bounded CDN lag and attach proof before making the release public. Test that advisory failures cannot silently skip downstream confirmation under [Actions' default success condition](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions). |

### Publication authority and recovery

The [0.18.1 wheel provenance](https://pypi.org/integrity/sase/0.18.1/sase-0.18.1-py3-none-any.whl/provenance) names `sase-org/sase`, workflow **publish.yml**, environment **pypi**. The uploader now lives in **release.yml**. The GitHub environment allowed master and `v*` tags at inspection. I could not verify private PyPI publisher settings from public data. Before tagging, have a maintainer verify the [Trusted Publisher tuple](https://docs.pypi.org/trusted-publishers/adding-a-publisher/) for `sase`, owner `sase-org`, repository `sase`, workflow `release.yml`, environment `pypi`. Use [protected environments](https://docs.pypi.org/trusted-publishers/security-model/), restrict production to approved version tags, and give only the production upload job OIDC write access. The current rehearsal shares the token-capable job. Separate the planner, uploader and GitHub release writes. Pin privileged actions to [reviewed revisions](https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions). Avoid adding a long-lived PyPI secret.

The [existing live steward](https://github.com/sase-org/sase/blob/c77b5e9e25/.github/workflows/release-steward.yml) runs scheduled ticks with `--live`. The missing merge switch suppresses automatic merges and extra core cuts. **It is not a publication stop switch.** Existing tagged trains can still be dispatched. Bind the first production authorization to the specific cut and preserve an independent emergency stop checked at the final upload boundary. Never rely on a schedule as a timer. I counted 29 scheduled starts, including four cancellations, in the seven days ending at the snapshot despite the 15-minute expression. [GitHub documents delays and drops](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). Dispatch explicitly on completion or operator request and reconcile on schedule with the same idempotency key.

| Observed state | Action |
| --- | --- |
| New master, newer core, refreshed PR, or restarted steward | Continue the stored cut. Reject a moved frozen ref, missing public dependency, mismatched tag, multiple active cuts or unreadable critical evidence. |
| Red required tests or missing exercise evidence | Block. Preserve the current narrowly classified one failed-job retry. On permanent failure before any public files, mark the allocated tag abandoned and fix forward. Never move a tag. |
| Sealed and approved, no files or one identical file | Resume from verified retained bytes, uploading only the missing subset. Re-read the registry after an ambiguous upload. An extra or conflicting file stops automation. |
| All public files match, confirmation missing | Run a bounded confirmation-only retry with no upload permission. [Current Rust policy](https://github.com/sase-org/sase-core/blob/37a8d4d9db/crates/sase_core/src/release_steward/policy.rs#L462-L516) waits here. If the tag's own confirmation code is broken, use a reviewed read-only verifier on trusted master, bind the result to that tag and generation and reconcile the draft under explicit authority. Do not republish. |
| Public files are unusable | Escalate for maintainer yank and a new version under [release safety](https://github.com/sase-org/sase/blob/c77b5e9e25/docs/contribute/release-safety.md). Preserve evidence and protect the last working core from retention. |

## How to prove the next release

Attach a durable evidence bundle to the eventual implementation result and the corresponding GitHub release. Link it from the sponsoring task's return. Record the actual version-specific PyPI project page and [release JSON](https://docs.pypi.org/api/json/#get-a-release), UTC retrieval time and response, each filename, upload time, size, download URL, local and PyPI SHA-256, yank status, tag and peeled commit, cut and manifest IDs, core identity, GitHub run URLs with attempt numbers, both clean install verdicts, family result, and final public release URL. Include the [file provenance](https://docs.pypi.org/api/integrity/) and record whether it was [verified against the expected repository](https://docs.pypi.org/attestations/consuming-attestations/). Preserve evidence beyond Actions retention. Capture a public-index-only check with no local checkout, private mirror, editable install or cache on the resolution path.

This independent check takes the **already verified, pre-upload** candidate manifest as its first argument. It checks public bytes. Verify the manifest against the frozen source and workflow independently first. A manifest reconstructed from PyPI cannot establish which build was uploaded.

```python
import hashlib, json, sys, urllib.parse, urllib.request
from pathlib import Path

def require(ok, reason):
    if not ok:
        raise SystemExit(reason)

m = json.loads(Path(sys.argv[1]).read_text())
v = m["version"]
require(m["repository"] == "sase-org/sase" and
        m["tag"] in ("v"+v, "refs/tags/v"+v), "unexpected source")
endpoint = f"https://pypi.org/pypi/sase/{v}/json"
with urllib.request.urlopen(endpoint, timeout=30) as response:
    obj = json.load(response)
info, files = obj["info"], obj["urls"]
require(info["name"] == "sase" and info["version"] == v
        and info["yanked"] is False, "wrong or yanked release")
expected = {d["filename"]: d for d in m["dists"]}
require(len(m["dists"]) == len(expected) == len(files) == 2 and
        {f["filename"] for f in files} == set(expected) and
        {f["packagetype"] for f in files} == {"sdist", "bdist_wheel"},
        "unexpected file set")
for f in files:
    name = f["filename"]
    d = expected[name]
    url = urllib.parse.urlsplit(f["url"])
    require(f["yanked"] is False and url.scheme == "https" and
            url.hostname == "files.pythonhosted.org", name)
    h, size = hashlib.sha256(), 0
    with urllib.request.urlopen(f["url"], timeout=60) as stream:
        for chunk in iter(lambda: stream.read(1048576), b""):
            h.update(chunk)
            size += len(chunk)
    require(size == f["size"] == d["size"] and
            h.hexdigest() == f["digests"]["sha256"] == d["sha256"], name)
    print(name, size, h.hexdigest(), f["upload_time_iso_8601"], f["url"])
print("Verified public files for", v, endpoint)
```

I exercised this against the previous release using a baseline fixture from the observed 0.18.1 file records. Both public downloads matched. The wheel was 22,018,966 bytes (`cdf700248b9d41e598f7952796dccd69961e04f37e0124d0fe32db32bc5910f5`), the source archive 18,466,136 bytes (`13ebd28e033dccf192b942d11ed48d040519c9c31033698582bdba759b89316f`). That verifies the measurement procedure **only**. No new version was published or confirmed in this research.

## Rollout and decision tests

1. **Fix and exercise confirmation first.** Extract the real install and evidence checks from inline YAML into testable helpers. Use real CLI JSON, missing or duplicate rows, absent plugins, a yanked or additional file, 404 versus 503, swapped manifests, veto after qualification, and a lost response after each upload. Run the confirmation path against the previous public release with explicit fixture expectations and against local candidate bytes before giving a job upload rights.
2. **Prove selection and restart behavior in shadow mode.** Extend `sase-core/crates/sase_core/src/release_steward/{facts,wire,policy,train,keys,cadence}.rs` and the PyO3 binding for the frozen identity, authority, selection and recovery decisions. Coordinate the current schema v2 adapter in `tools/_release_watch_decide.py`, binding tests and `sase-core-revision.txt`. Python collects facts and executes the checked actions. Update `_release_watch_facts.py` to recognize a fresh tag by **the recorded B**, including when another PR exists. Today it can expect M or accept no matching merged head. Stop selecting new core facts for the active cut from mutable PR state. Count reservations and real abandonments in the cadence ledger. Build on `tests/test_release_watch_train_start_walk.py`, adding two concurrent ticks, changed pin, active veto, failed draft creation, duplicate dispatch, full upload without confirmation and a second simulated cut. Confirm the new binding is in a complete published core before choosing the first production source that requires it.
3. **Supervise the first cut.** Regenerate metadata including these fixes. Refresh tags, drafts, public registry, environment permissions and actual version. Demonstrate the race on a disposable fixture and log the real S, B, intervening master commits, M and tag SHA. Require passing qualification for lint and Python 3.12–3.14, all four exercise legs, the sealed exact public core and explicit production authorization. Observe one publish through independent download verification, public installs, un-draft and evidence registration. Do not mark delivery complete if any of that evidence is missing.
4. **Enable unattended cuts only after the next boundary is proven.** Make the next preview show the intervening changes exactly once. Track selection-to-confirmation time, oldest unreleased change, failed stage, time since last steward tick and any need to pause agents. A safe rollback disables new cuts while allowing a known partially published release to finish under operator control.

## Recommended solution

Finish SASE's existing train with **one durable selection, one owner of the tag, and one verifiable PyPI result**. Preserve Release Please for version and notes generation, seal and qualify the versioned commit B at its own tag, and keep master free to move through integration M. Repair confirmation before the first supervised cut. Target 0.20.0 if still available and appropriate, and deliver the exact version's public files and clean-install evidence. Defer PR-only development and broad automation changes until this works across two release boundaries.
