# PublishPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**manifest** | **str** |  | [optional] 
**publish_state** | **str** |  | [optional] 
**runtime_credential_id** | **str** |  | [optional] 

## Example

```python
from webrobot.models.publish_payload import PublishPayload

# TODO update the JSON string below
json = "{}"
# create an instance of PublishPayload from a JSON string
publish_payload_instance = PublishPayload.from_json(json)
# print the JSON string representation of the object
print(PublishPayload.to_json())

# convert the object into a dict
publish_payload_dict = publish_payload_instance.to_dict()
# create an instance of PublishPayload from a dict
publish_payload_from_dict = PublishPayload.from_dict(publish_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


