# UsagePayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organization_id** | **str** |  | [optional] 
**ref** | **str** |  | [optional] 
**slug** | **str** |  | [optional] 
**model** | **str** |  | [optional] 
**tokens_in** | **int** |  | [optional] 
**tokens_out** | **int** |  | [optional] 
**cache_read** | **int** |  | [optional] 
**cache_write** | **int** |  | [optional] 

## Example

```python
from webrobot.models.usage_payload import UsagePayload

# TODO update the JSON string below
json = "{}"
# create an instance of UsagePayload from a JSON string
usage_payload_instance = UsagePayload.from_json(json)
# print the JSON string representation of the object
print(UsagePayload.to_json())

# convert the object into a dict
usage_payload_dict = usage_payload_instance.to_dict()
# create an instance of UsagePayload from a dict
usage_payload_from_dict = UsagePayload.from_dict(usage_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


