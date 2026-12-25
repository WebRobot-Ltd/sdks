# TenantCmfOpenRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**geo** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_cmf_open_request import TenantCmfOpenRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantCmfOpenRequest from a JSON string
tenant_cmf_open_request_instance = TenantCmfOpenRequest.from_json(json)
# print the JSON string representation of the object
print(TenantCmfOpenRequest.to_json())

# convert the object into a dict
tenant_cmf_open_request_dict = tenant_cmf_open_request_instance.to_dict()
# create an instance of TenantCmfOpenRequest from a dict
tenant_cmf_open_request_from_dict = TenantCmfOpenRequest.from_dict(tenant_cmf_open_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


