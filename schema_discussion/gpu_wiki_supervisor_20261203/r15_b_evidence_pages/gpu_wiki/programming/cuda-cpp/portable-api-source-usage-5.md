# PORTABLE · 库调用的实际操作数（5）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-77d0a71e64a613"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoSortSystem(*topoSystem))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L810)

<a id="site-4482b416a3ca25"></a> `xmlInitAttrInt`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L820)

<a id="site-8a2f646eb8aa4a"></a> `xmlInitAttrUint64`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L831)

<a id="site-ea85f7327f7e5e"></a> `xmlInitAttrFloat`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L842)

<a id="site-35582b6add51b0"></a> `ncclTopoGetPath`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&parents, nNodes))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L942)

<a id="site-0de448a367514d"></a> `ncclTopoMakeUniqueBusId`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(busId, &rBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1045)

<a id="site-36f718c47d9ddf"></a> `ncclTopoMakePciParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoMakeUniqueBusId(xml, busId, &newBusId, *parent))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1080)

<a id="site-98e18a804ed1aa"></a> `ncclTopoMakePciParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlSetAttr(newBusId, pci->attrs[i].key, pci->attrs[i].value))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1082)

<a id="site-4317664cb668d3"></a> `ncclTopoForceMerge`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ncStr, strlen(str)+1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1138)

<a id="site-0923de66cc8f42"></a> `ncclTopoAutoMerge`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoGetPath(nodes, 2, &paths[i*nPhysDevs + j], &parent), res, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1206)

<a id="site-5c67bf1b700e2d"></a> `ncclTopoFindLinkWidthRec`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoFindLinkWidthRec(child, physNetNodes, ndevs, &found, &tempLinkWidth))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1299)

<a id="site-58cc7364ffd997"></a> `ncclTopoFindLinkWidth`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoFindLinkWidthRec(child, physNetNodes, ndevs, &foundPhysNet, &childLinkWidth))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1331)

<a id="site-5ef137e762f199"></a> `ncclTopoWidenLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoFindLinkWidth(parent, physNetNodes, ndevs, &sumLinkWidth))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1342)

<a id="site-1231894615ed1d"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(getProperties(vProps->devs[i], props + i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1366)

<a id="site-33d4f99ef5d59a"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetPath(physNetNodes, vProps->ndevs, &path, parent))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1374)

<a id="site-f98c6f578f90dc"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoWidenLinks(physNetNodes, vProps->ndevs, *parent))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1377)

<a id="site-da82b346d44898"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoMakePciParent(xml, parent, physNetNodes[0]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1387)

<a id="site-2e09fb3770d55c"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoMakePciParent(xml, parent, physNetNodes[0]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1391)

<a id="site-abbdce0a9f4d4e"></a> `ncclTopoMakeVNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&physNetNodes, physicalDevs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1406)

<a id="site-c7079b313154cc"></a> `ncclTopoMakeVNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&placedDevs, physicalDevs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1407)

<a id="site-6c76c072b20240"></a> `ncclTopoMakeVNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&props, physicalDevs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1408)

<a id="site-f7baddb19cde7d"></a> `ncclTopoMakeVNics`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(netInfo->getProperties(i, props + i), res, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1410)

<a id="site-de3bdc8f701e2f"></a> `ncclTopoMakeVNics`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoForceMerge(xml, netInfo, placedDevs, props, physNetNodes, physicalDevs), res, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1417)

<a id="site-3eac6545974a18"></a> `ncclTopoMakeVNics`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoAutoMerge(xml, netInfo, placedDevs, props, physNetNodes, physicalDevs), res, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1418)

<a id="site-392739d772764a"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(netInfo->getProperties(n, &props))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1430)

<a id="site-d927739e83886c"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetVNicParent(xml, netInfo->getProperties, &props.vProps, &parent))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1438)

<a id="site-27495d5b403728"></a> `ncclTopoProcessNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(net->getDevCount(net->netPluginIndex, &nPhysicalNics, &nVirtualNics))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1485)

<a id="site-972e4991e8375d"></a> `ncclTopoProcessNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoPopulateNics(xml, 0, nPhysicalNics, net, /*virtual=*/false))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1487)

<a id="site-68646ef587caa2"></a> `ncclTopoProcessNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoMakeVNics(xml, net, nPhysicalNics))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1491)

<a id="site-054092fcb82d0f"></a> `ncclTopoProcessNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(net->devices(&nDevs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1495)

<a id="site-05e8fc3bdbcf22"></a> `ncclTopoProcessNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(net->setVirtDevCount(net->netPluginIndex, nVirtualNics))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1497)

<a id="site-8ec132c5ca6edc"></a> `ncclTopoProcessNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoPopulateNics(xml, nPhysicalNics, nPhysicalNics + nVirtualNics, net, /*virtual=*/true))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1501)

