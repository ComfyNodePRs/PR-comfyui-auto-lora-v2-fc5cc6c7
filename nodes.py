"""
ComfyUI Auto LoRA カスタムノード実装
"""

import torch
import os
import folder_paths
from .lora_manager import LoraManager

class AutoLoRANode:
    """
    テキストからトリガーワードを検出し、自動的にLoRAを適用するノード
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "model": ("MODEL",),
                "clip": ("CLIP",),
                "text": ("STRING", {
                    "multiline": True, 
                    "default": "beautiful girl"
                }),
            },
            "optional": {
                "enable_auto_lora": ("BOOLEAN", {"default": True}),
                "manual_strength": ("FLOAT", {
                    "default": -1.0, 
                    "min": -1.0, 
                    "max": 2.0, 
                    "step": 0.01,
                    "display": "slider"
                }),
            }
        }
    
    RETURN_TYPES = ("MODEL", "CLIP", "STRING", "STRING")
    RETURN_NAMES = ("model", "clip", "text", "lora_info")
    FUNCTION = "apply_auto_lora"
    CATEGORY = "Auto LoRA"
    DESCRIPTION = "テキストからトリガーワードを検出し、対応するLoRAを自動適用"
    
    def __init__(self):
        self.lora_manager = LoraManager()
    
    def apply_auto_lora(self, model, clip, text, enable_auto_lora=True, manual_strength=-1.0):
        """
        自動LoRA適用の主要処理
        
        Args:
            model: 入力モデル
            clip: 入力CLIP
            text: 入力テキスト
            enable_auto_lora: 自動LoRA適用の有効/無効
            manual_strength: 手動強度設定（-1.0の場合は設定ファイルの値を使用）
            
        Returns:
            (model, clip, text, lora_info): 処理結果
        """
        output_model = model
        output_clip = clip
        output_text = text
        lora_info = "LoRA未適用"
        
        if not enable_auto_lora:
            return (output_model, output_clip, output_text, "自動LoRA無効")
        
        try:
            # トリガーワードを検出（複数のLoRAを対象）
            matching_loras = self.lora_manager.get_all_matching_loras(text)
            
            if matching_loras:
                applied_loras = []
                lora_info_parts = []
                
                for matching_lora in matching_loras:
                    lora_file = matching_lora['lora_file']
                    strength = manual_strength if manual_strength >= 0 else matching_lora['strength']
                    
                    # LoRAファイルのパスを構築
                    lora_path = self._find_lora_file(lora_file)
                    
                    if lora_path and os.path.exists(lora_path):
                        # LoRAを適用
                        output_model, output_clip = self._apply_lora(
                            output_model, output_clip, lora_path, strength, strength
                        )
                        
                        applied_info = f"{matching_lora['trigger_word']} -> {lora_file} (強度: {strength})"
                        applied_loras.append(applied_info)
                        lora_info_parts.append(applied_info)
                        print(f"[AutoLoRA] 適用: {applied_info}")
                    else:
                        error_info = f"エラー: LoRAファイルが見つかりません - {lora_file}"
                        lora_info_parts.append(error_info)
                        print(f"[AutoLoRA] {error_info}")
                
                if applied_loras:
                    lora_info = f"適用済み ({len(applied_loras)}個): " + ", ".join(applied_loras)
                else:
                    lora_info = "エラー: 利用可能なLoRAファイルがありません"
            else:
                lora_info = "トリガーワード未検出"
                
        except Exception as e:
            lora_info = f"エラー: {str(e)}"
            print(f"[AutoLoRA] エラー: {e}")
        
        return (output_model, output_clip, output_text, lora_info)
    
    def _find_lora_file(self, lora_filename):
        """
        LoRAファイルを検索
        
        Args:
            lora_filename: LoRAファイル名
            
        Returns:
            LoRAファイルの完全パス、またはNone
        """
        # ComfyUIのLoRAディレクトリから検索
        lora_paths = folder_paths.get_folder_paths("loras")
        
        for lora_dir in lora_paths:
            lora_path = os.path.join(lora_dir, lora_filename)
            if os.path.exists(lora_path):
                return lora_path
        
        return None
    
    def _apply_lora(self, model, clip, lora_path, model_strength, clip_strength):
        """
        LoRAを適用
        
        Args:
            model: モデル
            clip: CLIP
            lora_path: LoRAファイルパス
            model_strength: モデル強度
            clip_strength: CLIP強度
            
        Returns:
            (model, clip): LoRA適用後のモデルとCLIP
        """
        try:
            # ComfyUIのLoRA読み込み機能を使用
            import comfy.utils
            import comfy.model_management
            
            # LoRAを読み込み
            lora = comfy.utils.load_torch_file(lora_path, safe_load=True)
            
            # モデルにLoRAを適用
            model_lora = comfy.model_management.load_lora_for_models(
                model, clip, lora, model_strength, clip_strength
            )
            
            return model_lora
            
        except Exception as e:
            print(f"[AutoLoRA] LoRA適用エラー: {e}")
            return model, clip


class LoRAManagerNode:
    """
    LoRA設定を管理するノード
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "action": (["list", "add", "remove", "update", "reload", "clear_all"], {"default": "list"}),
            },
            "optional": {
                "trigger_word": ("STRING", {"default": ""}),
                "lora_file": ("STRING", {"default": ""}),
                "strength": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 2.0, "step": 0.01}),
                "description": ("STRING", {"default": ""}),
                "new_trigger_word": ("STRING", {"default": ""}),
                "max_lora_count": ("INT", {"default": 10, "min": 1, "max": 20, "step": 1}),
                "case_sensitive": ("BOOLEAN", {"default": False}),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "manage_lora"
    CATEGORY = "Auto LoRA"
    DESCRIPTION = "LoRA設定の管理"
    
    def __init__(self):
        self.lora_manager = LoraManager()
    
    def manage_lora(self, action, trigger_word="", lora_file="", strength=1.0, description="", 
                   new_trigger_word="", max_lora_count=10, case_sensitive=False):
        """
        LoRA設定管理の主要処理
        
        Args:
            action: 実行するアクション
            trigger_word: トリガーワード
            lora_file: LoRAファイル名
            strength: 強度
            description: 説明
            new_trigger_word: 新しいトリガーワード（更新時）
            max_lora_count: 最大LoRA数
            case_sensitive: 大文字小文字の区別
            
        Returns:
            (result,): 処理結果
        """
        try:
            if action == "list":
                mappings = self.lora_manager.list_all_mappings()
                settings = self.lora_manager.get_settings()
                if mappings:
                    result_lines = [f"=== 登録済みLoRA一覧 ({len(mappings)}/{settings.get('max_lora_count', 10)}) ==="]
                    for i, mapping in enumerate(mappings, 1):
                        line = f"{i}. '{mapping['trigger_word']}' -> {mapping['lora_file']} (強度: {mapping.get('strength', 1.0)})"
                        if mapping.get('description'):
                            line += f" - {mapping['description']}"
                        result_lines.append(line)
                    result_lines.append(f"\\n設定: 大文字小文字区別={settings.get('case_sensitive', False)}, 最大LoRA数={settings.get('max_lora_count', 10)}")
                    result = "\\n".join(result_lines)
                else:
                    result = f"登録済みLoRAはありません\\n設定: 大文字小文字区別={settings.get('case_sensitive', False)}, 最大LoRA数={settings.get('max_lora_count', 10)}"
            
            elif action == "add":
                if not trigger_word or not lora_file:
                    result = "エラー: トリガーワードとLoRAファイル名を指定してください"
                else:
                    current_count = len(self.lora_manager.list_all_mappings())
                    max_count = self.lora_manager.get_settings().get('max_lora_count', 10)
                    
                    if current_count >= max_count:
                        result = f"エラー: 最大LoRA数({max_count})に達しています"
                    else:
                        success = self.lora_manager.add_lora_mapping(
                            trigger_word, lora_file, strength, description
                        )
                        if success:
                            result = f"追加成功: '{trigger_word}' -> {lora_file} ({current_count + 1}/{max_count})"
                        else:
                            result = f"追加失敗: '{trigger_word}' は既に登録されています"
            
            elif action == "remove":
                if not trigger_word:
                    result = "エラー: 削除するトリガーワードを指定してください"
                else:
                    success = self.lora_manager.remove_lora_mapping(trigger_word)
                    if success:
                        current_count = len(self.lora_manager.list_all_mappings())
                        max_count = self.lora_manager.get_settings().get('max_lora_count', 10)
                        result = f"削除成功: '{trigger_word}' ({current_count}/{max_count})"
                    else:
                        result = f"削除失敗: '{trigger_word}' が見つかりません"
            
            elif action == "update":
                if not trigger_word:
                    result = "エラー: 更新するトリガーワードを指定してください"
                else:
                    updates = {}
                    if lora_file:
                        updates['lora_file'] = lora_file
                    if strength != 1.0:
                        updates['strength'] = strength
                    if description:
                        updates['description'] = description
                    
                    if updates:
                        success = self.lora_manager.update_lora_mapping(trigger_word, **updates)
                        if success:
                            result = f"更新成功: '{trigger_word}'"
                        else:
                            result = f"更新失敗: '{trigger_word}' が見つかりません"
                    else:
                        result = "エラー: 更新する項目を指定してください"
            
            elif action == "clear_all":
                self.lora_manager.lora_mappings = []
                success = self.lora_manager.save_config()
                if success:
                    result = "全てのLoRA設定を削除しました"
                else:
                    result = "エラー: 設定の保存に失敗しました"
            
            elif action == "reload":
                # 設定も更新
                if max_lora_count != 10 or case_sensitive != False:
                    self.lora_manager.update_settings(
                        max_lora_count=max_lora_count,
                        case_sensitive=case_sensitive
                    )
                self.lora_manager.load_config()
                result = f"設定ファイルを再読み込みしました\\n最大LoRA数: {max_lora_count}, 大文字小文字区別: {case_sensitive}"
            
            else:
                result = f"不明なアクション: {action}"
                
        except Exception as e:
            result = f"エラー: {str(e)}"
        
        return (result,)


