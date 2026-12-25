# TenantApplyVariablesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pipeline_name** | **str** |  | [optional] 
**pipeline_yaml** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_apply_variables_request import TenantApplyVariablesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantApplyVariablesRequest from a JSON string
tenant_apply_variables_request_instance = TenantApplyVariablesRequest.from_json(json)
# print the JSON string representation of the object
print(TenantApplyVariablesRequest.to_json())

# convert the object into a dict
tenant_apply_variables_request_dict = tenant_apply_variables_request_instance.to_dict()
# create an instance of TenantApplyVariablesRequest from a dict
tenant_apply_variables_request_from_dict = TenantApplyVariablesRequest.from_dict(tenant_apply_variables_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


