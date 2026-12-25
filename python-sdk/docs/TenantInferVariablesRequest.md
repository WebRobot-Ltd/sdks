# TenantInferVariablesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pipeline_yaml** | **str** |  | [optional] 
**dataset_columns** | **List[str]** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_variables_request import TenantInferVariablesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferVariablesRequest from a JSON string
tenant_infer_variables_request_instance = TenantInferVariablesRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferVariablesRequest.to_json())

# convert the object into a dict
tenant_infer_variables_request_dict = tenant_infer_variables_request_instance.to_dict()
# create an instance of TenantInferVariablesRequest from a dict
tenant_infer_variables_request_from_dict = TenantInferVariablesRequest.from_dict(tenant_infer_variables_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


