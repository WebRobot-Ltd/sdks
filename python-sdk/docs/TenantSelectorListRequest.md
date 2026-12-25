# TenantSelectorListRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | **List[Dict[str, object]]** |  | [optional] 
**html** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_selector_list_request import TenantSelectorListRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantSelectorListRequest from a JSON string
tenant_selector_list_request_instance = TenantSelectorListRequest.from_json(json)
# print the JSON string representation of the object
print(TenantSelectorListRequest.to_json())

# convert the object into a dict
tenant_selector_list_request_dict = tenant_selector_list_request_instance.to_dict()
# create an instance of TenantSelectorListRequest from a dict
tenant_selector_list_request_from_dict = TenantSelectorListRequest.from_dict(tenant_selector_list_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


