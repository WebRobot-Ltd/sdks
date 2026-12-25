# ByocHardCluster

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | Pointer to **int32** |  | [optional] 
**ClusterId** | Pointer to **string** |  | [optional] 
**DisplayName** | Pointer to **string** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 
**OrgName** | Pointer to **string** |  | [optional] 
**Endpoint** | Pointer to **string** |  | [optional] 
**Provider** | Pointer to **string** |  | [optional] 
**Region** | Pointer to **string** |  | [optional] 
**Channel** | Pointer to **string** |  | [optional] 
**NodeCount** | Pointer to **int32** |  | [optional] 
**ProvisioningStatus** | Pointer to **string** |  | [optional] 
**LicenseStatus** | Pointer to **string** |  | [optional] 
**EntitlementsJson** | Pointer to **string** |  | [optional] 
**LastSeenAt** | Pointer to **time.Time** |  | [optional] 
**LastMetricsJson** | Pointer to **string** |  | [optional] 
**SetupFeePaid** | Pointer to **bool** |  | [optional] 
**PricePerNodeEur** | Pointer to **int32** |  | [optional] 
**DiscountPercent** | Pointer to **int32** |  | [optional] 
**MonthlyPriceEur** | Pointer to **int32** |  | [optional] 
**ProvisionedAt** | Pointer to **time.Time** |  | [optional] 
**ProvisionedBy** | Pointer to **string** |  | [optional] 
**HeartbeatSecretHash** | Pointer to **string** |  | [optional] 
**AccessRequestId** | Pointer to **int32** |  | [optional] 
**HetznerCredentialId** | Pointer to **int32** |  | [optional] 
**DnsZone** | Pointer to **string** |  | [optional] 
**HcloudSshKeyId** | Pointer to **string** |  | [optional] 
**BastionName** | Pointer to **string** |  | [optional] 
**OverlayBackend** | Pointer to **string** |  | [optional] 
**NodeIps** | Pointer to **string** |  | [optional] 
**SshKeySecret** | Pointer to **string** |  | [optional] 
**SshKey** | Pointer to **string** |  | [optional] 
**SshCredentialId** | Pointer to **int32** |  | [optional] 
**CommitmentMonths** | Pointer to **int32** |  | [optional] 
**MinBillableNodes** | Pointer to **int32** |  | [optional] 
**CommitmentUntil** | Pointer to **string** |  | [optional] 
**TrialEndsAt** | Pointer to **string** |  | [optional] 
**BillingMode** | Pointer to **string** |  | [optional] 
**LicensePaidThrough** | Pointer to **time.Time** |  | [optional] 
**GraceDays** | Pointer to **int32** |  | [optional] 
**TenancyMode** | Pointer to **string** |  | [optional] 
**Notes** | Pointer to **string** |  | [optional] 
**CreatedAt** | Pointer to **time.Time** |  | [optional] 
**UpdatedAt** | Pointer to **time.Time** |  | [optional] 

## Methods

### NewByocHardCluster

`func NewByocHardCluster() *ByocHardCluster`

NewByocHardCluster instantiates a new ByocHardCluster object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewByocHardClusterWithDefaults

`func NewByocHardClusterWithDefaults() *ByocHardCluster`

NewByocHardClusterWithDefaults instantiates a new ByocHardCluster object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *ByocHardCluster) GetId() int32`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *ByocHardCluster) GetIdOk() (*int32, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *ByocHardCluster) SetId(v int32)`

SetId sets Id field to given value.

### HasId

`func (o *ByocHardCluster) HasId() bool`

HasId returns a boolean if a field has been set.

### GetClusterId

`func (o *ByocHardCluster) GetClusterId() string`

GetClusterId returns the ClusterId field if non-nil, zero value otherwise.

### GetClusterIdOk

`func (o *ByocHardCluster) GetClusterIdOk() (*string, bool)`

GetClusterIdOk returns a tuple with the ClusterId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetClusterId

`func (o *ByocHardCluster) SetClusterId(v string)`

SetClusterId sets ClusterId field to given value.

### HasClusterId

`func (o *ByocHardCluster) HasClusterId() bool`

HasClusterId returns a boolean if a field has been set.

### GetDisplayName

`func (o *ByocHardCluster) GetDisplayName() string`

GetDisplayName returns the DisplayName field if non-nil, zero value otherwise.

### GetDisplayNameOk

