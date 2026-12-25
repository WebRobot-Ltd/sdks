# WebRobot SDK for Python

The official client for the [WebRobot](https://www.webrobot.eu) API.

## Install

```bash
pip install git+https://github.com/WebRobot-Ltd/webrobot-python-sdk
```

Python 3.10 or later.

## Your API key

Create it in the [WebRobot console](https://www.webrobot.eu), under **API keys**. It is written as `key_id:secret`.
Keep it out of your code: the examples read it from the `WEBROBOT_API_KEY` environment variable.

## First call

```python
import os
import webrobot

config = webrobot.Configuration(api_key={"ApiKey": os.environ["WEBROBOT_API_KEY"]})

with webrobot.ApiClient(config) as client:
    api = webrobot.DefaultApi(client)
    for project in api.get_all_projects():
        print(project)
```

## Good to know

- Every operation of the [WebRobot API](https://docs.webrobot.eu) is a method of `DefaultApi`: projects, pipelines and
  jobs, datasets and SQL, agents, schedules, vertical apps, fine-tuning and model serving, credits.
- The client is generated from the [API description](https://api.webrobot.eu/api/openapi.json). Please don't edit it by
  hand: report a problem in [WebRobot-Ltd/sdks](https://github.com/WebRobot-Ltd/sdks/issues).
- Some operations start machines or model runs that you pay for. Their prices are in the console.

### Coming from 1.x

Version 2.0.0 follows the current API, which has about three times as many operations. The `datasets-legacy` operations
are gone, a few methods have a new name, and answers without a fixed shape are returned as plain JSON values.

## All operations


All URIs are relative to *https://api.webrobot.eu/api*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*DefaultApi* | [**accept_invite**](docs/DefaultApi.md#accept_invite) | **POST** /webrobot/api/auth/user-invites/accept/{token} | 
*DefaultApi* | [**access_requests**](docs/DefaultApi.md#access_requests) | **GET** /webrobot/api/investor-relations/access-requests | 
*DefaultApi* | [**accoda**](docs/DefaultApi.md#accoda) | **POST** /webrobot/api/trading/backtests | 
*DefaultApi* | [**action**](docs/DefaultApi.md#action) | **POST** /webrobot/api/agentic/marketplace/listings/{id}/{action} | 
*DefaultApi* | [**add_class**](docs/DefaultApi.md#add_class) | **POST** /webrobot/api/cap-table/classes | 
*DefaultApi* | [**add_event**](docs/DefaultApi.md#add_event) | **POST** /webrobot/api/cap-table/events | 
*DefaultApi* | [**add_holder**](docs/DefaultApi.md#add_holder) | **POST** /webrobot/api/cap-table/holders | 
*DefaultApi* | [**add_investor**](docs/DefaultApi.md#add_investor) | **POST** /webrobot/api/investor-onboarding/investors | 
*DefaultApi* | [**add_job_to_project**](docs/DefaultApi.md#add_job_to_project) | **POST** /webrobot/api/projects/id/{projectId}/jobs | 
*DefaultApi* | [**add_member**](docs/DefaultApi.md#add_member) | **POST** /webrobot/api/investor-relations/members | 
*DefaultApi* | [**add_social_media**](docs/DefaultApi.md#add_social_media) | **POST** /webrobot/api/social/media | 
*DefaultApi* | [**add_thread_members**](docs/DefaultApi.md#add_thread_members) | **POST** /webrobot/api/investor-relations/threads/{id}/members | 
*DefaultApi* | [**admin_list**](docs/DefaultApi.md#admin_list) | **GET** /webrobot/api/vertical-catalog/admin | 
*DefaultApi* | [**agent_profile_draft_delete**](docs/DefaultApi.md#agent_profile_draft_delete) | **DELETE** /webrobot/api/agentic/profile-draft | 
*DefaultApi* | [**agent_profile_draft_get**](docs/DefaultApi.md#agent_profile_draft_get) | **GET** /webrobot/api/agentic/profile-draft | 
*DefaultApi* | [**agent_profile_draft_put**](docs/DefaultApi.md#agent_profile_draft_put) | **PUT** /webrobot/api/agentic/profile-draft | 
*DefaultApi* | [**analyze**](docs/DefaultApi.md#analyze) | **POST** /webrobot/api/sentiment/analyze | 
*DefaultApi* | [**answer**](docs/DefaultApi.md#answer) | **POST** /webrobot/api/hpc/sessions/{credentialId}/answer | 
*DefaultApi* | [**answer_by_chat**](docs/DefaultApi.md#answer_by_chat) | **POST** /webrobot/api/hitl/answer-by-chat | 
*DefaultApi* | [**answer_form**](docs/DefaultApi.md#answer_form) | **GET** /webrobot/api/demo/hitl/{id}/answer | 
*DefaultApi* | [**app_user_trial**](docs/DefaultApi.md#app_user_trial) | **GET** /webrobot/api/billing/byoc-trial/app-user | 
*DefaultApi* | [**append_audit_event**](docs/DefaultApi.md#append_audit_event) | **POST** /webrobot/api/billing/plans/audit-events | 
*DefaultApi* | [**apply**](docs/DefaultApi.md#apply) | **POST** /webrobot/api/manifest/apply | 
*DefaultApi* | [**apply_migrations**](docs/DefaultApi.md#apply_migrations) | **POST** /webrobot/api/admin/bundles/{id}/apply-migrations | 
*DefaultApi* | [**apply_variables**](docs/DefaultApi.md#apply_variables) | **POST** /webrobot/api/demo/wizard/apply-variables | 
*DefaultApi* | [**apply_variables1**](docs/DefaultApi.md#apply_variables1) | **POST** /webrobot/api/tenant/wizard/apply-variables | 
*DefaultApi* | [**approve**](docs/DefaultApi.md#approve) | **POST** /webrobot/api/oauth/authorize/approve | 
*DefaultApi* | [**approve_access_request**](docs/DefaultApi.md#approve_access_request) | **POST** /webrobot/api/investor-relations/access-requests/{id}/approve | 
*DefaultApi* | [**approve_bundle**](docs/DefaultApi.md#approve_bundle) | **POST** /webrobot/api/admin/bundles/{id}/approve | 
*DefaultApi* | [**approve_refund_request**](docs/DefaultApi.md#approve_refund_request) | **POST** /webrobot/api/refunds/{id}/approve | 
*DefaultApi* | [**approve_social_post**](docs/DefaultApi.md#approve_social_post) | **POST** /webrobot/api/social/posts/{id}/approve | 
*DefaultApi* | [**archive**](docs/DefaultApi.md#archive) | **POST** /webrobot/api/investor-relations/threads/{id}/archive | 
*DefaultApi* | [**archive_org_message_thread**](docs/DefaultApi.md#archive_org_message_thread) | **POST** /webrobot/api/org-messages/threads/{id}/archive | 
*DefaultApi* | [**ask**](docs/DefaultApi.md#ask) | **POST** /webrobot/api/hitl/ask | 
*DefaultApi* | [**assign**](docs/DefaultApi.md#assign) | **POST** /webrobot/api/projects/id/{projectId}/assignees | 
*DefaultApi* | [**assign_user_to_organization**](docs/DefaultApi.md#assign_user_to_organization) | **POST** /webrobot/api/auth/organizations/{id}/assign-user | 
*DefaultApi* | [**assistant**](docs/DefaultApi.md#assistant) | **POST** /webrobot/api/public/investor-relations/assistant | 
*DefaultApi* | [**assistant_settings**](docs/DefaultApi.md#assistant_settings) | **GET** /webrobot/api/investor-relations/assistant | 
*DefaultApi* | [**assistant_status**](docs/DefaultApi.md#assistant_status) | **POST** /webrobot/api/public/investor-relations/assistant-status | 
*DefaultApi* | [**avvia**](docs/DefaultApi.md#avvia) | **POST** /webrobot/api/trading/bots | 
*DefaultApi* | [**await_answer**](docs/DefaultApi.md#await_answer) | **POST** /webrobot/api/hitl/{id}/await | 
*DefaultApi* | [**balance**](docs/DefaultApi.md#balance) | **GET** /webrobot/api/credits/balance | 
*DefaultApi* | [**bootstrap**](docs/DefaultApi.md#bootstrap) | **POST** /webrobot/api/sentiment/bootstrap | 
*DefaultApi* | [**bootstrap_for_organization**](docs/DefaultApi.md#bootstrap_for_organization) | **POST** /webrobot/api/ean-image-sourcing/bootstrap/organization/{organizationId} | 
*DefaultApi* | [**by_path**](docs/DefaultApi.md#by_path) | **GET** /webrobot/api/public/blog/{site}/resolve | 
*DefaultApi* | [**by_slug**](docs/DefaultApi.md#by_slug) | **GET** /webrobot/api/public/blog/{site}/posts/{slug} | 
*DefaultApi* | [**call_mcp_tool**](docs/DefaultApi.md#call_mcp_tool) | **POST** /webrobot/api/agentic/mcp-servers/{id}/call | 
*DefaultApi* | [**camoufox_admission**](docs/DefaultApi.md#camoufox_admission) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/camoufox-admission | 
*DefaultApi* | [**cancel**](docs/DefaultApi.md#cancel) | **DELETE** /webrobot/api/agentic/{eid} | 
*DefaultApi* | [**cancel1**](docs/DefaultApi.md#cancel1) | **POST** /webrobot/api/fine-tuning/{id}/cancel | 
*DefaultApi* | [**cancel2**](docs/DefaultApi.md#cancel2) | **POST** /webrobot/api/cap-table/certificates/{id}/cancel | 
*DefaultApi* | [**cancel_execution**](docs/DefaultApi.md#cancel_execution) | **DELETE** /webrobot/api/demo/executions/{executionId} | 
*DefaultApi* | [**cancel_execution1**](docs/DefaultApi.md#cancel_execution1) | **DELETE** /webrobot/api/tenant/executions/{executionId} | 
*DefaultApi* | [**cancel_execution2**](docs/DefaultApi.md#cancel_execution2) | **DELETE** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId} | 
*DefaultApi* | [**cancel_social_post**](docs/DefaultApi.md#cancel_social_post) | **POST** /webrobot/api/social/posts/{id}/cancel | 
*DefaultApi* | [**cancel_training**](docs/DefaultApi.md#cancel_training) | **DELETE** /webrobot/api/ai-providers/providers/{provider}/training/{jobId} | 
*DefaultApi* | [**catalog**](docs/DefaultApi.md#catalog) | **GET** /webrobot/api/crawlability/catalog | 
*DefaultApi* | [**catalog_stages**](docs/DefaultApi.md#catalog_stages) | **GET** /webrobot/api/tenant/catalog/stages | 
*DefaultApi* | [**chat_allowance**](docs/DefaultApi.md#chat_allowance) | **GET** /webrobot/api/credits/chat-allowance | 
*DefaultApi* | [**chat_completions**](docs/DefaultApi.md#chat_completions) | **POST** /webrobot/api/llm-broker/v1/chat/completions | 
*DefaultApi* | [**chat_host**](docs/DefaultApi.md#chat_host) | **POST** /webrobot/api/vertical-apps/runtime/chat-host | 
*DefaultApi* | [**chat_session_delete**](docs/DefaultApi.md#chat_session_delete) | **DELETE** /webrobot/api/demo/chat-session | 
*DefaultApi* | [**chat_session_delete1**](docs/DefaultApi.md#chat_session_delete1) | **DELETE** /webrobot/api/tenant/chat-session | 
*DefaultApi* | [**chat_session_get**](docs/DefaultApi.md#chat_session_get) | **GET** /webrobot/api/demo/chat-session | 
*DefaultApi* | [**chat_session_get1**](docs/DefaultApi.md#chat_session_get1) | **GET** /webrobot/api/tenant/chat-session | 
*DefaultApi* | [**chat_session_put**](docs/DefaultApi.md#chat_session_put) | **POST** /webrobot/api/demo/chat-session | 
*DefaultApi* | [**chat_session_put1**](docs/DefaultApi.md#chat_session_put1) | **POST** /webrobot/api/tenant/chat-session | 
*DefaultApi* | [**chat_usage**](docs/DefaultApi.md#chat_usage) | **POST** /webrobot/api/credits/chat-usage | 
*DefaultApi* | [**check**](docs/DefaultApi.md#check) | **POST** /webrobot/api/oauth/authorize/check | 
*DefaultApi* | [**checkout**](docs/DefaultApi.md#checkout) | **POST** /webrobot/api/credits/checkout | 
*DefaultApi* | [**checkout_byoc_trial**](docs/DefaultApi.md#checkout_byoc_trial) | **POST** /webrobot/api/billing/byoc-trial/checkout | 
*DefaultApi* | [**claim_event**](docs/DefaultApi.md#claim_event) | **POST** /webrobot/api/billing-sync/events/{eventId}/claim | 
*DefaultApi* | [**classes**](docs/DefaultApi.md#classes) | **GET** /webrobot/api/cap-table/classes | 
*DefaultApi* | [**cleanup_finished_jobs**](docs/DefaultApi.md#cleanup_finished_jobs) | **POST** /webrobot/api/agentic/admin/finished-jobs/cleanup | 
*DefaultApi* | [**cleanup_stale_byoc_secrets**](docs/DefaultApi.md#cleanup_stale_byoc_secrets) | **POST** /webrobot/api/demo/agentic/byoc/cleanup-stale-secrets | 
*DefaultApi* | [**clone_listing**](docs/DefaultApi.md#clone_listing) | **POST** /webrobot/api/agentic/marketplace/listings/{id}/clone | 
*DefaultApi* | [**cmf_await_resolution**](docs/DefaultApi.md#cmf_await_resolution) | **POST** /webrobot/api/demo/wizard/cmf/{sessionId}/await-resolution | 
*DefaultApi* | [**cmf_await_resolution1**](docs/DefaultApi.md#cmf_await_resolution1) | **POST** /webrobot/api/tenant/wizard/cmf/{sessionId}/await-resolution | 
*DefaultApi* | [**cmf_close**](docs/DefaultApi.md#cmf_close) | **DELETE** /webrobot/api/demo/wizard/cmf/{sessionId} | 
*DefaultApi* | [**cmf_close1**](docs/DefaultApi.md#cmf_close1) | **DELETE** /webrobot/api/tenant/wizard/cmf/{sessionId} | 
*DefaultApi* | [**cmf_open**](docs/DefaultApi.md#cmf_open) | **POST** /webrobot/api/demo/wizard/cmf/open | 
*DefaultApi* | [**cmf_open1**](docs/DefaultApi.md#cmf_open1) | **POST** /webrobot/api/tenant/wizard/cmf/open | 
*DefaultApi* | [**cmf_resume**](docs/DefaultApi.md#cmf_resume) | **POST** /webrobot/api/demo/wizard/cmf/{sessionId}/resume | 
*DefaultApi* | [**cmf_resume1**](docs/DefaultApi.md#cmf_resume1) | **POST** /webrobot/api/tenant/wizard/cmf/{sessionId}/resume | 
*DefaultApi* | [**cmf_status**](docs/DefaultApi.md#cmf_status) | **GET** /webrobot/api/demo/wizard/cmf/{sessionId}/status | 
*DefaultApi* | [**cmf_status1**](docs/DefaultApi.md#cmf_status1) | **GET** /webrobot/api/tenant/wizard/cmf/{sessionId}/status | 
*DefaultApi* | [**cmf_step**](docs/DefaultApi.md#cmf_step) | **POST** /webrobot/api/demo/wizard/cmf/step | 
*DefaultApi* | [**cmf_step1**](docs/DefaultApi.md#cmf_step1) | **POST** /webrobot/api/tenant/wizard/cmf/step | 
*DefaultApi* | [**compare**](docs/DefaultApi.md#compare) | **GET** /webrobot/api/sentiment/compare | 
*DefaultApi* | [**complete_onboarding**](docs/DefaultApi.md#complete_onboarding) | **POST** /webrobot/api/auth/onboarding/complete | 
*DefaultApi* | [**complete_social_media**](docs/DefaultApi.md#complete_social_media) | **POST** /webrobot/api/social/media/{id}/complete | 
*DefaultApi* | [**completion**](docs/DefaultApi.md#completion) | **POST** /webrobot/api/agentic/{eid}/completion | 
*DefaultApi* | [**confirm**](docs/DefaultApi.md#confirm) | **POST** /webrobot/api/cap-table/events/{id}/confirm | 
*DefaultApi* | [**confirm1**](docs/DefaultApi.md#confirm1) | **POST** /webrobot/api/credits/confirm | 
*DefaultApi* | [**confirm_byoc_trial**](docs/DefaultApi.md#confirm_byoc_trial) | **POST** /webrobot/api/billing/byoc-trial/confirm | 
*DefaultApi* | [**connect**](docs/DefaultApi.md#connect) | **POST** /webrobot/api/hpc/sessions/{credentialId}/connect | 
*DefaultApi* | [**connections**](docs/DefaultApi.md#connections) | **GET** /webrobot/api/oauth/connections | 
*DefaultApi* | [**cooccurrence**](docs/DefaultApi.md#cooccurrence) | **GET** /webrobot/api/sentiment/cooccurrence | 
*DefaultApi* | [**copy_agent**](docs/DefaultApi.md#copy_agent) | **POST** /webrobot/api/agents/{agentId}/copy | 
*DefaultApi* | [**counts**](docs/DefaultApi.md#counts) | **GET** /webrobot/api/admin/stats/counts | 
*DefaultApi* | [**create**](docs/DefaultApi.md#create) | **POST** /webrobot/api/blog/posts | 
*DefaultApi* | [**create1**](docs/DefaultApi.md#create1) | **POST** /webrobot/api/byoc/hard-clusters | 
*DefaultApi* | [**create2**](docs/DefaultApi.md#create2) | **POST** /webrobot/api/byoc/stacks | 
*DefaultApi* | [**create3**](docs/DefaultApi.md#create3) | **POST** /webrobot/api/end-customers | 
*DefaultApi* | [**create4**](docs/DefaultApi.md#create4) | **POST** /webrobot/api/data/{collection} | 
*DefaultApi* | [**create5**](docs/DefaultApi.md#create5) | **POST** /webrobot/api/strategies | 
*DefaultApi* | [**create6**](docs/DefaultApi.md#create6) | **POST** /webrobot/api/tenant-chat | 
*DefaultApi* | [**create7**](docs/DefaultApi.md#create7) | **POST** /webrobot/api/auth/users | 
*DefaultApi* | [**create_access_request**](docs/DefaultApi.md#create_access_request) | **POST** /webrobot/api/auth/access-requests | 
*DefaultApi* | [**create_agent**](docs/DefaultApi.md#create_agent) | **POST** /webrobot/api/agents | 
*DefaultApi* | [**create_analytics_report**](docs/DefaultApi.md#create_analytics_report) | **POST** /webrobot/api/analytics/reports | 
*DefaultApi* | [**create_api_key**](docs/DefaultApi.md#create_api_key) | **POST** /webrobot/api/auth/api-keys | 
*DefaultApi* | [**create_billing_plan**](docs/DefaultApi.md#create_billing_plan) | **POST** /webrobot/api/billing/plans | 
*DefaultApi* | [**create_category**](docs/DefaultApi.md#create_category) | **POST** /webrobot/api/categories | 
*DefaultApi* | [**create_cloud_credential**](docs/DefaultApi.md#create_cloud_credential) | **POST** /webrobot/api/cloud-credentials | 
*DefaultApi* | [**create_cron_job**](docs/DefaultApi.md#create_cron_job) | **POST** /webrobot/cloud/scheduler/cronjobs | 
*DefaultApi* | [**create_custom_plan**](docs/DefaultApi.md#create_custom_plan) | **POST** /webrobot/api/billing/custom-plan | 
*DefaultApi* | [**create_dataset**](docs/DefaultApi.md#create_dataset) | **POST** /webrobot/api/demo/create-dataset | 
*DefaultApi* | [**create_dataset1**](docs/DefaultApi.md#create_dataset1) | **POST** /webrobot/api/tenant/create-dataset | 
*DefaultApi* | [**create_dataset2**](docs/DefaultApi.md#create_dataset2) | **POST** /webrobot/api/datasets | 
*DefaultApi* | [**create_mcp_server**](docs/DefaultApi.md#create_mcp_server) | **POST** /webrobot/api/agentic/mcp-servers | 
*DefaultApi* | [**create_or_update_version**](docs/DefaultApi.md#create_or_update_version) | **POST** /webrobot/api/admin/etl-library-versions | 
*DefaultApi* | [**create_org_message_thread**](docs/DefaultApi.md#create_org_message_thread) | **POST** /webrobot/api/org-messages/threads | 
*DefaultApi* | [**create_organization**](docs/DefaultApi.md#create_organization) | **POST** /webrobot/api/auth/organizations | 
*DefaultApi* | [**create_profile**](docs/DefaultApi.md#create_profile) | **POST** /webrobot/api/agentic/profiles | 
*DefaultApi* | [**create_project**](docs/DefaultApi.md#create_project) | **POST** /webrobot/api/projects | 
*DefaultApi* | [**create_round**](docs/DefaultApi.md#create_round) | **POST** /webrobot/api/investor-onboarding/rounds | 
*DefaultApi* | [**create_social_automation**](docs/DefaultApi.md#create_social_automation) | **POST** /webrobot/api/social/automations | 
*DefaultApi* | [**create_social_chatbot**](docs/DefaultApi.md#create_social_chatbot) | **POST** /webrobot/api/social/chatbots | 
*DefaultApi* | [**create_social_connection**](docs/DefaultApi.md#create_social_connection) | **POST** /webrobot/api/social/connections | 
*DefaultApi* | [**create_social_post**](docs/DefaultApi.md#create_social_post) | **POST** /webrobot/api/social/posts | 
*DefaultApi* | [**create_task**](docs/DefaultApi.md#create_task) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks | 
*DefaultApi* | [**create_thread**](docs/DefaultApi.md#create_thread) | **POST** /webrobot/api/investor-relations/threads | 
*DefaultApi* | [**create_trigger**](docs/DefaultApi.md#create_trigger) | **POST** /webrobot/api/agentic/triggers | 
*DefaultApi* | [**create_user_invite**](docs/DefaultApi.md#create_user_invite) | **POST** /webrobot/api/auth/user-invites | 
*DefaultApi* | [**csv**](docs/DefaultApi.md#csv) | **GET** /webrobot/api/cap-table/export.csv | 
*DefaultApi* | [**decommission**](docs/DefaultApi.md#decommission) | **POST** /webrobot/api/byoc/hard-clusters/{id}/decommission | 
*DefaultApi* | [**decrypt_field**](docs/DefaultApi.md#decrypt_field) | **POST** /webrobot/api/cloud-credentials/id/{credentialId}/decrypt-field | 
*DefaultApi* | [**delete**](docs/DefaultApi.md#delete) | **DELETE** /webrobot/api/blog/posts/{id} | 
*DefaultApi* | [**delete1**](docs/DefaultApi.md#delete1) | **DELETE** /webrobot/api/cap-table/events/{id} | 
*DefaultApi* | [**delete2**](docs/DefaultApi.md#delete2) | **DELETE** /webrobot/api/data/{collection}/{id} | 
*DefaultApi* | [**delete3**](docs/DefaultApi.md#delete3) | **DELETE** /api/strapi-tables/{table}/{id} | 
*DefaultApi* | [**delete4**](docs/DefaultApi.md#delete4) | **DELETE** /webrobot/api/strategies/{id} | 
*DefaultApi* | [**delete5**](docs/DefaultApi.md#delete5) | **DELETE** /webrobot/api/tenant-chat/{tenantId} | 
*DefaultApi* | [**delete6**](docs/DefaultApi.md#delete6) | **DELETE** /webrobot/api/auth/users/{id} | 
*DefaultApi* | [**delete7**](docs/DefaultApi.md#delete7) | **DELETE** /webrobot/api/vertical-apps/{slug} | 
*DefaultApi* | [**delete_agent**](docs/DefaultApi.md#delete_agent) | **DELETE** /webrobot/api/agents/{agentId} | 
*DefaultApi* | [**delete_agentic_schedule**](docs/DefaultApi.md#delete_agentic_schedule) | **DELETE** /webrobot/api/agentic/schedule/{name} | 
*DefaultApi* | [**delete_analytics_report**](docs/DefaultApi.md#delete_analytics_report) | **DELETE** /webrobot/api/analytics/reports/{id} | 
*DefaultApi* | [**delete_api_key**](docs/DefaultApi.md#delete_api_key) | **DELETE** /webrobot/api/auth/api-keys/{key_id} | 
*DefaultApi* | [**delete_billing_plan**](docs/DefaultApi.md#delete_billing_plan) | **DELETE** /webrobot/api/billing/plans/{id} | 
*DefaultApi* | [**delete_category**](docs/DefaultApi.md#delete_category) | **DELETE** /webrobot/api/categories/id/{categoryId} | 
*DefaultApi* | [**delete_cloud_credential**](docs/DefaultApi.md#delete_cloud_credential) | **DELETE** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultApi* | [**delete_cron_job**](docs/DefaultApi.md#delete_cron_job) | **DELETE** /webrobot/cloud/scheduler/cronjobs/{name} | 
*DefaultApi* | [**delete_dataset**](docs/DefaultApi.md#delete_dataset) | **DELETE** /webrobot/api/datasets/{datasetId} | 
*DefaultApi* | [**delete_installation**](docs/DefaultApi.md#delete_installation) | **DELETE** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultApi* | [**delete_job_by_id**](docs/DefaultApi.md#delete_job_by_id) | **DELETE** /webrobot/api/jobs/{jobId} | 
*DefaultApi* | [**delete_mcp_server**](docs/DefaultApi.md#delete_mcp_server) | **DELETE** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultApi* | [**delete_organization**](docs/DefaultApi.md#delete_organization) | **DELETE** /webrobot/api/auth/organizations/{id} | 
*DefaultApi* | [**delete_profile**](docs/DefaultApi.md#delete_profile) | **DELETE** /webrobot/api/agentic/profiles/{id} | 
*DefaultApi* | [**delete_project**](docs/DefaultApi.md#delete_project) | **DELETE** /webrobot/api/projects/id/{projectId} | 
*DefaultApi* | [**delete_python_extension**](docs/DefaultApi.md#delete_python_extension) | **DELETE** /webrobot/api/python-extensions/python-extensions/{extensionId} | 
*DefaultApi* | [**delete_social_automation**](docs/DefaultApi.md#delete_social_automation) | **DELETE** /webrobot/api/social/automations/{id} | 
*DefaultApi* | [**delete_social_chatbot**](docs/DefaultApi.md#delete_social_chatbot) | **DELETE** /webrobot/api/social/chatbots/{id} | 
*DefaultApi* | [**delete_social_connection**](docs/DefaultApi.md#delete_social_connection) | **DELETE** /webrobot/api/social/connections/{id} | 
*DefaultApi* | [**delete_social_media**](docs/DefaultApi.md#delete_social_media) | **DELETE** /webrobot/api/social/media/{id} | 
*DefaultApi* | [**delete_social_post**](docs/DefaultApi.md#delete_social_post) | **DELETE** /webrobot/api/social/posts/{id} | 
*DefaultApi* | [**delete_task**](docs/DefaultApi.md#delete_task) | **DELETE** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultApi* | [**delete_trigger**](docs/DefaultApi.md#delete_trigger) | **DELETE** /webrobot/api/agentic/triggers/{id} | 
*DefaultApi* | [**delete_user_invite**](docs/DefaultApi.md#delete_user_invite) | **DELETE** /webrobot/api/auth/user-invites/{id} | 
*DefaultApi* | [**delete_version**](docs/DefaultApi.md#delete_version) | **DELETE** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultApi* | [**deploy**](docs/DefaultApi.md#deploy) | **POST** /webrobot/api/byoc/stacks/deploy | 
*DefaultApi* | [**deployment_status**](docs/DefaultApi.md#deployment_status) | **GET** /webrobot/api/byoc/stacks/deployments/{id}/status | 
*DefaultApi* | [**deployments**](docs/DefaultApi.md#deployments) | **GET** /webrobot/api/byoc/stacks/deployments | 
*DefaultApi* | [**deployments1**](docs/DefaultApi.md#deployments1) | **GET** /webrobot/api/llm-gateway/deployments | 
*DefaultApi* | [**deprecate_bundle**](docs/DefaultApi.md#deprecate_bundle) | **POST** /webrobot/api/admin/bundles/{id}/deprecate | 
*DefaultApi* | [**deregister_remote**](docs/DefaultApi.md#deregister_remote) | **DELETE** /webrobot/api/demo/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**deregister_remote1**](docs/DefaultApi.md#deregister_remote1) | **DELETE** /webrobot/api/tenant/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**detail**](docs/DefaultApi.md#detail) | **GET** /webrobot/api/agentic/marketplace/listings/{id} | 
*DefaultApi* | [**detail1**](docs/DefaultApi.md#detail1) | **GET** /webrobot/api/bugs/{id} | 
*DefaultApi* | [**disable_plugin**](docs/DefaultApi.md#disable_plugin) | **POST** /webrobot/api/admin/plugins/{pluginId}/disable | 
*DefaultApi* | [**disable_plugin1**](docs/DefaultApi.md#disable_plugin1) | **POST** /webrobot/api/admin/plugin-installations/{id}/disable | 
*DefaultApi* | [**disable_plugin_for_organization**](docs/DefaultApi.md#disable_plugin_for_organization) | **POST** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations/{organizationId}/disable | 
*DefaultApi* | [**disconnect**](docs/DefaultApi.md#disconnect) | **DELETE** /webrobot/api/hpc/sessions/{credentialId} | 
*DefaultApi* | [**disconnect1**](docs/DefaultApi.md#disconnect1) | **DELETE** /webrobot/api/oauth/connections/{id} | 
*DefaultApi* | [**distribute_social_drafts**](docs/DefaultApi.md#distribute_social_drafts) | **POST** /webrobot/api/social/connections/{id}/distribute | 
*DefaultApi* | [**distribution**](docs/DefaultApi.md#distribution) | **GET** /webrobot/api/sentiment/distribution | 
*DefaultApi* | [**documents**](docs/DefaultApi.md#documents) | **GET** /webrobot/api/sentiment/documents | 
*DefaultApi* | [**download_bundle**](docs/DefaultApi.md#download_bundle) | **GET** /webrobot/api/admin/bundles/{id}/download | 
*DefaultApi* | [**download_cli_plugin**](docs/DefaultApi.md#download_cli_plugin) | **GET** /webrobot/api/admin/bundles/cli-plugins/{pluginId} | 
*DefaultApi* | [**download_model**](docs/DefaultApi.md#download_model) | **GET** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/download | 
*DefaultApi* | [**download_ui_zip**](docs/DefaultApi.md#download_ui_zip) | **GET** /webrobot/api/admin/plugin-installations/{pluginId}/ui/download | 
*DefaultApi* | [**elenca**](docs/DefaultApi.md#elenca) | **GET** /webrobot/api/trading/bots | 
*DefaultApi* | [**elimina**](docs/DefaultApi.md#elimina) | **DELETE** /webrobot/api/trading/bots/{id} | 
*DefaultApi* | [**email**](docs/DefaultApi.md#email) | **POST** /webrobot/api/cap-table/certificates/{id}/email | 
*DefaultApi* | [**emotions**](docs/DefaultApi.md#emotions) | **GET** /webrobot/api/sentiment/emotions | 
*DefaultApi* | [**enable_by_plugin_id_for_organization**](docs/DefaultApi.md#enable_by_plugin_id_for_organization) | **POST** /webrobot/api/admin/plugin-installations/by-plugin-id/{pluginId}/organizations/{organizationId}/enable | 
*DefaultApi* | [**enable_plugin**](docs/DefaultApi.md#enable_plugin) | **POST** /webrobot/api/admin/plugins/{pluginId}/enable | 
*DefaultApi* | [**enable_plugin1**](docs/DefaultApi.md#enable_plugin1) | **POST** /webrobot/api/admin/plugin-installations/{id}/enable | 
*DefaultApi* | [**enable_plugin_for_organization**](docs/DefaultApi.md#enable_plugin_for_organization) | **POST** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations/{organizationId}/enable | 
*DefaultApi* | [**ensure_index**](docs/DefaultApi.md#ensure_index) | **POST** /webrobot/api/rag/index | 
*DefaultApi* | [**estimate**](docs/DefaultApi.md#estimate) | **POST** /webrobot/api/credits/estimate | 
*DefaultApi* | [**estimate_cost**](docs/DefaultApi.md#estimate_cost) | **POST** /webrobot/api/ai-providers/providers/{provider}/cost-estimate | 
*DefaultApi* | [**eventi**](docs/DefaultApi.md#eventi) | **GET** /webrobot/api/trading/bots/{id}/events | 
*DefaultApi* | [**events**](docs/DefaultApi.md#events) | **GET** /webrobot/api/cap-table/events | 
*DefaultApi* | [**execute**](docs/DefaultApi.md#execute) | **POST** /webrobot/api/tenant/execute/{pipeline-name} | 
*DefaultApi* | [**execute1**](docs/DefaultApi.md#execute1) | **POST** /webrobot/api/agents/{agentId}/execute | 
*DefaultApi* | [**execute_demo**](docs/DefaultApi.md#execute_demo) | **POST** /webrobot/api/demo/execute/{pipeline-name} | 
*DefaultApi* | [**execute_job**](docs/DefaultApi.md#execute_job) | **POST** /webrobot/api/ean-image-sourcing/{country}/execute | 
*DefaultApi* | [**execute_job1**](docs/DefaultApi.md#execute_job1) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/execute | 
*DefaultApi* | [**execute_query**](docs/DefaultApi.md#execute_query) | **POST** /webrobot/api/datasets/query | 
*DefaultApi* | [**execution_detail**](docs/DefaultApi.md#execution_detail) | **GET** /webrobot/api/demo/agentic/executions/{eid} | 
*DefaultApi* | [**execution_logs**](docs/DefaultApi.md#execution_logs) | **GET** /webrobot/api/tenant/executions/{executionId}/logs | 
*DefaultApi* | [**execution_logs1**](docs/DefaultApi.md#execution_logs1) | **GET** /webrobot/api/agentic/{eid}/logs | 
*DefaultApi* | [**execution_output**](docs/DefaultApi.md#execution_output) | **GET** /webrobot/api/tenant/executions/{executionId}/output | 
*DefaultApi* | [**execution_status**](docs/DefaultApi.md#execution_status) | **GET** /webrobot/api/tenant/executions/{executionId}/status | 
*DefaultApi* | [**extract_direct**](docs/DefaultApi.md#extract_direct) | **POST** /webrobot/api/extract/direct | 
*DefaultApi* | [**facets**](docs/DefaultApi.md#facets) | **GET** /webrobot/api/catalog/sources/facets | 
*DefaultApi* | [**failed**](docs/DefaultApi.md#failed) | **POST** /webrobot/api/llm-gateway/deployments/{executionId}/failed | 
*DefaultApi* | [**ferma**](docs/DefaultApi.md#ferma) | **POST** /webrobot/api/trading/bots/{id}/stop | 
*DefaultApi* | [**fetch**](docs/DefaultApi.md#fetch) | **POST** /webrobot/api/email/fetch | 
*DefaultApi* | [**file_refund_request**](docs/DefaultApi.md#file_refund_request) | **POST** /webrobot/api/public/refunds | 
*DefaultApi* | [**find_all**](docs/DefaultApi.md#find_all) | **GET** /api/strapi-tables/{table} | 
*DefaultApi* | [**fissa_pesi**](docs/DefaultApi.md#fissa_pesi) | **PUT** /webrobot/api/trading/bots/{id}/weights | 
*DefaultApi* | [**fleet**](docs/DefaultApi.md#fleet) | **GET** /webrobot/api/admin/vm-fleet | 
*DefaultApi* | [**forgot_password**](docs/DefaultApi.md#forgot_password) | **POST** /webrobot/api/auth/forgot-password | 
*DefaultApi* | [**form**](docs/DefaultApi.md#form) | **POST** /webrobot/api/public/investor-onboarding/form | 
*DefaultApi* | [**generate_pipeline**](docs/DefaultApi.md#generate_pipeline) | **POST** /webrobot/api/demo/generate-pipeline | 
*DefaultApi* | [**generate_pipeline1**](docs/DefaultApi.md#generate_pipeline1) | **POST** /webrobot/api/tenant/generate-pipeline | 
*DefaultApi* | [**generate_pyspark_code**](docs/DefaultApi.md#generate_pyspark_code) | **POST** /webrobot/api/python-extensions/python-extensions/{extensionId}/generate-pyspark | 
*DefaultApi* | [**generate_python_transform**](docs/DefaultApi.md#generate_python_transform) | **POST** /webrobot/api/demo/wizard/generate-python-transform | 
*DefaultApi* | [**generate_python_transform1**](docs/DefaultApi.md#generate_python_transform1) | **POST** /webrobot/api/tenant/wizard/generate-python-transform | 
*DefaultApi* | [**get**](docs/DefaultApi.md#get) | **GET** /webrobot/api/blog/posts/{id} | 
*DefaultApi* | [**get1**](docs/DefaultApi.md#get1) | **GET** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultApi* | [**get2**](docs/DefaultApi.md#get2) | **GET** /webrobot/api/byoc/stacks/{id} | 
*DefaultApi* | [**get3**](docs/DefaultApi.md#get3) | **GET** /webrobot/api/fine-tuning/{id} | 
*DefaultApi* | [**get4**](docs/DefaultApi.md#get4) | **GET** /webrobot/api/admin/platform-autoscaler | 
*DefaultApi* | [**get5**](docs/DefaultApi.md#get5) | **GET** /webrobot/api/admin/platform-capacity | 
*DefaultApi* | [**get6**](docs/DefaultApi.md#get6) | **GET** /webrobot/api/strategies/{id} | 
*DefaultApi* | [**get7**](docs/DefaultApi.md#get7) | **GET** /webrobot/api/tenant-chat/{tenantId} | 
*DefaultApi* | [**get8**](docs/DefaultApi.md#get8) | **GET** /webrobot/api/vertical-apps/{slug} | 
*DefaultApi* | [**get_agent**](docs/DefaultApi.md#get_agent) | **GET** /webrobot/api/agents/{categoryId}/{agentId} | 
*DefaultApi* | [**get_agent_by_id**](docs/DefaultApi.md#get_agent_by_id) | **GET** /webrobot/api/agents/id/{agentId} | 
*DefaultApi* | [**get_agent_extensions**](docs/DefaultApi.md#get_agent_extensions) | **GET** /webrobot/api/python-extensions/agents/{agentId}/extensions | 
*DefaultApi* | [**get_agent_from_name**](docs/DefaultApi.md#get_agent_from_name) | **GET** /webrobot/api/agents/{categoryId}/name/{agentName} | 
*DefaultApi* | [**get_agent_profile**](docs/DefaultApi.md#get_agent_profile) | **GET** /webrobot/api/public/marketplace/agent-profiles/{id} | 
*DefaultApi* | [**get_agent_python_extensions**](docs/DefaultApi.md#get_agent_python_extensions) | **GET** /webrobot/api/python-extensions/agents/{agentId}/python-extensions | 
*DefaultApi* | [**get_agentic_profile_link**](docs/DefaultApi.md#get_agentic_profile_link) | **GET** /webrobot/api/agents/{agentId}/agentic-profile | 
*DefaultApi* | [**get_all_agents**](docs/DefaultApi.md#get_all_agents) | **GET** /webrobot/api/agents/{categoryId} | 
*DefaultApi* | [**get_all_agents_across_categories**](docs/DefaultApi.md#get_all_agents_across_categories) | **GET** /webrobot/api/agents | 
*DefaultApi* | [**get_all_categories**](docs/DefaultApi.md#get_all_categories) | **GET** /webrobot/api/categories | 
*DefaultApi* | [**get_all_cloud_credentials**](docs/DefaultApi.md#get_all_cloud_credentials) | **GET** /webrobot/api/cloud-credentials | 
*DefaultApi* | [**get_all_datasets**](docs/DefaultApi.md#get_all_datasets) | **GET** /webrobot/api/datasets | 
*DefaultApi* | [**get_all_installations**](docs/DefaultApi.md#get_all_installations) | **GET** /webrobot/api/admin/plugin-installations | 
*DefaultApi* | [**get_all_jobs**](docs/DefaultApi.md#get_all_jobs) | **GET** /webrobot/api/jobs | 
*DefaultApi* | [**get_all_projects**](docs/DefaultApi.md#get_all_projects) | **GET** /webrobot/api/projects | 
*DefaultApi* | [**get_all_tasks**](docs/DefaultApi.md#get_all_tasks) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks | 
*DefaultApi* | [**get_all_versions**](docs/DefaultApi.md#get_all_versions) | **GET** /webrobot/api/admin/etl-library-versions | 
*DefaultApi* | [**get_analytics_report**](docs/DefaultApi.md#get_analytics_report) | **GET** /webrobot/api/analytics/reports/{id} | 
*DefaultApi* | [**get_billing_plans**](docs/DefaultApi.md#get_billing_plans) | **GET** /webrobot/api/billing/plans | 
*DefaultApi* | [**get_bootstrap_status**](docs/DefaultApi.md#get_bootstrap_status) | **GET** /webrobot/api/ean-image-sourcing/bootstrap/status | 
*DefaultApi* | [**get_bundle_scan**](docs/DefaultApi.md#get_bundle_scan) | **GET** /webrobot/api/admin/bundles/{id}/scan | 
*DefaultApi* | [**get_by_id**](docs/DefaultApi.md#get_by_id) | **GET** /api/strapi-tables/{table}/{id} | 
*DefaultApi* | [**get_cached_pipeline**](docs/DefaultApi.md#get_cached_pipeline) | **GET** /webrobot/api/agentic/profiles/{id}/cached-pipeline | 
*DefaultApi* | [**get_capabilities**](docs/DefaultApi.md#get_capabilities) | **GET** /webrobot/cloud/spark/capabilities | 
*DefaultApi* | [**get_catalog_stages**](docs/DefaultApi.md#get_catalog_stages) | **GET** /webrobot/api/demo/catalog/stages | 
*DefaultApi* | [**get_category**](docs/DefaultApi.md#get_category) | **GET** /webrobot/api/categories/id/{categoryId} | 
*DefaultApi* | [**get_category_from_name**](docs/DefaultApi.md#get_category_from_name) | **GET** /webrobot/api/categories/{categoryName} | 
*DefaultApi* | [**get_cloud_credential_by_id**](docs/DefaultApi.md#get_cloud_credential_by_id) | **GET** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultApi* | [**get_cloud_credentials_by_provider**](docs/DefaultApi.md#get_cloud_credentials_by_provider) | **GET** /webrobot/api/cloud-credentials/provider/{provider} | 
*DefaultApi* | [**get_cron_job**](docs/DefaultApi.md#get_cron_job) | **GET** /webrobot/cloud/scheduler/cronjobs/{name} | 
*DefaultApi* | [**get_current_user**](docs/DefaultApi.md#get_current_user) | **GET** /webrobot/api/auth/me | 
*DefaultApi* | [**get_dataset**](docs/DefaultApi.md#get_dataset) | **GET** /webrobot/api/datasets/{datasetId} | 
*DefaultApi* | [**get_dataset_fields**](docs/DefaultApi.md#get_dataset_fields) | **GET** /webrobot/api/datasets/{datasetId}/fields | 
*DefaultApi* | [**get_dataset_info_by_task**](docs/DefaultApi.md#get_dataset_info_by_task) | **GET** /webrobot/api/datasets/query/task/{taskId}/info | 
*DefaultApi* | [**get_effective_entitlements**](docs/DefaultApi.md#get_effective_entitlements) | **GET** /webrobot/api/etl/entitlements | 
*DefaultApi* | [**get_end_customer**](docs/DefaultApi.md#get_end_customer) | **GET** /webrobot/api/projects/id/{projectId}/end-customer | 
*DefaultApi* | [**get_execution_logs**](docs/DefaultApi.md#get_execution_logs) | **GET** /webrobot/api/demo/executions/{executionId}/logs | 
*DefaultApi* | [**get_execution_logs1**](docs/DefaultApi.md#get_execution_logs1) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/logs | 
*DefaultApi* | [**get_execution_output**](docs/DefaultApi.md#get_execution_output) | **GET** /webrobot/api/demo/executions/{executionId}/output | 
*DefaultApi* | [**get_execution_status**](docs/DefaultApi.md#get_execution_status) | **GET** /webrobot/api/demo/executions/{executionId}/status | 
*DefaultApi* | [**get_execution_status1**](docs/DefaultApi.md#get_execution_status1) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/status | 
*DefaultApi* | [**get_health**](docs/DefaultApi.md#get_health) | **GET** /health | 
*DefaultApi* | [**get_hf_repo_stats**](docs/DefaultApi.md#get_hf_repo_stats) | **GET** /webrobot/api/ai-providers/providers/huggingface/{type}/{owner}/{repo}/stats | 
*DefaultApi* | [**get_html**](docs/DefaultApi.md#get_html) | **GET** /webrobot/api/html/{url}/{protocol} | 
*DefaultApi* | [**get_images_simplified**](docs/DefaultApi.md#get_images_simplified) | **POST** /webrobot/api/ean-image-sourcing/{country}/images | 
*DefaultApi* | [**get_info**](docs/DefaultApi.md#get_info) | **GET** /webrobot/cloud/spark/info | 
*DefaultApi* | [**get_info1**](docs/DefaultApi.md#get_info1) | **GET** /webrobot/cloud/training/info | 
*DefaultApi* | [**get_info2**](docs/DefaultApi.md#get_info2) | **GET** /webrobot/api/tenant/info | 
*DefaultApi* | [**get_installation_by_id**](docs/DefaultApi.md#get_installation_by_id) | **GET** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultApi* | [**get_job**](docs/DefaultApi.md#get_job) | **GET** /webrobot/api/ai-providers/jobs/{id} | 
*DefaultApi* | [**get_job1**](docs/DefaultApi.md#get_job1) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultApi* | [**get_job_by_id**](docs/DefaultApi.md#get_job_by_id) | **GET** /webrobot/api/jobs/{jobId} | 
*DefaultApi* | [**get_job_logs**](docs/DefaultApi.md#get_job_logs) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/logs | 
*DefaultApi* | [**get_job_metrics**](docs/DefaultApi.md#get_job_metrics) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/metrics | 
*DefaultApi* | [**get_latest_job_output**](docs/DefaultApi.md#get_latest_job_output) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/latest-output | 
*DefaultApi* | [**get_latest_pipeline_output**](docs/DefaultApi.md#get_latest_pipeline_output) | **GET** /webrobot/api/projects/latest-output | 
*DefaultApi* | [**get_marketplace_seller_payout**](docs/DefaultApi.md#get_marketplace_seller_payout) | **GET** /webrobot/api/billing/plans/marketplace-seller/{kind}/{itemId} | 
*DefaultApi* | [**get_mcp_server**](docs/DefaultApi.md#get_mcp_server) | **GET** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultApi* | [**get_one**](docs/DefaultApi.md#get_one) | **GET** /webrobot/api/data/{collection}/{id} | 
*DefaultApi* | [**get_one1**](docs/DefaultApi.md#get_one1) | **GET** /webrobot/api/tasks/{taskId} | 
*DefaultApi* | [**get_one2**](docs/DefaultApi.md#get_one2) | **GET** /webrobot/api/auth/users/{id} | 
*DefaultApi* | [**get_organization**](docs/DefaultApi.md#get_organization) | **GET** /webrobot/api/auth/organizations/{id} | 
*DefaultApi* | [**get_organization_plugins**](docs/DefaultApi.md#get_organization_plugins) | **GET** /webrobot/api/admin/plugin-installations/../organizations/{organizationId}/plugin-installations | 
*DefaultApi* | [**get_organization_users**](docs/DefaultApi.md#get_organization_users) | **GET** /webrobot/api/auth/organizations/{id}/users | 
*DefaultApi* | [**get_partner_billing_split**](docs/DefaultApi.md#get_partner_billing_split) | **GET** /webrobot/api/billing/plans/partner-split/{orgId} | 
*DefaultApi* | [**get_partner_tenants**](docs/DefaultApi.md#get_partner_tenants) | **GET** /webrobot/api/billing/plans/partner-tenants/{orgId} | 
*DefaultApi* | [**get_partners_by_type**](docs/DefaultApi.md#get_partners_by_type) | **GET** /webrobot/api/auth/partners/{type} | 
*DefaultApi* | [**get_pipeline**](docs/DefaultApi.md#get_pipeline) | **GET** /webrobot/api/public/marketplace/pipelines/{id} | 
*DefaultApi* | [**get_plugin_info**](docs/DefaultApi.md#get_plugin_info) | **GET** /webrobot/api/demo/info | 
*DefaultApi* | [**get_plugin_info1**](docs/DefaultApi.md#get_plugin_info1) | **GET** /webrobot/api/ean-image-sourcing/info | 
*DefaultApi* | [**get_plugin_info2**](docs/DefaultApi.md#get_plugin_info2) | **GET** /webrobot/api/python-extensions/info | 
*DefaultApi* | [**get_plugin_organizations**](docs/DefaultApi.md#get_plugin_organizations) | **GET** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations | 
*DefaultApi* | [**get_plugin_usage**](docs/DefaultApi.md#get_plugin_usage) | **GET** /webrobot/api/admin/plugins/{pluginId}/usage | 
*DefaultApi* | [**get_profile**](docs/DefaultApi.md#get_profile) | **GET** /webrobot/api/agentic/profiles/{id} | 
*DefaultApi* | [**get_project**](docs/DefaultApi.md#get_project) | **GET** /webrobot/api/projects/id/{projectId} | 
*DefaultApi* | [**get_project_from_name**](docs/DefaultApi.md#get_project_from_name) | **GET** /webrobot/api/projects/{projectName} | 
*DefaultApi* | [**get_project_jobs**](docs/DefaultApi.md#get_project_jobs) | **GET** /webrobot/api/projects/id/{projectId}/jobs | 
*DefaultApi* | [**get_project_metrics**](docs/DefaultApi.md#get_project_metrics) | **GET** /webrobot/api/projects/id/{projectId}/metrics | 
*DefaultApi* | [**get_project_schedule**](docs/DefaultApi.md#get_project_schedule) | **GET** /webrobot/api/projects/id/{projectId}/schedule | 
*DefaultApi* | [**get_registered_remote**](docs/DefaultApi.md#get_registered_remote) | **GET** /webrobot/api/demo/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**get_registered_remote1**](docs/DefaultApi.md#get_registered_remote1) | **GET** /webrobot/api/tenant/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**get_rendered_profile**](docs/DefaultApi.md#get_rendered_profile) | **GET** /webrobot/api/agentic/profiles/{id}/rendered | 
*DefaultApi* | [**get_resolved_pipeline_yaml**](docs/DefaultApi.md#get_resolved_pipeline_yaml) | **GET** /webrobot/api/agents/{agentId}/pipeline-yaml | 
*DefaultApi* | [**get_social_post**](docs/DefaultApi.md#get_social_post) | **GET** /webrobot/api/social/posts/{id} | 
*DefaultApi* | [**get_stage**](docs/DefaultApi.md#get_stage) | **GET** /webrobot/api/manifest/stages/{name} | 
*DefaultApi* | [**get_status**](docs/DefaultApi.md#get_status) | **GET** /webrobot/api/ean-image-sourcing/{country}/status | 
*DefaultApi* | [**get_supported_extension_types**](docs/DefaultApi.md#get_supported_extension_types) | **GET** /webrobot/api/python-extensions/supported-types | 
*DefaultApi* | [**get_supported_models**](docs/DefaultApi.md#get_supported_models) | **GET** /webrobot/api/ai-providers/providers/{provider}/models | 
*DefaultApi* | [**get_supported_providers**](docs/DefaultApi.md#get_supported_providers) | **GET** /webrobot/api/ai-providers/providers | 
*DefaultApi* | [**get_system_logs**](docs/DefaultApi.md#get_system_logs) | **GET** /webrobot/api/projects/admin/system-logs | 
*DefaultApi* | [**get_table_columns**](docs/DefaultApi.md#get_table_columns) | **GET** /webrobot/api/datasets/query/columns | 
*DefaultApi* | [**get_task**](docs/DefaultApi.md#get_task) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultApi* | [**get_task_by_output_dataset**](docs/DefaultApi.md#get_task_by_output_dataset) | **GET** /webrobot/api/datasets/query/by-dataset/{datasetId}/task | 
*DefaultApi* | [**get_task_metrics**](docs/DefaultApi.md#get_task_metrics) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/metrics | 
*DefaultApi* | [**get_task_status**](docs/DefaultApi.md#get_task_status) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/status | 
*DefaultApi* | [**get_tenant_pricing**](docs/DefaultApi.md#get_tenant_pricing) | **GET** /webrobot/api/billing/plans/tenant-pricing/{orgId} | 
*DefaultApi* | [**get_terms**](docs/DefaultApi.md#get_terms) | **GET** /webrobot/api/public/marketplace/terms | 
*DefaultApi* | [**get_tour_state**](docs/DefaultApi.md#get_tour_state) | **GET** /webrobot/api/auth/me/tour | 
*DefaultApi* | [**get_training_logs**](docs/DefaultApi.md#get_training_logs) | **GET** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/logs | 
*DefaultApi* | [**get_training_status**](docs/DefaultApi.md#get_training_status) | **GET** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/status | 
*DefaultApi* | [**get_ui_definitions**](docs/DefaultApi.md#get_ui_definitions) | **GET** /webrobot/api/admin/plugin-installations/ui-definitions | 
*DefaultApi* | [**get_url_download**](docs/DefaultApi.md#get_url_download) | **GET** /webrobot/api/package/download | 
*DefaultApi* | [**get_url_upload**](docs/DefaultApi.md#get_url_upload) | **GET** /webrobot/api/package/upload | 
*DefaultApi* | [**get_user_invite**](docs/DefaultApi.md#get_user_invite) | **GET** /webrobot/api/auth/user-invites/{id} | 
*DefaultApi* | [**get_user_invites**](docs/DefaultApi.md#get_user_invites) | **GET** /webrobot/api/auth/user-invites | 
*DefaultApi* | [**get_version_by_build_type_and_build_number**](docs/DefaultApi.md#get_version_by_build_type_and_build_number) | **GET** /webrobot/api/admin/etl-library-versions/build-type/{buildType}/build-number/{buildNumber} | 
*DefaultApi* | [**get_version_by_id**](docs/DefaultApi.md#get_version_by_id) | **GET** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultApi* | [**grant**](docs/DefaultApi.md#grant) | **POST** /webrobot/api/credits/grant | 
*DefaultApi* | [**grant_user_credits**](docs/DefaultApi.md#grant_user_credits) | **POST** /webrobot/api/vertical-apps/{slug}/credits/grant | 
*DefaultApi* | [**health_check**](docs/DefaultApi.md#health_check) | **GET** /webrobot/cloud/spark/health | 
*DefaultApi* | [**health_check1**](docs/DefaultApi.md#health_check1) | **GET** /webrobot/cloud/training/health | 
*DefaultApi* | [**heartbeat**](docs/DefaultApi.md#heartbeat) | **POST** /webrobot/api/byoc/hard-clusters/heartbeat | 
*DefaultApi* | [**holders**](docs/DefaultApi.md#holders) | **GET** /webrobot/api/cap-table/holders | 
*DefaultApi* | [**hook_secret**](docs/DefaultApi.md#hook_secret) | **GET** /webrobot/api/vertical-apps/{slug}/hook-secret | 
*DefaultApi* | [**import_members**](docs/DefaultApi.md#import_members) | **POST** /webrobot/api/investor-relations/members/import | 
*DefaultApi* | [**imposta_limiti**](docs/DefaultApi.md#imposta_limiti) | **PUT** /webrobot/api/trading/bots/limits | 
*DefaultApi* | [**index_dataset**](docs/DefaultApi.md#index_dataset) | **POST** /webrobot/api/datasets/{datasetId}/index | 
*DefaultApi* | [**index_dataset_to_elasticsearch**](docs/DefaultApi.md#index_dataset_to_elasticsearch) | **POST** /webrobot/api/datasets/query/{datasetId}/index/elasticsearch | 
*DefaultApi* | [**infer**](docs/DefaultApi.md#infer) | **POST** /webrobot/api/llm/infer | 
*DefaultApi* | [**infer_variables**](docs/DefaultApi.md#infer_variables) | **POST** /webrobot/api/demo/wizard/infer-variables | 
*DefaultApi* | [**infer_variables1**](docs/DefaultApi.md#infer_variables1) | **POST** /webrobot/api/tenant/wizard/infer-variables | 
*DefaultApi* | [**inference_status**](docs/DefaultApi.md#inference_status) | **GET** /webrobot/api/ai-providers/providers/eurohpc/inference/{jobId} | 
*DefaultApi* | [**ingest**](docs/DefaultApi.md#ingest) | **POST** /webrobot/api/rag/ingest | 
*DefaultApi* | [**insert**](docs/DefaultApi.md#insert) | **POST** /api/strapi-tables/{table} | 
*DefaultApi* | [**install**](docs/DefaultApi.md#install) | **POST** /webrobot/api/vertical-catalog/{source}/install | 
*DefaultApi* | [**install_bundle**](docs/DefaultApi.md#install_bundle) | **POST** /webrobot/api/admin/bundles/install | 
*DefaultApi* | [**invite**](docs/DefaultApi.md#invite) | **POST** /webrobot/api/investor-onboarding/investors/{id}/invite | 
*DefaultApi* | [**invite_by_token**](docs/DefaultApi.md#invite_by_token) | **GET** /webrobot/api/auth/user-invites/token/{token} | 
*DefaultApi* | [**issue**](docs/DefaultApi.md#issue) | **POST** /webrobot/api/cap-table/certificates/issue | 
*DefaultApi* | [**issue_all**](docs/DefaultApi.md#issue_all) | **POST** /webrobot/api/cap-table/certificates/issue-all | 
*DefaultApi* | [**job_completion_webhook**](docs/DefaultApi.md#job_completion_webhook) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/completion | 
*DefaultApi* | [**job_credentials**](docs/DefaultApi.md#job_credentials) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/credentials | 
*DefaultApi* | [**join_key**](docs/DefaultApi.md#join_key) | **POST** /webrobot/api/byoc/hard-clusters/{id}/join-key | 
*DefaultApi* | [**launch_offer_status**](docs/DefaultApi.md#launch_offer_status) | **GET** /webrobot/api/vertical-catalog/launch-offer | 
*DefaultApi* | [**leggi_limiti**](docs/DefaultApi.md#leggi_limiti) | **GET** /webrobot/api/trading/bots/limits | 
*DefaultApi* | [**leggi_pesi**](docs/DefaultApi.md#leggi_pesi) | **GET** /webrobot/api/trading/bots/{id}/weights | 
*DefaultApi* | [**license_collected**](docs/DefaultApi.md#license_collected) | **POST** /webrobot/api/byoc/hard-clusters/{id}/license/collected | 
*DefaultApi* | [**license_sweep**](docs/DefaultApi.md#license_sweep) | **POST** /webrobot/api/byoc/hard-clusters/license/sweep | 
*DefaultApi* | [**licenza_organizzazione**](docs/DefaultApi.md#licenza_organizzazione) | **GET** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId} | 
*DefaultApi* | [**licenze_organizzazioni**](docs/DefaultApi.md#licenze_organizzazioni) | **GET** /webrobot/api/byoc/hard-clusters/licenses/organizations | 
*DefaultApi* | [**link**](docs/DefaultApi.md#link) | **POST** /webrobot/api/investor-relations/members/{id}/link | 
*DefaultApi* | [**list**](docs/DefaultApi.md#list) | **GET** /webrobot/api/tenant/list | 
*DefaultApi* | [**list1**](docs/DefaultApi.md#list1) | **GET** /webrobot/api/admin/audit-events | 
*DefaultApi* | [**list10**](docs/DefaultApi.md#list10) | **GET** /webrobot/api/fine-tuning | 
*DefaultApi* | [**list11**](docs/DefaultApi.md#list11) | **GET** /webrobot/api/catalog/templates | 
*DefaultApi* | [**list12**](docs/DefaultApi.md#list12) | **GET** /webrobot/api/data/{collection} | 
*DefaultApi* | [**list13**](docs/DefaultApi.md#list13) | **GET** /webrobot/api/cap-table/certificates | 
*DefaultApi* | [**list14**](docs/DefaultApi.md#list14) | **GET** /webrobot/api/strategies | 
*DefaultApi* | [**list15**](docs/DefaultApi.md#list15) | **GET** /webrobot/api/tasks | 
*DefaultApi* | [**list16**](docs/DefaultApi.md#list16) | **GET** /webrobot/api/tenant-chat | 
*DefaultApi* | [**list17**](docs/DefaultApi.md#list17) | **GET** /webrobot/api/auth/users | 
*DefaultApi* | [**list18**](docs/DefaultApi.md#list18) | **GET** /webrobot/api/vertical-apps | 
*DefaultApi* | [**list19**](docs/DefaultApi.md#list19) | **GET** /webrobot/api/vertical-catalog | 
*DefaultApi* | [**list2**](docs/DefaultApi.md#list2) | **GET** /webrobot/api/agentic/marketplace/listings | 
*DefaultApi* | [**list3**](docs/DefaultApi.md#list3) | **GET** /webrobot/api/blog/posts | 
*DefaultApi* | [**list4**](docs/DefaultApi.md#list4) | **GET** /webrobot/api/public/blog/{site}/posts | 
*DefaultApi* | [**list5**](docs/DefaultApi.md#list5) | **GET** /webrobot/api/bugs | 
*DefaultApi* | [**list6**](docs/DefaultApi.md#list6) | **GET** /webrobot/api/byoc/hard-clusters | 
*DefaultApi* | [**list7**](docs/DefaultApi.md#list7) | **GET** /webrobot/api/byoc/stacks | 
*DefaultApi* | [**list8**](docs/DefaultApi.md#list8) | **GET** /webrobot/api/crawlability | 
*DefaultApi* | [**list9**](docs/DefaultApi.md#list9) | **GET** /webrobot/api/end-customers | 
*DefaultApi* | [**list_adapters**](docs/DefaultApi.md#list_adapters) | **GET** /webrobot/api/admin/cloud-adapters | 
*DefaultApi* | [**list_agent_profiles**](docs/DefaultApi.md#list_agent_profiles) | **GET** /webrobot/api/public/marketplace/agent-profiles | 
*DefaultApi* | [**list_agentic_schedules**](docs/DefaultApi.md#list_agentic_schedules) | **GET** /webrobot/api/agentic/schedules | 
*DefaultApi* | [**list_agents_for_profile**](docs/DefaultApi.md#list_agents_for_profile) | **GET** /webrobot/api/agentic/profiles/{id}/agents | 
*DefaultApi* | [**list_all_refund_requests**](docs/DefaultApi.md#list_all_refund_requests) | **GET** /webrobot/api/refunds | 
*DefaultApi* | [**list_analytics_reports**](docs/DefaultApi.md#list_analytics_reports) | **GET** /webrobot/api/analytics/reports | 
*DefaultApi* | [**list_api_keys**](docs/DefaultApi.md#list_api_keys) | **GET** /webrobot/api/auth/api-keys | 
*DefaultApi* | [**list_assignees**](docs/DefaultApi.md#list_assignees) | **GET** /webrobot/api/projects/id/{projectId}/assignees | 
*DefaultApi* | [**list_available**](docs/DefaultApi.md#list_available) | **GET** /webrobot/api/admin/cloud-adapters/available | 
*DefaultApi* | [**list_bundles**](docs/DefaultApi.md#list_bundles) | **GET** /webrobot/api/admin/bundles | 
*DefaultApi* | [**list_bundles1**](docs/DefaultApi.md#list_bundles1) | **GET** /webrobot/api/public/marketplace/bundles | 
*DefaultApi* | [**list_byoc_trial_offers**](docs/DefaultApi.md#list_byoc_trial_offers) | **GET** /webrobot/api/billing/byoc-trial/offers | 
*DefaultApi* | [**list_captcha_notifications**](docs/DefaultApi.md#list_captcha_notifications) | **GET** /webrobot/api/demo/notifications/captcha | 
*DefaultApi* | [**list_captcha_notifications1**](docs/DefaultApi.md#list_captcha_notifications1) | **GET** /webrobot/api/tenant/notifications/captcha | 
*DefaultApi* | [**list_charges**](docs/DefaultApi.md#list_charges) | **GET** /webrobot/api/admin/marketplace-billing/charges | 
*DefaultApi* | [**list_cli_plugins**](docs/DefaultApi.md#list_cli_plugins) | **GET** /webrobot/api/admin/bundles/cli-plugins-list | 
*DefaultApi* | [**list_cron_jobs**](docs/DefaultApi.md#list_cron_jobs) | **GET** /webrobot/cloud/scheduler/cronjobs | 
*DefaultApi* | [**list_demos**](docs/DefaultApi.md#list_demos) | **GET** /webrobot/api/demo/list | 
*DefaultApi* | [**list_demos1**](docs/DefaultApi.md#list_demos1) | **GET** /webrobot/api/demo/agentic/list | 
*DefaultApi* | [**list_executions**](docs/DefaultApi.md#list_executions) | **GET** /webrobot/api/agentic/executions | 
*DefaultApi* | [**list_investors**](docs/DefaultApi.md#list_investors) | **GET** /webrobot/api/investor-onboarding/investors | 
*DefaultApi* | [**list_jobs**](docs/DefaultApi.md#list_jobs) | **GET** /webrobot/api/ai-providers/jobs | 
*DefaultApi* | [**list_mcp_servers**](docs/DefaultApi.md#list_mcp_servers) | **GET** /webrobot/api/agentic/mcp-servers | 
*DefaultApi* | [**list_my_adapters**](docs/DefaultApi.md#list_my_adapters) | **GET** /webrobot/api/admin/cloud-adapters/mine | 
*DefaultApi* | [**list_my_hf_datasets**](docs/DefaultApi.md#list_my_hf_datasets) | **GET** /webrobot/api/ai-providers/providers/huggingface/datasets | 
*DefaultApi* | [**list_my_hf_models**](docs/DefaultApi.md#list_my_hf_models) | **GET** /webrobot/api/ai-providers/providers/huggingface/models | 
*DefaultApi* | [**list_network_nodes**](docs/DefaultApi.md#list_network_nodes) | **GET** /webrobot/api/byoc/hard-clusters/{id}/network-nodes | 
*DefaultApi* | [**list_nodes**](docs/DefaultApi.md#list_nodes) | **GET** /webrobot/api/byoc/hard-clusters/{id}/nodes | 
*DefaultApi* | [**list_organizations**](docs/DefaultApi.md#list_organizations) | **GET** /webrobot/api/auth/organizations | 
*DefaultApi* | [**list_payouts**](docs/DefaultApi.md#list_payouts) | **GET** /webrobot/api/admin/marketplace-billing/payouts | 
*DefaultApi* | [**list_pipelines**](docs/DefaultApi.md#list_pipelines) | **GET** /webrobot/api/public/marketplace/pipelines | 
*DefaultApi* | [**list_plugins**](docs/DefaultApi.md#list_plugins) | **GET** /webrobot/api/admin/plugins | 
*DefaultApi* | [**list_profiles**](docs/DefaultApi.md#list_profiles) | **GET** /webrobot/api/agentic/profiles | 
*DefaultApi* | [**list_providers**](docs/DefaultApi.md#list_providers) | **GET** /webrobot/api/llm/providers | 
*DefaultApi* | [**list_refund_requests**](docs/DefaultApi.md#list_refund_requests) | **GET** /webrobot/api/public/refunds | 
*DefaultApi* | [**list_revenue_share**](docs/DefaultApi.md#list_revenue_share) | **GET** /webrobot/api/admin/agency-billing/revenue-share | 
*DefaultApi* | [**list_rounds**](docs/DefaultApi.md#list_rounds) | **GET** /webrobot/api/investor-onboarding/rounds | 
*DefaultApi* | [**list_social_automations**](docs/DefaultApi.md#list_social_automations) | **GET** /webrobot/api/social/automations | 
*DefaultApi* | [**list_social_chat_messages**](docs/DefaultApi.md#list_social_chat_messages) | **GET** /webrobot/api/social/chatbots/{id}/messages | 
*DefaultApi* | [**list_social_chatbots**](docs/DefaultApi.md#list_social_chatbots) | **GET** /webrobot/api/social/chatbots | 
*DefaultApi* | [**list_social_connections**](docs/DefaultApi.md#list_social_connections) | **GET** /webrobot/api/social/connections | 
*DefaultApi* | [**list_social_contacts**](docs/DefaultApi.md#list_social_contacts) | **GET** /webrobot/api/social/contacts | 
*DefaultApi* | [**list_social_interactions**](docs/DefaultApi.md#list_social_interactions) | **GET** /webrobot/api/social/interactions | 
*DefaultApi* | [**list_social_media**](docs/DefaultApi.md#list_social_media) | **GET** /webrobot/api/social/media | 
*DefaultApi* | [**list_social_platforms**](docs/DefaultApi.md#list_social_platforms) | **GET** /webrobot/api/social/platforms | 
*DefaultApi* | [**list_social_posts**](docs/DefaultApi.md#list_social_posts) | **GET** /webrobot/api/social/posts | 
*DefaultApi* | [**list_sources**](docs/DefaultApi.md#list_sources) | **GET** /webrobot/api/catalog/sources | 
*DefaultApi* | [**list_stages**](docs/DefaultApi.md#list_stages) | **GET** /webrobot/api/catalog/stages | 
*DefaultApi* | [**list_stages1**](docs/DefaultApi.md#list_stages1) | **GET** /webrobot/api/manifest/stages | 
*DefaultApi* | [**list_tables**](docs/DefaultApi.md#list_tables) | **GET** /webrobot/api/datasets/query/tables | 
*DefaultApi* | [**list_triggers**](docs/DefaultApi.md#list_triggers) | **GET** /webrobot/api/agentic/triggers | 
*DefaultApi* | [**lock_agent**](docs/DefaultApi.md#lock_agent) | **POST** /webrobot/api/agents/lock/{agentId} | 
*DefaultApi* | [**log**](docs/DefaultApi.md#log) | **GET** /webrobot/api/trading/backtests/{id}/logs | 
*DefaultApi* | [**login**](docs/DefaultApi.md#login) | **POST** /webrobot/api/auth/login | 
*DefaultApi* | [**machine_quote**](docs/DefaultApi.md#machine_quote) | **GET** /webrobot/api/tenant-chat/machine/quote | 
*DefaultApi* | [**mark_claude_directory**](docs/DefaultApi.md#mark_claude_directory) | **POST** /webrobot/api/auth/me/claude-directory | 
*DefaultApi* | [**mark_failed**](docs/DefaultApi.md#mark_failed) | **POST** /webrobot/api/admin/marketplace-billing/charges/by-invoice/{invoiceId}/mark-failed | 
*DefaultApi* | [**mark_funds**](docs/DefaultApi.md#mark_funds) | **POST** /webrobot/api/investor-onboarding/investors/{id}/funds | 
*DefaultApi* | [**mark_kyc**](docs/DefaultApi.md#mark_kyc) | **POST** /webrobot/api/investor-onboarding/investors/{id}/kyc | 
*DefaultApi* | [**mark_paid**](docs/DefaultApi.md#mark_paid) | **POST** /webrobot/api/admin/marketplace-billing/charges/by-invoice/{invoiceId}/mark-paid | 
*DefaultApi* | [**mark_social_contacts_synced**](docs/DefaultApi.md#mark_social_contacts_synced) | **POST** /webrobot/api/social/contacts/synced | 
*DefaultApi* | [**mark_zombie_tasks**](docs/DefaultApi.md#mark_zombie_tasks) | **POST** /webrobot/api/projects/admin/tasks/mark-zombies | 
*DefaultApi* | [**marketplace_materialized**](docs/DefaultApi.md#marketplace_materialized) | **POST** /webrobot/api/byoc/hard-clusters/marketplace/materialized | 
*DefaultApi* | [**marketplace_pending**](docs/DefaultApi.md#marketplace_pending) | **POST** /webrobot/api/byoc/hard-clusters/marketplace/pending | 
*DefaultApi* | [**mcp_token**](docs/DefaultApi.md#mcp_token) | **GET** /webrobot/api/vertical-apps/{slug}/mcp-token | 
*DefaultApi* | [**me**](docs/DefaultApi.md#me) | **POST** /webrobot/api/public/investor-relations/me | 
*DefaultApi* | [**media**](docs/DefaultApi.md#media) | **GET** /webrobot/api/public/blog/media/{file} | 
*DefaultApi* | [**meeting**](docs/DefaultApi.md#meeting) | **POST** /webrobot/api/investor-relations/threads/{id}/meeting | 
*DefaultApi* | [**meeting1**](docs/DefaultApi.md#meeting1) | **POST** /webrobot/api/public/investor-relations/meeting | 
*DefaultApi* | [**members**](docs/DefaultApi.md#members) | **GET** /webrobot/api/investor-relations/members | 
*DefaultApi* | [**mfa_challenge**](docs/DefaultApi.md#mfa_challenge) | **POST** /webrobot/api/auth/mfa/challenge | 
*DefaultApi* | [**mfa_confirm_enroll**](docs/DefaultApi.md#mfa_confirm_enroll) | **POST** /webrobot/api/auth/mfa/confirm-enroll | 
*DefaultApi* | [**mfa_disable**](docs/DefaultApi.md#mfa_disable) | **POST** /webrobot/api/auth/mfa/disable | 
*DefaultApi* | [**mfa_enroll**](docs/DefaultApi.md#mfa_enroll) | **POST** /webrobot/api/auth/mfa/enroll | 
*DefaultApi* | [**mfa_status**](docs/DefaultApi.md#mfa_status) | **GET** /webrobot/api/auth/mfa/status | 
*DefaultApi* | [**mie**](docs/DefaultApi.md#mie) | **GET** /webrobot/api/runtimes/mine | 
*DefaultApi* | [**mine**](docs/DefaultApi.md#mine) | **GET** /webrobot/api/agentic/marketplace/listings/mine | 
*DefaultApi* | [**mine1**](docs/DefaultApi.md#mine1) | **GET** /webrobot/api/byoc/hard-clusters/mine | 
*DefaultApi* | [**mint**](docs/DefaultApi.md#mint) | **POST** /webrobot/api/marketplace/clone-token | 
*DefaultApi* | [**models**](docs/DefaultApi.md#models) | **GET** /webrobot/api/llm-broker/v1/models | 
*DefaultApi* | [**my_byoc_trial**](docs/DefaultApi.md#my_byoc_trial) | **GET** /webrobot/api/billing/byoc-trial/mine | 
*DefaultApi* | [**new_thread**](docs/DefaultApi.md#new_thread) | **POST** /webrobot/api/public/investor-relations/new-thread | 
*DefaultApi* | [**next_social_slots**](docs/DefaultApi.md#next_social_slots) | **GET** /webrobot/api/social/connections/{id}/slots | 
*DefaultApi* | [**offer_byoc_trial**](docs/DefaultApi.md#offer_byoc_trial) | **POST** /webrobot/api/billing/byoc-trial/offers | 
*DefaultApi* | [**options**](docs/DefaultApi.md#options) | **GET** /webrobot/api/llm-gateway/options | 
*DefaultApi* | [**org_message_organizations**](docs/DefaultApi.md#org_message_organizations) | **GET** /webrobot/api/org-messages/organizations | 
*DefaultApi* | [**org_message_thread**](docs/DefaultApi.md#org_message_thread) | **GET** /webrobot/api/org-messages/threads/{id} | 
*DefaultApi* | [**org_message_threads**](docs/DefaultApi.md#org_message_threads) | **GET** /webrobot/api/org-messages/threads | 
*DefaultApi* | [**org_messages_unread**](docs/DefaultApi.md#org_messages_unread) | **GET** /webrobot/api/org-messages/unread | 
*DefaultApi* | [**packs**](docs/DefaultApi.md#packs) | **GET** /webrobot/api/credits/packs | 
*DefaultApi* | [**patch**](docs/DefaultApi.md#patch) | **PATCH** /webrobot/api/data/{collection}/{id} | 
*DefaultApi* | [**pause_agentic_schedule**](docs/DefaultApi.md#pause_agentic_schedule) | **POST** /webrobot/api/agentic/schedule/{name}/pause | 
*DefaultApi* | [**pdf**](docs/DefaultApi.md#pdf) | **GET** /webrobot/api/cap-table/certificates/{id}/pdf | 
*DefaultApi* | [**pipeline_draft_delete**](docs/DefaultApi.md#pipeline_draft_delete) | **DELETE** /webrobot/api/tenant/pipeline-draft | 
*DefaultApi* | [**pipeline_draft_get**](docs/DefaultApi.md#pipeline_draft_get) | **GET** /webrobot/api/tenant/pipeline-draft | 
*DefaultApi* | [**pipeline_draft_put**](docs/DefaultApi.md#pipeline_draft_put) | **PUT** /webrobot/api/tenant/pipeline-draft | 
*DefaultApi* | [**portafoglio**](docs/DefaultApi.md#portafoglio) | **GET** /webrobot/api/trading/bots/{id}/portfolio | 
*DefaultApi* | [**post**](docs/DefaultApi.md#post) | **POST** /webrobot/api/investor-relations/threads/{id}/messages | 
*DefaultApi* | [**post1**](docs/DefaultApi.md#post1) | **POST** /webrobot/api/public/investor-relations/post | 
*DefaultApi* | [**probe_adapter**](docs/DefaultApi.md#probe_adapter) | **POST** /webrobot/api/admin/cloud-adapters/{providerKey}/probe | 
*DefaultApi* | [**process_yaml_extensions**](docs/DefaultApi.md#process_yaml_extensions) | **POST** /webrobot/api/python-extensions/process-yaml | 
*DefaultApi* | [**profile_versions**](docs/DefaultApi.md#profile_versions) | **GET** /webrobot/api/agentic/profiles/{id}/versions | 
*DefaultApi* | [**promote_byoc_trial**](docs/DefaultApi.md#promote_byoc_trial) | **POST** /webrobot/api/billing/byoc-trial/offers/{id}/promote | 
*DefaultApi* | [**provision**](docs/DefaultApi.md#provision) | **POST** /webrobot/api/byoc/hard-clusters/{id}/provision | 
*DefaultApi* | [**provision_status**](docs/DefaultApi.md#provision_status) | **GET** /webrobot/api/byoc/hard-clusters/{id}/provision-status | 
*DefaultApi* | [**proxy_health**](docs/DefaultApi.md#proxy_health) | **GET** /webrobot/api/agentic/proxy-health | 
*DefaultApi* | [**publish**](docs/DefaultApi.md#publish) | **POST** /webrobot/api/agentic/marketplace/listings | 
*DefaultApi* | [**publish1**](docs/DefaultApi.md#publish1) | **POST** /webrobot/api/vertical-apps/{slug}/publish | 
*DefaultApi* | [**publish_dataset**](docs/DefaultApi.md#publish_dataset) | **POST** /webrobot/api/ai-providers/providers/huggingface/datasets/publish | 
*DefaultApi* | [**publish_model**](docs/DefaultApi.md#publish_model) | **POST** /webrobot/api/ai-providers/providers/huggingface/models/publish | 
*DefaultApi* | [**publish_social_post_now**](docs/DefaultApi.md#publish_social_post_now) | **POST** /webrobot/api/social/posts/{id}/publish-now | 
*DefaultApi* | [**put_draft**](docs/DefaultApi.md#put_draft) | **PUT** /webrobot/api/vertical-apps/{slug}/draft | 
*DefaultApi* | [**put_tour_state**](docs/DefaultApi.md#put_tour_state) | **PUT** /webrobot/api/auth/me/tour | 
*DefaultApi* | [**query**](docs/DefaultApi.md#query) | **POST** /webrobot/api/rag/query | 
*DefaultApi* | [**query_dataset_by_task**](docs/DefaultApi.md#query_dataset_by_task) | **POST** /webrobot/api/datasets/query/task/{taskId} | 
*DefaultApi* | [**query_images**](docs/DefaultApi.md#query_images) | **POST** /webrobot/api/ean-image-sourcing/{country}/query | 
*DefaultApi* | [**rag_query**](docs/DefaultApi.md#rag_query) | **POST** /webrobot/api/demo/rag/query | 
*DefaultApi* | [**rag_query1**](docs/DefaultApi.md#rag_query1) | **POST** /webrobot/api/tenant/rag/query | 
*DefaultApi* | [**rag_status**](docs/DefaultApi.md#rag_status) | **GET** /webrobot/api/demo/rag/status | 
*DefaultApi* | [**rag_status1**](docs/DefaultApi.md#rag_status1) | **GET** /webrobot/api/tenant/rag/status | 
*DefaultApi* | [**reactivate**](docs/DefaultApi.md#reactivate) | **POST** /webrobot/api/byoc/hard-clusters/{id}/reactivate | 
*DefaultApi* | [**reconcile**](docs/DefaultApi.md#reconcile) | **POST** /webrobot/api/sentiment/reconcile | 
*DefaultApi* | [**refresh_organizations_billing_status**](docs/DefaultApi.md#refresh_organizations_billing_status) | **POST** /webrobot/api/auth/organizations/billing/refresh | 
*DefaultApi* | [**refund**](docs/DefaultApi.md#refund) | **POST** /webrobot/api/admin/marketplace-billing/charges/{id}/refund | 
*DefaultApi* | [**register**](docs/DefaultApi.md#register) | **POST** /webrobot/api/oauth/register | 
*DefaultApi* | [**register_plugin**](docs/DefaultApi.md#register_plugin) | **POST** /webrobot/api/admin/plugin-installations | 
*DefaultApi* | [**register_python_extension**](docs/DefaultApi.md#register_python_extension) | **POST** /webrobot/api/python-extensions/python-extensions/register | 
*DefaultApi* | [**register_remote**](docs/DefaultApi.md#register_remote) | **POST** /webrobot/api/demo/wizard/register-remote | 
*DefaultApi* | [**register_remote1**](docs/DefaultApi.md#register_remote1) | **POST** /webrobot/api/tenant/wizard/register-remote | 
*DefaultApi* | [**registra_eventi**](docs/DefaultApi.md#registra_eventi) | **POST** /webrobot/api/trading/bots/{id}/events | 
*DefaultApi* | [**reject_access_request**](docs/DefaultApi.md#reject_access_request) | **POST** /webrobot/api/investor-relations/access-requests/{id}/reject | 
*DefaultApi* | [**reject_bundle**](docs/DefaultApi.md#reject_bundle) | **POST** /webrobot/api/admin/bundles/{id}/reject | 
*DefaultApi* | [**reject_refund_request**](docs/DefaultApi.md#reject_refund_request) | **POST** /webrobot/api/refunds/{id}/reject | 
*DefaultApi* | [**release_event**](docs/DefaultApi.md#release_event) | **POST** /webrobot/api/billing-sync/events/{eventId}/release | 
*DefaultApi* | [**reload**](docs/DefaultApi.md#reload) | **POST** /webrobot/api/tenant-chat/{tenantId}/reload | 
*DefaultApi* | [**reload_chat**](docs/DefaultApi.md#reload_chat) | **POST** /webrobot/api/agentic/chat/reload | 
*DefaultApi* | [**reload_pipelines**](docs/DefaultApi.md#reload_pipelines) | **POST** /webrobot/api/demo/reload-pipelines | 
*DefaultApi* | [**reload_pipelines1**](docs/DefaultApi.md#reload_pipelines1) | **POST** /webrobot/api/tenant/reload-pipelines | 
*DefaultApi* | [**reload_plugins**](docs/DefaultApi.md#reload_plugins) | **POST** /webrobot/api/admin/plugin-installations/reload | 
*DefaultApi* | [**remove**](docs/DefaultApi.md#remove) | **DELETE** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultApi* | [**remove1**](docs/DefaultApi.md#remove1) | **DELETE** /webrobot/api/byoc/stacks/{id} | 
*DefaultApi* | [**remove_job_from_project**](docs/DefaultApi.md#remove_job_from_project) | **DELETE** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultApi* | [**reply_org_message**](docs/DefaultApi.md#reply_org_message) | **POST** /webrobot/api/org-messages/threads/{id}/messages | 
*DefaultApi* | [**reply_social_interaction**](docs/DefaultApi.md#reply_social_interaction) | **POST** /webrobot/api/social/interactions/{id}/reply | 
*DefaultApi* | [**report**](docs/DefaultApi.md#report) | **POST** /webrobot/api/proxy-usage | 
*DefaultApi* | [**report_health**](docs/DefaultApi.md#report_health) | **POST** /webrobot/api/admin/cloud-adapters/{providerKey}/health | 
*DefaultApi* | [**request_access**](docs/DefaultApi.md#request_access) | **POST** /webrobot/api/public/investor-relations/request-access | 
*DefaultApi* | [**request_link**](docs/DefaultApi.md#request_link) | **POST** /webrobot/api/public/investor-relations/request-link | 
*DefaultApi* | [**reschedule_events**](docs/DefaultApi.md#reschedule_events) | **POST** /webrobot/api/streaming/reschedule-events | 
*DefaultApi* | [**resend_user_invite**](docs/DefaultApi.md#resend_user_invite) | **POST** /webrobot/api/auth/user-invites/{id}/resend | 
*DefaultApi* | [**reset_mfa**](docs/DefaultApi.md#reset_mfa) | **POST** /webrobot/api/auth/users/{id}/mfa/reset | 
*DefaultApi* | [**reset_password**](docs/DefaultApi.md#reset_password) | **POST** /webrobot/api/auth/reset-password | 
*DefaultApi* | [**resolve**](docs/DefaultApi.md#resolve) | **GET** /webrobot/api/vertical-apps/runtime/resolve | 
*DefaultApi* | [**resolve_branding**](docs/DefaultApi.md#resolve_branding) | **GET** /webrobot/api/auth/branding/resolve | 
*DefaultApi* | [**resolve_captcha_notification**](docs/DefaultApi.md#resolve_captcha_notification) | **POST** /webrobot/api/demo/notifications/captcha/{id}/resolve | 
*DefaultApi* | [**resolve_captcha_notification1**](docs/DefaultApi.md#resolve_captcha_notification1) | **POST** /webrobot/api/tenant/notifications/captcha/{id}/resolve | 
*DefaultApi* | [**resolve_marketplace_recipe**](docs/DefaultApi.md#resolve_marketplace_recipe) | **POST** /webrobot/api/byoc/hard-clusters/marketplace/resolve | 
*DefaultApi* | [**resolve_organization**](docs/DefaultApi.md#resolve_organization) | **GET** /webrobot/api/billing-sync/organization | 
*DefaultApi* | [**resolve_referral_code**](docs/DefaultApi.md#resolve_referral_code) | **GET** /webrobot/api/billing/plans/referral/{code} | 
*DefaultApi* | [**result**](docs/DefaultApi.md#result) | **GET** /webrobot/api/hpc/sessions/{credentialId}/executions/{executionId}/result | 
*DefaultApi* | [**resume_agentic_schedule**](docs/DefaultApi.md#resume_agentic_schedule) | **POST** /webrobot/api/agentic/schedule/{name}/resume | 
*DefaultApi* | [**revoca_licenza_organizzazione**](docs/DefaultApi.md#revoca_licenza_organizzazione) | **POST** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/revoke | 
*DefaultApi* | [**revoca_nodo_organizzazione**](docs/DefaultApi.md#revoca_nodo_organizzazione) | **POST** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/nodes/{node}/revoke | 
*DefaultApi* | [**revoke**](docs/DefaultApi.md#revoke) | **POST** /webrobot/api/byoc/hard-clusters/{id}/revoke | 
*DefaultApi* | [**revoke1**](docs/DefaultApi.md#revoke1) | **POST** /webrobot/api/oauth/revoke | 
*DefaultApi* | [**revoke_join_key**](docs/DefaultApi.md#revoke_join_key) | **POST** /webrobot/api/byoc/hard-clusters/{id}/join-key/revoke | 
*DefaultApi* | [**revoke_node**](docs/DefaultApi.md#revoke_node) | **POST** /webrobot/api/byoc/hard-clusters/{id}/nodes/{node}/revoke | 
*DefaultApi* | [**revoked_tenants**](docs/DefaultApi.md#revoked_tenants) | **GET** /webrobot/api/byoc/hard-clusters/revoked-tenants | 
*DefaultApi* | [**riattiva_licenza_organizzazione**](docs/DefaultApi.md#riattiva_licenza_organizzazione) | **POST** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/reactivate | 
*DefaultApi* | [**riavvia**](docs/DefaultApi.md#riavvia) | **POST** /webrobot/api/trading/bots/{id}/start | 
*DefaultApi* | [**richiedi**](docs/DefaultApi.md#richiedi) | **POST** /webrobot/api/runtimes/request | 
*DefaultApi* | [**riporta**](docs/DefaultApi.md#riporta) | **POST** /webrobot/api/trading/bots/{id}/report | 
*DefaultApi* | [**roles**](docs/DefaultApi.md#roles) | **GET** /webrobot/api/auth/roles | 
*DefaultApi* | [**rollup**](docs/DefaultApi.md#rollup) | **POST** /webrobot/api/admin/stage-usage/rollup | 
*DefaultApi* | [**rotate_secret**](docs/DefaultApi.md#rotate_secret) | **POST** /webrobot/api/byoc/hard-clusters/{id}/rotate-secret | 
*DefaultApi* | [**run_charges**](docs/DefaultApi.md#run_charges) | **POST** /webrobot/api/admin/marketplace-billing/run-charges | 
*DefaultApi* | [**run_demo**](docs/DefaultApi.md#run_demo) | **POST** /webrobot/api/demo/agentic/run/{profile-name} | 
*DefaultApi* | [**run_health_check**](docs/DefaultApi.md#run_health_check) | **POST** /webrobot/api/admin/cloud-adapters/run-health-check | 
*DefaultApi* | [**run_orchestration_charges**](docs/DefaultApi.md#run_orchestration_charges) | **POST** /webrobot/api/admin/marketplace-billing/run-orchestration-charges | 
*DefaultApi* | [**run_payouts**](docs/DefaultApi.md#run_payouts) | **POST** /webrobot/api/admin/marketplace-billing/run-payouts | 
*DefaultApi* | [**run_provider_endpoint_charges**](docs/DefaultApi.md#run_provider_endpoint_charges) | **POST** /webrobot/api/admin/marketplace-billing/run-provider-endpoint-charges | 
*DefaultApi* | [**run_revenue_share**](docs/DefaultApi.md#run_revenue_share) | **POST** /webrobot/api/admin/agency-billing/run-revenue-share | 
*DefaultApi* | [**runner_token**](docs/DefaultApi.md#runner_token) | **POST** /webrobot/api/agentic/{eid}/runner-token | 
*DefaultApi* | [**runpod_inference_status**](docs/DefaultApi.md#runpod_inference_status) | **GET** /webrobot/api/ai-providers/providers/runpod/inference/{jobId} | 
*DefaultApi* | [**runpod_prepare_status**](docs/DefaultApi.md#runpod_prepare_status) | **GET** /webrobot/api/ai-providers/providers/runpod/prepare/{jobId} | 
*DefaultApi* | [**runtime**](docs/DefaultApi.md#runtime) | **GET** /webrobot/api/strategies/runtime | 
*DefaultApi* | [**runtime_list**](docs/DefaultApi.md#runtime_list) | **GET** /webrobot/api/vertical-apps/runtime/list | 
*DefaultApi* | [**save**](docs/DefaultApi.md#save) | **PUT** /webrobot/api/admin/platform-autoscaler/config | 
*DefaultApi* | [**save_generated_pipeline**](docs/DefaultApi.md#save_generated_pipeline) | **POST** /webrobot/api/demo/save-generated-pipeline | 
*DefaultApi* | [**save_generated_pipeline1**](docs/DefaultApi.md#save_generated_pipeline1) | **POST** /webrobot/api/tenant/save-generated-pipeline | 
*DefaultApi* | [**scan_sweep**](docs/DefaultApi.md#scan_sweep) | **POST** /webrobot/api/admin/bundles/scan-sweep | 
*DefaultApi* | [**scarica**](docs/DefaultApi.md#scarica) | **GET** /webrobot/api/runtimes/download/{token} | 
*DefaultApi* | [**schedule_agentic**](docs/DefaultApi.md#schedule_agentic) | **POST** /webrobot/api/agentic/schedule | 
*DefaultApi* | [**schedule_job**](docs/DefaultApi.md#schedule_job) | **POST** /webrobot/api/ean-image-sourcing/{country}/schedule | 
*DefaultApi* | [**schedule_org_message_meeting**](docs/DefaultApi.md#schedule_org_message_meeting) | **POST** /webrobot/api/org-messages/threads/{id}/meeting | 
*DefaultApi* | [**security_check_python_transform**](docs/DefaultApi.md#security_check_python_transform) | **POST** /webrobot/api/demo/wizard/security-check-python-transform | 
*DefaultApi* | [**security_check_python_transform1**](docs/DefaultApi.md#security_check_python_transform1) | **POST** /webrobot/api/tenant/wizard/security-check-python-transform | 
*DefaultApi* | [**select**](docs/DefaultApi.md#select) | **PUT** /webrobot/api/vertical-catalog/selection | 
*DefaultApi* | [**selector_cache_get**](docs/DefaultApi.md#selector_cache_get) | **GET** /webrobot/api/demo/selector-cache | 
*DefaultApi* | [**selector_cache_get1**](docs/DefaultApi.md#selector_cache_get1) | **GET** /webrobot/api/tenant/selector-cache | 
*DefaultApi* | [**selector_cache_put**](docs/DefaultApi.md#selector_cache_put) | **POST** /webrobot/api/demo/selector-cache | 
*DefaultApi* | [**selector_cache_put1**](docs/DefaultApi.md#selector_cache_put1) | **POST** /webrobot/api/tenant/selector-cache | 
*DefaultApi* | [**send**](docs/DefaultApi.md#send) | **POST** /webrobot/api/email/send | 
*DefaultApi* | [**serve**](docs/DefaultApi.md#serve) | **POST** /webrobot/api/llm-gateway/deployments | 
*DefaultApi* | [**serve_demo_app**](docs/DefaultApi.md#serve_demo_app) | **GET** /webrobot/api/demo/app | 
*DefaultApi* | [**serve_logo**](docs/DefaultApi.md#serve_logo) | **GET** /webrobot/api/public/branding/logo/{orgId} | 
*DefaultApi* | [**serve_static_file**](docs/DefaultApi.md#serve_static_file) | **GET** /webrobot/api/demo/app/{filename} | 
*DefaultApi* | [**set_agentic_profile_link**](docs/DefaultApi.md#set_agentic_profile_link) | **PUT** /webrobot/api/agents/{agentId}/agentic-profile | 
*DefaultApi* | [**set_end_customer**](docs/DefaultApi.md#set_end_customer) | **PUT** /webrobot/api/projects/id/{projectId}/end-customer | 
*DefaultApi* | [**set_hf_repo_visibility**](docs/DefaultApi.md#set_hf_repo_visibility) | **PUT** /webrobot/api/ai-providers/providers/huggingface/{type}/{owner}/{repo}/visibility | 
*DefaultApi* | [**set_managing_agency**](docs/DefaultApi.md#set_managing_agency) | **POST** /webrobot/api/auth/organizations/{id}/managing-agency | 
*DefaultApi* | [**set_mcp_pro_enabled**](docs/DefaultApi.md#set_mcp_pro_enabled) | **PUT** /webrobot/api/auth/organizations/{id}/mcp-pro | 
*DefaultApi* | [**set_org_connect_account**](docs/DefaultApi.md#set_org_connect_account) | **PUT** /webrobot/api/auth/organizations/{id}/connect-account | 
*DefaultApi* | [**set_project_schedule**](docs/DefaultApi.md#set_project_schedule) | **PUT** /webrobot/api/projects/id/{projectId}/schedule | 
*DefaultApi* | [**set_tenant_service_mode**](docs/DefaultApi.md#set_tenant_service_mode) | **POST** /webrobot/api/auth/organizations/{id}/service-mode | 
*DefaultApi* | [**sign**](docs/DefaultApi.md#sign) | **POST** /webrobot/api/public/investor-onboarding/sign | 
*DefaultApi* | [**social_lead_ads**](docs/DefaultApi.md#social_lead_ads) | **POST** /webrobot/api/social/connections/{id}/lead-ads | 
*DefaultApi* | [**social_media_upload_url**](docs/DefaultApi.md#social_media_upload_url) | **POST** /webrobot/api/social/media/upload-url | 
*DefaultApi* | [**start**](docs/DefaultApi.md#start) | **POST** /webrobot/api/agentic/start | 
*DefaultApi* | [**start1**](docs/DefaultApi.md#start1) | **POST** /webrobot/api/fine-tuning/{id}/start | 
*DefaultApi* | [**start_export_all**](docs/DefaultApi.md#start_export_all) | **GET** /webrobot/api/package/export/all | 
*DefaultApi* | [**start_export_organization**](docs/DefaultApi.md#start_export_organization) | **GET** /webrobot/api/package/export/organization/{organizationId} | 
*DefaultApi* | [**start_export_organization_with_options**](docs/DefaultApi.md#start_export_organization_with_options) | **POST** /webrobot/api/package/export/organization/{organizationId} | 
*DefaultApi* | [**start_export_project**](docs/DefaultApi.md#start_export_project) | **GET** /webrobot/api/package/export/id/{projectId} | 
*DefaultApi* | [**start_import_all**](docs/DefaultApi.md#start_import_all) | **GET** /webrobot/api/package/import/all | 
*DefaultApi* | [**start_import_all_with_options**](docs/DefaultApi.md#start_import_all_with_options) | **POST** /webrobot/api/package/import/all | 
*DefaultApi* | [**start_import_organization**](docs/DefaultApi.md#start_import_organization) | **GET** /webrobot/api/package/import/organization/{organizationId} | 
*DefaultApi* | [**start_import_organization_with_options**](docs/DefaultApi.md#start_import_organization_with_options) | **POST** /webrobot/api/package/import/organization/{organizationId} | 
*DefaultApi* | [**start_import_project**](docs/DefaultApi.md#start_import_project) | **GET** /webrobot/api/package/import/id/{projectId} | 
*DefaultApi* | [**start_import_project_with_options**](docs/DefaultApi.md#start_import_project_with_options) | **POST** /webrobot/api/package/import/id/{projectId} | 
*DefaultApi* | [**start_inference**](docs/DefaultApi.md#start_inference) | **POST** /webrobot/api/ai-providers/providers/eurohpc/inference | 
*DefaultApi* | [**start_runpod_inference**](docs/DefaultApi.md#start_runpod_inference) | **POST** /webrobot/api/ai-providers/providers/runpod/inference | 
*DefaultApi* | [**start_runpod_prepare**](docs/DefaultApi.md#start_runpod_prepare) | **POST** /webrobot/api/ai-providers/providers/runpod/prepare | 
*DefaultApi* | [**start_social_o_auth**](docs/DefaultApi.md#start_social_o_auth) | **POST** /webrobot/api/social/connections/oauth/start | 
*DefaultApi* | [**start_task**](docs/DefaultApi.md#start_task) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/start | 
*DefaultApi* | [**start_training**](docs/DefaultApi.md#start_training) | **POST** /webrobot/api/ai-providers/providers/{provider}/training | 
*DefaultApi* | [**stats**](docs/DefaultApi.md#stats) | **GET** /webrobot/api/bugs/stats | 
*DefaultApi* | [**status**](docs/DefaultApi.md#status) | **GET** /webrobot/api/agentic/{eid} | 
*DefaultApi* | [**status1**](docs/DefaultApi.md#status1) | **GET** /webrobot/api/hpc/sessions/{credentialId} | 
*DefaultApi* | [**status2**](docs/DefaultApi.md#status2) | **GET** /webrobot/api/rag/status | 
*DefaultApi* | [**stop**](docs/DefaultApi.md#stop) | **DELETE** /webrobot/api/llm-gateway/deployments/{executionId} | 
*DefaultApi* | [**stop_job**](docs/DefaultApi.md#stop_job) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/stop | 
*DefaultApi* | [**stop_task**](docs/DefaultApi.md#stop_task) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/stop | 
*DefaultApi* | [**storage**](docs/DefaultApi.md#storage) | **GET** /webrobot/api/credits/storage | 
*DefaultApi* | [**storage_routes**](docs/DefaultApi.md#storage_routes) | **GET** /webrobot/api/cloud-credentials/storage-routes | 
*DefaultApi* | [**strumenti_consentiti**](docs/DefaultApi.md#strumenti_consentiti) | **GET** /webrobot/api/trading/bots/allowed | 
*DefaultApi* | [**submit**](docs/DefaultApi.md#submit) | **POST** /webrobot/api/bugs | 
*DefaultApi* | [**submit_answer**](docs/DefaultApi.md#submit_answer) | **POST** /webrobot/api/demo/hitl/{id}/answer | 
*DefaultApi* | [**suggest_stages**](docs/DefaultApi.md#suggest_stages) | **POST** /webrobot/api/demo/wizard/suggest | 
*DefaultApi* | [**suggest_stages1**](docs/DefaultApi.md#suggest_stages1) | **POST** /webrobot/api/tenant/wizard/suggest | 
*DefaultApi* | [**summary**](docs/DefaultApi.md#summary) | **GET** /webrobot/api/cap-table/summary | 
*DefaultApi* | [**sync_plan_to_stripe**](docs/DefaultApi.md#sync_plan_to_stripe) | **POST** /webrobot/api/billing/plans/{id}/stripe-sync | 
*DefaultApi* | [**sync_social_post**](docs/DefaultApi.md#sync_social_post) | **POST** /webrobot/api/social/posts/{id}/sync | 
*DefaultApi* | [**test**](docs/DefaultApi.md#test) | **GET** /webrobot/api/categories/test | 
*DefaultApi* | [**test1**](docs/DefaultApi.md#test1) | **GET** /webrobot/api/projects/test | 
*DefaultApi* | [**test_cloud_credential**](docs/DefaultApi.md#test_cloud_credential) | **POST** /webrobot/api/cloud-credentials/test | 
*DefaultApi* | [**test_social_automation**](docs/DefaultApi.md#test_social_automation) | **POST** /webrobot/api/social/automations/{id}/test | 
*DefaultApi* | [**test_social_connection**](docs/DefaultApi.md#test_social_connection) | **POST** /webrobot/api/social/connections/{id}/test | 
*DefaultApi* | [**thread**](docs/DefaultApi.md#thread) | **GET** /webrobot/api/investor-relations/threads/{id} | 
*DefaultApi* | [**thread1**](docs/DefaultApi.md#thread1) | **POST** /webrobot/api/public/investor-relations/thread | 
*DefaultApi* | [**threads**](docs/DefaultApi.md#threads) | **GET** /webrobot/api/investor-relations/threads | 
*DefaultApi* | [**timeseries**](docs/DefaultApi.md#timeseries) | **GET** /webrobot/api/sentiment/timeseries | 
*DefaultApi* | [**token**](docs/DefaultApi.md#token) | **POST** /webrobot/api/llm-gateway/token | 
*DefaultApi* | [**token1**](docs/DefaultApi.md#token1) | **POST** /webrobot/api/oauth/token | 
*DefaultApi* | [**top_entities**](docs/DefaultApi.md#top_entities) | **GET** /webrobot/api/sentiment/entities/top | 
*DefaultApi* | [**transfer**](docs/DefaultApi.md#transfer) | **POST** /webrobot/api/vertical-apps/{slug}/transfer | 
*DefaultApi* | [**triage**](docs/DefaultApi.md#triage) | **POST** /webrobot/api/bugs/{id}/triage | 
*DefaultApi* | [**trigger**](docs/DefaultApi.md#trigger) | **POST** /webrobot/api/agentic/trigger | 
*DefaultApi* | [**unassign**](docs/DefaultApi.md#unassign) | **DELETE** /webrobot/api/projects/id/{projectId}/assignees/{userId} | 
*DefaultApi* | [**unassign_user_from_organization**](docs/DefaultApi.md#unassign_user_from_organization) | **POST** /webrobot/api/auth/organizations/{id}/unassign-user | 
*DefaultApi* | [**update**](docs/DefaultApi.md#update) | **PUT** /webrobot/api/blog/posts/{id} | 
*DefaultApi* | [**update1**](docs/DefaultApi.md#update1) | **PUT** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultApi* | [**update2**](docs/DefaultApi.md#update2) | **PUT** /webrobot/api/byoc/stacks/{id} | 
*DefaultApi* | [**update3**](docs/DefaultApi.md#update3) | **PUT** /webrobot/api/end-customers/{id} | 
*DefaultApi* | [**update4**](docs/DefaultApi.md#update4) | **PUT** /api/strapi-tables/{table}/{id} | 
*DefaultApi* | [**update5**](docs/DefaultApi.md#update5) | **PUT** /webrobot/api/strategies/{id} | 
*DefaultApi* | [**update6**](docs/DefaultApi.md#update6) | **PUT** /webrobot/api/auth/users/{id} | 
*DefaultApi* | [**update_adapter**](docs/DefaultApi.md#update_adapter) | **PUT** /webrobot/api/admin/cloud-adapters/{providerKey} | 
*DefaultApi* | [**update_agent**](docs/DefaultApi.md#update_agent) | **PUT** /webrobot/api/agents/{categoryId}/{agentId} | 
*DefaultApi* | [**update_agent_python_extensions**](docs/DefaultApi.md#update_agent_python_extensions) | **POST** /webrobot/api/python-extensions/agents/{agentId}/python-extensions | 
*DefaultApi* | [**update_analytics_report**](docs/DefaultApi.md#update_analytics_report) | **PUT** /webrobot/api/analytics/reports/{id} | 
*DefaultApi* | [**update_assistant_settings**](docs/DefaultApi.md#update_assistant_settings) | **POST** /webrobot/api/investor-relations/assistant | 
*DefaultApi* | [**update_billing**](docs/DefaultApi.md#update_billing) | **PUT** /webrobot/api/billing-sync/organization/{id}/billing | 
*DefaultApi* | [**update_billing_plan**](docs/DefaultApi.md#update_billing_plan) | **PUT** /webrobot/api/billing/plans/{id} | 
*DefaultApi* | [**update_byoc_soft_preferences**](docs/DefaultApi.md#update_byoc_soft_preferences) | **PUT** /webrobot/api/auth/organizations/{id}/byoc-soft | 
*DefaultApi* | [**update_category**](docs/DefaultApi.md#update_category) | **PUT** /webrobot/api/categories/id/{categoryId} | 
*DefaultApi* | [**update_cloud_credential**](docs/DefaultApi.md#update_cloud_credential) | **PUT** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultApi* | [**update_dataset**](docs/DefaultApi.md#update_dataset) | **PUT** /webrobot/api/datasets/{datasetId} | 
*DefaultApi* | [**update_installation**](docs/DefaultApi.md#update_installation) | **PUT** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultApi* | [**update_job**](docs/DefaultApi.md#update_job) | **PUT** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultApi* | [**update_job_by_id**](docs/DefaultApi.md#update_job_by_id) | **PUT** /webrobot/api/jobs/{jobId} | 
*DefaultApi* | [**update_mcp_server**](docs/DefaultApi.md#update_mcp_server) | **PUT** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultApi* | [**update_member**](docs/DefaultApi.md#update_member) | **POST** /webrobot/api/investor-relations/members/{id} | 
*DefaultApi* | [**update_organization**](docs/DefaultApi.md#update_organization) | **PUT** /webrobot/api/auth/organizations/{id} | 
*DefaultApi* | [**update_organization_branding**](docs/DefaultApi.md#update_organization_branding) | **PUT** /webrobot/api/auth/organizations/{id}/branding | 
*DefaultApi* | [**update_organization_pricing**](docs/DefaultApi.md#update_organization_pricing) | **PUT** /webrobot/api/auth/organizations/{id}/pricing | 
*DefaultApi* | [**update_profile**](docs/DefaultApi.md#update_profile) | **PUT** /webrobot/api/agentic/profiles/{id} | 
*DefaultApi* | [**update_project**](docs/DefaultApi.md#update_project) | **PUT** /webrobot/api/projects/id/{projectId} | 
*DefaultApi* | [**update_python_extension**](docs/DefaultApi.md#update_python_extension) | **PUT** /webrobot/api/python-extensions/python-extensions/{extensionId} | 
*DefaultApi* | [**update_round**](docs/DefaultApi.md#update_round) | **PUT** /webrobot/api/investor-onboarding/rounds/{id} | 
*DefaultApi* | [**update_social_automation**](docs/DefaultApi.md#update_social_automation) | **PATCH** /webrobot/api/social/automations/{id} | 
*DefaultApi* | [**update_social_chatbot**](docs/DefaultApi.md#update_social_chatbot) | **PATCH** /webrobot/api/social/chatbots/{id} | 
*DefaultApi* | [**update_social_connection**](docs/DefaultApi.md#update_social_connection) | **PATCH** /webrobot/api/social/connections/{id} | 
*DefaultApi* | [**update_social_interaction**](docs/DefaultApi.md#update_social_interaction) | **PATCH** /webrobot/api/social/interactions/{id} | 
*DefaultApi* | [**update_social_post**](docs/DefaultApi.md#update_social_post) | **PATCH** /webrobot/api/social/posts/{id} | 
*DefaultApi* | [**update_task**](docs/DefaultApi.md#update_task) | **PUT** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultApi* | [**update_user_invite**](docs/DefaultApi.md#update_user_invite) | **PUT** /webrobot/api/auth/user-invites/{id} | 
*DefaultApi* | [**update_version**](docs/DefaultApi.md#update_version) | **PUT** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultApi* | [**upload**](docs/DefaultApi.md#upload) | **POST** /webrobot/api/blog/media | 
*DefaultApi* | [**upload_csv**](docs/DefaultApi.md#upload_csv) | **POST** /webrobot/api/ean-image-sourcing/{country}/upload | 
*DefaultApi* | [**upload_dataset**](docs/DefaultApi.md#upload_dataset) | **POST** /webrobot/api/demo/upload-dataset/{pipeline-name} | 
*DefaultApi* | [**upload_dataset1**](docs/DefaultApi.md#upload_dataset1) | **POST** /webrobot/api/tenant/upload-dataset/{pipeline-name} | 
*DefaultApi* | [**upload_dataset2**](docs/DefaultApi.md#upload_dataset2) | **POST** /webrobot/api/ai-providers/providers/{provider}/datasets | 
*DefaultApi* | [**upload_dataset_file**](docs/DefaultApi.md#upload_dataset_file) | **POST** /webrobot/api/datasets/upload | 
*DefaultApi* | [**upload_dataset_json**](docs/DefaultApi.md#upload_dataset_json) | **POST** /webrobot/api/datasets/upload-json | 
*DefaultApi* | [**upload_file**](docs/DefaultApi.md#upload_file) | **POST** /webrobot/api/package/upload | 
*DefaultApi* | [**upload_logo**](docs/DefaultApi.md#upload_logo) | **POST** /webrobot/api/auth/organizations/{id}/logo | 
*DefaultApi* | [**upload_plugin**](docs/DefaultApi.md#upload_plugin) | **POST** /webrobot/api/admin/plugins/upload | 
*DefaultApi* | [**upsert**](docs/DefaultApi.md#upsert) | **POST** /webrobot/api/catalog/templates | 
*DefaultApi* | [**upsert1**](docs/DefaultApi.md#upsert1) | **POST** /webrobot/api/catalog/sources | 
*DefaultApi* | [**upsert2**](docs/DefaultApi.md#upsert2) | **PUT** /webrobot/api/vertical-catalog/admin/{slug} | 
*DefaultApi* | [**usage**](docs/DefaultApi.md#usage) | **GET** /webrobot/api/credits/usage | 
*DefaultApi* | [**usage1**](docs/DefaultApi.md#usage1) | **GET** /webrobot/api/llm-gateway/usage | 
*DefaultApi* | [**usage2**](docs/DefaultApi.md#usage2) | **POST** /webrobot/api/vertical-apps/runtime/usage | 
*DefaultApi* | [**validate**](docs/DefaultApi.md#validate) | **POST** /webrobot/api/manifest/validate | 
*DefaultApi* | [**validate_hetzner_token**](docs/DefaultApi.md#validate_hetzner_token) | **POST** /webrobot/api/demo/agentic/byoc/validate-hetzner-token | 
*DefaultApi* | [**validate_python_extension**](docs/DefaultApi.md#validate_python_extension) | **POST** /webrobot/api/python-extensions/validate | 
*DefaultApi* | [**validate_python_transform**](docs/DefaultApi.md#validate_python_transform) | **POST** /webrobot/api/demo/wizard/validate-python-transform | 
*DefaultApi* | [**validate_python_transform1**](docs/DefaultApi.md#validate_python_transform1) | **POST** /webrobot/api/tenant/wizard/validate-python-transform | 
*DefaultApi* | [**vm_sizes**](docs/DefaultApi.md#vm_sizes) | **GET** /webrobot/api/credits/vm-sizes | 
*DefaultApi* | [**wait_for_execution**](docs/DefaultApi.md#wait_for_execution) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/wait | 
*DefaultApi* | [**web_search**](docs/DefaultApi.md#web_search) | **GET** /webrobot/api/demo/search | 
*DefaultApi* | [**web_search1**](docs/DefaultApi.md#web_search1) | **GET** /webrobot/api/tenant/search | 
*DefaultApi* | [**withdraw**](docs/DefaultApi.md#withdraw) | **POST** /webrobot/api/investor-onboarding/investors/{id}/withdraw | 
*DefaultApi* | [**withdraw_byoc_trial**](docs/DefaultApi.md#withdraw_byoc_trial) | **POST** /webrobot/api/billing/byoc-trial/offers/{id}/withdraw | 
*DefaultApi* | [**wizard_consolidate_selectors**](docs/DefaultApi.md#wizard_consolidate_selectors) | **POST** /webrobot/api/demo/wizard/consolidate-selectors | 
*DefaultApi* | [**wizard_consolidate_selectors1**](docs/DefaultApi.md#wizard_consolidate_selectors1) | **POST** /webrobot/api/tenant/wizard/consolidate-selectors | 
*DefaultApi* | [**wizard_iframe_proxy**](docs/DefaultApi.md#wizard_iframe_proxy) | **GET** /webrobot/api/demo/wizard/iframe/{sessionId}/{path} | 
*DefaultApi* | [**wizard_iframe_proxy1**](docs/DefaultApi.md#wizard_iframe_proxy1) | **GET** /webrobot/api/tenant/wizard/iframe/{sessionId}/{path} | 
*DefaultApi* | [**wizard_infer_actions**](docs/DefaultApi.md#wizard_infer_actions) | **POST** /webrobot/api/demo/wizard/infer-actions | 
*DefaultApi* | [**wizard_infer_actions1**](docs/DefaultApi.md#wizard_infer_actions1) | **POST** /webrobot/api/tenant/wizard/infer-actions | 
*DefaultApi* | [**wizard_infer_body_selector**](docs/DefaultApi.md#wizard_infer_body_selector) | **POST** /webrobot/api/demo/wizard/infer-body-selector | 
*DefaultApi* | [**wizard_infer_body_selector1**](docs/DefaultApi.md#wizard_infer_body_selector1) | **POST** /webrobot/api/tenant/wizard/infer-body-selector | 
*DefaultApi* | [**wizard_infer_fields**](docs/DefaultApi.md#wizard_infer_fields) | **POST** /webrobot/api/demo/wizard/infer-fields | 
*DefaultApi* | [**wizard_infer_fields1**](docs/DefaultApi.md#wizard_infer_fields1) | **POST** /webrobot/api/tenant/wizard/infer-fields | 
*DefaultApi* | [**wizard_infer_odds_structure**](docs/DefaultApi.md#wizard_infer_odds_structure) | **POST** /webrobot/api/demo/wizard/infer-odds-structure | 
*DefaultApi* | [**wizard_infer_odds_structure1**](docs/DefaultApi.md#wizard_infer_odds_structure1) | **POST** /webrobot/api/tenant/wizard/infer-odds-structure | 
*DefaultApi* | [**wizard_infer_segment**](docs/DefaultApi.md#wizard_infer_segment) | **POST** /webrobot/api/demo/wizard/infer-segment | 
*DefaultApi* | [**wizard_infer_segment1**](docs/DefaultApi.md#wizard_infer_segment1) | **POST** /webrobot/api/tenant/wizard/infer-segment | 
*DefaultApi* | [**wizard_infer_selector**](docs/DefaultApi.md#wizard_infer_selector) | **POST** /webrobot/api/demo/wizard/infer-selector | 
*DefaultApi* | [**wizard_infer_selector1**](docs/DefaultApi.md#wizard_infer_selector1) | **POST** /webrobot/api/tenant/wizard/infer-selector | 
*DefaultApi* | [**wizard_proxy**](docs/DefaultApi.md#wizard_proxy) | **GET** /webrobot/api/demo/wizard/proxy | 
*DefaultApi* | [**wizard_proxy1**](docs/DefaultApi.md#wizard_proxy1) | **GET** /webrobot/api/tenant/wizard/proxy | 
*DefaultApi* | [**wizard_relax_selectors**](docs/DefaultApi.md#wizard_relax_selectors) | **POST** /webrobot/api/demo/wizard/relax-selectors | 
*DefaultApi* | [**wizard_relax_selectors1**](docs/DefaultApi.md#wizard_relax_selectors1) | **POST** /webrobot/api/tenant/wizard/relax-selectors | 
*DefaultApi* | [**wizard_suggest_field_names**](docs/DefaultApi.md#wizard_suggest_field_names) | **POST** /webrobot/api/demo/wizard/suggest-field-names | 
*DefaultApi* | [**wizard_suggest_field_names1**](docs/DefaultApi.md#wizard_suggest_field_names1) | **POST** /webrobot/api/tenant/wizard/suggest-field-names | 
*DefaultApi* | [**wizard_validate**](docs/DefaultApi.md#wizard_validate) | **POST** /webrobot/api/demo/wizard/validate | 
*DefaultApi* | [**wizard_validate1**](docs/DefaultApi.md#wizard_validate1) | **POST** /webrobot/api/tenant/wizard/validate | 


## Documentation For Models

 - [ActionPayload](docs/ActionPayload.md)
 - [AdminRequest](docs/AdminRequest.md)
 - [AgentDto](docs/AgentDto.md)
 - [AgentProfileDraftRequest](docs/AgentProfileDraftRequest.md)
 - [AgenticMcpServer](docs/AgenticMcpServer.md)
 - [AgenticProfile](docs/AgenticProfile.md)
 - [AgenticScheduleRequest](docs/AgenticScheduleRequest.md)
 - [AskPayload](docs/AskPayload.md)
 - [BlogPost](docs/BlogPost.md)
 - [BugReport](docs/BugReport.md)
 - [ByocHardCluster](docs/ByocHardCluster.md)
 - [ByocStack](docs/ByocStack.md)
 - [ChatAnswerRequest](docs/ChatAnswerRequest.md)
 - [ChatHostPayload](docs/ChatHostPayload.md)
 - [CloneRequest](docs/CloneRequest.md)
 - [CloudCredential](docs/CloudCredential.md)
 - [CompletionPayload](docs/CompletionPayload.md)
 - [CopyToOrganizationsDto](docs/CopyToOrganizationsDto.md)
 - [CreateDatasetPayload](docs/CreateDatasetPayload.md)
 - [CreatePayload](docs/CreatePayload.md)
 - [CronJobRequest](docs/CronJobRequest.md)
 - [DatasetDto](docs/DatasetDto.md)
 - [DatasetUploadRequest](docs/DatasetUploadRequest.md)
 - [DraftRequest](docs/DraftRequest.md)
 - [EsIndexRequest](docs/EsIndexRequest.md)
 - [EtlLibraryVersionApiDto](docs/EtlLibraryVersionApiDto.md)
 - [ExportOptionsDto](docs/ExportOptionsDto.md)
 - [FetchPayload](docs/FetchPayload.md)
 - [GeneratePipelinePayload](docs/GeneratePipelinePayload.md)
 - [HfPublishRequest](docs/HfPublishRequest.md)
 - [ImportOptionsDto](docs/ImportOptionsDto.md)
 - [IndexRequest](docs/IndexRequest.md)
 - [InferPayload](docs/InferPayload.md)
 - [InstallPayload](docs/InstallPayload.md)
 - [JobCategoryDto](docs/JobCategoryDto.md)
 - [JobCompletionWebhookPayload](docs/JobCompletionWebhookPayload.md)
 - [JobDto](docs/JobDto.md)
 - [JobProjectDto](docs/JobProjectDto.md)
 - [PipelineDraftRequest](docs/PipelineDraftRequest.md)
 - [PluginInstallation](docs/PluginInstallation.md)
 - [PrestoQueryRequest](docs/PrestoQueryRequest.md)
 - [ProjectScheduleRequest](docs/ProjectScheduleRequest.md)
 - [PublishPayload](docs/PublishPayload.md)
 - [QueryPayload](docs/QueryPayload.md)
 - [Report](docs/Report.md)
 - [RescheduleEventsPayload](docs/RescheduleEventsPayload.md)
 - [RichiestaRuntime](docs/RichiestaRuntime.md)
 - [SaveGeneratedPipelinePayload](docs/SaveGeneratedPipelinePayload.md)
 - [SelectionRequest](docs/SelectionRequest.md)
 - [SendPayload](docs/SendPayload.md)
 - [StartPayload](docs/StartPayload.md)
 - [Strategy](docs/Strategy.md)
 - [TaskDto](docs/TaskDto.md)
 - [TenantApplyVariablesRequest](docs/TenantApplyVariablesRequest.md)
 - [TenantAwaitResolutionRequest](docs/TenantAwaitResolutionRequest.md)
 - [TenantCmfOpenRequest](docs/TenantCmfOpenRequest.md)
 - [TenantCmfStepRequest](docs/TenantCmfStepRequest.md)
 - [TenantCreateDatasetRequest](docs/TenantCreateDatasetRequest.md)
 - [TenantGeneratePythonTransformRequest](docs/TenantGeneratePythonTransformRequest.md)
 - [TenantInferActionsRequest](docs/TenantInferActionsRequest.md)
 - [TenantInferBodySelectorRequest](docs/TenantInferBodySelectorRequest.md)
 - [TenantInferFieldsRequest](docs/TenantInferFieldsRequest.md)
 - [TenantInferOddsStructureRequest](docs/TenantInferOddsStructureRequest.md)
 - [TenantInferSegmentRequest](docs/TenantInferSegmentRequest.md)
 - [TenantInferSelectorRequest](docs/TenantInferSelectorRequest.md)
 - [TenantInferVariablesRequest](docs/TenantInferVariablesRequest.md)
 - [TenantPythonTransformCodeRequest](docs/TenantPythonTransformCodeRequest.md)
 - [TenantRagQueryRequest](docs/TenantRagQueryRequest.md)
 - [TenantRegisterRemoteRequest](docs/TenantRegisterRemoteRequest.md)
 - [TenantSelectorListRequest](docs/TenantSelectorListRequest.md)
 - [TenantSuggestFieldNamesRequest](docs/TenantSuggestFieldNamesRequest.md)
 - [TenantSuggestRequest](docs/TenantSuggestRequest.md)
 - [TenantValidateRequest](docs/TenantValidateRequest.md)
 - [TrainingRequestBean](docs/TrainingRequestBean.md)
 - [TransferPayload](docs/TransferPayload.md)
 - [TriagePayload](docs/TriagePayload.md)
 - [TriggerCreateRequest](docs/TriggerCreateRequest.md)
 - [UsagePayload](docs/UsagePayload.md)
 - [UserGrantRequest](docs/UserGrantRequest.md)
 - [VisibilityRequest](docs/VisibilityRequest.md)


<a id="documentation-for-authorization"></a>
## Documentation For Authorization


Authentication schemes defined for the API:
<a id="ApiKey"></a>
### ApiKey

- **Type**: API key
- **API key parameter name**: X-API-Key
- **Location**: HTTP header

<a id="Session"></a>
### Session

- **Type**: Bearer authentication
