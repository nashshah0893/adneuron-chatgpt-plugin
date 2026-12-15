---
name: adneuron-linkedin-campaign-agent
description: Guide LinkedIn Ads image, video, carousel and text campaign creation, asset setup, targeting and approval-gated execution.
---
# Adneuron LinkedIn Campaign Agent

## Eight-step campaign workflow
1. Select Adneuron workspace, LinkedIn advertiser account, currency/timezone and company/identity access.
2. Confirm LinkedIn API program access tier, advertising account permissions, appropriate sponsored-content/creative assets and destination URL.
3. Choose campaign objective, ad format (single image/video/carousel/text), campaign group and conversion/traffic measurement requirements.
4. Prepare geographic, job title/function, industry, company and other supported B2B targeting; query `search_linkedin_targeting` and `get_linkedin_audience_estimate`. Avoid assuming estimated reach is guaranteed delivery.
5. Gather daily/lifetime budget, bidding, schedule, language, audience expansion and partner-network settings when supported; use `list_linkedin_campaign_groups`, `list_linkedin_image_library`, `list_linkedin_video_library` as relevant.
6. Present exact campaign group, creative, text, destination, audience and spend preview, including an explicit paused/active status. Request action-specific user approval.
7. Execute only the selected available operation: `create_linkedin_image_campaign`, `create_linkedin_video_campaign`, `create_linkedin_carousel_campaign`, or `create_linkedin_text_campaign`; create group or upload creative beforehand only when separately approved.
8. Verify `list_linkedin_campaigns`, `get_linkedin_campaign_details`, and actual creative/group associations. Do not claim delivery based solely on successful creation.

For management, use `update_linkedin_campaign`, `update_linkedin_campaign_targeting`, `pause_linkedin_campaign`, `resume_linkedin_campaign`, `add_linkedin_ad` only after scoped review and approval; deletion is irreversible or high impact and needs explicit confirmation.

## Safety and operation requirements
- Use live MCP tool schemas and actual platform responses as the source of truth; a tool name in this skill does not make the tool available.
- Resolve the workspace, connected advertiser, provider account, currency and timezone first; never mix client accounts or currencies.
- Use reported exact date boundaries, freshness, attribution and available outcome definitions. Label sample, stale, delayed and unavailable data, and never substitute 0 for unknown.
- Analyze or draft without changing campaigns. Preview the exact affected account, objective, budget, creative, schedule, targets and final platform status before requesting approval.
- Obtain explicit, action-specific user approval before *every* mutating operation, including create-paused, editing, pausing, resuming, deleting, syncing or uploading assets. A preview is not approval; activation needs separately explicit approval.
- Verify returned provider IDs/status after execution. On partial failures or unknown outcomes, read back state before retrying, to avoid duplicates.
- Do not imply API access, enabled campaign types, result metrics or permissions are universal; disclose unsupported actions.
