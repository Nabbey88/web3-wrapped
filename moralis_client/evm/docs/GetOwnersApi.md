# moralis_evm.GetOwnersApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_nft_collection_stats**](GetOwnersApi.md#get_nft_collection_stats) | **GET** /nft/{address}/stats | Get the nft collection stats
[**get_nft_owners**](GetOwnersApi.md#get_nft_owners) | **GET** /nft/{address}/owners | Get NFT owners by contract
[**get_nft_token_id_owners**](GetOwnersApi.md#get_nft_token_id_owners) | **GET** /nft/{address}/{token_id}/owners | Get NFT owners by token ID


# **get_nft_collection_stats**
> NftCollectionStat get_nft_collection_stats(address, chain=chain)

Get the nft collection stats

Get the stats for a nft collection address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_collection_stat import NftCollectionStat
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetOwnersApi(api_client)
    address = 'address_example' # str | The address of the NFT collection
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the nft collection stats
        api_response = api_instance.get_nft_collection_stats(address, chain=chain)
        print("The response of GetOwnersApi->get_nft_collection_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetOwnersApi->get_nft_collection_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT collection | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**NftCollectionStat**](NftCollectionStat.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the stats for the nft collection address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_owners**
> NftOwnerCollection get_nft_owners(address, chain=chain, format=format, limit=limit, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFT owners by contract

Get owners of NFTs for a given contract. * Requests for contract addresses not yet indexed will automatically start the indexing process for that NFT collection.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_owner_collection import NftOwnerCollection
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetOwnersApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFT owners by contract
        api_response = api_instance.get_nft_owners(address, chain=chain, format=format, limit=limit, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of GetOwnersApi->get_nft_owners:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetOwnersApi->get_nft_owners: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **normalize_metadata** | **bool**| Should normalized metadata be returned? | [optional] [default to False]
 **media_items** | **bool**| Should preview media data be returned? | [optional] [default to False]

### Return type

[**NftOwnerCollection**](NftOwnerCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT owners |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_token_id_owners**
> NftOwnerCollection get_nft_token_id_owners(address, token_id, chain=chain, format=format, limit=limit, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFT owners by token ID

Get owners of a specific NFT given the contract address and token ID.  * Requests for contract addresses not yet indexed will automatically start the indexing process for that NFT collection 

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_owner_collection import NftOwnerCollection
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetOwnersApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFT owners by token ID
        api_response = api_instance.get_nft_token_id_owners(address, token_id, chain=chain, format=format, limit=limit, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of GetOwnersApi->get_nft_token_id_owners:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetOwnersApi->get_nft_token_id_owners: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The ID of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **normalize_metadata** | **bool**| Should normalized metadata be returned? | [optional] [default to False]
 **media_items** | **bool**| Should preview media data be returned? | [optional] [default to False]

### Return type

[**NftOwnerCollection**](NftOwnerCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFTs with their respective owners. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

