# BlogPost

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | Pointer to **int64** |  | [optional] 
**Site** | Pointer to **string** |  | [optional] 
**Slug** | Pointer to **string** |  | [optional] 
**LegacyPath** | Pointer to **string** |  | [optional] 
**Lang** | Pointer to **string** |  | [optional] 
**Title** | Pointer to **string** |  | [optional] 
**Excerpt** | Pointer to **string** |  | [optional] 
**ContentHtml** | Pointer to **string** |  | [optional] 
**CoverImageUrl** | Pointer to **string** |  | [optional] 
**AuthorName** | Pointer to **string** |  | [optional] 
**Categories** | Pointer to **[]string** |  | [optional] 
**Tags** | Pointer to **[]string** |  | [optional] 
**SeoTitle** | Pointer to **string** |  | [optional] 
**SeoDescription** | Pointer to **string** |  | [optional] 
**CanonicalUrl** | Pointer to **string** |  | [optional] 
**Status** | Pointer to **string** |  | [optional] 
**PublishedAt** | Pointer to **string** |  | [optional] 
**Source** | Pointer to **string** |  | [optional] 
**SourceId** | Pointer to **string** |  | [optional] 
**CreatedBy** | Pointer to **string** |  | [optional] 
**UpdatedBy** | Pointer to **string** |  | [optional] 
**CreatedAt** | Pointer to **string** |  | [optional] 
**UpdatedAt** | Pointer to **string** |  | [optional] 
**Path** | Pointer to **string** |  | [optional] 

## Methods

### NewBlogPost

`func NewBlogPost() *BlogPost`

NewBlogPost instantiates a new BlogPost object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBlogPostWithDefaults

`func NewBlogPostWithDefaults() *BlogPost`

