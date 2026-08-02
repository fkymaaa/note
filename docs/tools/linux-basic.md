---
title: Linux コマンド - 基本
---

# Linux コマンド - 基本

まず日常的によく使う Linux コマンドをまとめる。

## ファイル・ディレクトリ

```bash
pwd
ls -la
cd /path
mkdir dir
cp src dst
mv src dst
rm -r dir
```

## 閲覧

```bash
cat file
less file
head -n 20 file
tail -n 20 file
tail -f file
```

## 検索

```bash
find . -name "*.log"
grep -R "ERROR" .
rg "keyword"
```

## システム確認

```bash
ps aux
top
df -h
free -h
```

## メモ

- まずは「見る」「移動する」「探す」「消す」ができれば十分
