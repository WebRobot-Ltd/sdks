# TenantInferOddsStructureRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** |  | [optional] 
**section_html** | **str** |  | [optional] 
**html** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_odds_structure_request import TenantInferOddsStructureRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferOddsStructureRequest from a JSON string
tenant_infer_odds_structure_request_instance = TenantInferOddsStructureRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferOddsStructureRequest.to_json())

# convert the object into a dict
tenant_infer_odds_structure_request_dict = tenant_infer_odds_structure_request_instance.to_dict()
# create an instance of TenantInferOddsStructureRequest from a dict
tenant_infer_odds_structure_request_from_dict = TenantInferOddsStructureRequest.from_dict(tenant_infer_odds_structure_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


