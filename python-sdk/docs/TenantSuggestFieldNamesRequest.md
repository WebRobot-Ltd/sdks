# TenantSuggestFieldNamesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | **List[Dict[str, object]]** |  | [optional] 
**stage_name** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_suggest_field_names_request import TenantSuggestFieldNamesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantSuggestFieldNamesRequest from a JSON string
tenant_suggest_field_names_request_instance = TenantSuggestFieldNamesRequest.from_json(json)
# print the JSON string representation of the object
print(TenantSuggestFieldNamesRequest.to_json())

# convert the object into a dict
tenant_suggest_field_names_request_dict = tenant_suggest_field_names_request_instance.to_dict()
# create an instance of TenantSuggestFieldNamesRequest from a dict
tenant_suggest_field_names_request_from_dict = TenantSuggestFieldNamesRequest.from_dict(tenant_suggest_field_names_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


