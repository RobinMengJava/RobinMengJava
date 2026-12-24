[![Building DeployPop](./building-deploypop.png)](https://github.com/deploypop)

<p align="center"><strong>Hi, I'm Robin.</strong> I'm building DeployPop to help you get your app off <code>localhost</code>.<br>写了 8 年后端。最近在做 DeployPop，想让你发个链接就能分享自己的应用。</p>

<p align="center"><a href="https://github.com/deploypop/.github/blob/main/build-log/README.md">Build log</a> · <a href="https://github.com/deploypop/.github/blob/main/build-log/README.zh-CN.md">开发日志</a> · <a href="https://github.com/deploypop/.github/blob/main/architecture/README.zh-CN.md">架构图</a> · <a href="https://x.com/MengRobin146940">X</a> · <a href="https://www.youtube.com/@deploypop">YouTube</a></p>

### Build notes · 开发手记

<!-- deploypop:start -->

| 日期 | Topic | 进展 |
| --- | --- | --- |
| 12/24 | [Full page load times](https://github.com/deploypop/.github/blob/main/build-log/README.md#full-page-load-times) | 香港单一网络出口实测，单独给静态资源加 CDN 反而拖慢首访，同域方案也未稳定胜过直连。 |
| 12/24 | [Prewarming changed assets](https://github.com/deploypop/.github/blob/main/build-log/README.md#prewarming-changed-assets) | 植物园试点实测，首次自动预热 16 项，换图 1 项，重复部署 0 项，回滚 1 项。 |
| 12/24 | [Versioned static assets](https://github.com/deploypop/.github/blob/main/build-log/README.md#versioned-static-assets) | 植物园试点实测，替换一张同名图片后，另外 15 个资源地址不变，回滚也恢复了原图。 |

<!-- deploypop:end -->
