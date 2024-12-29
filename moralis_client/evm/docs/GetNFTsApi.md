# moralis_evm.GetNFTsApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_contract_nfts**](GetNFTsApi.md#get_contract_nfts) | **GET** /nft/{address} | Get NFTs by contract
[**get_wallet_nfts**](GetNFTsApi.md#get_wallet_nfts) | **GET** /{address}/nft | Get NFTs by wallet


# **get_contract_nfts**
> NftCollection get_contract_nfts(address, chain=chain, format=format, limit=limit, total_ranges=total_ranges, range=range, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFTs by contract

Get NFTs for a given contract address, including metadata for all NFTs (where available). * Results are limited to 100 per page by default * Requests for contract addresses not yet indexed will automatically start the indexing process for that NFT collection.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_collection import NftCollection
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
    api_instance = moralis_evm.GetNFTsApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    total_ranges = 56 # int | The number of subranges to split the results into (optional)
    range = 56 # int | The desired subrange to query (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFTs by contract
        api_response = api_instance.get_contract_nfts(address, chain=chain, format=format, limit=limit, total_ranges=total_ranges, range=range, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of GetNFTsApi->get_contract_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetNFTsApi->get_contract_nfts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **total_ranges** | **int**| The number of subranges to split the results into | [optional] 
 **range** | **int**| The desired subrange to query | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **normalize_metadata** | **bool**| Should normalized metadata be returned? | [optional] [default to False]
 **media_items** | **bool**| Should preview media data be returned? | [optional] [default to False]

### Return type

[**NftCollection**](NftCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFTs |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_nfts**
> NftOwnerCollection get_wallet_nfts(address, chain=chain, format=format, limit=limit, exclude_spam=exclude_spam, token_addresses=token_addresses, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFTs by wallet

Get NFTs owned by a given address. * The response will include status [SYNCED/SYNCING] based on the contracts being indexed. * Use the token_address param to get results for a specific contract only * Note that results will include all indexed NFTs * Any request that includes the token_address param will start the indexing process for that NFT collection the very first time it is requested.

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
    api_instance = moralis_evm.GetNFTsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address of the wallet
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    exclude_spam = False # bool | Should spam NFTs be excluded from the result? (optional) (default to False)
    token_addresses = ['token_addresses_example'] # List[str] | The addresses to get balances for (optional) (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFTs by wallet
        api_response = api_instance.get_wallet_nfts(address, chain=chain, format=format, limit=limit, exclude_spam=exclude_spam, token_addresses=token_addresses, cursor=cursor, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of GetNFTsApi->get_wallet_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetNFTsApi->get_wallet_nfts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the wallet | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **exclude_spam** | **bool**| Should spam NFTs be excluded from the result? | [optional] [default to False]
 **token_addresses** | [**List[str]**](str.md)| The addresses to get balances for (optional) | [optional] 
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

