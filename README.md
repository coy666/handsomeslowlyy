\# Git学习实践项目

&#x20;## 一、项目简介

&#x20;本项目为Git版本控制实践作业，完成了从本地仓库初始化到远程仓库推送的完整流程。

&#x20;## 二、提交记录

&#x20;1. 第一次提交：创建基础测试文件

&#x20;2. 第二次提交：添加README.md项目说明

&#x20;3. 第三次提交：完善项目内容

&#x20;## 三、使用的Git命令

&#x20;- git init：初始化本地仓库

&#x20;- git add：将文件加入暂存区

&#x20;- git commit：提交版本

&#x20;- git remote add：关联远程仓库

&#x20;- git push：推送到远程仓库

\##四、**实践过程记录**

**# Git版本控制实践记录**



**## 一、学习资料来源及相关链接**

**1. Git官方文档：https://git-scm.com/doc**

**2. GitHub官方入门指南：https://docs.github.com/zh/get-started**

**3. 菜鸟教程Git入门：https://www.runoob.com/git/git-tutorial.html**



**---**



**## 二、实践流程**

**### 1. 安装Git**

**从Git官网（https://git-scm.com/downloads）下载对应系统的安装包，按照默认选项完成安装，安装后通过`git --version`命令验证安装成功。**



**### 2. 环境配置**

**打开Git Bash，配置全局用户名和邮箱，用于标识提交者信息：**

**```bash**

**git config --global user.name "GitHub用户名"**

**git config --global user.email "GitHub注册邮箱"**

**通过 git config --list 命令验证配置是否生效。**

&#x20;

**3. 本地仓库操作**

&#x20;

**- 新建本地项目文件夹 d/git-study ，在Git Bash中进入该目录： **



**- 初始化本地Git仓库： **



**- 新建文件、修改内容后，通过 git add 将文件加入暂存区， git commit 完成本地提交。**

&#x20;

**4. 远程仓库操作**

&#x20;

**- 在GitHub创建公开远程仓库 handsomeslowlyy ，复制仓库HTTPS地址。**



**- 关联本地仓库与远程仓库： **



**- 将本地代码推送到远程仓库： **

&#x20;

** **

&#x20;

**三、每次提交的主要内容说明**

&#x20;

**1. 第一次提交：提交 test.txt 测试文件，完成本地仓库的初始化，验证基础提交流程。**



**2. 第二次提交：添加 README.md 文件，记录实践的基础流程和资料来源。**



**3. 第三次提交：完善 README.md 内容，补充遇到的问题及解决方法，优化文档结构。**

&#x20;

** **

&#x20;

**四、遇到的问题及解决方法**

&#x20;

**问题1： fatal: unable to auto-detect email address **

&#x20;

**- 问题原因：未配置Git的全局用户名和邮箱，Git无法识别提交者身份，导致提交失败。**



**- 解决方法：在Git Bash中执行配置命令，设置用户名和注册邮箱，配置完成后重新提交。**

&#x20;

**问题2： error: src refspec master does not match any **

&#x20;

**- 问题原因：本地仓库没有完成任何提交，不存在 master 分支，无法推送到远程。**



**- 解决方法：先在本地新建文件并完成 git add 和 git commit 操作，生成本地提交记录后，再执行推送命令。**

&#x20;

**问题3：推送时提示权限不足**

&#x20;

**- 问题原因：GitHub已不再支持账号密码登录推送，需要使用个人访问令牌（PAT）。**



**- 解决方法：在GitHub的 Settings → Developer settings → Personal access tokens 中生成令牌，推送时用令牌代替密码。**

&#x20;## 五、学习心得

&#x20;通过本次实践，掌握了Git的基础操作，理解了版本控制的意义，能独立完成代码的提交与推送。

同时增加了自己曾经所未掌握的力量，觉得非常的具有意义，使我的能力得到了充分的提高。

