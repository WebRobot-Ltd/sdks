# BugReport

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | Pointer to **int64** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 
**ReporterUserId** | Pointer to **string** |  | [optional] 
**Area** | Pointer to **string** |  | [optional] 
**Severity** | Pointer to **string** |  | [optional] 
**Title** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **string** |  | [optional] 
**StepsToRepro** | Pointer to **string** |  | [optional] 
**Expected** | Pointer to **string** |  | [optional] 
**Actual** | Pointer to **string** |  | [optional] 
**Context** | Pointer to **string** |  | [optional] 
**Attachments** | Pointer to **string** |  | [optional] 
**Status** | Pointer to **string** |  | [optional] 
**Assignee** | Pointer to **string** |  | [optional] 
**ResolutionNote** | Pointer to **string** |  | [optional] 
**FixLink** | Pointer to **string** |  | [optional] 
**CreatedAt** | Pointer to **time.Time** |  | [optional] 
**UpdatedAt** | Pointer to **time.Time** |  | [optional] 

## Methods

### NewBugReport

`func NewBugReport() *BugReport`

NewBugReport instantiates a new BugReport object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBugReportWithDefaults

`func NewBugReportWithDefaults() *BugReport`

NewBugReportWithDefaults instantiates a new BugReport object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *BugReport) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *BugReport) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *BugReport) SetId(v int64)`

SetId sets Id field to given value.

### HasId

`func (o *BugReport) HasId() bool`

HasId returns a boolean if a field has been set.

### GetOrganizationId

`func (o *BugReport) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *BugReport) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *BugReport) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *BugReport) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetReporterUserId

`func (o *BugReport) GetReporterUserId() string`

GetReporterUserId returns the ReporterUserId field if non-nil, zero value otherwise.

### GetReporterUserIdOk

`func (o *BugReport) GetReporterUserIdOk() (*string, bool)`

GetReporterUserIdOk returns a tuple with the ReporterUserId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetReporterUserId

`func (o *BugReport) SetReporterUserId(v string)`

SetReporterUserId sets ReporterUserId field to given value.

### HasReporterUserId

`func (o *BugReport) HasReporterUserId() bool`

HasReporterUserId returns a boolean if a field has been set.

### GetArea

`func (o *BugReport) GetArea() string`

GetArea returns the Area field if non-nil, zero value otherwise.

### GetAreaOk

`func (o *BugReport) GetAreaOk() (*string, bool)`

GetAreaOk returns a tuple with the Area field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetArea

`func (o *BugReport) SetArea(v string)`

SetArea sets Area field to given value.

### HasArea

`func (o *BugReport) HasArea() bool`

HasArea returns a boolean if a field has been set.

### GetSeverity

`func (o *BugReport) GetSeverity() string`

GetSeverity returns the Severity field if non-nil, zero value otherwise.

### GetSeverityOk

`func (o *BugReport) GetSeverityOk() (*string, bool)`

GetSeverityOk returns a tuple with the Severity field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSeverity

`func (o *BugReport) SetSeverity(v string)`

SetSeverity sets Severity field to given value.

### HasSeverity

`func (o *BugReport) HasSeverity() bool`

HasSeverity returns a boolean if a field has been set.

### GetTitle

`func (o *BugReport) GetTitle() string`

GetTitle returns the Title field if non-nil, zero value otherwise.

### GetTitleOk

`func (o *BugReport) GetTitleOk() (*string, bool)`

GetTitleOk returns a tuple with the Title field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTitle

`func (o *BugReport) SetTitle(v string)`

SetTitle sets Title field to given value.

### HasTitle

`func (o *BugReport) HasTitle() bool`

HasTitle returns a boolean if a field has been set.

### GetDescription

