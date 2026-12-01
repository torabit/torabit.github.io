# torabit.github.io

https://torabit.dev/ のソース。GitHub Pages で `main` ブランチを配信している。

## ブランチ

| ブランチ | 中身 |
| --- | --- |
| `main` | サイト本体。commit すると Pages が再デプロイする |
| `metrics` | Search Console の検索パフォーマンスの記録 (`search-analytics.csv`) |

`metrics` は `main` と履歴を共有しない orphan ブランチで、`.github/workflows/search-ranking-log.yml` が毎週月曜に commit する。

記録を `main` に置かないのは次の理由による。

- `main` に commit すると、サイトの中身が変わらなくても Pages が再デプロイする
- `main` のファイルは Pages がすべて配信するので、CSV が `https://torabit.dev/` 上でも公開される
- bot の commit が毎週 `main` の履歴に混ざる

記録は https://github.com/torabit/torabit.github.io/blob/metrics/search-analytics.csv で表として見られる。列の意味は `metrics` ブランチの `README.md` にある。

## この README の置き場所

ルートに `README.md` を置くと、Pages の Jekyll が `https://torabit.dev/README.html` として公開する。
`.github/` は Jekyll の配信対象外で、GitHub はここの `README.md` をリポジトリのトップに表示する。
