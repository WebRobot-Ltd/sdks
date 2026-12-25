# WebRobot SDK for PHP

The official client for the [WebRobot](https://www.webrobot.eu) API.

## Install

Clone [WebRobot-Ltd/sdks](https://github.com/WebRobot-Ltd/sdks) next to your project, then:

```bash
composer config repositories.webrobot path ../sdks/php-sdk
composer require webrobot/sdk:@dev
```

PHP 8.1 or later.

## Your API key

Create it in the [WebRobot console](https://www.webrobot.eu), under **API keys**. It is written as `key_id:secret`.
Keep it out of your code: the examples read it from the `WEBROBOT_API_KEY` environment variable.

## First call

```php
<?php
require 'vendor/autoload.php';

$config = WebRobot\Configuration::getDefaultConfiguration()
    ->setApiKey('X-API-Key', getenv('WEBROBOT_API_KEY'));
$api = new WebRobot\Api\DefaultApi(new GuzzleHttp\Client(), $config);

print_r($api->getAllProjects());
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
*DefaultApi* | [**acceptInvite**](docs/Api/DefaultApi.md#acceptinvite) | **POST** /webrobot/api/auth/user-invites/accept/{token} | 
*DefaultApi* | [**accessRequests**](docs/Api/DefaultApi.md#accessrequests) | **GET** /webrobot/api/investor-relations/access-requests | 
*DefaultApi* | [**accoda**](docs/Api/DefaultApi.md#accoda) | **POST** /webrobot/api/trading/backtests | 
*DefaultApi* | [**action**](docs/Api/DefaultApi.md#action) | **POST** /webrobot/api/agentic/marketplace/listings/{id}/{action} | 
*DefaultApi* | [**addClass**](docs/Api/DefaultApi.md#addclass) | **POST** /webrobot/api/cap-table/classes | 
*DefaultApi* | [**addEvent**](docs/Api/DefaultApi.md#addevent) | **POST** /webrobot/api/cap-table/events | 
*DefaultApi* | [**addHolder**](docs/Api/DefaultApi.md#addholder) | **POST** /webrobot/api/cap-table/holders | 
*DefaultApi* | [**addInvestor**](docs/Api/DefaultApi.md#addinvestor) | **POST** /webrobot/api/investor-onboarding/investors | 
*DefaultApi* | [**addJobToProject**](docs/Api/DefaultApi.md#addjobtoproject) | **POST** /webrobot/api/projects/id/{projectId}/jobs | 
*DefaultApi* | [**addMember**](docs/Api/DefaultApi.md#addmember) | **POST** /webrobot/api/investor-relations/members | 
*DefaultApi* | [**addSocialMedia**](docs/Api/DefaultApi.md#addsocialmedia) | **POST** /webrobot/api/social/media | 
*DefaultApi* | [**addThreadMembers**](docs/Api/DefaultApi.md#addthreadmembers) | **POST** /webrobot/api/investor-relations/threads/{id}/members | 
*DefaultApi* | [**adminList**](docs/Api/DefaultApi.md#adminlist) | **GET** /webrobot/api/vertical-catalog/admin | 
*DefaultApi* | [**agentProfileDraftDelete**](docs/Api/DefaultApi.md#agentprofiledraftdelete) | **DELETE** /webrobot/api/agentic/profile-draft | 
*DefaultApi* | [**agentProfileDraftGet**](docs/Api/DefaultApi.md#agentprofiledraftget) | **GET** /webrobot/api/agentic/profile-draft | 
*DefaultApi* | [**agentProfileDraftPut**](docs/Api/DefaultApi.md#agentprofiledraftput) | **PUT** /webrobot/api/agentic/profile-draft | 
*DefaultApi* | [**analyze**](docs/Api/DefaultApi.md#analyze) | **POST** /webrobot/api/sentiment/analyze | 
*DefaultApi* | [**answer**](docs/Api/DefaultApi.md#answer) | **POST** /webrobot/api/hpc/sessions/{credentialId}/answer | 
*DefaultApi* | [**answerByChat**](docs/Api/DefaultApi.md#answerbychat) | **POST** /webrobot/api/hitl/answer-by-chat | 
*DefaultApi* | [**answerForm**](docs/Api/DefaultApi.md#answerform) | **GET** /webrobot/api/demo/hitl/{id}/answer | 
*DefaultApi* | [**appUserTrial**](docs/Api/DefaultApi.md#appusertrial) | **GET** /webrobot/api/billing/byoc-trial/app-user | 
*DefaultApi* | [**appendAuditEvent**](docs/Api/DefaultApi.md#appendauditevent) | **POST** /webrobot/api/billing/plans/audit-events | 
*DefaultApi* | [**apply**](docs/Api/DefaultApi.md#apply) | **POST** /webrobot/api/manifest/apply | 
*DefaultApi* | [**applyMigrations**](docs/Api/DefaultApi.md#applymigrations) | **POST** /webrobot/api/admin/bundles/{id}/apply-migrations | 
*DefaultApi* | [**applyVariables**](docs/Api/DefaultApi.md#applyvariables) | **POST** /webrobot/api/demo/wizard/apply-variables | 
*DefaultApi* | [**applyVariables1**](docs/Api/DefaultApi.md#applyvariables1) | **POST** /webrobot/api/tenant/wizard/apply-variables | 
*DefaultApi* | [**approve**](docs/Api/DefaultApi.md#approve) | **POST** /webrobot/api/oauth/authorize/approve | 
*DefaultApi* | [**approveAccessRequest**](docs/Api/DefaultApi.md#approveaccessrequest) | **POST** /webrobot/api/investor-relations/access-requests/{id}/approve | 
*DefaultApi* | [**approveBundle**](docs/Api/DefaultApi.md#approvebundle) | **POST** /webrobot/api/admin/bundles/{id}/approve | 
*DefaultApi* | [**approveRefundRequest**](docs/Api/DefaultApi.md#approverefundrequest) | **POST** /webrobot/api/refunds/{id}/approve | 
*DefaultApi* | [**approveSocialPost**](docs/Api/DefaultApi.md#approvesocialpost) | **POST** /webrobot/api/social/posts/{id}/approve | 
*DefaultApi* | [**archive**](docs/Api/DefaultApi.md#archive) | **POST** /webrobot/api/investor-relations/threads/{id}/archive | 
*DefaultApi* | [**archiveOrgMessageThread**](docs/Api/DefaultApi.md#archiveorgmessagethread) | **POST** /webrobot/api/org-messages/threads/{id}/archive | 
*DefaultApi* | [**ask**](docs/Api/DefaultApi.md#ask) | **POST** /webrobot/api/hitl/ask | 
*DefaultApi* | [**assign**](docs/Api/DefaultApi.md#assign) | **POST** /webrobot/api/projects/id/{projectId}/assignees | 
*DefaultApi* | [**assignUserToOrganization**](docs/Api/DefaultApi.md#assignusertoorganization) | **POST** /webrobot/api/auth/organizations/{id}/assign-user | 
*DefaultApi* | [**assistant**](docs/Api/DefaultApi.md#assistant) | **POST** /webrobot/api/public/investor-relations/assistant | 
*DefaultApi* | [**assistantSettings**](docs/Api/DefaultApi.md#assistantsettings) | **GET** /webrobot/api/investor-relations/assistant | 
*DefaultApi* | [**assistantStatus**](docs/Api/DefaultApi.md#assistantstatus) | **POST** /webrobot/api/public/investor-relations/assistant-status | 
*DefaultApi* | [**avvia**](docs/Api/DefaultApi.md#avvia) | **POST** /webrobot/api/trading/bots | 
*DefaultApi* | [**awaitAnswer**](docs/Api/DefaultApi.md#awaitanswer) | **POST** /webrobot/api/hitl/{id}/await | 
*DefaultApi* | [**balance**](docs/Api/DefaultApi.md#balance) | **GET** /webrobot/api/credits/balance | 
*DefaultApi* | [**bootstrap**](docs/Api/DefaultApi.md#bootstrap) | **POST** /webrobot/api/sentiment/bootstrap | 
*DefaultApi* | [**bootstrapForOrganization**](docs/Api/DefaultApi.md#bootstrapfororganization) | **POST** /webrobot/api/ean-image-sourcing/bootstrap/organization/{organizationId} | 
*DefaultApi* | [**byPath**](docs/Api/DefaultApi.md#bypath) | **GET** /webrobot/api/public/blog/{site}/resolve | 
*DefaultApi* | [**bySlug**](docs/Api/DefaultApi.md#byslug) | **GET** /webrobot/api/public/blog/{site}/posts/{slug} | 
*DefaultApi* | [**callList**](docs/Api/DefaultApi.md#calllist) | **GET** /webrobot/api/tenant/list | 
*DefaultApi* | [**callMcpTool**](docs/Api/DefaultApi.md#callmcptool) | **POST** /webrobot/api/agentic/mcp-servers/{id}/call | 
*DefaultApi* | [**camoufoxAdmission**](docs/Api/DefaultApi.md#camoufoxadmission) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/camoufox-admission | 
*DefaultApi* | [**cancel**](docs/Api/DefaultApi.md#cancel) | **DELETE** /webrobot/api/agentic/{eid} | 
*DefaultApi* | [**cancel1**](docs/Api/DefaultApi.md#cancel1) | **POST** /webrobot/api/fine-tuning/{id}/cancel | 
*DefaultApi* | [**cancel2**](docs/Api/DefaultApi.md#cancel2) | **POST** /webrobot/api/cap-table/certificates/{id}/cancel | 
*DefaultApi* | [**cancelExecution**](docs/Api/DefaultApi.md#cancelexecution) | **DELETE** /webrobot/api/demo/executions/{executionId} | 
*DefaultApi* | [**cancelExecution1**](docs/Api/DefaultApi.md#cancelexecution1) | **DELETE** /webrobot/api/tenant/executions/{executionId} | 
*DefaultApi* | [**cancelExecution2**](docs/Api/DefaultApi.md#cancelexecution2) | **DELETE** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId} | 
*DefaultApi* | [**cancelSocialPost**](docs/Api/DefaultApi.md#cancelsocialpost) | **POST** /webrobot/api/social/posts/{id}/cancel | 
*DefaultApi* | [**cancelTraining**](docs/Api/DefaultApi.md#canceltraining) | **DELETE** /webrobot/api/ai-providers/providers/{provider}/training/{jobId} | 
*DefaultApi* | [**catalog**](docs/Api/DefaultApi.md#catalog) | **GET** /webrobot/api/crawlability/catalog | 
*DefaultApi* | [**catalogStages**](docs/Api/DefaultApi.md#catalogstages) | **GET** /webrobot/api/tenant/catalog/stages | 
*DefaultApi* | [**chatAllowance**](docs/Api/DefaultApi.md#chatallowance) | **GET** /webrobot/api/credits/chat-allowance | 
*DefaultApi* | [**chatCompletions**](docs/Api/DefaultApi.md#chatcompletions) | **POST** /webrobot/api/llm-broker/v1/chat/completions | 
*DefaultApi* | [**chatHost**](docs/Api/DefaultApi.md#chathost) | **POST** /webrobot/api/vertical-apps/runtime/chat-host | 
*DefaultApi* | [**chatSessionDelete**](docs/Api/DefaultApi.md#chatsessiondelete) | **DELETE** /webrobot/api/demo/chat-session | 
*DefaultApi* | [**chatSessionDelete1**](docs/Api/DefaultApi.md#chatsessiondelete1) | **DELETE** /webrobot/api/tenant/chat-session | 
*DefaultApi* | [**chatSessionGet**](docs/Api/DefaultApi.md#chatsessionget) | **GET** /webrobot/api/demo/chat-session | 
*DefaultApi* | [**chatSessionGet1**](docs/Api/DefaultApi.md#chatsessionget1) | **GET** /webrobot/api/tenant/chat-session | 
*DefaultApi* | [**chatSessionPut**](docs/Api/DefaultApi.md#chatsessionput) | **POST** /webrobot/api/demo/chat-session | 
*DefaultApi* | [**chatSessionPut1**](docs/Api/DefaultApi.md#chatsessionput1) | **POST** /webrobot/api/tenant/chat-session | 
*DefaultApi* | [**chatUsage**](docs/Api/DefaultApi.md#chatusage) | **POST** /webrobot/api/credits/chat-usage | 
*DefaultApi* | [**check**](docs/Api/DefaultApi.md#check) | **POST** /webrobot/api/oauth/authorize/check | 
*DefaultApi* | [**checkout**](docs/Api/DefaultApi.md#checkout) | **POST** /webrobot/api/credits/checkout | 
*DefaultApi* | [**checkoutByocTrial**](docs/Api/DefaultApi.md#checkoutbyoctrial) | **POST** /webrobot/api/billing/byoc-trial/checkout | 
*DefaultApi* | [**claimEvent**](docs/Api/DefaultApi.md#claimevent) | **POST** /webrobot/api/billing-sync/events/{eventId}/claim | 
*DefaultApi* | [**classes**](docs/Api/DefaultApi.md#classes) | **GET** /webrobot/api/cap-table/classes | 
*DefaultApi* | [**cleanupFinishedJobs**](docs/Api/DefaultApi.md#cleanupfinishedjobs) | **POST** /webrobot/api/agentic/admin/finished-jobs/cleanup | 
*DefaultApi* | [**cleanupStaleByocSecrets**](docs/Api/DefaultApi.md#cleanupstalebyocsecrets) | **POST** /webrobot/api/demo/agentic/byoc/cleanup-stale-secrets | 
*DefaultApi* | [**cloneListing**](docs/Api/DefaultApi.md#clonelisting) | **POST** /webrobot/api/agentic/marketplace/listings/{id}/clone | 
*DefaultApi* | [**cmfAwaitResolution**](docs/Api/DefaultApi.md#cmfawaitresolution) | **POST** /webrobot/api/demo/wizard/cmf/{sessionId}/await-resolution | 
*DefaultApi* | [**cmfAwaitResolution1**](docs/Api/DefaultApi.md#cmfawaitresolution1) | **POST** /webrobot/api/tenant/wizard/cmf/{sessionId}/await-resolution | 
*DefaultApi* | [**cmfClose**](docs/Api/DefaultApi.md#cmfclose) | **DELETE** /webrobot/api/demo/wizard/cmf/{sessionId} | 
*DefaultApi* | [**cmfClose1**](docs/Api/DefaultApi.md#cmfclose1) | **DELETE** /webrobot/api/tenant/wizard/cmf/{sessionId} | 
*DefaultApi* | [**cmfOpen**](docs/Api/DefaultApi.md#cmfopen) | **POST** /webrobot/api/demo/wizard/cmf/open | 
*DefaultApi* | [**cmfOpen1**](docs/Api/DefaultApi.md#cmfopen1) | **POST** /webrobot/api/tenant/wizard/cmf/open | 
*DefaultApi* | [**cmfResume**](docs/Api/DefaultApi.md#cmfresume) | **POST** /webrobot/api/demo/wizard/cmf/{sessionId}/resume | 
*DefaultApi* | [**cmfResume1**](docs/Api/DefaultApi.md#cmfresume1) | **POST** /webrobot/api/tenant/wizard/cmf/{sessionId}/resume | 
*DefaultApi* | [**cmfStatus**](docs/Api/DefaultApi.md#cmfstatus) | **GET** /webrobot/api/demo/wizard/cmf/{sessionId}/status | 
*DefaultApi* | [**cmfStatus1**](docs/Api/DefaultApi.md#cmfstatus1) | **GET** /webrobot/api/tenant/wizard/cmf/{sessionId}/status | 
*DefaultApi* | [**cmfStep**](docs/Api/DefaultApi.md#cmfstep) | **POST** /webrobot/api/demo/wizard/cmf/step | 
*DefaultApi* | [**cmfStep1**](docs/Api/DefaultApi.md#cmfstep1) | **POST** /webrobot/api/tenant/wizard/cmf/step | 
*DefaultApi* | [**compare**](docs/Api/DefaultApi.md#compare) | **GET** /webrobot/api/sentiment/compare | 
*DefaultApi* | [**completeOnboarding**](docs/Api/DefaultApi.md#completeonboarding) | **POST** /webrobot/api/auth/onboarding/complete | 
*DefaultApi* | [**completeSocialMedia**](docs/Api/DefaultApi.md#completesocialmedia) | **POST** /webrobot/api/social/media/{id}/complete | 
*DefaultApi* | [**completion**](docs/Api/DefaultApi.md#completion) | **POST** /webrobot/api/agentic/{eid}/completion | 
*DefaultApi* | [**confirm**](docs/Api/DefaultApi.md#confirm) | **POST** /webrobot/api/cap-table/events/{id}/confirm | 
*DefaultApi* | [**confirm1**](docs/Api/DefaultApi.md#confirm1) | **POST** /webrobot/api/credits/confirm | 
*DefaultApi* | [**confirmByocTrial**](docs/Api/DefaultApi.md#confirmbyoctrial) | **POST** /webrobot/api/billing/byoc-trial/confirm | 
*DefaultApi* | [**connect**](docs/Api/DefaultApi.md#connect) | **POST** /webrobot/api/hpc/sessions/{credentialId}/connect | 
*DefaultApi* | [**connections**](docs/Api/DefaultApi.md#connections) | **GET** /webrobot/api/oauth/connections | 
*DefaultApi* | [**cooccurrence**](docs/Api/DefaultApi.md#cooccurrence) | **GET** /webrobot/api/sentiment/cooccurrence | 
*DefaultApi* | [**copyAgent**](docs/Api/DefaultApi.md#copyagent) | **POST** /webrobot/api/agents/{agentId}/copy | 
*DefaultApi* | [**counts**](docs/Api/DefaultApi.md#counts) | **GET** /webrobot/api/admin/stats/counts | 
*DefaultApi* | [**create**](docs/Api/DefaultApi.md#create) | **POST** /webrobot/api/blog/posts | 
*DefaultApi* | [**create1**](docs/Api/DefaultApi.md#create1) | **POST** /webrobot/api/byoc/hard-clusters | 
*DefaultApi* | [**create2**](docs/Api/DefaultApi.md#create2) | **POST** /webrobot/api/byoc/stacks | 
*DefaultApi* | [**create3**](docs/Api/DefaultApi.md#create3) | **POST** /webrobot/api/end-customers | 
*DefaultApi* | [**create4**](docs/Api/DefaultApi.md#create4) | **POST** /webrobot/api/data/{collection} | 
*DefaultApi* | [**create5**](docs/Api/DefaultApi.md#create5) | **POST** /webrobot/api/strategies | 
*DefaultApi* | [**create6**](docs/Api/DefaultApi.md#create6) | **POST** /webrobot/api/tenant-chat | 
*DefaultApi* | [**create7**](docs/Api/DefaultApi.md#create7) | **POST** /webrobot/api/auth/users | 
*DefaultApi* | [**createAccessRequest**](docs/Api/DefaultApi.md#createaccessrequest) | **POST** /webrobot/api/auth/access-requests | 
*DefaultApi* | [**createAgent**](docs/Api/DefaultApi.md#createagent) | **POST** /webrobot/api/agents | 
*DefaultApi* | [**createAnalyticsReport**](docs/Api/DefaultApi.md#createanalyticsreport) | **POST** /webrobot/api/analytics/reports | 
*DefaultApi* | [**createApiKey**](docs/Api/DefaultApi.md#createapikey) | **POST** /webrobot/api/auth/api-keys | 
*DefaultApi* | [**createBillingPlan**](docs/Api/DefaultApi.md#createbillingplan) | **POST** /webrobot/api/billing/plans | 
*DefaultApi* | [**createCategory**](docs/Api/DefaultApi.md#createcategory) | **POST** /webrobot/api/categories | 
*DefaultApi* | [**createCloudCredential**](docs/Api/DefaultApi.md#createcloudcredential) | **POST** /webrobot/api/cloud-credentials | 
*DefaultApi* | [**createCronJob**](docs/Api/DefaultApi.md#createcronjob) | **POST** /webrobot/cloud/scheduler/cronjobs | 
*DefaultApi* | [**createCustomPlan**](docs/Api/DefaultApi.md#createcustomplan) | **POST** /webrobot/api/billing/custom-plan | 
*DefaultApi* | [**createDataset**](docs/Api/DefaultApi.md#createdataset) | **POST** /webrobot/api/demo/create-dataset | 
*DefaultApi* | [**createDataset1**](docs/Api/DefaultApi.md#createdataset1) | **POST** /webrobot/api/tenant/create-dataset | 
*DefaultApi* | [**createDataset2**](docs/Api/DefaultApi.md#createdataset2) | **POST** /webrobot/api/datasets | 
*DefaultApi* | [**createMcpServer**](docs/Api/DefaultApi.md#createmcpserver) | **POST** /webrobot/api/agentic/mcp-servers | 
*DefaultApi* | [**createOrUpdateVersion**](docs/Api/DefaultApi.md#createorupdateversion) | **POST** /webrobot/api/admin/etl-library-versions | 
*DefaultApi* | [**createOrgMessageThread**](docs/Api/DefaultApi.md#createorgmessagethread) | **POST** /webrobot/api/org-messages/threads | 
*DefaultApi* | [**createOrganization**](docs/Api/DefaultApi.md#createorganization) | **POST** /webrobot/api/auth/organizations | 
*DefaultApi* | [**createProfile**](docs/Api/DefaultApi.md#createprofile) | **POST** /webrobot/api/agentic/profiles | 
*DefaultApi* | [**createProject**](docs/Api/DefaultApi.md#createproject) | **POST** /webrobot/api/projects | 
*DefaultApi* | [**createRound**](docs/Api/DefaultApi.md#createround) | **POST** /webrobot/api/investor-onboarding/rounds | 
*DefaultApi* | [**createSocialAutomation**](docs/Api/DefaultApi.md#createsocialautomation) | **POST** /webrobot/api/social/automations | 
*DefaultApi* | [**createSocialChatbot**](docs/Api/DefaultApi.md#createsocialchatbot) | **POST** /webrobot/api/social/chatbots | 
*DefaultApi* | [**createSocialConnection**](docs/Api/DefaultApi.md#createsocialconnection) | **POST** /webrobot/api/social/connections | 
*DefaultApi* | [**createSocialPost**](docs/Api/DefaultApi.md#createsocialpost) | **POST** /webrobot/api/social/posts | 
*DefaultApi* | [**createTask**](docs/Api/DefaultApi.md#createtask) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks | 
*DefaultApi* | [**createThread**](docs/Api/DefaultApi.md#createthread) | **POST** /webrobot/api/investor-relations/threads | 
*DefaultApi* | [**createTrigger**](docs/Api/DefaultApi.md#createtrigger) | **POST** /webrobot/api/agentic/triggers | 
*DefaultApi* | [**createUserInvite**](docs/Api/DefaultApi.md#createuserinvite) | **POST** /webrobot/api/auth/user-invites | 
*DefaultApi* | [**csv**](docs/Api/DefaultApi.md#csv) | **GET** /webrobot/api/cap-table/export.csv | 
*DefaultApi* | [**decommission**](docs/Api/DefaultApi.md#decommission) | **POST** /webrobot/api/byoc/hard-clusters/{id}/decommission | 
*DefaultApi* | [**decryptField**](docs/Api/DefaultApi.md#decryptfield) | **POST** /webrobot/api/cloud-credentials/id/{credentialId}/decrypt-field | 
*DefaultApi* | [**delete**](docs/Api/DefaultApi.md#delete) | **DELETE** /webrobot/api/blog/posts/{id} | 
*DefaultApi* | [**delete1**](docs/Api/DefaultApi.md#delete1) | **DELETE** /webrobot/api/cap-table/events/{id} | 
*DefaultApi* | [**delete2**](docs/Api/DefaultApi.md#delete2) | **DELETE** /webrobot/api/data/{collection}/{id} | 
*DefaultApi* | [**delete3**](docs/Api/DefaultApi.md#delete3) | **DELETE** /api/strapi-tables/{table}/{id} | 
*DefaultApi* | [**delete4**](docs/Api/DefaultApi.md#delete4) | **DELETE** /webrobot/api/strategies/{id} | 
*DefaultApi* | [**delete5**](docs/Api/DefaultApi.md#delete5) | **DELETE** /webrobot/api/tenant-chat/{tenantId} | 
*DefaultApi* | [**delete6**](docs/Api/DefaultApi.md#delete6) | **DELETE** /webrobot/api/auth/users/{id} | 
*DefaultApi* | [**delete7**](docs/Api/DefaultApi.md#delete7) | **DELETE** /webrobot/api/vertical-apps/{slug} | 
*DefaultApi* | [**deleteAgent**](docs/Api/DefaultApi.md#deleteagent) | **DELETE** /webrobot/api/agents/{agentId} | 
*DefaultApi* | [**deleteAgenticSchedule**](docs/Api/DefaultApi.md#deleteagenticschedule) | **DELETE** /webrobot/api/agentic/schedule/{name} | 
*DefaultApi* | [**deleteAnalyticsReport**](docs/Api/DefaultApi.md#deleteanalyticsreport) | **DELETE** /webrobot/api/analytics/reports/{id} | 
*DefaultApi* | [**deleteApiKey**](docs/Api/DefaultApi.md#deleteapikey) | **DELETE** /webrobot/api/auth/api-keys/{key_id} | 
*DefaultApi* | [**deleteBillingPlan**](docs/Api/DefaultApi.md#deletebillingplan) | **DELETE** /webrobot/api/billing/plans/{id} | 
*DefaultApi* | [**deleteCategory**](docs/Api/DefaultApi.md#deletecategory) | **DELETE** /webrobot/api/categories/id/{categoryId} | 
*DefaultApi* | [**deleteCloudCredential**](docs/Api/DefaultApi.md#deletecloudcredential) | **DELETE** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultApi* | [**deleteCronJob**](docs/Api/DefaultApi.md#deletecronjob) | **DELETE** /webrobot/cloud/scheduler/cronjobs/{name} | 
*DefaultApi* | [**deleteDataset**](docs/Api/DefaultApi.md#deletedataset) | **DELETE** /webrobot/api/datasets/{datasetId} | 
*DefaultApi* | [**deleteInstallation**](docs/Api/DefaultApi.md#deleteinstallation) | **DELETE** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultApi* | [**deleteJobById**](docs/Api/DefaultApi.md#deletejobbyid) | **DELETE** /webrobot/api/jobs/{jobId} | 
*DefaultApi* | [**deleteMcpServer**](docs/Api/DefaultApi.md#deletemcpserver) | **DELETE** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultApi* | [**deleteOrganization**](docs/Api/DefaultApi.md#deleteorganization) | **DELETE** /webrobot/api/auth/organizations/{id} | 
*DefaultApi* | [**deleteProfile**](docs/Api/DefaultApi.md#deleteprofile) | **DELETE** /webrobot/api/agentic/profiles/{id} | 
*DefaultApi* | [**deleteProject**](docs/Api/DefaultApi.md#deleteproject) | **DELETE** /webrobot/api/projects/id/{projectId} | 
*DefaultApi* | [**deletePythonExtension**](docs/Api/DefaultApi.md#deletepythonextension) | **DELETE** /webrobot/api/python-extensions/python-extensions/{extensionId} | 
*DefaultApi* | [**deleteSocialAutomation**](docs/Api/DefaultApi.md#deletesocialautomation) | **DELETE** /webrobot/api/social/automations/{id} | 
*DefaultApi* | [**deleteSocialChatbot**](docs/Api/DefaultApi.md#deletesocialchatbot) | **DELETE** /webrobot/api/social/chatbots/{id} | 
*DefaultApi* | [**deleteSocialConnection**](docs/Api/DefaultApi.md#deletesocialconnection) | **DELETE** /webrobot/api/social/connections/{id} | 
*DefaultApi* | [**deleteSocialMedia**](docs/Api/DefaultApi.md#deletesocialmedia) | **DELETE** /webrobot/api/social/media/{id} | 
*DefaultApi* | [**deleteSocialPost**](docs/Api/DefaultApi.md#deletesocialpost) | **DELETE** /webrobot/api/social/posts/{id} | 
*DefaultApi* | [**deleteTask**](docs/Api/DefaultApi.md#deletetask) | **DELETE** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultApi* | [**deleteTrigger**](docs/Api/DefaultApi.md#deletetrigger) | **DELETE** /webrobot/api/agentic/triggers/{id} | 
*DefaultApi* | [**deleteUserInvite**](docs/Api/DefaultApi.md#deleteuserinvite) | **DELETE** /webrobot/api/auth/user-invites/{id} | 
*DefaultApi* | [**deleteVersion**](docs/Api/DefaultApi.md#deleteversion) | **DELETE** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultApi* | [**deploy**](docs/Api/DefaultApi.md#deploy) | **POST** /webrobot/api/byoc/stacks/deploy | 
*DefaultApi* | [**deploymentStatus**](docs/Api/DefaultApi.md#deploymentstatus) | **GET** /webrobot/api/byoc/stacks/deployments/{id}/status | 
*DefaultApi* | [**deployments**](docs/Api/DefaultApi.md#deployments) | **GET** /webrobot/api/byoc/stacks/deployments | 
*DefaultApi* | [**deployments1**](docs/Api/DefaultApi.md#deployments1) | **GET** /webrobot/api/llm-gateway/deployments | 
*DefaultApi* | [**deprecateBundle**](docs/Api/DefaultApi.md#deprecatebundle) | **POST** /webrobot/api/admin/bundles/{id}/deprecate | 
*DefaultApi* | [**deregisterRemote**](docs/Api/DefaultApi.md#deregisterremote) | **DELETE** /webrobot/api/demo/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**deregisterRemote1**](docs/Api/DefaultApi.md#deregisterremote1) | **DELETE** /webrobot/api/tenant/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**detail**](docs/Api/DefaultApi.md#detail) | **GET** /webrobot/api/agentic/marketplace/listings/{id} | 
*DefaultApi* | [**detail1**](docs/Api/DefaultApi.md#detail1) | **GET** /webrobot/api/bugs/{id} | 
*DefaultApi* | [**disablePlugin**](docs/Api/DefaultApi.md#disableplugin) | **POST** /webrobot/api/admin/plugins/{pluginId}/disable | 
*DefaultApi* | [**disablePlugin1**](docs/Api/DefaultApi.md#disableplugin1) | **POST** /webrobot/api/admin/plugin-installations/{id}/disable | 
*DefaultApi* | [**disablePluginForOrganization**](docs/Api/DefaultApi.md#disablepluginfororganization) | **POST** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations/{organizationId}/disable | 
*DefaultApi* | [**disconnect**](docs/Api/DefaultApi.md#disconnect) | **DELETE** /webrobot/api/hpc/sessions/{credentialId} | 
*DefaultApi* | [**disconnect1**](docs/Api/DefaultApi.md#disconnect1) | **DELETE** /webrobot/api/oauth/connections/{id} | 
*DefaultApi* | [**distributeSocialDrafts**](docs/Api/DefaultApi.md#distributesocialdrafts) | **POST** /webrobot/api/social/connections/{id}/distribute | 
*DefaultApi* | [**distribution**](docs/Api/DefaultApi.md#distribution) | **GET** /webrobot/api/sentiment/distribution | 
*DefaultApi* | [**documents**](docs/Api/DefaultApi.md#documents) | **GET** /webrobot/api/sentiment/documents | 
*DefaultApi* | [**downloadBundle**](docs/Api/DefaultApi.md#downloadbundle) | **GET** /webrobot/api/admin/bundles/{id}/download | 
*DefaultApi* | [**downloadCliPlugin**](docs/Api/DefaultApi.md#downloadcliplugin) | **GET** /webrobot/api/admin/bundles/cli-plugins/{pluginId} | 
*DefaultApi* | [**downloadModel**](docs/Api/DefaultApi.md#downloadmodel) | **GET** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/download | 
*DefaultApi* | [**downloadUiZip**](docs/Api/DefaultApi.md#downloaduizip) | **GET** /webrobot/api/admin/plugin-installations/{pluginId}/ui/download | 
*DefaultApi* | [**elenca**](docs/Api/DefaultApi.md#elenca) | **GET** /webrobot/api/trading/bots | 
*DefaultApi* | [**elimina**](docs/Api/DefaultApi.md#elimina) | **DELETE** /webrobot/api/trading/bots/{id} | 
*DefaultApi* | [**email**](docs/Api/DefaultApi.md#email) | **POST** /webrobot/api/cap-table/certificates/{id}/email | 
*DefaultApi* | [**emotions**](docs/Api/DefaultApi.md#emotions) | **GET** /webrobot/api/sentiment/emotions | 
*DefaultApi* | [**enableByPluginIdForOrganization**](docs/Api/DefaultApi.md#enablebypluginidfororganization) | **POST** /webrobot/api/admin/plugin-installations/by-plugin-id/{pluginId}/organizations/{organizationId}/enable | 
*DefaultApi* | [**enablePlugin**](docs/Api/DefaultApi.md#enableplugin) | **POST** /webrobot/api/admin/plugins/{pluginId}/enable | 
*DefaultApi* | [**enablePlugin1**](docs/Api/DefaultApi.md#enableplugin1) | **POST** /webrobot/api/admin/plugin-installations/{id}/enable | 
*DefaultApi* | [**enablePluginForOrganization**](docs/Api/DefaultApi.md#enablepluginfororganization) | **POST** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations/{organizationId}/enable | 
*DefaultApi* | [**ensureIndex**](docs/Api/DefaultApi.md#ensureindex) | **POST** /webrobot/api/rag/index | 
*DefaultApi* | [**estimate**](docs/Api/DefaultApi.md#estimate) | **POST** /webrobot/api/credits/estimate | 
*DefaultApi* | [**estimateCost**](docs/Api/DefaultApi.md#estimatecost) | **POST** /webrobot/api/ai-providers/providers/{provider}/cost-estimate | 
*DefaultApi* | [**eventi**](docs/Api/DefaultApi.md#eventi) | **GET** /webrobot/api/trading/bots/{id}/events | 
*DefaultApi* | [**events**](docs/Api/DefaultApi.md#events) | **GET** /webrobot/api/cap-table/events | 
*DefaultApi* | [**execute**](docs/Api/DefaultApi.md#execute) | **POST** /webrobot/api/tenant/execute/{pipeline-name} | 
*DefaultApi* | [**execute1**](docs/Api/DefaultApi.md#execute1) | **POST** /webrobot/api/agents/{agentId}/execute | 
*DefaultApi* | [**executeDemo**](docs/Api/DefaultApi.md#executedemo) | **POST** /webrobot/api/demo/execute/{pipeline-name} | 
*DefaultApi* | [**executeJob**](docs/Api/DefaultApi.md#executejob) | **POST** /webrobot/api/ean-image-sourcing/{country}/execute | 
*DefaultApi* | [**executeJob1**](docs/Api/DefaultApi.md#executejob1) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/execute | 
*DefaultApi* | [**executeQuery**](docs/Api/DefaultApi.md#executequery) | **POST** /webrobot/api/datasets/query | 
*DefaultApi* | [**executionDetail**](docs/Api/DefaultApi.md#executiondetail) | **GET** /webrobot/api/demo/agentic/executions/{eid} | 
*DefaultApi* | [**executionLogs**](docs/Api/DefaultApi.md#executionlogs) | **GET** /webrobot/api/tenant/executions/{executionId}/logs | 
*DefaultApi* | [**executionLogs1**](docs/Api/DefaultApi.md#executionlogs1) | **GET** /webrobot/api/agentic/{eid}/logs | 
*DefaultApi* | [**executionOutput**](docs/Api/DefaultApi.md#executionoutput) | **GET** /webrobot/api/tenant/executions/{executionId}/output | 
*DefaultApi* | [**executionStatus**](docs/Api/DefaultApi.md#executionstatus) | **GET** /webrobot/api/tenant/executions/{executionId}/status | 
*DefaultApi* | [**extractDirect**](docs/Api/DefaultApi.md#extractdirect) | **POST** /webrobot/api/extract/direct | 
*DefaultApi* | [**facets**](docs/Api/DefaultApi.md#facets) | **GET** /webrobot/api/catalog/sources/facets | 
*DefaultApi* | [**failed**](docs/Api/DefaultApi.md#failed) | **POST** /webrobot/api/llm-gateway/deployments/{executionId}/failed | 
*DefaultApi* | [**ferma**](docs/Api/DefaultApi.md#ferma) | **POST** /webrobot/api/trading/bots/{id}/stop | 
*DefaultApi* | [**fetch**](docs/Api/DefaultApi.md#fetch) | **POST** /webrobot/api/email/fetch | 
*DefaultApi* | [**fileRefundRequest**](docs/Api/DefaultApi.md#filerefundrequest) | **POST** /webrobot/api/public/refunds | 
*DefaultApi* | [**findAll**](docs/Api/DefaultApi.md#findall) | **GET** /api/strapi-tables/{table} | 
*DefaultApi* | [**fissaPesi**](docs/Api/DefaultApi.md#fissapesi) | **PUT** /webrobot/api/trading/bots/{id}/weights | 
*DefaultApi* | [**fleet**](docs/Api/DefaultApi.md#fleet) | **GET** /webrobot/api/admin/vm-fleet | 
*DefaultApi* | [**forgotPassword**](docs/Api/DefaultApi.md#forgotpassword) | **POST** /webrobot/api/auth/forgot-password | 
*DefaultApi* | [**form**](docs/Api/DefaultApi.md#form) | **POST** /webrobot/api/public/investor-onboarding/form | 
*DefaultApi* | [**generatePipeline**](docs/Api/DefaultApi.md#generatepipeline) | **POST** /webrobot/api/demo/generate-pipeline | 
*DefaultApi* | [**generatePipeline1**](docs/Api/DefaultApi.md#generatepipeline1) | **POST** /webrobot/api/tenant/generate-pipeline | 
*DefaultApi* | [**generatePysparkCode**](docs/Api/DefaultApi.md#generatepysparkcode) | **POST** /webrobot/api/python-extensions/python-extensions/{extensionId}/generate-pyspark | 
*DefaultApi* | [**generatePythonTransform**](docs/Api/DefaultApi.md#generatepythontransform) | **POST** /webrobot/api/demo/wizard/generate-python-transform | 
*DefaultApi* | [**generatePythonTransform1**](docs/Api/DefaultApi.md#generatepythontransform1) | **POST** /webrobot/api/tenant/wizard/generate-python-transform | 
*DefaultApi* | [**get**](docs/Api/DefaultApi.md#get) | **GET** /webrobot/api/blog/posts/{id} | 
*DefaultApi* | [**get1**](docs/Api/DefaultApi.md#get1) | **GET** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultApi* | [**get2**](docs/Api/DefaultApi.md#get2) | **GET** /webrobot/api/byoc/stacks/{id} | 
*DefaultApi* | [**get3**](docs/Api/DefaultApi.md#get3) | **GET** /webrobot/api/fine-tuning/{id} | 
*DefaultApi* | [**get4**](docs/Api/DefaultApi.md#get4) | **GET** /webrobot/api/admin/platform-autoscaler | 
*DefaultApi* | [**get5**](docs/Api/DefaultApi.md#get5) | **GET** /webrobot/api/admin/platform-capacity | 
*DefaultApi* | [**get6**](docs/Api/DefaultApi.md#get6) | **GET** /webrobot/api/strategies/{id} | 
*DefaultApi* | [**get7**](docs/Api/DefaultApi.md#get7) | **GET** /webrobot/api/tenant-chat/{tenantId} | 
*DefaultApi* | [**get8**](docs/Api/DefaultApi.md#get8) | **GET** /webrobot/api/vertical-apps/{slug} | 
*DefaultApi* | [**getAgent**](docs/Api/DefaultApi.md#getagent) | **GET** /webrobot/api/agents/{categoryId}/{agentId} | 
*DefaultApi* | [**getAgentById**](docs/Api/DefaultApi.md#getagentbyid) | **GET** /webrobot/api/agents/id/{agentId} | 
*DefaultApi* | [**getAgentExtensions**](docs/Api/DefaultApi.md#getagentextensions) | **GET** /webrobot/api/python-extensions/agents/{agentId}/extensions | 
*DefaultApi* | [**getAgentFromName**](docs/Api/DefaultApi.md#getagentfromname) | **GET** /webrobot/api/agents/{categoryId}/name/{agentName} | 
*DefaultApi* | [**getAgentProfile**](docs/Api/DefaultApi.md#getagentprofile) | **GET** /webrobot/api/public/marketplace/agent-profiles/{id} | 
*DefaultApi* | [**getAgentPythonExtensions**](docs/Api/DefaultApi.md#getagentpythonextensions) | **GET** /webrobot/api/python-extensions/agents/{agentId}/python-extensions | 
*DefaultApi* | [**getAgenticProfileLink**](docs/Api/DefaultApi.md#getagenticprofilelink) | **GET** /webrobot/api/agents/{agentId}/agentic-profile | 
*DefaultApi* | [**getAllAgents**](docs/Api/DefaultApi.md#getallagents) | **GET** /webrobot/api/agents/{categoryId} | 
*DefaultApi* | [**getAllAgentsAcrossCategories**](docs/Api/DefaultApi.md#getallagentsacrosscategories) | **GET** /webrobot/api/agents | 
*DefaultApi* | [**getAllCategories**](docs/Api/DefaultApi.md#getallcategories) | **GET** /webrobot/api/categories | 
*DefaultApi* | [**getAllCloudCredentials**](docs/Api/DefaultApi.md#getallcloudcredentials) | **GET** /webrobot/api/cloud-credentials | 
*DefaultApi* | [**getAllDatasets**](docs/Api/DefaultApi.md#getalldatasets) | **GET** /webrobot/api/datasets | 
*DefaultApi* | [**getAllInstallations**](docs/Api/DefaultApi.md#getallinstallations) | **GET** /webrobot/api/admin/plugin-installations | 
*DefaultApi* | [**getAllJobs**](docs/Api/DefaultApi.md#getalljobs) | **GET** /webrobot/api/jobs | 
*DefaultApi* | [**getAllProjects**](docs/Api/DefaultApi.md#getallprojects) | **GET** /webrobot/api/projects | 
*DefaultApi* | [**getAllTasks**](docs/Api/DefaultApi.md#getalltasks) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks | 
*DefaultApi* | [**getAllVersions**](docs/Api/DefaultApi.md#getallversions) | **GET** /webrobot/api/admin/etl-library-versions | 
*DefaultApi* | [**getAnalyticsReport**](docs/Api/DefaultApi.md#getanalyticsreport) | **GET** /webrobot/api/analytics/reports/{id} | 
*DefaultApi* | [**getBillingPlans**](docs/Api/DefaultApi.md#getbillingplans) | **GET** /webrobot/api/billing/plans | 
*DefaultApi* | [**getBootstrapStatus**](docs/Api/DefaultApi.md#getbootstrapstatus) | **GET** /webrobot/api/ean-image-sourcing/bootstrap/status | 
*DefaultApi* | [**getBundleScan**](docs/Api/DefaultApi.md#getbundlescan) | **GET** /webrobot/api/admin/bundles/{id}/scan | 
*DefaultApi* | [**getById**](docs/Api/DefaultApi.md#getbyid) | **GET** /api/strapi-tables/{table}/{id} | 
*DefaultApi* | [**getCachedPipeline**](docs/Api/DefaultApi.md#getcachedpipeline) | **GET** /webrobot/api/agentic/profiles/{id}/cached-pipeline | 
*DefaultApi* | [**getCapabilities**](docs/Api/DefaultApi.md#getcapabilities) | **GET** /webrobot/cloud/spark/capabilities | 
*DefaultApi* | [**getCatalogStages**](docs/Api/DefaultApi.md#getcatalogstages) | **GET** /webrobot/api/demo/catalog/stages | 
*DefaultApi* | [**getCategory**](docs/Api/DefaultApi.md#getcategory) | **GET** /webrobot/api/categories/id/{categoryId} | 
*DefaultApi* | [**getCategoryFromName**](docs/Api/DefaultApi.md#getcategoryfromname) | **GET** /webrobot/api/categories/{categoryName} | 
*DefaultApi* | [**getCloudCredentialById**](docs/Api/DefaultApi.md#getcloudcredentialbyid) | **GET** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultApi* | [**getCloudCredentialsByProvider**](docs/Api/DefaultApi.md#getcloudcredentialsbyprovider) | **GET** /webrobot/api/cloud-credentials/provider/{provider} | 
*DefaultApi* | [**getCronJob**](docs/Api/DefaultApi.md#getcronjob) | **GET** /webrobot/cloud/scheduler/cronjobs/{name} | 
*DefaultApi* | [**getCurrentUser**](docs/Api/DefaultApi.md#getcurrentuser) | **GET** /webrobot/api/auth/me | 
*DefaultApi* | [**getDataset**](docs/Api/DefaultApi.md#getdataset) | **GET** /webrobot/api/datasets/{datasetId} | 
*DefaultApi* | [**getDatasetFields**](docs/Api/DefaultApi.md#getdatasetfields) | **GET** /webrobot/api/datasets/{datasetId}/fields | 
*DefaultApi* | [**getDatasetInfoByTask**](docs/Api/DefaultApi.md#getdatasetinfobytask) | **GET** /webrobot/api/datasets/query/task/{taskId}/info | 
*DefaultApi* | [**getEffectiveEntitlements**](docs/Api/DefaultApi.md#geteffectiveentitlements) | **GET** /webrobot/api/etl/entitlements | 
*DefaultApi* | [**getEndCustomer**](docs/Api/DefaultApi.md#getendcustomer) | **GET** /webrobot/api/projects/id/{projectId}/end-customer | 
*DefaultApi* | [**getExecutionLogs**](docs/Api/DefaultApi.md#getexecutionlogs) | **GET** /webrobot/api/demo/executions/{executionId}/logs | 
*DefaultApi* | [**getExecutionLogs1**](docs/Api/DefaultApi.md#getexecutionlogs1) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/logs | 
*DefaultApi* | [**getExecutionOutput**](docs/Api/DefaultApi.md#getexecutionoutput) | **GET** /webrobot/api/demo/executions/{executionId}/output | 
*DefaultApi* | [**getExecutionStatus**](docs/Api/DefaultApi.md#getexecutionstatus) | **GET** /webrobot/api/demo/executions/{executionId}/status | 
*DefaultApi* | [**getExecutionStatus1**](docs/Api/DefaultApi.md#getexecutionstatus1) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/status | 
*DefaultApi* | [**getHealth**](docs/Api/DefaultApi.md#gethealth) | **GET** /health | 
*DefaultApi* | [**getHfRepoStats**](docs/Api/DefaultApi.md#gethfrepostats) | **GET** /webrobot/api/ai-providers/providers/huggingface/{type}/{owner}/{repo}/stats | 
*DefaultApi* | [**getHtml**](docs/Api/DefaultApi.md#gethtml) | **GET** /webrobot/api/html/{url}/{protocol} | 
*DefaultApi* | [**getImagesSimplified**](docs/Api/DefaultApi.md#getimagessimplified) | **POST** /webrobot/api/ean-image-sourcing/{country}/images | 
*DefaultApi* | [**getInfo**](docs/Api/DefaultApi.md#getinfo) | **GET** /webrobot/cloud/spark/info | 
*DefaultApi* | [**getInfo1**](docs/Api/DefaultApi.md#getinfo1) | **GET** /webrobot/cloud/training/info | 
*DefaultApi* | [**getInfo2**](docs/Api/DefaultApi.md#getinfo2) | **GET** /webrobot/api/tenant/info | 
*DefaultApi* | [**getInstallationById**](docs/Api/DefaultApi.md#getinstallationbyid) | **GET** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultApi* | [**getJob**](docs/Api/DefaultApi.md#getjob) | **GET** /webrobot/api/ai-providers/jobs/{id} | 
*DefaultApi* | [**getJob1**](docs/Api/DefaultApi.md#getjob1) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultApi* | [**getJobById**](docs/Api/DefaultApi.md#getjobbyid) | **GET** /webrobot/api/jobs/{jobId} | 
*DefaultApi* | [**getJobLogs**](docs/Api/DefaultApi.md#getjoblogs) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/logs | 
*DefaultApi* | [**getJobMetrics**](docs/Api/DefaultApi.md#getjobmetrics) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/metrics | 
*DefaultApi* | [**getLatestJobOutput**](docs/Api/DefaultApi.md#getlatestjoboutput) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/latest-output | 
*DefaultApi* | [**getLatestPipelineOutput**](docs/Api/DefaultApi.md#getlatestpipelineoutput) | **GET** /webrobot/api/projects/latest-output | 
*DefaultApi* | [**getMarketplaceSellerPayout**](docs/Api/DefaultApi.md#getmarketplacesellerpayout) | **GET** /webrobot/api/billing/plans/marketplace-seller/{kind}/{itemId} | 
*DefaultApi* | [**getMcpServer**](docs/Api/DefaultApi.md#getmcpserver) | **GET** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultApi* | [**getOne**](docs/Api/DefaultApi.md#getone) | **GET** /webrobot/api/data/{collection}/{id} | 
*DefaultApi* | [**getOne1**](docs/Api/DefaultApi.md#getone1) | **GET** /webrobot/api/tasks/{taskId} | 
*DefaultApi* | [**getOne2**](docs/Api/DefaultApi.md#getone2) | **GET** /webrobot/api/auth/users/{id} | 
*DefaultApi* | [**getOrganization**](docs/Api/DefaultApi.md#getorganization) | **GET** /webrobot/api/auth/organizations/{id} | 
*DefaultApi* | [**getOrganizationPlugins**](docs/Api/DefaultApi.md#getorganizationplugins) | **GET** /webrobot/api/admin/plugin-installations/../organizations/{organizationId}/plugin-installations | 
*DefaultApi* | [**getOrganizationUsers**](docs/Api/DefaultApi.md#getorganizationusers) | **GET** /webrobot/api/auth/organizations/{id}/users | 
*DefaultApi* | [**getPartnerBillingSplit**](docs/Api/DefaultApi.md#getpartnerbillingsplit) | **GET** /webrobot/api/billing/plans/partner-split/{orgId} | 
*DefaultApi* | [**getPartnerTenants**](docs/Api/DefaultApi.md#getpartnertenants) | **GET** /webrobot/api/billing/plans/partner-tenants/{orgId} | 
*DefaultApi* | [**getPartnersByType**](docs/Api/DefaultApi.md#getpartnersbytype) | **GET** /webrobot/api/auth/partners/{type} | 
*DefaultApi* | [**getPipeline**](docs/Api/DefaultApi.md#getpipeline) | **GET** /webrobot/api/public/marketplace/pipelines/{id} | 
*DefaultApi* | [**getPluginInfo**](docs/Api/DefaultApi.md#getplugininfo) | **GET** /webrobot/api/demo/info | 
*DefaultApi* | [**getPluginInfo1**](docs/Api/DefaultApi.md#getplugininfo1) | **GET** /webrobot/api/ean-image-sourcing/info | 
*DefaultApi* | [**getPluginInfo2**](docs/Api/DefaultApi.md#getplugininfo2) | **GET** /webrobot/api/python-extensions/info | 
*DefaultApi* | [**getPluginOrganizations**](docs/Api/DefaultApi.md#getpluginorganizations) | **GET** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations | 
*DefaultApi* | [**getPluginUsage**](docs/Api/DefaultApi.md#getpluginusage) | **GET** /webrobot/api/admin/plugins/{pluginId}/usage | 
*DefaultApi* | [**getProfile**](docs/Api/DefaultApi.md#getprofile) | **GET** /webrobot/api/agentic/profiles/{id} | 
*DefaultApi* | [**getProject**](docs/Api/DefaultApi.md#getproject) | **GET** /webrobot/api/projects/id/{projectId} | 
*DefaultApi* | [**getProjectFromName**](docs/Api/DefaultApi.md#getprojectfromname) | **GET** /webrobot/api/projects/{projectName} | 
*DefaultApi* | [**getProjectJobs**](docs/Api/DefaultApi.md#getprojectjobs) | **GET** /webrobot/api/projects/id/{projectId}/jobs | 
*DefaultApi* | [**getProjectMetrics**](docs/Api/DefaultApi.md#getprojectmetrics) | **GET** /webrobot/api/projects/id/{projectId}/metrics | 
*DefaultApi* | [**getProjectSchedule**](docs/Api/DefaultApi.md#getprojectschedule) | **GET** /webrobot/api/projects/id/{projectId}/schedule | 
*DefaultApi* | [**getRegisteredRemote**](docs/Api/DefaultApi.md#getregisteredremote) | **GET** /webrobot/api/demo/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**getRegisteredRemote1**](docs/Api/DefaultApi.md#getregisteredremote1) | **GET** /webrobot/api/tenant/wizard/register-remote/{sessionId} | 
*DefaultApi* | [**getRenderedProfile**](docs/Api/DefaultApi.md#getrenderedprofile) | **GET** /webrobot/api/agentic/profiles/{id}/rendered | 
*DefaultApi* | [**getResolvedPipelineYaml**](docs/Api/DefaultApi.md#getresolvedpipelineyaml) | **GET** /webrobot/api/agents/{agentId}/pipeline-yaml | 
*DefaultApi* | [**getSocialPost**](docs/Api/DefaultApi.md#getsocialpost) | **GET** /webrobot/api/social/posts/{id} | 
*DefaultApi* | [**getStage**](docs/Api/DefaultApi.md#getstage) | **GET** /webrobot/api/manifest/stages/{name} | 
*DefaultApi* | [**getStatus**](docs/Api/DefaultApi.md#getstatus) | **GET** /webrobot/api/ean-image-sourcing/{country}/status | 
*DefaultApi* | [**getSupportedExtensionTypes**](docs/Api/DefaultApi.md#getsupportedextensiontypes) | **GET** /webrobot/api/python-extensions/supported-types | 
*DefaultApi* | [**getSupportedModels**](docs/Api/DefaultApi.md#getsupportedmodels) | **GET** /webrobot/api/ai-providers/providers/{provider}/models | 
*DefaultApi* | [**getSupportedProviders**](docs/Api/DefaultApi.md#getsupportedproviders) | **GET** /webrobot/api/ai-providers/providers | 
*DefaultApi* | [**getSystemLogs**](docs/Api/DefaultApi.md#getsystemlogs) | **GET** /webrobot/api/projects/admin/system-logs | 
*DefaultApi* | [**getTableColumns**](docs/Api/DefaultApi.md#gettablecolumns) | **GET** /webrobot/api/datasets/query/columns | 
*DefaultApi* | [**getTask**](docs/Api/DefaultApi.md#gettask) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultApi* | [**getTaskByOutputDataset**](docs/Api/DefaultApi.md#gettaskbyoutputdataset) | **GET** /webrobot/api/datasets/query/by-dataset/{datasetId}/task | 
*DefaultApi* | [**getTaskMetrics**](docs/Api/DefaultApi.md#gettaskmetrics) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/metrics | 
*DefaultApi* | [**getTaskStatus**](docs/Api/DefaultApi.md#gettaskstatus) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/status | 
*DefaultApi* | [**getTenantPricing**](docs/Api/DefaultApi.md#gettenantpricing) | **GET** /webrobot/api/billing/plans/tenant-pricing/{orgId} | 
*DefaultApi* | [**getTerms**](docs/Api/DefaultApi.md#getterms) | **GET** /webrobot/api/public/marketplace/terms | 
*DefaultApi* | [**getTourState**](docs/Api/DefaultApi.md#gettourstate) | **GET** /webrobot/api/auth/me/tour | 
*DefaultApi* | [**getTrainingLogs**](docs/Api/DefaultApi.md#gettraininglogs) | **GET** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/logs | 
*DefaultApi* | [**getTrainingStatus**](docs/Api/DefaultApi.md#gettrainingstatus) | **GET** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/status | 
*DefaultApi* | [**getUiDefinitions**](docs/Api/DefaultApi.md#getuidefinitions) | **GET** /webrobot/api/admin/plugin-installations/ui-definitions | 
*DefaultApi* | [**getUrlDownload**](docs/Api/DefaultApi.md#geturldownload) | **GET** /webrobot/api/package/download | 
*DefaultApi* | [**getUrlUpload**](docs/Api/DefaultApi.md#geturlupload) | **GET** /webrobot/api/package/upload | 
*DefaultApi* | [**getUserInvite**](docs/Api/DefaultApi.md#getuserinvite) | **GET** /webrobot/api/auth/user-invites/{id} | 
*DefaultApi* | [**getUserInvites**](docs/Api/DefaultApi.md#getuserinvites) | **GET** /webrobot/api/auth/user-invites | 
*DefaultApi* | [**getVersionByBuildTypeAndBuildNumber**](docs/Api/DefaultApi.md#getversionbybuildtypeandbuildnumber) | **GET** /webrobot/api/admin/etl-library-versions/build-type/{buildType}/build-number/{buildNumber} | 
*DefaultApi* | [**getVersionById**](docs/Api/DefaultApi.md#getversionbyid) | **GET** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultApi* | [**grant**](docs/Api/DefaultApi.md#grant) | **POST** /webrobot/api/credits/grant | 
*DefaultApi* | [**grantUserCredits**](docs/Api/DefaultApi.md#grantusercredits) | **POST** /webrobot/api/vertical-apps/{slug}/credits/grant | 
*DefaultApi* | [**healthCheck**](docs/Api/DefaultApi.md#healthcheck) | **GET** /webrobot/cloud/spark/health | 
*DefaultApi* | [**healthCheck1**](docs/Api/DefaultApi.md#healthcheck1) | **GET** /webrobot/cloud/training/health | 
*DefaultApi* | [**heartbeat**](docs/Api/DefaultApi.md#heartbeat) | **POST** /webrobot/api/byoc/hard-clusters/heartbeat | 
*DefaultApi* | [**holders**](docs/Api/DefaultApi.md#holders) | **GET** /webrobot/api/cap-table/holders | 
*DefaultApi* | [**hookSecret**](docs/Api/DefaultApi.md#hooksecret) | **GET** /webrobot/api/vertical-apps/{slug}/hook-secret | 
*DefaultApi* | [**importMembers**](docs/Api/DefaultApi.md#importmembers) | **POST** /webrobot/api/investor-relations/members/import | 
*DefaultApi* | [**impostaLimiti**](docs/Api/DefaultApi.md#impostalimiti) | **PUT** /webrobot/api/trading/bots/limits | 
*DefaultApi* | [**indexDataset**](docs/Api/DefaultApi.md#indexdataset) | **POST** /webrobot/api/datasets/{datasetId}/index | 
*DefaultApi* | [**indexDatasetToElasticsearch**](docs/Api/DefaultApi.md#indexdatasettoelasticsearch) | **POST** /webrobot/api/datasets/query/{datasetId}/index/elasticsearch | 
*DefaultApi* | [**infer**](docs/Api/DefaultApi.md#infer) | **POST** /webrobot/api/llm/infer | 
*DefaultApi* | [**inferVariables**](docs/Api/DefaultApi.md#infervariables) | **POST** /webrobot/api/demo/wizard/infer-variables | 
*DefaultApi* | [**inferVariables1**](docs/Api/DefaultApi.md#infervariables1) | **POST** /webrobot/api/tenant/wizard/infer-variables | 
*DefaultApi* | [**inferenceStatus**](docs/Api/DefaultApi.md#inferencestatus) | **GET** /webrobot/api/ai-providers/providers/eurohpc/inference/{jobId} | 
*DefaultApi* | [**ingest**](docs/Api/DefaultApi.md#ingest) | **POST** /webrobot/api/rag/ingest | 
*DefaultApi* | [**insert**](docs/Api/DefaultApi.md#insert) | **POST** /api/strapi-tables/{table} | 
*DefaultApi* | [**install**](docs/Api/DefaultApi.md#install) | **POST** /webrobot/api/vertical-catalog/{source}/install | 
*DefaultApi* | [**installBundle**](docs/Api/DefaultApi.md#installbundle) | **POST** /webrobot/api/admin/bundles/install | 
*DefaultApi* | [**invite**](docs/Api/DefaultApi.md#invite) | **POST** /webrobot/api/investor-onboarding/investors/{id}/invite | 
*DefaultApi* | [**inviteByToken**](docs/Api/DefaultApi.md#invitebytoken) | **GET** /webrobot/api/auth/user-invites/token/{token} | 
*DefaultApi* | [**issue**](docs/Api/DefaultApi.md#issue) | **POST** /webrobot/api/cap-table/certificates/issue | 
*DefaultApi* | [**issueAll**](docs/Api/DefaultApi.md#issueall) | **POST** /webrobot/api/cap-table/certificates/issue-all | 
*DefaultApi* | [**jobCompletionWebhook**](docs/Api/DefaultApi.md#jobcompletionwebhook) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/completion | 
*DefaultApi* | [**jobCredentials**](docs/Api/DefaultApi.md#jobcredentials) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/credentials | 
*DefaultApi* | [**joinKey**](docs/Api/DefaultApi.md#joinkey) | **POST** /webrobot/api/byoc/hard-clusters/{id}/join-key | 
*DefaultApi* | [**launchOfferStatus**](docs/Api/DefaultApi.md#launchofferstatus) | **GET** /webrobot/api/vertical-catalog/launch-offer | 
*DefaultApi* | [**leggiLimiti**](docs/Api/DefaultApi.md#leggilimiti) | **GET** /webrobot/api/trading/bots/limits | 
*DefaultApi* | [**leggiPesi**](docs/Api/DefaultApi.md#leggipesi) | **GET** /webrobot/api/trading/bots/{id}/weights | 
*DefaultApi* | [**licenseCollected**](docs/Api/DefaultApi.md#licensecollected) | **POST** /webrobot/api/byoc/hard-clusters/{id}/license/collected | 
*DefaultApi* | [**licenseSweep**](docs/Api/DefaultApi.md#licensesweep) | **POST** /webrobot/api/byoc/hard-clusters/license/sweep | 
*DefaultApi* | [**licenzaOrganizzazione**](docs/Api/DefaultApi.md#licenzaorganizzazione) | **GET** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId} | 
*DefaultApi* | [**licenzeOrganizzazioni**](docs/Api/DefaultApi.md#licenzeorganizzazioni) | **GET** /webrobot/api/byoc/hard-clusters/licenses/organizations | 
*DefaultApi* | [**link**](docs/Api/DefaultApi.md#link) | **POST** /webrobot/api/investor-relations/members/{id}/link | 
*DefaultApi* | [**list1**](docs/Api/DefaultApi.md#list1) | **GET** /webrobot/api/admin/audit-events | 
*DefaultApi* | [**list10**](docs/Api/DefaultApi.md#list10) | **GET** /webrobot/api/fine-tuning | 
*DefaultApi* | [**list11**](docs/Api/DefaultApi.md#list11) | **GET** /webrobot/api/catalog/templates | 
*DefaultApi* | [**list12**](docs/Api/DefaultApi.md#list12) | **GET** /webrobot/api/data/{collection} | 
*DefaultApi* | [**list13**](docs/Api/DefaultApi.md#list13) | **GET** /webrobot/api/cap-table/certificates | 
*DefaultApi* | [**list14**](docs/Api/DefaultApi.md#list14) | **GET** /webrobot/api/strategies | 
*DefaultApi* | [**list15**](docs/Api/DefaultApi.md#list15) | **GET** /webrobot/api/tasks | 
*DefaultApi* | [**list16**](docs/Api/DefaultApi.md#list16) | **GET** /webrobot/api/tenant-chat | 
*DefaultApi* | [**list17**](docs/Api/DefaultApi.md#list17) | **GET** /webrobot/api/auth/users | 
*DefaultApi* | [**list18**](docs/Api/DefaultApi.md#list18) | **GET** /webrobot/api/vertical-apps | 
*DefaultApi* | [**list19**](docs/Api/DefaultApi.md#list19) | **GET** /webrobot/api/vertical-catalog | 
*DefaultApi* | [**list2**](docs/Api/DefaultApi.md#list2) | **GET** /webrobot/api/agentic/marketplace/listings | 
*DefaultApi* | [**list3**](docs/Api/DefaultApi.md#list3) | **GET** /webrobot/api/blog/posts | 
*DefaultApi* | [**list4**](docs/Api/DefaultApi.md#list4) | **GET** /webrobot/api/public/blog/{site}/posts | 
*DefaultApi* | [**list5**](docs/Api/DefaultApi.md#list5) | **GET** /webrobot/api/bugs | 
*DefaultApi* | [**list6**](docs/Api/DefaultApi.md#list6) | **GET** /webrobot/api/byoc/hard-clusters | 
*DefaultApi* | [**list7**](docs/Api/DefaultApi.md#list7) | **GET** /webrobot/api/byoc/stacks | 
*DefaultApi* | [**list8**](docs/Api/DefaultApi.md#list8) | **GET** /webrobot/api/crawlability | 
*DefaultApi* | [**list9**](docs/Api/DefaultApi.md#list9) | **GET** /webrobot/api/end-customers | 
*DefaultApi* | [**listAdapters**](docs/Api/DefaultApi.md#listadapters) | **GET** /webrobot/api/admin/cloud-adapters | 
*DefaultApi* | [**listAgentProfiles**](docs/Api/DefaultApi.md#listagentprofiles) | **GET** /webrobot/api/public/marketplace/agent-profiles | 
*DefaultApi* | [**listAgenticSchedules**](docs/Api/DefaultApi.md#listagenticschedules) | **GET** /webrobot/api/agentic/schedules | 
*DefaultApi* | [**listAgentsForProfile**](docs/Api/DefaultApi.md#listagentsforprofile) | **GET** /webrobot/api/agentic/profiles/{id}/agents | 
*DefaultApi* | [**listAllRefundRequests**](docs/Api/DefaultApi.md#listallrefundrequests) | **GET** /webrobot/api/refunds | 
*DefaultApi* | [**listAnalyticsReports**](docs/Api/DefaultApi.md#listanalyticsreports) | **GET** /webrobot/api/analytics/reports | 
*DefaultApi* | [**listApiKeys**](docs/Api/DefaultApi.md#listapikeys) | **GET** /webrobot/api/auth/api-keys | 
*DefaultApi* | [**listAssignees**](docs/Api/DefaultApi.md#listassignees) | **GET** /webrobot/api/projects/id/{projectId}/assignees | 
*DefaultApi* | [**listAvailable**](docs/Api/DefaultApi.md#listavailable) | **GET** /webrobot/api/admin/cloud-adapters/available | 
*DefaultApi* | [**listBundles**](docs/Api/DefaultApi.md#listbundles) | **GET** /webrobot/api/admin/bundles | 
*DefaultApi* | [**listBundles1**](docs/Api/DefaultApi.md#listbundles1) | **GET** /webrobot/api/public/marketplace/bundles | 
*DefaultApi* | [**listByocTrialOffers**](docs/Api/DefaultApi.md#listbyoctrialoffers) | **GET** /webrobot/api/billing/byoc-trial/offers | 
*DefaultApi* | [**listCaptchaNotifications**](docs/Api/DefaultApi.md#listcaptchanotifications) | **GET** /webrobot/api/demo/notifications/captcha | 
*DefaultApi* | [**listCaptchaNotifications1**](docs/Api/DefaultApi.md#listcaptchanotifications1) | **GET** /webrobot/api/tenant/notifications/captcha | 
*DefaultApi* | [**listCharges**](docs/Api/DefaultApi.md#listcharges) | **GET** /webrobot/api/admin/marketplace-billing/charges | 
*DefaultApi* | [**listCliPlugins**](docs/Api/DefaultApi.md#listcliplugins) | **GET** /webrobot/api/admin/bundles/cli-plugins-list | 
*DefaultApi* | [**listCronJobs**](docs/Api/DefaultApi.md#listcronjobs) | **GET** /webrobot/cloud/scheduler/cronjobs | 
*DefaultApi* | [**listDemos**](docs/Api/DefaultApi.md#listdemos) | **GET** /webrobot/api/demo/list | 
*DefaultApi* | [**listDemos1**](docs/Api/DefaultApi.md#listdemos1) | **GET** /webrobot/api/demo/agentic/list | 
*DefaultApi* | [**listExecutions**](docs/Api/DefaultApi.md#listexecutions) | **GET** /webrobot/api/agentic/executions | 
*DefaultApi* | [**listInvestors**](docs/Api/DefaultApi.md#listinvestors) | **GET** /webrobot/api/investor-onboarding/investors | 
*DefaultApi* | [**listJobs**](docs/Api/DefaultApi.md#listjobs) | **GET** /webrobot/api/ai-providers/jobs | 
*DefaultApi* | [**listMcpServers**](docs/Api/DefaultApi.md#listmcpservers) | **GET** /webrobot/api/agentic/mcp-servers | 
*DefaultApi* | [**listMyAdapters**](docs/Api/DefaultApi.md#listmyadapters) | **GET** /webrobot/api/admin/cloud-adapters/mine | 
*DefaultApi* | [**listMyHfDatasets**](docs/Api/DefaultApi.md#listmyhfdatasets) | **GET** /webrobot/api/ai-providers/providers/huggingface/datasets | 
*DefaultApi* | [**listMyHfModels**](docs/Api/DefaultApi.md#listmyhfmodels) | **GET** /webrobot/api/ai-providers/providers/huggingface/models | 
*DefaultApi* | [**listNetworkNodes**](docs/Api/DefaultApi.md#listnetworknodes) | **GET** /webrobot/api/byoc/hard-clusters/{id}/network-nodes | 
*DefaultApi* | [**listNodes**](docs/Api/DefaultApi.md#listnodes) | **GET** /webrobot/api/byoc/hard-clusters/{id}/nodes | 
*DefaultApi* | [**listOrganizations**](docs/Api/DefaultApi.md#listorganizations) | **GET** /webrobot/api/auth/organizations | 
*DefaultApi* | [**listPayouts**](docs/Api/DefaultApi.md#listpayouts) | **GET** /webrobot/api/admin/marketplace-billing/payouts | 
*DefaultApi* | [**listPipelines**](docs/Api/DefaultApi.md#listpipelines) | **GET** /webrobot/api/public/marketplace/pipelines | 
*DefaultApi* | [**listPlugins**](docs/Api/DefaultApi.md#listplugins) | **GET** /webrobot/api/admin/plugins | 
*DefaultApi* | [**listProfiles**](docs/Api/DefaultApi.md#listprofiles) | **GET** /webrobot/api/agentic/profiles | 
*DefaultApi* | [**listProviders**](docs/Api/DefaultApi.md#listproviders) | **GET** /webrobot/api/llm/providers | 
*DefaultApi* | [**listRefundRequests**](docs/Api/DefaultApi.md#listrefundrequests) | **GET** /webrobot/api/public/refunds | 
*DefaultApi* | [**listRevenueShare**](docs/Api/DefaultApi.md#listrevenueshare) | **GET** /webrobot/api/admin/agency-billing/revenue-share | 
*DefaultApi* | [**listRounds**](docs/Api/DefaultApi.md#listrounds) | **GET** /webrobot/api/investor-onboarding/rounds | 
*DefaultApi* | [**listSocialAutomations**](docs/Api/DefaultApi.md#listsocialautomations) | **GET** /webrobot/api/social/automations | 
*DefaultApi* | [**listSocialChatMessages**](docs/Api/DefaultApi.md#listsocialchatmessages) | **GET** /webrobot/api/social/chatbots/{id}/messages | 
*DefaultApi* | [**listSocialChatbots**](docs/Api/DefaultApi.md#listsocialchatbots) | **GET** /webrobot/api/social/chatbots | 
*DefaultApi* | [**listSocialConnections**](docs/Api/DefaultApi.md#listsocialconnections) | **GET** /webrobot/api/social/connections | 
*DefaultApi* | [**listSocialContacts**](docs/Api/DefaultApi.md#listsocialcontacts) | **GET** /webrobot/api/social/contacts | 
*DefaultApi* | [**listSocialInteractions**](docs/Api/DefaultApi.md#listsocialinteractions) | **GET** /webrobot/api/social/interactions | 
*DefaultApi* | [**listSocialMedia**](docs/Api/DefaultApi.md#listsocialmedia) | **GET** /webrobot/api/social/media | 
*DefaultApi* | [**listSocialPlatforms**](docs/Api/DefaultApi.md#listsocialplatforms) | **GET** /webrobot/api/social/platforms | 
*DefaultApi* | [**listSocialPosts**](docs/Api/DefaultApi.md#listsocialposts) | **GET** /webrobot/api/social/posts | 
*DefaultApi* | [**listSources**](docs/Api/DefaultApi.md#listsources) | **GET** /webrobot/api/catalog/sources | 
*DefaultApi* | [**listStages**](docs/Api/DefaultApi.md#liststages) | **GET** /webrobot/api/catalog/stages | 
*DefaultApi* | [**listStages1**](docs/Api/DefaultApi.md#liststages1) | **GET** /webrobot/api/manifest/stages | 
*DefaultApi* | [**listTables**](docs/Api/DefaultApi.md#listtables) | **GET** /webrobot/api/datasets/query/tables | 
*DefaultApi* | [**listTriggers**](docs/Api/DefaultApi.md#listtriggers) | **GET** /webrobot/api/agentic/triggers | 
*DefaultApi* | [**lockAgent**](docs/Api/DefaultApi.md#lockagent) | **POST** /webrobot/api/agents/lock/{agentId} | 
*DefaultApi* | [**log**](docs/Api/DefaultApi.md#log) | **GET** /webrobot/api/trading/backtests/{id}/logs | 
*DefaultApi* | [**login**](docs/Api/DefaultApi.md#login) | **POST** /webrobot/api/auth/login | 
*DefaultApi* | [**machineQuote**](docs/Api/DefaultApi.md#machinequote) | **GET** /webrobot/api/tenant-chat/machine/quote | 
*DefaultApi* | [**markClaudeDirectory**](docs/Api/DefaultApi.md#markclaudedirectory) | **POST** /webrobot/api/auth/me/claude-directory | 
*DefaultApi* | [**markFailed**](docs/Api/DefaultApi.md#markfailed) | **POST** /webrobot/api/admin/marketplace-billing/charges/by-invoice/{invoiceId}/mark-failed | 
*DefaultApi* | [**markFunds**](docs/Api/DefaultApi.md#markfunds) | **POST** /webrobot/api/investor-onboarding/investors/{id}/funds | 
*DefaultApi* | [**markKyc**](docs/Api/DefaultApi.md#markkyc) | **POST** /webrobot/api/investor-onboarding/investors/{id}/kyc | 
*DefaultApi* | [**markPaid**](docs/Api/DefaultApi.md#markpaid) | **POST** /webrobot/api/admin/marketplace-billing/charges/by-invoice/{invoiceId}/mark-paid | 
*DefaultApi* | [**markSocialContactsSynced**](docs/Api/DefaultApi.md#marksocialcontactssynced) | **POST** /webrobot/api/social/contacts/synced | 
*DefaultApi* | [**markZombieTasks**](docs/Api/DefaultApi.md#markzombietasks) | **POST** /webrobot/api/projects/admin/tasks/mark-zombies | 
*DefaultApi* | [**marketplaceMaterialized**](docs/Api/DefaultApi.md#marketplacematerialized) | **POST** /webrobot/api/byoc/hard-clusters/marketplace/materialized | 
*DefaultApi* | [**marketplacePending**](docs/Api/DefaultApi.md#marketplacepending) | **POST** /webrobot/api/byoc/hard-clusters/marketplace/pending | 
*DefaultApi* | [**mcpToken**](docs/Api/DefaultApi.md#mcptoken) | **GET** /webrobot/api/vertical-apps/{slug}/mcp-token | 
*DefaultApi* | [**me**](docs/Api/DefaultApi.md#me) | **POST** /webrobot/api/public/investor-relations/me | 
*DefaultApi* | [**media**](docs/Api/DefaultApi.md#media) | **GET** /webrobot/api/public/blog/media/{file} | 
*DefaultApi* | [**meeting**](docs/Api/DefaultApi.md#meeting) | **POST** /webrobot/api/investor-relations/threads/{id}/meeting | 
*DefaultApi* | [**meeting1**](docs/Api/DefaultApi.md#meeting1) | **POST** /webrobot/api/public/investor-relations/meeting | 
*DefaultApi* | [**members**](docs/Api/DefaultApi.md#members) | **GET** /webrobot/api/investor-relations/members | 
*DefaultApi* | [**mfaChallenge**](docs/Api/DefaultApi.md#mfachallenge) | **POST** /webrobot/api/auth/mfa/challenge | 
*DefaultApi* | [**mfaConfirmEnroll**](docs/Api/DefaultApi.md#mfaconfirmenroll) | **POST** /webrobot/api/auth/mfa/confirm-enroll | 
*DefaultApi* | [**mfaDisable**](docs/Api/DefaultApi.md#mfadisable) | **POST** /webrobot/api/auth/mfa/disable | 
*DefaultApi* | [**mfaEnroll**](docs/Api/DefaultApi.md#mfaenroll) | **POST** /webrobot/api/auth/mfa/enroll | 
*DefaultApi* | [**mfaStatus**](docs/Api/DefaultApi.md#mfastatus) | **GET** /webrobot/api/auth/mfa/status | 
*DefaultApi* | [**mie**](docs/Api/DefaultApi.md#mie) | **GET** /webrobot/api/runtimes/mine | 
*DefaultApi* | [**mine**](docs/Api/DefaultApi.md#mine) | **GET** /webrobot/api/agentic/marketplace/listings/mine | 
*DefaultApi* | [**mine1**](docs/Api/DefaultApi.md#mine1) | **GET** /webrobot/api/byoc/hard-clusters/mine | 
*DefaultApi* | [**mint**](docs/Api/DefaultApi.md#mint) | **POST** /webrobot/api/marketplace/clone-token | 
*DefaultApi* | [**models**](docs/Api/DefaultApi.md#models) | **GET** /webrobot/api/llm-broker/v1/models | 
*DefaultApi* | [**myByocTrial**](docs/Api/DefaultApi.md#mybyoctrial) | **GET** /webrobot/api/billing/byoc-trial/mine | 
*DefaultApi* | [**newThread**](docs/Api/DefaultApi.md#newthread) | **POST** /webrobot/api/public/investor-relations/new-thread | 
*DefaultApi* | [**nextSocialSlots**](docs/Api/DefaultApi.md#nextsocialslots) | **GET** /webrobot/api/social/connections/{id}/slots | 
*DefaultApi* | [**offerByocTrial**](docs/Api/DefaultApi.md#offerbyoctrial) | **POST** /webrobot/api/billing/byoc-trial/offers | 
*DefaultApi* | [**options**](docs/Api/DefaultApi.md#options) | **GET** /webrobot/api/llm-gateway/options | 
*DefaultApi* | [**orgMessageOrganizations**](docs/Api/DefaultApi.md#orgmessageorganizations) | **GET** /webrobot/api/org-messages/organizations | 
*DefaultApi* | [**orgMessageThread**](docs/Api/DefaultApi.md#orgmessagethread) | **GET** /webrobot/api/org-messages/threads/{id} | 
*DefaultApi* | [**orgMessageThreads**](docs/Api/DefaultApi.md#orgmessagethreads) | **GET** /webrobot/api/org-messages/threads | 
*DefaultApi* | [**orgMessagesUnread**](docs/Api/DefaultApi.md#orgmessagesunread) | **GET** /webrobot/api/org-messages/unread | 
*DefaultApi* | [**packs**](docs/Api/DefaultApi.md#packs) | **GET** /webrobot/api/credits/packs | 
*DefaultApi* | [**patch**](docs/Api/DefaultApi.md#patch) | **PATCH** /webrobot/api/data/{collection}/{id} | 
*DefaultApi* | [**pauseAgenticSchedule**](docs/Api/DefaultApi.md#pauseagenticschedule) | **POST** /webrobot/api/agentic/schedule/{name}/pause | 
*DefaultApi* | [**pdf**](docs/Api/DefaultApi.md#pdf) | **GET** /webrobot/api/cap-table/certificates/{id}/pdf | 
*DefaultApi* | [**pipelineDraftDelete**](docs/Api/DefaultApi.md#pipelinedraftdelete) | **DELETE** /webrobot/api/tenant/pipeline-draft | 
*DefaultApi* | [**pipelineDraftGet**](docs/Api/DefaultApi.md#pipelinedraftget) | **GET** /webrobot/api/tenant/pipeline-draft | 
*DefaultApi* | [**pipelineDraftPut**](docs/Api/DefaultApi.md#pipelinedraftput) | **PUT** /webrobot/api/tenant/pipeline-draft | 
*DefaultApi* | [**portafoglio**](docs/Api/DefaultApi.md#portafoglio) | **GET** /webrobot/api/trading/bots/{id}/portfolio | 
*DefaultApi* | [**post**](docs/Api/DefaultApi.md#post) | **POST** /webrobot/api/investor-relations/threads/{id}/messages | 
*DefaultApi* | [**post1**](docs/Api/DefaultApi.md#post1) | **POST** /webrobot/api/public/investor-relations/post | 
*DefaultApi* | [**probeAdapter**](docs/Api/DefaultApi.md#probeadapter) | **POST** /webrobot/api/admin/cloud-adapters/{providerKey}/probe | 
*DefaultApi* | [**processYamlExtensions**](docs/Api/DefaultApi.md#processyamlextensions) | **POST** /webrobot/api/python-extensions/process-yaml | 
*DefaultApi* | [**profileVersions**](docs/Api/DefaultApi.md#profileversions) | **GET** /webrobot/api/agentic/profiles/{id}/versions | 
*DefaultApi* | [**promoteByocTrial**](docs/Api/DefaultApi.md#promotebyoctrial) | **POST** /webrobot/api/billing/byoc-trial/offers/{id}/promote | 
*DefaultApi* | [**provision**](docs/Api/DefaultApi.md#provision) | **POST** /webrobot/api/byoc/hard-clusters/{id}/provision | 
*DefaultApi* | [**provisionStatus**](docs/Api/DefaultApi.md#provisionstatus) | **GET** /webrobot/api/byoc/hard-clusters/{id}/provision-status | 
*DefaultApi* | [**proxyHealth**](docs/Api/DefaultApi.md#proxyhealth) | **GET** /webrobot/api/agentic/proxy-health | 
*DefaultApi* | [**publish**](docs/Api/DefaultApi.md#publish) | **POST** /webrobot/api/agentic/marketplace/listings | 
*DefaultApi* | [**publish1**](docs/Api/DefaultApi.md#publish1) | **POST** /webrobot/api/vertical-apps/{slug}/publish | 
*DefaultApi* | [**publishDataset**](docs/Api/DefaultApi.md#publishdataset) | **POST** /webrobot/api/ai-providers/providers/huggingface/datasets/publish | 
*DefaultApi* | [**publishModel**](docs/Api/DefaultApi.md#publishmodel) | **POST** /webrobot/api/ai-providers/providers/huggingface/models/publish | 
*DefaultApi* | [**publishSocialPostNow**](docs/Api/DefaultApi.md#publishsocialpostnow) | **POST** /webrobot/api/social/posts/{id}/publish-now | 
*DefaultApi* | [**putDraft**](docs/Api/DefaultApi.md#putdraft) | **PUT** /webrobot/api/vertical-apps/{slug}/draft | 
*DefaultApi* | [**putTourState**](docs/Api/DefaultApi.md#puttourstate) | **PUT** /webrobot/api/auth/me/tour | 
*DefaultApi* | [**query**](docs/Api/DefaultApi.md#query) | **POST** /webrobot/api/rag/query | 
*DefaultApi* | [**queryDatasetByTask**](docs/Api/DefaultApi.md#querydatasetbytask) | **POST** /webrobot/api/datasets/query/task/{taskId} | 
*DefaultApi* | [**queryImages**](docs/Api/DefaultApi.md#queryimages) | **POST** /webrobot/api/ean-image-sourcing/{country}/query | 
*DefaultApi* | [**ragQuery**](docs/Api/DefaultApi.md#ragquery) | **POST** /webrobot/api/demo/rag/query | 
*DefaultApi* | [**ragQuery1**](docs/Api/DefaultApi.md#ragquery1) | **POST** /webrobot/api/tenant/rag/query | 
*DefaultApi* | [**ragStatus**](docs/Api/DefaultApi.md#ragstatus) | **GET** /webrobot/api/demo/rag/status | 
*DefaultApi* | [**ragStatus1**](docs/Api/DefaultApi.md#ragstatus1) | **GET** /webrobot/api/tenant/rag/status | 
*DefaultApi* | [**reactivate**](docs/Api/DefaultApi.md#reactivate) | **POST** /webrobot/api/byoc/hard-clusters/{id}/reactivate | 
*DefaultApi* | [**reconcile**](docs/Api/DefaultApi.md#reconcile) | **POST** /webrobot/api/sentiment/reconcile | 
*DefaultApi* | [**refreshOrganizationsBillingStatus**](docs/Api/DefaultApi.md#refreshorganizationsbillingstatus) | **POST** /webrobot/api/auth/organizations/billing/refresh | 
*DefaultApi* | [**refund**](docs/Api/DefaultApi.md#refund) | **POST** /webrobot/api/admin/marketplace-billing/charges/{id}/refund | 
*DefaultApi* | [**register**](docs/Api/DefaultApi.md#register) | **POST** /webrobot/api/oauth/register | 
*DefaultApi* | [**registerPlugin**](docs/Api/DefaultApi.md#registerplugin) | **POST** /webrobot/api/admin/plugin-installations | 
*DefaultApi* | [**registerPythonExtension**](docs/Api/DefaultApi.md#registerpythonextension) | **POST** /webrobot/api/python-extensions/python-extensions/register | 
*DefaultApi* | [**registerRemote**](docs/Api/DefaultApi.md#registerremote) | **POST** /webrobot/api/demo/wizard/register-remote | 
*DefaultApi* | [**registerRemote1**](docs/Api/DefaultApi.md#registerremote1) | **POST** /webrobot/api/tenant/wizard/register-remote | 
*DefaultApi* | [**registraEventi**](docs/Api/DefaultApi.md#registraeventi) | **POST** /webrobot/api/trading/bots/{id}/events | 
*DefaultApi* | [**rejectAccessRequest**](docs/Api/DefaultApi.md#rejectaccessrequest) | **POST** /webrobot/api/investor-relations/access-requests/{id}/reject | 
*DefaultApi* | [**rejectBundle**](docs/Api/DefaultApi.md#rejectbundle) | **POST** /webrobot/api/admin/bundles/{id}/reject | 
*DefaultApi* | [**rejectRefundRequest**](docs/Api/DefaultApi.md#rejectrefundrequest) | **POST** /webrobot/api/refunds/{id}/reject | 
*DefaultApi* | [**releaseEvent**](docs/Api/DefaultApi.md#releaseevent) | **POST** /webrobot/api/billing-sync/events/{eventId}/release | 
*DefaultApi* | [**reload**](docs/Api/DefaultApi.md#reload) | **POST** /webrobot/api/tenant-chat/{tenantId}/reload | 
*DefaultApi* | [**reloadChat**](docs/Api/DefaultApi.md#reloadchat) | **POST** /webrobot/api/agentic/chat/reload | 
*DefaultApi* | [**reloadPipelines**](docs/Api/DefaultApi.md#reloadpipelines) | **POST** /webrobot/api/demo/reload-pipelines | 
*DefaultApi* | [**reloadPipelines1**](docs/Api/DefaultApi.md#reloadpipelines1) | **POST** /webrobot/api/tenant/reload-pipelines | 
*DefaultApi* | [**reloadPlugins**](docs/Api/DefaultApi.md#reloadplugins) | **POST** /webrobot/api/admin/plugin-installations/reload | 
*DefaultApi* | [**remove**](docs/Api/DefaultApi.md#remove) | **DELETE** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultApi* | [**remove1**](docs/Api/DefaultApi.md#remove1) | **DELETE** /webrobot/api/byoc/stacks/{id} | 
*DefaultApi* | [**removeJobFromProject**](docs/Api/DefaultApi.md#removejobfromproject) | **DELETE** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultApi* | [**replyOrgMessage**](docs/Api/DefaultApi.md#replyorgmessage) | **POST** /webrobot/api/org-messages/threads/{id}/messages | 
*DefaultApi* | [**replySocialInteraction**](docs/Api/DefaultApi.md#replysocialinteraction) | **POST** /webrobot/api/social/interactions/{id}/reply | 
*DefaultApi* | [**report**](docs/Api/DefaultApi.md#report) | **POST** /webrobot/api/proxy-usage | 
*DefaultApi* | [**reportHealth**](docs/Api/DefaultApi.md#reporthealth) | **POST** /webrobot/api/admin/cloud-adapters/{providerKey}/health | 
*DefaultApi* | [**requestAccess**](docs/Api/DefaultApi.md#requestaccess) | **POST** /webrobot/api/public/investor-relations/request-access | 
*DefaultApi* | [**requestLink**](docs/Api/DefaultApi.md#requestlink) | **POST** /webrobot/api/public/investor-relations/request-link | 
*DefaultApi* | [**rescheduleEvents**](docs/Api/DefaultApi.md#rescheduleevents) | **POST** /webrobot/api/streaming/reschedule-events | 
*DefaultApi* | [**resendUserInvite**](docs/Api/DefaultApi.md#resenduserinvite) | **POST** /webrobot/api/auth/user-invites/{id}/resend | 
*DefaultApi* | [**resetMfa**](docs/Api/DefaultApi.md#resetmfa) | **POST** /webrobot/api/auth/users/{id}/mfa/reset | 
*DefaultApi* | [**resetPassword**](docs/Api/DefaultApi.md#resetpassword) | **POST** /webrobot/api/auth/reset-password | 
*DefaultApi* | [**resolve**](docs/Api/DefaultApi.md#resolve) | **GET** /webrobot/api/vertical-apps/runtime/resolve | 
*DefaultApi* | [**resolveBranding**](docs/Api/DefaultApi.md#resolvebranding) | **GET** /webrobot/api/auth/branding/resolve | 
*DefaultApi* | [**resolveCaptchaNotification**](docs/Api/DefaultApi.md#resolvecaptchanotification) | **POST** /webrobot/api/demo/notifications/captcha/{id}/resolve | 
*DefaultApi* | [**resolveCaptchaNotification1**](docs/Api/DefaultApi.md#resolvecaptchanotification1) | **POST** /webrobot/api/tenant/notifications/captcha/{id}/resolve | 
*DefaultApi* | [**resolveMarketplaceRecipe**](docs/Api/DefaultApi.md#resolvemarketplacerecipe) | **POST** /webrobot/api/byoc/hard-clusters/marketplace/resolve | 
*DefaultApi* | [**resolveOrganization**](docs/Api/DefaultApi.md#resolveorganization) | **GET** /webrobot/api/billing-sync/organization | 
*DefaultApi* | [**resolveReferralCode**](docs/Api/DefaultApi.md#resolvereferralcode) | **GET** /webrobot/api/billing/plans/referral/{code} | 
*DefaultApi* | [**result**](docs/Api/DefaultApi.md#result) | **GET** /webrobot/api/hpc/sessions/{credentialId}/executions/{executionId}/result | 
*DefaultApi* | [**resumeAgenticSchedule**](docs/Api/DefaultApi.md#resumeagenticschedule) | **POST** /webrobot/api/agentic/schedule/{name}/resume | 
*DefaultApi* | [**revocaLicenzaOrganizzazione**](docs/Api/DefaultApi.md#revocalicenzaorganizzazione) | **POST** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/revoke | 
*DefaultApi* | [**revocaNodoOrganizzazione**](docs/Api/DefaultApi.md#revocanodoorganizzazione) | **POST** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/nodes/{node}/revoke | 
*DefaultApi* | [**revoke**](docs/Api/DefaultApi.md#revoke) | **POST** /webrobot/api/byoc/hard-clusters/{id}/revoke | 
*DefaultApi* | [**revoke1**](docs/Api/DefaultApi.md#revoke1) | **POST** /webrobot/api/oauth/revoke | 
*DefaultApi* | [**revokeJoinKey**](docs/Api/DefaultApi.md#revokejoinkey) | **POST** /webrobot/api/byoc/hard-clusters/{id}/join-key/revoke | 
*DefaultApi* | [**revokeNode**](docs/Api/DefaultApi.md#revokenode) | **POST** /webrobot/api/byoc/hard-clusters/{id}/nodes/{node}/revoke | 
*DefaultApi* | [**revokedTenants**](docs/Api/DefaultApi.md#revokedtenants) | **GET** /webrobot/api/byoc/hard-clusters/revoked-tenants | 
*DefaultApi* | [**riattivaLicenzaOrganizzazione**](docs/Api/DefaultApi.md#riattivalicenzaorganizzazione) | **POST** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/reactivate | 
*DefaultApi* | [**riavvia**](docs/Api/DefaultApi.md#riavvia) | **POST** /webrobot/api/trading/bots/{id}/start | 
*DefaultApi* | [**richiedi**](docs/Api/DefaultApi.md#richiedi) | **POST** /webrobot/api/runtimes/request | 
*DefaultApi* | [**riporta**](docs/Api/DefaultApi.md#riporta) | **POST** /webrobot/api/trading/bots/{id}/report | 
*DefaultApi* | [**roles**](docs/Api/DefaultApi.md#roles) | **GET** /webrobot/api/auth/roles | 
*DefaultApi* | [**rollup**](docs/Api/DefaultApi.md#rollup) | **POST** /webrobot/api/admin/stage-usage/rollup | 
*DefaultApi* | [**rotateSecret**](docs/Api/DefaultApi.md#rotatesecret) | **POST** /webrobot/api/byoc/hard-clusters/{id}/rotate-secret | 
*DefaultApi* | [**runCharges**](docs/Api/DefaultApi.md#runcharges) | **POST** /webrobot/api/admin/marketplace-billing/run-charges | 
*DefaultApi* | [**runDemo**](docs/Api/DefaultApi.md#rundemo) | **POST** /webrobot/api/demo/agentic/run/{profile-name} | 
*DefaultApi* | [**runHealthCheck**](docs/Api/DefaultApi.md#runhealthcheck) | **POST** /webrobot/api/admin/cloud-adapters/run-health-check | 
*DefaultApi* | [**runOrchestrationCharges**](docs/Api/DefaultApi.md#runorchestrationcharges) | **POST** /webrobot/api/admin/marketplace-billing/run-orchestration-charges | 
*DefaultApi* | [**runPayouts**](docs/Api/DefaultApi.md#runpayouts) | **POST** /webrobot/api/admin/marketplace-billing/run-payouts | 
*DefaultApi* | [**runProviderEndpointCharges**](docs/Api/DefaultApi.md#runproviderendpointcharges) | **POST** /webrobot/api/admin/marketplace-billing/run-provider-endpoint-charges | 
*DefaultApi* | [**runRevenueShare**](docs/Api/DefaultApi.md#runrevenueshare) | **POST** /webrobot/api/admin/agency-billing/run-revenue-share | 
*DefaultApi* | [**runnerToken**](docs/Api/DefaultApi.md#runnertoken) | **POST** /webrobot/api/agentic/{eid}/runner-token | 
*DefaultApi* | [**runpodInferenceStatus**](docs/Api/DefaultApi.md#runpodinferencestatus) | **GET** /webrobot/api/ai-providers/providers/runpod/inference/{jobId} | 
*DefaultApi* | [**runpodPrepareStatus**](docs/Api/DefaultApi.md#runpodpreparestatus) | **GET** /webrobot/api/ai-providers/providers/runpod/prepare/{jobId} | 
*DefaultApi* | [**runtime**](docs/Api/DefaultApi.md#runtime) | **GET** /webrobot/api/strategies/runtime | 
*DefaultApi* | [**runtimeList**](docs/Api/DefaultApi.md#runtimelist) | **GET** /webrobot/api/vertical-apps/runtime/list | 
*DefaultApi* | [**save**](docs/Api/DefaultApi.md#save) | **PUT** /webrobot/api/admin/platform-autoscaler/config | 
*DefaultApi* | [**saveGeneratedPipeline**](docs/Api/DefaultApi.md#savegeneratedpipeline) | **POST** /webrobot/api/demo/save-generated-pipeline | 
*DefaultApi* | [**saveGeneratedPipeline1**](docs/Api/DefaultApi.md#savegeneratedpipeline1) | **POST** /webrobot/api/tenant/save-generated-pipeline | 
*DefaultApi* | [**scanSweep**](docs/Api/DefaultApi.md#scansweep) | **POST** /webrobot/api/admin/bundles/scan-sweep | 
*DefaultApi* | [**scarica**](docs/Api/DefaultApi.md#scarica) | **GET** /webrobot/api/runtimes/download/{token} | 
*DefaultApi* | [**scheduleAgentic**](docs/Api/DefaultApi.md#scheduleagentic) | **POST** /webrobot/api/agentic/schedule | 
*DefaultApi* | [**scheduleJob**](docs/Api/DefaultApi.md#schedulejob) | **POST** /webrobot/api/ean-image-sourcing/{country}/schedule | 
*DefaultApi* | [**scheduleOrgMessageMeeting**](docs/Api/DefaultApi.md#scheduleorgmessagemeeting) | **POST** /webrobot/api/org-messages/threads/{id}/meeting | 
*DefaultApi* | [**securityCheckPythonTransform**](docs/Api/DefaultApi.md#securitycheckpythontransform) | **POST** /webrobot/api/demo/wizard/security-check-python-transform | 
*DefaultApi* | [**securityCheckPythonTransform1**](docs/Api/DefaultApi.md#securitycheckpythontransform1) | **POST** /webrobot/api/tenant/wizard/security-check-python-transform | 
*DefaultApi* | [**select**](docs/Api/DefaultApi.md#select) | **PUT** /webrobot/api/vertical-catalog/selection | 
*DefaultApi* | [**selectorCacheGet**](docs/Api/DefaultApi.md#selectorcacheget) | **GET** /webrobot/api/demo/selector-cache | 
*DefaultApi* | [**selectorCacheGet1**](docs/Api/DefaultApi.md#selectorcacheget1) | **GET** /webrobot/api/tenant/selector-cache | 
*DefaultApi* | [**selectorCachePut**](docs/Api/DefaultApi.md#selectorcacheput) | **POST** /webrobot/api/demo/selector-cache | 
*DefaultApi* | [**selectorCachePut1**](docs/Api/DefaultApi.md#selectorcacheput1) | **POST** /webrobot/api/tenant/selector-cache | 
*DefaultApi* | [**send**](docs/Api/DefaultApi.md#send) | **POST** /webrobot/api/email/send | 
*DefaultApi* | [**serve**](docs/Api/DefaultApi.md#serve) | **POST** /webrobot/api/llm-gateway/deployments | 
*DefaultApi* | [**serveDemoApp**](docs/Api/DefaultApi.md#servedemoapp) | **GET** /webrobot/api/demo/app | 
*DefaultApi* | [**serveLogo**](docs/Api/DefaultApi.md#servelogo) | **GET** /webrobot/api/public/branding/logo/{orgId} | 
*DefaultApi* | [**serveStaticFile**](docs/Api/DefaultApi.md#servestaticfile) | **GET** /webrobot/api/demo/app/{filename} | 
*DefaultApi* | [**setAgenticProfileLink**](docs/Api/DefaultApi.md#setagenticprofilelink) | **PUT** /webrobot/api/agents/{agentId}/agentic-profile | 
*DefaultApi* | [**setEndCustomer**](docs/Api/DefaultApi.md#setendcustomer) | **PUT** /webrobot/api/projects/id/{projectId}/end-customer | 
*DefaultApi* | [**setHfRepoVisibility**](docs/Api/DefaultApi.md#sethfrepovisibility) | **PUT** /webrobot/api/ai-providers/providers/huggingface/{type}/{owner}/{repo}/visibility | 
*DefaultApi* | [**setManagingAgency**](docs/Api/DefaultApi.md#setmanagingagency) | **POST** /webrobot/api/auth/organizations/{id}/managing-agency | 
*DefaultApi* | [**setMcpProEnabled**](docs/Api/DefaultApi.md#setmcpproenabled) | **PUT** /webrobot/api/auth/organizations/{id}/mcp-pro | 
*DefaultApi* | [**setOrgConnectAccount**](docs/Api/DefaultApi.md#setorgconnectaccount) | **PUT** /webrobot/api/auth/organizations/{id}/connect-account | 
*DefaultApi* | [**setProjectSchedule**](docs/Api/DefaultApi.md#setprojectschedule) | **PUT** /webrobot/api/projects/id/{projectId}/schedule | 
*DefaultApi* | [**setTenantServiceMode**](docs/Api/DefaultApi.md#settenantservicemode) | **POST** /webrobot/api/auth/organizations/{id}/service-mode | 
*DefaultApi* | [**sign**](docs/Api/DefaultApi.md#sign) | **POST** /webrobot/api/public/investor-onboarding/sign | 
*DefaultApi* | [**socialLeadAds**](docs/Api/DefaultApi.md#socialleadads) | **POST** /webrobot/api/social/connections/{id}/lead-ads | 
*DefaultApi* | [**socialMediaUploadUrl**](docs/Api/DefaultApi.md#socialmediauploadurl) | **POST** /webrobot/api/social/media/upload-url | 
*DefaultApi* | [**start**](docs/Api/DefaultApi.md#start) | **POST** /webrobot/api/agentic/start | 
*DefaultApi* | [**start1**](docs/Api/DefaultApi.md#start1) | **POST** /webrobot/api/fine-tuning/{id}/start | 
*DefaultApi* | [**startExportAll**](docs/Api/DefaultApi.md#startexportall) | **GET** /webrobot/api/package/export/all | 
*DefaultApi* | [**startExportOrganization**](docs/Api/DefaultApi.md#startexportorganization) | **GET** /webrobot/api/package/export/organization/{organizationId} | 
*DefaultApi* | [**startExportOrganizationWithOptions**](docs/Api/DefaultApi.md#startexportorganizationwithoptions) | **POST** /webrobot/api/package/export/organization/{organizationId} | 
*DefaultApi* | [**startExportProject**](docs/Api/DefaultApi.md#startexportproject) | **GET** /webrobot/api/package/export/id/{projectId} | 
*DefaultApi* | [**startImportAll**](docs/Api/DefaultApi.md#startimportall) | **GET** /webrobot/api/package/import/all | 
*DefaultApi* | [**startImportAllWithOptions**](docs/Api/DefaultApi.md#startimportallwithoptions) | **POST** /webrobot/api/package/import/all | 
*DefaultApi* | [**startImportOrganization**](docs/Api/DefaultApi.md#startimportorganization) | **GET** /webrobot/api/package/import/organization/{organizationId} | 
*DefaultApi* | [**startImportOrganizationWithOptions**](docs/Api/DefaultApi.md#startimportorganizationwithoptions) | **POST** /webrobot/api/package/import/organization/{organizationId} | 
*DefaultApi* | [**startImportProject**](docs/Api/DefaultApi.md#startimportproject) | **GET** /webrobot/api/package/import/id/{projectId} | 
*DefaultApi* | [**startImportProjectWithOptions**](docs/Api/DefaultApi.md#startimportprojectwithoptions) | **POST** /webrobot/api/package/import/id/{projectId} | 
*DefaultApi* | [**startInference**](docs/Api/DefaultApi.md#startinference) | **POST** /webrobot/api/ai-providers/providers/eurohpc/inference | 
*DefaultApi* | [**startRunpodInference**](docs/Api/DefaultApi.md#startrunpodinference) | **POST** /webrobot/api/ai-providers/providers/runpod/inference | 
*DefaultApi* | [**startRunpodPrepare**](docs/Api/DefaultApi.md#startrunpodprepare) | **POST** /webrobot/api/ai-providers/providers/runpod/prepare | 
*DefaultApi* | [**startSocialOAuth**](docs/Api/DefaultApi.md#startsocialoauth) | **POST** /webrobot/api/social/connections/oauth/start | 
*DefaultApi* | [**startTask**](docs/Api/DefaultApi.md#starttask) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/start | 
*DefaultApi* | [**startTraining**](docs/Api/DefaultApi.md#starttraining) | **POST** /webrobot/api/ai-providers/providers/{provider}/training | 
*DefaultApi* | [**stats**](docs/Api/DefaultApi.md#stats) | **GET** /webrobot/api/bugs/stats | 
*DefaultApi* | [**status**](docs/Api/DefaultApi.md#status) | **GET** /webrobot/api/agentic/{eid} | 
*DefaultApi* | [**status1**](docs/Api/DefaultApi.md#status1) | **GET** /webrobot/api/hpc/sessions/{credentialId} | 
*DefaultApi* | [**status2**](docs/Api/DefaultApi.md#status2) | **GET** /webrobot/api/rag/status | 
*DefaultApi* | [**stop**](docs/Api/DefaultApi.md#stop) | **DELETE** /webrobot/api/llm-gateway/deployments/{executionId} | 
*DefaultApi* | [**stopJob**](docs/Api/DefaultApi.md#stopjob) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/stop | 
*DefaultApi* | [**stopTask**](docs/Api/DefaultApi.md#stoptask) | **POST** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/stop | 
*DefaultApi* | [**storage**](docs/Api/DefaultApi.md#storage) | **GET** /webrobot/api/credits/storage | 
*DefaultApi* | [**storageRoutes**](docs/Api/DefaultApi.md#storageroutes) | **GET** /webrobot/api/cloud-credentials/storage-routes | 
*DefaultApi* | [**strumentiConsentiti**](docs/Api/DefaultApi.md#strumenticonsentiti) | **GET** /webrobot/api/trading/bots/allowed | 
*DefaultApi* | [**submit**](docs/Api/DefaultApi.md#submit) | **POST** /webrobot/api/bugs | 
*DefaultApi* | [**submitAnswer**](docs/Api/DefaultApi.md#submitanswer) | **POST** /webrobot/api/demo/hitl/{id}/answer | 
*DefaultApi* | [**suggestStages**](docs/Api/DefaultApi.md#suggeststages) | **POST** /webrobot/api/demo/wizard/suggest | 
*DefaultApi* | [**suggestStages1**](docs/Api/DefaultApi.md#suggeststages1) | **POST** /webrobot/api/tenant/wizard/suggest | 
*DefaultApi* | [**summary**](docs/Api/DefaultApi.md#summary) | **GET** /webrobot/api/cap-table/summary | 
*DefaultApi* | [**syncPlanToStripe**](docs/Api/DefaultApi.md#syncplantostripe) | **POST** /webrobot/api/billing/plans/{id}/stripe-sync | 
*DefaultApi* | [**syncSocialPost**](docs/Api/DefaultApi.md#syncsocialpost) | **POST** /webrobot/api/social/posts/{id}/sync | 
*DefaultApi* | [**test**](docs/Api/DefaultApi.md#test) | **GET** /webrobot/api/categories/test | 
*DefaultApi* | [**test1**](docs/Api/DefaultApi.md#test1) | **GET** /webrobot/api/projects/test | 
*DefaultApi* | [**testCloudCredential**](docs/Api/DefaultApi.md#testcloudcredential) | **POST** /webrobot/api/cloud-credentials/test | 
*DefaultApi* | [**testSocialAutomation**](docs/Api/DefaultApi.md#testsocialautomation) | **POST** /webrobot/api/social/automations/{id}/test | 
*DefaultApi* | [**testSocialConnection**](docs/Api/DefaultApi.md#testsocialconnection) | **POST** /webrobot/api/social/connections/{id}/test | 
*DefaultApi* | [**thread**](docs/Api/DefaultApi.md#thread) | **GET** /webrobot/api/investor-relations/threads/{id} | 
*DefaultApi* | [**thread1**](docs/Api/DefaultApi.md#thread1) | **POST** /webrobot/api/public/investor-relations/thread | 
*DefaultApi* | [**threads**](docs/Api/DefaultApi.md#threads) | **GET** /webrobot/api/investor-relations/threads | 
*DefaultApi* | [**timeseries**](docs/Api/DefaultApi.md#timeseries) | **GET** /webrobot/api/sentiment/timeseries | 
*DefaultApi* | [**token**](docs/Api/DefaultApi.md#token) | **POST** /webrobot/api/llm-gateway/token | 
*DefaultApi* | [**token1**](docs/Api/DefaultApi.md#token1) | **POST** /webrobot/api/oauth/token | 
*DefaultApi* | [**topEntities**](docs/Api/DefaultApi.md#topentities) | **GET** /webrobot/api/sentiment/entities/top | 
*DefaultApi* | [**transfer**](docs/Api/DefaultApi.md#transfer) | **POST** /webrobot/api/vertical-apps/{slug}/transfer | 
*DefaultApi* | [**triage**](docs/Api/DefaultApi.md#triage) | **POST** /webrobot/api/bugs/{id}/triage | 
*DefaultApi* | [**trigger**](docs/Api/DefaultApi.md#trigger) | **POST** /webrobot/api/agentic/trigger | 
*DefaultApi* | [**unassign**](docs/Api/DefaultApi.md#unassign) | **DELETE** /webrobot/api/projects/id/{projectId}/assignees/{userId} | 
*DefaultApi* | [**unassignUserFromOrganization**](docs/Api/DefaultApi.md#unassignuserfromorganization) | **POST** /webrobot/api/auth/organizations/{id}/unassign-user | 
*DefaultApi* | [**update**](docs/Api/DefaultApi.md#update) | **PUT** /webrobot/api/blog/posts/{id} | 
*DefaultApi* | [**update1**](docs/Api/DefaultApi.md#update1) | **PUT** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultApi* | [**update2**](docs/Api/DefaultApi.md#update2) | **PUT** /webrobot/api/byoc/stacks/{id} | 
*DefaultApi* | [**update3**](docs/Api/DefaultApi.md#update3) | **PUT** /webrobot/api/end-customers/{id} | 
*DefaultApi* | [**update4**](docs/Api/DefaultApi.md#update4) | **PUT** /api/strapi-tables/{table}/{id} | 
*DefaultApi* | [**update5**](docs/Api/DefaultApi.md#update5) | **PUT** /webrobot/api/strategies/{id} | 
*DefaultApi* | [**update6**](docs/Api/DefaultApi.md#update6) | **PUT** /webrobot/api/auth/users/{id} | 
*DefaultApi* | [**updateAdapter**](docs/Api/DefaultApi.md#updateadapter) | **PUT** /webrobot/api/admin/cloud-adapters/{providerKey} | 
*DefaultApi* | [**updateAgent**](docs/Api/DefaultApi.md#updateagent) | **PUT** /webrobot/api/agents/{categoryId}/{agentId} | 
*DefaultApi* | [**updateAgentPythonExtensions**](docs/Api/DefaultApi.md#updateagentpythonextensions) | **POST** /webrobot/api/python-extensions/agents/{agentId}/python-extensions | 
*DefaultApi* | [**updateAnalyticsReport**](docs/Api/DefaultApi.md#updateanalyticsreport) | **PUT** /webrobot/api/analytics/reports/{id} | 
*DefaultApi* | [**updateAssistantSettings**](docs/Api/DefaultApi.md#updateassistantsettings) | **POST** /webrobot/api/investor-relations/assistant | 
*DefaultApi* | [**updateBilling**](docs/Api/DefaultApi.md#updatebilling) | **PUT** /webrobot/api/billing-sync/organization/{id}/billing | 
*DefaultApi* | [**updateBillingPlan**](docs/Api/DefaultApi.md#updatebillingplan) | **PUT** /webrobot/api/billing/plans/{id} | 
*DefaultApi* | [**updateByocSoftPreferences**](docs/Api/DefaultApi.md#updatebyocsoftpreferences) | **PUT** /webrobot/api/auth/organizations/{id}/byoc-soft | 
*DefaultApi* | [**updateCategory**](docs/Api/DefaultApi.md#updatecategory) | **PUT** /webrobot/api/categories/id/{categoryId} | 
*DefaultApi* | [**updateCloudCredential**](docs/Api/DefaultApi.md#updatecloudcredential) | **PUT** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultApi* | [**updateDataset**](docs/Api/DefaultApi.md#updatedataset) | **PUT** /webrobot/api/datasets/{datasetId} | 
*DefaultApi* | [**updateInstallation**](docs/Api/DefaultApi.md#updateinstallation) | **PUT** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultApi* | [**updateJob**](docs/Api/DefaultApi.md#updatejob) | **PUT** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultApi* | [**updateJobById**](docs/Api/DefaultApi.md#updatejobbyid) | **PUT** /webrobot/api/jobs/{jobId} | 
*DefaultApi* | [**updateMcpServer**](docs/Api/DefaultApi.md#updatemcpserver) | **PUT** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultApi* | [**updateMember**](docs/Api/DefaultApi.md#updatemember) | **POST** /webrobot/api/investor-relations/members/{id} | 
*DefaultApi* | [**updateOrganization**](docs/Api/DefaultApi.md#updateorganization) | **PUT** /webrobot/api/auth/organizations/{id} | 
*DefaultApi* | [**updateOrganizationBranding**](docs/Api/DefaultApi.md#updateorganizationbranding) | **PUT** /webrobot/api/auth/organizations/{id}/branding | 
*DefaultApi* | [**updateOrganizationPricing**](docs/Api/DefaultApi.md#updateorganizationpricing) | **PUT** /webrobot/api/auth/organizations/{id}/pricing | 
*DefaultApi* | [**updateProfile**](docs/Api/DefaultApi.md#updateprofile) | **PUT** /webrobot/api/agentic/profiles/{id} | 
*DefaultApi* | [**updateProject**](docs/Api/DefaultApi.md#updateproject) | **PUT** /webrobot/api/projects/id/{projectId} | 
*DefaultApi* | [**updatePythonExtension**](docs/Api/DefaultApi.md#updatepythonextension) | **PUT** /webrobot/api/python-extensions/python-extensions/{extensionId} | 
*DefaultApi* | [**updateRound**](docs/Api/DefaultApi.md#updateround) | **PUT** /webrobot/api/investor-onboarding/rounds/{id} | 
*DefaultApi* | [**updateSocialAutomation**](docs/Api/DefaultApi.md#updatesocialautomation) | **PATCH** /webrobot/api/social/automations/{id} | 
*DefaultApi* | [**updateSocialChatbot**](docs/Api/DefaultApi.md#updatesocialchatbot) | **PATCH** /webrobot/api/social/chatbots/{id} | 
*DefaultApi* | [**updateSocialConnection**](docs/Api/DefaultApi.md#updatesocialconnection) | **PATCH** /webrobot/api/social/connections/{id} | 
*DefaultApi* | [**updateSocialInteraction**](docs/Api/DefaultApi.md#updatesocialinteraction) | **PATCH** /webrobot/api/social/interactions/{id} | 
*DefaultApi* | [**updateSocialPost**](docs/Api/DefaultApi.md#updatesocialpost) | **PATCH** /webrobot/api/social/posts/{id} | 
*DefaultApi* | [**updateTask**](docs/Api/DefaultApi.md#updatetask) | **PUT** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultApi* | [**updateUserInvite**](docs/Api/DefaultApi.md#updateuserinvite) | **PUT** /webrobot/api/auth/user-invites/{id} | 
*DefaultApi* | [**updateVersion**](docs/Api/DefaultApi.md#updateversion) | **PUT** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultApi* | [**upload**](docs/Api/DefaultApi.md#upload) | **POST** /webrobot/api/blog/media | 
*DefaultApi* | [**uploadCsv**](docs/Api/DefaultApi.md#uploadcsv) | **POST** /webrobot/api/ean-image-sourcing/{country}/upload | 
*DefaultApi* | [**uploadDataset**](docs/Api/DefaultApi.md#uploaddataset) | **POST** /webrobot/api/demo/upload-dataset/{pipeline-name} | 
*DefaultApi* | [**uploadDataset1**](docs/Api/DefaultApi.md#uploaddataset1) | **POST** /webrobot/api/tenant/upload-dataset/{pipeline-name} | 
*DefaultApi* | [**uploadDataset2**](docs/Api/DefaultApi.md#uploaddataset2) | **POST** /webrobot/api/ai-providers/providers/{provider}/datasets | 
*DefaultApi* | [**uploadDatasetFile**](docs/Api/DefaultApi.md#uploaddatasetfile) | **POST** /webrobot/api/datasets/upload | 
*DefaultApi* | [**uploadDatasetJson**](docs/Api/DefaultApi.md#uploaddatasetjson) | **POST** /webrobot/api/datasets/upload-json | 
*DefaultApi* | [**uploadFile**](docs/Api/DefaultApi.md#uploadfile) | **POST** /webrobot/api/package/upload | 
*DefaultApi* | [**uploadLogo**](docs/Api/DefaultApi.md#uploadlogo) | **POST** /webrobot/api/auth/organizations/{id}/logo | 
*DefaultApi* | [**uploadPlugin**](docs/Api/DefaultApi.md#uploadplugin) | **POST** /webrobot/api/admin/plugins/upload | 
*DefaultApi* | [**upsert**](docs/Api/DefaultApi.md#upsert) | **POST** /webrobot/api/catalog/templates | 
*DefaultApi* | [**upsert1**](docs/Api/DefaultApi.md#upsert1) | **POST** /webrobot/api/catalog/sources | 
*DefaultApi* | [**upsert2**](docs/Api/DefaultApi.md#upsert2) | **PUT** /webrobot/api/vertical-catalog/admin/{slug} | 
*DefaultApi* | [**usage**](docs/Api/DefaultApi.md#usage) | **GET** /webrobot/api/credits/usage | 
*DefaultApi* | [**usage1**](docs/Api/DefaultApi.md#usage1) | **GET** /webrobot/api/llm-gateway/usage | 
*DefaultApi* | [**usage2**](docs/Api/DefaultApi.md#usage2) | **POST** /webrobot/api/vertical-apps/runtime/usage | 
*DefaultApi* | [**validate**](docs/Api/DefaultApi.md#validate) | **POST** /webrobot/api/manifest/validate | 
*DefaultApi* | [**validateHetznerToken**](docs/Api/DefaultApi.md#validatehetznertoken) | **POST** /webrobot/api/demo/agentic/byoc/validate-hetzner-token | 
*DefaultApi* | [**validatePythonExtension**](docs/Api/DefaultApi.md#validatepythonextension) | **POST** /webrobot/api/python-extensions/validate | 
*DefaultApi* | [**validatePythonTransform**](docs/Api/DefaultApi.md#validatepythontransform) | **POST** /webrobot/api/demo/wizard/validate-python-transform | 
*DefaultApi* | [**validatePythonTransform1**](docs/Api/DefaultApi.md#validatepythontransform1) | **POST** /webrobot/api/tenant/wizard/validate-python-transform | 
*DefaultApi* | [**vmSizes**](docs/Api/DefaultApi.md#vmsizes) | **GET** /webrobot/api/credits/vm-sizes | 
*DefaultApi* | [**waitForExecution**](docs/Api/DefaultApi.md#waitforexecution) | **GET** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/wait | 
*DefaultApi* | [**webSearch**](docs/Api/DefaultApi.md#websearch) | **GET** /webrobot/api/demo/search | 
*DefaultApi* | [**webSearch1**](docs/Api/DefaultApi.md#websearch1) | **GET** /webrobot/api/tenant/search | 
*DefaultApi* | [**withdraw**](docs/Api/DefaultApi.md#withdraw) | **POST** /webrobot/api/investor-onboarding/investors/{id}/withdraw | 
*DefaultApi* | [**withdrawByocTrial**](docs/Api/DefaultApi.md#withdrawbyoctrial) | **POST** /webrobot/api/billing/byoc-trial/offers/{id}/withdraw | 
*DefaultApi* | [**wizardConsolidateSelectors**](docs/Api/DefaultApi.md#wizardconsolidateselectors) | **POST** /webrobot/api/demo/wizard/consolidate-selectors | 
*DefaultApi* | [**wizardConsolidateSelectors1**](docs/Api/DefaultApi.md#wizardconsolidateselectors1) | **POST** /webrobot/api/tenant/wizard/consolidate-selectors | 
*DefaultApi* | [**wizardIframeProxy**](docs/Api/DefaultApi.md#wizardiframeproxy) | **GET** /webrobot/api/demo/wizard/iframe/{sessionId}/{path} | 
*DefaultApi* | [**wizardIframeProxy1**](docs/Api/DefaultApi.md#wizardiframeproxy1) | **GET** /webrobot/api/tenant/wizard/iframe/{sessionId}/{path} | 
*DefaultApi* | [**wizardInferActions**](docs/Api/DefaultApi.md#wizardinferactions) | **POST** /webrobot/api/demo/wizard/infer-actions | 
*DefaultApi* | [**wizardInferActions1**](docs/Api/DefaultApi.md#wizardinferactions1) | **POST** /webrobot/api/tenant/wizard/infer-actions | 
*DefaultApi* | [**wizardInferBodySelector**](docs/Api/DefaultApi.md#wizardinferbodyselector) | **POST** /webrobot/api/demo/wizard/infer-body-selector | 
*DefaultApi* | [**wizardInferBodySelector1**](docs/Api/DefaultApi.md#wizardinferbodyselector1) | **POST** /webrobot/api/tenant/wizard/infer-body-selector | 
*DefaultApi* | [**wizardInferFields**](docs/Api/DefaultApi.md#wizardinferfields) | **POST** /webrobot/api/demo/wizard/infer-fields | 
*DefaultApi* | [**wizardInferFields1**](docs/Api/DefaultApi.md#wizardinferfields1) | **POST** /webrobot/api/tenant/wizard/infer-fields | 
*DefaultApi* | [**wizardInferOddsStructure**](docs/Api/DefaultApi.md#wizardinferoddsstructure) | **POST** /webrobot/api/demo/wizard/infer-odds-structure | 
*DefaultApi* | [**wizardInferOddsStructure1**](docs/Api/DefaultApi.md#wizardinferoddsstructure1) | **POST** /webrobot/api/tenant/wizard/infer-odds-structure | 
*DefaultApi* | [**wizardInferSegment**](docs/Api/DefaultApi.md#wizardinfersegment) | **POST** /webrobot/api/demo/wizard/infer-segment | 
*DefaultApi* | [**wizardInferSegment1**](docs/Api/DefaultApi.md#wizardinfersegment1) | **POST** /webrobot/api/tenant/wizard/infer-segment | 
*DefaultApi* | [**wizardInferSelector**](docs/Api/DefaultApi.md#wizardinferselector) | **POST** /webrobot/api/demo/wizard/infer-selector | 
*DefaultApi* | [**wizardInferSelector1**](docs/Api/DefaultApi.md#wizardinferselector1) | **POST** /webrobot/api/tenant/wizard/infer-selector | 
*DefaultApi* | [**wizardProxy**](docs/Api/DefaultApi.md#wizardproxy) | **GET** /webrobot/api/demo/wizard/proxy | 
*DefaultApi* | [**wizardProxy1**](docs/Api/DefaultApi.md#wizardproxy1) | **GET** /webrobot/api/tenant/wizard/proxy | 
*DefaultApi* | [**wizardRelaxSelectors**](docs/Api/DefaultApi.md#wizardrelaxselectors) | **POST** /webrobot/api/demo/wizard/relax-selectors | 
*DefaultApi* | [**wizardRelaxSelectors1**](docs/Api/DefaultApi.md#wizardrelaxselectors1) | **POST** /webrobot/api/tenant/wizard/relax-selectors | 
*DefaultApi* | [**wizardSuggestFieldNames**](docs/Api/DefaultApi.md#wizardsuggestfieldnames) | **POST** /webrobot/api/demo/wizard/suggest-field-names | 
*DefaultApi* | [**wizardSuggestFieldNames1**](docs/Api/DefaultApi.md#wizardsuggestfieldnames1) | **POST** /webrobot/api/tenant/wizard/suggest-field-names | 
*DefaultApi* | [**wizardValidate**](docs/Api/DefaultApi.md#wizardvalidate) | **POST** /webrobot/api/demo/wizard/validate | 
*DefaultApi* | [**wizardValidate1**](docs/Api/DefaultApi.md#wizardvalidate1) | **POST** /webrobot/api/tenant/wizard/validate | 

## Models

- [ActionPayload](docs/Model/ActionPayload.md)
- [AdminRequest](docs/Model/AdminRequest.md)
- [AgentDto](docs/Model/AgentDto.md)
- [AgentProfileDraftRequest](docs/Model/AgentProfileDraftRequest.md)
- [AgenticMcpServer](docs/Model/AgenticMcpServer.md)
- [AgenticProfile](docs/Model/AgenticProfile.md)
- [AgenticScheduleRequest](docs/Model/AgenticScheduleRequest.md)
- [AskPayload](docs/Model/AskPayload.md)
- [BlogPost](docs/Model/BlogPost.md)
- [BugReport](docs/Model/BugReport.md)
- [ByocHardCluster](docs/Model/ByocHardCluster.md)
- [ByocStack](docs/Model/ByocStack.md)
- [ChatAnswerRequest](docs/Model/ChatAnswerRequest.md)
- [ChatHostPayload](docs/Model/ChatHostPayload.md)
- [CloneRequest](docs/Model/CloneRequest.md)
- [CloudCredential](docs/Model/CloudCredential.md)
- [CompletionPayload](docs/Model/CompletionPayload.md)
- [CopyToOrganizationsDto](docs/Model/CopyToOrganizationsDto.md)
- [CreateDatasetPayload](docs/Model/CreateDatasetPayload.md)
- [CreatePayload](docs/Model/CreatePayload.md)
- [CronJobRequest](docs/Model/CronJobRequest.md)
- [DatasetDto](docs/Model/DatasetDto.md)
- [DatasetUploadRequest](docs/Model/DatasetUploadRequest.md)
- [DraftRequest](docs/Model/DraftRequest.md)
- [EsIndexRequest](docs/Model/EsIndexRequest.md)
- [EtlLibraryVersionApiDto](docs/Model/EtlLibraryVersionApiDto.md)
- [ExportOptionsDto](docs/Model/ExportOptionsDto.md)
- [FetchPayload](docs/Model/FetchPayload.md)
- [GeneratePipelinePayload](docs/Model/GeneratePipelinePayload.md)
- [HfPublishRequest](docs/Model/HfPublishRequest.md)
- [ImportOptionsDto](docs/Model/ImportOptionsDto.md)
- [IndexRequest](docs/Model/IndexRequest.md)
- [InferPayload](docs/Model/InferPayload.md)
- [InstallPayload](docs/Model/InstallPayload.md)
- [JobCategoryDto](docs/Model/JobCategoryDto.md)
- [JobCompletionWebhookPayload](docs/Model/JobCompletionWebhookPayload.md)
- [JobDto](docs/Model/JobDto.md)
- [JobProjectDto](docs/Model/JobProjectDto.md)
- [PipelineDraftRequest](docs/Model/PipelineDraftRequest.md)
- [PluginInstallation](docs/Model/PluginInstallation.md)
- [PrestoQueryRequest](docs/Model/PrestoQueryRequest.md)
- [ProjectScheduleRequest](docs/Model/ProjectScheduleRequest.md)
- [PublishPayload](docs/Model/PublishPayload.md)
- [QueryPayload](docs/Model/QueryPayload.md)
- [Report](docs/Model/Report.md)
- [RescheduleEventsPayload](docs/Model/RescheduleEventsPayload.md)
- [RichiestaRuntime](docs/Model/RichiestaRuntime.md)
- [SaveGeneratedPipelinePayload](docs/Model/SaveGeneratedPipelinePayload.md)
- [SelectionRequest](docs/Model/SelectionRequest.md)
- [SendPayload](docs/Model/SendPayload.md)
- [StartPayload](docs/Model/StartPayload.md)
- [Strategy](docs/Model/Strategy.md)
- [TaskDto](docs/Model/TaskDto.md)
- [TenantApplyVariablesRequest](docs/Model/TenantApplyVariablesRequest.md)
- [TenantAwaitResolutionRequest](docs/Model/TenantAwaitResolutionRequest.md)
- [TenantCmfOpenRequest](docs/Model/TenantCmfOpenRequest.md)
- [TenantCmfStepRequest](docs/Model/TenantCmfStepRequest.md)
- [TenantCreateDatasetRequest](docs/Model/TenantCreateDatasetRequest.md)
- [TenantGeneratePythonTransformRequest](docs/Model/TenantGeneratePythonTransformRequest.md)
- [TenantInferActionsRequest](docs/Model/TenantInferActionsRequest.md)
- [TenantInferBodySelectorRequest](docs/Model/TenantInferBodySelectorRequest.md)
- [TenantInferFieldsRequest](docs/Model/TenantInferFieldsRequest.md)
- [TenantInferOddsStructureRequest](docs/Model/TenantInferOddsStructureRequest.md)
- [TenantInferSegmentRequest](docs/Model/TenantInferSegmentRequest.md)
- [TenantInferSelectorRequest](docs/Model/TenantInferSelectorRequest.md)
- [TenantInferVariablesRequest](docs/Model/TenantInferVariablesRequest.md)
- [TenantPythonTransformCodeRequest](docs/Model/TenantPythonTransformCodeRequest.md)
- [TenantRagQueryRequest](docs/Model/TenantRagQueryRequest.md)
- [TenantRegisterRemoteRequest](docs/Model/TenantRegisterRemoteRequest.md)
- [TenantSelectorListRequest](docs/Model/TenantSelectorListRequest.md)
- [TenantSuggestFieldNamesRequest](docs/Model/TenantSuggestFieldNamesRequest.md)
- [TenantSuggestRequest](docs/Model/TenantSuggestRequest.md)
- [TenantValidateRequest](docs/Model/TenantValidateRequest.md)
- [TrainingRequestBean](docs/Model/TrainingRequestBean.md)
- [TransferPayload](docs/Model/TransferPayload.md)
- [TriagePayload](docs/Model/TriagePayload.md)
- [TriggerCreateRequest](docs/Model/TriggerCreateRequest.md)
- [UsagePayload](docs/Model/UsagePayload.md)
- [UserGrantRequest](docs/Model/UserGrantRequest.md)
- [VisibilityRequest](docs/Model/VisibilityRequest.md)

## Authorization

Authentication schemes defined for the API:
### ApiKey

- **Type**: API key
- **API key parameter name**: X-API-Key
- **Location**: HTTP header


### Session

- **Type**: Bearer authentication
