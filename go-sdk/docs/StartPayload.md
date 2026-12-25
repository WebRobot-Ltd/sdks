# StartPayload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ProfileId** | Pointer to **int32** |  | [optional] 
**ProfileName** | Pointer to **string** |  | [optional] 
**AppUserEmail** | Pointer to **string** |  | [optional] 
**ProfileUrl** | Pointer to **string** |  | [optional] 
**Inputs** | Pointer to **map[string]string** |  | [optional] 
**ForceReauthor** | Pointer to **bool** |  | [optional] 
**MaxBudgetUsd** | Pointer to **float64** |  | [optional] 
**BudgetCeiling** | Pointer to **bool** |  | [optional] 
**MaxTurns** | Pointer to **int32** |  | [optional] 
**LlmProvider** | Pointer to **string** |  | [optional] 
**Namespace** | Pointer to **string** |  | [optional] 
**ClusterSelector** | Pointer to **string** |  | [optional] 
**Image** | Pointer to **string** |  | [optional] 
**WorkingDir** | Pointer to **string** |  | [optional] 
**Entrypoint** | Pointer to **string** |  | [optional] 
**RuntimeEnvYaml** | Pointer to **string** |  | [optional] 
**TtlSeconds** | Pointer to **int32** |  | [optional] 
**ActiveDeadlineSeconds** | Pointer to **int32** |  | [optional] 
**EnvPassthrough** | Pointer to **map[string]string** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 
**ProjectId** | Pointer to **string** |  | [optional] 
**UserId** | Pointer to **string** |  | [optional] 
**HpcCredentialId** | Pointer to **int32** |  | [optional] 
**HpcTime** | Pointer to **string** |  | [optional] 
**HpcPartition** | Pointer to **string** |  | [optional] 
**HpcAccount** | Pointer to **string** |  | [optional] 
**HpcWorkers** | Pointer to **int32** |  | [optional] 
**HpcWorkerCpus** | Pointer to **int32** |  | [optional] 
**HpcNodes** | Pointer to **int32** |  | [optional] 
**HpcLlmModel** | Pointer to **string** |  | [optional] 
**HpcLlmGpus** | Pointer to **int32** |  | [optional] 
**HpcLlmMaxModelLen** | Pointer to **int32** |  | [optional] 
**HpcLlmToolParser** | Pointer to **string** |  | [optional] 
**RunpodCredentialId** | Pointer to **int32** |  | [optional] 
**RunpodGpuType** | Pointer to **string** |  | [optional] 
**RunpodGpuCount** | Pointer to **int32** |  | [optional] 
**RunpodCpuFlavor** | Pointer to **string** |  | [optional] 
**RunpodVcpu** | Pointer to **int32** |  | [optional] 
**RunpodHours** | Pointer to **float64** |  | [optional] 
**RunpodDataCenter** | Pointer to **string** |  | [optional] 
**RunpodCloud** | Pointer to **string** |  | [optional] 
**RunpodDiskGb** | Pointer to **int32** |  | [optional] 
**RunpodLlmModel** | Pointer to **string** |  | [optional] 
**RunpodLlmModelId** | Pointer to **string** |  | [optional] 
**RunpodLlmMaxModelLen** | Pointer to **int32** |  | [optional] 
**RunpodLlmToolParser** | Pointer to **string** |  | [optional] 
**RunpodLlmApi** | Pointer to **string** |  | [optional] 
**RunpodLlmReasoningParser** | Pointer to **string** |  | [optional] 
**RunpodVllmVersion** | Pointer to **string** |  | [optional] 
**Partitioning** | Pointer to **map[string]map[string]interface{}** |  | [optional] 
**UseEphemeralVms** | Pointer to **bool** |  | [optional] 
**VmCount** | Pointer to **int32** |  | [optional] 
**VmSize** | Pointer to **string** |  | [optional] 
**VmRoles** | Pointer to **[]string** |  | [optional] 
**CloudCredentials** | Pointer to **map[string]string** |  | [optional] 
**HetznerCredentialId** | Pointer to **int32** |  | [optional] 
**Engine** | Pointer to **string** |  | [optional] 
**UseEphemeralElasticBrowserVms** | Pointer to **bool** |  | [optional] 
**ElasticBrowserVmCount** | Pointer to **int32** |  | [optional] 
**CamoufoxMode** | Pointer to **string** |  | [optional] 
**ElasticBrowserCloudCredentialId** | Pointer to **int32** |  | [optional] 
**ElasticBrowserVmLifecycle** | Pointer to **string** |  | [optional] 

## Methods

### NewStartPayload

`func NewStartPayload() *StartPayload`

NewStartPayload instantiates a new StartPayload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewStartPayloadWithDefaults

`func NewStartPayloadWithDefaults() *StartPayload`

NewStartPayloadWithDefaults instantiates a new StartPayload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetProfileId

`func (o *StartPayload) GetProfileId() int32`

GetProfileId returns the ProfileId field if non-nil, zero value otherwise.

### GetProfileIdOk

`func (o *StartPayload) GetProfileIdOk() (*int32, bool)`

GetProfileIdOk returns a tuple with the ProfileId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileId

`func (o *StartPayload) SetProfileId(v int32)`

SetProfileId sets ProfileId field to given value.

### HasProfileId

`func (o *StartPayload) HasProfileId() bool`

HasProfileId returns a boolean if a field has been set.

### GetProfileName

`func (o *StartPayload) GetProfileName() string`

GetProfileName returns the ProfileName field if non-nil, zero value otherwise.

### GetProfileNameOk

`func (o *StartPayload) GetProfileNameOk() (*string, bool)`

GetProfileNameOk returns a tuple with the ProfileName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileName

`func (o *StartPayload) SetProfileName(v string)`

SetProfileName sets ProfileName field to given value.

### HasProfileName

`func (o *StartPayload) HasProfileName() bool`

