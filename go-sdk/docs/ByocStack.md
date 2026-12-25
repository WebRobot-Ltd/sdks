# ByocStack

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | Pointer to **int32** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **string** |  | [optional] 
**Icon** | Pointer to **string** |  | [optional] 
**Category** | Pointer to **string** |  | [optional] 
**Kind** | Pointer to **string** |  | [optional] 
**HelmRepo** | Pointer to **string** |  | [optional] 
**HelmChart** | Pointer to **string** |  | [optional] 
**HelmVersion** | Pointer to **string** |  | [optional] 
**ValuesYaml** | Pointer to **string** |  | [optional] 
**ManifestYaml** | Pointer to **string** |  | [optional] 
**VariablesJson** | Pointer to **string** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 
**Enabled** | Pointer to **bool** |  | [optional] 
**CreatedAt** | Pointer to **time.Time** |  | [optional] 
**UpdatedAt** | Pointer to **time.Time** |  | [optional] 

## Methods

### NewByocStack

`func NewByocStack() *ByocStack`

NewByocStack instantiates a new ByocStack object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewByocStackWithDefaults

`func NewByocStackWithDefaults() *ByocStack`

NewByocStackWithDefaults instantiates a new ByocStack object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *ByocStack) GetId() int32`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *ByocStack) GetIdOk() (*int32, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *ByocStack) SetId(v int32)`

SetId sets Id field to given value.

### HasId

`func (o *ByocStack) HasId() bool`

HasId returns a boolean if a field has been set.

### GetName

`func (o *ByocStack) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *ByocStack) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *ByocStack) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *ByocStack) HasName() bool`

HasName returns a boolean if a field has been set.

### GetDescription