NewBlogPostWithDefaults instantiates a new BlogPost object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *BlogPost) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *BlogPost) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *BlogPost) SetId(v int64)`

SetId sets Id field to given value.

### HasId

`func (o *BlogPost) HasId() bool`

HasId returns a boolean if a field has been set.

### GetSite

`func (o *BlogPost) GetSite() string`

GetSite returns the Site field if non-nil, zero value otherwise.

### GetSiteOk

`func (o *BlogPost) GetSiteOk() (*string, bool)`

GetSiteOk returns a tuple with the Site field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSite

`func (o *BlogPost) SetSite(v string)`

SetSite sets Site field to given value.

### HasSite

`func (o *BlogPost) HasSite() bool`

HasSite returns a boolean if a field has been set.

### GetSlug

`func (o *BlogPost) GetSlug() string`

GetSlug returns the Slug field if non-nil, zero value otherwise.

### GetSlugOk

`func (o *BlogPost) GetSlugOk() (*string, bool)`

GetSlugOk returns a tuple with the Slug field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSlug

`func (o *BlogPost) SetSlug(v string)`

SetSlug sets Slug field to given value.

### HasSlug

`func (o *BlogPost) HasSlug() bool`

HasSlug returns a boolean if a field has been set.

### GetLegacyPath

`func (o *BlogPost) GetLegacyPath() string`

GetLegacyPath returns the LegacyPath field if non-nil, zero value otherwise.

### GetLegacyPathOk

`func (o *BlogPost) GetLegacyPathOk() (*string, bool)`

GetLegacyPathOk returns a tuple with the LegacyPath field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLegacyPath

`func (o *BlogPost) SetLegacyPath(v string)`

SetLegacyPath sets LegacyPath field to given value.

### HasLegacyPath

`func (o *BlogPost) HasLegacyPath() bool`

HasLegacyPath returns a boolean if a field has been set.

### GetLang

`func (o *BlogPost) GetLang() string`

GetLang returns the Lang field if non-nil, zero value otherwise.

### GetLangOk

`func (o *BlogPost) GetLangOk() (*string, bool)`

GetLangOk returns a tuple with the Lang field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLang

`func (o *BlogPost) SetLang(v string)`

SetLang sets Lang field to given value.

### HasLang

`func (o *BlogPost) HasLang() bool`

HasLang returns a boolean if a field has been set.

### GetTitle

`func (o *BlogPost) GetTitle() string`

GetTitle returns the Title field if non-nil, zero value otherwise.

### GetTitleOk

`func (o *BlogPost) GetTitleOk() (*string, bool)`

GetTitleOk returns a tuple with the Title field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTitle

`func (o *BlogPost) SetTitle(v string)`

SetTitle sets Title field to given value.

### HasTitle

`func (o *BlogPost) HasTitle() bool`

HasTitle returns a boolean if a field has been set.

### GetExcerpt

`func (o *BlogPost) GetExcerpt() string`

GetExcerpt returns the Excerpt field if non-nil, zero value otherwise.

### GetExcerptOk

`func (o *BlogPost) GetExcerptOk() (*string, bool)`

GetExcerptOk returns a tuple with the Excerpt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExcerpt

`func (o *BlogPost) SetExcerpt(v string)`

SetExcerpt sets Excerpt field to given value.

### HasExcerpt

`func (o *BlogPost) HasExcerpt() bool`

HasExcerpt returns a boolean if a field has been set.

### GetContentHtml

`func (o *BlogPost) GetContentHtml() string`

GetContentHtml returns the ContentHtml field if non-nil, zero value otherwise.

### GetContentHtmlOk

`func (o *BlogPost) GetContentHtmlOk() (*string, bool)`

GetContentHtmlOk returns a tuple with the ContentHtml field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContentHtml

`func (o *BlogPost) SetContentHtml(v string)`

SetContentHtml sets ContentHtml field to given value.

### HasContentHtml

`func (o *BlogPost) HasContentHtml() bool`

HasContentHtml returns a boolean if a field has been set.

### GetCoverImageUrl

`func (o *BlogPost) GetCoverImageUrl() string`

GetCoverImageUrl returns the CoverImageUrl field if non-nil, zero value otherwise.

### GetCoverImageUrlOk

`func (o *BlogPost) GetCoverImageUrlOk() (*string, bool)`

GetCoverImageUrlOk returns a tuple with the CoverImageUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCoverImageUrl

`func (o *BlogPost) SetCoverImageUrl(v string)`

SetCoverImageUrl sets CoverImageUrl field to given value.

### HasCoverImageUrl

`func (o *BlogPost) HasCoverImageUrl() bool`

HasCoverImageUrl returns a boolean if a field has been set.

### GetAuthorName

`func (o *BlogPost) GetAuthorName() string`

GetAuthorName returns the AuthorName field if non-nil, zero value otherwise.

### GetAuthorNameOk

`func (o *BlogPost) GetAuthorNameOk() (*string, bool)`

GetAuthorNameOk returns a tuple with the AuthorName field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAuthorName

`func (o *BlogPost) SetAuthorName(v string)`

SetAuthorName sets AuthorName field to given value.

### HasAuthorName

`func (o *BlogPost) HasAuthorName() bool`

HasAuthorName returns a boolean if a field has been set.

### GetCategories

`func (o *BlogPost) GetCategories() []string`

GetCategories returns the Categories field if non-nil, zero value otherwise.

### GetCategoriesOk

`func (o *BlogPost) GetCategoriesOk() (*[]string, bool)`

GetCategoriesOk returns a tuple with the Categories field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCategories

`func (o *BlogPost) SetCategories(v []string)`

SetCategories sets Categories field to given value.

### HasCategories

`func (o *BlogPost) HasCategories() bool`

HasCategories returns a boolean if a field has been set.

### GetTags

`func (o *BlogPost) GetTags() []string`

GetTags returns the Tags field if non-nil, zero value otherwise.

### GetTagsOk

`func (o *BlogPost) GetTagsOk() (*[]string, bool)`

GetTagsOk returns a tuple with the Tags field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTags

`func (o *BlogPost) SetTags(v []string)`

SetTags sets Tags field to given value.

### HasTags

`func (o *BlogPost) HasTags() bool`

HasTags returns a boolean if a field has been set.

### GetSeoTitle

`func (o *BlogPost) GetSeoTitle() string`

GetSeoTitle returns the SeoTitle field if non-nil, zero value otherwise.

### GetSeoTitleOk

`func (o *BlogPost) GetSeoTitleOk() (*string, bool)`

GetSeoTitleOk returns a tuple with the SeoTitle field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSeoTitle

`func (o *BlogPost) SetSeoTitle(v string)`

SetSeoTitle sets SeoTitle field to given value.

### HasSeoTitle

`func (o *BlogPost) HasSeoTitle() bool`

HasSeoTitle returns a boolean if a field has been set.

### GetSeoDescription

`func (o *BlogPost) GetSeoDescription() string`

GetSeoDescription returns the SeoDescription field if non-nil, zero value otherwise.

### GetSeoDescriptionOk

`func (o *BlogPost) GetSeoDescriptionOk() (*string, bool)`

GetSeoDescriptionOk returns a tuple with the SeoDescription field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSeoDescription

`func (o *BlogPost) SetSeoDescription(v string)`

SetSeoDescription sets SeoDescription field to given value.

### HasSeoDescription

`func (o *BlogPost) HasSeoDescription() bool`

HasSeoDescription returns a boolean if a field has been set.

### GetCanonicalUrl

`func (o *BlogPost) GetCanonicalUrl() string`

GetCanonicalUrl returns the CanonicalUrl field if non-nil, zero value otherwise.

### GetCanonicalUrlOk

`func (o *BlogPost) GetCanonicalUrlOk() (*string, bool)`

GetCanonicalUrlOk returns a tuple with the CanonicalUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCanonicalUrl

`func (o *BlogPost) SetCanonicalUrl(v string)`

SetCanonicalUrl sets CanonicalUrl field to given value.

### HasCanonicalUrl

`func (o *BlogPost) HasCanonicalUrl() bool`

HasCanonicalUrl returns a boolean if a field has been set.

### GetStatus

`func (o *BlogPost) GetStatus() string`

GetStatus returns the Status field if non-nil, zero value otherwise.

### GetStatusOk

`func (o *BlogPost) GetStatusOk() (*string, bool)`

GetStatusOk returns a tuple with the Status field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStatus

`func (o *BlogPost) SetStatus(v string)`

SetStatus sets Status field to given value.

### HasStatus

`func (o *BlogPost) HasStatus() bool`

HasStatus returns a boolean if a field has been set.

### GetPublishedAt

`func (o *BlogPost) GetPublishedAt() string`

GetPublishedAt returns the PublishedAt field if non-nil, zero value otherwise.

### GetPublishedAtOk

`func (o *BlogPost) GetPublishedAtOk() (*string, bool)`

GetPublishedAtOk returns a tuple with the PublishedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPublishedAt

`func (o *BlogPost) SetPublishedAt(v string)`

SetPublishedAt sets PublishedAt field to given value.

### HasPublishedAt

`func (o *BlogPost) HasPublishedAt() bool`

HasPublishedAt returns a boolean if a field has been set.

### GetSource

`func (o *BlogPost) GetSource() string`

GetSource returns the Source field if non-nil, zero value otherwise.

### GetSourceOk

`func (o *BlogPost) GetSourceOk() (*string, bool)`

GetSourceOk returns a tuple with the Source field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSource

`func (o *BlogPost) SetSource(v string)`

SetSource sets Source field to given value.

### HasSource

`func (o *BlogPost) HasSource() bool`

HasSource returns a boolean if a field has been set.

### GetSourceId

`func (o *BlogPost) GetSourceId() string`

GetSourceId returns the SourceId field if non-nil, zero value otherwise.

### GetSourceIdOk

`func (o *BlogPost) GetSourceIdOk() (*string, bool)`

GetSourceIdOk returns a tuple with the SourceId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceId

`func (o *BlogPost) SetSourceId(v string)`

SetSourceId sets SourceId field to given value.

### HasSourceId

`func (o *BlogPost) HasSourceId() bool`

HasSourceId returns a boolean if a field has been set.

### GetCreatedBy

`func (o *BlogPost) GetCreatedBy() string`

GetCreatedBy returns the CreatedBy field if non-nil, zero value otherwise.

### GetCreatedByOk

`func (o *BlogPost) GetCreatedByOk() (*string, bool)`

GetCreatedByOk returns a tuple with the CreatedBy field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedBy

`func (o *BlogPost) SetCreatedBy(v string)`

SetCreatedBy sets CreatedBy field to given value.

### HasCreatedBy

`func (o *BlogPost) HasCreatedBy() bool`

HasCreatedBy returns a boolean if a field has been set.

### GetUpdatedBy

`func (o *BlogPost) GetUpdatedBy() string`

GetUpdatedBy returns the UpdatedBy field if non-nil, zero value otherwise.

### GetUpdatedByOk

`func (o *BlogPost) GetUpdatedByOk() (*string, bool)`

GetUpdatedByOk returns a tuple with the UpdatedBy field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedBy

`func (o *BlogPost) SetUpdatedBy(v string)`

SetUpdatedBy sets UpdatedBy field to given value.

### HasUpdatedBy

`func (o *BlogPost) HasUpdatedBy() bool`

HasUpdatedBy returns a boolean if a field has been set.

### GetCreatedAt

`func (o *BlogPost) GetCreatedAt() string`

GetCreatedAt returns the CreatedAt field if non-nil, zero value otherwise.

### GetCreatedAtOk

`func (o *BlogPost) GetCreatedAtOk() (*string, bool)`

GetCreatedAtOk returns a tuple with the CreatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCreatedAt

`func (o *BlogPost) SetCreatedAt(v string)`

SetCreatedAt sets CreatedAt field to given value.

### HasCreatedAt

`func (o *BlogPost) HasCreatedAt() bool`

HasCreatedAt returns a boolean if a field has been set.

### GetUpdatedAt

`func (o *BlogPost) GetUpdatedAt() string`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *BlogPost) GetUpdatedAtOk() (*string, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *BlogPost) SetUpdatedAt(v string)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *BlogPost) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.

### GetPath

`func (o *BlogPost) GetPath() string`

GetPath returns the Path field if non-nil, zero value otherwise.

### GetPathOk

`func (o *BlogPost) GetPathOk() (*string, bool)`

GetPathOk returns a tuple with the Path field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPath

`func (o *BlogPost) SetPath(v string)`

SetPath sets Path field to given value.

### HasPath

`func (o *BlogPost) HasPath() bool`

HasPath returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


