# SASE blog section 6: critique and ranked changes

> **Research query:** Review and critique the section immediately above the
> Conclusion in `sase_blog_contents.md`, using the same approach as the conclusion
> critique. End the analysis with a ranked list of recommended changes.

**This section has a good argument and needs more work than the Conclusion.** Keep
the provocative thesis, the practical tooling paragraph, and the personal landing on
“Product Engineer.” Correct one factual mismatch, then make the boundary between
experience and prediction clearer. The weakest sentence is “Follow that chain far
enough and you reach the master factory”: the preceding paragraph describes a way to
improve factories, but does not establish that the process reaches that endpoint.

## Scope and editorial intent

This reviews `## 6. What's left for Software Engineers?` as read on 2026-12-13:
five prose paragraphs, approximately 428 words, plus three footnotes. The complete
draft's SHA-256 was
`45b173dcceaa4aa5d7a3ff78e3b6675475d7737567393e85ac49da751ef386b7`.
I read the surrounding sections, the three linked record notes, your December 12
annotations, and the earlier master-factory and annotation-merge reports. I checked
both linked publications and reproduced the historical commit-marker counts.
Nothing in the vault was edited.

Your annotations matter here. You wanted the bold thesis, the distinction between
engineering and product management, the paragraph about technical expertise still
being needed, and the RSI joke. You also asked whether the self-hosting sentence
should go because SASE has never built a successor from scratch. This critique
preserves those choices while taking that last concern seriously. No accepted SASE
architectural decision from the decisions roster governs this editorial question.

## What works

**The section earns its own heading.** It moves from a year of building a tool to a
question about the profession. Separating it from the Conclusion lets that section
finish the personal story without also carrying the whole prediction.

**The emotional progression works.** “Somewhat depressing” becomes “a silver
lining,” then a difficult long-term question, then a title you could accept. That
matches the introduction's concern about identity without repeating its wording.

**The tooling paragraph is the strongest part.** It gives the reader something
concrete between the sweeping thesis and the speculative ending. Keep its purpose:
explaining why engineering expertise still matters. Your earlier annotation
explicitly rejected turning it into advice about starting over or being VCS-agnostic;
there is no reason to bring that material back.

**The code-review example makes the thesis intelligible.** It shows what work moving
into a factory could look like. The short fragments before it give the paragraph
pace. A longer catalogue of disappearing tasks would weaken it.

**The humor belongs.** The RSI parenthetical and the engineer celebration are
consistent with the opening's money emoji. I would keep both. The previous research
debated the RSI joke, but your explicit request to include it is a better guide than
an abstract rule about solemnity.

## What needs work

### The self-hosting sentence uses the wrong starting date

The body says “nearly every commit it has received since June 2026.” The footnote's
measurement starts on **June 27**, not June 1. At the footnote's pinned revision,
`bb33511081`, I reproduced these counts:

| Starting date, midnight America/New_York | Commits with `SASE_AGENT=` | All commits | Marked share |
| --- | ---: | ---: | ---: |
| 2026-06-01 | 7,980 | 9,899 | 80.61% |
| 2026-06-27 | 7,980 | 8,331 | 95.79% |
| 2026-11-01 | 725 | 728 | 99.59% |

The footnote's numbers are right. The body needs **“since late June 2026.”** The
existing publish-day remeasurement reminder should stay. These counts establish
recorded agent provenance; an unmarked commit is not proof of human authorship.

### Improving factories does not establish a final factory

The compiler analogy helps readers understand a development loop. It does not explain
why repeated improvement must produce one factory that works across companies and
domains, or why such a factory would ever be finished. A reader can accept every
example in the section and still expect many specialized factories needing continued
engineering.

That is the most consequential gap in the argument. You begin with “I think” and
“may,” but “Follow that chain far enough and you reach the master factory” suddenly
states the endpoint as inevitable. “Once it exists” then treats the unresolved step
as settled.

Keep the idea as a thought experiment. For example:

> If that process ever produces something like a master factory, the expertise that
> matters most may be the domain knowledge we bring to it: knowing our users, our
> product, and our market, and encoding that knowledge in its plugins.

