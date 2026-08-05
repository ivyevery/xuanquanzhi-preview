# 悬泉置：译使邮卒（预览版）

> Xuanquanzhi: Envoy & Courier — Preview Build

这是一个基于悬泉置汉简史料改编的单文件 HTML 叙事解谜游戏预览版。目前开放给朋友们试玩并收集反馈，之后会撤下继续加工。

## 在线试玩

| 版本 | 适用设备 | 链接 |
|------|----------|------|
| 桌面版 | 电脑浏览器 | [https://ivyevery.github.io/xuanquanzhi-preview/index.single.html](https://ivyevery.github.io/xuanquanzhi-preview/index.single.html) |
| 手机版 | 手机 / 微信内置浏览器 | [https://ivyevery.github.io/xuanquanzhi-preview/mobile.single.html](https://ivyevery.github.io/xuanquanzhi-preview/mobile.single.html) |

## 如何给反馈

1. 点击仓库上方的 **Issues** 标签。
2. 点击 **New issue**。
3. 描述你遇到的问题或建议，最好附上：
   - 手机型号 / 浏览器（如 iPhone 15 + 微信内置浏览器）
   - 问题出现的具体位置（如「展厅拱形门图片不显示」）
   - 截图（如果有）

## 当前已知情况

- 这是 **预览版 / Prototype**，文案、美术、音效、流程都还可能调整。
- 单文件版（`*.single.html`）已内联全部素材，可以直接离线打开或通过微信分享。
- 源码版（`index.html` / `mobile.html` + `assets/`）用于后续迭代。

## 仓库文件说明

| 文件/目录 | 说明 |
|-----------|------|
| `index.single.html` | 桌面端单文件可玩版（内含全部资源） |
| `mobile.single.html` | 手机端单文件可玩版（内含全部资源） |
| `index.html` | 桌面端源码版 |
| `mobile.html` | 手机端源码版 |
| `assets/` | 图片、音效等素材 |
| `build_single_file.py` | 单文件打包脚本 |
| `preview_ending.html` | 结局预览页 |

## 本地打包

```bash
python3 build_single_file.py index.html index.single.html
python3 build_single_file.py mobile.html mobile.single.html
```

## 关于版权

本项目中的文案、图片、音效等素材为项目作者所有，本仓库仅用于预览和收集反馈。正式版本发布前请勿二次传播或商用。
