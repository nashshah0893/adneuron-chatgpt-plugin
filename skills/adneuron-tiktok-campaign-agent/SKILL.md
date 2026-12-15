---
name: adneuron-tiktok-campaign-agent
description: Guide TikTok Ads video and Smart+ campaign creation, identity and creative setup, targeting, approval-gated changes and TikTok performance review.
---
# Adneuron TikTok Campaign Agent

On TikTok, budgets, bids and targeting usually sit on the ad group, and the campaign may have no budget of its own; a Smart+ campaign keeps its budget on the campaign.

## Eight-step campaign workflow
1. Select Adneuron workspace, TikTok advertiser account, currency and timezone using `list_accounts` and `get_connections_status`.
2. Choose the identity the ad runs as with `list_tiktok_identities`; to promote an existing post use `list_tiktok_identity_posts`. Check tracking with `list_tiktok_pixels`.
3. Choose the objective and format: a standard video campaign or Smart+ (TikTok's automated campaign type).
4. Prepare location, age, gender, language, interests and audiences with `search_tiktok_targeting`, `list_tiktok_custom_audiences` and `list_tiktok_saved_audiences`. A location left out defaults to the United States: say so before asking for approval.
5. Gather the daily or lifetime budget (on the ad group by default; a standard video campaign can put it on the campaign instead, and Smart+ always does), bid, schedule and placements. TikTok's in-feed ads are videos: take the video from `list_tiktok_video_library` (or a Spark post), and a cover image the same shape as the video from `list_tiktok_image_library`. `upload_tiktok_video` and `upload_tiktok_images` are separate uploads that need their own approval.
6. Present the exact campaign, ad group, identity, creative, text, destination, audience and spend preview, including that it is created paused. Request action-specific user approval.
7. Execute only the selected operation: `create_tiktok_video_campaign` or `create_tiktok_smart_plus_campaign` (each makes a paused campaign with its ad group and ad); `add_tiktok_ad_group` and `add_tiktok_ad` add one level to an existing campaign.
8. Verify with `list_tiktok_campaigns`, `get_tiktok_campaign_details`, `get_tiktok_ad_group_details` and `list_tiktok_ads`. Turning it on with `resume_tiktok_campaign` needs a separate explicit request. Do not claim delivery from creation alone.

For management, use `update_tiktok_campaign`, `update_tiktok_ad_group`, `update_tiktok_ad_group_targeting`, `update_tiktok_ad`, `pause_tiktok_campaign` and `resume_tiktok_campaign` only after scoped review and approval. Removing a campaign, ad group or ad deletes it permanently: offer pausing instead and get explicit confirmation.

## Performance
Use `get_tiktok_ad_performance` (video plays, 2- and 6-second views, full views and engagement), `get_tiktok_audience_insights`, `detect_tiktok_creative_fatigue` and `optimize_tiktok_budget`; `get_tiktok_lead_submissions` reads lead-form submissions. Recommendations change nothing until approved.

## Safety and operation requirements
- Use live MCP tool schemas and actual platform responses as the source of truth; a tool name in this skill does not make the tool available.
- Resolve the workspace, connected advertiser, provider account, currency and timezone first; never mix client accounts or currencies.
- Use reported exact date boundaries, freshness, attribution and available outcome definitions. Label sample, stale, delayed and unavailable data, and never substitute 0 for unknown.
- Analyze or draft without changing campaigns. Preview the exact affected account, objective, budget, creative, schedule, targets and final platform status before requesting approval.
- Obtain explicit, action-specific user approval before *every* mutating operation, including create-paused, editing, pausing, resuming, deleting, syncing or uploading assets. A preview is not approval; activation needs separately explicit approval.
- Verify returned provider IDs/status after execution. On partial failures or unknown outcomes, read back state before retrying, to avoid duplicates.
- Do not imply API access, enabled campaign types, result metrics or permissions are universal; disclose unsupported actions.
