# Python と Z3 で削除仕様を検討する

記事と固定ページは ID の空間を共有する。delete.py の removed は、ある削除リクエストで任意の保存済みレコードが削除対象に入る条件を表す。確認値の変換と対象ブログの権限チェックは判定済みの真偽値として扱う。公開ファイルや DB 障害は検査範囲外。

## 実装前の検討

リポジトリ直下で次を実行する。

```sh
python3 -m venv /tmp/mtmcp-spec-venv
/tmp/mtmcp-spec-venv/bin/pip install -r spec/requirements.txt
/tmp/mtmcp-spec-venv/bin/python spec/delete.py
```

DeleteEntry と DeletePage は各ツールで削除が成功する入力を探す。PreserveOtherRows と RequireApproval はそれぞれ、別 ID・別種類のレコードが消える入力、または確認・権限が欠けても削除できる入力を探す。後者の2つで入力が見つかると検査は失敗し、反例がログに出る。

例えば「ID が一致すれば対象になる」という仕様案は、removed から種類の一致条件を外して試せる。PR では、得られた反例を許すかを議論し、決定した振る舞いを実装テストに写す。既存例は t/entry_class_filter.t の固定ページ ID に対する記事削除、t/page.t の正常なページ削除、t/require_confirm.t の確認値チェックにある。CI はモデルとこれらの実装テストを実行する。
