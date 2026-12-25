# CloneRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**OrganizationId** | Pointer to **string** |  | [optional] 
**ProfileName** | Pointer to **string** |  | [optional] 
**ProfileDescription** | Pointer to **string** |  | [optional] 
**VariableValues** | Pointer to **map[string]map[string]interface{}** |  | [optional] 

## Methods

### NewCloneRequest

`func NewCloneRequest() *CloneRequest`

NewCloneRequest instantiates a new CloneRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewCloneRequestWithDefaults

`func NewCloneRequestWithDefaults() *CloneRequest`

NewCloneRequestWithDefaults instantiates a new CloneRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetOrganizationId

`func (o *CloneRequest) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *CloneRequest) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *CloneRequest) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *CloneRequest) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetProfileName

`func (o *CloneRequest) GetProfileName() string`

GetProfileName returns the ProfileName field if non-nil, zero value otherwise.

### GetProfileNameOk

`func (o *CloneRequest) GetProfileNameOk() (*string, bool)`

GetProfileNameOk returns a tuple with the ProfileName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileName

`func (o *CloneRequest) SetProfileName(v string)`

SetProfileName sets ProfileName field to given value.

### HasProfileName

`func (o *CloneRequest) HasProfileName() bool`

HasProfileName returns a boolean if a field has been set.

### GetProfileDescription

`func (o *CloneRequest) GetProfileDescription() string`

GetProfileDescription returns the ProfileDescription field if non-nil, zero value otherwise.

### GetProfileDescriptionOk

`func (o *CloneRequest) GetProfileDescriptionOk() (*string, bool)`

GetProfileDescriptionOk returns a tuple with the ProfileDescription field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileDescription

`func (o *CloneRequest) SetProfileDescription(v string)`

SetProfileDescription sets ProfileDescription field to given value.

### HasProfileDescription

`func (o *CloneRequest) HasProfileDescription() bool`

HasProfileDescription returns a boolean if a field has been set.

### GetVariableValues

`func (o *CloneRequest) GetVariableValues() map[string]map[string]interface{}`

GetVariableValues returns the VariableValues field if non-nil, zero value otherwise.

### GetVariableValuesOk

`func (o *CloneRequest) GetVariableValuesOk() (*map[string]map[string]interface{}, bool)`

GetVariableValuesOk returns a tuple with the VariableValues field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVariableValues

`func (o *CloneRequest) SetVariableValues(v map[string]map[string]interface{})`

SetVariableValues sets VariableValues field to given value.

### HasVariableValues

`func (o *CloneRequest) HasVariableValues() bool`

HasVariableValues returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


