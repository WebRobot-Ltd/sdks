# TenantInferFieldsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**intent** | **str** |  | [optional] 
**container_selector** | **str** |  | [optional] 
**stage_name** | **str** |  | [optional] 
**html** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_fields_request import TenantInferFieldsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferFieldsRequest from a JSON string
tenant_infer_fields_request_instance = TenantInferFieldsRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferFieldsRequest.to_json())

# convert the object into a dict
tenant_infer_fields_request_dict = tenant_infer_fields_request_instance.to_dict()
# create an instance of TenantInferFieldsRequest from a dict
tenant_infer_fields_request_from_dict = TenantInferFieldsRequest.from_dict(tenant_infer_fields_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