<a id="site-51fc25f1075ef6"></a> `ncclTopoGetSystem`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlAlloc(&xml, NCCL_TOPO_XML_MAX_NODES))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1529)

<a id="site-705b8a10800bef"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoGetXmlFromFile(xmlTopoFile, xml, 1), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1533)

<a id="site-f84c2991020f30"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoRefreshBcmP2pLinks(), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1554)

<a id="site-598b077c12c230"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(int64ToBusId(comm->peerInfo[comm->rank].busId, busId), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1558)

<a id="site-4a410ece65a227"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoFillGpu(xml, busId, &node), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1559)

<a id="site-5166c7c4d0fbc0"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoProcessNet(xml, dumpXmlFile, &netInfo), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1583)

<a id="site-b63d047c30655a"></a> `ncclTopoGetSystem`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetFusionEnv(&netInfo.mergeLevel, &netInfo.forceMerge))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1598)

<a id="site-ba1c701cfe0ff6"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoProcessNet(xml, dumpXmlFile, &netInfo), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1599)

<a id="site-4252458fb415cf"></a> `ncclTopoGetSystem`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetFusionEnv(&netInfo.mergeLevel, &netInfo.forceMerge))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1614)

<a id="site-ba6a1f915c45da"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoProcessNet(xml, dumpXmlFile, &netInfo), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1615)

<a id="site-7e4a342f4d9722"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoTrimXml(xml), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1619)

<a id="site-b3df676e06cd5c"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&localRanks, comm->nRanks), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1629)

<a id="site-8419c60b7c8cc3"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&mem, nLocalRanks * xmlMemSize(NCCL_TOPO_XML_MAX_NODES)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1638)

<a id="site-1747e7397faa0d"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoConvertXml(rankXml, (uintptr_t)xml->nodes, 1), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1641)

<a id="site-d194d236029409"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(bootstrapIntraNodeAllGather(comm->bootstrap, localRanks, localRank, nLocalRanks, mem, xmlMemSize(NCCL_TOPO_XML_MAX_NODES)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1644)

<a id="site-5f5fea9e4ac750"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(xmlAlloc(&xml, nLocalRanks*NCCL_TOPO_XML_MAX_NODES), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1649)

<a id="site-be1a9c655a9bd6"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoConvertXml(peerXml, (uintptr_t)peerXml->nodes, 0), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1656)

<a id="site-6d7ec7ac72a396"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoFuseXml(xml, peerXml), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1657)

<a id="site-e2a105a502218c"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoDumpXmlToFile(dumpXmlFile, xml), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1662)

<a id="site-93d7dfa762a32e"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoGetSystemFromXml(xml, system, getHostHash()), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1666)

<a id="site-1661d68492d7cf"></a> `getLocalNetCountByBw`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetLocalCpu(system, gpu, &c))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1709)

<a id="site-9e7e51eb2ec393"></a> `getLocalNetCountByBw`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocalNet(system, rank, c, &netId, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1719)

<a id="site-c89594b68e0136"></a> `getLocalNetCountByBw`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoIdToIndex(system, NET, netId, &net))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1720)

<a id="site-3118ca53b2c518"></a> `ncclTopoGetLocalNetType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoRankToIndex(system, rank, &gpu, /*showWarn=*/true))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1771)

<a id="site-14a399406c1894"></a> `ncclTopoGetLocalNetType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocal(system, GPU, gpu, type, localNets, &localNetCount, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1775)

<a id="site-5b44ee81d744b0"></a> `ncclTopoGetLocalNetType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNetDevsPolicy(&policy, &policyCount))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1784)

<a id="site-ec330ca62f9e12"></a> `ncclTopoGetLocalNetType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocal(system, type, localNets[0], GPU, localGpus, &localGpuCount, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1788)

<a id="site-67b24e09ce8aeb"></a> `ncclTopoGetLocalGinDevs`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocalGinDev(comm->topo, comm->rank, c, NULL, localGinDevs+c))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1815)

<a id="site-1e44be5ea9521f"></a> `ncclTopoGetLocalGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoIdToIndex(system, NET, netId, &netIndex))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1827)

<a id="site-752ae4c43ce861"></a> `ncclTopoGetLocalGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocal(system, NET, netIndex, GPU, localGpus, &localGpuCount, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1831)

