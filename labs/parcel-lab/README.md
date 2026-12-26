# 包裹报价练习

Python 3.10+ 标准库。输入非负整数分，订单满 100 元免运费，否则收 6 元。输出以元为单位，固定两位小数。负值继续抛出 `ValueError`。保留函数签名、异常和 CLI 输出结构。练习只改 `pricing.py` 和 `display.py`，按任务各改一个文件。

在本目录的全新副本初始化 Git，主分支名为 `main`。先确认这里位于已有仓库之外，已配置个人 Git 提交身份。Windows 可把 `python3` 换成 `py -3`。

```bash
git init -b main
git add -- .gitignore README.md integration-conflict.md pricing.py display.py order.py test_baseline.py check_a.py check_b.py check_order.py
git commit -m "Seed parcel quote exercise"
python3 -m unittest -v test_baseline
python3 -m unittest -v test_baseline check_a check_b check_order
```

初始回归集 4 项全过，完整集 13 项有 6 项失败，这是故意保留的练习起点。A 只改 `pricing.py`，运行 `python3 -m unittest -v test_baseline check_a`。B 只改 `display.py`，运行 `python3 -m unittest -v test_baseline check_b`。各自 7 项通过后单独提交，在集成分支汇合，再跑完整集。默认发现只匹配 `test*.py`，验收必须显式列出四个模块。

最终运行 `python3 order.py 10000` 应输出 `shipping=0.00 total=100.00`。整个练习只在本地提交。
