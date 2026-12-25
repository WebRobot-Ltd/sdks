# DraftRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**manifest** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**layout** | **str** |  | [optional] 

## Example

```python
from webrobot.models.draft_request import DraftRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DraftRequest from a JSON string
draft_request_instance = DraftRequest.from_json(json)
# print the JSON string representation of the object
print(DraftRequest.to_json())

# convert the object into a dict
draft_request_dict = draft_request_instance.to_dict()
# create an instance of DraftRequest from a dict
draft_request_from_dict = DraftRequest.from_dict(draft_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


