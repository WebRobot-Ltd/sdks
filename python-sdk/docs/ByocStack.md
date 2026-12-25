# ByocStack


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**icon** | **str** |  | [optional] 
**category** | **str** |  | [optional] 
**kind** | **str** |  | [optional] 
**helm_repo** | **str** |  | [optional] 
**helm_chart** | **str** |  | [optional] 
**helm_version** | **str** |  | [optional] 
**values_yaml** | **str** |  | [optional] 
**manifest_yaml** | **str** |  | [optional] 
**variables_json** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 

## Example

```python
from webrobot.models.byoc_stack import ByocStack

# TODO update the JSON string below
json = "{}"
# create an instance of ByocStack from a JSON string
byoc_stack_instance = ByocStack.from_json(json)
# print the JSON string representation of the object
print(ByocStack.to_json())

# convert the object into a dict
byoc_stack_dict = byoc_stack_instance.to_dict()
# create an instance of ByocStack from a dict
byoc_stack_from_dict = ByocStack.from_dict(byoc_stack_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


