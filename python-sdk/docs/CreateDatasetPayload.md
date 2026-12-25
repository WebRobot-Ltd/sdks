# CreateDatasetPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**csv** | **str** |  | [optional] 
**columns** | **List[str]** |  | [optional] 
**rows** | **List[object]** |  | [optional] 

## Example

```python
from webrobot.models.create_dataset_payload import CreateDatasetPayload

# TODO update the JSON string below
json = "{}"
# create an instance of CreateDatasetPayload from a JSON string
create_dataset_payload_instance = CreateDatasetPayload.from_json(json)
# print the JSON string representation of the object
print(CreateDatasetPayload.to_json())

# convert the object into a dict
create_dataset_payload_dict = create_dataset_payload_instance.to_dict()
# create an instance of CreateDatasetPayload from a dict
create_dataset_payload_from_dict = CreateDatasetPayload.from_dict(create_dataset_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