`func (o *BugReport) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *BugReport) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *BugReport) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *BugReport) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### GetStepsToRepro

`func (o *BugReport) GetStepsToRepro() string`

GetStepsToRepro returns the StepsToRepro field if non-nil, zero value otherwise.

### GetStepsToReproOk

`func (o *BugReport) GetStepsToReproOk() (*string, bool)`

GetStepsToReproOk returns a tuple with the StepsToRepro field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStepsToRepro

`func (o *BugReport) SetStepsToRepro(v string)`

SetStepsToRepro sets StepsToRepro field to given value.

### HasStepsToRepro

`func (o *BugReport) HasStepsToRepro() bool`

HasStepsToRepro returns a boolean if a field has been set.

### GetExpected

`func (o *BugReport) GetExpected() string`

GetExpected returns the Expected field if non-nil, zero value otherwise.

### GetExpectedOk

`func (o *BugReport) GetExpectedOk() (*string, bool)`

GetExpectedOk returns a tuple with the Expected field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExpected

`func (o *BugReport) SetExpected(v string)`

SetExpected sets Expected field to given value.

### HasExpected

`func (o *BugReport) HasExpected() bool`

HasExpected returns a boolean if a field has been set.

### GetActual

`func (o *BugReport) GetActual() string`

GetActual returns the Actual field if non-nil, zero value otherwise.

### GetActualOk

`func (o *BugReport) GetActualOk() (*string, bool)`

GetActualOk returns a tuple with the Actual field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetActual

`func (o *BugReport) SetActual(v string)`

SetActual sets Actual field to given value.

### HasActual

`func (o *BugReport) HasActual() bool`

HasActual returns a boolean if a field has been set.

### GetContext

`func (o *BugReport) GetContext() string`

GetContext returns the Context field if non-nil, zero value otherwise.

### GetContextOk

`func (o *BugReport) GetContextOk() (*string, bool)`

GetContextOk returns a tuple with the Context field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContext

`func (o *BugReport) SetContext(v string)`

SetContext sets Context field to given value.

### HasContext

`func (o *BugReport) HasContext() bool`

HasContext returns a boolean if a field has been set.

### GetAttachments

`func (o *BugReport) GetAttachments() string`

GetAttachments returns the Attachments field if non-nil, zero value otherwise.

### GetAttachmentsOk

`func (o *BugReport) GetAttachmentsOk() (*string, bool)`

GetAttachmentsOk returns a tuple with the Attachments field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAttachments

`func (o *BugReport) SetAttachments(v string)`

SetAttachments sets Attachments field to given value.

### HasAttachments

`func (o *BugReport) HasAttachments() bool`

HasAttachments returns a boolean if a field has been set.

### GetStatus

`func (o *BugReport) GetStatus() string`

GetStatus returns the Status field if non-nil, zero value otherwise.

### GetStatusOk

`func (o *BugReport) GetStatusOk() (*string, bool)`

GetStatusOk returns a tuple with the Status field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStatus

`func (o *BugReport) SetStatus(v string)`

SetStatus sets Status field to given value.

### HasStatus

`func (o *BugReport) HasStatus() bool`

HasStatus returns a boolean if a field has been set.

### GetAssignee

`func (o *BugReport) GetAssignee() string`

GetAssignee returns the Assignee field if non-nil, zero value otherwise.

### GetAssigneeOk

`func (o *BugReport) GetAssigneeOk() (*string, bool)`

GetAssigneeOk returns a tuple with the Assignee field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAssignee

`func (o *BugReport) SetAssignee(v string)`

SetAssignee sets Assignee field to given value.

### HasAssignee

`func (o *BugReport) HasAssignee() bool`

HasAssignee returns a boolean if a field has been set.

### GetResolutionNote

`func (o *BugReport) GetResolutionNote() string`

GetResolutionNote returns the ResolutionNote field if non-nil, zero value otherwise.

### GetResolutionNoteOk

`func (o *BugReport) GetResolutionNoteOk() (*string, bool)`

GetResolutionNoteOk returns a tuple with the ResolutionNote field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetResolutionNote

`func (o *BugReport) SetResolutionNote(v string)`

SetResolutionNote sets ResolutionNote field to given value.

### HasResolutionNote

`func (o *BugReport) HasResolutionNote() bool`

HasResolutionNote returns a boolean if a field has been set.

### GetFixLink

`func (o *BugReport) GetFixLink() string`

GetFixLink returns the FixLink field if non-nil, zero value otherwise.

### GetFixLinkOk

`func (o *BugReport) GetFixLinkOk() (*string, bool)`

GetFixLinkOk returns a tuple with the FixLink field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFixLink

`func (o *BugReport) SetFixLink(v string)`

SetFixLink sets FixLink field to given value.

### HasFixLink

`func (o *BugReport) HasFixLink() bool`

HasFixLink returns a boolean if a field has been set.

### GetCreatedAt

`func (o *BugReport) GetCreatedAt() time.Time`

GetCreatedAt returns the CreatedAt field if non-nil, zero value otherwise.

### GetCreatedAtOk

`func (o *BugReport) GetCreatedAtOk() (*time.Time, bool)`

GetCreatedAtOk returns a tuple with the CreatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedAt

`func (o *BugReport) SetCreatedAt(v time.Time)`

SetCreatedAt sets CreatedAt field to given value.

### HasCreatedAt

`func (o *BugReport) HasCreatedAt() bool`

HasCreatedAt returns a boolean if a field has been set.

### GetUpdatedAt

`func (o *BugReport) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *BugReport) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *BugReport) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *BugReport) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