`func (o *ByocHardCluster) GetDisplayNameOk() (*string, bool)`

GetDisplayNameOk returns a tuple with the DisplayName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDisplayName

`func (o *ByocHardCluster) SetDisplayName(v string)`

SetDisplayName sets DisplayName field to given value.

### HasDisplayName

`func (o *ByocHardCluster) HasDisplayName() bool`

HasDisplayName returns a boolean if a field has been set.

### GetOrganizationId

`func (o *ByocHardCluster) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *ByocHardCluster) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *ByocHardCluster) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *ByocHardCluster) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.

### GetOrgName

`func (o *ByocHardCluster) GetOrgName() string`

GetOrgName returns the OrgName field if non-nil, zero value otherwise.

### GetOrgNameOk

`func (o *ByocHardCluster) GetOrgNameOk() (*string, bool)`

GetOrgNameOk returns a tuple with the OrgName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrgName

`func (o *ByocHardCluster) SetOrgName(v string)`

SetOrgName sets OrgName field to given value.

### HasOrgName

`func (o *ByocHardCluster) HasOrgName() bool`

HasOrgName returns a boolean if a field has been set.

### GetEndpoint

`func (o *ByocHardCluster) GetEndpoint() string`

GetEndpoint returns the Endpoint field if non-nil, zero value otherwise.

### GetEndpointOk

`func (o *ByocHardCluster) GetEndpointOk() (*string, bool)`

GetEndpointOk returns a tuple with the Endpoint field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEndpoint

`func (o *ByocHardCluster) SetEndpoint(v string)`

SetEndpoint sets Endpoint field to given value.

### HasEndpoint

`func (o *ByocHardCluster) HasEndpoint() bool`

HasEndpoint returns a boolean if a field has been set.

### GetProvider

`func (o *ByocHardCluster) GetProvider() string`

GetProvider returns the Provider field if non-nil, zero value otherwise.

### GetProviderOk

`func (o *ByocHardCluster) GetProviderOk() (*string, bool)`

GetProviderOk returns a tuple with the Provider field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProvider

`func (o *ByocHardCluster) SetProvider(v string)`

SetProvider sets Provider field to given value.

### HasProvider

`func (o *ByocHardCluster) HasProvider() bool`

HasProvider returns a boolean if a field has been set.

### GetRegion

`func (o *ByocHardCluster) GetRegion() string`

GetRegion returns the Region field if non-nil, zero value otherwise.

### GetRegionOk

`func (o *ByocHardCluster) GetRegionOk() (*string, bool)`

GetRegionOk returns a tuple with the Region field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRegion

`func (o *ByocHardCluster) SetRegion(v string)`

SetRegion sets Region field to given value.

### HasRegion

`func (o *ByocHardCluster) HasRegion() bool`

HasRegion returns a boolean if a field has been set.

### GetChannel

`func (o *ByocHardCluster) GetChannel() string`

GetChannel returns the Channel field if non-nil, zero value otherwise.

### GetChannelOk

`func (o *ByocHardCluster) GetChannelOk() (*string, bool)`

GetChannelOk returns a tuple with the Channel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannel

`func (o *ByocHardCluster) SetChannel(v string)`

SetChannel sets Channel field to given value.

### HasChannel

`func (o *ByocHardCluster) HasChannel() bool`

HasChannel returns a boolean if a field has been set.

### GetNodeCount

`func (o *ByocHardCluster) GetNodeCount() int32`

GetNodeCount returns the NodeCount field if non-nil, zero value otherwise.

### GetNodeCountOk

`func (o *ByocHardCluster) GetNodeCountOk() (*int32, bool)`

GetNodeCountOk returns a tuple with the NodeCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNodeCount

`func (o *ByocHardCluster) SetNodeCount(v int32)`

SetNodeCount sets NodeCount field to given value.

### HasNodeCount

`func (o *ByocHardCluster) HasNodeCount() bool`

HasNodeCount returns a boolean if a field has been set.

### GetProvisioningStatus

`func (o *ByocHardCluster) GetProvisioningStatus() string`

GetProvisioningStatus returns the ProvisioningStatus field if non-nil, zero value otherwise.

### GetProvisioningStatusOk

`func (o *ByocHardCluster) GetProvisioningStatusOk() (*string, bool)`

GetProvisioningStatusOk returns a tuple with the ProvisioningStatus field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProvisioningStatus

`func (o *ByocHardCluster) SetProvisioningStatus(v string)`

SetProvisioningStatus sets ProvisioningStatus field to given value.

### HasProvisioningStatus

`func (o *ByocHardCluster) HasProvisioningStatus() bool`

HasProvisioningStatus returns a boolean if a field has been set.

### GetLicenseStatus

`func (o *ByocHardCluster) GetLicenseStatus() string`

GetLicenseStatus returns the LicenseStatus field if non-nil, zero value otherwise.

### GetLicenseStatusOk

`func (o *ByocHardCluster) GetLicenseStatusOk() (*string, bool)`

GetLicenseStatusOk returns a tuple with the LicenseStatus field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLicenseStatus

`func (o *ByocHardCluster) SetLicenseStatus(v string)`

SetLicenseStatus sets LicenseStatus field to given value.

### HasLicenseStatus

`func (o *ByocHardCluster) HasLicenseStatus() bool`

HasLicenseStatus returns a boolean if a field has been set.

### GetEntitlementsJson

`func (o *ByocHardCluster) GetEntitlementsJson() string`

GetEntitlementsJson returns the EntitlementsJson field if non-nil, zero value otherwise.

### GetEntitlementsJsonOk

`func (o *ByocHardCluster) GetEntitlementsJsonOk() (*string, bool)`

GetEntitlementsJsonOk returns a tuple with the EntitlementsJson field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEntitlementsJson

`func (o *ByocHardCluster) SetEntitlementsJson(v string)`

SetEntitlementsJson sets EntitlementsJson field to given value.

### HasEntitlementsJson

`func (o *ByocHardCluster) HasEntitlementsJson() bool`

HasEntitlementsJson returns a boolean if a field has been set.

### GetLastSeenAt

`func (o *ByocHardCluster) GetLastSeenAt() time.Time`

GetLastSeenAt returns the LastSeenAt field if non-nil, zero value otherwise.

### GetLastSeenAtOk

`func (o *ByocHardCluster) GetLastSeenAtOk() (*time.Time, bool)`

GetLastSeenAtOk returns a tuple with the LastSeenAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLastSeenAt

`func (o *ByocHardCluster) SetLastSeenAt(v time.Time)`

SetLastSeenAt sets LastSeenAt field to given value.

### HasLastSeenAt

`func (o *ByocHardCluster) HasLastSeenAt() bool`

HasLastSeenAt returns a boolean if a field has been set.

### GetLastMetricsJson

`func (o *ByocHardCluster) GetLastMetricsJson() string`

GetLastMetricsJson returns the LastMetricsJson field if non-nil, zero value otherwise.

### GetLastMetricsJsonOk

`func (o *ByocHardCluster) GetLastMetricsJsonOk() (*string, bool)`

GetLastMetricsJsonOk returns a tuple with the LastMetricsJson field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLastMetricsJson

`func (o *ByocHardCluster) SetLastMetricsJson(v string)`

SetLastMetricsJson sets LastMetricsJson field to given value.

### HasLastMetricsJson

`func (o *ByocHardCluster) HasLastMetricsJson() bool`

HasLastMetricsJson returns a boolean if a field has been set.

### GetSetupFeePaid

`func (o *ByocHardCluster) GetSetupFeePaid() bool`

GetSetupFeePaid returns the SetupFeePaid field if non-nil, zero value otherwise.

### GetSetupFeePaidOk

`func (o *ByocHardCluster) GetSetupFeePaidOk() (*bool, bool)`

GetSetupFeePaidOk returns a tuple with the SetupFeePaid field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSetupFeePaid

`func (o *ByocHardCluster) SetSetupFeePaid(v bool)`

SetSetupFeePaid sets SetupFeePaid field to given value.

### HasSetupFeePaid

`func (o *ByocHardCluster) HasSetupFeePaid() bool`

HasSetupFeePaid returns a boolean if a field has been set.

### GetPricePerNodeEur

`func (o *ByocHardCluster) GetPricePerNodeEur() int32`

GetPricePerNodeEur returns the PricePerNodeEur field if non-nil, zero value otherwise.

### GetPricePerNodeEurOk

`func (o *ByocHardCluster) GetPricePerNodeEurOk() (*int32, bool)`

GetPricePerNodeEurOk returns a tuple with the PricePerNodeEur field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPricePerNodeEur

`func (o *ByocHardCluster) SetPricePerNodeEur(v int32)`

SetPricePerNodeEur sets PricePerNodeEur field to given value.

### HasPricePerNodeEur

`func (o *ByocHardCluster) HasPricePerNodeEur() bool`

HasPricePerNodeEur returns a boolean if a field has been set.

### GetDiscountPercent

`func (o *ByocHardCluster) GetDiscountPercent() int32`

GetDiscountPercent returns the DiscountPercent field if non-nil, zero value otherwise.

### GetDiscountPercentOk

`func (o *ByocHardCluster) GetDiscountPercentOk() (*int32, bool)`

GetDiscountPercentOk returns a tuple with the DiscountPercent field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDiscountPercent

`func (o *ByocHardCluster) SetDiscountPercent(v int32)`

SetDiscountPercent sets DiscountPercent field to given value.

### HasDiscountPercent

`func (o *ByocHardCluster) HasDiscountPercent() bool`

HasDiscountPercent returns a boolean if a field has been set.

### GetMonthlyPriceEur

`func (o *ByocHardCluster) GetMonthlyPriceEur() int32`

GetMonthlyPriceEur returns the MonthlyPriceEur field if non-nil, zero value otherwise.

### GetMonthlyPriceEurOk

`func (o *ByocHardCluster) GetMonthlyPriceEurOk() (*int32, bool)`

GetMonthlyPriceEurOk returns a tuple with the MonthlyPriceEur field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMonthlyPriceEur

`func (o *ByocHardCluster) SetMonthlyPriceEur(v int32)`

SetMonthlyPriceEur sets MonthlyPriceEur field to given value.

### HasMonthlyPriceEur

`func (o *ByocHardCluster) HasMonthlyPriceEur() bool`

HasMonthlyPriceEur returns a boolean if a field has been set.

### GetProvisionedAt

`func (o *ByocHardCluster) GetProvisionedAt() time.Time`

GetProvisionedAt returns the ProvisionedAt field if non-nil, zero value otherwise.

### GetProvisionedAtOk

`func (o *ByocHardCluster) GetProvisionedAtOk() (*time.Time, bool)`

GetProvisionedAtOk returns a tuple with the ProvisionedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProvisionedAt

`func (o *ByocHardCluster) SetProvisionedAt(v time.Time)`

SetProvisionedAt sets ProvisionedAt field to given value.

### HasProvisionedAt

`func (o *ByocHardCluster) HasProvisionedAt() bool`

HasProvisionedAt returns a boolean if a field has been set.

### GetProvisionedBy

`func (o *ByocHardCluster) GetProvisionedBy() string`

GetProvisionedBy returns the ProvisionedBy field if non-nil, zero value otherwise.

### GetProvisionedByOk

`func (o *ByocHardCluster) GetProvisionedByOk() (*string, bool)`

GetProvisionedByOk returns a tuple with the ProvisionedBy field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProvisionedBy

`func (o *ByocHardCluster) SetProvisionedBy(v string)`

SetProvisionedBy sets ProvisionedBy field to given value.

### HasProvisionedBy

`func (o *ByocHardCluster) HasProvisionedBy() bool`

HasProvisionedBy returns a boolean if a field has been set.

### GetHeartbeatSecretHash

`func (o *ByocHardCluster) GetHeartbeatSecretHash() string`

GetHeartbeatSecretHash returns the HeartbeatSecretHash field if non-nil, zero value otherwise.

### GetHeartbeatSecretHashOk

`func (o *ByocHardCluster) GetHeartbeatSecretHashOk() (*string, bool)`

GetHeartbeatSecretHashOk returns a tuple with the HeartbeatSecretHash field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHeartbeatSecretHash

`func (o *ByocHardCluster) SetHeartbeatSecretHash(v string)`

SetHeartbeatSecretHash sets HeartbeatSecretHash field to given value.

### HasHeartbeatSecretHash

`func (o *ByocHardCluster) HasHeartbeatSecretHash() bool`

HasHeartbeatSecretHash returns a boolean if a field has been set.

### GetAccessRequestId

`func (o *ByocHardCluster) GetAccessRequestId() int32`

GetAccessRequestId returns the AccessRequestId field if non-nil, zero value otherwise.

### GetAccessRequestIdOk

`func (o *ByocHardCluster) GetAccessRequestIdOk() (*int32, bool)`

GetAccessRequestIdOk returns a tuple with the AccessRequestId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAccessRequestId

`func (o *ByocHardCluster) SetAccessRequestId(v int32)`

SetAccessRequestId sets AccessRequestId field to given value.

### HasAccessRequestId

`func (o *ByocHardCluster) HasAccessRequestId() bool`

HasAccessRequestId returns a boolean if a field has been set.

### GetHetznerCredentialId

`func (o *ByocHardCluster) GetHetznerCredentialId() int32`

GetHetznerCredentialId returns the HetznerCredentialId field if non-nil, zero value otherwise.

### GetHetznerCredentialIdOk

`func (o *ByocHardCluster) GetHetznerCredentialIdOk() (*int32, bool)`

GetHetznerCredentialIdOk returns a tuple with the HetznerCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHetznerCredentialId

`func (o *ByocHardCluster) SetHetznerCredentialId(v int32)`

SetHetznerCredentialId sets HetznerCredentialId field to given value.

### HasHetznerCredentialId

`func (o *ByocHardCluster) HasHetznerCredentialId() bool`

HasHetznerCredentialId returns a boolean if a field has been set.

### GetDnsZone

`func (o *ByocHardCluster) GetDnsZone() string`

GetDnsZone returns the DnsZone field if non-nil, zero value otherwise.

### GetDnsZoneOk

`func (o *ByocHardCluster) GetDnsZoneOk() (*string, bool)`

GetDnsZoneOk returns a tuple with the DnsZone field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDnsZone

`func (o *ByocHardCluster) SetDnsZone(v string)`

SetDnsZone sets DnsZone field to given value.

### HasDnsZone

`func (o *ByocHardCluster) HasDnsZone() bool`

HasDnsZone returns a boolean if a field has been set.

### GetHcloudSshKeyId

`func (o *ByocHardCluster) GetHcloudSshKeyId() string`

GetHcloudSshKeyId returns the HcloudSshKeyId field if non-nil, zero value otherwise.

### GetHcloudSshKeyIdOk

`func (o *ByocHardCluster) GetHcloudSshKeyIdOk() (*string, bool)`

GetHcloudSshKeyIdOk returns a tuple with the HcloudSshKeyId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHcloudSshKeyId

`func (o *ByocHardCluster) SetHcloudSshKeyId(v string)`

SetHcloudSshKeyId sets HcloudSshKeyId field to given value.

### HasHcloudSshKeyId

`func (o *ByocHardCluster) HasHcloudSshKeyId() bool`

HasHcloudSshKeyId returns a boolean if a field has been set.

### GetBastionName

`func (o *ByocHardCluster) GetBastionName() string`

GetBastionName returns the BastionName field if non-nil, zero value otherwise.

### GetBastionNameOk

`func (o *ByocHardCluster) GetBastionNameOk() (*string, bool)`

GetBastionNameOk returns a tuple with the BastionName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBastionName

`func (o *ByocHardCluster) SetBastionName(v string)`

SetBastionName sets BastionName field to given value.

### HasBastionName

`func (o *ByocHardCluster) HasBastionName() bool`

HasBastionName returns a boolean if a field has been set.

### GetOverlayBackend

`func (o *ByocHardCluster) GetOverlayBackend() string`

GetOverlayBackend returns the OverlayBackend field if non-nil, zero value otherwise.

### GetOverlayBackendOk

`func (o *ByocHardCluster) GetOverlayBackendOk() (*string, bool)`

GetOverlayBackendOk returns a tuple with the OverlayBackend field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOverlayBackend

`func (o *ByocHardCluster) SetOverlayBackend(v string)`

SetOverlayBackend sets OverlayBackend field to given value.

### HasOverlayBackend

`func (o *ByocHardCluster) HasOverlayBackend() bool`

HasOverlayBackend returns a boolean if a field has been set.

### GetNodeIps

`func (o *ByocHardCluster) GetNodeIps() string`

GetNodeIps returns the NodeIps field if non-nil, zero value otherwise.

### GetNodeIpsOk

`func (o *ByocHardCluster) GetNodeIpsOk() (*string, bool)`

GetNodeIpsOk returns a tuple with the NodeIps field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNodeIps

`func (o *ByocHardCluster) SetNodeIps(v string)`

SetNodeIps sets NodeIps field to given value.

### HasNodeIps

`func (o *ByocHardCluster) HasNodeIps() bool`

HasNodeIps returns a boolean if a field has been set.

### GetSshKeySecret

`func (o *ByocHardCluster) GetSshKeySecret() string`

GetSshKeySecret returns the SshKeySecret field if non-nil, zero value otherwise.

### GetSshKeySecretOk

`func (o *ByocHardCluster) GetSshKeySecretOk() (*string, bool)`

GetSshKeySecretOk returns a tuple with the SshKeySecret field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSshKeySecret

`func (o *ByocHardCluster) SetSshKeySecret(v string)`

SetSshKeySecret sets SshKeySecret field to given value.

### HasSshKeySecret

`func (o *ByocHardCluster) HasSshKeySecret() bool`

HasSshKeySecret returns a boolean if a field has been set.

### GetSshKey

`func (o *ByocHardCluster) GetSshKey() string`

GetSshKey returns the SshKey field if non-nil, zero value otherwise.

### GetSshKeyOk

`func (o *ByocHardCluster) GetSshKeyOk() (*string, bool)`

GetSshKeyOk returns a tuple with the SshKey field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSshKey

`func (o *ByocHardCluster) SetSshKey(v string)`

SetSshKey sets SshKey field to given value.

### HasSshKey

`func (o *ByocHardCluster) HasSshKey() bool`

HasSshKey returns a boolean if a field has been set.

### GetSshCredentialId

`func (o *ByocHardCluster) GetSshCredentialId() int32`

GetSshCredentialId returns the SshCredentialId field if non-nil, zero value otherwise.

### GetSshCredentialIdOk

`func (o *ByocHardCluster) GetSshCredentialIdOk() (*int32, bool)`

GetSshCredentialIdOk returns a tuple with the SshCredentialId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSshCredentialId

`func (o *ByocHardCluster) SetSshCredentialId(v int32)`

SetSshCredentialId sets SshCredentialId field to given value.

### HasSshCredentialId

`func (o *ByocHardCluster) HasSshCredentialId() bool`

HasSshCredentialId returns a boolean if a field has been set.

### GetCommitmentMonths

`func (o *ByocHardCluster) GetCommitmentMonths() int32`

GetCommitmentMonths returns the CommitmentMonths field if non-nil, zero value otherwise.

### GetCommitmentMonthsOk

`func (o *ByocHardCluster) GetCommitmentMonthsOk() (*int32, bool)`

GetCommitmentMonthsOk returns a tuple with the CommitmentMonths field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCommitmentMonths

`func (o *ByocHardCluster) SetCommitmentMonths(v int32)`

SetCommitmentMonths sets CommitmentMonths field to given value.

### HasCommitmentMonths

`func (o *ByocHardCluster) HasCommitmentMonths() bool`

HasCommitmentMonths returns a boolean if a field has been set.

### GetMinBillableNodes

`func (o *ByocHardCluster) GetMinBillableNodes() int32`

GetMinBillableNodes returns the MinBillableNodes field if non-nil, zero value otherwise.

### GetMinBillableNodesOk

`func (o *ByocHardCluster) GetMinBillableNodesOk() (*int32, bool)`

GetMinBillableNodesOk returns a tuple with the MinBillableNodes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMinBillableNodes

`func (o *ByocHardCluster) SetMinBillableNodes(v int32)`

SetMinBillableNodes sets MinBillableNodes field to given value.

### HasMinBillableNodes

`func (o *ByocHardCluster) HasMinBillableNodes() bool`

HasMinBillableNodes returns a boolean if a field has been set.

### GetCommitmentUntil

`func (o *ByocHardCluster) GetCommitmentUntil() string`

GetCommitmentUntil returns the CommitmentUntil field if non-nil, zero value otherwise.

### GetCommitmentUntilOk

`func (o *ByocHardCluster) GetCommitmentUntilOk() (*string, bool)`

GetCommitmentUntilOk returns a tuple with the CommitmentUntil field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCommitmentUntil

`func (o *ByocHardCluster) SetCommitmentUntil(v string)`

SetCommitmentUntil sets CommitmentUntil field to given value.

### HasCommitmentUntil

`func (o *ByocHardCluster) HasCommitmentUntil() bool`

HasCommitmentUntil returns a boolean if a field has been set.

### GetTrialEndsAt

`func (o *ByocHardCluster) GetTrialEndsAt() string`

GetTrialEndsAt returns the TrialEndsAt field if non-nil, zero value otherwise.

### GetTrialEndsAtOk

`func (o *ByocHardCluster) GetTrialEndsAtOk() (*string, bool)`

GetTrialEndsAtOk returns a tuple with the TrialEndsAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTrialEndsAt

`func (o *ByocHardCluster) SetTrialEndsAt(v string)`

SetTrialEndsAt sets TrialEndsAt field to given value.

### HasTrialEndsAt

`func (o *ByocHardCluster) HasTrialEndsAt() bool`

HasTrialEndsAt returns a boolean if a field has been set.

### GetBillingMode

`func (o *ByocHardCluster) GetBillingMode() string`

GetBillingMode returns the BillingMode field if non-nil, zero value otherwise.

### GetBillingModeOk

`func (o *ByocHardCluster) GetBillingModeOk() (*string, bool)`

GetBillingModeOk returns a tuple with the BillingMode field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBillingMode

`func (o *ByocHardCluster) SetBillingMode(v string)`

SetBillingMode sets BillingMode field to given value.

### HasBillingMode

`func (o *ByocHardCluster) HasBillingMode() bool`

HasBillingMode returns a boolean if a field has been set.

### GetLicensePaidThrough

`func (o *ByocHardCluster) GetLicensePaidThrough() time.Time`

GetLicensePaidThrough returns the LicensePaidThrough field if non-nil, zero value otherwise.

### GetLicensePaidThroughOk

`func (o *ByocHardCluster) GetLicensePaidThroughOk() (*time.Time, bool)`

GetLicensePaidThroughOk returns a tuple with the LicensePaidThrough field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLicensePaidThrough

`func (o *ByocHardCluster) SetLicensePaidThrough(v time.Time)`

SetLicensePaidThrough sets LicensePaidThrough field to given value.

### HasLicensePaidThrough

`func (o *ByocHardCluster) HasLicensePaidThrough() bool`

HasLicensePaidThrough returns a boolean if a field has been set.

### GetGraceDays

`func (o *ByocHardCluster) GetGraceDays() int32`

GetGraceDays returns the GraceDays field if non-nil, zero value otherwise.

### GetGraceDaysOk

`func (o *ByocHardCluster) GetGraceDaysOk() (*int32, bool)`

GetGraceDaysOk returns a tuple with the GraceDays field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetGraceDays

`func (o *ByocHardCluster) SetGraceDays(v int32)`

SetGraceDays sets GraceDays field to given value.

### HasGraceDays

`func (o *ByocHardCluster) HasGraceDays() bool`

HasGraceDays returns a boolean if a field has been set.

### GetTenancyMode

`func (o *ByocHardCluster) GetTenancyMode() string`

GetTenancyMode returns the TenancyMode field if non-nil, zero value otherwise.

### GetTenancyModeOk

`func (o *ByocHardCluster) GetTenancyModeOk() (*string, bool)`

GetTenancyModeOk returns a tuple with the TenancyMode field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTenancyMode

`func (o *ByocHardCluster) SetTenancyMode(v string)`

SetTenancyMode sets TenancyMode field to given value.

### HasTenancyMode

`func (o *ByocHardCluster) HasTenancyMode() bool`

HasTenancyMode returns a boolean if a field has been set.

### GetNotes

`func (o *ByocHardCluster) GetNotes() string`

GetNotes returns the Notes field if non-nil, zero value otherwise.

### GetNotesOk

`func (o *ByocHardCluster) GetNotesOk() (*string, bool)`

GetNotesOk returns a tuple with the Notes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNotes

`func (o *ByocHardCluster) SetNotes(v string)`

SetNotes sets Notes field to given value.

### HasNotes

`func (o *ByocHardCluster) HasNotes() bool`

HasNotes returns a boolean if a field has been set.

### GetCreatedAt

`func (o *ByocHardCluster) GetCreatedAt() time.Time`

GetCreatedAt returns the CreatedAt field if non-nil, zero value otherwise.

### GetCreatedAtOk

`func (o *ByocHardCluster) GetCreatedAtOk() (*time.Time, bool)`

GetCreatedAtOk returns a tuple with the CreatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedAt

`func (o *ByocHardCluster) SetCreatedAt(v time.Time)`

SetCreatedAt sets CreatedAt field to given value.

### HasCreatedAt

`func (o *ByocHardCluster) HasCreatedAt() bool`

HasCreatedAt returns a boolean if a field has been set.

### GetUpdatedAt

`func (o *ByocHardCluster) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *ByocHardCluster) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *ByocHardCluster) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *ByocHardCluster) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


