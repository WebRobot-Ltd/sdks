# AskPayload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Question** | Pointer to **string** |  | [optional] 
**Context** | Pointer to **string** |  | [optional] 
**Channel** | Pointer to **string** |  | [optional] 
**TimeoutSec** | Pointer to **int32** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 

## Methods

### NewAskPayload

`func NewAskPayload() *AskPayload`

NewAskPayload instantiates a new AskPayload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewAskPayloadWithDefaults

`func NewAskPayloadWithDefaults() *AskPayload`

NewAskPayloadWithDefaults instantiates a new AskPayload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetQuestion

`func (o *AskPayload) GetQuestion() string`

GetQuestion returns the Question field if non-nil, zero value otherwise.

### GetQuestionOk

`func (o *AskPayload) GetQuestionOk() (*string, bool)`

GetQuestionOk returns a tuple with the Question field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetQuestion

`func (o *AskPayload) SetQuestion(v string)`

SetQuestion sets Question field to given value.

### HasQuestion

`func (o *AskPayload) HasQuestion() bool`

HasQuestion returns a boolean if a field has been set.

### GetContext

`func (o *AskPayload) GetContext() string`

GetContext returns the Context field if non-nil, zero value otherwise.

### GetContextOk

`func (o *AskPayload) GetContextOk() (*string, bool)`

GetContextOk returns a tuple with the Context field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContext

`func (o *AskPayload) SetContext(v string)`

SetContext sets Context field to given value.

### HasContext

`func (o *AskPayload) HasContext() bool`

HasContext returns a boolean if a field has been set.

### GetChannel

`func (o *AskPayload) GetChannel() string`

GetChannel returns the Channel field if non-nil, zero value otherwise.

### GetChannelOk

`func (o *AskPayload) GetChannelOk() (*string, bool)`

GetChannelOk returns a tuple with the Channel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannel

`func (o *AskPayload) SetChannel(v string)`

SetChannel sets Channel field to given value.

### HasChannel

`func (o *AskPayload) HasChannel() bool`

HasChannel returns a boolean if a field has been set.

### GetTimeoutSec

`func (o *AskPayload) GetTimeoutSec() int32`

GetTimeoutSec returns the TimeoutSec field if non-nil, zero value otherwise.

### GetTimeoutSecOk

`func (o *AskPayload) GetTimeoutSecOk() (*int32, bool)`

GetTimeoutSecOk returns a tuple with the TimeoutSec field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTimeoutSec

`func (o *AskPayload) SetTimeoutSec(v int32)`

SetTimeoutSec sets TimeoutSec field to given value.

### HasTimeoutSec

`func (o *AskPayload) HasTimeoutSec() bool`

HasTimeoutSec returns a boolean if a field has been set.

### GetOrganizationId

`func (o *AskPayload) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *AskPayload) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *AskPayload) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *AskPayload) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


