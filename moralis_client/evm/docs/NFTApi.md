# moralis_evm.NFTApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_contract_nfts**](NFTApi.md#get_contract_nfts) | **GET** /nft/{address} | Get NFTs by contract
[**get_multiple_nfts**](NFTApi.md#get_multiple_nfts) | **POST** /nft/getMultipleNFTs | Get Multiple NFTs
[**get_nft_bulk_contract_metadata**](NFTApi.md#get_nft_bulk_contract_metadata) | **POST** /nft/metadata | Get metadata for multiple NFT contracts
[**get_nft_collection_stats**](NFTApi.md#get_nft_collection_stats) | **GET** /nft/{address}/stats | Get the nft collection stats
[**get_nft_contract_metadata**](NFTApi.md#get_nft_contract_metadata) | **GET** /nft/{address}/metadata | Get NFT collection metadata
[**get_nft_contract_sale_prices**](NFTApi.md#get_nft_contract_sale_prices) | **GET** /nft/{address}/price | Get NFT sold price by collection
[**get_nft_contract_transfers**](NFTApi.md#get_nft_contract_transfers) | **GET** /nft/{address}/transfers | Get NFT transfers by contract
[**get_nft_floor_price_by_contract**](NFTApi.md#get_nft_floor_price_by_contract) | **GET** /nft/{address}/floor-price | Get NFT floor price by contract
[**get_nft_floor_price_by_token**](NFTApi.md#get_nft_floor_price_by_token) | **GET** /nft/{address}/{token_id}/floor-price | Get NFT floor price by token
[**get_nft_historical_floor_price_by_contract**](NFTApi.md#get_nft_historical_floor_price_by_contract) | **GET** /nft/{address}/floor-price/historical | Get historical NFT floor price by contract
[**get_nft_metadata**](NFTApi.md#get_nft_metadata) | **GET** /nft/{address}/{token_id} | Get NFT metadata
[**get_nft_owners**](NFTApi.md#get_nft_owners) | **GET** /nft/{address}/owners | Get NFT owners by contract
[**get_nft_sale_prices**](NFTApi.md#get_nft_sale_prices) | **GET** /nft/{address}/{token_id}/price | Get NFT sold price by token
[**get_nft_token_id_owners**](NFTApi.md#get_nft_token_id_owners) | **GET** /nft/{address}/{token_id}/owners | Get NFT owners by token ID
[**get_nft_trades**](NFTApi.md#get_nft_trades) | **GET** /nft/{address}/trades | Get NFT trades by collection
[**get_nft_trades_by_token**](NFTApi.md#get_nft_trades_by_token) | **GET** /nft/{address}/{token_id}/trades | Get NFT trades by token
[**get_nft_trades_by_wallet**](NFTApi.md#get_nft_trades_by_wallet) | **GET** /wallets/{address}/nfts/trades | Get NFT trades by wallet address
[**get_nft_traits_by_collection**](NFTApi.md#get_nft_traits_by_collection) | **GET** /nft/{address}/traits | Get NFT traits by collection
[**get_nft_traits_by_collection_paginate**](NFTApi.md#get_nft_traits_by_collection_paginate) | **GET** /nft/{address}/traits/paginate | Get NFT traits by collection paginate
[**get_nft_transfers**](NFTApi.md#get_nft_transfers) | **GET** /nft/{address}/{token_id}/transfers | Get NFT transfers by token ID
[**get_nftby_contract_traits**](NFTApi.md#get_nftby_contract_traits) | **POST** /nft/{address}/nfts-by-traits | Get NFTs by traits
[**get_wallet_nft_collections**](NFTApi.md#get_wallet_nft_collections) | **GET** /{address}/nft/collections | Get NFT collections by wallet
[**get_wallet_nft_transfers**](NFTApi.md#get_wallet_nft_transfers) | **GET** /{address}/nft/transfers | Get NFT transfers by wallet
[**get_wallet_nfts**](NFTApi.md#get_wallet_nfts) | **GET** /{address}/nft | Get NFTs by wallet
[**re_sync_metadata**](NFTApi.md#re_sync_metadata) | **GET** /nft/{address}/{token_id}/metadata/resync | Resync NFT metadata
[**resync_nft_rarity**](NFTApi.md#resync_nft_rarity) | **GET** /nft/{address}/traits/resync | Resync NFT Trait
[**sync_nft_contract**](NFTApi.md#sync_nft_contract) | **PUT** /nft/{address}/sync | Resync NFT Contract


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
    api_instance = moralis_evm.NFTApi(api_client)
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
        print("The response of NFTApi->get_contract_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_contract_nfts: %s\n" % e)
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

# **get_multiple_nfts**
> List[NftOwner] get_multiple_nfts(get_multiple_nfts_dto, chain=chain)

Get Multiple NFTs

Returns an array of NFTs specified in the request. * Note that results will include all indexed NFTs * Any request that includes the token_address param will start the indexing process for that NFT collection the very first time it is requested. * Only 25 NFTs can be fetched in one API call.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_multiple_nfts_dto import GetMultipleNftsDto
from moralis_evm.models.nft_owner import NftOwner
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
    api_instance = moralis_evm.NFTApi(api_client)
    get_multiple_nfts_dto = moralis_evm.GetMultipleNftsDto() # GetMultipleNftsDto | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get Multiple NFTs
        api_response = api_instance.get_multiple_nfts(get_multiple_nfts_dto, chain=chain)
        print("The response of NFTApi->get_multiple_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_multiple_nfts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_multiple_nfts_dto** | [**GetMultipleNftsDto**](GetMultipleNftsDto.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[NftOwner]**](NftOwner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT owners |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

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
    api_instance = moralis_evm.NFTApi(api_client)
    get_nft_bulk_contract_metadata_request = moralis_evm.GetNFTBulkContractMetadataRequest() # GetNFTBulkContractMetadataRequest | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get metadata for multiple NFT contracts
        api_response = api_instance.get_nft_bulk_contract_metadata(get_nft_bulk_contract_metadata_request, chain=chain)
        print("The response of NFTApi->get_nft_bulk_contract_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_bulk_contract_metadata: %s\n" % e)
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = 'address_example' # str | The address of the NFT collection
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the nft collection stats
        api_response = api_instance.get_nft_collection_stats(address, chain=chain)
        print("The response of NFTApi->get_nft_collection_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_collection_stats: %s\n" % e)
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT collection metadata
        api_response = api_instance.get_nft_contract_metadata(address, chain=chain)
        print("The response of NFTApi->get_nft_contract_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_contract_metadata: %s\n" % e)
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

# **get_nft_contract_sale_prices**
> SoldPrice get_nft_contract_sale_prices(address, chain=chain, days=days)

Get NFT sold price by collection

Get the sold price for an NFT contract for the last x days (only trades paid in ETH).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.sold_price import SoldPrice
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D' # str | The address of the NFT collection
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    days = 56 # int | The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  (optional)

    try:
        # Get NFT sold price by collection
        api_response = api_instance.get_nft_contract_sale_prices(address, chain=chain, days=days)
        print("The response of NFTApi->get_nft_contract_sale_prices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_contract_sale_prices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT collection | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **days** | **int**| The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  | [optional] 

### Return type

[**SoldPrice**](SoldPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the sold price details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_contract_transfers**
> NftTransferCollection get_nft_contract_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, format=format, limit=limit, order=order, cursor=cursor)

Get NFT transfers by contract

Get transfers of NFTs for a given contract and other parameters.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_transfer_collection import NftTransferCollection
from moralis_evm.models.order_list import OrderList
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from where to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from where to get the transfers. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get NFT transfers by contract
        api_response = api_instance.get_nft_contract_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, format=format, limit=limit, order=order, cursor=cursor)
        print("The response of NFTApi->get_nft_contract_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_contract_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from where to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **int**| The maximum block number from where to get the transfers. * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **from_date** | **str**| The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**NftTransferCollection**](NftTransferCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT transfers |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_floor_price_by_contract**
> ContractFloorPrice get_nft_floor_price_by_contract(address, chain=chain)

Get NFT floor price by contract

Get floor price for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.contract_floor_price import ContractFloorPrice
from moralis_evm.models.nft_floor_price_chain_list import NftFloorPriceChainList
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d' # str | The address of the NFT contract
    chain = eth # NftFloorPriceChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT floor price by contract
        api_response = api_instance.get_nft_floor_price_by_contract(address, chain=chain)
        print("The response of NFTApi->get_nft_floor_price_by_contract:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_floor_price_by_contract: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**NftFloorPriceChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**ContractFloorPrice**](ContractFloorPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the conract&#39;s floor price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_floor_price_by_token**
> TokenFloorPrice get_nft_floor_price_by_token(address, token_id, chain=chain)

Get NFT floor price by token

Get floor price for a given token.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_floor_price_chain_list import NftFloorPriceChainList
from moralis_evm.models.token_floor_price import TokenFloorPrice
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d' # str | The address of the NFT contract
    token_id = '2441' # str | The token ID of the NFT
    chain = eth # NftFloorPriceChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT floor price by token
        api_response = api_instance.get_nft_floor_price_by_token(address, token_id, chain=chain)
        print("The response of NFTApi->get_nft_floor_price_by_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_floor_price_by_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The token ID of the NFT | 
 **chain** | [**NftFloorPriceChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**TokenFloorPrice**](TokenFloorPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the token&#39;s floor price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_historical_floor_price_by_contract**
> HistoricalContractFloorResponse get_nft_historical_floor_price_by_contract(interval, address, chain=chain, cursor=cursor)

Get historical NFT floor price by contract

Get historical floor price for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.historical_contract_floor_response import HistoricalContractFloorResponse
from moralis_evm.models.nft_floor_price_chain_list import NftFloorPriceChainList
from moralis_evm.models.nft_floor_price_interval_list import NftFloorPriceIntervalList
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
    api_instance = moralis_evm.NFTApi(api_client)
    interval = 1d # NftFloorPriceIntervalList | The duration to query (default to 1d)
    address = '0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d' # str | The address of the NFT contract
    chain = eth # NftFloorPriceChainList | The chain to query (optional) (default to eth)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get historical NFT floor price by contract
        api_response = api_instance.get_nft_historical_floor_price_by_contract(interval, address, chain=chain, cursor=cursor)
        print("The response of NFTApi->get_nft_historical_floor_price_by_contract:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_historical_floor_price_by_contract: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interval** | [**NftFloorPriceIntervalList**](.md)| The duration to query | [default to 1d]
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**NftFloorPriceChainList**](.md)| The chain to query | [optional] [default to eth]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**HistoricalContractFloorResponse**](HistoricalContractFloorResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the conract&#39;s historical floor price |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_metadata**
> Nft get_nft_metadata(address, token_id, chain=chain, format=format, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFT metadata

Get NFT data, including metadata (where available), for the given NFT token ID and contract address. * Requests for contract addresses not yet indexed will automatically start the indexing process for that NFT collection 

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft import Nft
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFT metadata
        api_response = api_instance.get_nft_metadata(address, token_id, chain=chain, format=format, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of NFTApi->get_nft_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The ID of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **normalize_metadata** | **bool**| Should normalized metadata be returned? | [optional] [default to False]
 **media_items** | **bool**| Should preview media data be returned? | [optional] [default to False]

### Return type

[**Nft**](Nft.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the specified NFT. |  -  |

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
    api_instance = moralis_evm.NFTApi(api_client)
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
        print("The response of NFTApi->get_nft_owners:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_owners: %s\n" % e)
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

# **get_nft_sale_prices**
> SoldPrice get_nft_sale_prices(address, token_id, chain=chain, days=days)

Get NFT sold price by token

Get the sold price for an NFT token for the last x days (only trades paid in ETH).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.sold_price import SoldPrice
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D' # str | The address of the NFT collection
    token_id = 'token_id_example' # str | The token id of the NFT collection
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    days = 56 # int | The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  (optional)

    try:
        # Get NFT sold price by token
        api_response = api_instance.get_nft_sale_prices(address, token_id, chain=chain, days=days)
        print("The response of NFTApi->get_nft_sale_prices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_sale_prices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT collection | 
 **token_id** | **str**| The token id of the NFT collection | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **days** | **int**| The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  | [optional] 

### Return type

[**SoldPrice**](SoldPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the sold price details |  -  |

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
    api_instance = moralis_evm.NFTApi(api_client)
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
        print("The response of NFTApi->get_nft_token_id_owners:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_token_id_owners: %s\n" % e)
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

# **get_nft_trades**
> TradeCollection get_nft_trades(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, marketplace=marketplace, cursor=cursor, limit=limit, nft_metadata=nft_metadata)

Get NFT trades by collection

Get trades of NFTs for a given contract with the ability to filter by marketplace.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.trade_collection import TradeCollection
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the trades from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    marketplace = opensea # str | Marketplace from which to get the trades. See [supported Marketplaces](https://docs.moralis.io/web3-data-api/evm/nft-marketplaces). (optional) (default to opensea)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    nft_metadata = False # bool | Include the NFT Metadata of the NFT Token (optional) (default to False)

    try:
        # Get NFT trades by collection
        api_response = api_instance.get_nft_trades(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, marketplace=marketplace, cursor=cursor, limit=limit, nft_metadata=nft_metadata)
        print("The response of NFTApi->get_nft_trades:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_trades: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the trades from | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **marketplace** | **str**| Marketplace from which to get the trades. See [supported Marketplaces](https://docs.moralis.io/web3-data-api/evm/nft-marketplaces). | [optional] [default to opensea]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **nft_metadata** | **bool**| Include the NFT Metadata of the NFT Token | [optional] [default to False]

### Return type

[**TradeCollection**](TradeCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the trades |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_trades_by_token**
> TradeCollection get_nft_trades_by_token(address, token_id, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)

Get NFT trades by token

Get trades of NFTs for a given contract and token ID.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.trade_collection import TradeCollection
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '123' # str | The token ID of the NFT contract
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the trades from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    nft_metadata = False # bool | Include the NFT Metadata of the NFT Token (optional) (default to False)

    try:
        # Get NFT trades by token
        api_response = api_instance.get_nft_trades_by_token(address, token_id, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)
        print("The response of NFTApi->get_nft_trades_by_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_trades_by_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The token ID of the NFT contract | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the trades from | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **nft_metadata** | **bool**| Include the NFT Metadata of the NFT Token | [optional] [default to False]

### Return type

[**TradeCollection**](TradeCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the trades |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_trades_by_wallet**
> TradeCollection get_nft_trades_by_wallet(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)

Get NFT trades by wallet address

Get trades of NFTs for a given wallet.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.trade_collection import TradeCollection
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The owner wallet address
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the trades from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    nft_metadata = False # bool | Include the NFT Metadata of the NFT Token (optional) (default to False)

    try:
        # Get NFT trades by wallet address
        api_response = api_instance.get_nft_trades_by_wallet(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)
        print("The response of NFTApi->get_nft_trades_by_wallet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_trades_by_wallet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The owner wallet address | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the trades from | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **nft_metadata** | **bool**| Include the NFT Metadata of the NFT Token | [optional] [default to False]

### Return type

[**TradeCollection**](TradeCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the trades |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_traits_by_collection**
> GroupedTraitCollection get_nft_traits_by_collection(address, chain=chain)

Get NFT traits by collection

Get traits of NFTs for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.grouped_trait_collection import GroupedTraitCollection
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT traits by collection
        api_response = api_instance.get_nft_traits_by_collection(address, chain=chain)
        print("The response of NFTApi->get_nft_traits_by_collection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_traits_by_collection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**GroupedTraitCollection**](GroupedTraitCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the traits |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_traits_by_collection_paginate**
> TraitCollection get_nft_traits_by_collection_paginate(address, chain=chain, cursor=cursor, limit=limit, order=order)

Get NFT traits by collection paginate

Get traits of NFTs for a given contract with pagination.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.order_list import OrderList
from moralis_evm.models.trait_collection import TraitCollection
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)

    try:
        # Get NFT traits by collection paginate
        api_response = api_instance.get_nft_traits_by_collection_paginate(address, chain=chain, cursor=cursor, limit=limit, order=order)
        print("The response of NFTApi->get_nft_traits_by_collection_paginate:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_traits_by_collection_paginate: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]

### Return type

[**TraitCollection**](TraitCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the traits |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_transfers**
> NftTransferCollection get_nft_transfers(address, token_id, chain=chain, format=format, limit=limit, order=order, cursor=cursor)

Get NFT transfers by token ID

Get transfers of an NFT given a contract address and token ID.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_transfer_collection import NftTransferCollection
from moralis_evm.models.order_list import OrderList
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get NFT transfers by token ID
        api_response = api_instance.get_nft_transfers(address, token_id, chain=chain, format=format, limit=limit, order=order, cursor=cursor)
        print("The response of NFTApi->get_nft_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The ID of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**NftTransferCollection**](NftTransferCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT transfers |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nftby_contract_traits**
> NftCollection get_nftby_contract_traits(address, get_nftby_contract_traits_request, chain=chain, limit=limit, cursor=cursor, format=format, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFTs by traits

Get NFTs by traits for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_nftby_contract_traits_request import GetNFTByContractTraitsRequest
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    get_nftby_contract_traits_request = moralis_evm.GetNFTByContractTraitsRequest() # GetNFTByContractTraitsRequest | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 100 # int | The desired page size of the result. (optional) (default to 100)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFTs by traits
        api_response = api_instance.get_nftby_contract_traits(address, get_nftby_contract_traits_request, chain=chain, limit=limit, cursor=cursor, format=format, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of NFTApi->get_nftby_contract_traits:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nftby_contract_traits: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **get_nftby_contract_traits_request** | [**GetNFTByContractTraitsRequest**](GetNFTByContractTraitsRequest.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The desired page size of the result. | [optional] [default to 100]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **normalize_metadata** | **bool**| Should normalized metadata be returned? | [optional] [default to False]
 **media_items** | **bool**| Should preview media data be returned? | [optional] [default to False]

### Return type

[**NftCollection**](NftCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFTs |  -  |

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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address of the owner of NFTs in the collections
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The desired page size of the result. (optional)
    exclude_spam = False # bool | Should spam NFTs be excluded from the result? (optional) (default to False)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    token_counts = False # bool | Should token counts per collection be included in the response? (optional) (default to False)

    try:
        # Get NFT collections by wallet
        api_response = api_instance.get_wallet_nft_collections(address, chain=chain, limit=limit, exclude_spam=exclude_spam, cursor=cursor, token_counts=token_counts)
        print("The response of NFTApi->get_wallet_nft_collections:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_wallet_nft_collections: %s\n" % e)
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

# **get_wallet_nft_transfers**
> NftTransferCollection get_wallet_nft_transfers(address, chain=chain, contract_addresses=contract_addresses, format=format, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, limit=limit, order=order, cursor=cursor)

Get NFT transfers by wallet

Get transfers of NFTs given the wallet and other parameters.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_transfer_collection import NftTransferCollection
from moralis_evm.models.order_list import OrderList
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address of the sender or recipient of the transfers
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    contract_addresses = ['contract_addresses_example'] # List[str] | List of contract addresses of transfers (optional)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | To get the reserves at this block number (optional)
    from_date = 'from_date_example' # str | The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get NFT transfers by wallet
        api_response = api_instance.get_wallet_nft_transfers(address, chain=chain, contract_addresses=contract_addresses, format=format, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, limit=limit, order=order, cursor=cursor)
        print("The response of NFTApi->get_wallet_nft_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_wallet_nft_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address of the sender or recipient of the transfers | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **contract_addresses** | [**List[str]**](str.md)| List of contract addresses of transfers | [optional] 
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| To get the reserves at this block number | [optional] 
 **from_date** | **str**| The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**NftTransferCollection**](NftTransferCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT transfers |  -  |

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
    api_instance = moralis_evm.NFTApi(api_client)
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
        print("The response of NFTApi->get_wallet_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_wallet_nfts: %s\n" % e)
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

# **re_sync_metadata**
> MetadataResync re_sync_metadata(address, token_id, chain=chain, flag=flag, mode=mode)

Resync NFT metadata

Resync the metadata for an NFT * The metadata flag will request the NFT's metadata from an already existing token_uri * The uri (default) flag will fetch the latest token_uri from the given NFT contract address. In sync mode the metadata will also be fetched * The sync mode will make the endpoint synchronous so it will wait for the task to be completed before responding * The async mode (default) will make the endpoint asynchronous so we will wait for the task to be completed before responding 

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.metadata_resync import MetadataResync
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    flag = uri # str | The type of resync to operate (optional) (default to uri)
    mode = async # str | To define the behaviour of the endpoint (optional) (default to async)

    try:
        # Resync NFT metadata
        api_response = api_instance.re_sync_metadata(address, token_id, chain=chain, flag=flag, mode=mode)
        print("The response of NFTApi->re_sync_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->re_sync_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The ID of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **flag** | **str**| The type of resync to operate | [optional] [default to uri]
 **mode** | **str**| To define the behaviour of the endpoint | [optional] [default to async]

### Return type

[**MetadataResync**](MetadataResync.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | (In sync mode) Resync request executed. |  -  |
**202** | The resync request was received and will be executed. |  -  |
**404** | (In sync mode) Resync request executed and metadata could not be updated. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **resync_nft_rarity**
> MetadataResync resync_nft_rarity(address, chain=chain)

Resync NFT Trait

Resync the NFT Trait for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.metadata_resync import MetadataResync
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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Resync NFT Trait
        api_response = api_instance.resync_nft_rarity(address, chain=chain)
        print("The response of NFTApi->resync_nft_rarity:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->resync_nft_rarity: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**MetadataResync**](MetadataResync.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | The resync request was received and will be executed. |  -  |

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
    api_instance = moralis_evm.NFTApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Resync NFT Contract
        api_response = api_instance.sync_nft_contract(address, chain=chain)
        print("The response of NFTApi->sync_nft_contract:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->sync_nft_contract: %s\n" % e)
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

