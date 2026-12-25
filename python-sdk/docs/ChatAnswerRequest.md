# ChatAnswerRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chat_id** | **str** |  | [optional] 
**text** | **str** |  | [optional] 

## Example

```python
from webrobot.models.chat_answer_request import ChatAnswerRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ChatAnswerRequest from a JSON string
chat_answer_request_instance = ChatAnswerRequest.from_json(json)
# print the JSON string representation of the object
print(ChatAnswerRequest.to_json())

# convert the object into a dict
chat_answer_request_dict = chat_answer_request_instance.to_dict()
# create an instance of ChatAnswerRequest from a dict
chat_answer_request_from_dict = ChatAnswerRequest.from_dict(chat_answer_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


