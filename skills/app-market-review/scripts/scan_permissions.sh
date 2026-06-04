#!/bin/bash
# 扫描项目中声明的权限
# 支持: iOS (Info.plist), Android (AndroidManifest.xml), Flutter (两者都扫)
# 用法: bash scan_permissions.sh <项目根目录>
#
# 输出: 列出所有声明的系统权限 / 敏感 API 使用

PROJECT_DIR="${1:-.}"

echo "=== 权限声明扫描 ==="
echo "项目: $PROJECT_DIR"
echo ""

# iOS Info.plist 权限
find_ios_permissions() {
    local info_plist="$1"
    if [ -f "$info_plist" ]; then
        echo "[iOS] $info_plist"
        grep -oE 'NS[A-Za-z]+UsageDescription' "$info_plist" 2>/dev/null | sort -u | while read -r perm; do
            echo "  📋 $perm"
        done
    fi
}

# Android Manifest 权限
find_android_permissions() {
    local manifest="$1"
    if [ -f "$manifest" ]; then
        echo "[Android] $manifest"
        grep -oE 'android\.permission\.[A-Z_]+' "$manifest" 2>/dev/null | sort -u | while read -r perm; do
            echo "  📋 $perm"
        done
    fi
}

# iOS
IOS_PLIST="$PROJECT_DIR/ios/Runner/Info.plist"
[ -f "$IOS_PLIST" ] && find_ios_permissions "$IOS_PLIST"

# 也检查原生 iOS 项目
find "$PROJECT_DIR" -maxdepth 3 -name "Info.plist" ! -path "*/Pods/*" ! -path "*build*" 2>/dev/null | while read -r plist; do
    find_ios_permissions "$plist"
done

# Android
ANDROID_MANIFEST="$PROJECT_DIR/android/app/src/main/AndroidManifest.xml"
[ -f "$ANDROID_MANIFEST" ] && find_android_permissions "$ANDROID_MANIFEST"

# 也检查原生 Android 项目
find "$PROJECT_DIR" -maxdepth 4 -name "AndroidManifest.xml" ! -path "*/build/*" 2>/dev/null | while read -r manifest; do
    find_android_permissions "$manifest"
done

echo ""
echo "=== 扫描完成 ==="
