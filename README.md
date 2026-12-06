# Aiquis UI カタログの移行案内

コンポーネントの利用方法と実装例は [Astryx公式ドキュメント](https://astryx.atmeta.com/) をご覧ください。ソースコードは [meta/astryx](https://github.com/meta/astryx) で公開されています。

[カタログの公開URL](https://mailboost.github.io/aiquis-ui/) と各ページのブックマークから、同じ移行案内を開けます。

## ローカルで確認する

`python3 scripts/build-pages.py` で、トップページと `catalog-paths.txt` に記録した公開パスに `index.html` を配置します。続けて `python3 -m http.server --directory dist 8000` を実行し、http://localhost:8000/ を開いてください。
