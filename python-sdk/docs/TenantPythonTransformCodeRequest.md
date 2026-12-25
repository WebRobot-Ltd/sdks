# TenantPythonTransformCodeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**function_body** | **str** |  | [optional] 
**code** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_python_transform_code_request import TenantPythonTransformCodeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantPythonTransformCodeRequest from a JSON string
tenant_python_transform_code_request_instance = TenantPythonTransformCodeRequest.from_json(json)
# print the JSON string representation of the object
print(TenantPythonTransformCodeRequest.to_json())

# convert the object into a dict
tenant_python_transform_code_request_dict = tenant_python_transform_code_request_instance.to_dict()
# create an instance of TenantPythonTransformCodeRequest from a dict
tenant_python_transform_code_request_from_dict = TenantPythonTransformCodeRequest.from_dict(tenant_python_transform_code_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


