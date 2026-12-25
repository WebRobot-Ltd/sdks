# TenantCreateDatasetRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | Pointer to **string** |  | [optional] 
**Csv** | Pointer to **string** |  | [optional] 
**Columns** | Pointer to **[]string** |  | [optional] 
**Rows** | Pointer to **[]map[string]interface{}** |  | [optional] 

## Methods

### NewTenantCreateDatasetRequest

`func NewTenantCreateDatasetRequest() *TenantCreateDatasetRequest`

NewTenantCreateDatasetRequest instantiates a new TenantCreateDatasetRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTenantCreateDatasetRequestWithDefaults

`func NewTenantCreateDatasetRequestWithDefaults() *TenantCreateDatasetRequest`

NewTenantCreateDatasetRequestWithDefaults instantiates a new TenantCreateDatasetRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetName

`func (o *TenantCreateDatasetRequest) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *TenantCreateDatasetRequest) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *TenantCreateDatasetRequest) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *TenantCreateDatasetRequest) HasName() bool`

HasName returns a boolean if a field has been set.

### GetCsv

`func (o *TenantCreateDatasetRequest) GetCsv() string`

GetCsv returns the Csv field if non-nil, zero value otherwise.

### GetCsvOk

`func (o *TenantCreateDatasetRequest) GetCsvOk() (*string, bool)`

GetCsvOk returns a tuple with the Csv field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCsv

`func (o *TenantCreateDatasetRequest) SetCsv(v string)`

SetCsv sets Csv field to given value.

### HasCsv

`func (o *TenantCreateDatasetRequest) HasCsv() bool`

HasCsv returns a boolean if a field has been set.

### GetColumns

`func (o *TenantCreateDatasetRequest) GetColumns() []string`

GetColumns returns the Columns field if non-nil, zero value otherwise.

### GetColumnsOk

`func (o *TenantCreateDatasetRequest) GetColumnsOk() (*[]string, bool)`

GetColumnsOk returns a tuple with the Columns field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetColumns

`func (o *TenantCreateDatasetRequest) SetColumns(v []string)`

SetColumns sets Columns field to given value.

### HasColumns

`func (o *TenantCreateDatasetRequest) HasColumns() bool`

HasColumns returns a boolean if a field has been set.

### GetRows

`func (o *TenantCreateDatasetRequest) GetRows() []map[string]interface{}`

GetRows returns the Rows field if non-nil, zero value otherwise.

### GetRowsOk

`func (o *TenantCreateDatasetRequest) GetRowsOk() (*[]map[string]interface{}, bool)`

GetRowsOk returns a tuple with the Rows field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRows

`func (o *TenantCreateDatasetRequest) SetRows(v []map[string]interface{})`

SetRows sets Rows field to given value.

### HasRows

`func (o *TenantCreateDatasetRequest) HasRows() bool`

HasRows returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


