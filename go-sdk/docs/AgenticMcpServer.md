# AgenticMcpServer

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | Pointer to **int32** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**Type** | Pointer to **string** |  | [optional] 
**Url** | Pointer to **string** |  | [optional] 
**Command** | Pointer to **string** |  | [optional] 
**ArgsJson** | Pointer to **string** |  | [optional] 
**HeadersJson** | Pointer to **string** |  | [optional] 
**Allow** | Pointer to **string** |  | [optional] 
**Enabled** | Pointer to **bool** |  | [optional] 
**CredentialId** | Pointer to **int32** |  | [optional] 
**AuthHeader** | Pointer to **string** |  | [optional] 
**AuthScheme** | Pointer to **string** |  | [optional] 
**ProfileIds** | Pointer to **[]int32** |  | [optional] 
**CreatedAt** | Pointer to **time.Time** |  | [optional] 
**UpdatedAt** | Pointer to **time.Time** |  | [optional] 
**CreatedById** | Pointer to **int32** |  | [optional] 

## Methods

### NewAgenticMcpServer

`func NewAgenticMcpServer() *AgenticMcpServer`

NewAgenticMcpServer instantiates a new AgenticMcpServer object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewAgenticMcpServerWithDefaults

`func NewAgenticMcpServerWithDefaults() *AgenticMcpServer`

NewAgenticMcpServerWithDefaults instantiates a new AgenticMcpServer object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *AgenticMcpServer) GetId() int32`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *AgenticMcpServer) GetIdOk() (*int32, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *AgenticMcpServer) SetId(v int32)`

SetId sets Id field to given value.

### HasId

`func (o *AgenticMcpServer) HasId() bool`

HasId returns a boolean if a field has been set.

### GetOrganizationId

`func (o *AgenticMcpServer) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *AgenticMcpServer) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *AgenticMcpServer) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *AgenticMcpServer) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetName

`func (o *AgenticMcpServer) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *AgenticMcpServer) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *AgenticMcpServer) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *AgenticMcpServer) HasName() bool`

HasName returns a boolean if a field has been set.

### GetType

`func (o *AgenticMcpServer) GetType() string`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *AgenticMcpServer) GetTypeOk() (*string, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *AgenticMcpServer) SetType(v string)`

SetType sets Type field to given value.

### HasType

`func (o *AgenticMcpServer) HasType() bool`

HasType returns a boolean if a field has been set.

### GetUrl

`func (o *AgenticMcpServer) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *AgenticMcpServer) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *AgenticMcpServer) SetUrl(v string)`

SetUrl sets Url field to given value.

### HasUrl

`func (o *AgenticMcpServer) HasUrl() bool`

HasUrl returns a boolean if a field has been set.

### GetCommand

`func (o *AgenticMcpServer) GetCommand() string`

GetCommand returns the Command field if non-nil, zero value otherwise.

### GetCommandOk

`func (o *AgenticMcpServer) GetCommandOk() (*string, bool)`

GetCommandOk returns a tuple with the Command field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCommand

`func (o *AgenticMcpServer) SetCommand(v string)`

SetCommand sets Command field to given value.

### HasCommand

`func (o *AgenticMcpServer) HasCommand() bool`

HasCommand returns a boolean if a field has been set.

### GetArgsJson

`func (o *AgenticMcpServer) GetArgsJson() string`

GetArgsJson returns the ArgsJson field if non-nil, zero value otherwise.

### GetArgsJsonOk

`func (o *AgenticMcpServer) GetArgsJsonOk() (*string, bool)`

GetArgsJsonOk returns a tuple with the ArgsJson field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetArgsJson

`func (o *AgenticMcpServer) SetArgsJson(v string)`

SetArgsJson sets ArgsJson field to given value.

### HasArgsJson

`func (o *AgenticMcpServer) HasArgsJson() bool`

HasArgsJson returns a boolean if a field has been set.

### GetHeadersJson

`func (o *AgenticMcpServer) GetHeadersJson() string`

GetHeadersJson returns the HeadersJson field if non-nil, zero value otherwise.

### GetHeadersJsonOk

`func (o *AgenticMcpServer) GetHeadersJsonOk() (*string, bool)`

GetHeadersJsonOk returns a tuple with the HeadersJson field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHeadersJson

`func (o *AgenticMcpServer) SetHeadersJson(v string)`

SetHeadersJson sets HeadersJson field to given value.

### HasHeadersJson

`func (o *AgenticMcpServer) HasHeadersJson() bool`

HasHeadersJson returns a boolean if a field has been set.

### GetAllow

`func (o *AgenticMcpServer) GetAllow() string`

GetAllow returns the Allow field if non-nil, zero value otherwise.

### GetAllowOk

`func (o *AgenticMcpServer) GetAllowOk() (*string, bool)`

GetAllowOk returns a tuple with the Allow field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAllow

