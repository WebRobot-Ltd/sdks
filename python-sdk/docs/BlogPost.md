# BlogPost


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**site** | **str** |  | [optional] 
**slug** | **str** |  | [optional] 
**legacy_path** | **str** |  | [optional] 
**lang** | **str** |  | [optional] 
**title** | **str** |  | [optional] 
**excerpt** | **str** |  | [optional] 
**content_html** | **str** |  | [optional] 
**cover_image_url** | **str** |  | [optional] 
**author_name** | **str** |  | [optional] 
**categories** | **List[str]** |  | [optional] 
**tags** | **List[str]** |  | [optional] 
**seo_title** | **str** |  | [optional] 
**seo_description** | **str** |  | [optional] 
**canonical_url** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**published_at** | **str** |  | [optional] 
**source** | **str** |  | [optional] 
**source_id** | **str** |  | [optional] 
**created_by** | **str** |  | [optional] 
**updated_by** | **str** |  | [optional] 
**created_at** | **str** |  | [optional] 
**updated_at** | **str** |  | [optional] 
**path** | **str** |  | [optional] 

## Example

```python
from webrobot.models.blog_post import BlogPost

# TODO update the JSON string below
json = "{}"
# create an instance of BlogPost from a JSON string
blog_post_instance = BlogPost.from_json(json)
# print the JSON string representation of the object
print(BlogPost.to_json())

# convert the object into a dict
blog_post_dict = blog_post_instance.to_dict()
# create an instance of BlogPost from a dict
blog_post_from_dict = BlogPost.from_dict(blog_post_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


