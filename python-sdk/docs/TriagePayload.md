# TriagePayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**severity** | **str** |  | [optional] 
**assignee** | **str** |  | [optional] 
**resolution_note** | **str** |  | [optional] 
**fix_link** | **str** |  | [optional] 

## Example

```python
from webrobot.models.triage_payload import TriagePayload

# TODO update the JSON string below
json = "{}"
# create an instance of TriagePayload from a JSON string
triage_payload_instance = TriagePayload.from_json(json)
# print the JSON string representation of the object
print(TriagePayload.to_json())

# convert the object into a dict
triage_payload_dict = triage_payload_instance.to_dict()
# create an instance of TriagePayload from a dict
triage_payload_from_dict = TriagePayload.from_dict(triage_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


