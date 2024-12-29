# moralis_solana.NFTApi

All URIs are relative to *https://solana-gateway.moralis.io*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_nft_metadata**](NFTApi.md#get_nft_metadata) | **GET** /nft/{network}/{address}/metadata | Get NFT metadata


# **get_nft_metadata**
> NFTMetadata get_nft_metadata(network, address)

Get NFT metadata

Get the global NFT metadata for a given network and contract (mint, standard, name, symbol, metaplex).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.nft_metadata import NFTMetadata
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.NFTApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the contract

    try:
        # Get NFT metadata
        api_response = api_instance.get_nft_metadata(network, address)
        print("The response of NFTApi->get_nft_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NFTApi->get_nft_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the contract | 

### Return type

[**NFTMetadata**](NFTMetadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

