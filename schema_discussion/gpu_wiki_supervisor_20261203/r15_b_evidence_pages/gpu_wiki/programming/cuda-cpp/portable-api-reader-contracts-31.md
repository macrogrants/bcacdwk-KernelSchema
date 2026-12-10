# PORTABLE · 读具名调用的输入（31）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-de668b8c1dc3f3"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&newPool, 1`。 [proxy.cc 第 210 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L210)

<a id="read-9e2e83bba32eea"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&newRasPeers, newNRasPeers`。 [peers.cc 第 238 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L238)

<a id="read-fc600b8316b1a7"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nstepsRecv, log2Up(nranks)`。 [proxy.cc 第 660 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L660)

<a id="read-1eadc16f26a6b5"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nstepsRecv, log2Up(nranks)`。 [proxy.cc 第 694 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L694)

<a id="read-5e6d2c21a567a4"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nstepsSend, log2Up(nranks)`。 [proxy.cc 第 659 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L659)

<a id="read-e03fe786a9aac1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nstepsSend, log2Up(nranks)`。 [proxy.cc 第 693 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L693)

<a id="read-6fb1d3e32a80d9"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nvlDomain, system->nodes[GPU].count`。 [paths.cc 第 1030 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L1030)

<a id="read-7f23eddf979d0b"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nvlDomainCount, system->nodes[GPU].count`。 [paths.cc 第 1042 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L1042)

<a id="read-16087a9c96f293"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&nvlsHeads, nNodes*MAXCHANNELS`。 [connect.cc 第 391 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L391)

<a id="read-e9fb8b09eefbfc"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&parents, nNodes`。 [topo.cc 第 942 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L942)

<a id="read-a7794dffb93827"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&peerIdxConv, coll->nPeers`。 [client_support.cc 第 1047 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1047)

<a id="read-7f476546502aa7"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&peerNvmlDevs, coll->nPeers`。 [client_support.cc 第 1229 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1229)

<a id="read-6252f576b3f51e"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&peers, maxProxyConnections`。 [proxy.cc 第 1669 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1669)

<a id="read-d239d288c9613f"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&peersBuf, missing`。 [client_support.cc 第 885 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L885)

<a id="read-19cd021216cf9d"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&peersReSorted, nRasPeers`。 [collectives.cc 第 742 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L742)

<a id="read-4c53b1cb2d485d"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&physNetNodes, physicalDevs`。 [topo.cc 第 1406 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1406)

<a id="read-3508d50e7895fe"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&placedDevs, physicalDevs`。 [topo.cc 第 1407 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1407)

<a id="read-2f2d1269419d72"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&pollfds, maxProxyConnections + 1`。 [proxy.cc 第 1668 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1668)

<a id="read-cacbf1272b4dfe"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&props, physicalDevs`。 [topo.cc 第 1408 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1408)

<a id="read-a212504073c243"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&proxySocket, 1`。 [bootstrap.cc 第 808 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L808)

<a id="read-c9594cd4ce5eb1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&proxySocket, 1`。 [bootstrap.cc 第 930 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L930)

<a id="read-6e6b30efa8cdab"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&rankAddressesRoot, nrecv`。 [bootstrap.cc 第 330 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L330)

<a id="read-16166ebf8df1e9"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&rankInfo, nrecv`。 [bootstrap.cc 第 329 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L329)

<a id="read-093a2f98923140"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&rasOutBuffer, RAS_OUT_INCREMENT`。 [client_support.cc 第 1808 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1808)

<a id="read-bda79236eb5ffe"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&rasRanks, nranks`。 [bootstrap.cc 第 823 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L823)

<a id="read-615b6dcdf77c29"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&recvNetConns, comm->nChannels`。 [coll_reg.cc 第 297 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L297)

<a id="read-764de81ab431b1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&recvNetHandles, comm->nChannels`。 [coll_reg.cc 第 298 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L298)

<a id="read-6b0f40e0103922"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ringData, nRanks`。 [bootstrap.cc 第 625 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L625)

<a id="read-6f17d09aa22697"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ringNext, nranks*MAXCHANNELS`。 [connect.cc 第 387 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L387)