HasProfileName returns a boolean if a field has been set.

### GetAppUserEmail

`func (o *StartPayload) GetAppUserEmail() string`

GetAppUserEmail returns the AppUserEmail field if non-nil, zero value otherwise.

### GetAppUserEmailOk

`func (o *StartPayload) GetAppUserEmailOk() (*string, bool)`

GetAppUserEmailOk returns a tuple with the AppUserEmail field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAppUserEmail

`func (o *StartPayload) SetAppUserEmail(v string)`

SetAppUserEmail sets AppUserEmail field to given value.

### HasAppUserEmail

`func (o *StartPayload) HasAppUserEmail() bool`

HasAppUserEmail returns a boolean if a field has been set.

### GetProfileUrl

`func (o *StartPayload) GetProfileUrl() string`

GetProfileUrl returns the ProfileUrl field if non-nil, zero value otherwise.

### GetProfileUrlOk

`func (o *StartPayload) GetProfileUrlOk() (*string, bool)`

GetProfileUrlOk returns a tuple with the ProfileUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileUrl

`func (o *StartPayload) SetProfileUrl(v string)`

SetProfileUrl sets ProfileUrl field to given value.

### HasProfileUrl

`func (o *StartPayload) HasProfileUrl() bool`

HasProfileUrl returns a boolean if a field has been set.

### GetInputs

`func (o *StartPayload) GetInputs() map[string]string`

GetInputs returns the Inputs field if non-nil, zero value otherwise.

### GetInputsOk

`func (o *StartPayload) GetInputsOk() (*map[string]string, bool)`

GetInputsOk returns a tuple with the Inputs field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetInputs

`func (o *StartPayload) SetInputs(v map[string]string)`

SetInputs sets Inputs field to given value.

### HasInputs

`func (o *StartPayload) HasInputs() bool`

HasInputs returns a boolean if a field has been set.

### GetForceReauthor

`func (o *StartPayload) GetForceReauthor() bool`

GetForceReauthor returns the ForceReauthor field if non-nil, zero value otherwise.

### GetForceReauthorOk

`func (o *StartPayload) GetForceReauthorOk() (*bool, bool)`

GetForceReauthorOk returns a tuple with the ForceReauthor field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetForceReauthor

`func (o *StartPayload) SetForceReauthor(v bool)`

SetForceReauthor sets ForceReauthor field to given value.

### HasForceReauthor

`func (o *StartPayload) HasForceReauthor() bool`

HasForceReauthor returns a boolean if a field has been set.

### GetMaxBudgetUsd

`func (o *StartPayload) GetMaxBudgetUsd() float64`

GetMaxBudgetUsd returns the MaxBudgetUsd field if non-nil, zero value otherwise.

### GetMaxBudgetUsdOk

`func (o *StartPayload) GetMaxBudgetUsdOk() (*float64, bool)`

GetMaxBudgetUsdOk returns a tuple with the MaxBudgetUsd field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMaxBudgetUsd

`func (o *StartPayload) SetMaxBudgetUsd(v float64)`

SetMaxBudgetUsd sets MaxBudgetUsd field to given value.

### HasMaxBudgetUsd

`func (o *StartPayload) HasMaxBudgetUsd() bool`

HasMaxBudgetUsd returns a boolean if a field has been set.

### GetBudgetCeiling

`func (o *StartPayload) GetBudgetCeiling() bool`

GetBudgetCeiling returns the BudgetCeiling field if non-nil, zero value otherwise.

### GetBudgetCeilingOk

`func (o *StartPayload) GetBudgetCeilingOk() (*bool, bool)`

GetBudgetCeilingOk returns a tuple with the BudgetCeiling field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBudgetCeiling

`func (o *StartPayload) SetBudgetCeiling(v bool)`

SetBudgetCeiling sets BudgetCeiling field to given value.

### HasBudgetCeiling

`func (o *StartPayload) HasBudgetCeiling() bool`

HasBudgetCeiling returns a boolean if a field has been set.

### GetMaxTurns

`func (o *StartPayload) GetMaxTurns() int32`

GetMaxTurns returns the MaxTurns field if non-nil, zero value otherwise.

### GetMaxTurnsOk

`func (o *StartPayload) GetMaxTurnsOk() (*int32, bool)`

GetMaxTurnsOk returns a tuple with the MaxTurns field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMaxTurns

`func (o *StartPayload) SetMaxTurns(v int32)`

SetMaxTurns sets MaxTurns field to given value.

### HasMaxTurns

`func (o *StartPayload) HasMaxTurns() bool`

HasMaxTurns returns a boolean if a field has been set.

### GetLlmProvider

`func (o *StartPayload) GetLlmProvider() string`

GetLlmProvider returns the LlmProvider field if non-nil, zero value otherwise.

### GetLlmProviderOk

`func (o *StartPayload) GetLlmProviderOk() (*string, bool)`

GetLlmProviderOk returns a tuple with the LlmProvider field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLlmProvider

`func (o *StartPayload) SetLlmProvider(v string)`

SetLlmProvider sets LlmProvider field to given value.

### HasLlmProvider

`func (o *StartPayload) HasLlmProvider() bool`

HasLlmProvider returns a boolean if a field has been set.

### GetNamespace

`func (o *StartPayload) GetNamespace() string`

GetNamespace returns the Namespace field if non-nil, zero value otherwise.

### GetNamespaceOk

`func (o *StartPayload) GetNamespaceOk() (*string, bool)`

GetNamespaceOk returns a tuple with the Namespace field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNamespace

`func (o *StartPayload) SetNamespace(v string)`

SetNamespace sets Namespace field to given value.

### HasNamespace

`func (o *StartPayload) HasNamespace() bool`

HasNamespace returns a boolean if a field has been set.

### GetClusterSelector

`func (o *StartPayload) GetClusterSelector() string`

GetClusterSelector returns the ClusterSelector field if non-nil, zero value otherwise.

