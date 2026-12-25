# ChatHostPayload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**OrganizationId** | Pointer to **string** |  | [optional] 
**Action** | Pointer to **string** |  | [optional] 

## Methods

### NewChatHostPayload

`func NewChatHostPayload() *ChatHostPayload`

NewChatHostPayload instantiates a new ChatHostPayload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewChatHostPayloadWithDefaults

`func NewChatHostPayloadWithDefaults() *ChatHostPayload`

NewChatHostPayloadWithDefaults instantiates a new ChatHostPayload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetOrganizationId

`func (o *ChatHostPayload) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *ChatHostPayload) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *ChatHostPayload) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *ChatHostPayload) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetAction

`func (o *ChatHostPayload) GetAction() string`

GetAction returns the Action field if non-nil, zero value otherwise.

### GetActionOk

`func (o *ChatHostPayload) GetActionOk() (*string, bool)`

GetActionOk returns a tuple with the Action field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAction

`func (o *ChatHostPayload) SetAction(v string)`

SetAction sets Action field to given value.

### HasAction

`func (o *ChatHostPayload) HasAction() bool`

HasAction returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


