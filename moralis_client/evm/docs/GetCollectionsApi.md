# moralis_evm.GetCollectionsApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_nft_bulk_contract_metadata**](GetCollectionsApi.md#get_nft_bulk_contract_metadata) | **POST** /nft/metadata | Get metadata for multiple NFT contracts
[**get_nft_contract_metadata**](GetCollectionsApi.md#get_nft_contract_metadata) | **GET** /nft/{address}/metadata | Get NFT collection metadata
[**get_wallet_nft_collections**](GetCollectionsApi.md#get_wallet_nft_collections) | **GET** /{address}/nft/collections | Get NFT collections by wallet
[**sync_nft_contract**](GetCollectionsApi.md#sync_nft_contract) | **PUT** /nft/{address}/sync | Resync NFT Contract


# **get_nft_bulk_contract_metadata**
> List[NftContractMetadata] get_nft_bulk_contract_metadata(get_nft_bulk_contract_metadata_request, chain=chain)

Get metadata for multiple NFT contracts

Get the collection / contract level metadata for a given list of contract addresses (name, symbol). Supports batching up to 25 addresses. * Requests for contract addresses not yet indexed will automatically start the indexing process for that NFT collection 

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_nft_bulk_contract_metadata_request import GetNFTBulkContractMetadataRequest
from moralis_evm.models.nft_contract_metadata import NftContractMetadata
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
    api_instance = moralis_evm.GetCollectionsApi(api_client)
    get_nft_bulk_contract_metadata_request = moralis_evm.GetNFTBulkContractMetadataRequest() # GetNFTBulkContractMetadataRequest | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get metadata for multiple NFT contracts
        api_response = api_instance.get_nft_bulk_contract_metadata(get_nft_bulk_contract_metadata_request, chain=chain)
        print("The response of GetCollectionsApi->get_nft_bulk_contract_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetCollectionsApi->get_nft_bulk_contract_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_nft_bulk_contract_metadata_request** | [**GetNFTBulkContractMetadataRequest**](GetNFTBulkContractMetadataRequest.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[NftContractMetadata]**](NftContractMetadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the metadata for the requested NFT collections. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_contract_metadata**
> NftContractMetadata get_nft_contract_metadata(address, chain=chain)

Get NFT collection metadata

Get the collection / contract level metadata for a given contract (name, symbol, base token URI). * Requests for contract addresses not yet indexed will automatically start the indexing process for that NFT collection 

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_contract_metadata import NftContractMetadata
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
    api_instance = moralis_evm.GetCollectionsApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT collection metadata
        api_response = api_instance.get_nft_contract_metadata(address, chain=chain)
        print("The response of GetCollectionsApi->get_nft_contract_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetCollectionsApi->get_nft_contract_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**NftContractMetadata**](NftContractMetadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the metadata for an NFT collection. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_nft_collections**
> NftWalletCollections get_wallet_nft_collections(address, chain=chain, limit=limit, exclude_spam=exclude_spam, cursor=cursor, token_counts=token_counts)

Get NFT collections by wallet

Get NFT collections owned by a given wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_wallet_collections import NftWalletCollections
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
    api_instance = moralis_evm.GetCollectionsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address of the owner of NFTs in the collections
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The desired page size of the result. (optional)
    exclude_spam = False # bool | Should spam NFTs be excluded from the result? (optional) (default to False)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    token_counts = False # bool | Should token counts per collection be included in the response? (optional) (default to False)

    try:
        # Get NFT collections by wallet
        api_response = api_instance.get_wallet_nft_collections(address, chain=chain, limit=limit, exclude_spam=exclude_spam, cursor=cursor, token_counts=token_counts)
        print("The response of GetCollectionsApi->get_wallet_nft_collections:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetCollectionsApi->get_wallet_nft_collections: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address of the owner of NFTs in the collections | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **exclude_spam** | **bool**| Should spam NFTs be excluded from the result? | [optional] [default to False]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **token_counts** | **bool**| Should token counts per collection be included in the response? | [optional] [default to False]

### Return type

[**NftWalletCollections**](NftWalletCollections.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the NFT collections owned by a wallet |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **sync_nft_contract**
> SyncNFTContract201Response sync_nft_contract(address, chain=chain)

Resync NFT Contract

Initiates a sync of a previously non synced contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.sync_nft_contract201_response import SyncNFTContract201Response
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
    api_instance = moralis_evm.GetCollectionsApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Resync NFT Contract
        api_response = api_instance.sync_nft_contract(address, chain=chain)
        print("The response of GetCollectionsApi->sync_nft_contract:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetCollectionsApi->sync_nft_contract: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**SyncNFTContract201Response**](SyncNFTContract201Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Contract address was triggered for index. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