<a id="read-3f26a495e3a197"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ringPrev, nranks*MAXCHANNELS`。 [connect.cc 第 386 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L386)

<a id="read-164524f4328b8a"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ringRecv, nNodes*MAXCHANNELS`。 [connect.cc 第 384 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L384)

<a id="read-ea6aacdcdff27c"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ringSend, nNodes*MAXCHANNELS`。 [connect.cc 第 385 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L385)

<a id="read-81cef8f36dbd39"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&sendNetConns, comm->nChannels`。 [coll_reg.cc 第 295 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L295)

<a id="read-0f027ae01b8821"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&sendNetHandles, comm->nChannels`。 [coll_reg.cc 第 296 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L296)

<a id="read-7c7676a51685b7"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&sharedProxyState->peerSocks, peerArraySize`。 [proxy.cc 第 1145 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1145)

<a id="read-be83fe11956fbd"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&sharedProxyState->proxyOps, peerArraySize`。 [proxy.cc 第 1146 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1146)

<a id="read-557830d7e115a4"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&sharedProxyState->sharedDevMems, peerArraySize`。 [proxy.cc 第 1147 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1147)

<a id="read-36a82798ece898"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&sock, 1`。 [rasnet.cc 第 439 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L439)

<a id="read-46ce8bd07da6c5"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&srecvNetHandles, comm->nChannels`。 [coll_reg.cc 第 299 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L299)

<a id="read-53209edb52d5dd"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state, 1`。 [bootstrap.cc 第 689 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L689)

<a id="read-70a5f4a5a7ce12"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state, 1`。 [bootstrap.cc 第 876 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L876)

<a id="read-8d409a3e17a12f"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state->peerP2pAddresses, nranks`。 [bootstrap.cc 第 817 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L817)

<a id="read-a7d15da209277e"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state->peerP2pAddresses, nranks`。 [bootstrap.cc 第 918 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L918)

<a id="read-dae6aa83d84f15"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state->peerProxyAddresses, nranks`。 [bootstrap.cc 第 807 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L807)

<a id="read-fd8143e292cdda"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state->peerProxyAddresses, nranks`。 [bootstrap.cc 第 927 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L927)

<a id="read-5e14b6bef1eec7"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state->peerProxyAddressesUDS, nranks`。 [bootstrap.cc 第 811 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L811)

<a id="read-c69dbb891015f1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&state->peerProxyAddressesUDS, nranks`。 [bootstrap.cc 第 928 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L928)

<a id="read-4a7a30dced7ad3"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&subSwIds, pciSwitch->nlinks`。 [topo.cc 第 212 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L212)

<a id="read-b5eafff4a20799"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&treeToChild0, nNodes*MAXCHANNELS`。 [connect.cc 第 389 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L389)

<a id="read-e92151049a74ed"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&treeToChild1, nNodes*MAXCHANNELS`。 [connect.cc 第 390 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L390)

<a id="read-0dc1fe1f3a24fe"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&treeToParent, nNodes*MAXCHANNELS`。 [connect.cc 第 388 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L388)

<a id="read-ec3c144b83c97a"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&unex, 1`。 [bootstrap.cc 第 981 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L981)

<a id="read-a98555bd055cd3"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&valCounts, commsData->nComms`。 [client_support.cc 第 1200 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1200)

<a id="read-46e809fd52d440"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `(char**)&newData, nNewData`。 [collectives.cc 第 824 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L824)

<a id="read-e86cd4ee22b827"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `(char**)&req, newSize`。 [collectives.cc 第 653 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L653)

<a id="read-0658cc74edbb44"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `baseNode->paths+baseNode->type, system->nodes[baseNode->type].count`。 [paths.cc 第 39 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L39)

<a id="read-f30c0b98ec774d"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `cache->slots+slot, 1`。 [register.cc 第 73 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L73)

<a id="read-ba55bf853cce57"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `pData, *pNData`。 [collectives.cc 第 540 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L540)

<a id="read-1e55c9e71aacc3"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `pData, *pNData`。 [collectives.cc 第 678 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L678)

<a id="read-86836644dd6642"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `pool->pools+pool->banks, NCCL_PROXY_CONN_POOL_SIZE`。 [proxy.cc 第 1070 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1070)

