# FetchPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**folder** | **str** |  | [optional] 
**limit** | **int** |  | [optional] 
**unread_only** | **bool** |  | [optional] 
**organization_id** | **str** |  | [optional] 

## Example

```python
from webrobot.models.fetch_payload import FetchPayload

# TODO update the JSON string below
json = "{}"
# create an instance of FetchPayload from a JSON string
fetch_payload_instance = FetchPayload.from_json(json)
# print the JSON string representation of the object
print(FetchPayload.to_json())

# convert the object into a dict
fetch_payload_dict = fetch_payload_instance.to_dict()
# create an instance of FetchPayload from a dict
fetch_payload_from_dict = FetchPayload.from_dict(fetch_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


