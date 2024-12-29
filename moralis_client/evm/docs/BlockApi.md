# moralis_evm.BlockApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_block**](BlockApi.md#get_block) | **GET** /block/{block_number_or_hash} | Get block by hash
[**get_block_stats**](BlockApi.md#get_block_stats) | **GET** /block/{block_number_or_hash}/stats | Get the block stats
[**get_date_to_block**](BlockApi.md#get_date_to_block) | **GET** /dateToBlock | Get block by date
[**get_latest_block_number**](BlockApi.md#get_latest_block_number) | **GET** /latestBlockNumber/{chain} | Get latest block number.


# **get_block**
> Block get_block(block_number_or_hash, chain=chain, include=include)

Get block by hash

Get the contents of a block given the block hash.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.block import Block
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.include_list import IncludeList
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
    api_instance = moralis_evm.BlockApi(api_client)
    block_number_or_hash = '15863321' # str | The block number or block hash
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    include =  # IncludeList | If the result should contain the internal transactions. (optional) (default to )

    try:
        # Get block by hash
        api_response = api_instance.get_block(block_number_or_hash, chain=chain, include=include)
        print("The response of BlockApi->get_block:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlockApi->get_block: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_number_or_hash** | **str**| The block number or block hash | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **include** | [**IncludeList**](.md)| If the result should contain the internal transactions. | [optional] [default to ]

### Return type

[**Block**](Block.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the contents of a block |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_block_stats**
> BlockTokenStat get_block_stats(block_number_or_hash, chain=chain)

Get the block stats

Get the stats for a block

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.block_token_stat import BlockTokenStat
from moralis_evm.models.chain_list import ChainList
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
    api_instance = moralis_evm.BlockApi(api_client)
    block_number_or_hash = 'block_number_or_hash_example' # str | The block number or hash
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the block stats
        api_response = api_instance.get_block_stats(block_number_or_hash, chain=chain)
        print("The response of BlockApi->get_block_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlockApi->get_block_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_number_or_hash** | **str**| The block number or hash | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**BlockTokenStat**](BlockTokenStat.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the stats for the block. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_date_to_block**
> BlockDate get_date_to_block(var_date, chain=chain)

Get block by date

Get the closest block given the date.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.block_date import BlockDate
from moralis_evm.models.chain_list import ChainList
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
    api_instance = moralis_evm.BlockApi(api_client)
    var_date = 'var_date_example' # str | Unix date in milliseconds or a datestring (format in seconds or datestring accepted by momentjs)
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get block by date
        api_response = api_instance.get_date_to_block(var_date, chain=chain)
        print("The response of BlockApi->get_date_to_block:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlockApi->get_date_to_block: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **var_date** | **str**| Unix date in milliseconds or a datestring (format in seconds or datestring accepted by momentjs) | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**BlockDate**](BlockDate.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the block number and corresponding date and timestamp |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_latest_block_number**
> str get_latest_block_number(chain)

Get latest block number.

Returns the latest block number for the given chain.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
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
    api_instance = moralis_evm.BlockApi(api_client)
    chain = eth # ChainList | The chain to query (default to eth)

    try:
        # Get latest block number.
        api_response = api_instance.get_latest_block_number(chain)
        print("The response of BlockApi->get_latest_block_number:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlockApi->get_latest_block_number: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | [**ChainList**](.md)| The chain to query | [default to eth]

### Return type

**str**

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the latest block number. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