`func (o *AgenticMcpServer) SetAllow(v string)`

SetAllow sets Allow field to given value.

### HasAllow

`func (o *AgenticMcpServer) HasAllow() bool`

HasAllow returns a boolean if a field has been set.

### GetEnabled

`func (o *AgenticMcpServer) GetEnabled() bool`

GetEnabled returns the Enabled field if non-nil, zero value otherwise.

### GetEnabledOk

`func (o *AgenticMcpServer) GetEnabledOk() (*bool, bool)`

GetEnabledOk returns a tuple with the Enabled field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEnabled

`func (o *AgenticMcpServer) SetEnabled(v bool)`

SetEnabled sets Enabled field to given value.

### HasEnabled

`func (o *AgenticMcpServer) HasEnabled() bool`

HasEnabled returns a boolean if a field has been set.

### GetCredentialId

`func (o *AgenticMcpServer) GetCredentialId() int32`

GetCredentialId returns the CredentialId field if non-nil, zero value otherwise.

### GetCredentialIdOk

`func (o *AgenticMcpServer) GetCredentialIdOk() (*int32, bool)`

GetCredentialIdOk returns a tuple with the CredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCredentialId

`func (o *AgenticMcpServer) SetCredentialId(v int32)`

SetCredentialId sets CredentialId field to given value.

### HasCredentialId

`func (o *AgenticMcpServer) HasCredentialId() bool`

HasCredentialId returns a boolean if a field has been set.

### GetAuthHeader

`func (o *AgenticMcpServer) GetAuthHeader() string`

GetAuthHeader returns the AuthHeader field if non-nil, zero value otherwise.

### GetAuthHeaderOk

`func (o *AgenticMcpServer) GetAuthHeaderOk() (*string, bool)`

GetAuthHeaderOk returns a tuple with the AuthHeader field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAuthHeader

`func (o *AgenticMcpServer) SetAuthHeader(v string)`

SetAuthHeader sets AuthHeader field to given value.

### HasAuthHeader

`func (o *AgenticMcpServer) HasAuthHeader() bool`

HasAuthHeader returns a boolean if a field has been set.

### GetAuthScheme

`func (o *AgenticMcpServer) GetAuthScheme() string`

GetAuthScheme returns the AuthScheme field if non-nil, zero value otherwise.

### GetAuthSchemeOk

`func (o *AgenticMcpServer) GetAuthSchemeOk() (*string, bool)`

GetAuthSchemeOk returns a tuple with the AuthScheme field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAuthScheme

`func (o *AgenticMcpServer) SetAuthScheme(v string)`

SetAuthScheme sets AuthScheme field to given value.

### HasAuthScheme

`func (o *AgenticMcpServer) HasAuthScheme() bool`

HasAuthScheme returns a boolean if a field has been set.

### GetProfileIds

`func (o *AgenticMcpServer) GetProfileIds() []int32`

GetProfileIds returns the ProfileIds field if non-nil, zero value otherwise.

### GetProfileIdsOk

`func (o *AgenticMcpServer) GetProfileIdsOk() (*[]int32, bool)`

GetProfileIdsOk returns a tuple with the ProfileIds field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileIds

`func (o *AgenticMcpServer) SetProfileIds(v []int32)`

SetProfileIds sets ProfileIds field to given value.

### HasProfileIds

`func (o *AgenticMcpServer) HasProfileIds() bool`

HasProfileIds returns a boolean if a field has been set.

### GetCreatedAt

`func (o *AgenticMcpServer) GetCreatedAt() time.Time`

GetCreatedAt returns the CreatedAt field if non-nil, zero value otherwise.

### GetCreatedAtOk

`func (o *AgenticMcpServer) GetCreatedAtOk() (*time.Time, bool)`

GetCreatedAtOk returns a tuple with the CreatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedAt

`func (o *AgenticMcpServer) SetCreatedAt(v time.Time)`

SetCreatedAt sets CreatedAt field to given value.

### HasCreatedAt

`func (o *AgenticMcpServer) HasCreatedAt() bool`

HasCreatedAt returns a boolean if a field has been set.

### GetUpdatedAt

`func (o *AgenticMcpServer) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *AgenticMcpServer) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *AgenticMcpServer) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *AgenticMcpServer) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.

### GetCreatedById

`func (o *AgenticMcpServer) GetCreatedById() int32`

GetCreatedById returns the CreatedById field if non-nil, zero value otherwise.

### GetCreatedByIdOk

`func (o *AgenticMcpServer) GetCreatedByIdOk() (*int32, bool)`

GetCreatedByIdOk returns a tuple with the CreatedById field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedById

`func (o *AgenticMcpServer) SetCreatedById(v int32)`

SetCreatedById sets CreatedById field to given value.

### HasCreatedById

`func (o *AgenticMcpServer) HasCreatedById() bool`

HasCreatedById returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


