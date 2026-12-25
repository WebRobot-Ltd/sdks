# AdminRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**summary** | **str** |  | [optional] 
**category** | **str** |  | [optional] 
**manifest** | **str** |  | [optional] 
**position** | **int** |  | [optional] 
**listed** | **bool** |  | [optional] 

## Example

```python
from webrobot.models.admin_request import AdminRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AdminRequest from a JSON string
admin_request_instance = AdminRequest.from_json(json)
# print the JSON string representation of the object
print(AdminRequest.to_json())

# convert the object into a dict
admin_request_dict = admin_request_instance.to_dict()
# create an instance of AdminRequest from a dict
admin_request_from_dict = AdminRequest.from_dict(admin_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


