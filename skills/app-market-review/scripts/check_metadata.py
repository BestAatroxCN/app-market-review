#!/usr/bin/env python3
"""检查元数据合规性（字符数限制、禁词）。

用法: python3 check_metadata.py <平台> <元数据文件路径>
  python3 check_metadata.py appstore metadata.txt
  python3 check_metadata.py huawei description.md

平台配置从各平台 overview.md 的规则中读取。
"""

import sys
import re

# 各平台字符数限制
LIMITS = {
    "appstore": {
        "name": 30,
        "subtitle": 30,
        "description": 4000,
        "keywords": 100,
        "whats_new": 4000,
    },
    "huawei": {
        "name_min": 4,
        "name_max": 30,
        "description": 4000,
    },
    "xiaomi": {
        "name_min": 4,
        "name_max": 30,
        "description": 4000,
    },
    "vivo": {
        "name_min": 4,
        "name_max": 30,
        "description": 4000,
    },
    "oppo": {
        "name_min": 4,
        "name_max": 30,
        "description": 4000,
    },
}

# 所有平台通用禁词
FORBIDDEN_WORDS = [
    r"\b(best|first|only|唯一|最佳|第一|国家级)\b",
    r"(微信助手|WeChat Helper|Facebook for|for Apple|淘宝助手|抖音助手)",
]

# 各平台特有禁词
PLATFORM_SPECIFIC_FORBIDDEN = {
    "huawei": [r"(华为|Huawei|荣耀|Honor)"],
    "xiaomi": [r"(小米|Xiaomi|红米|Redmi)"],
    "vivo": [r"(vivo|VIVO)"],
    "oppo": [r"(OPPO|oppo)"],
    "appstore": [r"(free|FREE|Best Deal|cheapest)"],
}


def check_length(text: str, max_chars: int) -> tuple[bool, int]:
    """检查字符数"""
    return len(text) <= max_chars, len(text)


def check_forbidden(text: str, platform: str) -> list[str]:
    """检查禁词"""
    hits = []
    patterns = FORBIDDEN_WORDS + PLATFORM_SPECIFIC_FORBIDDEN.get(platform, [])
    for pattern in patterns:
        found = re.findall(pattern, text, re.IGNORECASE)
        hits.extend(found)
    return hits


def main():
    if len(sys.argv) < 2:
        print("用法: python3 check_metadata.py <平台> [文本内容|-f 文件路径]")
        print("平台: appstore | huawei | xiaomi | vivo | oppo")
        sys.exit(1)

    platform = sys.argv[1]
    if platform not in LIMITS:
        print(f"未知平台: {platform}")
        sys.exit(1)

    # 读取输入
    if len(sys.argv) >= 3 and sys.argv[2] == "-f":
        with open(sys.argv[3]) as f:
            text = f.read()
    elif len(sys.argv) >= 3:
        text = sys.argv[2]
    else:
        text = sys.stdin.read()

    limits = LIMITS[platform]

    print(f"=== {platform} 元数据检查 ===")
    print(f"总字符数: {len(text)}")

    # 长度检查
    max_len = limits.get("description", limits.get("name_max", 0))
    if max_len:
        ok, length = check_length(text, max_len)
        status = "✅" if ok else "❌"
        print(f"{status} 描述长度: {length}/{max_len}")

    # 禁词检查
    hits = check_forbidden(text, platform)
    if hits:
        print(f"❌ 发现禁词: {', '.join(hits)}")
    else:
        print("✅ 未发现禁词")


if __name__ == "__main__":
    main()
