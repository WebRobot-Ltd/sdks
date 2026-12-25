# WebRobot SDK for Go

The official client for the [WebRobot](https://www.webrobot.eu) API.

## Install

```bash
go get github.com/WebRobot-Ltd/sdks/go-sdk@master
```

## Your API key

Create it in the [WebRobot console](https://www.webrobot.eu), under **API keys**. It is written as `key_id:secret`.
Keep it out of your code: the examples read it from the `WEBROBOT_API_KEY` environment variable.

## First call

```go
package main

import (
	"context"
	"fmt"
	"os"

	webrobot "github.com/WebRobot-Ltd/sdks/go-sdk"
)

func main() {
	client := webrobot.NewAPIClient(webrobot.NewConfiguration())
	ctx := context.WithValue(context.Background(), webrobot.ContextAPIKeys,
		map[string]webrobot.APIKey{"ApiKey": {Key: os.Getenv("WEBROBOT_API_KEY")}})

	projects, _, err := client.DefaultAPI.GetAllProjects(ctx).Execute()
	fmt.Println(projects, err)
}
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
*DefaultAPI* | [**AcceptInvite**](docs/DefaultAPI.md#acceptinvite) | **Post** /webrobot/api/auth/user-invites/accept/{token} | 
*DefaultAPI* | [**AccessRequests**](docs/DefaultAPI.md#accessrequests) | **Get** /webrobot/api/investor-relations/access-requests | 
*DefaultAPI* | [**Accoda**](docs/DefaultAPI.md#accoda) | **Post** /webrobot/api/trading/backtests | 
*DefaultAPI* | [**Action**](docs/DefaultAPI.md#action) | **Post** /webrobot/api/agentic/marketplace/listings/{id}/{action} | 
*DefaultAPI* | [**AddClass**](docs/DefaultAPI.md#addclass) | **Post** /webrobot/api/cap-table/classes | 
*DefaultAPI* | [**AddEvent**](docs/DefaultAPI.md#addevent) | **Post** /webrobot/api/cap-table/events | 
*DefaultAPI* | [**AddHolder**](docs/DefaultAPI.md#addholder) | **Post** /webrobot/api/cap-table/holders | 
*DefaultAPI* | [**AddInvestor**](docs/DefaultAPI.md#addinvestor) | **Post** /webrobot/api/investor-onboarding/investors | 
*DefaultAPI* | [**AddJobToProject**](docs/DefaultAPI.md#addjobtoproject) | **Post** /webrobot/api/projects/id/{projectId}/jobs | 
*DefaultAPI* | [**AddMember**](docs/DefaultAPI.md#addmember) | **Post** /webrobot/api/investor-relations/members | 
*DefaultAPI* | [**AddSocialMedia**](docs/DefaultAPI.md#addsocialmedia) | **Post** /webrobot/api/social/media | 
*DefaultAPI* | [**AddThreadMembers**](docs/DefaultAPI.md#addthreadmembers) | **Post** /webrobot/api/investor-relations/threads/{id}/members | 
*DefaultAPI* | [**AdminList**](docs/DefaultAPI.md#adminlist) | **Get** /webrobot/api/vertical-catalog/admin | 
*DefaultAPI* | [**AgentProfileDraftDelete**](docs/DefaultAPI.md#agentprofiledraftdelete) | **Delete** /webrobot/api/agentic/profile-draft | 
*DefaultAPI* | [**AgentProfileDraftGet**](docs/DefaultAPI.md#agentprofiledraftget) | **Get** /webrobot/api/agentic/profile-draft | 
*DefaultAPI* | [**AgentProfileDraftPut**](docs/DefaultAPI.md#agentprofiledraftput) | **Put** /webrobot/api/agentic/profile-draft | 
*DefaultAPI* | [**Analyze**](docs/DefaultAPI.md#analyze) | **Post** /webrobot/api/sentiment/analyze | 
*DefaultAPI* | [**Answer**](docs/DefaultAPI.md#answer) | **Post** /webrobot/api/hpc/sessions/{credentialId}/answer | 
*DefaultAPI* | [**AnswerByChat**](docs/DefaultAPI.md#answerbychat) | **Post** /webrobot/api/hitl/answer-by-chat | 
*DefaultAPI* | [**AnswerForm**](docs/DefaultAPI.md#answerform) | **Get** /webrobot/api/demo/hitl/{id}/answer | 
*DefaultAPI* | [**AppUserTrial**](docs/DefaultAPI.md#appusertrial) | **Get** /webrobot/api/billing/byoc-trial/app-user | 
*DefaultAPI* | [**AppendAuditEvent**](docs/DefaultAPI.md#appendauditevent) | **Post** /webrobot/api/billing/plans/audit-events | 
*DefaultAPI* | [**Apply**](docs/DefaultAPI.md#apply) | **Post** /webrobot/api/manifest/apply | 
*DefaultAPI* | [**ApplyMigrations**](docs/DefaultAPI.md#applymigrations) | **Post** /webrobot/api/admin/bundles/{id}/apply-migrations | 
*DefaultAPI* | [**ApplyVariables**](docs/DefaultAPI.md#applyvariables) | **Post** /webrobot/api/demo/wizard/apply-variables | 
*DefaultAPI* | [**ApplyVariables1**](docs/DefaultAPI.md#applyvariables1) | **Post** /webrobot/api/tenant/wizard/apply-variables | 
*DefaultAPI* | [**Approve**](docs/DefaultAPI.md#approve) | **Post** /webrobot/api/oauth/authorize/approve | 
*DefaultAPI* | [**ApproveAccessRequest**](docs/DefaultAPI.md#approveaccessrequest) | **Post** /webrobot/api/investor-relations/access-requests/{id}/approve | 
*DefaultAPI* | [**ApproveBundle**](docs/DefaultAPI.md#approvebundle) | **Post** /webrobot/api/admin/bundles/{id}/approve | 
*DefaultAPI* | [**ApproveRefundRequest**](docs/DefaultAPI.md#approverefundrequest) | **Post** /webrobot/api/refunds/{id}/approve | 
*DefaultAPI* | [**ApproveSocialPost**](docs/DefaultAPI.md#approvesocialpost) | **Post** /webrobot/api/social/posts/{id}/approve | 
*DefaultAPI* | [**Archive**](docs/DefaultAPI.md#archive) | **Post** /webrobot/api/investor-relations/threads/{id}/archive | 
*DefaultAPI* | [**ArchiveOrgMessageThread**](docs/DefaultAPI.md#archiveorgmessagethread) | **Post** /webrobot/api/org-messages/threads/{id}/archive | 
*DefaultAPI* | [**Ask**](docs/DefaultAPI.md#ask) | **Post** /webrobot/api/hitl/ask | 
*DefaultAPI* | [**Assign**](docs/DefaultAPI.md#assign) | **Post** /webrobot/api/projects/id/{projectId}/assignees | 
*DefaultAPI* | [**AssignUserToOrganization**](docs/DefaultAPI.md#assignusertoorganization) | **Post** /webrobot/api/auth/organizations/{id}/assign-user | 
*DefaultAPI* | [**Assistant**](docs/DefaultAPI.md#assistant) | **Post** /webrobot/api/public/investor-relations/assistant | 
*DefaultAPI* | [**AssistantSettings**](docs/DefaultAPI.md#assistantsettings) | **Get** /webrobot/api/investor-relations/assistant | 
*DefaultAPI* | [**AssistantStatus**](docs/DefaultAPI.md#assistantstatus) | **Post** /webrobot/api/public/investor-relations/assistant-status | 
*DefaultAPI* | [**Avvia**](docs/DefaultAPI.md#avvia) | **Post** /webrobot/api/trading/bots | 
*DefaultAPI* | [**AwaitAnswer**](docs/DefaultAPI.md#awaitanswer) | **Post** /webrobot/api/hitl/{id}/await | 
*DefaultAPI* | [**Balance**](docs/DefaultAPI.md#balance) | **Get** /webrobot/api/credits/balance | 
*DefaultAPI* | [**Bootstrap**](docs/DefaultAPI.md#bootstrap) | **Post** /webrobot/api/sentiment/bootstrap | 
*DefaultAPI* | [**BootstrapForOrganization**](docs/DefaultAPI.md#bootstrapfororganization) | **Post** /webrobot/api/ean-image-sourcing/bootstrap/organization/{organizationId} | 
*DefaultAPI* | [**ByPath**](docs/DefaultAPI.md#bypath) | **Get** /webrobot/api/public/blog/{site}/resolve | 
*DefaultAPI* | [**BySlug**](docs/DefaultAPI.md#byslug) | **Get** /webrobot/api/public/blog/{site}/posts/{slug} | 
*DefaultAPI* | [**CallMcpTool**](docs/DefaultAPI.md#callmcptool) | **Post** /webrobot/api/agentic/mcp-servers/{id}/call | 
*DefaultAPI* | [**CallSelect**](docs/DefaultAPI.md#callselect) | **Put** /webrobot/api/vertical-catalog/selection | 
*DefaultAPI* | [**CamoufoxAdmission**](docs/DefaultAPI.md#camoufoxadmission) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/camoufox-admission | 
*DefaultAPI* | [**Cancel**](docs/DefaultAPI.md#cancel) | **Delete** /webrobot/api/agentic/{eid} | 
*DefaultAPI* | [**Cancel1**](docs/DefaultAPI.md#cancel1) | **Post** /webrobot/api/fine-tuning/{id}/cancel | 
*DefaultAPI* | [**Cancel2**](docs/DefaultAPI.md#cancel2) | **Post** /webrobot/api/cap-table/certificates/{id}/cancel | 
*DefaultAPI* | [**CancelExecution**](docs/DefaultAPI.md#cancelexecution) | **Delete** /webrobot/api/demo/executions/{executionId} | 
*DefaultAPI* | [**CancelExecution1**](docs/DefaultAPI.md#cancelexecution1) | **Delete** /webrobot/api/tenant/executions/{executionId} | 
*DefaultAPI* | [**CancelExecution2**](docs/DefaultAPI.md#cancelexecution2) | **Delete** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId} | 
*DefaultAPI* | [**CancelSocialPost**](docs/DefaultAPI.md#cancelsocialpost) | **Post** /webrobot/api/social/posts/{id}/cancel | 
*DefaultAPI* | [**CancelTraining**](docs/DefaultAPI.md#canceltraining) | **Delete** /webrobot/api/ai-providers/providers/{provider}/training/{jobId} | 
*DefaultAPI* | [**Catalog**](docs/DefaultAPI.md#catalog) | **Get** /webrobot/api/crawlability/catalog | 
*DefaultAPI* | [**CatalogStages**](docs/DefaultAPI.md#catalogstages) | **Get** /webrobot/api/tenant/catalog/stages | 
*DefaultAPI* | [**ChatAllowance**](docs/DefaultAPI.md#chatallowance) | **Get** /webrobot/api/credits/chat-allowance | 
*DefaultAPI* | [**ChatCompletions**](docs/DefaultAPI.md#chatcompletions) | **Post** /webrobot/api/llm-broker/v1/chat/completions | 
*DefaultAPI* | [**ChatHost**](docs/DefaultAPI.md#chathost) | **Post** /webrobot/api/vertical-apps/runtime/chat-host | 
*DefaultAPI* | [**ChatSessionDelete**](docs/DefaultAPI.md#chatsessiondelete) | **Delete** /webrobot/api/demo/chat-session | 
*DefaultAPI* | [**ChatSessionDelete1**](docs/DefaultAPI.md#chatsessiondelete1) | **Delete** /webrobot/api/tenant/chat-session | 
*DefaultAPI* | [**ChatSessionGet**](docs/DefaultAPI.md#chatsessionget) | **Get** /webrobot/api/demo/chat-session | 
*DefaultAPI* | [**ChatSessionGet1**](docs/DefaultAPI.md#chatsessionget1) | **Get** /webrobot/api/tenant/chat-session | 
*DefaultAPI* | [**ChatSessionPut**](docs/DefaultAPI.md#chatsessionput) | **Post** /webrobot/api/demo/chat-session | 
*DefaultAPI* | [**ChatSessionPut1**](docs/DefaultAPI.md#chatsessionput1) | **Post** /webrobot/api/tenant/chat-session | 
*DefaultAPI* | [**ChatUsage**](docs/DefaultAPI.md#chatusage) | **Post** /webrobot/api/credits/chat-usage | 
*DefaultAPI* | [**Check**](docs/DefaultAPI.md#check) | **Post** /webrobot/api/oauth/authorize/check | 
*DefaultAPI* | [**Checkout**](docs/DefaultAPI.md#checkout) | **Post** /webrobot/api/credits/checkout | 
*DefaultAPI* | [**CheckoutByocTrial**](docs/DefaultAPI.md#checkoutbyoctrial) | **Post** /webrobot/api/billing/byoc-trial/checkout | 
*DefaultAPI* | [**ClaimEvent**](docs/DefaultAPI.md#claimevent) | **Post** /webrobot/api/billing-sync/events/{eventId}/claim | 
*DefaultAPI* | [**Classes**](docs/DefaultAPI.md#classes) | **Get** /webrobot/api/cap-table/classes | 
*DefaultAPI* | [**CleanupFinishedJobs**](docs/DefaultAPI.md#cleanupfinishedjobs) | **Post** /webrobot/api/agentic/admin/finished-jobs/cleanup | 
*DefaultAPI* | [**CleanupStaleByocSecrets**](docs/DefaultAPI.md#cleanupstalebyocsecrets) | **Post** /webrobot/api/demo/agentic/byoc/cleanup-stale-secrets | 
*DefaultAPI* | [**CloneListing**](docs/DefaultAPI.md#clonelisting) | **Post** /webrobot/api/agentic/marketplace/listings/{id}/clone | 
*DefaultAPI* | [**CmfAwaitResolution**](docs/DefaultAPI.md#cmfawaitresolution) | **Post** /webrobot/api/demo/wizard/cmf/{sessionId}/await-resolution | 
*DefaultAPI* | [**CmfAwaitResolution1**](docs/DefaultAPI.md#cmfawaitresolution1) | **Post** /webrobot/api/tenant/wizard/cmf/{sessionId}/await-resolution | 
*DefaultAPI* | [**CmfClose**](docs/DefaultAPI.md#cmfclose) | **Delete** /webrobot/api/demo/wizard/cmf/{sessionId} | 
*DefaultAPI* | [**CmfClose1**](docs/DefaultAPI.md#cmfclose1) | **Delete** /webrobot/api/tenant/wizard/cmf/{sessionId} | 
*DefaultAPI* | [**CmfOpen**](docs/DefaultAPI.md#cmfopen) | **Post** /webrobot/api/demo/wizard/cmf/open | 
*DefaultAPI* | [**CmfOpen1**](docs/DefaultAPI.md#cmfopen1) | **Post** /webrobot/api/tenant/wizard/cmf/open | 
*DefaultAPI* | [**CmfResume**](docs/DefaultAPI.md#cmfresume) | **Post** /webrobot/api/demo/wizard/cmf/{sessionId}/resume | 
*DefaultAPI* | [**CmfResume1**](docs/DefaultAPI.md#cmfresume1) | **Post** /webrobot/api/tenant/wizard/cmf/{sessionId}/resume | 
*DefaultAPI* | [**CmfStatus**](docs/DefaultAPI.md#cmfstatus) | **Get** /webrobot/api/demo/wizard/cmf/{sessionId}/status | 
*DefaultAPI* | [**CmfStatus1**](docs/DefaultAPI.md#cmfstatus1) | **Get** /webrobot/api/tenant/wizard/cmf/{sessionId}/status | 
*DefaultAPI* | [**CmfStep**](docs/DefaultAPI.md#cmfstep) | **Post** /webrobot/api/demo/wizard/cmf/step | 
*DefaultAPI* | [**CmfStep1**](docs/DefaultAPI.md#cmfstep1) | **Post** /webrobot/api/tenant/wizard/cmf/step | 
*DefaultAPI* | [**Compare**](docs/DefaultAPI.md#compare) | **Get** /webrobot/api/sentiment/compare | 
*DefaultAPI* | [**CompleteOnboarding**](docs/DefaultAPI.md#completeonboarding) | **Post** /webrobot/api/auth/onboarding/complete | 
*DefaultAPI* | [**CompleteSocialMedia**](docs/DefaultAPI.md#completesocialmedia) | **Post** /webrobot/api/social/media/{id}/complete | 
*DefaultAPI* | [**Completion**](docs/DefaultAPI.md#completion) | **Post** /webrobot/api/agentic/{eid}/completion | 
*DefaultAPI* | [**Confirm**](docs/DefaultAPI.md#confirm) | **Post** /webrobot/api/cap-table/events/{id}/confirm | 
*DefaultAPI* | [**Confirm1**](docs/DefaultAPI.md#confirm1) | **Post** /webrobot/api/credits/confirm | 
*DefaultAPI* | [**ConfirmByocTrial**](docs/DefaultAPI.md#confirmbyoctrial) | **Post** /webrobot/api/billing/byoc-trial/confirm | 
*DefaultAPI* | [**Connect**](docs/DefaultAPI.md#connect) | **Post** /webrobot/api/hpc/sessions/{credentialId}/connect | 
*DefaultAPI* | [**Connections**](docs/DefaultAPI.md#connections) | **Get** /webrobot/api/oauth/connections | 
*DefaultAPI* | [**Cooccurrence**](docs/DefaultAPI.md#cooccurrence) | **Get** /webrobot/api/sentiment/cooccurrence | 
*DefaultAPI* | [**CopyAgent**](docs/DefaultAPI.md#copyagent) | **Post** /webrobot/api/agents/{agentId}/copy | 
*DefaultAPI* | [**Counts**](docs/DefaultAPI.md#counts) | **Get** /webrobot/api/admin/stats/counts | 
*DefaultAPI* | [**Create**](docs/DefaultAPI.md#create) | **Post** /webrobot/api/blog/posts | 
*DefaultAPI* | [**Create1**](docs/DefaultAPI.md#create1) | **Post** /webrobot/api/byoc/hard-clusters | 
*DefaultAPI* | [**Create2**](docs/DefaultAPI.md#create2) | **Post** /webrobot/api/byoc/stacks | 
*DefaultAPI* | [**Create3**](docs/DefaultAPI.md#create3) | **Post** /webrobot/api/end-customers | 
*DefaultAPI* | [**Create4**](docs/DefaultAPI.md#create4) | **Post** /webrobot/api/data/{collection} | 
*DefaultAPI* | [**Create5**](docs/DefaultAPI.md#create5) | **Post** /webrobot/api/strategies | 
*DefaultAPI* | [**Create6**](docs/DefaultAPI.md#create6) | **Post** /webrobot/api/tenant-chat | 
*DefaultAPI* | [**Create7**](docs/DefaultAPI.md#create7) | **Post** /webrobot/api/auth/users | 
*DefaultAPI* | [**CreateAccessRequest**](docs/DefaultAPI.md#createaccessrequest) | **Post** /webrobot/api/auth/access-requests | 
*DefaultAPI* | [**CreateAgent**](docs/DefaultAPI.md#createagent) | **Post** /webrobot/api/agents | 
*DefaultAPI* | [**CreateAnalyticsReport**](docs/DefaultAPI.md#createanalyticsreport) | **Post** /webrobot/api/analytics/reports | 
*DefaultAPI* | [**CreateApiKey**](docs/DefaultAPI.md#createapikey) | **Post** /webrobot/api/auth/api-keys | 
*DefaultAPI* | [**CreateBillingPlan**](docs/DefaultAPI.md#createbillingplan) | **Post** /webrobot/api/billing/plans | 
*DefaultAPI* | [**CreateCategory**](docs/DefaultAPI.md#createcategory) | **Post** /webrobot/api/categories | 
*DefaultAPI* | [**CreateCloudCredential**](docs/DefaultAPI.md#createcloudcredential) | **Post** /webrobot/api/cloud-credentials | 
*DefaultAPI* | [**CreateCronJob**](docs/DefaultAPI.md#createcronjob) | **Post** /webrobot/cloud/scheduler/cronjobs | 
*DefaultAPI* | [**CreateCustomPlan**](docs/DefaultAPI.md#createcustomplan) | **Post** /webrobot/api/billing/custom-plan | 
*DefaultAPI* | [**CreateDataset**](docs/DefaultAPI.md#createdataset) | **Post** /webrobot/api/demo/create-dataset | 
*DefaultAPI* | [**CreateDataset1**](docs/DefaultAPI.md#createdataset1) | **Post** /webrobot/api/tenant/create-dataset | 
*DefaultAPI* | [**CreateDataset2**](docs/DefaultAPI.md#createdataset2) | **Post** /webrobot/api/datasets | 
*DefaultAPI* | [**CreateMcpServer**](docs/DefaultAPI.md#createmcpserver) | **Post** /webrobot/api/agentic/mcp-servers | 
*DefaultAPI* | [**CreateOrUpdateVersion**](docs/DefaultAPI.md#createorupdateversion) | **Post** /webrobot/api/admin/etl-library-versions | 
*DefaultAPI* | [**CreateOrgMessageThread**](docs/DefaultAPI.md#createorgmessagethread) | **Post** /webrobot/api/org-messages/threads | 
*DefaultAPI* | [**CreateOrganization**](docs/DefaultAPI.md#createorganization) | **Post** /webrobot/api/auth/organizations | 
*DefaultAPI* | [**CreateProfile**](docs/DefaultAPI.md#createprofile) | **Post** /webrobot/api/agentic/profiles | 
*DefaultAPI* | [**CreateProject**](docs/DefaultAPI.md#createproject) | **Post** /webrobot/api/projects | 
*DefaultAPI* | [**CreateRound**](docs/DefaultAPI.md#createround) | **Post** /webrobot/api/investor-onboarding/rounds | 
*DefaultAPI* | [**CreateSocialAutomation**](docs/DefaultAPI.md#createsocialautomation) | **Post** /webrobot/api/social/automations | 
*DefaultAPI* | [**CreateSocialChatbot**](docs/DefaultAPI.md#createsocialchatbot) | **Post** /webrobot/api/social/chatbots | 
*DefaultAPI* | [**CreateSocialConnection**](docs/DefaultAPI.md#createsocialconnection) | **Post** /webrobot/api/social/connections | 
*DefaultAPI* | [**CreateSocialPost**](docs/DefaultAPI.md#createsocialpost) | **Post** /webrobot/api/social/posts | 
*DefaultAPI* | [**CreateTask**](docs/DefaultAPI.md#createtask) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks | 
*DefaultAPI* | [**CreateThread**](docs/DefaultAPI.md#createthread) | **Post** /webrobot/api/investor-relations/threads | 
*DefaultAPI* | [**CreateTrigger**](docs/DefaultAPI.md#createtrigger) | **Post** /webrobot/api/agentic/triggers | 
*DefaultAPI* | [**CreateUserInvite**](docs/DefaultAPI.md#createuserinvite) | **Post** /webrobot/api/auth/user-invites | 
*DefaultAPI* | [**Csv**](docs/DefaultAPI.md#csv) | **Get** /webrobot/api/cap-table/export.csv | 
*DefaultAPI* | [**Decommission**](docs/DefaultAPI.md#decommission) | **Post** /webrobot/api/byoc/hard-clusters/{id}/decommission | 
*DefaultAPI* | [**DecryptField**](docs/DefaultAPI.md#decryptfield) | **Post** /webrobot/api/cloud-credentials/id/{credentialId}/decrypt-field | 
*DefaultAPI* | [**Delete**](docs/DefaultAPI.md#delete) | **Delete** /webrobot/api/blog/posts/{id} | 
*DefaultAPI* | [**Delete1**](docs/DefaultAPI.md#delete1) | **Delete** /webrobot/api/cap-table/events/{id} | 
*DefaultAPI* | [**Delete2**](docs/DefaultAPI.md#delete2) | **Delete** /webrobot/api/data/{collection}/{id} | 
*DefaultAPI* | [**Delete3**](docs/DefaultAPI.md#delete3) | **Delete** /api/strapi-tables/{table}/{id} | 
*DefaultAPI* | [**Delete4**](docs/DefaultAPI.md#delete4) | **Delete** /webrobot/api/strategies/{id} | 
*DefaultAPI* | [**Delete5**](docs/DefaultAPI.md#delete5) | **Delete** /webrobot/api/tenant-chat/{tenantId} | 
*DefaultAPI* | [**Delete6**](docs/DefaultAPI.md#delete6) | **Delete** /webrobot/api/auth/users/{id} | 
*DefaultAPI* | [**Delete7**](docs/DefaultAPI.md#delete7) | **Delete** /webrobot/api/vertical-apps/{slug} | 
*DefaultAPI* | [**DeleteAgent**](docs/DefaultAPI.md#deleteagent) | **Delete** /webrobot/api/agents/{agentId} | 
*DefaultAPI* | [**DeleteAgenticSchedule**](docs/DefaultAPI.md#deleteagenticschedule) | **Delete** /webrobot/api/agentic/schedule/{name} | 
*DefaultAPI* | [**DeleteAnalyticsReport**](docs/DefaultAPI.md#deleteanalyticsreport) | **Delete** /webrobot/api/analytics/reports/{id} | 
*DefaultAPI* | [**DeleteApiKey**](docs/DefaultAPI.md#deleteapikey) | **Delete** /webrobot/api/auth/api-keys/{key_id} | 
*DefaultAPI* | [**DeleteBillingPlan**](docs/DefaultAPI.md#deletebillingplan) | **Delete** /webrobot/api/billing/plans/{id} | 
*DefaultAPI* | [**DeleteCategory**](docs/DefaultAPI.md#deletecategory) | **Delete** /webrobot/api/categories/id/{categoryId} | 
*DefaultAPI* | [**DeleteCloudCredential**](docs/DefaultAPI.md#deletecloudcredential) | **Delete** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultAPI* | [**DeleteCronJob**](docs/DefaultAPI.md#deletecronjob) | **Delete** /webrobot/cloud/scheduler/cronjobs/{name} | 
*DefaultAPI* | [**DeleteDataset**](docs/DefaultAPI.md#deletedataset) | **Delete** /webrobot/api/datasets/{datasetId} | 
*DefaultAPI* | [**DeleteInstallation**](docs/DefaultAPI.md#deleteinstallation) | **Delete** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultAPI* | [**DeleteJobById**](docs/DefaultAPI.md#deletejobbyid) | **Delete** /webrobot/api/jobs/{jobId} | 
*DefaultAPI* | [**DeleteMcpServer**](docs/DefaultAPI.md#deletemcpserver) | **Delete** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultAPI* | [**DeleteOrganization**](docs/DefaultAPI.md#deleteorganization) | **Delete** /webrobot/api/auth/organizations/{id} | 
*DefaultAPI* | [**DeleteProfile**](docs/DefaultAPI.md#deleteprofile) | **Delete** /webrobot/api/agentic/profiles/{id} | 
*DefaultAPI* | [**DeleteProject**](docs/DefaultAPI.md#deleteproject) | **Delete** /webrobot/api/projects/id/{projectId} | 
*DefaultAPI* | [**DeletePythonExtension**](docs/DefaultAPI.md#deletepythonextension) | **Delete** /webrobot/api/python-extensions/python-extensions/{extensionId} | 
*DefaultAPI* | [**DeleteSocialAutomation**](docs/DefaultAPI.md#deletesocialautomation) | **Delete** /webrobot/api/social/automations/{id} | 
*DefaultAPI* | [**DeleteSocialChatbot**](docs/DefaultAPI.md#deletesocialchatbot) | **Delete** /webrobot/api/social/chatbots/{id} | 
*DefaultAPI* | [**DeleteSocialConnection**](docs/DefaultAPI.md#deletesocialconnection) | **Delete** /webrobot/api/social/connections/{id} | 
*DefaultAPI* | [**DeleteSocialMedia**](docs/DefaultAPI.md#deletesocialmedia) | **Delete** /webrobot/api/social/media/{id} | 
*DefaultAPI* | [**DeleteSocialPost**](docs/DefaultAPI.md#deletesocialpost) | **Delete** /webrobot/api/social/posts/{id} | 
*DefaultAPI* | [**DeleteTask**](docs/DefaultAPI.md#deletetask) | **Delete** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultAPI* | [**DeleteTrigger**](docs/DefaultAPI.md#deletetrigger) | **Delete** /webrobot/api/agentic/triggers/{id} | 
*DefaultAPI* | [**DeleteUserInvite**](docs/DefaultAPI.md#deleteuserinvite) | **Delete** /webrobot/api/auth/user-invites/{id} | 
*DefaultAPI* | [**DeleteVersion**](docs/DefaultAPI.md#deleteversion) | **Delete** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultAPI* | [**Deploy**](docs/DefaultAPI.md#deploy) | **Post** /webrobot/api/byoc/stacks/deploy | 
*DefaultAPI* | [**DeploymentStatus**](docs/DefaultAPI.md#deploymentstatus) | **Get** /webrobot/api/byoc/stacks/deployments/{id}/status | 
*DefaultAPI* | [**Deployments**](docs/DefaultAPI.md#deployments) | **Get** /webrobot/api/byoc/stacks/deployments | 
*DefaultAPI* | [**Deployments1**](docs/DefaultAPI.md#deployments1) | **Get** /webrobot/api/llm-gateway/deployments | 
*DefaultAPI* | [**DeprecateBundle**](docs/DefaultAPI.md#deprecatebundle) | **Post** /webrobot/api/admin/bundles/{id}/deprecate | 
*DefaultAPI* | [**DeregisterRemote**](docs/DefaultAPI.md#deregisterremote) | **Delete** /webrobot/api/demo/wizard/register-remote/{sessionId} | 
*DefaultAPI* | [**DeregisterRemote1**](docs/DefaultAPI.md#deregisterremote1) | **Delete** /webrobot/api/tenant/wizard/register-remote/{sessionId} | 
*DefaultAPI* | [**Detail**](docs/DefaultAPI.md#detail) | **Get** /webrobot/api/agentic/marketplace/listings/{id} | 
*DefaultAPI* | [**Detail1**](docs/DefaultAPI.md#detail1) | **Get** /webrobot/api/bugs/{id} | 
*DefaultAPI* | [**DisablePlugin**](docs/DefaultAPI.md#disableplugin) | **Post** /webrobot/api/admin/plugins/{pluginId}/disable | 
*DefaultAPI* | [**DisablePlugin1**](docs/DefaultAPI.md#disableplugin1) | **Post** /webrobot/api/admin/plugin-installations/{id}/disable | 
*DefaultAPI* | [**DisablePluginForOrganization**](docs/DefaultAPI.md#disablepluginfororganization) | **Post** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations/{organizationId}/disable | 
*DefaultAPI* | [**Disconnect**](docs/DefaultAPI.md#disconnect) | **Delete** /webrobot/api/hpc/sessions/{credentialId} | 
*DefaultAPI* | [**Disconnect1**](docs/DefaultAPI.md#disconnect1) | **Delete** /webrobot/api/oauth/connections/{id} | 
*DefaultAPI* | [**DistributeSocialDrafts**](docs/DefaultAPI.md#distributesocialdrafts) | **Post** /webrobot/api/social/connections/{id}/distribute | 
*DefaultAPI* | [**Distribution**](docs/DefaultAPI.md#distribution) | **Get** /webrobot/api/sentiment/distribution | 
*DefaultAPI* | [**Documents**](docs/DefaultAPI.md#documents) | **Get** /webrobot/api/sentiment/documents | 
*DefaultAPI* | [**DownloadBundle**](docs/DefaultAPI.md#downloadbundle) | **Get** /webrobot/api/admin/bundles/{id}/download | 
*DefaultAPI* | [**DownloadCliPlugin**](docs/DefaultAPI.md#downloadcliplugin) | **Get** /webrobot/api/admin/bundles/cli-plugins/{pluginId} | 
*DefaultAPI* | [**DownloadModel**](docs/DefaultAPI.md#downloadmodel) | **Get** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/download | 
*DefaultAPI* | [**DownloadUiZip**](docs/DefaultAPI.md#downloaduizip) | **Get** /webrobot/api/admin/plugin-installations/{pluginId}/ui/download | 
*DefaultAPI* | [**Elenca**](docs/DefaultAPI.md#elenca) | **Get** /webrobot/api/trading/bots | 
*DefaultAPI* | [**Elimina**](docs/DefaultAPI.md#elimina) | **Delete** /webrobot/api/trading/bots/{id} | 
*DefaultAPI* | [**Email**](docs/DefaultAPI.md#email) | **Post** /webrobot/api/cap-table/certificates/{id}/email | 
*DefaultAPI* | [**Emotions**](docs/DefaultAPI.md#emotions) | **Get** /webrobot/api/sentiment/emotions | 
*DefaultAPI* | [**EnableByPluginIdForOrganization**](docs/DefaultAPI.md#enablebypluginidfororganization) | **Post** /webrobot/api/admin/plugin-installations/by-plugin-id/{pluginId}/organizations/{organizationId}/enable | 
*DefaultAPI* | [**EnablePlugin**](docs/DefaultAPI.md#enableplugin) | **Post** /webrobot/api/admin/plugins/{pluginId}/enable | 
*DefaultAPI* | [**EnablePlugin1**](docs/DefaultAPI.md#enableplugin1) | **Post** /webrobot/api/admin/plugin-installations/{id}/enable | 
*DefaultAPI* | [**EnablePluginForOrganization**](docs/DefaultAPI.md#enablepluginfororganization) | **Post** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations/{organizationId}/enable | 
*DefaultAPI* | [**EnsureIndex**](docs/DefaultAPI.md#ensureindex) | **Post** /webrobot/api/rag/index | 
*DefaultAPI* | [**Estimate**](docs/DefaultAPI.md#estimate) | **Post** /webrobot/api/credits/estimate | 
*DefaultAPI* | [**EstimateCost**](docs/DefaultAPI.md#estimatecost) | **Post** /webrobot/api/ai-providers/providers/{provider}/cost-estimate | 
*DefaultAPI* | [**Eventi**](docs/DefaultAPI.md#eventi) | **Get** /webrobot/api/trading/bots/{id}/events | 
*DefaultAPI* | [**Events**](docs/DefaultAPI.md#events) | **Get** /webrobot/api/cap-table/events | 
*DefaultAPI* | [**Execute**](docs/DefaultAPI.md#execute) | **Post** /webrobot/api/tenant/execute/{pipeline-name} | 
*DefaultAPI* | [**Execute1**](docs/DefaultAPI.md#execute1) | **Post** /webrobot/api/agents/{agentId}/execute | 
*DefaultAPI* | [**ExecuteDemo**](docs/DefaultAPI.md#executedemo) | **Post** /webrobot/api/demo/execute/{pipeline-name} | 
*DefaultAPI* | [**ExecuteJob**](docs/DefaultAPI.md#executejob) | **Post** /webrobot/api/ean-image-sourcing/{country}/execute | 
*DefaultAPI* | [**ExecuteJob1**](docs/DefaultAPI.md#executejob1) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/execute | 
*DefaultAPI* | [**ExecuteQuery**](docs/DefaultAPI.md#executequery) | **Post** /webrobot/api/datasets/query | 
*DefaultAPI* | [**ExecutionDetail**](docs/DefaultAPI.md#executiondetail) | **Get** /webrobot/api/demo/agentic/executions/{eid} | 
*DefaultAPI* | [**ExecutionLogs**](docs/DefaultAPI.md#executionlogs) | **Get** /webrobot/api/tenant/executions/{executionId}/logs | 
*DefaultAPI* | [**ExecutionLogs1**](docs/DefaultAPI.md#executionlogs1) | **Get** /webrobot/api/agentic/{eid}/logs | 
*DefaultAPI* | [**ExecutionOutput**](docs/DefaultAPI.md#executionoutput) | **Get** /webrobot/api/tenant/executions/{executionId}/output | 
*DefaultAPI* | [**ExecutionStatus**](docs/DefaultAPI.md#executionstatus) | **Get** /webrobot/api/tenant/executions/{executionId}/status | 
*DefaultAPI* | [**ExtractDirect**](docs/DefaultAPI.md#extractdirect) | **Post** /webrobot/api/extract/direct | 
*DefaultAPI* | [**Facets**](docs/DefaultAPI.md#facets) | **Get** /webrobot/api/catalog/sources/facets | 
*DefaultAPI* | [**Failed**](docs/DefaultAPI.md#failed) | **Post** /webrobot/api/llm-gateway/deployments/{executionId}/failed | 
*DefaultAPI* | [**Ferma**](docs/DefaultAPI.md#ferma) | **Post** /webrobot/api/trading/bots/{id}/stop | 
*DefaultAPI* | [**Fetch**](docs/DefaultAPI.md#fetch) | **Post** /webrobot/api/email/fetch | 
*DefaultAPI* | [**FileRefundRequest**](docs/DefaultAPI.md#filerefundrequest) | **Post** /webrobot/api/public/refunds | 
*DefaultAPI* | [**FindAll**](docs/DefaultAPI.md#findall) | **Get** /api/strapi-tables/{table} | 
*DefaultAPI* | [**FissaPesi**](docs/DefaultAPI.md#fissapesi) | **Put** /webrobot/api/trading/bots/{id}/weights | 
*DefaultAPI* | [**Fleet**](docs/DefaultAPI.md#fleet) | **Get** /webrobot/api/admin/vm-fleet | 
*DefaultAPI* | [**ForgotPassword**](docs/DefaultAPI.md#forgotpassword) | **Post** /webrobot/api/auth/forgot-password | 
*DefaultAPI* | [**Form**](docs/DefaultAPI.md#form) | **Post** /webrobot/api/public/investor-onboarding/form | 
*DefaultAPI* | [**GeneratePipeline**](docs/DefaultAPI.md#generatepipeline) | **Post** /webrobot/api/demo/generate-pipeline | 
*DefaultAPI* | [**GeneratePipeline1**](docs/DefaultAPI.md#generatepipeline1) | **Post** /webrobot/api/tenant/generate-pipeline | 
*DefaultAPI* | [**GeneratePysparkCode**](docs/DefaultAPI.md#generatepysparkcode) | **Post** /webrobot/api/python-extensions/python-extensions/{extensionId}/generate-pyspark | 
*DefaultAPI* | [**GeneratePythonTransform**](docs/DefaultAPI.md#generatepythontransform) | **Post** /webrobot/api/demo/wizard/generate-python-transform | 
*DefaultAPI* | [**GeneratePythonTransform1**](docs/DefaultAPI.md#generatepythontransform1) | **Post** /webrobot/api/tenant/wizard/generate-python-transform | 
*DefaultAPI* | [**Get**](docs/DefaultAPI.md#get) | **Get** /webrobot/api/blog/posts/{id} | 
*DefaultAPI* | [**Get1**](docs/DefaultAPI.md#get1) | **Get** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultAPI* | [**Get2**](docs/DefaultAPI.md#get2) | **Get** /webrobot/api/byoc/stacks/{id} | 
*DefaultAPI* | [**Get3**](docs/DefaultAPI.md#get3) | **Get** /webrobot/api/fine-tuning/{id} | 
*DefaultAPI* | [**Get4**](docs/DefaultAPI.md#get4) | **Get** /webrobot/api/admin/platform-autoscaler | 
*DefaultAPI* | [**Get5**](docs/DefaultAPI.md#get5) | **Get** /webrobot/api/admin/platform-capacity | 
*DefaultAPI* | [**Get6**](docs/DefaultAPI.md#get6) | **Get** /webrobot/api/strategies/{id} | 
*DefaultAPI* | [**Get7**](docs/DefaultAPI.md#get7) | **Get** /webrobot/api/tenant-chat/{tenantId} | 
*DefaultAPI* | [**Get8**](docs/DefaultAPI.md#get8) | **Get** /webrobot/api/vertical-apps/{slug} | 
*DefaultAPI* | [**GetAgent**](docs/DefaultAPI.md#getagent) | **Get** /webrobot/api/agents/{categoryId}/{agentId} | 
*DefaultAPI* | [**GetAgentById**](docs/DefaultAPI.md#getagentbyid) | **Get** /webrobot/api/agents/id/{agentId} | 
*DefaultAPI* | [**GetAgentExtensions**](docs/DefaultAPI.md#getagentextensions) | **Get** /webrobot/api/python-extensions/agents/{agentId}/extensions | 
*DefaultAPI* | [**GetAgentFromName**](docs/DefaultAPI.md#getagentfromname) | **Get** /webrobot/api/agents/{categoryId}/name/{agentName} | 
*DefaultAPI* | [**GetAgentProfile**](docs/DefaultAPI.md#getagentprofile) | **Get** /webrobot/api/public/marketplace/agent-profiles/{id} | 
*DefaultAPI* | [**GetAgentPythonExtensions**](docs/DefaultAPI.md#getagentpythonextensions) | **Get** /webrobot/api/python-extensions/agents/{agentId}/python-extensions | 
*DefaultAPI* | [**GetAgenticProfileLink**](docs/DefaultAPI.md#getagenticprofilelink) | **Get** /webrobot/api/agents/{agentId}/agentic-profile | 
*DefaultAPI* | [**GetAllAgents**](docs/DefaultAPI.md#getallagents) | **Get** /webrobot/api/agents/{categoryId} | 
*DefaultAPI* | [**GetAllAgentsAcrossCategories**](docs/DefaultAPI.md#getallagentsacrosscategories) | **Get** /webrobot/api/agents | 
*DefaultAPI* | [**GetAllCategories**](docs/DefaultAPI.md#getallcategories) | **Get** /webrobot/api/categories | 
*DefaultAPI* | [**GetAllCloudCredentials**](docs/DefaultAPI.md#getallcloudcredentials) | **Get** /webrobot/api/cloud-credentials | 
*DefaultAPI* | [**GetAllDatasets**](docs/DefaultAPI.md#getalldatasets) | **Get** /webrobot/api/datasets | 
*DefaultAPI* | [**GetAllInstallations**](docs/DefaultAPI.md#getallinstallations) | **Get** /webrobot/api/admin/plugin-installations | 
*DefaultAPI* | [**GetAllJobs**](docs/DefaultAPI.md#getalljobs) | **Get** /webrobot/api/jobs | 
*DefaultAPI* | [**GetAllProjects**](docs/DefaultAPI.md#getallprojects) | **Get** /webrobot/api/projects | 
*DefaultAPI* | [**GetAllTasks**](docs/DefaultAPI.md#getalltasks) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks | 
*DefaultAPI* | [**GetAllVersions**](docs/DefaultAPI.md#getallversions) | **Get** /webrobot/api/admin/etl-library-versions | 
*DefaultAPI* | [**GetAnalyticsReport**](docs/DefaultAPI.md#getanalyticsreport) | **Get** /webrobot/api/analytics/reports/{id} | 
*DefaultAPI* | [**GetBillingPlans**](docs/DefaultAPI.md#getbillingplans) | **Get** /webrobot/api/billing/plans | 
*DefaultAPI* | [**GetBootstrapStatus**](docs/DefaultAPI.md#getbootstrapstatus) | **Get** /webrobot/api/ean-image-sourcing/bootstrap/status | 
*DefaultAPI* | [**GetBundleScan**](docs/DefaultAPI.md#getbundlescan) | **Get** /webrobot/api/admin/bundles/{id}/scan | 
*DefaultAPI* | [**GetById**](docs/DefaultAPI.md#getbyid) | **Get** /api/strapi-tables/{table}/{id} | 
*DefaultAPI* | [**GetCachedPipeline**](docs/DefaultAPI.md#getcachedpipeline) | **Get** /webrobot/api/agentic/profiles/{id}/cached-pipeline | 
*DefaultAPI* | [**GetCapabilities**](docs/DefaultAPI.md#getcapabilities) | **Get** /webrobot/cloud/spark/capabilities | 
*DefaultAPI* | [**GetCatalogStages**](docs/DefaultAPI.md#getcatalogstages) | **Get** /webrobot/api/demo/catalog/stages | 
*DefaultAPI* | [**GetCategory**](docs/DefaultAPI.md#getcategory) | **Get** /webrobot/api/categories/id/{categoryId} | 
*DefaultAPI* | [**GetCategoryFromName**](docs/DefaultAPI.md#getcategoryfromname) | **Get** /webrobot/api/categories/{categoryName} | 
*DefaultAPI* | [**GetCloudCredentialById**](docs/DefaultAPI.md#getcloudcredentialbyid) | **Get** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultAPI* | [**GetCloudCredentialsByProvider**](docs/DefaultAPI.md#getcloudcredentialsbyprovider) | **Get** /webrobot/api/cloud-credentials/provider/{provider} | 
*DefaultAPI* | [**GetCronJob**](docs/DefaultAPI.md#getcronjob) | **Get** /webrobot/cloud/scheduler/cronjobs/{name} | 
*DefaultAPI* | [**GetCurrentUser**](docs/DefaultAPI.md#getcurrentuser) | **Get** /webrobot/api/auth/me | 
*DefaultAPI* | [**GetDataset**](docs/DefaultAPI.md#getdataset) | **Get** /webrobot/api/datasets/{datasetId} | 
*DefaultAPI* | [**GetDatasetFields**](docs/DefaultAPI.md#getdatasetfields) | **Get** /webrobot/api/datasets/{datasetId}/fields | 
*DefaultAPI* | [**GetDatasetInfoByTask**](docs/DefaultAPI.md#getdatasetinfobytask) | **Get** /webrobot/api/datasets/query/task/{taskId}/info | 
*DefaultAPI* | [**GetEffectiveEntitlements**](docs/DefaultAPI.md#geteffectiveentitlements) | **Get** /webrobot/api/etl/entitlements | 
*DefaultAPI* | [**GetEndCustomer**](docs/DefaultAPI.md#getendcustomer) | **Get** /webrobot/api/projects/id/{projectId}/end-customer | 
*DefaultAPI* | [**GetExecutionLogs**](docs/DefaultAPI.md#getexecutionlogs) | **Get** /webrobot/api/demo/executions/{executionId}/logs | 
*DefaultAPI* | [**GetExecutionLogs1**](docs/DefaultAPI.md#getexecutionlogs1) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/logs | 
*DefaultAPI* | [**GetExecutionOutput**](docs/DefaultAPI.md#getexecutionoutput) | **Get** /webrobot/api/demo/executions/{executionId}/output | 
*DefaultAPI* | [**GetExecutionStatus**](docs/DefaultAPI.md#getexecutionstatus) | **Get** /webrobot/api/demo/executions/{executionId}/status | 
*DefaultAPI* | [**GetExecutionStatus1**](docs/DefaultAPI.md#getexecutionstatus1) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/status | 
*DefaultAPI* | [**GetHealth**](docs/DefaultAPI.md#gethealth) | **Get** /health | 
*DefaultAPI* | [**GetHfRepoStats**](docs/DefaultAPI.md#gethfrepostats) | **Get** /webrobot/api/ai-providers/providers/huggingface/{type}/{owner}/{repo}/stats | 
*DefaultAPI* | [**GetHtml**](docs/DefaultAPI.md#gethtml) | **Get** /webrobot/api/html/{url}/{protocol} | 
*DefaultAPI* | [**GetImagesSimplified**](docs/DefaultAPI.md#getimagessimplified) | **Post** /webrobot/api/ean-image-sourcing/{country}/images | 
*DefaultAPI* | [**GetInfo**](docs/DefaultAPI.md#getinfo) | **Get** /webrobot/cloud/spark/info | 
*DefaultAPI* | [**GetInfo1**](docs/DefaultAPI.md#getinfo1) | **Get** /webrobot/cloud/training/info | 
*DefaultAPI* | [**GetInfo2**](docs/DefaultAPI.md#getinfo2) | **Get** /webrobot/api/tenant/info | 
*DefaultAPI* | [**GetInstallationById**](docs/DefaultAPI.md#getinstallationbyid) | **Get** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultAPI* | [**GetJob**](docs/DefaultAPI.md#getjob) | **Get** /webrobot/api/ai-providers/jobs/{id} | 
*DefaultAPI* | [**GetJob1**](docs/DefaultAPI.md#getjob1) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultAPI* | [**GetJobById**](docs/DefaultAPI.md#getjobbyid) | **Get** /webrobot/api/jobs/{jobId} | 
*DefaultAPI* | [**GetJobLogs**](docs/DefaultAPI.md#getjoblogs) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/logs | 
*DefaultAPI* | [**GetJobMetrics**](docs/DefaultAPI.md#getjobmetrics) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/metrics | 
*DefaultAPI* | [**GetLatestJobOutput**](docs/DefaultAPI.md#getlatestjoboutput) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/latest-output | 
*DefaultAPI* | [**GetLatestPipelineOutput**](docs/DefaultAPI.md#getlatestpipelineoutput) | **Get** /webrobot/api/projects/latest-output | 
*DefaultAPI* | [**GetMarketplaceSellerPayout**](docs/DefaultAPI.md#getmarketplacesellerpayout) | **Get** /webrobot/api/billing/plans/marketplace-seller/{kind}/{itemId} | 
*DefaultAPI* | [**GetMcpServer**](docs/DefaultAPI.md#getmcpserver) | **Get** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultAPI* | [**GetOne**](docs/DefaultAPI.md#getone) | **Get** /webrobot/api/data/{collection}/{id} | 
*DefaultAPI* | [**GetOne1**](docs/DefaultAPI.md#getone1) | **Get** /webrobot/api/tasks/{taskId} | 
*DefaultAPI* | [**GetOne2**](docs/DefaultAPI.md#getone2) | **Get** /webrobot/api/auth/users/{id} | 
*DefaultAPI* | [**GetOrganization**](docs/DefaultAPI.md#getorganization) | **Get** /webrobot/api/auth/organizations/{id} | 
*DefaultAPI* | [**GetOrganizationPlugins**](docs/DefaultAPI.md#getorganizationplugins) | **Get** /webrobot/api/admin/plugin-installations/../organizations/{organizationId}/plugin-installations | 
*DefaultAPI* | [**GetOrganizationUsers**](docs/DefaultAPI.md#getorganizationusers) | **Get** /webrobot/api/auth/organizations/{id}/users | 
*DefaultAPI* | [**GetPartnerBillingSplit**](docs/DefaultAPI.md#getpartnerbillingsplit) | **Get** /webrobot/api/billing/plans/partner-split/{orgId} | 
*DefaultAPI* | [**GetPartnerTenants**](docs/DefaultAPI.md#getpartnertenants) | **Get** /webrobot/api/billing/plans/partner-tenants/{orgId} | 
*DefaultAPI* | [**GetPartnersByType**](docs/DefaultAPI.md#getpartnersbytype) | **Get** /webrobot/api/auth/partners/{type} | 
*DefaultAPI* | [**GetPipeline**](docs/DefaultAPI.md#getpipeline) | **Get** /webrobot/api/public/marketplace/pipelines/{id} | 
*DefaultAPI* | [**GetPluginInfo**](docs/DefaultAPI.md#getplugininfo) | **Get** /webrobot/api/demo/info | 
*DefaultAPI* | [**GetPluginInfo1**](docs/DefaultAPI.md#getplugininfo1) | **Get** /webrobot/api/ean-image-sourcing/info | 
*DefaultAPI* | [**GetPluginInfo2**](docs/DefaultAPI.md#getplugininfo2) | **Get** /webrobot/api/python-extensions/info | 
*DefaultAPI* | [**GetPluginOrganizations**](docs/DefaultAPI.md#getpluginorganizations) | **Get** /webrobot/api/admin/plugin-installations/{pluginInstallationId}/organizations | 
*DefaultAPI* | [**GetPluginUsage**](docs/DefaultAPI.md#getpluginusage) | **Get** /webrobot/api/admin/plugins/{pluginId}/usage | 
*DefaultAPI* | [**GetProfile**](docs/DefaultAPI.md#getprofile) | **Get** /webrobot/api/agentic/profiles/{id} | 
*DefaultAPI* | [**GetProject**](docs/DefaultAPI.md#getproject) | **Get** /webrobot/api/projects/id/{projectId} | 
*DefaultAPI* | [**GetProjectFromName**](docs/DefaultAPI.md#getprojectfromname) | **Get** /webrobot/api/projects/{projectName} | 
*DefaultAPI* | [**GetProjectJobs**](docs/DefaultAPI.md#getprojectjobs) | **Get** /webrobot/api/projects/id/{projectId}/jobs | 
*DefaultAPI* | [**GetProjectMetrics**](docs/DefaultAPI.md#getprojectmetrics) | **Get** /webrobot/api/projects/id/{projectId}/metrics | 
*DefaultAPI* | [**GetProjectSchedule**](docs/DefaultAPI.md#getprojectschedule) | **Get** /webrobot/api/projects/id/{projectId}/schedule | 
*DefaultAPI* | [**GetRegisteredRemote**](docs/DefaultAPI.md#getregisteredremote) | **Get** /webrobot/api/demo/wizard/register-remote/{sessionId} | 
*DefaultAPI* | [**GetRegisteredRemote1**](docs/DefaultAPI.md#getregisteredremote1) | **Get** /webrobot/api/tenant/wizard/register-remote/{sessionId} | 
*DefaultAPI* | [**GetRenderedProfile**](docs/DefaultAPI.md#getrenderedprofile) | **Get** /webrobot/api/agentic/profiles/{id}/rendered | 
*DefaultAPI* | [**GetResolvedPipelineYaml**](docs/DefaultAPI.md#getresolvedpipelineyaml) | **Get** /webrobot/api/agents/{agentId}/pipeline-yaml | 
*DefaultAPI* | [**GetSocialPost**](docs/DefaultAPI.md#getsocialpost) | **Get** /webrobot/api/social/posts/{id} | 
*DefaultAPI* | [**GetStage**](docs/DefaultAPI.md#getstage) | **Get** /webrobot/api/manifest/stages/{name} | 
*DefaultAPI* | [**GetStatus**](docs/DefaultAPI.md#getstatus) | **Get** /webrobot/api/ean-image-sourcing/{country}/status | 
*DefaultAPI* | [**GetSupportedExtensionTypes**](docs/DefaultAPI.md#getsupportedextensiontypes) | **Get** /webrobot/api/python-extensions/supported-types | 
*DefaultAPI* | [**GetSupportedModels**](docs/DefaultAPI.md#getsupportedmodels) | **Get** /webrobot/api/ai-providers/providers/{provider}/models | 
*DefaultAPI* | [**GetSupportedProviders**](docs/DefaultAPI.md#getsupportedproviders) | **Get** /webrobot/api/ai-providers/providers | 
*DefaultAPI* | [**GetSystemLogs**](docs/DefaultAPI.md#getsystemlogs) | **Get** /webrobot/api/projects/admin/system-logs | 
*DefaultAPI* | [**GetTableColumns**](docs/DefaultAPI.md#gettablecolumns) | **Get** /webrobot/api/datasets/query/columns | 
*DefaultAPI* | [**GetTask**](docs/DefaultAPI.md#gettask) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultAPI* | [**GetTaskByOutputDataset**](docs/DefaultAPI.md#gettaskbyoutputdataset) | **Get** /webrobot/api/datasets/query/by-dataset/{datasetId}/task | 
*DefaultAPI* | [**GetTaskMetrics**](docs/DefaultAPI.md#gettaskmetrics) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/metrics | 
*DefaultAPI* | [**GetTaskStatus**](docs/DefaultAPI.md#gettaskstatus) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/status | 
*DefaultAPI* | [**GetTenantPricing**](docs/DefaultAPI.md#gettenantpricing) | **Get** /webrobot/api/billing/plans/tenant-pricing/{orgId} | 
*DefaultAPI* | [**GetTerms**](docs/DefaultAPI.md#getterms) | **Get** /webrobot/api/public/marketplace/terms | 
*DefaultAPI* | [**GetTourState**](docs/DefaultAPI.md#gettourstate) | **Get** /webrobot/api/auth/me/tour | 
*DefaultAPI* | [**GetTrainingLogs**](docs/DefaultAPI.md#gettraininglogs) | **Get** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/logs | 
*DefaultAPI* | [**GetTrainingStatus**](docs/DefaultAPI.md#gettrainingstatus) | **Get** /webrobot/api/ai-providers/providers/{provider}/training/{jobId}/status | 
*DefaultAPI* | [**GetUiDefinitions**](docs/DefaultAPI.md#getuidefinitions) | **Get** /webrobot/api/admin/plugin-installations/ui-definitions | 
*DefaultAPI* | [**GetUrlDownload**](docs/DefaultAPI.md#geturldownload) | **Get** /webrobot/api/package/download | 
*DefaultAPI* | [**GetUrlUpload**](docs/DefaultAPI.md#geturlupload) | **Get** /webrobot/api/package/upload | 
*DefaultAPI* | [**GetUserInvite**](docs/DefaultAPI.md#getuserinvite) | **Get** /webrobot/api/auth/user-invites/{id} | 
*DefaultAPI* | [**GetUserInvites**](docs/DefaultAPI.md#getuserinvites) | **Get** /webrobot/api/auth/user-invites | 
*DefaultAPI* | [**GetVersionByBuildTypeAndBuildNumber**](docs/DefaultAPI.md#getversionbybuildtypeandbuildnumber) | **Get** /webrobot/api/admin/etl-library-versions/build-type/{buildType}/build-number/{buildNumber} | 
*DefaultAPI* | [**GetVersionById**](docs/DefaultAPI.md#getversionbyid) | **Get** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultAPI* | [**Grant**](docs/DefaultAPI.md#grant) | **Post** /webrobot/api/credits/grant | 
*DefaultAPI* | [**GrantUserCredits**](docs/DefaultAPI.md#grantusercredits) | **Post** /webrobot/api/vertical-apps/{slug}/credits/grant | 
*DefaultAPI* | [**HealthCheck**](docs/DefaultAPI.md#healthcheck) | **Get** /webrobot/cloud/spark/health | 
*DefaultAPI* | [**HealthCheck1**](docs/DefaultAPI.md#healthcheck1) | **Get** /webrobot/cloud/training/health | 
*DefaultAPI* | [**Heartbeat**](docs/DefaultAPI.md#heartbeat) | **Post** /webrobot/api/byoc/hard-clusters/heartbeat | 
*DefaultAPI* | [**Holders**](docs/DefaultAPI.md#holders) | **Get** /webrobot/api/cap-table/holders | 
*DefaultAPI* | [**HookSecret**](docs/DefaultAPI.md#hooksecret) | **Get** /webrobot/api/vertical-apps/{slug}/hook-secret | 
*DefaultAPI* | [**ImportMembers**](docs/DefaultAPI.md#importmembers) | **Post** /webrobot/api/investor-relations/members/import | 
*DefaultAPI* | [**ImpostaLimiti**](docs/DefaultAPI.md#impostalimiti) | **Put** /webrobot/api/trading/bots/limits | 
*DefaultAPI* | [**IndexDataset**](docs/DefaultAPI.md#indexdataset) | **Post** /webrobot/api/datasets/{datasetId}/index | 
*DefaultAPI* | [**IndexDatasetToElasticsearch**](docs/DefaultAPI.md#indexdatasettoelasticsearch) | **Post** /webrobot/api/datasets/query/{datasetId}/index/elasticsearch | 
*DefaultAPI* | [**Infer**](docs/DefaultAPI.md#infer) | **Post** /webrobot/api/llm/infer | 
*DefaultAPI* | [**InferVariables**](docs/DefaultAPI.md#infervariables) | **Post** /webrobot/api/demo/wizard/infer-variables | 
*DefaultAPI* | [**InferVariables1**](docs/DefaultAPI.md#infervariables1) | **Post** /webrobot/api/tenant/wizard/infer-variables | 
*DefaultAPI* | [**InferenceStatus**](docs/DefaultAPI.md#inferencestatus) | **Get** /webrobot/api/ai-providers/providers/eurohpc/inference/{jobId} | 
*DefaultAPI* | [**Ingest**](docs/DefaultAPI.md#ingest) | **Post** /webrobot/api/rag/ingest | 
*DefaultAPI* | [**Insert**](docs/DefaultAPI.md#insert) | **Post** /api/strapi-tables/{table} | 
*DefaultAPI* | [**Install**](docs/DefaultAPI.md#install) | **Post** /webrobot/api/vertical-catalog/{source}/install | 
*DefaultAPI* | [**InstallBundle**](docs/DefaultAPI.md#installbundle) | **Post** /webrobot/api/admin/bundles/install | 
*DefaultAPI* | [**Invite**](docs/DefaultAPI.md#invite) | **Post** /webrobot/api/investor-onboarding/investors/{id}/invite | 
*DefaultAPI* | [**InviteByToken**](docs/DefaultAPI.md#invitebytoken) | **Get** /webrobot/api/auth/user-invites/token/{token} | 
*DefaultAPI* | [**Issue**](docs/DefaultAPI.md#issue) | **Post** /webrobot/api/cap-table/certificates/issue | 
*DefaultAPI* | [**IssueAll**](docs/DefaultAPI.md#issueall) | **Post** /webrobot/api/cap-table/certificates/issue-all | 
*DefaultAPI* | [**JobCompletionWebhook**](docs/DefaultAPI.md#jobcompletionwebhook) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/completion | 
*DefaultAPI* | [**JobCredentials**](docs/DefaultAPI.md#jobcredentials) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/credentials | 
*DefaultAPI* | [**JoinKey**](docs/DefaultAPI.md#joinkey) | **Post** /webrobot/api/byoc/hard-clusters/{id}/join-key | 
*DefaultAPI* | [**LaunchOfferStatus**](docs/DefaultAPI.md#launchofferstatus) | **Get** /webrobot/api/vertical-catalog/launch-offer | 
*DefaultAPI* | [**LeggiLimiti**](docs/DefaultAPI.md#leggilimiti) | **Get** /webrobot/api/trading/bots/limits | 
*DefaultAPI* | [**LeggiPesi**](docs/DefaultAPI.md#leggipesi) | **Get** /webrobot/api/trading/bots/{id}/weights | 
*DefaultAPI* | [**LicenseCollected**](docs/DefaultAPI.md#licensecollected) | **Post** /webrobot/api/byoc/hard-clusters/{id}/license/collected | 
*DefaultAPI* | [**LicenseSweep**](docs/DefaultAPI.md#licensesweep) | **Post** /webrobot/api/byoc/hard-clusters/license/sweep | 
*DefaultAPI* | [**LicenzaOrganizzazione**](docs/DefaultAPI.md#licenzaorganizzazione) | **Get** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId} | 
*DefaultAPI* | [**LicenzeOrganizzazioni**](docs/DefaultAPI.md#licenzeorganizzazioni) | **Get** /webrobot/api/byoc/hard-clusters/licenses/organizations | 
*DefaultAPI* | [**Link**](docs/DefaultAPI.md#link) | **Post** /webrobot/api/investor-relations/members/{id}/link | 
*DefaultAPI* | [**List**](docs/DefaultAPI.md#list) | **Get** /webrobot/api/tenant/list | 
*DefaultAPI* | [**List1**](docs/DefaultAPI.md#list1) | **Get** /webrobot/api/admin/audit-events | 
*DefaultAPI* | [**List10**](docs/DefaultAPI.md#list10) | **Get** /webrobot/api/fine-tuning | 
*DefaultAPI* | [**List11**](docs/DefaultAPI.md#list11) | **Get** /webrobot/api/catalog/templates | 
*DefaultAPI* | [**List12**](docs/DefaultAPI.md#list12) | **Get** /webrobot/api/data/{collection} | 
*DefaultAPI* | [**List13**](docs/DefaultAPI.md#list13) | **Get** /webrobot/api/cap-table/certificates | 
*DefaultAPI* | [**List14**](docs/DefaultAPI.md#list14) | **Get** /webrobot/api/strategies | 
*DefaultAPI* | [**List15**](docs/DefaultAPI.md#list15) | **Get** /webrobot/api/tasks | 
*DefaultAPI* | [**List16**](docs/DefaultAPI.md#list16) | **Get** /webrobot/api/tenant-chat | 
*DefaultAPI* | [**List17**](docs/DefaultAPI.md#list17) | **Get** /webrobot/api/auth/users | 
*DefaultAPI* | [**List18**](docs/DefaultAPI.md#list18) | **Get** /webrobot/api/vertical-apps | 
*DefaultAPI* | [**List19**](docs/DefaultAPI.md#list19) | **Get** /webrobot/api/vertical-catalog | 
*DefaultAPI* | [**List2**](docs/DefaultAPI.md#list2) | **Get** /webrobot/api/agentic/marketplace/listings | 
*DefaultAPI* | [**List3**](docs/DefaultAPI.md#list3) | **Get** /webrobot/api/blog/posts | 
*DefaultAPI* | [**List4**](docs/DefaultAPI.md#list4) | **Get** /webrobot/api/public/blog/{site}/posts | 
*DefaultAPI* | [**List5**](docs/DefaultAPI.md#list5) | **Get** /webrobot/api/bugs | 
*DefaultAPI* | [**List6**](docs/DefaultAPI.md#list6) | **Get** /webrobot/api/byoc/hard-clusters | 
*DefaultAPI* | [**List7**](docs/DefaultAPI.md#list7) | **Get** /webrobot/api/byoc/stacks | 
*DefaultAPI* | [**List8**](docs/DefaultAPI.md#list8) | **Get** /webrobot/api/crawlability | 
*DefaultAPI* | [**List9**](docs/DefaultAPI.md#list9) | **Get** /webrobot/api/end-customers | 
*DefaultAPI* | [**ListAdapters**](docs/DefaultAPI.md#listadapters) | **Get** /webrobot/api/admin/cloud-adapters | 
*DefaultAPI* | [**ListAgentProfiles**](docs/DefaultAPI.md#listagentprofiles) | **Get** /webrobot/api/public/marketplace/agent-profiles | 
*DefaultAPI* | [**ListAgenticSchedules**](docs/DefaultAPI.md#listagenticschedules) | **Get** /webrobot/api/agentic/schedules | 
*DefaultAPI* | [**ListAgentsForProfile**](docs/DefaultAPI.md#listagentsforprofile) | **Get** /webrobot/api/agentic/profiles/{id}/agents | 
*DefaultAPI* | [**ListAllRefundRequests**](docs/DefaultAPI.md#listallrefundrequests) | **Get** /webrobot/api/refunds | 
*DefaultAPI* | [**ListAnalyticsReports**](docs/DefaultAPI.md#listanalyticsreports) | **Get** /webrobot/api/analytics/reports | 
*DefaultAPI* | [**ListApiKeys**](docs/DefaultAPI.md#listapikeys) | **Get** /webrobot/api/auth/api-keys | 
*DefaultAPI* | [**ListAssignees**](docs/DefaultAPI.md#listassignees) | **Get** /webrobot/api/projects/id/{projectId}/assignees | 
*DefaultAPI* | [**ListAvailable**](docs/DefaultAPI.md#listavailable) | **Get** /webrobot/api/admin/cloud-adapters/available | 
*DefaultAPI* | [**ListBundles**](docs/DefaultAPI.md#listbundles) | **Get** /webrobot/api/admin/bundles | 
*DefaultAPI* | [**ListBundles1**](docs/DefaultAPI.md#listbundles1) | **Get** /webrobot/api/public/marketplace/bundles | 
*DefaultAPI* | [**ListByocTrialOffers**](docs/DefaultAPI.md#listbyoctrialoffers) | **Get** /webrobot/api/billing/byoc-trial/offers | 
*DefaultAPI* | [**ListCaptchaNotifications**](docs/DefaultAPI.md#listcaptchanotifications) | **Get** /webrobot/api/demo/notifications/captcha | 
*DefaultAPI* | [**ListCaptchaNotifications1**](docs/DefaultAPI.md#listcaptchanotifications1) | **Get** /webrobot/api/tenant/notifications/captcha | 
*DefaultAPI* | [**ListCharges**](docs/DefaultAPI.md#listcharges) | **Get** /webrobot/api/admin/marketplace-billing/charges | 
*DefaultAPI* | [**ListCliPlugins**](docs/DefaultAPI.md#listcliplugins) | **Get** /webrobot/api/admin/bundles/cli-plugins-list | 
*DefaultAPI* | [**ListCronJobs**](docs/DefaultAPI.md#listcronjobs) | **Get** /webrobot/cloud/scheduler/cronjobs | 
*DefaultAPI* | [**ListDemos**](docs/DefaultAPI.md#listdemos) | **Get** /webrobot/api/demo/list | 
*DefaultAPI* | [**ListDemos1**](docs/DefaultAPI.md#listdemos1) | **Get** /webrobot/api/demo/agentic/list | 
*DefaultAPI* | [**ListExecutions**](docs/DefaultAPI.md#listexecutions) | **Get** /webrobot/api/agentic/executions | 
*DefaultAPI* | [**ListInvestors**](docs/DefaultAPI.md#listinvestors) | **Get** /webrobot/api/investor-onboarding/investors | 
*DefaultAPI* | [**ListJobs**](docs/DefaultAPI.md#listjobs) | **Get** /webrobot/api/ai-providers/jobs | 
*DefaultAPI* | [**ListMcpServers**](docs/DefaultAPI.md#listmcpservers) | **Get** /webrobot/api/agentic/mcp-servers | 
*DefaultAPI* | [**ListMyAdapters**](docs/DefaultAPI.md#listmyadapters) | **Get** /webrobot/api/admin/cloud-adapters/mine | 
*DefaultAPI* | [**ListMyHfDatasets**](docs/DefaultAPI.md#listmyhfdatasets) | **Get** /webrobot/api/ai-providers/providers/huggingface/datasets | 
*DefaultAPI* | [**ListMyHfModels**](docs/DefaultAPI.md#listmyhfmodels) | **Get** /webrobot/api/ai-providers/providers/huggingface/models | 
*DefaultAPI* | [**ListNetworkNodes**](docs/DefaultAPI.md#listnetworknodes) | **Get** /webrobot/api/byoc/hard-clusters/{id}/network-nodes | 
*DefaultAPI* | [**ListNodes**](docs/DefaultAPI.md#listnodes) | **Get** /webrobot/api/byoc/hard-clusters/{id}/nodes | 
*DefaultAPI* | [**ListOrganizations**](docs/DefaultAPI.md#listorganizations) | **Get** /webrobot/api/auth/organizations | 
*DefaultAPI* | [**ListPayouts**](docs/DefaultAPI.md#listpayouts) | **Get** /webrobot/api/admin/marketplace-billing/payouts | 
*DefaultAPI* | [**ListPipelines**](docs/DefaultAPI.md#listpipelines) | **Get** /webrobot/api/public/marketplace/pipelines | 
*DefaultAPI* | [**ListPlugins**](docs/DefaultAPI.md#listplugins) | **Get** /webrobot/api/admin/plugins | 
*DefaultAPI* | [**ListProfiles**](docs/DefaultAPI.md#listprofiles) | **Get** /webrobot/api/agentic/profiles | 
*DefaultAPI* | [**ListProviders**](docs/DefaultAPI.md#listproviders) | **Get** /webrobot/api/llm/providers | 
*DefaultAPI* | [**ListRefundRequests**](docs/DefaultAPI.md#listrefundrequests) | **Get** /webrobot/api/public/refunds | 
*DefaultAPI* | [**ListRevenueShare**](docs/DefaultAPI.md#listrevenueshare) | **Get** /webrobot/api/admin/agency-billing/revenue-share | 
*DefaultAPI* | [**ListRounds**](docs/DefaultAPI.md#listrounds) | **Get** /webrobot/api/investor-onboarding/rounds | 
*DefaultAPI* | [**ListSocialAutomations**](docs/DefaultAPI.md#listsocialautomations) | **Get** /webrobot/api/social/automations | 
*DefaultAPI* | [**ListSocialChatMessages**](docs/DefaultAPI.md#listsocialchatmessages) | **Get** /webrobot/api/social/chatbots/{id}/messages | 
*DefaultAPI* | [**ListSocialChatbots**](docs/DefaultAPI.md#listsocialchatbots) | **Get** /webrobot/api/social/chatbots | 
*DefaultAPI* | [**ListSocialConnections**](docs/DefaultAPI.md#listsocialconnections) | **Get** /webrobot/api/social/connections | 
*DefaultAPI* | [**ListSocialContacts**](docs/DefaultAPI.md#listsocialcontacts) | **Get** /webrobot/api/social/contacts | 
*DefaultAPI* | [**ListSocialInteractions**](docs/DefaultAPI.md#listsocialinteractions) | **Get** /webrobot/api/social/interactions | 
*DefaultAPI* | [**ListSocialMedia**](docs/DefaultAPI.md#listsocialmedia) | **Get** /webrobot/api/social/media | 
*DefaultAPI* | [**ListSocialPlatforms**](docs/DefaultAPI.md#listsocialplatforms) | **Get** /webrobot/api/social/platforms | 
*DefaultAPI* | [**ListSocialPosts**](docs/DefaultAPI.md#listsocialposts) | **Get** /webrobot/api/social/posts | 
*DefaultAPI* | [**ListSources**](docs/DefaultAPI.md#listsources) | **Get** /webrobot/api/catalog/sources | 
*DefaultAPI* | [**ListStages**](docs/DefaultAPI.md#liststages) | **Get** /webrobot/api/catalog/stages | 
*DefaultAPI* | [**ListStages1**](docs/DefaultAPI.md#liststages1) | **Get** /webrobot/api/manifest/stages | 
*DefaultAPI* | [**ListTables**](docs/DefaultAPI.md#listtables) | **Get** /webrobot/api/datasets/query/tables | 
*DefaultAPI* | [**ListTriggers**](docs/DefaultAPI.md#listtriggers) | **Get** /webrobot/api/agentic/triggers | 
*DefaultAPI* | [**LockAgent**](docs/DefaultAPI.md#lockagent) | **Post** /webrobot/api/agents/lock/{agentId} | 
*DefaultAPI* | [**Log**](docs/DefaultAPI.md#log) | **Get** /webrobot/api/trading/backtests/{id}/logs | 
*DefaultAPI* | [**Login**](docs/DefaultAPI.md#login) | **Post** /webrobot/api/auth/login | 
*DefaultAPI* | [**MachineQuote**](docs/DefaultAPI.md#machinequote) | **Get** /webrobot/api/tenant-chat/machine/quote | 
*DefaultAPI* | [**MarkClaudeDirectory**](docs/DefaultAPI.md#markclaudedirectory) | **Post** /webrobot/api/auth/me/claude-directory | 
*DefaultAPI* | [**MarkFailed**](docs/DefaultAPI.md#markfailed) | **Post** /webrobot/api/admin/marketplace-billing/charges/by-invoice/{invoiceId}/mark-failed | 
*DefaultAPI* | [**MarkFunds**](docs/DefaultAPI.md#markfunds) | **Post** /webrobot/api/investor-onboarding/investors/{id}/funds | 
*DefaultAPI* | [**MarkKyc**](docs/DefaultAPI.md#markkyc) | **Post** /webrobot/api/investor-onboarding/investors/{id}/kyc | 
*DefaultAPI* | [**MarkPaid**](docs/DefaultAPI.md#markpaid) | **Post** /webrobot/api/admin/marketplace-billing/charges/by-invoice/{invoiceId}/mark-paid | 
*DefaultAPI* | [**MarkSocialContactsSynced**](docs/DefaultAPI.md#marksocialcontactssynced) | **Post** /webrobot/api/social/contacts/synced | 
*DefaultAPI* | [**MarkZombieTasks**](docs/DefaultAPI.md#markzombietasks) | **Post** /webrobot/api/projects/admin/tasks/mark-zombies | 
*DefaultAPI* | [**MarketplaceMaterialized**](docs/DefaultAPI.md#marketplacematerialized) | **Post** /webrobot/api/byoc/hard-clusters/marketplace/materialized | 
*DefaultAPI* | [**MarketplacePending**](docs/DefaultAPI.md#marketplacepending) | **Post** /webrobot/api/byoc/hard-clusters/marketplace/pending | 
*DefaultAPI* | [**McpToken**](docs/DefaultAPI.md#mcptoken) | **Get** /webrobot/api/vertical-apps/{slug}/mcp-token | 
*DefaultAPI* | [**Me**](docs/DefaultAPI.md#me) | **Post** /webrobot/api/public/investor-relations/me | 
*DefaultAPI* | [**Media**](docs/DefaultAPI.md#media) | **Get** /webrobot/api/public/blog/media/{file} | 
*DefaultAPI* | [**Meeting**](docs/DefaultAPI.md#meeting) | **Post** /webrobot/api/investor-relations/threads/{id}/meeting | 
*DefaultAPI* | [**Meeting1**](docs/DefaultAPI.md#meeting1) | **Post** /webrobot/api/public/investor-relations/meeting | 
*DefaultAPI* | [**Members**](docs/DefaultAPI.md#members) | **Get** /webrobot/api/investor-relations/members | 
*DefaultAPI* | [**MfaChallenge**](docs/DefaultAPI.md#mfachallenge) | **Post** /webrobot/api/auth/mfa/challenge | 
*DefaultAPI* | [**MfaConfirmEnroll**](docs/DefaultAPI.md#mfaconfirmenroll) | **Post** /webrobot/api/auth/mfa/confirm-enroll | 
*DefaultAPI* | [**MfaDisable**](docs/DefaultAPI.md#mfadisable) | **Post** /webrobot/api/auth/mfa/disable | 
*DefaultAPI* | [**MfaEnroll**](docs/DefaultAPI.md#mfaenroll) | **Post** /webrobot/api/auth/mfa/enroll | 
*DefaultAPI* | [**MfaStatus**](docs/DefaultAPI.md#mfastatus) | **Get** /webrobot/api/auth/mfa/status | 
*DefaultAPI* | [**Mie**](docs/DefaultAPI.md#mie) | **Get** /webrobot/api/runtimes/mine | 
*DefaultAPI* | [**Mine**](docs/DefaultAPI.md#mine) | **Get** /webrobot/api/agentic/marketplace/listings/mine | 
*DefaultAPI* | [**Mine1**](docs/DefaultAPI.md#mine1) | **Get** /webrobot/api/byoc/hard-clusters/mine | 
*DefaultAPI* | [**Mint**](docs/DefaultAPI.md#mint) | **Post** /webrobot/api/marketplace/clone-token | 
*DefaultAPI* | [**Models**](docs/DefaultAPI.md#models) | **Get** /webrobot/api/llm-broker/v1/models | 
*DefaultAPI* | [**MyByocTrial**](docs/DefaultAPI.md#mybyoctrial) | **Get** /webrobot/api/billing/byoc-trial/mine | 
*DefaultAPI* | [**NewThread**](docs/DefaultAPI.md#newthread) | **Post** /webrobot/api/public/investor-relations/new-thread | 
*DefaultAPI* | [**NextSocialSlots**](docs/DefaultAPI.md#nextsocialslots) | **Get** /webrobot/api/social/connections/{id}/slots | 
*DefaultAPI* | [**OfferByocTrial**](docs/DefaultAPI.md#offerbyoctrial) | **Post** /webrobot/api/billing/byoc-trial/offers | 
*DefaultAPI* | [**Options**](docs/DefaultAPI.md#options) | **Get** /webrobot/api/llm-gateway/options | 
*DefaultAPI* | [**OrgMessageOrganizations**](docs/DefaultAPI.md#orgmessageorganizations) | **Get** /webrobot/api/org-messages/organizations | 
*DefaultAPI* | [**OrgMessageThread**](docs/DefaultAPI.md#orgmessagethread) | **Get** /webrobot/api/org-messages/threads/{id} | 
*DefaultAPI* | [**OrgMessageThreads**](docs/DefaultAPI.md#orgmessagethreads) | **Get** /webrobot/api/org-messages/threads | 
*DefaultAPI* | [**OrgMessagesUnread**](docs/DefaultAPI.md#orgmessagesunread) | **Get** /webrobot/api/org-messages/unread | 
*DefaultAPI* | [**Packs**](docs/DefaultAPI.md#packs) | **Get** /webrobot/api/credits/packs | 
*DefaultAPI* | [**Patch**](docs/DefaultAPI.md#patch) | **Patch** /webrobot/api/data/{collection}/{id} | 
*DefaultAPI* | [**PauseAgenticSchedule**](docs/DefaultAPI.md#pauseagenticschedule) | **Post** /webrobot/api/agentic/schedule/{name}/pause | 
*DefaultAPI* | [**Pdf**](docs/DefaultAPI.md#pdf) | **Get** /webrobot/api/cap-table/certificates/{id}/pdf | 
*DefaultAPI* | [**PipelineDraftDelete**](docs/DefaultAPI.md#pipelinedraftdelete) | **Delete** /webrobot/api/tenant/pipeline-draft | 
*DefaultAPI* | [**PipelineDraftGet**](docs/DefaultAPI.md#pipelinedraftget) | **Get** /webrobot/api/tenant/pipeline-draft | 
*DefaultAPI* | [**PipelineDraftPut**](docs/DefaultAPI.md#pipelinedraftput) | **Put** /webrobot/api/tenant/pipeline-draft | 
*DefaultAPI* | [**Portafoglio**](docs/DefaultAPI.md#portafoglio) | **Get** /webrobot/api/trading/bots/{id}/portfolio | 
*DefaultAPI* | [**Post**](docs/DefaultAPI.md#post) | **Post** /webrobot/api/investor-relations/threads/{id}/messages | 
*DefaultAPI* | [**Post1**](docs/DefaultAPI.md#post1) | **Post** /webrobot/api/public/investor-relations/post | 
*DefaultAPI* | [**ProbeAdapter**](docs/DefaultAPI.md#probeadapter) | **Post** /webrobot/api/admin/cloud-adapters/{providerKey}/probe | 
*DefaultAPI* | [**ProcessYamlExtensions**](docs/DefaultAPI.md#processyamlextensions) | **Post** /webrobot/api/python-extensions/process-yaml | 
*DefaultAPI* | [**ProfileVersions**](docs/DefaultAPI.md#profileversions) | **Get** /webrobot/api/agentic/profiles/{id}/versions | 
*DefaultAPI* | [**PromoteByocTrial**](docs/DefaultAPI.md#promotebyoctrial) | **Post** /webrobot/api/billing/byoc-trial/offers/{id}/promote | 
*DefaultAPI* | [**Provision**](docs/DefaultAPI.md#provision) | **Post** /webrobot/api/byoc/hard-clusters/{id}/provision | 
*DefaultAPI* | [**ProvisionStatus**](docs/DefaultAPI.md#provisionstatus) | **Get** /webrobot/api/byoc/hard-clusters/{id}/provision-status | 
*DefaultAPI* | [**ProxyHealth**](docs/DefaultAPI.md#proxyhealth) | **Get** /webrobot/api/agentic/proxy-health | 
*DefaultAPI* | [**Publish**](docs/DefaultAPI.md#publish) | **Post** /webrobot/api/agentic/marketplace/listings | 
*DefaultAPI* | [**Publish1**](docs/DefaultAPI.md#publish1) | **Post** /webrobot/api/vertical-apps/{slug}/publish | 
*DefaultAPI* | [**PublishDataset**](docs/DefaultAPI.md#publishdataset) | **Post** /webrobot/api/ai-providers/providers/huggingface/datasets/publish | 
*DefaultAPI* | [**PublishModel**](docs/DefaultAPI.md#publishmodel) | **Post** /webrobot/api/ai-providers/providers/huggingface/models/publish | 
*DefaultAPI* | [**PublishSocialPostNow**](docs/DefaultAPI.md#publishsocialpostnow) | **Post** /webrobot/api/social/posts/{id}/publish-now | 
*DefaultAPI* | [**PutDraft**](docs/DefaultAPI.md#putdraft) | **Put** /webrobot/api/vertical-apps/{slug}/draft | 
*DefaultAPI* | [**PutTourState**](docs/DefaultAPI.md#puttourstate) | **Put** /webrobot/api/auth/me/tour | 
*DefaultAPI* | [**Query**](docs/DefaultAPI.md#query) | **Post** /webrobot/api/rag/query | 
*DefaultAPI* | [**QueryDatasetByTask**](docs/DefaultAPI.md#querydatasetbytask) | **Post** /webrobot/api/datasets/query/task/{taskId} | 
*DefaultAPI* | [**QueryImages**](docs/DefaultAPI.md#queryimages) | **Post** /webrobot/api/ean-image-sourcing/{country}/query | 
*DefaultAPI* | [**RagQuery**](docs/DefaultAPI.md#ragquery) | **Post** /webrobot/api/demo/rag/query | 
*DefaultAPI* | [**RagQuery1**](docs/DefaultAPI.md#ragquery1) | **Post** /webrobot/api/tenant/rag/query | 
*DefaultAPI* | [**RagStatus**](docs/DefaultAPI.md#ragstatus) | **Get** /webrobot/api/demo/rag/status | 
*DefaultAPI* | [**RagStatus1**](docs/DefaultAPI.md#ragstatus1) | **Get** /webrobot/api/tenant/rag/status | 
*DefaultAPI* | [**Reactivate**](docs/DefaultAPI.md#reactivate) | **Post** /webrobot/api/byoc/hard-clusters/{id}/reactivate | 
*DefaultAPI* | [**Reconcile**](docs/DefaultAPI.md#reconcile) | **Post** /webrobot/api/sentiment/reconcile | 
*DefaultAPI* | [**RefreshOrganizationsBillingStatus**](docs/DefaultAPI.md#refreshorganizationsbillingstatus) | **Post** /webrobot/api/auth/organizations/billing/refresh | 
*DefaultAPI* | [**Refund**](docs/DefaultAPI.md#refund) | **Post** /webrobot/api/admin/marketplace-billing/charges/{id}/refund | 
*DefaultAPI* | [**Register**](docs/DefaultAPI.md#register) | **Post** /webrobot/api/oauth/register | 
*DefaultAPI* | [**RegisterPlugin**](docs/DefaultAPI.md#registerplugin) | **Post** /webrobot/api/admin/plugin-installations | 
*DefaultAPI* | [**RegisterPythonExtension**](docs/DefaultAPI.md#registerpythonextension) | **Post** /webrobot/api/python-extensions/python-extensions/register | 
*DefaultAPI* | [**RegisterRemote**](docs/DefaultAPI.md#registerremote) | **Post** /webrobot/api/demo/wizard/register-remote | 
*DefaultAPI* | [**RegisterRemote1**](docs/DefaultAPI.md#registerremote1) | **Post** /webrobot/api/tenant/wizard/register-remote | 
*DefaultAPI* | [**RegistraEventi**](docs/DefaultAPI.md#registraeventi) | **Post** /webrobot/api/trading/bots/{id}/events | 
*DefaultAPI* | [**RejectAccessRequest**](docs/DefaultAPI.md#rejectaccessrequest) | **Post** /webrobot/api/investor-relations/access-requests/{id}/reject | 
*DefaultAPI* | [**RejectBundle**](docs/DefaultAPI.md#rejectbundle) | **Post** /webrobot/api/admin/bundles/{id}/reject | 
*DefaultAPI* | [**RejectRefundRequest**](docs/DefaultAPI.md#rejectrefundrequest) | **Post** /webrobot/api/refunds/{id}/reject | 
*DefaultAPI* | [**ReleaseEvent**](docs/DefaultAPI.md#releaseevent) | **Post** /webrobot/api/billing-sync/events/{eventId}/release | 
*DefaultAPI* | [**Reload**](docs/DefaultAPI.md#reload) | **Post** /webrobot/api/tenant-chat/{tenantId}/reload | 
*DefaultAPI* | [**ReloadChat**](docs/DefaultAPI.md#reloadchat) | **Post** /webrobot/api/agentic/chat/reload | 
*DefaultAPI* | [**ReloadPipelines**](docs/DefaultAPI.md#reloadpipelines) | **Post** /webrobot/api/demo/reload-pipelines | 
*DefaultAPI* | [**ReloadPipelines1**](docs/DefaultAPI.md#reloadpipelines1) | **Post** /webrobot/api/tenant/reload-pipelines | 
*DefaultAPI* | [**ReloadPlugins**](docs/DefaultAPI.md#reloadplugins) | **Post** /webrobot/api/admin/plugin-installations/reload | 
*DefaultAPI* | [**Remove**](docs/DefaultAPI.md#remove) | **Delete** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultAPI* | [**Remove1**](docs/DefaultAPI.md#remove1) | **Delete** /webrobot/api/byoc/stacks/{id} | 
*DefaultAPI* | [**RemoveJobFromProject**](docs/DefaultAPI.md#removejobfromproject) | **Delete** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultAPI* | [**ReplyOrgMessage**](docs/DefaultAPI.md#replyorgmessage) | **Post** /webrobot/api/org-messages/threads/{id}/messages | 
*DefaultAPI* | [**ReplySocialInteraction**](docs/DefaultAPI.md#replysocialinteraction) | **Post** /webrobot/api/social/interactions/{id}/reply | 
*DefaultAPI* | [**Report**](docs/DefaultAPI.md#report) | **Post** /webrobot/api/proxy-usage | 
*DefaultAPI* | [**ReportHealth**](docs/DefaultAPI.md#reporthealth) | **Post** /webrobot/api/admin/cloud-adapters/{providerKey}/health | 
*DefaultAPI* | [**RequestAccess**](docs/DefaultAPI.md#requestaccess) | **Post** /webrobot/api/public/investor-relations/request-access | 
*DefaultAPI* | [**RequestLink**](docs/DefaultAPI.md#requestlink) | **Post** /webrobot/api/public/investor-relations/request-link | 
*DefaultAPI* | [**RescheduleEvents**](docs/DefaultAPI.md#rescheduleevents) | **Post** /webrobot/api/streaming/reschedule-events | 
*DefaultAPI* | [**ResendUserInvite**](docs/DefaultAPI.md#resenduserinvite) | **Post** /webrobot/api/auth/user-invites/{id}/resend | 
*DefaultAPI* | [**ResetMfa**](docs/DefaultAPI.md#resetmfa) | **Post** /webrobot/api/auth/users/{id}/mfa/reset | 
*DefaultAPI* | [**ResetPassword**](docs/DefaultAPI.md#resetpassword) | **Post** /webrobot/api/auth/reset-password | 
*DefaultAPI* | [**Resolve**](docs/DefaultAPI.md#resolve) | **Get** /webrobot/api/vertical-apps/runtime/resolve | 
*DefaultAPI* | [**ResolveBranding**](docs/DefaultAPI.md#resolvebranding) | **Get** /webrobot/api/auth/branding/resolve | 
*DefaultAPI* | [**ResolveCaptchaNotification**](docs/DefaultAPI.md#resolvecaptchanotification) | **Post** /webrobot/api/demo/notifications/captcha/{id}/resolve | 
*DefaultAPI* | [**ResolveCaptchaNotification1**](docs/DefaultAPI.md#resolvecaptchanotification1) | **Post** /webrobot/api/tenant/notifications/captcha/{id}/resolve | 
*DefaultAPI* | [**ResolveMarketplaceRecipe**](docs/DefaultAPI.md#resolvemarketplacerecipe) | **Post** /webrobot/api/byoc/hard-clusters/marketplace/resolve | 
*DefaultAPI* | [**ResolveOrganization**](docs/DefaultAPI.md#resolveorganization) | **Get** /webrobot/api/billing-sync/organization | 
*DefaultAPI* | [**ResolveReferralCode**](docs/DefaultAPI.md#resolvereferralcode) | **Get** /webrobot/api/billing/plans/referral/{code} | 
*DefaultAPI* | [**Result**](docs/DefaultAPI.md#result) | **Get** /webrobot/api/hpc/sessions/{credentialId}/executions/{executionId}/result | 
*DefaultAPI* | [**ResumeAgenticSchedule**](docs/DefaultAPI.md#resumeagenticschedule) | **Post** /webrobot/api/agentic/schedule/{name}/resume | 
*DefaultAPI* | [**RevocaLicenzaOrganizzazione**](docs/DefaultAPI.md#revocalicenzaorganizzazione) | **Post** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/revoke | 
*DefaultAPI* | [**RevocaNodoOrganizzazione**](docs/DefaultAPI.md#revocanodoorganizzazione) | **Post** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/nodes/{node}/revoke | 
*DefaultAPI* | [**Revoke**](docs/DefaultAPI.md#revoke) | **Post** /webrobot/api/byoc/hard-clusters/{id}/revoke | 
*DefaultAPI* | [**Revoke1**](docs/DefaultAPI.md#revoke1) | **Post** /webrobot/api/oauth/revoke | 
*DefaultAPI* | [**RevokeJoinKey**](docs/DefaultAPI.md#revokejoinkey) | **Post** /webrobot/api/byoc/hard-clusters/{id}/join-key/revoke | 
*DefaultAPI* | [**RevokeNode**](docs/DefaultAPI.md#revokenode) | **Post** /webrobot/api/byoc/hard-clusters/{id}/nodes/{node}/revoke | 
*DefaultAPI* | [**RevokedTenants**](docs/DefaultAPI.md#revokedtenants) | **Get** /webrobot/api/byoc/hard-clusters/revoked-tenants | 
*DefaultAPI* | [**RiattivaLicenzaOrganizzazione**](docs/DefaultAPI.md#riattivalicenzaorganizzazione) | **Post** /webrobot/api/byoc/hard-clusters/licenses/organizations/{orgId}/reactivate | 
*DefaultAPI* | [**Riavvia**](docs/DefaultAPI.md#riavvia) | **Post** /webrobot/api/trading/bots/{id}/start | 
*DefaultAPI* | [**Richiedi**](docs/DefaultAPI.md#richiedi) | **Post** /webrobot/api/runtimes/request | 
*DefaultAPI* | [**Riporta**](docs/DefaultAPI.md#riporta) | **Post** /webrobot/api/trading/bots/{id}/report | 
*DefaultAPI* | [**Roles**](docs/DefaultAPI.md#roles) | **Get** /webrobot/api/auth/roles | 
*DefaultAPI* | [**Rollup**](docs/DefaultAPI.md#rollup) | **Post** /webrobot/api/admin/stage-usage/rollup | 
*DefaultAPI* | [**RotateSecret**](docs/DefaultAPI.md#rotatesecret) | **Post** /webrobot/api/byoc/hard-clusters/{id}/rotate-secret | 
*DefaultAPI* | [**RunCharges**](docs/DefaultAPI.md#runcharges) | **Post** /webrobot/api/admin/marketplace-billing/run-charges | 
*DefaultAPI* | [**RunDemo**](docs/DefaultAPI.md#rundemo) | **Post** /webrobot/api/demo/agentic/run/{profile-name} | 
*DefaultAPI* | [**RunHealthCheck**](docs/DefaultAPI.md#runhealthcheck) | **Post** /webrobot/api/admin/cloud-adapters/run-health-check | 
*DefaultAPI* | [**RunOrchestrationCharges**](docs/DefaultAPI.md#runorchestrationcharges) | **Post** /webrobot/api/admin/marketplace-billing/run-orchestration-charges | 
*DefaultAPI* | [**RunPayouts**](docs/DefaultAPI.md#runpayouts) | **Post** /webrobot/api/admin/marketplace-billing/run-payouts | 
*DefaultAPI* | [**RunProviderEndpointCharges**](docs/DefaultAPI.md#runproviderendpointcharges) | **Post** /webrobot/api/admin/marketplace-billing/run-provider-endpoint-charges | 
*DefaultAPI* | [**RunRevenueShare**](docs/DefaultAPI.md#runrevenueshare) | **Post** /webrobot/api/admin/agency-billing/run-revenue-share | 
*DefaultAPI* | [**RunnerToken**](docs/DefaultAPI.md#runnertoken) | **Post** /webrobot/api/agentic/{eid}/runner-token | 
*DefaultAPI* | [**RunpodInferenceStatus**](docs/DefaultAPI.md#runpodinferencestatus) | **Get** /webrobot/api/ai-providers/providers/runpod/inference/{jobId} | 
*DefaultAPI* | [**RunpodPrepareStatus**](docs/DefaultAPI.md#runpodpreparestatus) | **Get** /webrobot/api/ai-providers/providers/runpod/prepare/{jobId} | 
*DefaultAPI* | [**Runtime**](docs/DefaultAPI.md#runtime) | **Get** /webrobot/api/strategies/runtime | 
*DefaultAPI* | [**RuntimeList**](docs/DefaultAPI.md#runtimelist) | **Get** /webrobot/api/vertical-apps/runtime/list | 
*DefaultAPI* | [**Save**](docs/DefaultAPI.md#save) | **Put** /webrobot/api/admin/platform-autoscaler/config | 
*DefaultAPI* | [**SaveGeneratedPipeline**](docs/DefaultAPI.md#savegeneratedpipeline) | **Post** /webrobot/api/demo/save-generated-pipeline | 
*DefaultAPI* | [**SaveGeneratedPipeline1**](docs/DefaultAPI.md#savegeneratedpipeline1) | **Post** /webrobot/api/tenant/save-generated-pipeline | 
*DefaultAPI* | [**ScanSweep**](docs/DefaultAPI.md#scansweep) | **Post** /webrobot/api/admin/bundles/scan-sweep | 
*DefaultAPI* | [**Scarica**](docs/DefaultAPI.md#scarica) | **Get** /webrobot/api/runtimes/download/{token} | 
*DefaultAPI* | [**ScheduleAgentic**](docs/DefaultAPI.md#scheduleagentic) | **Post** /webrobot/api/agentic/schedule | 
*DefaultAPI* | [**ScheduleJob**](docs/DefaultAPI.md#schedulejob) | **Post** /webrobot/api/ean-image-sourcing/{country}/schedule | 
*DefaultAPI* | [**ScheduleOrgMessageMeeting**](docs/DefaultAPI.md#scheduleorgmessagemeeting) | **Post** /webrobot/api/org-messages/threads/{id}/meeting | 
*DefaultAPI* | [**SecurityCheckPythonTransform**](docs/DefaultAPI.md#securitycheckpythontransform) | **Post** /webrobot/api/demo/wizard/security-check-python-transform | 
*DefaultAPI* | [**SecurityCheckPythonTransform1**](docs/DefaultAPI.md#securitycheckpythontransform1) | **Post** /webrobot/api/tenant/wizard/security-check-python-transform | 
*DefaultAPI* | [**SelectorCacheGet**](docs/DefaultAPI.md#selectorcacheget) | **Get** /webrobot/api/demo/selector-cache | 
*DefaultAPI* | [**SelectorCacheGet1**](docs/DefaultAPI.md#selectorcacheget1) | **Get** /webrobot/api/tenant/selector-cache | 
*DefaultAPI* | [**SelectorCachePut**](docs/DefaultAPI.md#selectorcacheput) | **Post** /webrobot/api/demo/selector-cache | 
*DefaultAPI* | [**SelectorCachePut1**](docs/DefaultAPI.md#selectorcacheput1) | **Post** /webrobot/api/tenant/selector-cache | 
*DefaultAPI* | [**Send**](docs/DefaultAPI.md#send) | **Post** /webrobot/api/email/send | 
*DefaultAPI* | [**Serve**](docs/DefaultAPI.md#serve) | **Post** /webrobot/api/llm-gateway/deployments | 
*DefaultAPI* | [**ServeDemoApp**](docs/DefaultAPI.md#servedemoapp) | **Get** /webrobot/api/demo/app | 
*DefaultAPI* | [**ServeLogo**](docs/DefaultAPI.md#servelogo) | **Get** /webrobot/api/public/branding/logo/{orgId} | 
*DefaultAPI* | [**ServeStaticFile**](docs/DefaultAPI.md#servestaticfile) | **Get** /webrobot/api/demo/app/{filename} | 
*DefaultAPI* | [**SetAgenticProfileLink**](docs/DefaultAPI.md#setagenticprofilelink) | **Put** /webrobot/api/agents/{agentId}/agentic-profile | 
*DefaultAPI* | [**SetEndCustomer**](docs/DefaultAPI.md#setendcustomer) | **Put** /webrobot/api/projects/id/{projectId}/end-customer | 
*DefaultAPI* | [**SetHfRepoVisibility**](docs/DefaultAPI.md#sethfrepovisibility) | **Put** /webrobot/api/ai-providers/providers/huggingface/{type}/{owner}/{repo}/visibility | 
*DefaultAPI* | [**SetManagingAgency**](docs/DefaultAPI.md#setmanagingagency) | **Post** /webrobot/api/auth/organizations/{id}/managing-agency | 
*DefaultAPI* | [**SetMcpProEnabled**](docs/DefaultAPI.md#setmcpproenabled) | **Put** /webrobot/api/auth/organizations/{id}/mcp-pro | 
*DefaultAPI* | [**SetOrgConnectAccount**](docs/DefaultAPI.md#setorgconnectaccount) | **Put** /webrobot/api/auth/organizations/{id}/connect-account | 
*DefaultAPI* | [**SetProjectSchedule**](docs/DefaultAPI.md#setprojectschedule) | **Put** /webrobot/api/projects/id/{projectId}/schedule | 
*DefaultAPI* | [**SetTenantServiceMode**](docs/DefaultAPI.md#settenantservicemode) | **Post** /webrobot/api/auth/organizations/{id}/service-mode | 
*DefaultAPI* | [**Sign**](docs/DefaultAPI.md#sign) | **Post** /webrobot/api/public/investor-onboarding/sign | 
*DefaultAPI* | [**SocialLeadAds**](docs/DefaultAPI.md#socialleadads) | **Post** /webrobot/api/social/connections/{id}/lead-ads | 
*DefaultAPI* | [**SocialMediaUploadUrl**](docs/DefaultAPI.md#socialmediauploadurl) | **Post** /webrobot/api/social/media/upload-url | 
*DefaultAPI* | [**Start**](docs/DefaultAPI.md#start) | **Post** /webrobot/api/agentic/start | 
*DefaultAPI* | [**Start1**](docs/DefaultAPI.md#start1) | **Post** /webrobot/api/fine-tuning/{id}/start | 
*DefaultAPI* | [**StartExportAll**](docs/DefaultAPI.md#startexportall) | **Get** /webrobot/api/package/export/all | 
*DefaultAPI* | [**StartExportOrganization**](docs/DefaultAPI.md#startexportorganization) | **Get** /webrobot/api/package/export/organization/{organizationId} | 
*DefaultAPI* | [**StartExportOrganizationWithOptions**](docs/DefaultAPI.md#startexportorganizationwithoptions) | **Post** /webrobot/api/package/export/organization/{organizationId} | 
*DefaultAPI* | [**StartExportProject**](docs/DefaultAPI.md#startexportproject) | **Get** /webrobot/api/package/export/id/{projectId} | 
*DefaultAPI* | [**StartImportAll**](docs/DefaultAPI.md#startimportall) | **Get** /webrobot/api/package/import/all | 
*DefaultAPI* | [**StartImportAllWithOptions**](docs/DefaultAPI.md#startimportallwithoptions) | **Post** /webrobot/api/package/import/all | 
*DefaultAPI* | [**StartImportOrganization**](docs/DefaultAPI.md#startimportorganization) | **Get** /webrobot/api/package/import/organization/{organizationId} | 
*DefaultAPI* | [**StartImportOrganizationWithOptions**](docs/DefaultAPI.md#startimportorganizationwithoptions) | **Post** /webrobot/api/package/import/organization/{organizationId} | 
*DefaultAPI* | [**StartImportProject**](docs/DefaultAPI.md#startimportproject) | **Get** /webrobot/api/package/import/id/{projectId} | 
*DefaultAPI* | [**StartImportProjectWithOptions**](docs/DefaultAPI.md#startimportprojectwithoptions) | **Post** /webrobot/api/package/import/id/{projectId} | 
*DefaultAPI* | [**StartInference**](docs/DefaultAPI.md#startinference) | **Post** /webrobot/api/ai-providers/providers/eurohpc/inference | 
*DefaultAPI* | [**StartRunpodInference**](docs/DefaultAPI.md#startrunpodinference) | **Post** /webrobot/api/ai-providers/providers/runpod/inference | 
*DefaultAPI* | [**StartRunpodPrepare**](docs/DefaultAPI.md#startrunpodprepare) | **Post** /webrobot/api/ai-providers/providers/runpod/prepare | 
*DefaultAPI* | [**StartSocialOAuth**](docs/DefaultAPI.md#startsocialoauth) | **Post** /webrobot/api/social/connections/oauth/start | 
*DefaultAPI* | [**StartTask**](docs/DefaultAPI.md#starttask) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/start | 
*DefaultAPI* | [**StartTraining**](docs/DefaultAPI.md#starttraining) | **Post** /webrobot/api/ai-providers/providers/{provider}/training | 
*DefaultAPI* | [**Stats**](docs/DefaultAPI.md#stats) | **Get** /webrobot/api/bugs/stats | 
*DefaultAPI* | [**Status**](docs/DefaultAPI.md#status) | **Get** /webrobot/api/agentic/{eid} | 
*DefaultAPI* | [**Status1**](docs/DefaultAPI.md#status1) | **Get** /webrobot/api/hpc/sessions/{credentialId} | 
*DefaultAPI* | [**Status2**](docs/DefaultAPI.md#status2) | **Get** /webrobot/api/rag/status | 
*DefaultAPI* | [**Stop**](docs/DefaultAPI.md#stop) | **Delete** /webrobot/api/llm-gateway/deployments/{executionId} | 
*DefaultAPI* | [**StopJob**](docs/DefaultAPI.md#stopjob) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/stop | 
*DefaultAPI* | [**StopTask**](docs/DefaultAPI.md#stoptask) | **Post** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId}/stop | 
*DefaultAPI* | [**Storage**](docs/DefaultAPI.md#storage) | **Get** /webrobot/api/credits/storage | 
*DefaultAPI* | [**StorageRoutes**](docs/DefaultAPI.md#storageroutes) | **Get** /webrobot/api/cloud-credentials/storage-routes | 
*DefaultAPI* | [**StrumentiConsentiti**](docs/DefaultAPI.md#strumenticonsentiti) | **Get** /webrobot/api/trading/bots/allowed | 
*DefaultAPI* | [**Submit**](docs/DefaultAPI.md#submit) | **Post** /webrobot/api/bugs | 
*DefaultAPI* | [**SubmitAnswer**](docs/DefaultAPI.md#submitanswer) | **Post** /webrobot/api/demo/hitl/{id}/answer | 
*DefaultAPI* | [**SuggestStages**](docs/DefaultAPI.md#suggeststages) | **Post** /webrobot/api/demo/wizard/suggest | 
*DefaultAPI* | [**SuggestStages1**](docs/DefaultAPI.md#suggeststages1) | **Post** /webrobot/api/tenant/wizard/suggest | 
*DefaultAPI* | [**Summary**](docs/DefaultAPI.md#summary) | **Get** /webrobot/api/cap-table/summary | 
*DefaultAPI* | [**SyncPlanToStripe**](docs/DefaultAPI.md#syncplantostripe) | **Post** /webrobot/api/billing/plans/{id}/stripe-sync | 
*DefaultAPI* | [**SyncSocialPost**](docs/DefaultAPI.md#syncsocialpost) | **Post** /webrobot/api/social/posts/{id}/sync | 
*DefaultAPI* | [**Test**](docs/DefaultAPI.md#test) | **Get** /webrobot/api/categories/test | 
*DefaultAPI* | [**Test1**](docs/DefaultAPI.md#test1) | **Get** /webrobot/api/projects/test | 
*DefaultAPI* | [**TestCloudCredential**](docs/DefaultAPI.md#testcloudcredential) | **Post** /webrobot/api/cloud-credentials/test | 
*DefaultAPI* | [**TestSocialAutomation**](docs/DefaultAPI.md#testsocialautomation) | **Post** /webrobot/api/social/automations/{id}/test | 
*DefaultAPI* | [**TestSocialConnection**](docs/DefaultAPI.md#testsocialconnection) | **Post** /webrobot/api/social/connections/{id}/test | 
*DefaultAPI* | [**Thread**](docs/DefaultAPI.md#thread) | **Get** /webrobot/api/investor-relations/threads/{id} | 
*DefaultAPI* | [**Thread1**](docs/DefaultAPI.md#thread1) | **Post** /webrobot/api/public/investor-relations/thread | 
*DefaultAPI* | [**Threads**](docs/DefaultAPI.md#threads) | **Get** /webrobot/api/investor-relations/threads | 
*DefaultAPI* | [**Timeseries**](docs/DefaultAPI.md#timeseries) | **Get** /webrobot/api/sentiment/timeseries | 
*DefaultAPI* | [**Token**](docs/DefaultAPI.md#token) | **Post** /webrobot/api/llm-gateway/token | 
*DefaultAPI* | [**Token1**](docs/DefaultAPI.md#token1) | **Post** /webrobot/api/oauth/token | 
*DefaultAPI* | [**TopEntities**](docs/DefaultAPI.md#topentities) | **Get** /webrobot/api/sentiment/entities/top | 
*DefaultAPI* | [**Transfer**](docs/DefaultAPI.md#transfer) | **Post** /webrobot/api/vertical-apps/{slug}/transfer | 
*DefaultAPI* | [**Triage**](docs/DefaultAPI.md#triage) | **Post** /webrobot/api/bugs/{id}/triage | 
*DefaultAPI* | [**Trigger**](docs/DefaultAPI.md#trigger) | **Post** /webrobot/api/agentic/trigger | 
*DefaultAPI* | [**Unassign**](docs/DefaultAPI.md#unassign) | **Delete** /webrobot/api/projects/id/{projectId}/assignees/{userId} | 
*DefaultAPI* | [**UnassignUserFromOrganization**](docs/DefaultAPI.md#unassignuserfromorganization) | **Post** /webrobot/api/auth/organizations/{id}/unassign-user | 
*DefaultAPI* | [**Update**](docs/DefaultAPI.md#update) | **Put** /webrobot/api/blog/posts/{id} | 
*DefaultAPI* | [**Update1**](docs/DefaultAPI.md#update1) | **Put** /webrobot/api/byoc/hard-clusters/{id} | 
*DefaultAPI* | [**Update2**](docs/DefaultAPI.md#update2) | **Put** /webrobot/api/byoc/stacks/{id} | 
*DefaultAPI* | [**Update3**](docs/DefaultAPI.md#update3) | **Put** /webrobot/api/end-customers/{id} | 
*DefaultAPI* | [**Update4**](docs/DefaultAPI.md#update4) | **Put** /api/strapi-tables/{table}/{id} | 
*DefaultAPI* | [**Update5**](docs/DefaultAPI.md#update5) | **Put** /webrobot/api/strategies/{id} | 
*DefaultAPI* | [**Update6**](docs/DefaultAPI.md#update6) | **Put** /webrobot/api/auth/users/{id} | 
*DefaultAPI* | [**UpdateAdapter**](docs/DefaultAPI.md#updateadapter) | **Put** /webrobot/api/admin/cloud-adapters/{providerKey} | 
*DefaultAPI* | [**UpdateAgent**](docs/DefaultAPI.md#updateagent) | **Put** /webrobot/api/agents/{categoryId}/{agentId} | 
*DefaultAPI* | [**UpdateAgentPythonExtensions**](docs/DefaultAPI.md#updateagentpythonextensions) | **Post** /webrobot/api/python-extensions/agents/{agentId}/python-extensions | 
*DefaultAPI* | [**UpdateAnalyticsReport**](docs/DefaultAPI.md#updateanalyticsreport) | **Put** /webrobot/api/analytics/reports/{id} | 
*DefaultAPI* | [**UpdateAssistantSettings**](docs/DefaultAPI.md#updateassistantsettings) | **Post** /webrobot/api/investor-relations/assistant | 
*DefaultAPI* | [**UpdateBilling**](docs/DefaultAPI.md#updatebilling) | **Put** /webrobot/api/billing-sync/organization/{id}/billing | 
*DefaultAPI* | [**UpdateBillingPlan**](docs/DefaultAPI.md#updatebillingplan) | **Put** /webrobot/api/billing/plans/{id} | 
*DefaultAPI* | [**UpdateByocSoftPreferences**](docs/DefaultAPI.md#updatebyocsoftpreferences) | **Put** /webrobot/api/auth/organizations/{id}/byoc-soft | 
*DefaultAPI* | [**UpdateCategory**](docs/DefaultAPI.md#updatecategory) | **Put** /webrobot/api/categories/id/{categoryId} | 
*DefaultAPI* | [**UpdateCloudCredential**](docs/DefaultAPI.md#updatecloudcredential) | **Put** /webrobot/api/cloud-credentials/id/{credentialId} | 
*DefaultAPI* | [**UpdateDataset**](docs/DefaultAPI.md#updatedataset) | **Put** /webrobot/api/datasets/{datasetId} | 
*DefaultAPI* | [**UpdateInstallation**](docs/DefaultAPI.md#updateinstallation) | **Put** /webrobot/api/admin/plugin-installations/{id} | 
*DefaultAPI* | [**UpdateJob**](docs/DefaultAPI.md#updatejob) | **Put** /webrobot/api/projects/id/{projectId}/jobs/{jobId} | 
*DefaultAPI* | [**UpdateJobById**](docs/DefaultAPI.md#updatejobbyid) | **Put** /webrobot/api/jobs/{jobId} | 
*DefaultAPI* | [**UpdateMcpServer**](docs/DefaultAPI.md#updatemcpserver) | **Put** /webrobot/api/agentic/mcp-servers/{id} | 
*DefaultAPI* | [**UpdateMember**](docs/DefaultAPI.md#updatemember) | **Post** /webrobot/api/investor-relations/members/{id} | 
*DefaultAPI* | [**UpdateOrganization**](docs/DefaultAPI.md#updateorganization) | **Put** /webrobot/api/auth/organizations/{id} | 
*DefaultAPI* | [**UpdateOrganizationBranding**](docs/DefaultAPI.md#updateorganizationbranding) | **Put** /webrobot/api/auth/organizations/{id}/branding | 
*DefaultAPI* | [**UpdateOrganizationPricing**](docs/DefaultAPI.md#updateorganizationpricing) | **Put** /webrobot/api/auth/organizations/{id}/pricing | 
*DefaultAPI* | [**UpdateProfile**](docs/DefaultAPI.md#updateprofile) | **Put** /webrobot/api/agentic/profiles/{id} | 
*DefaultAPI* | [**UpdateProject**](docs/DefaultAPI.md#updateproject) | **Put** /webrobot/api/projects/id/{projectId} | 
*DefaultAPI* | [**UpdatePythonExtension**](docs/DefaultAPI.md#updatepythonextension) | **Put** /webrobot/api/python-extensions/python-extensions/{extensionId} | 
*DefaultAPI* | [**UpdateRound**](docs/DefaultAPI.md#updateround) | **Put** /webrobot/api/investor-onboarding/rounds/{id} | 
*DefaultAPI* | [**UpdateSocialAutomation**](docs/DefaultAPI.md#updatesocialautomation) | **Patch** /webrobot/api/social/automations/{id} | 
*DefaultAPI* | [**UpdateSocialChatbot**](docs/DefaultAPI.md#updatesocialchatbot) | **Patch** /webrobot/api/social/chatbots/{id} | 
*DefaultAPI* | [**UpdateSocialConnection**](docs/DefaultAPI.md#updatesocialconnection) | **Patch** /webrobot/api/social/connections/{id} | 
*DefaultAPI* | [**UpdateSocialInteraction**](docs/DefaultAPI.md#updatesocialinteraction) | **Patch** /webrobot/api/social/interactions/{id} | 
*DefaultAPI* | [**UpdateSocialPost**](docs/DefaultAPI.md#updatesocialpost) | **Patch** /webrobot/api/social/posts/{id} | 
*DefaultAPI* | [**UpdateTask**](docs/DefaultAPI.md#updatetask) | **Put** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/tasks/{taskId} | 
*DefaultAPI* | [**UpdateUserInvite**](docs/DefaultAPI.md#updateuserinvite) | **Put** /webrobot/api/auth/user-invites/{id} | 
*DefaultAPI* | [**UpdateVersion**](docs/DefaultAPI.md#updateversion) | **Put** /webrobot/api/admin/etl-library-versions/id/{id} | 
*DefaultAPI* | [**Upload**](docs/DefaultAPI.md#upload) | **Post** /webrobot/api/blog/media | 
*DefaultAPI* | [**UploadCsv**](docs/DefaultAPI.md#uploadcsv) | **Post** /webrobot/api/ean-image-sourcing/{country}/upload | 
*DefaultAPI* | [**UploadDataset**](docs/DefaultAPI.md#uploaddataset) | **Post** /webrobot/api/demo/upload-dataset/{pipeline-name} | 
*DefaultAPI* | [**UploadDataset1**](docs/DefaultAPI.md#uploaddataset1) | **Post** /webrobot/api/tenant/upload-dataset/{pipeline-name} | 
*DefaultAPI* | [**UploadDataset2**](docs/DefaultAPI.md#uploaddataset2) | **Post** /webrobot/api/ai-providers/providers/{provider}/datasets | 
*DefaultAPI* | [**UploadDatasetFile**](docs/DefaultAPI.md#uploaddatasetfile) | **Post** /webrobot/api/datasets/upload | 
*DefaultAPI* | [**UploadDatasetJson**](docs/DefaultAPI.md#uploaddatasetjson) | **Post** /webrobot/api/datasets/upload-json | 
*DefaultAPI* | [**UploadFile**](docs/DefaultAPI.md#uploadfile) | **Post** /webrobot/api/package/upload | 
*DefaultAPI* | [**UploadLogo**](docs/DefaultAPI.md#uploadlogo) | **Post** /webrobot/api/auth/organizations/{id}/logo | 
*DefaultAPI* | [**UploadPlugin**](docs/DefaultAPI.md#uploadplugin) | **Post** /webrobot/api/admin/plugins/upload | 
*DefaultAPI* | [**Upsert**](docs/DefaultAPI.md#upsert) | **Post** /webrobot/api/catalog/templates | 
*DefaultAPI* | [**Upsert1**](docs/DefaultAPI.md#upsert1) | **Post** /webrobot/api/catalog/sources | 
*DefaultAPI* | [**Upsert2**](docs/DefaultAPI.md#upsert2) | **Put** /webrobot/api/vertical-catalog/admin/{slug} | 
*DefaultAPI* | [**Usage**](docs/DefaultAPI.md#usage) | **Get** /webrobot/api/credits/usage | 
*DefaultAPI* | [**Usage1**](docs/DefaultAPI.md#usage1) | **Get** /webrobot/api/llm-gateway/usage | 
*DefaultAPI* | [**Usage2**](docs/DefaultAPI.md#usage2) | **Post** /webrobot/api/vertical-apps/runtime/usage | 
*DefaultAPI* | [**Validate**](docs/DefaultAPI.md#validate) | **Post** /webrobot/api/manifest/validate | 
*DefaultAPI* | [**ValidateHetznerToken**](docs/DefaultAPI.md#validatehetznertoken) | **Post** /webrobot/api/demo/agentic/byoc/validate-hetzner-token | 
*DefaultAPI* | [**ValidatePythonExtension**](docs/DefaultAPI.md#validatepythonextension) | **Post** /webrobot/api/python-extensions/validate | 
*DefaultAPI* | [**ValidatePythonTransform**](docs/DefaultAPI.md#validatepythontransform) | **Post** /webrobot/api/demo/wizard/validate-python-transform | 
*DefaultAPI* | [**ValidatePythonTransform1**](docs/DefaultAPI.md#validatepythontransform1) | **Post** /webrobot/api/tenant/wizard/validate-python-transform | 
*DefaultAPI* | [**VmSizes**](docs/DefaultAPI.md#vmsizes) | **Get** /webrobot/api/credits/vm-sizes | 
*DefaultAPI* | [**WaitForExecution**](docs/DefaultAPI.md#waitforexecution) | **Get** /webrobot/api/projects/id/{projectId}/jobs/{jobId}/executions/{executionId}/wait | 
*DefaultAPI* | [**WebSearch**](docs/DefaultAPI.md#websearch) | **Get** /webrobot/api/demo/search | 
*DefaultAPI* | [**WebSearch1**](docs/DefaultAPI.md#websearch1) | **Get** /webrobot/api/tenant/search | 
*DefaultAPI* | [**Withdraw**](docs/DefaultAPI.md#withdraw) | **Post** /webrobot/api/investor-onboarding/investors/{id}/withdraw | 
*DefaultAPI* | [**WithdrawByocTrial**](docs/DefaultAPI.md#withdrawbyoctrial) | **Post** /webrobot/api/billing/byoc-trial/offers/{id}/withdraw | 
*DefaultAPI* | [**WizardConsolidateSelectors**](docs/DefaultAPI.md#wizardconsolidateselectors) | **Post** /webrobot/api/demo/wizard/consolidate-selectors | 
*DefaultAPI* | [**WizardConsolidateSelectors1**](docs/DefaultAPI.md#wizardconsolidateselectors1) | **Post** /webrobot/api/tenant/wizard/consolidate-selectors | 
*DefaultAPI* | [**WizardIframeProxy**](docs/DefaultAPI.md#wizardiframeproxy) | **Get** /webrobot/api/demo/wizard/iframe/{sessionId}/{path} | 
*DefaultAPI* | [**WizardIframeProxy1**](docs/DefaultAPI.md#wizardiframeproxy1) | **Get** /webrobot/api/tenant/wizard/iframe/{sessionId}/{path} | 
*DefaultAPI* | [**WizardInferActions**](docs/DefaultAPI.md#wizardinferactions) | **Post** /webrobot/api/demo/wizard/infer-actions | 
*DefaultAPI* | [**WizardInferActions1**](docs/DefaultAPI.md#wizardinferactions1) | **Post** /webrobot/api/tenant/wizard/infer-actions | 
*DefaultAPI* | [**WizardInferBodySelector**](docs/DefaultAPI.md#wizardinferbodyselector) | **Post** /webrobot/api/demo/wizard/infer-body-selector | 
*DefaultAPI* | [**WizardInferBodySelector1**](docs/DefaultAPI.md#wizardinferbodyselector1) | **Post** /webrobot/api/tenant/wizard/infer-body-selector | 
*DefaultAPI* | [**WizardInferFields**](docs/DefaultAPI.md#wizardinferfields) | **Post** /webrobot/api/demo/wizard/infer-fields | 
*DefaultAPI* | [**WizardInferFields1**](docs/DefaultAPI.md#wizardinferfields1) | **Post** /webrobot/api/tenant/wizard/infer-fields | 
*DefaultAPI* | [**WizardInferOddsStructure**](docs/DefaultAPI.md#wizardinferoddsstructure) | **Post** /webrobot/api/demo/wizard/infer-odds-structure | 
*DefaultAPI* | [**WizardInferOddsStructure1**](docs/DefaultAPI.md#wizardinferoddsstructure1) | **Post** /webrobot/api/tenant/wizard/infer-odds-structure | 
*DefaultAPI* | [**WizardInferSegment**](docs/DefaultAPI.md#wizardinfersegment) | **Post** /webrobot/api/demo/wizard/infer-segment | 
*DefaultAPI* | [**WizardInferSegment1**](docs/DefaultAPI.md#wizardinfersegment1) | **Post** /webrobot/api/tenant/wizard/infer-segment | 
*DefaultAPI* | [**WizardInferSelector**](docs/DefaultAPI.md#wizardinferselector) | **Post** /webrobot/api/demo/wizard/infer-selector | 
*DefaultAPI* | [**WizardInferSelector1**](docs/DefaultAPI.md#wizardinferselector1) | **Post** /webrobot/api/tenant/wizard/infer-selector | 
*DefaultAPI* | [**WizardProxy**](docs/DefaultAPI.md#wizardproxy) | **Get** /webrobot/api/demo/wizard/proxy | 
*DefaultAPI* | [**WizardProxy1**](docs/DefaultAPI.md#wizardproxy1) | **Get** /webrobot/api/tenant/wizard/proxy | 
*DefaultAPI* | [**WizardRelaxSelectors**](docs/DefaultAPI.md#wizardrelaxselectors) | **Post** /webrobot/api/demo/wizard/relax-selectors | 
*DefaultAPI* | [**WizardRelaxSelectors1**](docs/DefaultAPI.md#wizardrelaxselectors1) | **Post** /webrobot/api/tenant/wizard/relax-selectors | 
*DefaultAPI* | [**WizardSuggestFieldNames**](docs/DefaultAPI.md#wizardsuggestfieldnames) | **Post** /webrobot/api/demo/wizard/suggest-field-names | 
*DefaultAPI* | [**WizardSuggestFieldNames1**](docs/DefaultAPI.md#wizardsuggestfieldnames1) | **Post** /webrobot/api/tenant/wizard/suggest-field-names | 
*DefaultAPI* | [**WizardValidate**](docs/DefaultAPI.md#wizardvalidate) | **Post** /webrobot/api/demo/wizard/validate | 
*DefaultAPI* | [**WizardValidate1**](docs/DefaultAPI.md#wizardvalidate1) | **Post** /webrobot/api/tenant/wizard/validate | 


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


## Documentation For Authorization


Authentication schemes defined for the API:
### ApiKey

- **Type**: API key
- **API key parameter name**: X-API-Key
- **Location**: HTTP header

Note, each API key must be added to a map of `map[string]APIKey` where the key is: ApiKey and passed in as the auth context for each request.

Example

```go
auth := context.WithValue(
		context.Background(),
		webrobot.ContextAPIKeys,
		map[string]webrobot.APIKey{
			"ApiKey": {Key: "API_KEY_STRING"},
		},
	)
r, err := client.Service.Operation(auth, args)
```

### Session

- **Type**: HTTP Bearer token authentication

Example

```go
auth := context.WithValue(context.Background(), webrobot.ContextAccessToken, "BEARER_TOKEN_STRING")
r, err := client.Service.Operation(auth, args)
```