class LoRABrowserNode:
    """
    利用可能なLoRAファイルをブラウズするノード
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "action": (["browse_loras", "get_lora_info"], {"default": "browse_loras"}),
            },
            "optional": {
                "filter_keyword": ("STRING", {"default": ""}),
                "lora_filename": ("STRING", {"default": ""}),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "browse_loras"
    CATEGORY = "Auto LoRA"
    DESCRIPTION = "利用可能なLoRAファイルの参照"
    
    def browse_loras(self, action, filter_keyword="", lora_filename=""):
        """
        LoRAファイルのブラウズ機能
        
        Args:
            action: 実行するアクション
            filter_keyword: フィルタキーワード
            lora_filename: LoRAファイル名
            
        Returns:
            (result,): 処理結果
        """
        try:
            if action == "browse_loras":
                lora_files = self._get_available_loras()
                
                if filter_keyword:
                    lora_files = [f for f in lora_files if filter_keyword.lower() in f.lower()]
                
                if lora_files:
                    result_lines = [f"=== 利用可能なLoRAファイル ({len(lora_files)}個) ==="]
                    for i, lora_file in enumerate(lora_files, 1):
                        result_lines.append(f"{i}. {lora_file}")
                    
                    if filter_keyword:
                        result_lines.insert(1, f"フィルタ: '{filter_keyword}'")
                    
                    result = "\\n".join(result_lines)
                else:
                    if filter_keyword:
                        result = f"フィルタ '{filter_keyword}' に一致するLoRAファイルが見つかりません"
                    else:
                        result = "利用可能なLoRAファイルが見つかりません"
            
            elif action == "get_lora_info":
                if not lora_filename:
                    result = "エラー: LoRAファイル名を指定してください"
                else:
                    lora_path = self._find_lora_file(lora_filename)
                    if lora_path:
                        file_size = os.path.getsize(lora_path) / (1024 * 1024)  # MB
                        result = f"LoRAファイル情報:\\nファイル名: {lora_filename}\\nパス: {lora_path}\\nサイズ: {file_size:.1f} MB"
                    else:
                        result = f"エラー: LoRAファイル '{lora_filename}' が見つかりません"
            
            else:
                result = f"不明なアクション: {action}"
                
        except Exception as e:
            result = f"エラー: {str(e)}"
        
        return (result,)
    
    def _get_available_loras(self):
        """利用可能なLoRAファイルのリストを取得"""
        lora_files = []
        
        try:
            lora_paths = folder_paths.get_folder_paths("loras")
            
            for lora_dir in lora_paths:
                if os.path.exists(lora_dir):
                    for file in os.listdir(lora_dir):
                        if file.lower().endswith(('.safetensors', '.ckpt', '.pt', '.pth')):
                            lora_files.append(file)
        except Exception as e:
            print(f"[LoRABrowser] LoRAファイル取得エラー: {e}")
        
        return sorted(lora_files)
    
    def _find_lora_file(self, lora_filename):
        """LoRAファイルのフルパスを取得"""
        try:
            lora_paths = folder_paths.get_folder_paths("loras")
            
            for lora_dir in lora_paths:
                lora_path = os.path.join(lora_dir, lora_filename)
                if os.path.exists(lora_path):
                    return lora_path
        except Exception as e:
            print(f"[LoRABrowser] LoRAファイル検索エラー: {e}")
        
        return None


# ComfyUIに登録するノード
NODE_CLASS_MAPPINGS = {
    "AutoLoRANode": AutoLoRANode,
    "LoRAManagerNode": LoRAManagerNode,
    "LoRABrowserNode": LoRABrowserNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AutoLoRANode": "🤖 Auto LoRA",
    "LoRAManagerNode": "⚙️ LoRA Manager",
    "LoRABrowserNode": "📁 LoRA Browser",
}