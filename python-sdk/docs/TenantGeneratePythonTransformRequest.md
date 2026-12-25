# TenantGeneratePythonTransformRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**intent** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**available_columns** | **List[str]** |  | [optional] 
**sample_row** | **Dict[str, object]** |  | [optional] 

## Example

```python
from webrobot.models.tenant_generate_python_transform_request import TenantGeneratePythonTransformRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantGeneratePythonTransformRequest from a JSON string
tenant_generate_python_transform_request_instance = TenantGeneratePythonTransformRequest.from_json(json)
# print the JSON string representation of the object
print(TenantGeneratePythonTransformRequest.to_json())

# convert the object into a dict
tenant_generate_python_transform_request_dict = tenant_generate_python_transform_request_instance.to_dict()
# create an instance of TenantGeneratePythonTransformRequest from a dict
tenant_generate_python_transform_request_from_dict = TenantGeneratePythonTransformRequest.from_dict(tenant_generate_python_transform_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