### GetClusterSelectorOk

`func (o *StartPayload) GetClusterSelectorOk() (*string, bool)`

GetClusterSelectorOk returns a tuple with the ClusterSelector field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetClusterSelector

`func (o *StartPayload) SetClusterSelector(v string)`

SetClusterSelector sets ClusterSelector field to given value.

### HasClusterSelector

`func (o *StartPayload) HasClusterSelector() bool`

HasClusterSelector returns a boolean if a field has been set.

### GetImage

`func (o *StartPayload) GetImage() string`

GetImage returns the Image field if non-nil, zero value otherwise.

### GetImageOk

`func (o *StartPayload) GetImageOk() (*string, bool)`

GetImageOk returns a tuple with the Image field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetImage

`func (o *StartPayload) SetImage(v string)`

SetImage sets Image field to given value.

### HasImage

`func (o *StartPayload) HasImage() bool`

HasImage returns a boolean if a field has been set.

### GetWorkingDir

`func (o *StartPayload) GetWorkingDir() string`

GetWorkingDir returns the WorkingDir field if non-nil, zero value otherwise.

### GetWorkingDirOk

`func (o *StartPayload) GetWorkingDirOk() (*string, bool)`

GetWorkingDirOk returns a tuple with the WorkingDir field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWorkingDir

`func (o *StartPayload) SetWorkingDir(v string)`

SetWorkingDir sets WorkingDir field to given value.

### HasWorkingDir

`func (o *StartPayload) HasWorkingDir() bool`

HasWorkingDir returns a boolean if a field has been set.

### GetEntrypoint

`func (o *StartPayload) GetEntrypoint() string`

GetEntrypoint returns the Entrypoint field if non-nil, zero value otherwise.

### GetEntrypointOk

`func (o *StartPayload) GetEntrypointOk() (*string, bool)`

GetEntrypointOk returns a tuple with the Entrypoint field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEntrypoint

`func (o *StartPayload) SetEntrypoint(v string)`

SetEntrypoint sets Entrypoint field to given value.

### HasEntrypoint

`func (o *StartPayload) HasEntrypoint() bool`

HasEntrypoint returns a boolean if a field has been set.

### GetRuntimeEnvYaml

`func (o *StartPayload) GetRuntimeEnvYaml() string`

GetRuntimeEnvYaml returns the RuntimeEnvYaml field if non-nil, zero value otherwise.

### GetRuntimeEnvYamlOk

`func (o *StartPayload) GetRuntimeEnvYamlOk() (*string, bool)`

GetRuntimeEnvYamlOk returns a tuple with the RuntimeEnvYaml field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRuntimeEnvYaml

`func (o *StartPayload) SetRuntimeEnvYaml(v string)`

SetRuntimeEnvYaml sets RuntimeEnvYaml field to given value.

### HasRuntimeEnvYaml

`func (o *StartPayload) HasRuntimeEnvYaml() bool`

HasRuntimeEnvYaml returns a boolean if a field has been set.

### GetTtlSeconds

`func (o *StartPayload) GetTtlSeconds() int32`

GetTtlSeconds returns the TtlSeconds field if non-nil, zero value otherwise.

### GetTtlSecondsOk

`func (o *StartPayload) GetTtlSecondsOk() (*int32, bool)`

GetTtlSecondsOk returns a tuple with the TtlSeconds field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTtlSeconds

`func (o *StartPayload) SetTtlSeconds(v int32)`

SetTtlSeconds sets TtlSeconds field to given value.

### HasTtlSeconds

`func (o *StartPayload) HasTtlSeconds() bool`

HasTtlSeconds returns a boolean if a field has been set.

### GetActiveDeadlineSeconds

`func (o *StartPayload) GetActiveDeadlineSeconds() int32`

GetActiveDeadlineSeconds returns the ActiveDeadlineSeconds field if non-nil, zero value otherwise.

### GetActiveDeadlineSecondsOk

`func (o *StartPayload) GetActiveDeadlineSecondsOk() (*int32, bool)`

GetActiveDeadlineSecondsOk returns a tuple with the ActiveDeadlineSeconds field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetActiveDeadlineSeconds

`func (o *StartPayload) SetActiveDeadlineSeconds(v int32)`

SetActiveDeadlineSeconds sets ActiveDeadlineSeconds field to given value.

### HasActiveDeadlineSeconds

`func (o *StartPayload) HasActiveDeadlineSeconds() bool`

HasActiveDeadlineSeconds returns a boolean if a field has been set.

### GetEnvPassthrough

`func (o *StartPayload) GetEnvPassthrough() map[string]string`

GetEnvPassthrough returns the EnvPassthrough field if non-nil, zero value otherwise.

### GetEnvPassthroughOk

`func (o *StartPayload) GetEnvPassthroughOk() (*map[string]string, bool)`

GetEnvPassthroughOk returns a tuple with the EnvPassthrough field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEnvPassthrough

`func (o *StartPayload) SetEnvPassthrough(v map[string]string)`

SetEnvPassthrough sets EnvPassthrough field to given value.

### HasEnvPassthrough

`func (o *StartPayload) HasEnvPassthrough() bool`

HasEnvPassthrough returns a boolean if a field has been set.

### GetOrganizationId

