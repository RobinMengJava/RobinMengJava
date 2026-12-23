[![Building DeployPop](./building-deploypop.png)](https://github.com/deploypop)

<p align="center"><strong>Hi, I'm Robin.</strong> I'm building DeployPop to help you get your app off <code>localhost</code>.<br>写了 8 年后端。最近在做 DeployPop，想让你发个链接就能分享自己的应用。</p>

<p align="center"><a href="https://github.com/deploypop/.github/blob/main/build-log/README.md">Build log</a> · <a href="https://github.com/deploypop/.github/blob/main/build-log/README.zh-CN.md">开发日志</a> · <a href="https://github.com/deploypop/.github/blob/main/architecture/README.zh-CN.md">架构图</a> · <a href="https://x.com/MengRobin146940">X</a> · <a href="https://www.youtube.com/@deploypop">YouTube</a></p>

### Build notes · 开发手记

<!-- deploypop:start -->

| 日期 | Topic | 进展 |
| --- | --- | --- |
| 12/23 | [Can object storage hold our images?](https://github.com/deploypop/.github/blob/main/build-log/README.md#can-object-storage-hold-our-images) | 我们用同一个私有镜像仓库 Zot，分别把镜像存到本地盘和对象存储。 |
| 12/23 | [Does a creator need a Git repository to deploy?](https://github.com/deploypop/.github/blob/main/build-log/README.md#does-a-creator-need-a-git-repository-to-deploy) | 设计上，CLI 可以直接上传项目快照，所有应用共用一套镜像仓库服务，每个应用有自己的仓库路径。 |
| 12/23 | [Can several apps share a runtime host?](https://github.com/deploypop/.github/blob/main/build-log/README.md#can-several-apps-share-a-runtime-host) | 我们在一台运行机上同时启动了 20 个轻量 Node.js 测试服务，每个服务都有自己的 gVisor 沙箱和网络。 |

<!-- deploypop:end -->