<a id="site-68510cc47747ea"></a> `ncclTopoGetLocalGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocalNet(system, gpu->gpu.rank, c, &id, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1839)

<a id="site-aaa76253e14bf8"></a> `ncclTopoGetCpuAffinity`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoRankToIndex(system, rank, &gpuIndex, /*showWarn=*/true))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1867)

<a id="site-b4e4327b68d51a"></a> `ncclTopoGetCpuAffinity`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetLocalCpu(system, gpuIndex, &cpuIndex))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1868)

<a id="site-84bf6e2d2f3824"></a> `ncclTopoGetCpuAffinity`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclOsGetAffinity(&mask))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1874)

<a id="site-864315cd3a9514"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L69)

<a id="site-9c7438d784f9b1"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L97)

<a id="site-7d411d3139f365"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L98)

<a id="site-e308c2e10e451c"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L126)

<a id="site-c9307dd068b208"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L156)

<a id="site-c359fcb3d3aed7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L157)

<a id="site-2a38f7a0c5242e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L181)

<a id="site-93138750ac2b03"></a> `validate_not_lock_free`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!test.is_lock_free())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_generic.pass.cpp#L21)

<a id="site-f7ae9546538081"></a> `trtllm_mnnvl_allreduce_fusion`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_mnnvl_allreduce.cu#L186)

<a id="site-68eae5ba84bd27"></a> `random_complex_samples`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<thrust::complex<T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L190)

<a id="site-f422b0decd8c83"></a> `random_complex_samples`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L192)

<a id="site-3dfad08b801b60"></a> `random_complex_samples`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<thrust::complex<T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L193)

<a id="site-a6f180c31af53d"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L208)

<a id="site-e161db9adc277c"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L209)

<a id="site-228862a595e4da"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L210)

<a id="site-780c0ca94a45c9"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L212)

<a id="site-9ae6b65576fd8d"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L213)

<a id="site-943714716f7645"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L214)

<a id="site-3e87c08da6ecef"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L229)

<a id="site-7f7ce62b6abee7"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L230)

<a id="site-c886970387b7fe"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L232)

<a id="site-61e8a89cb806f0"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L233)

<a id="site-b654b1145f4301"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L248)

<a id="site-cc7ce00cf38706"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L249)

<a id="site-79c232fc9cdf8e"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L250)

<a id="site-feda05aee3ae92"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L252)

<a id="site-0bfb440f15ed2a"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L253)

<a id="site-d7869e6e00da46"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L254)

<a id="site-155abf74ae4a8a"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L275)

<a id="site-85623e806bf276"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L276)

<a id="site-d86555f7d8bb80"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L278)

<a id="site-7efb4ec54ede93"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L279)

<a id="site-3d4fa4325d9005"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L302)

<a id="site-6930de4697da0f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L303)

<a id="site-f94fe1696e7de2"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L305)

<a id="site-a7e806eb5a581b"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L306)

<a id="site-3183dc2e63dbe5"></a> `initialize`。查询运行时可见设备数。本处实参 `(&num_gpus)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/common/src/utils.cc#L169)

<a id="site-88d42c3fd8086b"></a> `host_accessor_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMallocHost(&h_ptr, 4) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/host_accessor/host_accessor.pass.cpp#L21)

<a id="site-7288c77e378427"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_accessor_test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/host_accessor/host_accessor.pass.cpp#L31)

<a id="site-40487a62412cb6"></a> `run`。按属性和目标 device 查询实例能力。本处实参 `(&count, cudaDevAttrMultiProcessorCount, device_index)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_gemm_runner.cu#L182)

<a id="site-bec1740074837c"></a> `run`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(cudaStatus)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_gemm_runner.cu#L184)

<a id="site-7f7d49ee08c9d1"></a> `TestTransformInclusiveScanDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L24)

<a id="site-c30c743150191f"></a> `TestTransformInclusiveScanDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L29)

<a id="site-7bd1c878acf561"></a> `TestTransformInclusiveScanInitDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L43)

<a id="site-0284e33cfb222a"></a> `TestTransformInclusiveScanInitDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L48)

<a id="site-df731d52320d82"></a> `TestTransformInclusiveScanDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L62)

<a id="site-f018171d03e779"></a> `TestTransformInclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L65)

<a id="site-ea5c6b30e2abc4"></a> `TestTransformInclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L65)

<a id="site-243ae696735de9"></a> `TestTransformInclusiveScanDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L67)

<a id="site-34ba5f10d3649a"></a> `TestTransformExclusiveScanDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L81)

<a id="site-86171bce1e12a6"></a> `TestTransformExclusiveScanDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L86)

<a id="site-5ffa67b89a7871"></a> `TestTransformExclusiveScanDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L100)

<a id="site-44b858dae2ba51"></a> `TestTransformExclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L103)

<a id="site-e11a8129f76fe0"></a> `TestTransformExclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L103)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
