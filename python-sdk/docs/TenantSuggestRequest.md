# TenantSuggestRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**intent** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_suggest_request import TenantSuggestRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantSuggestRequest from a JSON string
tenant_suggest_request_instance = TenantSuggestRequest.from_json(json)
# print the JSON string representation of the object
print(TenantSuggestRequest.to_json())

# convert the object into a dict
tenant_suggest_request_dict = tenant_suggest_request_instance.to_dict()
# create an instance of TenantSuggestRequest from a dict
tenant_suggest_request_from_dict = TenantSuggestRequest.from_dict(tenant_suggest_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


