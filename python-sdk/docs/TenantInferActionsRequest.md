# TenantInferActionsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**intent** | **str** |  | [optional] 
**stage_name** | **str** |  | [optional] 
**arg_name** | **str** |  | [optional] 
**arg_description** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_actions_request import TenantInferActionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferActionsRequest from a JSON string
tenant_infer_actions_request_instance = TenantInferActionsRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferActionsRequest.to_json())

# convert the object into a dict
tenant_infer_actions_request_dict = tenant_infer_actions_request_instance.to_dict()
# create an instance of TenantInferActionsRequest from a dict
tenant_infer_actions_request_from_dict = TenantInferActionsRequest.from_dict(tenant_infer_actions_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


