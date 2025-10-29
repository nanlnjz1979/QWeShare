from typing import Optional


def share(content: str, target: Optional[str] = "public") -> str:
    """
    一个示例函数：将指定内容“分享”到目标。

    参数:
        content: 要分享的内容。
        target: 分享目标（例如："public"、"friends"、"team"）。

    返回:
        描述分享动作的字符串。
    """
    content = str(content).strip()
    target = (target or "public").strip()
    return f"Shared '{content}' to {target}"