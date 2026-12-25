# EsIndexRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Index** | Pointer to **string** |  | [optional] 
**EsHost** | Pointer to **string** |  | [optional] 
**EsPort** | Pointer to **string** |  | [optional] 
**EsScheme** | Pointer to **string** |  | [optional] 
**EsUser** | Pointer to **string** |  | [optional] 
**EsPassword** | Pointer to **string** |  | [optional] 
**EsApiKey** | Pointer to **string** |  | [optional] 
**CloudCredentialId** | Pointer to **string** |  | [optional] 
**IdField** | Pointer to **string** |  | [optional] 
**ExcludeFields** | Pointer to **string** |  | [optional] 
**BatchSize** | Pointer to **string** |  | [optional] 
**MaxRows** | Pointer to **string** |  | [optional] 
**OrgScoped** | Pointer to **string** |  | [optional] 

## Methods

### NewEsIndexRequest

`func NewEsIndexRequest() *EsIndexRequest`

NewEsIndexRequest instantiates a new EsIndexRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewEsIndexRequestWithDefaults

`func NewEsIndexRequestWithDefaults() *EsIndexRequest`

NewEsIndexRequestWithDefaults instantiates a new EsIndexRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetIndex

`func (o *EsIndexRequest) GetIndex() string`

GetIndex returns the Index field if non-nil, zero value otherwise.

### GetIndexOk

`func (o *EsIndexRequest) GetIndexOk() (*string, bool)`

GetIndexOk returns a tuple with the Index field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIndex

`func (o *EsIndexRequest) SetIndex(v string)`

SetIndex sets Index field to given value.

### HasIndex

`func (o *EsIndexRequest) HasIndex() bool`

HasIndex returns a boolean if a field has been set.

### GetEsHost

`func (o *EsIndexRequest) GetEsHost() string`

GetEsHost returns the EsHost field if non-nil, zero value otherwise.

### GetEsHostOk

`func (o *EsIndexRequest) GetEsHostOk() (*string, bool)`

GetEsHostOk returns a tuple with the EsHost field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEsHost

`func (o *EsIndexRequest) SetEsHost(v string)`

SetEsHost sets EsHost field to given value.

### HasEsHost

`func (o *EsIndexRequest) HasEsHost() bool`

HasEsHost returns a boolean if a field has been set.

### GetEsPort

`func (o *EsIndexRequest) GetEsPort() string`

GetEsPort returns the EsPort field if non-nil, zero value otherwise.

### GetEsPortOk

`func (o *EsIndexRequest) GetEsPortOk() (*string, bool)`

GetEsPortOk returns a tuple with the EsPort field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEsPort

`func (o *EsIndexRequest) SetEsPort(v string)`

SetEsPort sets EsPort field to given value.

### HasEsPort

`func (o *EsIndexRequest) HasEsPort() bool`

HasEsPort returns a boolean if a field has been set.

### GetEsScheme

`func (o *EsIndexRequest) GetEsScheme() string`

GetEsScheme returns the EsScheme field if non-nil, zero value otherwise.

### GetEsSchemeOk

`func (o *EsIndexRequest) GetEsSchemeOk() (*string, bool)`

GetEsSchemeOk returns a tuple with the EsScheme field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEsScheme

`func (o *EsIndexRequest) SetEsScheme(v string)`

SetEsScheme sets EsScheme field to given value.

### HasEsScheme

`func (o *EsIndexRequest) HasEsScheme() bool`

HasEsScheme returns a boolean if a field has been set.

### GetEsUser

`func (o *EsIndexRequest) GetEsUser() string`

GetEsUser returns the EsUser field if non-nil, zero value otherwise.

### GetEsUserOk

`func (o *EsIndexRequest) GetEsUserOk() (*string, bool)`

GetEsUserOk returns a tuple with the EsUser field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEsUser

`func (o *EsIndexRequest) SetEsUser(v string)`

SetEsUser sets EsUser field to given value.

### HasEsUser

`func (o *EsIndexRequest) HasEsUser() bool`

HasEsUser returns a boolean if a field has been set.

### GetEsPassword

`func (o *EsIndexRequest) GetEsPassword() string`

GetEsPassword returns the EsPassword field if non-nil, zero value otherwise.

### GetEsPasswordOk

`func (o *EsIndexRequest) GetEsPasswordOk() (*string, bool)`

GetEsPasswordOk returns a tuple with the EsPassword field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEsPassword

`func (o *EsIndexRequest) SetEsPassword(v string)`

SetEsPassword sets EsPassword field to given value.

### HasEsPassword

