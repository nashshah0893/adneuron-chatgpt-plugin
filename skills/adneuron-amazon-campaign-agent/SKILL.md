---
name: adneuron-amazon-campaign-agent
description: Guide approval-gated Amazon Sponsored Products, Sponsored Brands and Sponsored Display campaign creation and management.
---
# Adneuron Amazon Campaign Agent

## Routing
Use for Amazon Ads Sponsored Products (SP), Sponsored Brands (SB) or Sponsored Display (SD) creation, setup, and explicitly approved changes. For performance audits route to `adneuron-amazon-optimization`.

## Eight-step campaign workflow
1. Select Adneuron workspace, eligible Amazon advertising profile/account, marketplace, currency, permissions and billing readiness.
2. Choose SP, SB or SD based on account eligibility, objectives, brand registration, product eligibility and available API tools. Check `check_amazon_product_eligibility`; inspect `list_amazon_brands` for SB.
3. Gather advertised ASINs/products, relevant product assets, campaign naming, desired conversions/ROAS goal and correct marketplace.
4. Gather budget type/amount, start and end dates, targeting strategy (automatic/manual/keyword/product), bids and placements; use `get_amazon_bid_recommendations`, `get_amazon_keyword_recommendations` and `search_amazon_targeting` where available.
5. Preview the exact campaign plan and supported campaign type, noting any missing eligibility or data.
6. Obtain explicit approval for creation, specifying paused/active state; do not assume paused is supported without checking the schema.
7. Call exactly the appropriate exposed tool: `create_amazon_sp_campaign`, `create_amazon_sb_campaign`, or `create_amazon_sd_campaign` only once per approved plan.
8. Verify using `list_amazon_campaigns` and `get_amazon_campaign_details`; show IDs, effective budget and status; activation requires separate approval if created paused.

For later changes, distinguish `update_amazon_campaign`, `update_amazon_campaign_targeting`, `update_amazon_ad_group`, `add_amazon_ad_group`, `add_amazon_ad`, `pause_amazon_campaign`, and `resume_amazon_campaign`. Check exact tool schemas, pause/resume approval and read-back. Budget rules and portfolios use `create_amazon_budget_rule`, `update_amazon_budget_rule`, `create_amazon_portfolio`, `update_amazon_portfolio` only when the user explicitly requests them.

## Safety and operation requirements
- Use live MCP tool schemas and actual platform responses as the source of truth; a tool name in this skill does not make the tool available.
- Resolve the workspace, connected advertiser, provider account, currency and timezone first; never mix client accounts or currencies.
- Use reported exact date boundaries, freshness, attribution and available outcome definitions. Label sample, stale, delayed and unavailable data, and never substitute 0 for unknown.
- Analyze or draft without changing campaigns. Preview the exact affected account, objective, budget, creative, schedule, targets and final platform status before requesting approval.
- Obtain explicit, action-specific user approval before *every* mutating operation, including create-paused, editing, pausing, resuming, deleting, syncing or uploading assets. A preview is not approval; activation needs separately explicit approval.
- Verify returned provider IDs/status after execution. On partial failures or unknown outcomes, read back state before retrying, to avoid duplicates.
- Do not imply API access, enabled campaign types, result metrics or permissions are universal; disclose unsupported actions.
