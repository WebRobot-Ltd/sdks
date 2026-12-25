# Strategy

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | Pointer to **int32** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**Version** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **string** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 
**EndCustomerId** | Pointer to **string** |  | [optional] 
**Enabled** | Pointer to **bool** |  | [optional] 
**Format** | Pointer to **string** |  | [optional] 
**Spec** | Pointer to **string** |  | [optional] 
**SpecYaml** | Pointer to **string** |  | [optional] 
**ClassName** | Pointer to **string** |  | [optional] 
**Config** | Pointer to **string** |  | [optional] 
**Signals** | Pointer to **string** |  | [optional] 
**Locked** | Pointer to **bool** |  | [optional] 
**Enc** | Pointer to **bool** |  | [optional] 
**SourceListingId** | Pointer to **int32** |  | [optional] 
**CreatedAt** | Pointer to **time.Time** |  | [optional] 
**UpdatedAt** | Pointer to **time.Time** |  | [optional] 
**CreatedById** | Pointer to **int32** |  | [optional] 

## Methods

### NewStrategy

`func NewStrategy() *Strategy`

NewStrategy instantiates a new Strategy object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewStrategyWithDefaults

`func NewStrategyWithDefaults() *Strategy`

NewStrategyWithDefaults instantiates a new Strategy object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *Strategy) GetId() int32`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *Strategy) GetIdOk() (*int32, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *Strategy) SetId(v int32)`

SetId sets Id field to given value.

### HasId

`func (o *Strategy) HasId() bool`

HasId returns a boolean if a field has been set.

### GetName

`func (o *Strategy) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *Strategy) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *Strategy) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *Strategy) HasName() bool`

HasName returns a boolean if a field has been set.

### GetVersion

`func (o *Strategy) GetVersion() string`

GetVersion returns the Version field if non-nil, zero value otherwise.

### GetVersionOk

`func (o *Strategy) GetVersionOk() (*string, bool)`

GetVersionOk returns a tuple with the Version field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVersion

`func (o *Strategy) SetVersion(v string)`

SetVersion sets Version field to given value.

### HasVersion

`func (o *Strategy) HasVersion() bool`

HasVersion returns a boolean if a field has been set.

### GetDescription

`func (o *Strategy) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *Strategy) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *Strategy) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *Strategy) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### GetOrganizationId

`func (o *Strategy) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *Strategy) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *Strategy) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *Strategy) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetEndCustomerId

`func (o *Strategy) GetEndCustomerId() string`

GetEndCustomerId returns the EndCustomerId field if non-nil, zero value otherwise.

### GetEndCustomerIdOk

`func (o *Strategy) GetEndCustomerIdOk() (*string, bool)`

GetEndCustomerIdOk returns a tuple with the EndCustomerId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEndCustomerId

`func (o *Strategy) SetEndCustomerId(v string)`

SetEndCustomerId sets EndCustomerId field to given value.

### HasEndCustomerId

`func (o *Strategy) HasEndCustomerId() bool`

HasEndCustomerId returns a boolean if a field has been set.

### GetEnabled

`func (o *Strategy) GetEnabled() bool`

GetEnabled returns the Enabled field if non-nil, zero value otherwise.

### GetEnabledOk

`func (o *Strategy) GetEnabledOk() (*bool, bool)`

GetEnabledOk returns a tuple with the Enabled field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEnabled

`func (o *Strategy) SetEnabled(v bool)`

SetEnabled sets Enabled field to given value.

### HasEnabled

`func (o *Strategy) HasEnabled() bool`

HasEnabled returns a boolean if a field has been set.

### GetFormat

`func (o *Strategy) GetFormat() string`

GetFormat returns the Format field if non-nil, zero value otherwise.

### GetFormatOk

`func (o *Strategy) GetFormatOk() (*string, bool)`

GetFormatOk returns a tuple with the Format field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFormat

`func (o *Strategy) SetFormat(v string)`

SetFormat sets Format field to given value.

### HasFormat

`func (o *Strategy) HasFormat() bool`

HasFormat returns a boolean if a field has been set.

### GetSpec

`func (o *Strategy) GetSpec() string`

GetSpec returns the Spec field if non-nil, zero value otherwise.

### GetSpecOk

`func (o *Strategy) GetSpecOk() (*string, bool)`

GetSpecOk returns a tuple with the Spec field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpec

`func (o *Strategy) SetSpec(v string)`

SetSpec sets Spec field to given value.

### HasSpec

`func (o *Strategy) HasSpec() bool`

HasSpec returns a boolean if a field has been set.

### GetSpecYaml

`func (o *Strategy) GetSpecYaml() string`

GetSpecYaml returns the SpecYaml field if non-nil, zero value otherwise.

### GetSpecYamlOk

