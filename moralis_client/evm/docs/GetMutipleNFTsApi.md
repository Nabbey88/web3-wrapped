# moralis_evm.GetMutipleNFTsApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_multiple_nfts**](GetMutipleNFTsApi.md#get_multiple_nfts) | **POST** /nft/getMultipleNFTs | Get Multiple NFTs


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
    api_instance = moralis_evm.GetMutipleNFTsApi(api_client)
    get_multiple_nfts_dto = moralis_evm.GetMultipleNftsDto() # GetMultipleNftsDto | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get Multiple NFTs
        api_response = api_instance.get_multiple_nfts(get_multiple_nfts_dto, chain=chain)
        print("The response of GetMutipleNFTsApi->get_multiple_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMutipleNFTsApi->get_multiple_nfts: %s\n" % e)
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

