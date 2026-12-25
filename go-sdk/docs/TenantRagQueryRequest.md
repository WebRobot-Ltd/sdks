# TenantRagQueryRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Question** | Pointer to **string** |  | [optional] 
**IndexName** | Pointer to **string** |  | [optional] 
**RetrieverId** | Pointer to **string** |  | [optional] 
**PipelineId** | Pointer to **string** |  | [optional] 
**ProjectName** | Pointer to **string** |  | [optional] 
**TopK** | Pointer to **int32** |  | [optional] 
**Filters** | Pointer to **map[string]map[string]interface{}** |  | [optional] 

## Methods

### NewTenantRagQueryRequest

`func NewTenantRagQueryRequest() *TenantRagQueryRequest`

NewTenantRagQueryRequest instantiates a new TenantRagQueryRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTenantRagQueryRequestWithDefaults

`func NewTenantRagQueryRequestWithDefaults() *TenantRagQueryRequest`

NewTenantRagQueryRequestWithDefaults instantiates a new TenantRagQueryRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetQuestion

`func (o *TenantRagQueryRequest) GetQuestion() string`

GetQuestion returns the Question field if non-nil, zero value otherwise.

### GetQuestionOk

`func (o *TenantRagQueryRequest) GetQuestionOk() (*string, bool)`

GetQuestionOk returns a tuple with the Question field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetQuestion

`func (o *TenantRagQueryRequest) SetQuestion(v string)`

SetQuestion sets Question field to given value.

### HasQuestion

`func (o *TenantRagQueryRequest) HasQuestion() bool`

HasQuestion returns a boolean if a field has been set.

### GetIndexName

`func (o *TenantRagQueryRequest) GetIndexName() string`

GetIndexName returns the IndexName field if non-nil, zero value otherwise.

### GetIndexNameOk

`func (o *TenantRagQueryRequest) GetIndexNameOk() (*string, bool)`

GetIndexNameOk returns a tuple with the IndexName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIndexName

`func (o *TenantRagQueryRequest) SetIndexName(v string)`

SetIndexName sets IndexName field to given value.

### HasIndexName

`func (o *TenantRagQueryRequest) HasIndexName() bool`

HasIndexName returns a boolean if a field has been set.

### GetRetrieverId

`func (o *TenantRagQueryRequest) GetRetrieverId() string`

GetRetrieverId returns the RetrieverId field if non-nil, zero value otherwise.

### GetRetrieverIdOk

`func (o *TenantRagQueryRequest) GetRetrieverIdOk() (*string, bool)`

GetRetrieverIdOk returns a tuple with the RetrieverId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRetrieverId

`func (o *TenantRagQueryRequest) SetRetrieverId(v string)`

SetRetrieverId sets RetrieverId field to given value.

### HasRetrieverId

`func (o *TenantRagQueryRequest) HasRetrieverId() bool`

HasRetrieverId returns a boolean if a field has been set.

### GetPipelineId

`func (o *TenantRagQueryRequest) GetPipelineId() string`

GetPipelineId returns the PipelineId field if non-nil, zero value otherwise.

### GetPipelineIdOk

`func (o *TenantRagQueryRequest) GetPipelineIdOk() (*string, bool)`

GetPipelineIdOk returns a tuple with the PipelineId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPipelineId

`func (o *TenantRagQueryRequest) SetPipelineId(v string)`

SetPipelineId sets PipelineId field to given value.

### HasPipelineId

`func (o *TenantRagQueryRequest) HasPipelineId() bool`

HasPipelineId returns a boolean if a field has been set.

### GetProjectName

`func (o *TenantRagQueryRequest) GetProjectName() string`

GetProjectName returns the ProjectName field if non-nil, zero value otherwise.

### GetProjectNameOk

`func (o *TenantRagQueryRequest) GetProjectNameOk() (*string, bool)`

GetProjectNameOk returns a tuple with the ProjectName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProjectName

`func (o *TenantRagQueryRequest) SetProjectName(v string)`

SetProjectName sets ProjectName field to given value.

### HasProjectName

`func (o *TenantRagQueryRequest) HasProjectName() bool`

HasProjectName returns a boolean if a field has been set.

### GetTopK

`func (o *TenantRagQueryRequest) GetTopK() int32`

GetTopK returns the TopK field if non-nil, zero value otherwise.

### GetTopKOk

`func (o *TenantRagQueryRequest) GetTopKOk() (*int32, bool)`

GetTopKOk returns a tuple with the TopK field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTopK

`func (o *TenantRagQueryRequest) SetTopK(v int32)`

SetTopK sets TopK field to given value.

### HasTopK

`func (o *TenantRagQueryRequest) HasTopK() bool`

HasTopK returns a boolean if a field has been set.

### GetFilters

`func (o *TenantRagQueryRequest) GetFilters() map[string]map[string]interface{}`

GetFilters returns the Filters field if non-nil, zero value otherwise.

### GetFiltersOk

`func (o *TenantRagQueryRequest) GetFiltersOk() (*map[string]map[string]interface{}, bool)`

GetFiltersOk returns a tuple with the Filters field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFilters

`func (o *TenantRagQueryRequest) SetFilters(v map[string]map[string]interface{})`

SetFilters sets Filters field to given value.

### HasFilters

`func (o *TenantRagQueryRequest) HasFilters() bool`

HasFilters returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


