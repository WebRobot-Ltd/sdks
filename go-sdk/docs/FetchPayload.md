# FetchPayload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Folder** | Pointer to **string** |  | [optional] 
**Limit** | Pointer to **int32** |  | [optional] 
**UnreadOnly** | Pointer to **bool** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 

## Methods

### NewFetchPayload

`func NewFetchPayload() *FetchPayload`

NewFetchPayload instantiates a new FetchPayload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewFetchPayloadWithDefaults

`func NewFetchPayloadWithDefaults() *FetchPayload`

NewFetchPayloadWithDefaults instantiates a new FetchPayload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetFolder

`func (o *FetchPayload) GetFolder() string`

GetFolder returns the Folder field if non-nil, zero value otherwise.

### GetFolderOk

`func (o *FetchPayload) GetFolderOk() (*string, bool)`

GetFolderOk returns a tuple with the Folder field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFolder

`func (o *FetchPayload) SetFolder(v string)`

SetFolder sets Folder field to given value.

### HasFolder

`func (o *FetchPayload) HasFolder() bool`

HasFolder returns a boolean if a field has been set.

### GetLimit

`func (o *FetchPayload) GetLimit() int32`

GetLimit returns the Limit field if non-nil, zero value otherwise.

### GetLimitOk

`func (o *FetchPayload) GetLimitOk() (*int32, bool)`

GetLimitOk returns a tuple with the Limit field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLimit

`func (o *FetchPayload) SetLimit(v int32)`

SetLimit sets Limit field to given value.

### HasLimit

`func (o *FetchPayload) HasLimit() bool`

HasLimit returns a boolean if a field has been set.

### GetUnreadOnly

`func (o *FetchPayload) GetUnreadOnly() bool`

GetUnreadOnly returns the UnreadOnly field if non-nil, zero value otherwise.

### GetUnreadOnlyOk

`func (o *FetchPayload) GetUnreadOnlyOk() (*bool, bool)`

GetUnreadOnlyOk returns a tuple with the UnreadOnly field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUnreadOnly

`func (o *FetchPayload) SetUnreadOnly(v bool)`

SetUnreadOnly sets UnreadOnly field to given value.

### HasUnreadOnly

`func (o *FetchPayload) HasUnreadOnly() bool`

HasUnreadOnly returns a boolean if a field has been set.

### GetOrganizationId

`func (o *FetchPayload) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *FetchPayload) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *FetchPayload) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *FetchPayload) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


