---
title: Git
---

# Git

Git は、変更履歴管理とチーム開発の土台になるツール。

## よく使う設定

```bash
git config --global init.defaultBranch main
git config --global pull.rebase false
```

## よく使うコマンド

```bash
git status
git add .
git commit -m "message"
git pull
git push
git switch -c feature/example
git log --oneline --graph
```

## メモ

- Git 単体より、ブランチ運用ルールとセットで理解するほうが実務向き
