# TenantInferSelectorRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**intent** | **str** |  | [optional] 
**stage_name** | **str** |  | [optional] 
**arg_name** | **str** |  | [optional] 
**arg_description** | **str** |  | [optional] 
**html** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_selector_request import TenantInferSelectorRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferSelectorRequest from a JSON string
tenant_infer_selector_request_instance = TenantInferSelectorRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferSelectorRequest.to_json())

# convert the object into a dict
tenant_infer_selector_request_dict = tenant_infer_selector_request_instance.to_dict()
# create an instance of TenantInferSelectorRequest from a dict
tenant_infer_selector_request_from_dict = TenantInferSelectorRequest.from_dict(tenant_infer_selector_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


