import discord
from discord import app_commands
import json
import os

# setting.pyの保存先に合わせる
VENDING_DATA_FILE = "vending_data.json"

def load_allowed_users():
    """vending_data.json から許可ユーザーリストを取得する"""
    if os.path.exists(VENDING_DATA_FILE):
        try:
            with open(VENDING_DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                # setting.pyが使うキー 'allowed_user_ids' を取得
                # 文字列でも数値でも対応できるようにstrに変換
                return [str(uid) for uid in data.get("allowed_user_ids", [])]
        except:
            return []
    return []

def is_allowed():
    """権限チェック用デコレータ"""
    async def predicate(interaction: discord.Interaction) -> bool:
        # 1. Botのオーナー(あなた)なら無条件で許可
        if await interaction.client.is_owner(interaction.user):
            return True
            
        # 2. サーバーのオーナーなら無条件で許可
        if interaction.guild and interaction.user.id == interaction.guild.owner_id:
            return True

        # 3. 許可リストに含まれているかチェック
        allowed_ids = load_allowed_users()
        if str(interaction.user.id) in allowed_ids:
            return True
            
        # 権限がない場合のメッセージを表示
        if not interaction.response.is_done():
            await interaction.response.send_message("🚫 権限がありません。管理者のみ実行可能です。", ephemeral=True)
        return False

    return app_commands.check(predicate)