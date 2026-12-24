# AGENTS.md

这个仓库是我学 Python 的练习场，也是一个小电商工具集。
给 AI 看：改代码前先读这个文件。

## 目录

- `calc/`  加减法计算器（早期练习）
- `wc/`    统计文本文件的行数、词数、字符数（早期练习）
- `price/` 电商保本价计算（单个 + 批量）
- `sell/`  商品卖点生成、差评回复、回复评测
- `copilot/` 代码库小工具（P1，进行中）

## 怎么跑

```cmd
cd /d D:\vibe-demo

cd price
python price.py 30 5 0.05 0.15 8     # 单个商品保本价
python batch.py                       # 批量（读 ../products.csv）

cd ..\sell
python gen_ads.py                     # 批量生成卖点（需要 DEEPSEEK_API_KEY）
python reply.py                       # 差评回复
python check_replies.py               # 评测：通过率 + 失败原因

cd ..\copilot
python find_usage.py count_lines ..   # 找函数在哪被使用
```

## 怎么测

```cmd
cd /d D:\vibe-demo
python -m pytest -q
```

期望：全绿（当前 20 个测试）

## 约定

- 新功能写成独立函数，不要塞进 `if __name__ == "__main__":`
- 测试文件命名 `test_*.py`，函数命名 `test_*`
- 每个新函数至少 1 个测试
- 读文件必须写 `encoding="utf-8"`
- 用 `from x import y` 复用，不复制粘贴

## 禁区

- 不许提交任何 API key / 密钥
- 不许修改已有测试的断言
- 不许 `git push --force`、`rm -rf`
- 新增依赖前先确认

## 什么算完成

1. `python -m pytest -q` 全绿
2. 真跑一次命令，看到输出
3. `git add -A` + `git commit` + `git push`

## 已知的坑

- `batch.py` 要先 `cd price` 再跑，否则找不到 `../products.csv`
- CSV 读出来都是字符串，数字要 `float()`（否则 `:.2f` 报 `Unknown format code 'f'`）
- `csv.DictReader(f)` 要传文件对象，忘传会报 `'type' object is not iterable`
- 相对路径按当前目录解析，不是按脚本所在目录
- 函数名别被变量名覆盖（写 `ads = parse_ads(text)`，不是 `parse_ads = parse_ads(text)`）
- `if __name__ == "__main__":` 拼错不会报错，只会没输出
