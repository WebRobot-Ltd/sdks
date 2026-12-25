# HfPublishRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**local_path** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**public** | **bool** |  | [optional] 

## Example

```python
from webrobot.models.hf_publish_request import HfPublishRequest

# TODO update the JSON string below
json = "{}"
# create an instance of HfPublishRequest from a JSON string
hf_publish_request_instance = HfPublishRequest.from_json(json)
# print the JSON string representation of the object
print(HfPublishRequest.to_json())

# convert the object into a dict
hf_publish_request_dict = hf_publish_request_instance.to_dict()
# create an instance of HfPublishRequest from a dict
hf_publish_request_from_dict = HfPublishRequest.from_dict(hf_publish_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