`func (o *Strategy) GetSpecYamlOk() (*string, bool)`

GetSpecYamlOk returns a tuple with the SpecYaml field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpecYaml

`func (o *Strategy) SetSpecYaml(v string)`

SetSpecYaml sets SpecYaml field to given value.

### HasSpecYaml

`func (o *Strategy) HasSpecYaml() bool`

HasSpecYaml returns a boolean if a field has been set.

### GetClassName

`func (o *Strategy) GetClassName() string`

GetClassName returns the ClassName field if non-nil, zero value otherwise.

### GetClassNameOk

`func (o *Strategy) GetClassNameOk() (*string, bool)`

GetClassNameOk returns a tuple with the ClassName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetClassName

`func (o *Strategy) SetClassName(v string)`

SetClassName sets ClassName field to given value.

### HasClassName

`func (o *Strategy) HasClassName() bool`

HasClassName returns a boolean if a field has been set.

### GetConfig

`func (o *Strategy) GetConfig() string`

GetConfig returns the Config field if non-nil, zero value otherwise.

### GetConfigOk

`func (o *Strategy) GetConfigOk() (*string, bool)`

GetConfigOk returns a tuple with the Config field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetConfig

`func (o *Strategy) SetConfig(v string)`

SetConfig sets Config field to given value.

### HasConfig

`func (o *Strategy) HasConfig() bool`

HasConfig returns a boolean if a field has been set.

### GetSignals

`func (o *Strategy) GetSignals() string`

GetSignals returns the Signals field if non-nil, zero value otherwise.

### GetSignalsOk

`func (o *Strategy) GetSignalsOk() (*string, bool)`

GetSignalsOk returns a tuple with the Signals field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSignals

`func (o *Strategy) SetSignals(v string)`

SetSignals sets Signals field to given value.

### HasSignals

`func (o *Strategy) HasSignals() bool`

HasSignals returns a boolean if a field has been set.

### GetLocked

`func (o *Strategy) GetLocked() bool`

GetLocked returns the Locked field if non-nil, zero value otherwise.

### GetLockedOk

`func (o *Strategy) GetLockedOk() (*bool, bool)`

GetLockedOk returns a tuple with the Locked field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLocked

`func (o *Strategy) SetLocked(v bool)`

SetLocked sets Locked field to given value.

### HasLocked

`func (o *Strategy) HasLocked() bool`

HasLocked returns a boolean if a field has been set.

### GetEnc

`func (o *Strategy) GetEnc() bool`

GetEnc returns the Enc field if non-nil, zero value otherwise.

### GetEncOk

`func (o *Strategy) GetEncOk() (*bool, bool)`

GetEncOk returns a tuple with the Enc field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEnc

`func (o *Strategy) SetEnc(v bool)`

SetEnc sets Enc field to given value.

### HasEnc

`func (o *Strategy) HasEnc() bool`

HasEnc returns a boolean if a field has been set.

### GetSourceListingId

`func (o *Strategy) GetSourceListingId() int32`

GetSourceListingId returns the SourceListingId field if non-nil, zero value otherwise.

### GetSourceListingIdOk

`func (o *Strategy) GetSourceListingIdOk() (*int32, bool)`

GetSourceListingIdOk returns a tuple with the SourceListingId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceListingId

`func (o *Strategy) SetSourceListingId(v int32)`

SetSourceListingId sets SourceListingId field to given value.

### HasSourceListingId

`func (o *Strategy) HasSourceListingId() bool`

HasSourceListingId returns a boolean if a field has been set.

### GetCreatedAt

`func (o *Strategy) GetCreatedAt() time.Time`

GetCreatedAt returns the CreatedAt field if non-nil, zero value otherwise.

### GetCreatedAtOk

`func (o *Strategy) GetCreatedAtOk() (*time.Time, bool)`

GetCreatedAtOk returns a tuple with the CreatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedAt

`func (o *Strategy) SetCreatedAt(v time.Time)`

SetCreatedAt sets CreatedAt field to given value.

### HasCreatedAt

`func (o *Strategy) HasCreatedAt() bool`

HasCreatedAt returns a boolean if a field has been set.

### GetUpdatedAt

`func (o *Strategy) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *Strategy) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *Strategy) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *Strategy) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.

### GetCreatedById

`func (o *Strategy) GetCreatedById() int32`

GetCreatedById returns the CreatedById field if non-nil, zero value otherwise.

### GetCreatedByIdOk

`func (o *Strategy) GetCreatedByIdOk() (*int32, bool)`

GetCreatedByIdOk returns a tuple with the CreatedById field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedById

`func (o *Strategy) SetCreatedById(v int32)`

SetCreatedById sets CreatedById field to given value.

### HasCreatedById

`func (o *Strategy) HasCreatedById() bool`

HasCreatedById returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


