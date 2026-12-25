# TenantInferSegmentRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | [optional] 
**segmentation_prompt** | **str** |  | [optional] 
**html** | **str** |  | [optional] 

## Example

```python
from webrobot.models.tenant_infer_segment_request import TenantInferSegmentRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantInferSegmentRequest from a JSON string
tenant_infer_segment_request_instance = TenantInferSegmentRequest.from_json(json)
# print the JSON string representation of the object
print(TenantInferSegmentRequest.to_json())

# convert the object into a dict
tenant_infer_segment_request_dict = tenant_infer_segment_request_instance.to_dict()
# create an instance of TenantInferSegmentRequest from a dict
tenant_infer_segment_request_from_dict = TenantInferSegmentRequest.from_dict(tenant_infer_segment_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


