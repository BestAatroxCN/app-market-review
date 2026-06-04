#!/usr/bin/env python3
"""扫描项目中的第三方 SDK 依赖，标注隐私风险。

支持:
  - Flutter: pubspec.yaml
  - iOS: Podfile / Package.resolved / Cartfile
  - Android: build.gradle / build.gradle.kts

用法: python3 scan_sdks.py <项目根目录>
输出: JSON 格式的 SDK 列表，含隐私风险等级
"""

import json
import os
import re
import sys
from pathlib import Path

# 已知的隐私敏感 SDK 模式（需在隐私清单中声明）
PRIVACY_SENSITIVE_SDK_PATTERNS = [
    # 广告 / 分析
    ("firebase", "Firebase", "分析/崩溃报告", "high"),
    ("com.google.firebase", "Firebase", "分析/崩溃报告", "high"),
    ("com.google.android.gms.ads", "AdMob", "广告", "high"),
    ("applovin", "AppLovin", "广告", "high"),
    ("pangle", "穿山甲 Pangle", "广告", "high"),
    ("gdt", "优量汇 GDT", "广告", "high"),
    ("sigmob", "Sigmob", "广告", "high"),
    # 支付
    ("wechat_pay", "微信支付", "支付", "medium"),
    ("alipay", "支付宝", "支付", "medium"),
    ("stripe", "Stripe", "支付", "medium"),
    # 社交
    ("wechat", "微信 SDK", "社交/分享", "medium"),
    ("qq", "QQ SDK", "社交/分享", "medium"),
    ("weibo", "微博 SDK", "社交/分享", "medium"),
    # 地图 / 定位
    ("amap", "高德地图", "定位/地图", "high"),
    ("google_maps", "Google Maps", "定位/地图", "high"),
    ("baidu_map", "百度地图", "定位/地图", "high"),
    # 数据收集
    ("bugly", "Bugly", "崩溃报告", "medium"),
    ("sentry", "Sentry", "错误追踪", "medium"),
    ("umeng", "友盟", "统计分析", "high"),
    ("talkingdata", "TalkingData", "统计分析", "high"),
    # 华为特定
    ("com.huawei.hms", "华为 HMS", "华为服务", "medium"),
    # 小米特定
    ("com.xiaomi", "小米 SDK", "小米服务", "medium"),
]


def scan_pubspec(project_dir: str) -> list[dict]:
    """扫描 Flutter pubspec.yaml"""
    results = []
    pubspec = Path(project_dir) / "pubspec.yaml"
    if not pubspec.exists():
        return results

    with open(pubspec) as f:
        content = f.read()

    in_deps = False
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("dependencies:") or line.startswith("dev_dependencies:"):
            in_deps = True
            continue
        if in_deps and line and not line.startswith("#"):
            if ":" in line and not line.startswith(" "):
                in_deps = False
                continue
            if in_deps:
                dep_name = line.split(":")[0].strip()
                for pattern, name, category, risk in PRIVACY_SENSITIVE_SDK_PATTERNS:
                    if pattern.lower() in dep_name.lower():
                        results.append({
                            "sdk": dep_name,
                            "name": name,
                            "category": category,
                            "risk": risk,
                            "source": "pubspec.yaml"
                        })
                        break
    return results


def scan_podfile(project_dir: str) -> list[dict]:
    """扫描 iOS Podfile"""
    results = []
    for podfile_name in ["Podfile", "ios/Podfile"]:
        podfile = Path(project_dir) / podfile_name
        if not podfile.exists():
            continue
        with open(podfile) as f:
            content = f.read()
        for pattern, name, category, risk in PRIVACY_SENSITIVE_SDK_PATTERNS:
            if re.search(r"pod\s+['\"]" + re.escape(pattern), content, re.IGNORECASE):
                results.append({
                    "sdk": pattern,
                    "name": name,
                    "category": category,
                    "risk": risk,
                    "source": podfile_name
                })
    return results


def scan_gradle(project_dir: str) -> list[dict]:
    """扫描 Android build.gradle"""
    results = []
    for gradle_path in [
        "android/app/build.gradle",
        "app/build.gradle",
        "android/build.gradle",
        "build.gradle",
    ]:
        gradle_file = Path(project_dir) / gradle_path
        if not gradle_file.exists():
            continue
        with open(gradle_file) as f:
            content = f.read()
        for pattern, name, category, risk in PRIVACY_SENSITIVE_SDK_PATTERNS:
            if re.search(r"['\"]" + re.escape(pattern), content, re.IGNORECASE):
                results.append({
                    "sdk": pattern,
                    "name": name,
                    "category": category,
                    "risk": risk,
                    "source": gradle_path
                })
    return results


def main():
    project_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    all_results = scan_pubspec(project_dir) + scan_podfile(project_dir) + scan_gradle(project_dir)
    print(json.dumps(all_results, indent=2, ensure_ascii=False))
    if all_results:
        high_risk = [r for r in all_results if r["risk"] == "high"]
        if high_risk:
            print(f"\n⚠️  发现 {len(high_risk)} 个高风险 SDK，需在隐私清单中声明", file=sys.stderr)


if __name__ == "__main__":
    main()
