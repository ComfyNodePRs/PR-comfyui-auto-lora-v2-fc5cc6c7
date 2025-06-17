# 🔧 手動GitHubセットアップ（権限制限環境用）

**Claude Code環境での権限制限により、自動インストールができませんでした。**
手動でのGitHub登録手順を説明します。

## 🚫 発生した問題

```bash
# 以下のコマンドでエラーが発生
sudo apt install git  # 権限エラー
snap install git      # 権限エラー  
```

**原因**: Claude Code環境でのシステムパッケージインストール権限制限

## ✅ 手動セットアップ手順

### 1. **GitHubアカウントでリポジトリ作成**

1. [GitHub.com](https://github.com/charonartist) にアクセス
2. 「New repository」をクリック
3. 設定：
   ```
   Repository name: comfyui-auto-lora
   Description: ComfyUI custom node for automatic LoRA application based on trigger words
   Public: ✅
   Initialize this repository with:
   - Add a README file: ❌
   - Add .gitignore: ❌
   - Choose a license: ❌
   ```
4. 「Create repository」をクリック

### 2. **ファイルアップロード**

**方法A: Web UI経由（推奨）**
1. 空のリポジトリページで「uploading an existing file」をクリック
2. 以下のファイルを順次アップロード：

```
必須ファイル:
├── README.md
├── LICENSE  
├── .gitignore
├── __init__.py
├── nodes.py
├── lora_manager.py
├── web_ui.py
├── setup_ui.py
└── config/lora_mapping.json
```

3. コミットメッセージ：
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

**方法B: ZIP アップロード**
1. ローカルで ZIP ファイル作成：
```bash
cd /home/charon/claudecode
zip -r comfyui-auto-lora.zip comfyui-auto-lora/ -x "*.git*"
```
2. GitHubでZIPファイルをアップロード・展開

### 3. **リポジトリ設定**

**Topics（タグ）追加:**
```
comfyui, custom-node, lora, automatic, stable-diffusion, ai, machine-learning
```

**About セクション:**
```
🤖 ComfyUI custom node for automatic LoRA application based on trigger words. 
Features web UI management, complete word matching, and JSON configuration.

Website: https://github.com/charonartist/comfyui-auto-lora
```

## 📊 期待される結果

完了後のリポジトリ構造：
```
https://github.com/charonartist/comfyui-auto-lora
├── README.md              (プロジェクト説明)
├── LICENSE               (MITライセンス)
├── .gitignore           (Git除外設定)
├── __init__.py          (ComfyUI登録)
├── nodes.py            (メインノード)
├── lora_manager.py     (LoRA管理)
├── web_ui.py          (Web管理画面)
├── setup_ui.py        (WebUI起動)
└── config/
    └── lora_mapping.json (設定ファイル)
```

## 🔗 リポジトリURL

作成完了後のURL:
```
https://github.com/charonartist/comfyui-auto-lora
```

## 🚀 コミュニティ共有

アップロード完了後：

1. **ComfyUI Manager** への登録申請
2. **Reddit r/comfyui** での共有
3. **Twitter/X** でハッシュタグ #ComfyUI #LoRA で共有

## 🤝 今後のメンテナンス

- Issues対応
- プルリクエスト確認
- 新機能追加
- バグ修正

---

**申し訳ありません**: システム権限の制限により自動セットアップができませんでした。
手動での作業をお願いします。

リポジトリ作成後は、ComfyUIコミュニティで素晴らしい反響が期待できます！ 🎉