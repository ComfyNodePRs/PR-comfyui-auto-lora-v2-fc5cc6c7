# 🐙 GitHub登録手順

このComfyUI Auto LoRAプロジェクトをGitHubに登録するための手順です。

## 📋 事前準備

このディレクトリには以下のファイルが準備されています：

```
comfyui-auto-lora/
├── README.md              # プロジェクト説明
├── LICENSE               # MITライセンス
├── .gitignore           # Git除外設定
├── __init__.py          # ComfyUI登録用
├── nodes.py            # メインノード実装
├── lora_manager.py     # LoRA管理クラス
├── web_ui.py          # Web設定管理UI
├── setup_ui.py        # WebUI起動スクリプト
├── config/
│   └── lora_mapping.json  # LoRA設定ファイル
└── GITHUB_SETUP.md    # この手順書
```

## 🚀 GitHub登録手順

### 1. GitHubアカウントでリポジトリ作成

1. [GitHub](https://github.com) にログイン
2. 右上の「+」→「New repository」をクリック
3. リポジトリ設定：
   - **Repository name**: `comfyui-auto-lora`
   - **Description**: `ComfyUI custom node for automatic LoRA application based on trigger words`
   - **Public** を選択（推奨）
   - ✅ **Add a README file** のチェックを外す
   - ✅ **Add .gitignore** のチェックを外す  
   - ✅ **Choose a license** のチェックを外す
4. 「Create repository」をクリック

### 2. ローカルでGit操作

ターミナル/コマンドプロンプトで以下を実行：

```bash
# プロジェクトディレクトリに移動
cd /path/to/comfyui-auto-lora

# Gitリポジトリ初期化
git init

# 全ファイルをステージング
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

# GitHubリモートリポジトリを追加
git remote add origin https://github.com/charonartist/comfyui-auto-lora.git

# リモートリポジトリにプッシュ
git push -u origin main
```

### 3. GitHubで確認

1. GitHubのリポジトリページを更新
2. 全ファイルがアップロードされていることを確認
3. README.mdが正しく表示されることを確認

## 📦 パッケージ情報

### リポジトリの説明

```
ComfyUI custom node for automatic LoRA application based on trigger words. 
Features web UI management, complete word matching, and JSON configuration.
```

### タグ（推奨）

```
comfyui custom-node lora automatic ai machine-learning stable-diffusion
```

### Topics（推奨）

- `comfyui`
- `custom-node` 
- `lora`
- `automatic`
- `stable-diffusion`
- `ai`
- `machine-learning`

## 🔄 今後のアップデート手順

ファイルを更新した場合：

```bash
# 変更をステージング
git add .

# コミット
git commit -m "📝 Update: 変更内容の説明"

# プッシュ
git push origin main
```

## 📝 リリース作成（任意）

1. GitHubリポジトリの「Releases」タブ
2. 「Create a new release」
3. タグ: `v1.0.0`
4. タイトル: `🎉 ComfyUI Auto LoRA v1.0.0`
5. 説明文を記述してリリース

## 🤝 オープンソース化

このプロジェクトはMITライセンスでオープンソース化されています。
コミュニティからの貢献を歓迎します！

## ⚠️ 注意事項

- GitHubユーザー名: **charonartist** に設定済み
- Git操作でエラーが出た場合は、GitHubのヘルプを参照してください
- 認証が必要な場合は、Personal Access Token等を設定してください