`func (o *EsIndexRequest) HasEsPassword() bool`

HasEsPassword returns a boolean if a field has been set.

### GetEsApiKey

`func (o *EsIndexRequest) GetEsApiKey() string`

GetEsApiKey returns the EsApiKey field if non-nil, zero value otherwise.

### GetEsApiKeyOk

`func (o *EsIndexRequest) GetEsApiKeyOk() (*string, bool)`

GetEsApiKeyOk returns a tuple with the EsApiKey field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEsApiKey

`func (o *EsIndexRequest) SetEsApiKey(v string)`

SetEsApiKey sets EsApiKey field to given value.

### HasEsApiKey

`func (o *EsIndexRequest) HasEsApiKey() bool`

HasEsApiKey returns a boolean if a field has been set.

### GetCloudCredentialId

`func (o *EsIndexRequest) GetCloudCredentialId() string`

GetCloudCredentialId returns the CloudCredentialId field if non-nil, zero value otherwise.

### GetCloudCredentialIdOk

`func (o *EsIndexRequest) GetCloudCredentialIdOk() (*string, bool)`

GetCloudCredentialIdOk returns a tuple with the CloudCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCloudCredentialId

`func (o *EsIndexRequest) SetCloudCredentialId(v string)`

SetCloudCredentialId sets CloudCredentialId field to given value.

### HasCloudCredentialId

`func (o *EsIndexRequest) HasCloudCredentialId() bool`

HasCloudCredentialId returns a boolean if a field has been set.

### GetIdField

`func (o *EsIndexRequest) GetIdField() string`

GetIdField returns the IdField field if non-nil, zero value otherwise.

### GetIdFieldOk

`func (o *EsIndexRequest) GetIdFieldOk() (*string, bool)`

GetIdFieldOk returns a tuple with the IdField field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIdField

`func (o *EsIndexRequest) SetIdField(v string)`

SetIdField sets IdField field to given value.

### HasIdField

`func (o *EsIndexRequest) HasIdField() bool`

HasIdField returns a boolean if a field has been set.

### GetExcludeFields

`func (o *EsIndexRequest) GetExcludeFields() string`

GetExcludeFields returns the ExcludeFields field if non-nil, zero value otherwise.

### GetExcludeFieldsOk

`func (o *EsIndexRequest) GetExcludeFieldsOk() (*string, bool)`

GetExcludeFieldsOk returns a tuple with the ExcludeFields field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExcludeFields

`func (o *EsIndexRequest) SetExcludeFields(v string)`

SetExcludeFields sets ExcludeFields field to given value.

### HasExcludeFields

`func (o *EsIndexRequest) HasExcludeFields() bool`

HasExcludeFields returns a boolean if a field has been set.

### GetBatchSize

`func (o *EsIndexRequest) GetBatchSize() string`

GetBatchSize returns the BatchSize field if non-nil, zero value otherwise.

### GetBatchSizeOk

`func (o *EsIndexRequest) GetBatchSizeOk() (*string, bool)`

GetBatchSizeOk returns a tuple with the BatchSize field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBatchSize

`func (o *EsIndexRequest) SetBatchSize(v string)`

SetBatchSize sets BatchSize field to given value.

### HasBatchSize

`func (o *EsIndexRequest) HasBatchSize() bool`

HasBatchSize returns a boolean if a field has been set.

### GetMaxRows

`func (o *EsIndexRequest) GetMaxRows() string`

GetMaxRows returns the MaxRows field if non-nil, zero value otherwise.

### GetMaxRowsOk

`func (o *EsIndexRequest) GetMaxRowsOk() (*string, bool)`

GetMaxRowsOk returns a tuple with the MaxRows field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMaxRows

`func (o *EsIndexRequest) SetMaxRows(v string)`

SetMaxRows sets MaxRows field to given value.

### HasMaxRows

`func (o *EsIndexRequest) HasMaxRows() bool`

HasMaxRows returns a boolean if a field has been set.

### GetOrgScoped

`func (o *EsIndexRequest) GetOrgScoped() string`

GetOrgScoped returns the OrgScoped field if non-nil, zero value otherwise.

### GetOrgScopedOk

`func (o *EsIndexRequest) GetOrgScopedOk() (*string, bool)`

GetOrgScopedOk returns a tuple with the OrgScoped field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrgScoped

`func (o *EsIndexRequest) SetOrgScoped(v string)`

SetOrgScoped sets OrgScoped field to given value.

### HasOrgScoped

`func (o *EsIndexRequest) HasOrgScoped() bool`

HasOrgScoped returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


