# Python と Z3 で仕様を検討する

記事と固定ページは ID の空間を共有する。delete.py の removed は、ある削除リクエストで任意の保存済みレコードが削除対象に入る条件を表す。確認値の変換と対象ブログの権限チェックは判定済みの真偽値として扱う。公開ファイルや DB 障害は検査範囲外。

## 実装前の検討

リポジトリ直下で次を実行する。

```sh
python3 -m venv .venv-verify-spec
.venv-verify-spec/bin/pip install -r spec/requirements.txt
python3 tools/verify_spec.py
```

DeleteEntry と DeletePage は各ツールで削除が成功する入力を探す。PreserveOtherRows と RequireApproval はそれぞれ、別 ID・別種類のレコードが消える入力、または確認・権限が欠けても削除できる入力を探す。後者の2つで入力が見つかると検査は失敗し、反例がログに出る。

例えば「ID が一致すれば対象になる」という仕様案は、removed から種類の一致条件を外して試せる。PR では、得られた反例を許すかを議論し、決定した振る舞いを実装テストに写す。既存例は t/entry_class_filter.t の固定ページ ID に対する記事削除、t/page.t の正常なページ削除、t/require_confirm.t の確認値チェックにある。CI はモデルとこれらの実装テストを実行する。

## スキルと終了時の検査

Codex は `$verify-spec フォルダの親変更`、Claude Code は `/verify-spec フォルダの親変更` で呼び出す。新規セッションでプロジェクトを開き、上記の仮想環境を用意する。Codex では /hooks でプロジェクトの Stop hook を確認し、信頼する。

Stop hook は spec、プラグイン本体、検査コマンドに未コミットの変更があるとき、ターン終了時に登録済みモデルを実行する。失敗時はモデルの出力をエージェントに返す。hook による継続ターンでは再度ブロックしない。新機能で検査すべき性質の追加はスキルで行う。

folder_move.py は同一ブログの3フォルダとルートを対象に、正常な親変更例と、移動後にルートへ戻れないノードの有無を調べる。自己参照と直属の子だけを禁止する案では、孫を新しい親に選ぶと3ノードの循環ができる。対応する実装は Folder.pm の _resolve_parent、テストは t/folder.t。