`func (o *ByocStack) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *ByocStack) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *ByocStack) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *ByocStack) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### GetIcon

`func (o *ByocStack) GetIcon() string`

GetIcon returns the Icon field if non-nil, zero value otherwise.

### GetIconOk

`func (o *ByocStack) GetIconOk() (*string, bool)`

GetIconOk returns a tuple with the Icon field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIcon

`func (o *ByocStack) SetIcon(v string)`

SetIcon sets Icon field to given value.

### HasIcon

`func (o *ByocStack) HasIcon() bool`

HasIcon returns a boolean if a field has been set.

### GetCategory

`func (o *ByocStack) GetCategory() string`

GetCategory returns the Category field if non-nil, zero value otherwise.

### GetCategoryOk

`func (o *ByocStack) GetCategoryOk() (*string, bool)`

GetCategoryOk returns a tuple with the Category field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCategory

`func (o *ByocStack) SetCategory(v string)`

SetCategory sets Category field to given value.

### HasCategory

`func (o *ByocStack) HasCategory() bool`

HasCategory returns a boolean if a field has been set.

### GetKind

`func (o *ByocStack) GetKind() string`

GetKind returns the Kind field if non-nil, zero value otherwise.

### GetKindOk

`func (o *ByocStack) GetKindOk() (*string, bool)`

GetKindOk returns a tuple with the Kind field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetKind

`func (o *ByocStack) SetKind(v string)`

SetKind sets Kind field to given value.

### HasKind

`func (o *ByocStack) HasKind() bool`

HasKind returns a boolean if a field has been set.

### GetHelmRepo

`func (o *ByocStack) GetHelmRepo() string`

GetHelmRepo returns the HelmRepo field if non-nil, zero value otherwise.

### GetHelmRepoOk

`func (o *ByocStack) GetHelmRepoOk() (*string, bool)`

GetHelmRepoOk returns a tuple with the HelmRepo field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHelmRepo

`func (o *ByocStack) SetHelmRepo(v string)`

SetHelmRepo sets HelmRepo field to given value.

### HasHelmRepo

`func (o *ByocStack) HasHelmRepo() bool`

HasHelmRepo returns a boolean if a field has been set.

### GetHelmChart

`func (o *ByocStack) GetHelmChart() string`

GetHelmChart returns the HelmChart field if non-nil, zero value otherwise.

### GetHelmChartOk

`func (o *ByocStack) GetHelmChartOk() (*string, bool)`

GetHelmChartOk returns a tuple with the HelmChart field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHelmChart

`func (o *ByocStack) SetHelmChart(v string)`

SetHelmChart sets HelmChart field to given value.

### HasHelmChart

`func (o *ByocStack) HasHelmChart() bool`

HasHelmChart returns a boolean if a field has been set.

### GetHelmVersion

`func (o *ByocStack) GetHelmVersion() string`

GetHelmVersion returns the HelmVersion field if non-nil, zero value otherwise.

### GetHelmVersionOk

`func (o *ByocStack) GetHelmVersionOk() (*string, bool)`

GetHelmVersionOk returns a tuple with the HelmVersion field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHelmVersion

`func (o *ByocStack) SetHelmVersion(v string)`

SetHelmVersion sets HelmVersion field to given value.

### HasHelmVersion

`func (o *ByocStack) HasHelmVersion() bool`

HasHelmVersion returns a boolean if a field has been set.

### GetValuesYaml

`func (o *ByocStack) GetValuesYaml() string`

GetValuesYaml returns the ValuesYaml field if non-nil, zero value otherwise.

### GetValuesYamlOk

`func (o *ByocStack) GetValuesYamlOk() (*string, bool)`

GetValuesYamlOk returns a tuple with the ValuesYaml field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetValuesYaml

`func (o *ByocStack) SetValuesYaml(v string)`

SetValuesYaml sets ValuesYaml field to given value.

### HasValuesYaml

`func (o *ByocStack) HasValuesYaml() bool`

HasValuesYaml returns a boolean if a field has been set.

### GetManifestYaml

`func (o *ByocStack) GetManifestYaml() string`

GetManifestYaml returns the ManifestYaml field if non-nil, zero value otherwise.

### GetManifestYamlOk

`func (o *ByocStack) GetManifestYamlOk() (*string, bool)`

GetManifestYamlOk returns a tuple with the ManifestYaml field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetManifestYaml

`func (o *ByocStack) SetManifestYaml(v string)`

SetManifestYaml sets ManifestYaml field to given value.

### HasManifestYaml

`func (o *ByocStack) HasManifestYaml() bool`

HasManifestYaml returns a boolean if a field has been set.

### GetVariablesJson

`func (o *ByocStack) GetVariablesJson() string`

GetVariablesJson returns the VariablesJson field if non-nil, zero value otherwise.

### GetVariablesJsonOk

`func (o *ByocStack) GetVariablesJsonOk() (*string, bool)`

GetVariablesJsonOk returns a tuple with the VariablesJson field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVariablesJson

`func (o *ByocStack) SetVariablesJson(v string)`

SetVariablesJson sets VariablesJson field to given value.

### HasVariablesJson

`func (o *ByocStack) HasVariablesJson() bool`

HasVariablesJson returns a boolean if a field has been set.

### GetOrganizationId

`func (o *ByocStack) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *ByocStack) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *ByocStack) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *ByocStack) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetEnabled

`func (o *ByocStack) GetEnabled() bool`

GetEnabled returns the Enabled field if non-nil, zero value otherwise.

### GetEnabledOk

`func (o *ByocStack) GetEnabledOk() (*bool, bool)`

GetEnabledOk returns a tuple with the Enabled field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEnabled

`func (o *ByocStack) SetEnabled(v bool)`

SetEnabled sets Enabled field to given value.

### HasEnabled

`func (o *ByocStack) HasEnabled() bool`

HasEnabled returns a boolean if a field has been set.

### GetCreatedAt

`func (o *ByocStack) GetCreatedAt() time.Time`

GetCreatedAt returns the CreatedAt field if non-nil, zero value otherwise.

### GetCreatedAtOk

`func (o *ByocStack) GetCreatedAtOk() (*time.Time, bool)`

GetCreatedAtOk returns a tuple with the CreatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedAt

`func (o *ByocStack) SetCreatedAt(v time.Time)`

SetCreatedAt sets CreatedAt field to given value.

### HasCreatedAt

`func (o *ByocStack) HasCreatedAt() bool`

HasCreatedAt returns a boolean if a field has been set.

### GetUpdatedAt

`func (o *ByocStack) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *ByocStack) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *ByocStack) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *ByocStack) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


