# moralis_evm.GetMetadataApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_nft_metadata**](GetMetadataApi.md#get_nft_metadata) | **GET** /nft/{address}/{token_id} | Get NFT metadata
[**get_token_metadata**](GetMetadataApi.md#get_token_metadata) | **GET** /erc20/metadata | Get ERC20 token metadata by contract
[**get_token_metadata_by_symbol**](GetMetadataApi.md#get_token_metadata_by_symbol) | **GET** /erc20/metadata/symbols | Get ERC20 token metadata by symbols
[**re_sync_metadata**](GetMetadataApi.md#re_sync_metadata) | **GET** /nft/{address}/{token_id}/metadata/resync | Resync NFT metadata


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
    api_instance = moralis_evm.GetMetadataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFT metadata
        api_response = api_instance.get_nft_metadata(address, token_id, chain=chain, format=format, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of GetMetadataApi->get_nft_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMetadataApi->get_nft_metadata: %s\n" % e)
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

# **get_token_metadata**
> List[Erc20Metadata] get_token_metadata(addresses, chain=chain)

Get ERC20 token metadata by contract

Get the metadata for a given token contract address (name, symbol, decimals, logo).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_metadata import Erc20Metadata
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
    api_instance = moralis_evm.GetMetadataApi(api_client)
    addresses = ['addresses_example'] # List[str] | The addresses to get metadata for
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get ERC20 token metadata by contract
        api_response = api_instance.get_token_metadata(addresses, chain=chain)
        print("The response of GetMetadataApi->get_token_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMetadataApi->get_token_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **addresses** | [**List[str]**](str.md)| The addresses to get metadata for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[Erc20Metadata]**](Erc20Metadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get the metadata for a given ERC20 token contract address (name, symbol, decimals, logo). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_metadata_by_symbol**
> List[Erc20Metadata] get_token_metadata_by_symbol(symbols, chain=chain)

Get ERC20 token metadata by symbols

Get the metadata for a list of token symbols (name, symbol, decimals, logo).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_metadata import Erc20Metadata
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
    api_instance = moralis_evm.GetMetadataApi(api_client)
    symbols = ['symbols_example'] # List[str] | The symbols to get metadata for
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get ERC20 token metadata by symbols
        api_response = api_instance.get_token_metadata_by_symbol(symbols, chain=chain)
        print("The response of GetMetadataApi->get_token_metadata_by_symbol:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMetadataApi->get_token_metadata_by_symbol: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **symbols** | [**List[str]**](str.md)| The symbols to get metadata for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[Erc20Metadata]**](Erc20Metadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns metadata for a given token contract address (name, symbol, decimals, logo). |  -  |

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
    api_instance = moralis_evm.GetMetadataApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    flag = uri # str | The type of resync to operate (optional) (default to uri)
    mode = async # str | To define the behaviour of the endpoint (optional) (default to async)

    try:
        # Resync NFT metadata
        api_response = api_instance.re_sync_metadata(address, token_id, chain=chain, flag=flag, mode=mode)
        print("The response of GetMetadataApi->re_sync_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMetadataApi->re_sync_metadata: %s\n" % e)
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

