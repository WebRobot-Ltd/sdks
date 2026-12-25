# TenantCreateDatasetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**csv** | **str** |  | [optional] 
**columns** | **List[str]** |  | [optional] 
**rows** | **List[object]** |  | [optional] 

## Example

```python
from webrobot.models.tenant_create_dataset_request import TenantCreateDatasetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantCreateDatasetRequest from a JSON string
tenant_create_dataset_request_instance = TenantCreateDatasetRequest.from_json(json)
# print the JSON string representation of the object
print(TenantCreateDatasetRequest.to_json())

# convert the object into a dict
tenant_create_dataset_request_dict = tenant_create_dataset_request_instance.to_dict()
# create an instance of TenantCreateDatasetRequest from a dict
tenant_create_dataset_request_from_dict = TenantCreateDatasetRequest.from_dict(tenant_create_dataset_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


