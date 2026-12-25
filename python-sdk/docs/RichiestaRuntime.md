# RichiestaRuntime


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**engine** | **str** |  | [optional] 
**version** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**notes** | **str** |  | [optional] 

## Example

```python
from webrobot.models.richiesta_runtime import RichiestaRuntime

# TODO update the JSON string below
json = "{}"
# create an instance of RichiestaRuntime from a JSON string
richiesta_runtime_instance = RichiestaRuntime.from_json(json)
# print the JSON string representation of the object
print(RichiestaRuntime.to_json())

# convert the object into a dict
richiesta_runtime_dict = richiesta_runtime_instance.to_dict()
# create an instance of RichiestaRuntime from a dict
richiesta_runtime_from_dict = RichiestaRuntime.from_dict(richiesta_runtime_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


