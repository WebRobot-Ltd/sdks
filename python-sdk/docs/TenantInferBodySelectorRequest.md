# TenantInferBodySelectorRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**picked_selector** | **str** |  | [optional] 
**picked_html** | **str** |  | [optional] 
**html** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_body_selector_request import TenantInferBodySelectorRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferBodySelectorRequest from a JSON string
tenant_infer_body_selector_request_instance = TenantInferBodySelectorRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferBodySelectorRequest.to_json())

# convert the object into a dict
tenant_infer_body_selector_request_dict = tenant_infer_body_selector_request_instance.to_dict()
# create an instance of TenantInferBodySelectorRequest from a dict
tenant_infer_body_selector_request_from_dict = TenantInferBodySelectorRequest.from_dict(tenant_infer_body_selector_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


