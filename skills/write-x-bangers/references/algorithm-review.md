# Algorithm source reviews

## 23 December 2026

The [18–23 December comparison](https://github.com/xai-org/x-algorithm/compare/706805eb64838b32149655d53aad106794f71122...7e15606a396122627075f34345461fa9090c8ac2) covers one publication, 243 files, 48,551 additions and 5,371 deletions. This was a targeted review of public code. Live assignments, label prevalence and account outcomes remain unknown.

- [Conversation rules](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/visibility-filtering/rules/levels.rs) apply [author restrictions](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/visibility-filtering/rules/author_rules.rs) to non-authors for `ReadOnly`, `Compromised`, `SpamHighRecall` and `ImpersonationHighPrecision`. [Post rules](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/visibility-filtering/rules/tweet_rules.rs) and [reply tests](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/visibility-filtering/rules/golden_corpus/conversation_reply.rs) show placeholders for spam and duplicate content. Avoid extending these outcomes to every surface or inferring how a label was assigned.
- The [reply model cutoff](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/grox/flows/reply_spam/constants.py) moved from 125,000 to 100,000. The [selector](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/grox/flows/reply_spam/classifier_simple_reply_scorer.py) compares the larger follower count of the first and last available thread ancestors using strict `>`. The other branch also scores replies.
- [Home defaults](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/home-mixer/params/param.rs) keep propagation of a quoted post's share restriction off. If enabled, the [request path](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/home-mixer/scorers/vm_ranker.rs) and [label handling](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/home-mixer/scorers/vm_ranker_engagement_labels.rs) carry only the share exclusion from the quoted post. Existing first-party restrictions still apply.
- [Service defaults](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/vm-ranker/params.rs) and [local scoring](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/home-mixer/scorers/value_model.rs) set all six new dormant in-network weights to zero. [Scoring](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/xai-value-model/scoring.rs) requires explicit in-network status for those terms. Their names alone establish no audience reactivation strategy. Rechecked [mutual eligibility](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/xai-value-model/inputs.rs), [reply weights](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/xai-value-model/weights.rs) and [cold start](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/home-mixer/scorers/author_cold_start.rs). These mechanisms predate this update.
- The [general overlay rollout](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/grox/flows/ptos/constants.py) went from 1% to 100% for [eligible video tasks](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/grox/flows/ptos/task_safety_ptos_general_overlay_video_filter.py) with a [default minimum of 64 likes](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/grox/config/config.py). This does not establish completed scans for every video or a ranking bonus.
- Reviewed the changed paths across retrieval, model training and feature preparation, scoring, safety, label storage and serving. The [new-viewer filter](https://github.com/xai-org/x-algorithm/blob/7e15606a396122627075f34345461fa9090c8ac2/home-mixer/filters/new_user_min_engagement_filter.rs) changes eligibility behind a disabled switch. Training variants, prediction caching, ad configuration and safety infrastructure supply no general copy rule.

## 7 December 2026

Reviewed the four public revisions between 25 November (`52d4598`) and 5 December (`e19d150`), covering 282 changed paths, 14,634 additions and 779 deletions. The maintained November reference was newer than the installed copy. Use the [current ranking reference](x-ranking.md) for both. [Official comparison](https://github.com/xai-org/x-algorithm/compare/52d45989090e63992ba04e4f6cfccd73bf8cc05c...e19d150d054046b0df526ebd21ac50d818167626)

### Published changes

| Signal | Previous service default | 5 December service default |
|---|---:|---:|
| Like | 0.5 | 0.708 |
| General share | 2.0 | 2.118 |
| Post click | 0.3 | 0.274 |
| Video open | 0.07 | 0 |
| Continuous dwell | 0.004 | 0.0075 |
| Click dwell | 0.4 | 0.385 |
| Video continuation after open | 0 | 0.005 |
| Profile visit time after click | 0 | 0.01 |
| Post unexplored | 0.02 | 0.015 |
| Not interested | -47.52 | -55.72 |

The 2 December publication already showed the local “not interested” change from -53.07 to -55.72 and enabled sending engagement-ineligibility labels. The 5 December publication added the service sync stamp and revised its defaults. The source history dates public visibility. It does not date rollout to an individual account. The copied-link coefficient was already 20 in both scorers at the November baseline. [2 December Home defaults](https://github.com/xai-org/x-algorithm/blob/134239ebb5283c0bc824e76800ceb1e2a0a092ec/home-mixer/params/param.rs) · [Previous service defaults](https://github.com/xai-org/x-algorithm/blob/52d45989090e63992ba04e4f6cfccd73bf8cc05c/vm-ranker/params.rs) · [5 December service defaults](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/vm-ranker/params.rs)

### Coverage and limits

- Traced each changed coefficient from defaults through the shared arithmetic and local/service consumers. Checked fresh scoring, weighted-cache reuse, conditional durations, engagement label exclusions, debiasing, and fallback. [Shared arithmetic](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/xai-value-model/scoring.rs) · [Service](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/vm-ranker/scoring/value_model.rs) · [Local fallback](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/home-mixer/scorers/value_model.rs)
- Checked cold-start language eligibility, selection and optional candidate demotion, deduplication and carousel scoring. The public defaults keep negativity demotion, content deduplication and the carousel off. [Cold start](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/home-mixer/scorers/author_cold_start.rs) · [Service scoring order](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/vm-ranker/scoring/mod.rs) · [Carousel](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/home-mixer/util/video_carousel.rs)
- Checked the reply-retrieval training configuration, score transport, shared invited-reply logic and diagnostic changes. Training loss weights, moderation decisions and trace displays have different purposes from feed scoring. The remaining model, storage, safety and serving changes were classified by path. The review used static source and had no live checkpoints, experiment assignments or account analytics. [Reply training](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/phoenix/xrex/configs/xrecsys_reply_two_tower_v2.py) · [Score transport](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/home-mixer/scorers/phoenix_scorer.rs) · [Invited replies](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/abuse-enforcement-service/invited-core/src/lib.rs) · [Timeline trace](https://github.com/xai-org/x-algorithm/blob/e19d150d054046b0df526ebd21ac50d818167626/under-the-hood/jetfuel/routes/timeline_trace.tsx)

## Archived review of 14 November 2026

### Scope and method

Official head: `590f3926e5bc33c50d9ece13953623e1e75ee595`, published 13 November 2026 at 21:42:04 UTC. Both installed and maintained copies matched the 6 November baseline `2e2295b0df598eee5aa05f9c9b458f4490c7fcbe` before editing. The complete comparison has five commits and 287 changed paths, with 24,121 additions and 13,520 deletions.

Inventory every changed path, then inspect guidance-relevant behavior, parameter consumers and defaults. This review covers all guidance categories but does not assert line-by-line review of every infrastructure change, complete behavioral equivalence of refactors, production deployment or causal effects on reach. No account analytics, live checkpoints, experiments or reach trials were available. The author's reported decline motivates the diagnostic workflow; it does not establish a cause.

### Coverage ledger

| Area | Changed paths | Treatment and limits |
|---|---:|---|
| Home Mixer | 83 | Inspect parameter diff, local/service request wiring, topic/recent-view transport, selection/filter changes, carousel, trace delivery and diversity diagnostics. Classify hydration performance rewrites, ads and frames separately; no blanket semantic-equivalence claim. |
| VM Ranker | 7 | Inspect defaults, DPP history window, greedy score reassignment and service resolution. Recheck unchanged scoring defaults and adjustment paths. |
| Phoenix | 26 | Inspect model/config changes and recent-positive history defaults; classify data loaders, CUDA, embedding transfer, ads-side inputs and export/training plumbing as infrastructure. No numerical-equivalence or deployed-checkpoint claim. |
| Phoenix rankall / strato | 3 | Inspect new AI-video self/declaration/detection indexes and window exclusions; candidate indexing is not a blanket AI-text/media penalty. |
| Candidate pipeline | 7 | Hydration/partition/selection and trace infrastructure; inspect filter consumers, without full runtime validation. |
| Visibility filtering | 115 | Inspect rule audiences, safety-level lists and diagnostic scope. Broad hydration, engine, treatment and test moves are not proven equivalent end to end. |
| Visibility client | 8 | Interface, hydration and notification plumbing; keep surfaces distinct. |
| Safety label source | 9 | Retrieval/cache infrastructure; no inferred writing reward or account diagnosis. |
| Abuse enforcement | 14 | Label-write deduplication/action control; existing rule YAML is unchanged. Do not infer a new blanket AI-writing policy. |
| Grox | 14 | Inspect multi-media safety chunking and configuration changes; no image-count or AI-assisted-writing penalty inferred. |
| SimClusters | 1 | Retrieval-job infrastructure; no keyword recipe inferred. |

### Material changes

| Change | Interpretation |
|---|---|
| Home copied-link share weight `20 → 0`; service remains `20` | Correct the two-column table. Local and service formulas differ; this does not mean external links are penalised or sharing is worthless. |
| DPP greedy-order and sliding-history support | Defaults `false` / window `0`; Home history transport also false. Describe optional score reassignment without inventing a live repetition penalty. |
| Recent-view / candidate-topic transport | Default-off. Topic annotations in request data do not establish a ranking reward or mandatory niche. |
| New-viewer ratio switch `false → true`; threshold `0 → 0.004` | Parent filter remains false; viewer age/resurrection and out-of-network candidate scope matter. Not a target engagement rate. |
| Carousel seen/medium-risk filtering turns on within module | Parent carousel remains false. CTR model is named but its switch stays false. New take-from-feed switch and not-interested weight remain inactive. |
| Optional recent-positive model history scaling/dropout | Scale `1`, dropout `0`; no default adjustment. No early-engagement timing recipe follows. |
| Trace-frame delivery and cross-page/session diversity metrics | Feature-gated diagnostics and measurements; no causal account-reach explanation. |
| `DoNotAmplify` / `MaliciousUrl` audiences become non-followers; notification spam rule changes | Eligibility rules must be read with their surfaces and labels. No blanket link penalty inferred. |
| Multi-media safety processing and label deduplication | Safety/action infrastructure; no universal carousel suppression inferred. |

### Rechecked boundaries

Shared value-model scoring and weights files, local value-model mapping, service value-model resolution, author cold-start scorer and retrieval two-tower configuration have no changes against this baseline. Home's copied-link default still maps into local scoring; VM Ranker still resolves its own default and retains `compute_value_model=true` request wiring. Cached/fallback distinctions continue to matter.

The out-of-network reply filter's changes are tests, not new eligibility predicates. Fair-share and duplicate handling change implementation; inspected predicates/grouping remain consistent with earlier guidance. Cold-start gates, author-diversity defaults and the other documented numerical scoring defaults remain as recorded. Topic/history and DPP extensions must not be confused with measurements in the diversity side effect.

No inspected source establishes a 50%-visible impression rule, optimal post length, mandatory topic exclusivity, universal link placement rule, or guaranteed recovery from a reach decline. Feed visibility is an editorial/layout preference. Use comparable post analytics to investigate performance.

### Validation

Validate frontmatter and local reference links in the installed directory. Check every pinned source-file path against the reviewed checkout and compare every table coefficient with both Rust parameter files. Forward-test ordinary drafting and reduced-reach interpretation using the edited skill. Run the existing weighted-length helper tests. Compare the maintained skill directory byte for byte after copying, excluding generated dependency directories, and disclose whether the maintained update is merged or proposed.
