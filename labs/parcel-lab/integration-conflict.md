# 包裹报价练习：Git 合并成功后，集成测试报错

**手册版本**　Orca v1.4.323，2026-12-26 核对。实验为本地 Python 与 Git 合成案例，执行环境为 Python 3.12.14 和 Git 2.56.1。样本与需求见[包裹报价练习](README.md)。

## 1. 建立已通过测试的共同起点

在手册仓库根目录新开一个专用 Bash 会话，按顺序在同一终端执行各段命令。命令把样本复制到临时目录，修复满 100 元免运费的边界和金额补零，再建立本地 Git 基准。

```bash
set -e
lab=$(mktemp -d)
for file in pricing.py display.py order.py test_baseline.py check_a.py check_b.py check_order.py
do
  cp "labs/parcel-lab/$file" "$lab/"
done
cd "$lab"

git init -q -b main
git config user.name 'Parcel Lab'
git config user.email 'parcel-lab@example.invalid'
git config commit.gpgsign false
python3 - <<'PY'
from pathlib import Path

for name, old, new in [
    ("pricing.py", "subtotal_cents > 10_000", "subtotal_cents >= 10_000"),
    ("display.py", '{yuan}.{cents}', '{yuan}.{cents:02d}'),
]:
    path = Path(name)
    path.write_text(path.read_text().replace(old, new))
PY
git add -- *.py
git commit -qm 'Establish passing parcel baseline'

run_parcel_checks() {
  python3 -B -m unittest test_baseline check_a check_b check_order
}

run_parcel_checks
```

## 2. 在独立分支上运行相同的测试

A 只改 `order.py`，用 `subtotal_cents=` 传参。B 从同一基准出发，只改 `pricing.py`，把形参及其使用处改名为 `amount_cents`。B 分支上的调用仍按位置传参。

```bash
git switch -qc keyword-call main
python3 - <<'PY'
from pathlib import Path

path = Path("order.py")
path.write_text(path.read_text().replace(
    "shipping_cents(subtotal_cents)",
    "shipping_cents(subtotal_cents=subtotal_cents)",
))
PY
git commit -qam 'Call shipping with keyword'
git diff --name-only main HEAD
run_parcel_checks

git switch -qc parameter-rename main
python3 - <<'PY'
from pathlib import Path

path = Path("pricing.py")
path.write_text(path.read_text().replace("subtotal_cents", "amount_cents"))
PY
git commit -qam 'Rename shipping parameter'
git diff --name-only main HEAD
run_parcel_checks
```

## 3. 合并两条分支并复测

从基准新建集成分支，依次合并 A 和 B。`git status --porcelain` 与 `git ls-files -u` 均应无输出。保留错误输出，定位第一个跨文件调用失败的位置。

```bash
git switch -qc integration main
git merge --no-ff --no-edit keyword-call
git merge --no-ff --no-edit parameter-rename
git status --porcelain
git ls-files -u
test -z "$(git status --porcelain)"
test -z "$(git ls-files -u)"
if run_parcel_checks; then
  echo 'Expected the integrated tests to fail'
  exit 1
else
  code=$?
  printf 'Integrated tests exit code: %s\n' "$code"
  test "$code" -eq 1
fi
```

## 4. 恢复原形参并重新验收

本实验选择保留 A 的关键字调用。B 只改了形参名，因此从基准恢复 `pricing.py` 即可兼容调用方，同时保留基准中已修好的运费阈值。

```bash
git restore --source=main -- pricing.py
git add -- pricing.py
git commit -qm 'Restore shipping keyword compatibility'
run_parcel_checks
python3 -B order.py 10000
```

## 实测结果

| 检查位置 | 文件或合并结果 | 完整测试 |
| --- | --- | --- |
| `main` | 已修复两处教学缺陷 | 13 项通过，退出码 0 |
| `keyword-call` | 相对基准只改 `order.py` | 13 项通过，退出码 0 |
| `parameter-rename` | 相对基准只改 `pricing.py` | 13 项通过，退出码 0 |
| `integration` 合并后 | 两次合并均退出 0，工作区干净，无未合并条目 | 运行 13 项，`check_order` 报 3 个错误，退出码 1 |
| `integration` 修复后 | 恢复 `subtotal_cents` 形参 | 13 项通过，退出码 0 |

合并后的三条错误均指向 `order.py` 内的调用，异常消息相同。

```text
TypeError: shipping_cents() got an unexpected keyword argument 'subtotal_cents'
FAILED (errors=3)
```

修复后，`python3 -B order.py 10000` 输出 `shipping=0.00 total=100.00`。两条分支修改了不同文件，Git 可以直接合并。合并产物把 A 的旧关键字和 B 的新形参配在一起，Python 在调用时拒绝该关键字。

本次记录只覆盖临时副本中的 Git 合并和 Python 测试。所有提交均在临时仓库生成。Orca 桌面端、Agent 会话和远程评审未参与。
