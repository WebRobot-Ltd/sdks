# TenantInferVariablesRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**PipelineYaml** | Pointer to **string** |  | [optional] 
**DatasetColumns** | Pointer to **[]string** |  | [optional] 

## Methods

### NewTenantInferVariablesRequest

`func NewTenantInferVariablesRequest() *TenantInferVariablesRequest`

NewTenantInferVariablesRequest instantiates a new TenantInferVariablesRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTenantInferVariablesRequestWithDefaults

`func NewTenantInferVariablesRequestWithDefaults() *TenantInferVariablesRequest`

NewTenantInferVariablesRequestWithDefaults instantiates a new TenantInferVariablesRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetPipelineYaml

`func (o *TenantInferVariablesRequest) GetPipelineYaml() string`

GetPipelineYaml returns the PipelineYaml field if non-nil, zero value otherwise.

### GetPipelineYamlOk

`func (o *TenantInferVariablesRequest) GetPipelineYamlOk() (*string, bool)`

GetPipelineYamlOk returns a tuple with the PipelineYaml field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPipelineYaml

`func (o *TenantInferVariablesRequest) SetPipelineYaml(v string)`

SetPipelineYaml sets PipelineYaml field to given value.

### HasPipelineYaml

`func (o *TenantInferVariablesRequest) HasPipelineYaml() bool`

HasPipelineYaml returns a boolean if a field has been set.

### GetDatasetColumns

`func (o *TenantInferVariablesRequest) GetDatasetColumns() []string`

GetDatasetColumns returns the DatasetColumns field if non-nil, zero value otherwise.

### GetDatasetColumnsOk

`func (o *TenantInferVariablesRequest) GetDatasetColumnsOk() (*[]string, bool)`

GetDatasetColumnsOk returns a tuple with the DatasetColumns field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDatasetColumns

`func (o *TenantInferVariablesRequest) SetDatasetColumns(v []string)`

SetDatasetColumns sets DatasetColumns field to given value.

### HasDatasetColumns

`func (o *TenantInferVariablesRequest) HasDatasetColumns() bool`

HasDatasetColumns returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


