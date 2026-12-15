---
name: adneuron-amazon-optimization
description: Analyze Amazon Ads reported performance, ACOS, ROAS, search terms, bids, targeting and budget opportunities without unapproved changes.
---
# Adneuron Amazon Optimization

## Read-only audit sequence
1. Resolve selected Amazon Ads profile, marketplace, report source, currency and reporting days; Amazon performance may be from synchronized reports rather than live provider data.
2. Read `list_amazon_campaigns`, `get_amazon_campaign_details`, `get_amazon_budget_usage`, and available spend/outcomes via the reporting tools. Preserve attribution windows and reporting freshness.
3. Analyze `get_amazon_search_terms`, `get_amazon_target_performance`, `get_amazon_placement_performance`, `get_amazon_advertised_products` and `get_amazon_purchased_products` only where accessible and appropriate.
4. Compare ACOS=spend/attributed sales and ROAS=attributed sales/spend only when inputs are present and valid. Don't compute when denominators are zero or sales unavailable. Different ad types may use different attribution and sales definitions.
5. Review bid/target recommendations (`get_amazon_bid_recommendations`, `get_amazon_target_recommendations`, `get_amazon_budget_recommendations`) as recommendations, not guaranteed improvements. Flag budget caps and evidence confidence.
6. Return prioritized observations with dates, account, current settings, estimated impact limitations, and suggested next review period. Do not change anything as part of an audit.
7. If user requests application, show specific bid/target/budget changes, seek explicit approval, execute only supported `update_amazon_*` operations and verify changed campaign state.

## Safety and operation requirements
- Use live MCP tool schemas and actual platform responses as the source of truth; a tool name in this skill does not make the tool available.
- Resolve the workspace, connected advertiser, provider account, currency and timezone first; never mix client accounts or currencies.
- Use reported exact date boundaries, freshness, attribution and available outcome definitions. Label sample, stale, delayed and unavailable data, and never substitute 0 for unknown.
- Analyze or draft without changing campaigns. Preview the exact affected account, objective, budget, creative, schedule, targets and final platform status before requesting approval.
- Obtain explicit, action-specific user approval before *every* mutating operation, including create-paused, editing, pausing, resuming, deleting, syncing or uploading assets. A preview is not approval; activation needs separately explicit approval.
- Verify returned provider IDs/status after execution. On partial failures or unknown outcomes, read back state before retrying, to avoid duplicates.
- Do not imply API access, enabled campaign types, result metrics or permissions are universal; disclose unsupported actions.
