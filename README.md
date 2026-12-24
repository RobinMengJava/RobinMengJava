[![Building DeployPop](./building-deploypop.png)](https://github.com/deploypop)

<p align="center"><strong>Hi, I'm Robin.</strong> I'm building DeployPop to help you get your app off <code>localhost</code>.<br>写了 8 年后端。最近在做 DeployPop，想让你发个链接就能分享自己的应用。</p>

<p align="center"><a href="https://github.com/deploypop/.github/blob/main/build-log/README.md">Build log</a> · <a href="https://github.com/deploypop/.github/blob/main/build-log/README.zh-CN.md">开发日志</a> · <a href="https://github.com/deploypop/.github/blob/main/architecture/README.zh-CN.md">架构图</a> · <a href="https://x.com/MengRobin146940">X</a> · <a href="https://www.youtube.com/@deploypop">YouTube</a></p>

### Build notes · 开发手记

<!-- deploypop:start -->

| 日期 | Topic | 进展 |
| --- | --- | --- |
| 12/24 | [Automatic MySQL and PostgreSQL setup](https://github.com/deploypop/.github/blob/main/build-log/README.md#automatic-mysql-and-postgresql-setup) | 单机实测，两个开源项目自动建库后，原址更新和分别重建应用、数据库容器都保留了记录。 |
| 12/24 | [SQLite and attachment retention](https://github.com/deploypop/.github/blob/main/build-log/README.md#sqlite-and-attachment-retention) | 单机实测，原址更新和容器重建后 SQLite 记录与附件均保留，两次切换都有短暂中断。 |
| 12/24 | [Database and file checks before deploy](https://github.com/deploypop/.github/blob/main/build-log/README.md#database-and-file-checks-before-deploy) | 本地实测 20 个开源项目目录，CLI 能提示数据库与附件需求，当时还没有自动建库或挂卷。 |

<!-- deploypop:end -->
