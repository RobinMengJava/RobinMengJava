[![Building DeployPop](./building-deploypop.png)](https://github.com/deploypop)

<p align="center"><strong>Hi, I'm Robin.</strong> I'm building DeployPop to help you get your app off <code>localhost</code>.<br>写了 8 年后端。最近在做 DeployPop，想让你发个链接就能分享自己的应用。</p>

<p align="center"><a href="https://github.com/deploypop/.github/blob/main/build-log/README.md">Build log</a> · <a href="https://github.com/deploypop/.github/blob/main/build-log/README.zh-CN.md">开发日志</a> · <a href="https://github.com/deploypop/.github/blob/main/architecture/README.zh-CN.md">架构图</a> · <a href="https://x.com/MengRobin146940">X</a> · <a href="https://www.youtube.com/@deploypop">YouTube</a></p>

### Build notes · 开发手记

<!-- deploypop:start -->

| 日期 | Topic | 进展 |
| --- | --- | --- |
| 12/24 | [Verified updates and rollback](https://github.com/deploypop/.github/blob/main/build-log/README.md#verified-updates-and-rollback) | 三机私有环境实测，应用原址更新后，构建和启动失败都保留了旧版，指定回滚无需重新构建。 |
| 12/24 | [Isolated builds and image delivery](https://github.com/deploypop/.github/blob/main/build-log/README.md#isolated-builds-and-image-delivery) | 三机实测中，静态站、Vite 和 Node.js 都通过 CLI 完成镜像交付，运行验证当时由脚本完成。 |
| 12/23 | [Source uploads from a project folder](https://github.com/deploypop/.github/blob/main/build-log/README.md#source-uploads-from-a-project-folder) | 本地实测静态站、Vite 和 Node.js 项目都能直接上传到构建队列，尚未构建或上线。 |

<!-- deploypop:end -->
