# QueryPayload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Question** | Pointer to **string** |  | [optional] 
**Filters** | Pointer to **map[string]string** |  | [optional] 
**IndexName** | Pointer to **string** |  | [optional] 
**ProjectName** | Pointer to **string** |  | [optional] 
**TopK** | Pointer to **int32** |  | [optional] 
**RetrieverId** | Pointer to **string** |  | [optional] 
**PipelineId** | Pointer to **string** |  | [optional] 

## Methods

### NewQueryPayload

`func NewQueryPayload() *QueryPayload`

NewQueryPayload instantiates a new QueryPayload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewQueryPayloadWithDefaults

`func NewQueryPayloadWithDefaults() *QueryPayload`

NewQueryPayloadWithDefaults instantiates a new QueryPayload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetQuestion

`func (o *QueryPayload) GetQuestion() string`

GetQuestion returns the Question field if non-nil, zero value otherwise.

### GetQuestionOk

`func (o *QueryPayload) GetQuestionOk() (*string, bool)`

GetQuestionOk returns a tuple with the Question field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetQuestion

`func (o *QueryPayload) SetQuestion(v string)`

SetQuestion sets Question field to given value.

### HasQuestion

`func (o *QueryPayload) HasQuestion() bool`

HasQuestion returns a boolean if a field has been set.

### GetFilters

`func (o *QueryPayload) GetFilters() map[string]string`

GetFilters returns the Filters field if non-nil, zero value otherwise.

### GetFiltersOk

`func (o *QueryPayload) GetFiltersOk() (*map[string]string, bool)`

GetFiltersOk returns a tuple with the Filters field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFilters

`func (o *QueryPayload) SetFilters(v map[string]string)`

SetFilters sets Filters field to given value.

### HasFilters

`func (o *QueryPayload) HasFilters() bool`

HasFilters returns a boolean if a field has been set.

### GetIndexName

`func (o *QueryPayload) GetIndexName() string`

GetIndexName returns the IndexName field if non-nil, zero value otherwise.

### GetIndexNameOk

`func (o *QueryPayload) GetIndexNameOk() (*string, bool)`

GetIndexNameOk returns a tuple with the IndexName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIndexName

`func (o *QueryPayload) SetIndexName(v string)`

SetIndexName sets IndexName field to given value.

### HasIndexName

`func (o *QueryPayload) HasIndexName() bool`

HasIndexName returns a boolean if a field has been set.

### GetProjectName

`func (o *QueryPayload) GetProjectName() string`

GetProjectName returns the ProjectName field if non-nil, zero value otherwise.

### GetProjectNameOk

`func (o *QueryPayload) GetProjectNameOk() (*string, bool)`

GetProjectNameOk returns a tuple with the ProjectName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProjectName

`func (o *QueryPayload) SetProjectName(v string)`

SetProjectName sets ProjectName field to given value.

### HasProjectName

`func (o *QueryPayload) HasProjectName() bool`

HasProjectName returns a boolean if a field has been set.

### GetTopK

`func (o *QueryPayload) GetTopK() int32`

GetTopK returns the TopK field if non-nil, zero value otherwise.

### GetTopKOk

`func (o *QueryPayload) GetTopKOk() (*int32, bool)`

GetTopKOk returns a tuple with the TopK field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTopK

`func (o *QueryPayload) SetTopK(v int32)`

SetTopK sets TopK field to given value.

### HasTopK

`func (o *QueryPayload) HasTopK() bool`

HasTopK returns a boolean if a field has been set.

### GetRetrieverId

`func (o *QueryPayload) GetRetrieverId() string`

GetRetrieverId returns the RetrieverId field if non-nil, zero value otherwise.

### GetRetrieverIdOk

`func (o *QueryPayload) GetRetrieverIdOk() (*string, bool)`

GetRetrieverIdOk returns a tuple with the RetrieverId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRetrieverId

`func (o *QueryPayload) SetRetrieverId(v string)`

SetRetrieverId sets RetrieverId field to given value.

### HasRetrieverId

`func (o *QueryPayload) HasRetrieverId() bool`

HasRetrieverId returns a boolean if a field has been set.

### GetPipelineId

`func (o *QueryPayload) GetPipelineId() string`

GetPipelineId returns the PipelineId field if non-nil, zero value otherwise.

### GetPipelineIdOk

`func (o *QueryPayload) GetPipelineIdOk() (*string, bool)`

GetPipelineIdOk returns a tuple with the PipelineId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPipelineId

`func (o *QueryPayload) SetPipelineId(v string)`

SetPipelineId sets PipelineId field to given value.

### HasPipelineId

`func (o *QueryPayload) HasPipelineId() bool`

HasPipelineId returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


