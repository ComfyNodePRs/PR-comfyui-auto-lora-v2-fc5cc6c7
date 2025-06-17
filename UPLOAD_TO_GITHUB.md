# 🚀 GitHubアップロード手順

**charonartist/comfyui-auto-lora** リポジトリを作成してコードをアップロードする手順です。

## 📋 準備完了

プロジェクトファイルは全て準備済みです：

```
comfyui-auto-lora/
├── README.md              # プロジェクト説明
├── LICENSE               # MITライセンス  
├── .gitignore           # Git除外設定
├── __init__.py          # ComfyUIノード登録
├── nodes.py            # メインノード実装
├── lora_manager.py     # LoRA管理システム
├── web_ui.py          # Web管理画面
├── setup_ui.py        # WebUI起動スクリプト
├── config/
│   └── lora_mapping.json # 設定ファイル
└── UPLOAD_TO_GITHUB.md   # この手順書
```

## 🔗 GitHubリポジトリ作成

### 1. GitHub.comでリポジトリ作成

1. [GitHub](https://github.com) にログイン
2. 右上の「+」→「New repository」をクリック
3. 設定項目：

```
Repository name: comfyui-auto-lora
Description: ComfyUI custom node for automatic LoRA application based on trigger words
Public: ✅ 選択
Add a README file: ❌ チェックしない
Add .gitignore: ❌ チェックしない  
Choose a license: ❌ チェックしない
```

4. 「Create repository」をクリック

### 2. リポジトリ設定

作成後、以下を設定することを推奨：

**Topics（タグ）:**
```
comfyui custom-node lora automatic stable-diffusion ai machine-learning
```

**About（説明）:**
```
ComfyUI custom node for automatic LoRA application based on trigger words. 
Features web UI management, complete word matching, and JSON configuration.
```

## 📤 ファイルアップロード方法

### 方法1: Web UI経由（推奨）

1. 作成したリポジトリページで「uploading an existing file」をクリック
2. プロジェクトフォルダ内の全ファイルをドラッグ&ドロップ
3. フォルダ構造を保つため、ZIPファイルでアップロードも可能
4. コミットメッセージ：

```
🎉 Initial commit: ComfyUI Auto LoRA custom node

✨ Features:
- Automatic LoRA application based on trigger words
- Web UI for LoRA management  
- Complete word matching detection
- JSON-based configuration
- Two custom nodes: Auto LoRA and LoRA Manager

🚀 Generated with Claude Code

Co-Authored-By: Claude <noreply@anthropic.com>
```

5. 「Commit new files」をクリック

### 方法2: Git CLI（Gitがインストールされている場合）

```bash
# プロジェクトディレクトリに移動
cd /home/charon/claudecode/comfyui-auto-lora

# Git設定（初回のみ）
git config --global user.name "charonartist"
git config --global user.email "your-email@example.com"

# リポジトリ初期化
git init

# 全ファイルを追加
git add .

# 初期コミット
git commit -m "🎉 Initial commit: ComfyUI Auto LoRA custom node

✨ Features:
- Automatic LoRA application based on trigger words
- Web UI for LoRA management  
- Complete word matching detection
- JSON-based configuration
- Two custom nodes: Auto LoRA and LoRA Manager

🚀 Generated with Claude Code

Co-Authored-By: Claude <noreply@anthropic.com>"

# メインブランチ設定
git branch -M main

# リモートリポジトリ追加
git remote add origin https://github.com/charonartist/comfyui-auto-lora.git

# プッシュ
git push -u origin main
```

### 方法3: GitHub Desktop（GUI）

1. [GitHub Desktop](https://desktop.github.com/) をダウンロード・インストール
2. 「Clone a repository from the Internet」
3. 「charonartist/comfyui-auto-lora」を選択
4. ローカルにクローン後、ファイルをコピー
5. 変更をコミット・プッシュ

## 🔄 アップロード後の確認

1. https://github.com/charonartist/comfyui-auto-lora にアクセス
2. 全ファイルが正しくアップロードされているか確認
3. README.mdが正しく表示されているか確認
4. フォルダ構造が保たれているか確認

## 📦 リリース作成（任意）

1. リポジトリの「Releases」タブ
2. 「Create a new release」
3. 設定：

```
Tag version: v1.0.0
Release title: 🎉 ComfyUI Auto LoRA v1.0.0
Description: 
Initial release of ComfyUI Auto LoRA custom node

✨ Features:
- Automatic LoRA application based on trigger words
- Web UI for LoRA management
- Complete word matching detection
- JSON-based configuration
- Two custom nodes: Auto LoRA and LoRA Manager
```

4. 「Publish release」をクリック

## 🌐 コミュニティ共有

アップロード完了後：

1. [ComfyUI-Manager](https://github.com/ltdrdata/ComfyUI-Manager) のcustom node listに追加申請
2. [r/comfyui](https://reddit.com/r/comfyui) で共有
3. Twitter/Xでハッシュタグ #ComfyUI #LoRA で共有

## 🤝 オープンソース化

このプロジェクトはMITライセンスでオープンソース化されています。
コミュニティからの貢献・フィードバックを歓迎します！

## 💡 今後の更新

ファイルを更新した場合：
1. GitHubのWebエディタで直接編集
2. または再度ファイルアップロード
3. 適切なコミットメッセージを記述

---

**リポジトリURL**: https://github.com/charonartist/comfyui-auto-lora

このプロジェクトが ComfyUI コミュニティに貢献できることを期待しています！ 🚀