# SendPayload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**To** | Pointer to **string** |  | [optional] 
**Cc** | Pointer to **string** |  | [optional] 
**Subject** | Pointer to **string** |  | [optional] 
**Body** | Pointer to **string** |  | [optional] 
**Html** | Pointer to **bool** |  | [optional] 
**OrganizationId** | Pointer to **string** |  | [optional] 

## Methods

### NewSendPayload

`func NewSendPayload() *SendPayload`

NewSendPayload instantiates a new SendPayload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSendPayloadWithDefaults

`func NewSendPayloadWithDefaults() *SendPayload`

NewSendPayloadWithDefaults instantiates a new SendPayload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetTo

`func (o *SendPayload) GetTo() string`

GetTo returns the To field if non-nil, zero value otherwise.

### GetToOk

`func (o *SendPayload) GetToOk() (*string, bool)`

GetToOk returns a tuple with the To field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTo

`func (o *SendPayload) SetTo(v string)`

SetTo sets To field to given value.

### HasTo

`func (o *SendPayload) HasTo() bool`

HasTo returns a boolean if a field has been set.

### GetCc

`func (o *SendPayload) GetCc() string`

GetCc returns the Cc field if non-nil, zero value otherwise.

### GetCcOk

`func (o *SendPayload) GetCcOk() (*string, bool)`

GetCcOk returns a tuple with the Cc field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCc

`func (o *SendPayload) SetCc(v string)`

SetCc sets Cc field to given value.

### HasCc

`func (o *SendPayload) HasCc() bool`

HasCc returns a boolean if a field has been set.

### GetSubject

`func (o *SendPayload) GetSubject() string`

GetSubject returns the Subject field if non-nil, zero value otherwise.

### GetSubjectOk

`func (o *SendPayload) GetSubjectOk() (*string, bool)`

GetSubjectOk returns a tuple with the Subject field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSubject

`func (o *SendPayload) SetSubject(v string)`

SetSubject sets Subject field to given value.

### HasSubject

`func (o *SendPayload) HasSubject() bool`

HasSubject returns a boolean if a field has been set.

### GetBody

`func (o *SendPayload) GetBody() string`

GetBody returns the Body field if non-nil, zero value otherwise.

### GetBodyOk

`func (o *SendPayload) GetBodyOk() (*string, bool)`

GetBodyOk returns a tuple with the Body field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBody

`func (o *SendPayload) SetBody(v string)`

SetBody sets Body field to given value.

### HasBody

`func (o *SendPayload) HasBody() bool`

HasBody returns a boolean if a field has been set.

### GetHtml

`func (o *SendPayload) GetHtml() bool`

GetHtml returns the Html field if non-nil, zero value otherwise.

### GetHtmlOk

`func (o *SendPayload) GetHtmlOk() (*bool, bool)`

GetHtmlOk returns a tuple with the Html field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHtml

`func (o *SendPayload) SetHtml(v bool)`

SetHtml sets Html field to given value.

### HasHtml

`func (o *SendPayload) HasHtml() bool`

HasHtml returns a boolean if a field has been set.

### GetOrganizationId

`func (o *SendPayload) GetOrganizationId() string`

GetOrganizationId returns the OrganizationId field if non-nil, zero value otherwise.

### GetOrganizationIdOk

`func (o *SendPayload) GetOrganizationIdOk() (*string, bool)`

GetOrganizationIdOk returns a tuple with the OrganizationId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOrganizationId

`func (o *SendPayload) SetOrganizationId(v string)`

SetOrganizationId sets OrganizationId field to given value.

### HasOrganizationId

`func (o *SendPayload) HasOrganizationId() bool`

HasOrganizationId returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


