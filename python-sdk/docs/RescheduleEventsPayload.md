# RescheduleEventsPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_urls** | **List[str]** |  | [optional] 

## Example

```python
from webrobot.models.reschedule_events_payload import RescheduleEventsPayload

# TODO update the JSON string below
json = "{}"
# create an instance of RescheduleEventsPayload from a JSON string
reschedule_events_payload_instance = RescheduleEventsPayload.from_json(json)
# print the JSON string representation of the object
print(RescheduleEventsPayload.to_json())

# convert the object into a dict
reschedule_events_payload_dict = reschedule_events_payload_instance.to_dict()
# create an instance of RescheduleEventsPayload from a dict
reschedule_events_payload_from_dict = RescheduleEventsPayload.from_dict(reschedule_events_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