<a id="read-7a7cd9948e0f63"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `rankPeers, nranks`。 [peers.cc 第 123 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L123)

<a id="read-19920000606f25"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `ranks, ngpus`。 [paths.cc 第 963 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L963)

<a id="read-a84b98cf4e693a"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `remNode->paths+baseNode->type, system->nodes[baseNode->type].count`。 [paths.cc 第 63 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L63)

<a id="read-a617e669ec29db"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `sharedRes->peers + channelId, sharedRes->tpNRanks`。 [channel.cc 第 32 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L32)

<a id="read-856f42fdd73bba"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `topoSystem, 1`。 [topo.cc 第 787 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L787)

<a id="read-481ccde9494676"></a> `ncclCudaCalloc`。在 CUDA 设备侧取得并初始化供 NCCL 使用的缓冲。实际传入 `&devMem, mapSize+GPU_PAGE_SIZE-1, manager`。 [gdrwrap.h 第 225 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/gdrwrap.h#L225)

<a id="read-6a3ec55bf3e9ab"></a> `ncclGroupEnd`。提交或结束已归组的 NCCL 调用。本调用没有显式数据实参。 [group.cc 第 111 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L111)

<a id="read-6de21aa0bc83d4"></a> `ncclGroupStart`。开始把 NCCL 调用归为同一个 group。本调用没有显式数据实参。 [group.cc 第 101 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L101)

<a id="read-794b49608dc4b3"></a> `ncclRecv`。从指定 peer 接收，按发送方共同约定的数据类型、数量和顺序。实际传入 `void* recvbuff, size_t count, ncclDataType_t datatype, int peer, ncclComm_t comm, cudaStream_t stream`。 [collectives.cc 第 211 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L211)

<a id="read-3497d0fae133b9"></a> `ncclReduceScatter`。先归约再按 rank 分发不同的数据片。实际传入 `const void* sendbuff, void* recvbuff, size_t recvcount, ncclDataType_t datatype, ncclRedOp_t op, ncclComm* comm, cudaStream_t stream`。 [collectives.cc 第 172 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L172)

<a id="read-a0c7ed62c63970"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v4.h 第 100 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v4.h#L100)

<a id="read-bfe9c4ee725227"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v4.h 第 108 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v4.h#L108)

<a id="read-72598253373152"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v4.h 第 113 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v4.h#L113)

<a id="read-8513858f598899"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v4.h 第 120 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v4.h#L120)

<a id="read-7465abaad3d99a"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v4.h 第 125 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v4.h#L125)

<a id="read-1a1ff1fb447632"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [topo.cc 第 1362 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1362)

<a id="read-d5833912285021"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v6.h 第 132 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/nccl/profiler_v6.h#L132)

<a id="read-9108380dbdf178"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v6.h 第 135 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/nccl/profiler_v6.h#L135)

<a id="read-6a30a4d5e559ee"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v6.h 第 138 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/nccl/profiler_v6.h#L138)

<a id="read-0795e6072f6e95"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v6.h 第 141 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/nccl/profiler_v6.h#L141)

<a id="read-bf7996f5e6c381"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v6.h 第 144 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/nccl/profiler_v6.h#L144)

<a id="read-4f4fd501d74445"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v1.h 第 85 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v1.h#L85)

<a id="read-a06d055ce8d089"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v1.h 第 93 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v1.h#L93)

<a id="read-9d2c727da16e25"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v1.h 第 98 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v1.h#L98)

<a id="read-8bad2305afe0d9"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v1.h 第 105 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v1.h#L105)

<a id="read-bc7a7dddca95f5"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [profiler_v1.h 第 110 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/profiler_v1.h#L110)

<a id="read-4c0ec84a1024d0"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [net_v7.h 第 30 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/nccl/net_v7.h#L30)

<a id="read-85c4494fe89a4b"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [net_v7.h 第 32 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/nccl/net_v7.h#L32)

<a id="read-fea6b462289769"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [net_v7.h 第 34 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/nccl/net_v7.h#L34)

<a id="read-b9bf2b77654697"></a> `ncclResult_t`。接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。 [net_v7.h 第 38 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/nccl/net_v7.h#L38)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
