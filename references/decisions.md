# Decision rules

## Patch windows
Managed applications: wait at least seven days from first observation of the specific remediation target (one complete weekly cycle). Windows monthly cumulative updates: retain 30-day grace. Use original first-seen dates, not draft creation dates. Do not reset age when consolidating eligible findings into a newer compatible installer. Do not add under-age findings to eligible attachments merely because the same installer fixes them. Existing same-target tickets can be updated with current evidence. Unsupported OS/software and configuration remediation are not newly released patches; assess separately.

Use operator-provided maintenance windows, approval policies and reboot rules. Do not assume a schedule or authorize reboots.

Bypass grace only for verified applicable active exploitation requiring out-of-cycle action. Check current CISA KEV and vendor advisories, distinguish exploitation attempts, PoC and confirmed exploitation; verify exact affected product/version. State CVE, source URL, check date, and why exception applies in ticket body. Do not equate exposure with compromise. If intelligence unavailable, disclose; do not claim no exploitation.

## Scope and movement
Freeze existing ticket's target version and product/platform/channel. Same target updates; higher target starts separate cycle when eligible. Consolidate compatible NEW drafts using a verified fixed release that addresses all eligible findings, preserving runtime major branches, browser channels, OS families, and vendor-owned embedded dependencies. Do not replace embedded libraries directly without vendor guidance. Preserve original plugin IDs, thresholds and evidence. Avoid numerical comparison across incompatible version schemes. Missing version/path is not proof of applicability.

Compute previous and current unique asset sets per exact scope; persistent=intersection; new=current minus previous; no longer detected=previous minus current; net=current count minus previous count. Distinguish verified fixes, observed without finding, stale evidence and not observed. Do not label all disappearances remediated. If no baseline, leave previous and movement unknown. Counts across tickets overlap.

For reboot-required findings, allow one scan cycle of grace for newly detected assets; update with persistent eligible assets and report duration from first seen. Keep newly detected assets separate.

## Closure
If zero current findings, prepare closure comment with evidence and qualifications. If operator policy permits administrative closure for transient VDI/offline assets, recommend it when appropriate, noting unobserved assets and no confirmed patch, and create a new ticket if exposure returns. If older active evidence on a known persistent asset or a contradictory third-party finding exists, require verification or update instead of unconditional closure. Do not close cloud or unrelated tickets from VM absence. Skip already closed tickets. Missing Halo status requires a check before submission, not a blanket Review classification. Never close a scope with remaining applicable current findings.

## Lifecycle
Inspect Asset_Inventory.csv and Windows_11_24H2_Candidates.csv if available; distinguish fresh OS evidence from mere reachability. Windows 11 build 26100 maps to 24H2, 26200 to 25H2; confirm OS family and edition, not build alone (Server can share build). Home/Pro 24H2 ended servicing 2026-10-13; Enterprise/Education 24H2 follows separate lifecycle (2027-10-12). Verify current vendor lifecycle dates and supported upgrade targets. Unknown edition is a verification item. Track prior candidates without fresh OS evidence separately. Confirm edition changes with the authoritative inventory. Apply equivalent lifecycle checks to other OS/runtime branches using current vendor sources. Separate lifecycle from monthly KB remediation.
