# HfPublishRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**LocalPath** | Pointer to **string** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **string** |  | [optional] 
**Public** | Pointer to **bool** |  | [optional] 

## Methods

### NewHfPublishRequest

`func NewHfPublishRequest() *HfPublishRequest`

NewHfPublishRequest instantiates a new HfPublishRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewHfPublishRequestWithDefaults

`func NewHfPublishRequestWithDefaults() *HfPublishRequest`

NewHfPublishRequestWithDefaults instantiates a new HfPublishRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetLocalPath

`func (o *HfPublishRequest) GetLocalPath() string`

GetLocalPath returns the LocalPath field if non-nil, zero value otherwise.

### GetLocalPathOk

`func (o *HfPublishRequest) GetLocalPathOk() (*string, bool)`

GetLocalPathOk returns a tuple with the LocalPath field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLocalPath

`func (o *HfPublishRequest) SetLocalPath(v string)`

SetLocalPath sets LocalPath field to given value.

### HasLocalPath

`func (o *HfPublishRequest) HasLocalPath() bool`

HasLocalPath returns a boolean if a field has been set.

### GetName

`func (o *HfPublishRequest) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *HfPublishRequest) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *HfPublishRequest) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *HfPublishRequest) HasName() bool`

HasName returns a boolean if a field has been set.

### GetDescription

`func (o *HfPublishRequest) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *HfPublishRequest) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *HfPublishRequest) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *HfPublishRequest) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### GetPublic

`func (o *HfPublishRequest) GetPublic() bool`

GetPublic returns the Public field if non-nil, zero value otherwise.

### GetPublicOk

`func (o *HfPublishRequest) GetPublicOk() (*bool, bool)`

GetPublicOk returns a tuple with the Public field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPublic

`func (o *HfPublishRequest) SetPublic(v bool)`

SetPublic sets Public field to given value.

### HasPublic

`func (o *HfPublishRequest) HasPublic() bool`

HasPublic returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