This also narrows “the only expertise that keeps its value.” A reusable factory does
not by itself imply that maintaining it, evaluating it, or making technical
tradeoffs stops being valuable. If the stronger claim is essential, name its
assumption: the hypothetical factory must be able to absorb those engineering
responsibilities too. A citation about today's coding tools cannot establish that.

### The self-hosting evidence is useful, but “a small version of this” is ambiguous

“This” points back to a compiler compiling itself, factories producing better
factories, and the eventual master factory. The commit statistic supports the
narrower observation that agents launched through SASE do most of its recorded
implementation work. It does not measure whether those commits improve SASE, whether
agents choose the improvements, or whether a successor has been built.

Your footnote correctly preserves human direction, but the body is where readers
need the distinction. Your annotation asking about the absence of a from-scratch
successor is still only partly answered by “a small version.”

I would keep the statistic and give it a more precise introduction:

> SASE already helps me improve SASE: nearly every commit it has received since late
> June 2026 was made by an agent it launched.[^self] That's a human-directed loop,
> but it's the loop I want to push further.

Then keep the sentence about building the next SASE and the RSI joke. “The next
SASE” can remain an ambition; it should not sound like a successor already exists.

### The role distinction is useful; its historical absolutes are distracting

You explicitly mean work traditionally assigned to engineers rather than PMs. Keep
that distinction. But “uniquely needed,” “traditionally never assigned,” and
“Talking to users was never one of those jobs” invite a debate about exceptions in
job descriptions. Engineers have never had exclusive possession of every listed
activity, and talking to users can involve technical judgment as well as product
judgment.

A tighter opening preserves your point:

> By “only,” I mean the technical work traditionally assigned to Software Engineers
> rather than Product Managers. Writing the code. Reviewing it. Debugging it.
> Shepherding it into production. Talking to users doesn't distinguish the roles;
> a good PM was always doing it too.

There is a deeper question underneath the wording: when an engineer checks a plan,
makes a tradeoff, or rejects an agent's output, is that building the factory or
operating it? If both count as factory building, the thesis risks covering nearly
everything and explaining less than it first appears to.

One sentence can help state the intended movement:

> The shift I mean is from doing each piece of technical work ourselves to building
> and supervising the systems that do it.

Use that only if supervising the factory is within your intended claim. Otherwise,
the continuing supervision in your examples is an objection the section still needs
to answer. The bold thesis can stay a provocative prediction; the examples support
a changing role more directly than they support its exclusivity.

The same issue appears in “That sounds a lot more like product management than
engineering to me.” The words “to me” appropriately make it personal. If the sentence
still feels too dismissive of domain-heavy engineering, try “That sounds closer to
product management than the kind of engineering I started out doing.” This is an
optional refinement, not another required hedge.

### The master factory needs its planned introduction

The current draft first uses “the master factory” here without defining it. Earlier
research established that you mean an idealized factory usable across businesses,
with domain knowledge supplied through plugins. A new reader cannot infer that full
meaning from the name alone.

This is a known draft dependency. Your project note already has
`^define-master-factory`, requesting an introduction definition and the reference to
*The Master Algorithm*. Complete that task before polishing this section again.
Do not add a second definition here. The important requirement is that readers
understand both the generality of the proposed factory and why plugins matter.

### The scale forecast outruns the personal evidence

“When agents write the code, even a one-person project runs into monorepo problems in
months” is strongest as your experience. “Small teams are about to need” then
generalizes it to a very broad group. The post is more persuasive when readers can
tell where your experience ends and your forecast begins.

Consider:

> On SASE, agents brought me up against monorepo problems in months. I expect more
> small teams to need the kind of tooling once reserved for much larger engineering
> organizations.

You can retain the named-company comparison and its footnote if you prefer the
current rhythm. The useful change is “I expect more small teams,” which makes the
scope and the speaker clear.

## Source checks and their limits

- **Anthropic:** The team size, five-month work, assessment of Claude's coding, and
  continuing need for engineering judgment are supported. The post also emphasizes
  that its workload and token resources are unusual and its replacement is unsuitable
  for general use. It supports the expertise paragraph, not a universal adoption
  forecast. See [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control),
  especially “What we learned” and “Contributing to the wider ecosystem.”
