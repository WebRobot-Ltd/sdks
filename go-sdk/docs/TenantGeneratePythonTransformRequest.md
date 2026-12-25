# TenantGeneratePythonTransformRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Intent** | Pointer to **string** |  | [optional] 
**Type** | Pointer to **string** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**AvailableColumns** | Pointer to **[]string** |  | [optional] 
**SampleRow** | Pointer to **map[string]map[string]interface{}** |  | [optional] 

## Methods

### NewTenantGeneratePythonTransformRequest

`func NewTenantGeneratePythonTransformRequest() *TenantGeneratePythonTransformRequest`

NewTenantGeneratePythonTransformRequest instantiates a new TenantGeneratePythonTransformRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTenantGeneratePythonTransformRequestWithDefaults

`func NewTenantGeneratePythonTransformRequestWithDefaults() *TenantGeneratePythonTransformRequest`

NewTenantGeneratePythonTransformRequestWithDefaults instantiates a new TenantGeneratePythonTransformRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetIntent

`func (o *TenantGeneratePythonTransformRequest) GetIntent() string`

GetIntent returns the Intent field if non-nil, zero value otherwise.

### GetIntentOk

`func (o *TenantGeneratePythonTransformRequest) GetIntentOk() (*string, bool)`

GetIntentOk returns a tuple with the Intent field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIntent

`func (o *TenantGeneratePythonTransformRequest) SetIntent(v string)`

SetIntent sets Intent field to given value.

### HasIntent

`func (o *TenantGeneratePythonTransformRequest) HasIntent() bool`

HasIntent returns a boolean if a field has been set.

### GetType

`func (o *TenantGeneratePythonTransformRequest) GetType() string`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *TenantGeneratePythonTransformRequest) GetTypeOk() (*string, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *TenantGeneratePythonTransformRequest) SetType(v string)`

SetType sets Type field to given value.

### HasType

`func (o *TenantGeneratePythonTransformRequest) HasType() bool`

HasType returns a boolean if a field has been set.

### GetName

`func (o *TenantGeneratePythonTransformRequest) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *TenantGeneratePythonTransformRequest) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *TenantGeneratePythonTransformRequest) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *TenantGeneratePythonTransformRequest) HasName() bool`

HasName returns a boolean if a field has been set.

### GetAvailableColumns

`func (o *TenantGeneratePythonTransformRequest) GetAvailableColumns() []string`

GetAvailableColumns returns the AvailableColumns field if non-nil, zero value otherwise.

### GetAvailableColumnsOk

`func (o *TenantGeneratePythonTransformRequest) GetAvailableColumnsOk() (*[]string, bool)`

GetAvailableColumnsOk returns a tuple with the AvailableColumns field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAvailableColumns

`func (o *TenantGeneratePythonTransformRequest) SetAvailableColumns(v []string)`

SetAvailableColumns sets AvailableColumns field to given value.

### HasAvailableColumns

`func (o *TenantGeneratePythonTransformRequest) HasAvailableColumns() bool`

HasAvailableColumns returns a boolean if a field has been set.

### GetSampleRow

`func (o *TenantGeneratePythonTransformRequest) GetSampleRow() map[string]map[string]interface{}`

GetSampleRow returns the SampleRow field if non-nil, zero value otherwise.

### GetSampleRowOk

`func (o *TenantGeneratePythonTransformRequest) GetSampleRowOk() (*map[string]map[string]interface{}, bool)`

GetSampleRowOk returns a tuple with the SampleRow field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSampleRow

`func (o *TenantGeneratePythonTransformRequest) SetSampleRow(v map[string]map[string]interface{})`

SetSampleRow sets SampleRow field to given value.

### HasSampleRow

`func (o *TenantGeneratePythonTransformRequest) HasSampleRow() bool`

HasSampleRow returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


