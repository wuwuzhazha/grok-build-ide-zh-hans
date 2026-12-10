## Fork 说明 — Grok Build IDE 中文（简体）适配版

本仓库 fork 自 `microsoft/vscode-loc`（MIT License），在上游官方简体中文语言包基础上做了面向 **Grok Build IDE（Cursor 内核）** 的适配：

### 改动内容
- 术语统一：`agent=智能体`、`chat=对话`、`repository=仓库`、`badge=徽章`（替换微软原译“锁屏提醒”）、`tab=标签页`、`workspace=工作区`、`worker=工作进程`、`credits=额度`
- Cursor 专名保留英文（Cursor / Cursor Automation / Cursor Tab 等不再误译为“光标”）；仅编辑器光标译“光标”
- 修正机翻低级错译：`客服人员`→`智能体`、`水合`→`填充`、`药丸`→`胶囊`、`工作人员`→`工作进程` 等
- 合并 Grok Build 3.33.x 专有 UI 词条（在 `install` 流程中通过脚本合并，保证与安装版本对齐）

### 使用方式
方式一（推荐）：从 Open VSX 安装扩展 `wuwuzhazha.vscode-language-pack-zh-hans`（用于核心界面语言包），再配合 `grok-build-ide-zh-toolkit` 仓库的一键脚本完成 IDE 特有文案与设置页汉化。

方式二（本仓库手动）：克隆本仓库，参考 `tools/` 下脚本。

> 注意：`main.i18n.json` 上游部分遵循 MIT License，Copyright (c) Microsoft Corporation。本 fork 的适配改动以相同 MIT License 发布。

上游原文见 `i18n/vscode-language-pack-zh-hans/README.md`。

---
# Visual Studio Code Language Packs

Visual Studio Code is localized into many different languages using the concept of Language Packs. Language Packs can be installed by running the `>Configure Display Language` command in Visual Studio Code's Command Palette or installed via the [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/search?target=VSCode&category=Language%20Packs&sortBy=Installs).

The original English strings can be found in the source code of the [open source repository](https://github.com/microsoft/vscode), and the localized strings for supported languages can be found in this repository.

Localized resource files are managed and edited by Microsoft. Files will be exported to this repository when strings are updated to prepare for the publishing of language packs.

There are currently 14 supported languages for Visual Studio Code.

|Language|Visual Studio Code Language ID|MLCP Language Code|
|--------|--------|--------|
|**French**|fr|French (fr-fr)
|**Italian**|it|Italian (it-it)
|**German**|de|German (de-de)
|**Spanish**|es|Spanish (es-es)
|**Russian**|ru|Russian (ru-ru)
|**Chinese (Simplified)**|zh-cn|Chinese Simplified (zh-cn)
|**Chinese (Traditional)**|zh-tw|Chinese Traditional (zh-tw)
|**Japanese**|ja|Japanese (ja-jp)
|**Korean**|ko|Korean (ko-kr)
|**Czech**|cs|Czech (cs-CZ)
|**Portuguese (Brazil)**|pt-br|Portuguese (Brazil) (pt-br)
|**Turkish**|tr|Turkish (tr-tr)
|**Polish**|pl|Polish (pl-pl)
|**Pseudo Language**|qps-ploc|Pseudo (qps-ploc)

## Contributing

If you want to give feedback or report an issue with a translation, please create a [new GitHub issue](https://github.com/microsoft/vscode-loc/issues/new). Please check if a topic about your issue already exists!
Translation strings are managed on the Microsoft Localization Platform, and changes to strings can only be made there. Consequently, pull requests fixing translations won't be accepted. All other PRs to things like `README.md`, `package.json`, etc., will be accepted at the discretion of the maintainers.

## Legal

Before we can accept your pull request, you will need to sign a **Contribution License Agreement**. All you need to do is submit a pull request. It will then be appropriately labeled (e.g., `cla-required`, `cla-norequired`, `cla-signed`, `cla-already-signed`). If you already signed the agreement, we will continue with reviewing the PR; otherwise, our system will tell you how you can sign the CLA. Once you sign the CLA, all future PRs will be labeled as `cla-signed`.

# Microsoft Open Source Code of Conduct

This project has adopted the [**Microsoft Open Source Code of Conduct**](https://opensource.microsoft.com/codeofconduct/).
For more information, see the [**Code of Conduct FAQ**](https://opensource.microsoft.com/codeofconduct/faq/) or contact [**opencode@microsoft.com**](mailto:opencode@microsoft.com) with any additional questions or comments.

## License

[MIT](LICENSE.md)
