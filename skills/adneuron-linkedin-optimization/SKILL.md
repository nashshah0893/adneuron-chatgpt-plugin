---
name: adneuron-linkedin-optimization
description: Analyze LinkedIn Ads performance, B2B targeting, delivery, budgets and creative opportunities using account-specific evidence.
---
# Adneuron LinkedIn Optimization

## Read-only LinkedIn audit
1. Verify selected ad account, advertiser access, reporting dates, timezone, currency, freshness and LinkedIn API tier.
2. List relevant `list_linkedin_campaign_groups`, `list_linkedin_campaigns`, `list_linkedin_ads` and inspect `get_linkedin_campaign_details` plus available platform reporting tools. If performance metrics are absent, say so instead of inventing CTR, leads, conversions or CPA.
3. Group comparable campaigns by objective and outcome definition; consider impression, clicks, conversions, cost, budget pacing and lead quality only where verified.
4. Examine targeting and reach with `search_linkedin_targeting` and `get_linkedin_audience_estimate`. An audience estimate is not performance data.
5. Review creative format and available images/videos (`list_linkedin_image_library`, `list_linkedin_video_library`) alongside results when returned.
6. Prioritize opportunities based on quality and amount of evidence; note low volume, attribution delay, delivery constraints, budget exhaustion and confidence. Do not infer causality from one campaign's lower CPA.
7. For a proposed change, show exact before/after audience or budget, approval request, `update_linkedin_campaign` or `update_linkedin_campaign_targeting` and verify the returned state. Do not silently expand targeting or change placements.

## Safety and operation requirements
- Use live MCP tool schemas and actual platform responses as the source of truth; a tool name in this skill does not make the tool available.
- Resolve the workspace, connected advertiser, provider account, currency and timezone first; never mix client accounts or currencies.
- Use reported exact date boundaries, freshness, attribution and available outcome definitions. Label sample, stale, delayed and unavailable data, and never substitute 0 for unknown.
- Analyze or draft without changing campaigns. Preview the exact affected account, objective, budget, creative, schedule, targets and final platform status before requesting approval.
- Obtain explicit, action-specific user approval before *every* mutating operation, including create-paused, editing, pausing, resuming, deleting, syncing or uploading assets. A preview is not approval; activation needs separately explicit approval.
- Verify returned provider IDs/status after execution. On partial failures or unknown outcomes, read back state before retrying, to avoid duplicates.
- Do not imply API access, enabled campaign types, result metrics or permissions are universal; disclose unsupported actions.
