# VisibilityRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public** | **bool** |  | [optional] 

## Example

```python
from webrobot.models.visibility_request import VisibilityRequest

# TODO update the JSON string below
json = "{}"
# create an instance of VisibilityRequest from a JSON string
visibility_request_instance = VisibilityRequest.from_json(json)
# print the JSON string representation of the object
print(VisibilityRequest.to_json())

# convert the object into a dict
visibility_request_dict = visibility_request_instance.to_dict()
# create an instance of VisibilityRequest from a dict
visibility_request_from_dict = VisibilityRequest.from_dict(visibility_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