- **Gill:** The publisher's takeaway 6 supports the move toward reviewing plans and
  results. The same article describes CodeRabbit's spending and approach as unusual.
  This is an attributed example of changing review practice, not evidence that human
  review has disappeared throughout the industry. See
  [Software factories and code reviews with Harjot Gill](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews).
- **Podcast timestamps:** I did not independently listen at 18:44 or 25:15. Earlier
  research derived them from a machine transcript and advised an audio spot-check.
  The publisher's chapter list is not precise enough to establish a correction. I
  found no new citation error to report here.
- **Commit counts:** Independently reproduced at the exact revision in the footnote,
  with explicit midnight `-04:00` cutoffs. The date mismatch above is a new, concrete
  correction. This was a historical check, not a replacement publish-day measurement.

## What I would leave alone

Keep the heading, the five-paragraph structure, the silver-lining transition, the
bold thesis with “may,” and the Product Engineer ending. The last paragraph's joke
answers the introduction's identity concern and sets up the Conclusion's final
sentence. “I bet it sticks” clearly reads as your bet; it does not need to become an
industry survey.

I would not add a literature review, another example company, a Scion explainer, or a
longer inventory of remaining engineering tasks. Nor would I replace your thesis
with the uninteresting observation that engineers will use different tools. The
useful revision makes the strong claim easier to assess, rather than making it
impossible to disagree with.

After the date correction and the argument repairs, finish sections 1–5. They are
still TODOs. The next whole-draft review should ask whether they actually demonstrate
the factory-building work that section 6 draws its conclusion from.

## Research trail

- Live source: `~/bob/sase_blog_contents.md`, hash and scope above.
- Author intent: `bob ref show ref/notes/sase_blog_contents_261212.md -c -f markdown`
  and `bob ref show ref/chat/sase_blog_master_factory_conclusion.md -c -f markdown`.
  The December 13 draft reference currently has no annotations.
- Record notes: `swes_only_build_factories_now`, `monorepo_tools_are_trending`, and
  `recursive_sase_improvement` under `~/bob/sase_blog_zettel/`.
- Existing definition task: `~/bob/sase_blog_v1_draft.md#^define-master-factory`.
- Prior context, read through audited artifact reads:
  `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion__final.md`,
  `research:202612/sase_blog_conclusion_annotation_merge/sase_blog_conclusion_annotation_merge__final.md`,
  and `research:202612/sase_blog_conclusion_critique/sase_blog_conclusion_critique.md`.
  Earlier reports supplied editorial history; current claims above were assessed
  against the live draft and primary publications.
- Git method: `git log bb33511081 --since=<explicit-cutoff> --format=%B%x00`;
  split on NUL, count nonempty messages, and count those containing `SASE_AGENT=`.

## Ranked recommended changes

1. **Change “since June 2026” to “since late June 2026.”** The 96% figure starts on
   June 27; the share with markers from June 1 is about 81%. This is the only
   definite factual correction found.
2. **Make the master-factory endpoint conditional.** Replace “Follow that chain far
   enough and you reach…” / “Once it exists…” with “If that process ever produces
   something like…”. Narrow “the only expertise that keeps its value” to the
   expertise that matters most, or explicitly state the stronger assumption it
   needs. This repairs the argument's largest unsupported step.
3. **Describe the SASE example as a human-directed development loop.** Keep the
   statistic and the RSI joke, but replace the ambiguous “a small version of this.”
   Recorded agent implementation is evidence of self-hosting, not of an autonomous
   successor or inevitable convergence.
4. **Tighten the SWE/PM distinction and clarify what factory work includes.** Use
   “traditionally assigned” rather than historical absolutes. Say whether building
   the factory includes supervising it; the answer determines how well your examples
   support “ONLY.” Keep the thesis's force and the user-work distinction.
5. **Finish the existing master-factory definition task in the introduction.** Its
   generality and plugin model are prerequisites for this section's last two
   paragraphs. This is a draft dependency, not a request to expand section 6.
6. **Qualify the scale forecast.** Anchor the monorepo lesson in SASE and change the
   broad prediction to “I expect more small teams…”. This is lower priority: the
   paragraph's purpose, examples, and citations already work.
