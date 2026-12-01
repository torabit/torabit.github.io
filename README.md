# metrics

`search-analytics.csv` は Google Search Console の検索パフォーマンスを、日付とクエリごとに 1 行で記録する。
`main` の `.github/workflows/search-ranking-log.yml` が毎週月曜に更新する。

| 列 | 意味 |
| --- | --- |
| `date` | 検索された日 (太平洋時間) |
| `query` | 検索語 |
| `clicks` | クリック数 |
| `impressions` | 表示回数 |
| `ctr` | クリック率 |
| `position` | 平均掲載順位 |

「氏家虎之介」の推移だけを見るなら次のようにする。

```sh
grep -E '^date,|,氏家虎之介,' search-analytics.csv
```