`func (o *StartPayload) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *StartPayload) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *StartPayload) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *StartPayload) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetProjectId

`func (o *StartPayload) GetProjectId() string`

GetProjectId returns the ProjectId field if non-nil, zero value otherwise.

### GetProjectIdOk

`func (o *StartPayload) GetProjectIdOk() (*string, bool)`

GetProjectIdOk returns a tuple with the ProjectId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProjectId

`func (o *StartPayload) SetProjectId(v string)`

SetProjectId sets ProjectId field to given value.

### HasProjectId

`func (o *StartPayload) HasProjectId() bool`

HasProjectId returns a boolean if a field has been set.

### GetUserId

`func (o *StartPayload) GetUserId() string`

GetUserId returns the UserId field if non-nil, zero value otherwise.

### GetUserIdOk

`func (o *StartPayload) GetUserIdOk() (*string, bool)`

GetUserIdOk returns a tuple with the UserId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUserId

`func (o *StartPayload) SetUserId(v string)`

SetUserId sets UserId field to given value.

### HasUserId

`func (o *StartPayload) HasUserId() bool`

HasUserId returns a boolean if a field has been set.

### GetHpcCredentialId

`func (o *StartPayload) GetHpcCredentialId() int32`

GetHpcCredentialId returns the HpcCredentialId field if non-nil, zero value otherwise.

### GetHpcCredentialIdOk

`func (o *StartPayload) GetHpcCredentialIdOk() (*int32, bool)`

GetHpcCredentialIdOk returns a tuple with the HpcCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcCredentialId

`func (o *StartPayload) SetHpcCredentialId(v int32)`

SetHpcCredentialId sets HpcCredentialId field to given value.

### HasHpcCredentialId

`func (o *StartPayload) HasHpcCredentialId() bool`

HasHpcCredentialId returns a boolean if a field has been set.

### GetHpcTime

`func (o *StartPayload) GetHpcTime() string`

GetHpcTime returns the HpcTime field if non-nil, zero value otherwise.

### GetHpcTimeOk

`func (o *StartPayload) GetHpcTimeOk() (*string, bool)`

GetHpcTimeOk returns a tuple with the HpcTime field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcTime

`func (o *StartPayload) SetHpcTime(v string)`

SetHpcTime sets HpcTime field to given value.

### HasHpcTime

`func (o *StartPayload) HasHpcTime() bool`

HasHpcTime returns a boolean if a field has been set.

### GetHpcPartition

`func (o *StartPayload) GetHpcPartition() string`

GetHpcPartition returns the HpcPartition field if non-nil, zero value otherwise.

### GetHpcPartitionOk

`func (o *StartPayload) GetHpcPartitionOk() (*string, bool)`

GetHpcPartitionOk returns a tuple with the HpcPartition field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcPartition

`func (o *StartPayload) SetHpcPartition(v string)`

SetHpcPartition sets HpcPartition field to given value.

### HasHpcPartition

`func (o *StartPayload) HasHpcPartition() bool`

HasHpcPartition returns a boolean if a field has been set.

### GetHpcAccount

`func (o *StartPayload) GetHpcAccount() string`

GetHpcAccount returns the HpcAccount field if non-nil, zero value otherwise.

### GetHpcAccountOk

`func (o *StartPayload) GetHpcAccountOk() (*string, bool)`

GetHpcAccountOk returns a tuple with the HpcAccount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcAccount

`func (o *StartPayload) SetHpcAccount(v string)`

SetHpcAccount sets HpcAccount field to given value.

### HasHpcAccount

`func (o *StartPayload) HasHpcAccount() bool`

HasHpcAccount returns a boolean if a field has been set.

### GetHpcWorkers

`func (o *StartPayload) GetHpcWorkers() int32`

GetHpcWorkers returns the HpcWorkers field if non-nil, zero value otherwise.

### GetHpcWorkersOk

`func (o *StartPayload) GetHpcWorkersOk() (*int32, bool)`

GetHpcWorkersOk returns a tuple with the HpcWorkers field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcWorkers

`func (o *StartPayload) SetHpcWorkers(v int32)`

SetHpcWorkers sets HpcWorkers field to given value.

### HasHpcWorkers

`func (o *StartPayload) HasHpcWorkers() bool`

HasHpcWorkers returns a boolean if a field has been set.

### GetHpcWorkerCpus

`func (o *StartPayload) GetHpcWorkerCpus() int32`

GetHpcWorkerCpus returns the HpcWorkerCpus field if non-nil, zero value otherwise.

### GetHpcWorkerCpusOk

`func (o *StartPayload) GetHpcWorkerCpusOk() (*int32, bool)`

GetHpcWorkerCpusOk returns a tuple with the HpcWorkerCpus field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcWorkerCpus

`func (o *StartPayload) SetHpcWorkerCpus(v int32)`

SetHpcWorkerCpus sets HpcWorkerCpus field to given value.

### HasHpcWorkerCpus

`func (o *StartPayload) HasHpcWorkerCpus() bool`

HasHpcWorkerCpus returns a boolean if a field has been set.

### GetHpcNodes

`func (o *StartPayload) GetHpcNodes() int32`

GetHpcNodes returns the HpcNodes field if non-nil, zero value otherwise.

### GetHpcNodesOk

`func (o *StartPayload) GetHpcNodesOk() (*int32, bool)`

GetHpcNodesOk returns a tuple with the HpcNodes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcNodes

`func (o *StartPayload) SetHpcNodes(v int32)`

SetHpcNodes sets HpcNodes field to given value.

### HasHpcNodes

`func (o *StartPayload) HasHpcNodes() bool`

HasHpcNodes returns a boolean if a field has been set.

### GetHpcLlmModel

`func (o *StartPayload) GetHpcLlmModel() string`

GetHpcLlmModel returns the HpcLlmModel field if non-nil, zero value otherwise.

### GetHpcLlmModelOk

`func (o *StartPayload) GetHpcLlmModelOk() (*string, bool)`

GetHpcLlmModelOk returns a tuple with the HpcLlmModel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcLlmModel

`func (o *StartPayload) SetHpcLlmModel(v string)`

SetHpcLlmModel sets HpcLlmModel field to given value.

### HasHpcLlmModel

`func (o *StartPayload) HasHpcLlmModel() bool`

HasHpcLlmModel returns a boolean if a field has been set.

### GetHpcLlmGpus

`func (o *StartPayload) GetHpcLlmGpus() int32`

GetHpcLlmGpus returns the HpcLlmGpus field if non-nil, zero value otherwise.

### GetHpcLlmGpusOk

`func (o *StartPayload) GetHpcLlmGpusOk() (*int32, bool)`

GetHpcLlmGpusOk returns a tuple with the HpcLlmGpus field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcLlmGpus

`func (o *StartPayload) SetHpcLlmGpus(v int32)`

SetHpcLlmGpus sets HpcLlmGpus field to given value.

### HasHpcLlmGpus

`func (o *StartPayload) HasHpcLlmGpus() bool`

HasHpcLlmGpus returns a boolean if a field has been set.

### GetHpcLlmMaxModelLen

`func (o *StartPayload) GetHpcLlmMaxModelLen() int32`

GetHpcLlmMaxModelLen returns the HpcLlmMaxModelLen field if non-nil, zero value otherwise.

### GetHpcLlmMaxModelLenOk

`func (o *StartPayload) GetHpcLlmMaxModelLenOk() (*int32, bool)`

GetHpcLlmMaxModelLenOk returns a tuple with the HpcLlmMaxModelLen field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcLlmMaxModelLen

`func (o *StartPayload) SetHpcLlmMaxModelLen(v int32)`

SetHpcLlmMaxModelLen sets HpcLlmMaxModelLen field to given value.

### HasHpcLlmMaxModelLen

`func (o *StartPayload) HasHpcLlmMaxModelLen() bool`

HasHpcLlmMaxModelLen returns a boolean if a field has been set.

### GetHpcLlmToolParser

`func (o *StartPayload) GetHpcLlmToolParser() string`

GetHpcLlmToolParser returns the HpcLlmToolParser field if non-nil, zero value otherwise.

### GetHpcLlmToolParserOk

`func (o *StartPayload) GetHpcLlmToolParserOk() (*string, bool)`

GetHpcLlmToolParserOk returns a tuple with the HpcLlmToolParser field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHpcLlmToolParser

`func (o *StartPayload) SetHpcLlmToolParser(v string)`

SetHpcLlmToolParser sets HpcLlmToolParser field to given value.

### HasHpcLlmToolParser

`func (o *StartPayload) HasHpcLlmToolParser() bool`

HasHpcLlmToolParser returns a boolean if a field has been set.

### GetRunpodCredentialId

`func (o *StartPayload) GetRunpodCredentialId() int32`

GetRunpodCredentialId returns the RunpodCredentialId field if non-nil, zero value otherwise.

### GetRunpodCredentialIdOk

`func (o *StartPayload) GetRunpodCredentialIdOk() (*int32, bool)`

GetRunpodCredentialIdOk returns a tuple with the RunpodCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodCredentialId

`func (o *StartPayload) SetRunpodCredentialId(v int32)`

SetRunpodCredentialId sets RunpodCredentialId field to given value.

### HasRunpodCredentialId

`func (o *StartPayload) HasRunpodCredentialId() bool`

HasRunpodCredentialId returns a boolean if a field has been set.

### GetRunpodGpuType

`func (o *StartPayload) GetRunpodGpuType() string`

GetRunpodGpuType returns the RunpodGpuType field if non-nil, zero value otherwise.

### GetRunpodGpuTypeOk

`func (o *StartPayload) GetRunpodGpuTypeOk() (*string, bool)`

GetRunpodGpuTypeOk returns a tuple with the RunpodGpuType field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodGpuType

`func (o *StartPayload) SetRunpodGpuType(v string)`

SetRunpodGpuType sets RunpodGpuType field to given value.

### HasRunpodGpuType

`func (o *StartPayload) HasRunpodGpuType() bool`

HasRunpodGpuType returns a boolean if a field has been set.

### GetRunpodGpuCount

`func (o *StartPayload) GetRunpodGpuCount() int32`

GetRunpodGpuCount returns the RunpodGpuCount field if non-nil, zero value otherwise.

### GetRunpodGpuCountOk

`func (o *StartPayload) GetRunpodGpuCountOk() (*int32, bool)`

GetRunpodGpuCountOk returns a tuple with the RunpodGpuCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodGpuCount

`func (o *StartPayload) SetRunpodGpuCount(v int32)`

SetRunpodGpuCount sets RunpodGpuCount field to given value.

### HasRunpodGpuCount

`func (o *StartPayload) HasRunpodGpuCount() bool`

HasRunpodGpuCount returns a boolean if a field has been set.

### GetRunpodCpuFlavor

`func (o *StartPayload) GetRunpodCpuFlavor() string`

GetRunpodCpuFlavor returns the RunpodCpuFlavor field if non-nil, zero value otherwise.

### GetRunpodCpuFlavorOk

`func (o *StartPayload) GetRunpodCpuFlavorOk() (*string, bool)`

GetRunpodCpuFlavorOk returns a tuple with the RunpodCpuFlavor field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodCpuFlavor

`func (o *StartPayload) SetRunpodCpuFlavor(v string)`

SetRunpodCpuFlavor sets RunpodCpuFlavor field to given value.

### HasRunpodCpuFlavor

`func (o *StartPayload) HasRunpodCpuFlavor() bool`

HasRunpodCpuFlavor returns a boolean if a field has been set.

### GetRunpodVcpu

`func (o *StartPayload) GetRunpodVcpu() int32`

GetRunpodVcpu returns the RunpodVcpu field if non-nil, zero value otherwise.

### GetRunpodVcpuOk

`func (o *StartPayload) GetRunpodVcpuOk() (*int32, bool)`

GetRunpodVcpuOk returns a tuple with the RunpodVcpu field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodVcpu

`func (o *StartPayload) SetRunpodVcpu(v int32)`

SetRunpodVcpu sets RunpodVcpu field to given value.

### HasRunpodVcpu

`func (o *StartPayload) HasRunpodVcpu() bool`

HasRunpodVcpu returns a boolean if a field has been set.

### GetRunpodHours

`func (o *StartPayload) GetRunpodHours() float64`

GetRunpodHours returns the RunpodHours field if non-nil, zero value otherwise.

### GetRunpodHoursOk

`func (o *StartPayload) GetRunpodHoursOk() (*float64, bool)`

GetRunpodHoursOk returns a tuple with the RunpodHours field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodHours

`func (o *StartPayload) SetRunpodHours(v float64)`

SetRunpodHours sets RunpodHours field to given value.

### HasRunpodHours

`func (o *StartPayload) HasRunpodHours() bool`

HasRunpodHours returns a boolean if a field has been set.

### GetRunpodDataCenter

`func (o *StartPayload) GetRunpodDataCenter() string`

GetRunpodDataCenter returns the RunpodDataCenter field if non-nil, zero value otherwise.

### GetRunpodDataCenterOk

`func (o *StartPayload) GetRunpodDataCenterOk() (*string, bool)`

GetRunpodDataCenterOk returns a tuple with the RunpodDataCenter field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodDataCenter

`func (o *StartPayload) SetRunpodDataCenter(v string)`

SetRunpodDataCenter sets RunpodDataCenter field to given value.

### HasRunpodDataCenter

`func (o *StartPayload) HasRunpodDataCenter() bool`

HasRunpodDataCenter returns a boolean if a field has been set.

### GetRunpodCloud

`func (o *StartPayload) GetRunpodCloud() string`

GetRunpodCloud returns the RunpodCloud field if non-nil, zero value otherwise.

### GetRunpodCloudOk

`func (o *StartPayload) GetRunpodCloudOk() (*string, bool)`

GetRunpodCloudOk returns a tuple with the RunpodCloud field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodCloud

`func (o *StartPayload) SetRunpodCloud(v string)`

SetRunpodCloud sets RunpodCloud field to given value.

### HasRunpodCloud

`func (o *StartPayload) HasRunpodCloud() bool`

HasRunpodCloud returns a boolean if a field has been set.

### GetRunpodDiskGb

`func (o *StartPayload) GetRunpodDiskGb() int32`

GetRunpodDiskGb returns the RunpodDiskGb field if non-nil, zero value otherwise.

### GetRunpodDiskGbOk

`func (o *StartPayload) GetRunpodDiskGbOk() (*int32, bool)`

GetRunpodDiskGbOk returns a tuple with the RunpodDiskGb field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodDiskGb

`func (o *StartPayload) SetRunpodDiskGb(v int32)`

SetRunpodDiskGb sets RunpodDiskGb field to given value.

### HasRunpodDiskGb

`func (o *StartPayload) HasRunpodDiskGb() bool`

HasRunpodDiskGb returns a boolean if a field has been set.

### GetRunpodLlmModel

`func (o *StartPayload) GetRunpodLlmModel() string`

GetRunpodLlmModel returns the RunpodLlmModel field if non-nil, zero value otherwise.

### GetRunpodLlmModelOk

`func (o *StartPayload) GetRunpodLlmModelOk() (*string, bool)`

GetRunpodLlmModelOk returns a tuple with the RunpodLlmModel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodLlmModel

`func (o *StartPayload) SetRunpodLlmModel(v string)`

SetRunpodLlmModel sets RunpodLlmModel field to given value.

### HasRunpodLlmModel

`func (o *StartPayload) HasRunpodLlmModel() bool`

HasRunpodLlmModel returns a boolean if a field has been set.

### GetRunpodLlmModelId

`func (o *StartPayload) GetRunpodLlmModelId() string`

GetRunpodLlmModelId returns the RunpodLlmModelId field if non-nil, zero value otherwise.

### GetRunpodLlmModelIdOk

`func (o *StartPayload) GetRunpodLlmModelIdOk() (*string, bool)`

GetRunpodLlmModelIdOk returns a tuple with the RunpodLlmModelId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodLlmModelId

`func (o *StartPayload) SetRunpodLlmModelId(v string)`

SetRunpodLlmModelId sets RunpodLlmModelId field to given value.

### HasRunpodLlmModelId

`func (o *StartPayload) HasRunpodLlmModelId() bool`

HasRunpodLlmModelId returns a boolean if a field has been set.

### GetRunpodLlmMaxModelLen

`func (o *StartPayload) GetRunpodLlmMaxModelLen() int32`

GetRunpodLlmMaxModelLen returns the RunpodLlmMaxModelLen field if non-nil, zero value otherwise.

### GetRunpodLlmMaxModelLenOk

`func (o *StartPayload) GetRunpodLlmMaxModelLenOk() (*int32, bool)`

GetRunpodLlmMaxModelLenOk returns a tuple with the RunpodLlmMaxModelLen field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodLlmMaxModelLen

`func (o *StartPayload) SetRunpodLlmMaxModelLen(v int32)`

SetRunpodLlmMaxModelLen sets RunpodLlmMaxModelLen field to given value.

### HasRunpodLlmMaxModelLen

`func (o *StartPayload) HasRunpodLlmMaxModelLen() bool`

HasRunpodLlmMaxModelLen returns a boolean if a field has been set.

### GetRunpodLlmToolParser

`func (o *StartPayload) GetRunpodLlmToolParser() string`

GetRunpodLlmToolParser returns the RunpodLlmToolParser field if non-nil, zero value otherwise.

### GetRunpodLlmToolParserOk

`func (o *StartPayload) GetRunpodLlmToolParserOk() (*string, bool)`

GetRunpodLlmToolParserOk returns a tuple with the RunpodLlmToolParser field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodLlmToolParser

`func (o *StartPayload) SetRunpodLlmToolParser(v string)`

SetRunpodLlmToolParser sets RunpodLlmToolParser field to given value.

### HasRunpodLlmToolParser

`func (o *StartPayload) HasRunpodLlmToolParser() bool`

HasRunpodLlmToolParser returns a boolean if a field has been set.

### GetRunpodLlmApi

`func (o *StartPayload) GetRunpodLlmApi() string`

GetRunpodLlmApi returns the RunpodLlmApi field if non-nil, zero value otherwise.

### GetRunpodLlmApiOk

`func (o *StartPayload) GetRunpodLlmApiOk() (*string, bool)`

GetRunpodLlmApiOk returns a tuple with the RunpodLlmApi field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodLlmApi

`func (o *StartPayload) SetRunpodLlmApi(v string)`

SetRunpodLlmApi sets RunpodLlmApi field to given value.

### HasRunpodLlmApi

`func (o *StartPayload) HasRunpodLlmApi() bool`

HasRunpodLlmApi returns a boolean if a field has been set.

### GetRunpodLlmReasoningParser

`func (o *StartPayload) GetRunpodLlmReasoningParser() string`

GetRunpodLlmReasoningParser returns the RunpodLlmReasoningParser field if non-nil, zero value otherwise.

### GetRunpodLlmReasoningParserOk

`func (o *StartPayload) GetRunpodLlmReasoningParserOk() (*string, bool)`

GetRunpodLlmReasoningParserOk returns a tuple with the RunpodLlmReasoningParser field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodLlmReasoningParser

`func (o *StartPayload) SetRunpodLlmReasoningParser(v string)`

SetRunpodLlmReasoningParser sets RunpodLlmReasoningParser field to given value.

### HasRunpodLlmReasoningParser

`func (o *StartPayload) HasRunpodLlmReasoningParser() bool`

HasRunpodLlmReasoningParser returns a boolean if a field has been set.

### GetRunpodVllmVersion

`func (o *StartPayload) GetRunpodVllmVersion() string`

GetRunpodVllmVersion returns the RunpodVllmVersion field if non-nil, zero value otherwise.

### GetRunpodVllmVersionOk

`func (o *StartPayload) GetRunpodVllmVersionOk() (*string, bool)`

GetRunpodVllmVersionOk returns a tuple with the RunpodVllmVersion field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRunpodVllmVersion

`func (o *StartPayload) SetRunpodVllmVersion(v string)`

SetRunpodVllmVersion sets RunpodVllmVersion field to given value.

### HasRunpodVllmVersion

`func (o *StartPayload) HasRunpodVllmVersion() bool`

HasRunpodVllmVersion returns a boolean if a field has been set.

### GetPartitioning

`func (o *StartPayload) GetPartitioning() map[string]map[string]interface{}`

GetPartitioning returns the Partitioning field if non-nil, zero value otherwise.

### GetPartitioningOk

`func (o *StartPayload) GetPartitioningOk() (*map[string]map[string]interface{}, bool)`

GetPartitioningOk returns a tuple with the Partitioning field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPartitioning

`func (o *StartPayload) SetPartitioning(v map[string]map[string]interface{})`

SetPartitioning sets Partitioning field to given value.

### HasPartitioning

`func (o *StartPayload) HasPartitioning() bool`

HasPartitioning returns a boolean if a field has been set.

### GetUseEphemeralVms

`func (o *StartPayload) GetUseEphemeralVms() bool`

GetUseEphemeralVms returns the UseEphemeralVms field if non-nil, zero value otherwise.

### GetUseEphemeralVmsOk

`func (o *StartPayload) GetUseEphemeralVmsOk() (*bool, bool)`

GetUseEphemeralVmsOk returns a tuple with the UseEphemeralVms field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUseEphemeralVms

`func (o *StartPayload) SetUseEphemeralVms(v bool)`

SetUseEphemeralVms sets UseEphemeralVms field to given value.

### HasUseEphemeralVms

`func (o *StartPayload) HasUseEphemeralVms() bool`

HasUseEphemeralVms returns a boolean if a field has been set.

### GetVmCount

`func (o *StartPayload) GetVmCount() int32`

GetVmCount returns the VmCount field if non-nil, zero value otherwise.

### GetVmCountOk

`func (o *StartPayload) GetVmCountOk() (*int32, bool)`

GetVmCountOk returns a tuple with the VmCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVmCount

`func (o *StartPayload) SetVmCount(v int32)`

SetVmCount sets VmCount field to given value.

### HasVmCount

`func (o *StartPayload) HasVmCount() bool`

HasVmCount returns a boolean if a field has been set.

### GetVmSize

`func (o *StartPayload) GetVmSize() string`

GetVmSize returns the VmSize field if non-nil, zero value otherwise.

### GetVmSizeOk

`func (o *StartPayload) GetVmSizeOk() (*string, bool)`

GetVmSizeOk returns a tuple with the VmSize field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVmSize

`func (o *StartPayload) SetVmSize(v string)`

SetVmSize sets VmSize field to given value.

### HasVmSize

`func (o *StartPayload) HasVmSize() bool`

HasVmSize returns a boolean if a field has been set.

### GetVmRoles

`func (o *StartPayload) GetVmRoles() []string`

GetVmRoles returns the VmRoles field if non-nil, zero value otherwise.

### GetVmRolesOk

`func (o *StartPayload) GetVmRolesOk() (*[]string, bool)`

GetVmRolesOk returns a tuple with the VmRoles field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVmRoles

`func (o *StartPayload) SetVmRoles(v []string)`

SetVmRoles sets VmRoles field to given value.

### HasVmRoles

`func (o *StartPayload) HasVmRoles() bool`

HasVmRoles returns a boolean if a field has been set.

### GetCloudCredentials

`func (o *StartPayload) GetCloudCredentials() map[string]string`

GetCloudCredentials returns the CloudCredentials field if non-nil, zero value otherwise.

### GetCloudCredentialsOk

`func (o *StartPayload) GetCloudCredentialsOk() (*map[string]string, bool)`

GetCloudCredentialsOk returns a tuple with the CloudCredentials field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCloudCredentials

`func (o *StartPayload) SetCloudCredentials(v map[string]string)`

SetCloudCredentials sets CloudCredentials field to given value.

### HasCloudCredentials

`func (o *StartPayload) HasCloudCredentials() bool`

HasCloudCredentials returns a boolean if a field has been set.

### GetHetznerCredentialId

`func (o *StartPayload) GetHetznerCredentialId() int32`

GetHetznerCredentialId returns the HetznerCredentialId field if non-nil, zero value otherwise.

### GetHetznerCredentialIdOk

`func (o *StartPayload) GetHetznerCredentialIdOk() (*int32, bool)`

GetHetznerCredentialIdOk returns a tuple with the HetznerCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHetznerCredentialId

`func (o *StartPayload) SetHetznerCredentialId(v int32)`

SetHetznerCredentialId sets HetznerCredentialId field to given value.

### HasHetznerCredentialId

`func (o *StartPayload) HasHetznerCredentialId() bool`

HasHetznerCredentialId returns a boolean if a field has been set.

### GetEngine

`func (o *StartPayload) GetEngine() string`

GetEngine returns the Engine field if non-nil, zero value otherwise.

### GetEngineOk

`func (o *StartPayload) GetEngineOk() (*string, bool)`

GetEngineOk returns a tuple with the Engine field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEngine

`func (o *StartPayload) SetEngine(v string)`

SetEngine sets Engine field to given value.

### HasEngine

`func (o *StartPayload) HasEngine() bool`

HasEngine returns a boolean if a field has been set.

### GetUseEphemeralElasticBrowserVms

`func (o *StartPayload) GetUseEphemeralElasticBrowserVms() bool`

GetUseEphemeralElasticBrowserVms returns the UseEphemeralElasticBrowserVms field if non-nil, zero value otherwise.

### GetUseEphemeralElasticBrowserVmsOk

`func (o *StartPayload) GetUseEphemeralElasticBrowserVmsOk() (*bool, bool)`

GetUseEphemeralElasticBrowserVmsOk returns a tuple with the UseEphemeralElasticBrowserVms field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUseEphemeralElasticBrowserVms

`func (o *StartPayload) SetUseEphemeralElasticBrowserVms(v bool)`

SetUseEphemeralElasticBrowserVms sets UseEphemeralElasticBrowserVms field to given value.

### HasUseEphemeralElasticBrowserVms

`func (o *StartPayload) HasUseEphemeralElasticBrowserVms() bool`

HasUseEphemeralElasticBrowserVms returns a boolean if a field has been set.

### GetElasticBrowserVmCount

`func (o *StartPayload) GetElasticBrowserVmCount() int32`

GetElasticBrowserVmCount returns the ElasticBrowserVmCount field if non-nil, zero value otherwise.

### GetElasticBrowserVmCountOk

`func (o *StartPayload) GetElasticBrowserVmCountOk() (*int32, bool)`

GetElasticBrowserVmCountOk returns a tuple with the ElasticBrowserVmCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetElasticBrowserVmCount

`func (o *StartPayload) SetElasticBrowserVmCount(v int32)`

SetElasticBrowserVmCount sets ElasticBrowserVmCount field to given value.

### HasElasticBrowserVmCount

`func (o *StartPayload) HasElasticBrowserVmCount() bool`

HasElasticBrowserVmCount returns a boolean if a field has been set.

### GetCamoufoxMode

`func (o *StartPayload) GetCamoufoxMode() string`

GetCamoufoxMode returns the CamoufoxMode field if non-nil, zero value otherwise.

### GetCamoufoxModeOk

`func (o *StartPayload) GetCamoufoxModeOk() (*string, bool)`

GetCamoufoxModeOk returns a tuple with the CamoufoxMode field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCamoufoxMode

`func (o *StartPayload) SetCamoufoxMode(v string)`

SetCamoufoxMode sets CamoufoxMode field to given value.

### HasCamoufoxMode

`func (o *StartPayload) HasCamoufoxMode() bool`

HasCamoufoxMode returns a boolean if a field has been set.

### GetElasticBrowserCloudCredentialId

`func (o *StartPayload) GetElasticBrowserCloudCredentialId() int32`

GetElasticBrowserCloudCredentialId returns the ElasticBrowserCloudCredentialId field if non-nil, zero value otherwise.

### GetElasticBrowserCloudCredentialIdOk

`func (o *StartPayload) GetElasticBrowserCloudCredentialIdOk() (*int32, bool)`

GetElasticBrowserCloudCredentialIdOk returns a tuple with the ElasticBrowserCloudCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetElasticBrowserCloudCredentialId

`func (o *StartPayload) SetElasticBrowserCloudCredentialId(v int32)`

SetElasticBrowserCloudCredentialId sets ElasticBrowserCloudCredentialId field to given value.

### HasElasticBrowserCloudCredentialId

`func (o *StartPayload) HasElasticBrowserCloudCredentialId() bool`

HasElasticBrowserCloudCredentialId returns a boolean if a field has been set.

### GetElasticBrowserVmLifecycle

`func (o *StartPayload) GetElasticBrowserVmLifecycle() string`

GetElasticBrowserVmLifecycle returns the ElasticBrowserVmLifecycle field if non-nil, zero value otherwise.

### GetElasticBrowserVmLifecycleOk

`func (o *StartPayload) GetElasticBrowserVmLifecycleOk() (*string, bool)`

GetElasticBrowserVmLifecycleOk returns a tuple with the ElasticBrowserVmLifecycle field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetElasticBrowserVmLifecycle

`func (o *StartPayload) SetElasticBrowserVmLifecycle(v string)`

SetElasticBrowserVmLifecycle sets ElasticBrowserVmLifecycle field to given value.

### HasElasticBrowserVmLifecycle

`func (o *StartPayload) HasElasticBrowserVmLifecycle() bool`

HasElasticBrowserVmLifecycle returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


